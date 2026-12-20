//! # Second speed pass on the HKY closure instrument (`--engine hky3`).
//!
//! [`hky_fp_tower_fast`](super::hky_fp_tower_fast) (`hky2`, "v1") is left as
//! it is; this module ("v2") computes the same space `V_{F,c}` with the same
//! columns, the same products and the same symmetry split (it uses v1's
//! `Space`), and changes how the queue is served and how a row is reduced.
//! `research/hky_engine_speed2_20261117/README.md` has the measurement of
//! each change. What is different:
//!
//! 1. **Reduction with a bitmap of touched columns** while a reduction is
//!    sparse. v1 scans the accumulator from the first to the last touched
//!    column, which is `O(columns)` per product even when the product has a
//!    hundred terms; on closures of low rank (many summands) that scan, not
//!    the arithmetic, is the cost. v2 follows a bitmap until the reduction
//!    has done a quarter of the span in multiply-adds, then scans as v1.
//! 2. **Scratch memory per thread, allocated once per closure** (v1
//!    allocates and zeroes `8 n` bytes per rayon job of every batch).
//! 3. **Periodic interreduction** ([`Fast2Options::interreduce`]): the
//!    stored rows are brought back to the reduced echelon form of the
//!    current pivot set (back-substitution, in blocks, in parallel), so that
//!    reducer rows carry no pivot column and a product is reduced in one
//!    sweep with short rows.
//! 4. **Batch size from the pivot yield** ([`Fast2Options::target_pivots`]):
//!    a batch holds as many products as are expected to give that many new
//!    pivots, between `batch_min` and `batch_max`. It does not depend on the
//!    number of threads, so the schedule (hence `muladds`, `rows_reduced`
//!    and every stored row) is the same for every thread count.
//! 5. **A parallel second pass** ([`Fast2Options::par_second`]): the rows of
//!    a batch that survive the reduction against the echelon are inserted
//!    by rounds (distinct leading columns at once, the rest reduced again in
//!    parallel) instead of one by one on one thread.
//! 6. **A 16-bit element path** ([`Fast2Options::elem`], module
//!    [`hky_coef`](super::hky_coef)): for `p ≤ 46340` the stored
//!    coefficients are `u16` and the accumulators `u32` (lazy reduction
//!    below `p²`, exact because `2p² ≤ 2³²`); otherwise `u32` and `u64` as
//!    before. The engine is generic over the width ([`Coef`]) and the two
//!    paths run the same code, so the schedule, every count and every
//!    stored row are the same; only the bytes differ.
//!
//! ## Why interreduction keeps the answer
//!
//! Replacing a pivot row `g` by `g' = g − Σ aᵢ rᵢ` (`rᵢ` pivot rows with a
//! later leading column) changes neither the span nor the pivot set. The
//! products still owed for `g` are then formed from `g'`:
//! `x·g = x·g' + Σ aᵢ x·rᵢ`. The columns are sorted by degree, highest
//! first, so `deg rᵢ ≤ deg g < c` and every `x·rᵢ` is owed too; by induction
//! on the leading column (from the last column backwards) the product of
//! any version of any row of degree below `c` lies in the final span, and
//! the final span is closed. With the split the same holds part by part
//! (the projections are linear).
//!
//! ## Determinism
//!
//! For given options the engine does the same reductions in the same order
//! whatever the thread count: batches are cut by rules that do not look at
//! the pool, parallel sections return their results in batch order, and
//! insertion follows that order.

use std::io::Write;
use std::sync::atomic::{AtomicU64, Ordering};
use std::sync::Mutex;
use std::time::Instant;

use rayon::prelude::*;

use crate::cryptanalysis::hky_fp_tower::{
    count_monomials, Closure, FallDegrees, HkyLimits, HkyRing, NfPoly,
};
use crate::cryptanalysis::hky_coef::{Coef, Elem};
use crate::cryptanalysis::hky_fp_tower_fast::{
    barrett, detect_simd, normalise, resolve_symmetry, sparse_bucket, Row, RowS, Simd, Space, NONE,
};

/// What [`closure_fast2`] does. The defaults are the recommended instrument.
#[derive(Clone, Debug)]
pub struct Fast2Options {
    /// A candidate involution of the tower variables, verified before use
    /// (as in v1).
    pub symmetry: Option<Vec<usize>>,
    /// Further commuting involutions, beyond `symmetry`. With `r` of them
    /// in all the group is elementary abelian of order `2^r` and the space
    /// splits into `2^r` character eigenspaces, each about `n/2^r` columns:
    /// stored memory `n²/2^r` instead of `n²/2`. Empty (the default) leaves
    /// the single-involution split exactly as it was.
    pub symmetry_more: Vec<Vec<usize>>,
    /// Smallest and largest batch (products taken from the queue at once).
    pub batch_min: usize,
    pub batch_max: usize,
    /// New pivots aimed at per batch: the batch is
    /// `target_pivots / yield` clamped to `[batch_min, batch_max]`, `yield`
    /// being the running share of products that gave a pivot.
    pub target_pivots: usize,
    /// Interreduce when the pivots added since the last interreduction
    /// exceed this fraction of the rank at that time (and `interreduce_min`).
    /// 0 turns it off.
    pub interreduce: f64,
    pub interreduce_min: usize,
    /// Rows per parallel block of the back-substitution.
    pub interreduce_block: usize,
    /// After an interreduction, put the queued products back in the bucket
    /// of their source row's current number of terms.
    pub rebucket: bool,
    /// The second pass over a batch by parallel rounds (otherwise one row
    /// at a time on the calling thread, as v1).
    pub par_second: bool,
    /// Follow a bitmap of touched columns while a reduction is sparse.
    pub bitmap: bool,
    pub dense_num: usize,
    pub dense_den: usize,
    /// Test hook of the equality gate's negative controls (see v1); 0 in
    /// every measurement. 1: products by variable 0 are not formed.
    /// 2: the delayed reduction subtracts `p² − 1`. 3: the interreduction
    /// drops the last term of every row it rewrites. 4: a new epoch drops
    /// the last term of every row with two or more tail terms. 5: the sweep
    /// skips its first tile of every part. 6, 7, 8 (with
    /// [`Fast2Options::skip`]; skips PROOF.md does not cover): 6 also skips
    /// a variable whose order equals the cover's, 7 takes covers from leads
    /// of any degree, 8 skips whenever the leading column is covered at all.
    pub fault: u8,
    /// After a closure without 1, check that it is closed
    /// ([`verify_closed`]): every generator and every variable times every
    /// final basis row of degree below `c` reduces to zero. Costs about one
    /// more closure and a second copy of the echelon.
    pub verify_closed: bool,
    /// With `verify_closed`: 0 is the exact check (every product of every
    /// row of degree below `c`); `r > 0` is the randomised check
    /// (`research/msum_engine_kernel_20261219`): for each part, `r`
    /// combinations `h = Σ λ_g g` of those rows with λ from a fixed
    /// xorshift stream (seed `r`-th), and every `x_v · h` is reduced. By
    /// linearity `x_v · h = Σ λ_g (x_v · g)`; if some `x_v · g` is not in
    /// `W`, a uniform λ puts `x_v · h` in `W` with probability at most
    /// `1 / p` (the map λ ↦ Σ λ_g x_v g mod W is a non-zero linear map), so
    /// a false pass has probability at most `n_v · p^{-r}` per part. The
    /// generators are still checked exactly. One-sided: a failure is
    /// certain.
    pub verify_random: u32,
    /// Queue priority: products of a source row with `nnz` terms and leading
    /// degree `d` wait in bucket `1 + ⌊log₂ nnz⌋ + deg_weight · d`; the lowest
    /// bucket is served first, last in first out. 0 is v1's sparsest-first;
    /// 64 or more is lowest degree first, sparsest first among equals.
    pub deg_weight: usize,
    /// Store row tails in the coordinates of the columns that were not
    /// pivots at the last interreduction (an "epoch") and reduce in an
    /// accumulator of that size ([`Echelon`]). Off: one epoch, every
    /// column, which is v2 as it was. Same reductions either way.
    pub np_epochs: bool,
    /// Phase 0 of a batch at once, by tiles of epoch columns, when its
    /// work is at least `sweep_ratio` multiply-adds per accumulator entry
    /// and the accumulators take at most `sweep_max_words` words
    /// ([`reduce_products`]). Same reductions either way.
    pub sweep: bool,
    pub sweep_ratio: u64,
    pub sweep_tile_bytes: usize,
    pub sweep_max_words: usize,
    /// After a swept phase 0, run the cascade of the whole batch by tiles
    /// of epoch columns too ([`cascade_tiled`]) instead of one product at
    /// a time. Same reductions, same counts, same stored rows either way.
    pub tiled_cascade: bool,
    /// Reduce the rows of an interreduction block together by the tiled
    /// cascade ([`reduce_tails_tiled`]) instead of one row at a time with
    /// the bitmap. Same rows, same counts. Off: on a 4-core host the
    /// per-row bitmap path was faster for these sparse tails.
    pub tiled_interreduce: bool,
    /// Skip products proved in advance to lie in the final span
    /// (`research/hky_engine_skip_20261118/PROOF.md`, "lead cover"). Fix an
    /// order κ on the variables whose products are formed. When a product
    /// `x_a · s` (a projection of it, with the symmetry) of a row `s` of
    /// degree `d − 1 ≤ c − 2` is formed and its leading column `ℓ` has
    /// degree `d`, the column `ℓ` is *covered* with `κ(a)`; a queued
    /// product `x_b · r` of a row `r` whose leading column is covered with
    /// some `κ(a) < κ(b)` is not formed. The space is the same; counters
    /// differ. Faults 6 and 7 are negative controls that skip products the
    /// proof does not cover.
    pub skip: bool,
    /// The order κ: 0 ascending variable index, 1 descending.
    pub skip_order: u8,
    /// Witnesses at insertion (PROOF.md §2.1–2.3): when a row of degree
    /// at most `c − 2` is inserted, the top-degree parts of its products by
    /// every variable cover (1) their own leading columns, or (2) the
    /// leading columns of the labelled spans they generate (`Witness`;
    /// more covers, more work). 0: only the covers of formed products.
    pub skip_witness: u8,
    /// Witness vectors are inserted only for variables with κ below this
    /// (a cover κ₀ only lets the variables above κ₀ skip, so large labels
    /// buy little); 0 means no limit. Fewer inserts only cover less.
    pub skip_witness_max: u16,
    /// Append one JSON line per batch and per interreduction to this file.
    pub trace: Option<String>,
    /// Checkpoint/resume and basis export (`hky_closure_io`); off by
    /// default. Never changes the schedule or the result.
    pub io: crate::cryptanalysis::hky_closure_io::IoOptions,
    /// Width of the stored coefficients and accumulators (`hky_coef`):
    /// `Auto` takes `u16` coefficients with `u32` accumulators when
    /// `p ≤ 46340` and `u32`/`u64` otherwise. Same reductions, same
    /// counts, same rows either way; half the bytes on the 16-bit path.
    pub elem: Elem,
}

impl Default for Fast2Options {
    fn default() -> Self {
        Fast2Options {
            symmetry: None,
            symmetry_more: Vec::new(),
            batch_min: 32,
            batch_max: 256,
            target_pivots: 32,
            interreduce: 0.25,
            interreduce_min: 256,
            interreduce_block: 256,
            rebucket: true,
            par_second: true,
            bitmap: true,
            dense_num: 1,
            dense_den: 3,
            fault: 0,
            verify_closed: false,
            verify_random: 0,
            deg_weight: 1,
            np_epochs: true,
            sweep: true,
            sweep_ratio: 4,
            sweep_tile_bytes: 1 << 20,
            sweep_max_words: 1 << 28,
            tiled_cascade: true,
            tiled_interreduce: false,
            skip: false,
            skip_order: 1,
            skip_witness: 1,
            skip_witness_max: 0,
            trace: None,
            io: Default::default(),
            elem: Elem::Auto,
        }
    }
}

/// Timers and counts of one closure.
#[derive(Clone, Debug, Default)]
pub struct Fast2Stats {
    pub symmetry: String,
    pub part_cols: Vec<u64>,
    pub part_rank: Vec<u64>,
    pub setup_s: f64,
    /// Parallel sections: products and reduction against the echelon.
    pub parallel_s: f64,
    /// The second pass (its parallel rounds included) and insertion.
    pub second_s: f64,
    /// Of `second_s`, the part spent on the calling thread alone.
    pub serial_s: f64,
    pub interreduce_s: f64,
    pub batches: u64,
    pub rounds: u64,
    pub interreductions: u64,
    /// Multiply-adds: all, and those of the interreductions and of the
    /// second pass (both included in the total).
    pub muladds: u64,
    pub interreduce_muladds: u64,
    pub second_muladds: u64,
    /// Products reduced, how many reduced to zero, reducer rows used.
    pub products: u64,
    pub zero: u64,
    pub reducers: u64,
    /// Multiply-adds against the rows of the epoch's pivots (phase 0 of the
    /// reduction), and those spent on products that reduced to zero.
    pub core_muladds: u64,
    pub zero_muladds: u64,
    /// Batches whose phase 0 ran as a sweep.
    pub swept_batches: u64,
    /// Of `parallel_s`: forming the products; the sweep's planning and
    /// tiles; the cascade (or the whole reduction when not swept).
    pub form_s: f64,
    pub sweep_s: f64,
    pub cascade_s: f64,
    /// Work actually done by the reductions of the main loop (the sweep,
    /// the cascade, the second pass, the interreduction): words of dense
    /// tails through the SIMD kernel (zeros included) and terms of sparse
    /// tails applied one by one. `muladds` counts non-zeros.
    pub dense_words: u64,
    pub sparse_terms: u64,
    /// [`Fast2Options::verify_closed`]: reductions checked, how many were
    /// not zero (0 = closed), seconds.
    pub verify_products: u64,
    pub verify_nonzero: u64,
    pub verify_s: f64,
    /// Multiply-adds and reducer rows of the closedness check (not in
    /// `muladds`).
    pub verify_muladds: u64,
    pub verify_reducers: u64,
    /// Bytes of the stored rows at the end (per sparse term the size of a
    /// `(u32, C)` pair, per dense word the size of `C`: 8 and 4 on the
    /// 32-bit path, 8 and 2 on the 16-bit path), and of the sweep's
    /// accumulators (8 or 4 per entry).
    pub final_row_bytes: u64,
    pub sweep_bytes: u64,
    /// [`Fast2Options::skip`]: product items (row × variable) queued, and
    /// of those, served without being formed; columns covered at the end.
    pub skip_on: bool,
    pub queued_items: u64,
    pub skipped_items: u64,
    pub covered_cols: u64,
    /// Analysis (not checkpointed): items served that the criterion covers
    /// (formed only when the skip is off), and their multiply-adds; and
    /// multiply-adds and products by source class `2 · degree + covered`
    /// (31: generator rows).
    pub coverable_items: u64,
    /// Witness spaces: multiply-adds, seconds, rows at the end.
    pub witness_muladds: u64,
    pub witness_s: f64,
    /// Unused (0); and the rounds of `Witness::insert_batch`.
    pub witness_seq_s: f64,
    /// Covered columns by degree and κ: entry `d · (m + 1) + κ` (m the
    /// number of κ values; entry `d · (m + 1) + m` unused), at the end (or
    /// at a budget stop). And the rank (pivots) by degree.
    pub cover_hist: Vec<u64>,
    pub rank_by_deg: Vec<u64>,
    pub witness_survivors: u64,
    pub witness_rows: u64,
    pub coverable_ops: u64,
    pub ops_by_src: Vec<u64>,
    pub prods_by_src: Vec<u64>,
    pub dense_rows: u64,
    pub sparse_rows: u64,
    pub stored_words: u64,
    /// The largest `stored_words` seen (before an interreduction).
    pub peak_words: u64,
    pub threads: usize,
    pub simd: &'static str,
    /// The coefficient width used: `"u16"` or `"u32"` (`hky_coef`).
    pub elem: &'static str,
    /// What `hky_closure_io` did: checkpoints written, the resume source,
    /// the exported basis.
    pub io: crate::cryptanalysis::hky_closure_io::IoReport,
}

/// The echelon of one part.
///
/// **Stored rows are in epoch coordinates** (`research/hky_engine_opt_20261118/`):
/// a row's leading column is a column of the part, but its tail is written
/// in the coordinates of `np_cols`, the columns that were not pivots at the
/// last interreduction (the "epoch"; before the first interreduction every
/// column). Right after an interreduction every stored row has no pivot
/// column in its tail, so a tail lives in the non-pivot columns; a row
/// inserted later is reduced against every pivot, so its tail does too.
/// Hence every tail can be written in `np_cols` coordinates, and reducing a
/// product works in an accumulator of `np_cols.len()` entries (the columns
/// not yet solved, `n − rank` late in a closure) instead of `n`.
/// [`Echelon::row_full`] gives a row back in the part's columns.
///
/// - `RowS::Sparse(v)`: `v[0] = (lead, 1)` with `lead` a column of the part;
///   `v[1..]` are `(j, x)` with `j` an index into `np_cols`, ascending.
/// - `RowS::Dense { lead, v, nnz }`: `v[0] = 1`; `v[1 + i]` is the
///   coefficient of `np_cols[s + i]`, `s = np_start(lead)` (the first epoch
///   column after `lead`), up to the last epoch column.
///
/// Checkpoint state: `pivot`, `rows` and `np_cols` (`of_col` is derived:
/// [`Echelon::with_epoch`]).
pub(super) struct Echelon<C: Coef> {
    pub(super) pivot: Vec<u32>,
    pub(super) rows: Vec<RowS<C>>,
    /// The non-pivot columns of the epoch, ascending.
    pub(super) np_cols: Vec<u32>,
    /// Column of the part → its index in `np_cols`, or `NONE` (a pivot
    /// column of the epoch). Derived from `np_cols`.
    pub(super) of_col: Vec<u32>,
}

/// Every piece of state the main loop carries from one batch to the next.
/// A checkpoint is exactly this struct (`hky_closure_io` serialises it);
/// state added to the loop must be added here, or resume is not exact.
/// Each `Echelon` is saved as `pivot` (derived from the rows), `rows` and
/// `np_cols`, and rebuilt with [`Echelon::with_epoch`].
pub(super) struct ClosureState<C: Coef> {
    pub(super) ech: Vec<Echelon<C>>,
    pub(super) queue: Vec<Vec<Item>>,
    pub(super) rows_reduced: u64,
    pub(super) contains_one: bool,
    pub(super) yield_q16: u64,
    pub(super) fresh_since_ir: usize,
    pub(super) rank_at_ir: usize,
    /// The counters of `Fast2Stats` (timers included, so they accumulate
    /// across restarts).
    pub(super) stats: Fast2Stats,
    /// Wall seconds of the closure before this process (restarts).
    pub(super) elapsed_before_s: f64,
    /// [`Fast2Options::skip`]: per part and column, the smallest κ that
    /// covers it ([`NO_COVER`]: none). Empty when the skip is off.
    pub(super) cover: Vec<Vec<u16>>,
}

/// A column no formed product covers ([`Fast2Options::skip`]).
pub(super) const NO_COVER: u16 = u16::MAX;

/// PROOF.md, the witness spaces of one part: a semi-echelon basis (distinct
/// leading columns, monic) of homogeneous vectors, each with a label κ,
/// such that for every κ the rows with label ≤ κ are a basis of `E_κ`, the
/// span of the vectors inserted with label ≤ κ. The leading columns of
/// `E_κ` are then exactly those of its rows, so the label of the row at a
/// column is the least κ whose space has that leading column.
pub(super) struct Witness {
    pub(super) pivot: Vec<u32>,
    pub(super) rows: Vec<Row>,
    pub(super) label: Vec<u16>,
}

impl Witness {
    pub(super) fn new(n: usize) -> Self {
        Witness {
            pivot: vec![NONE; n],
            rows: Vec::new(),
            label: Vec::new(),
        }
    }

    /// `v` minus rows of label ≤ `k`, reduced at its lead while the row
    /// there has label ≤ `k` (read-only: many in parallel before
    /// the placement in [`Witness::insert_batch`], which does the rest). The
    /// result stays in E_k.
    /// `acc` is a zeroed scratch of at least the part's columns (left zeroed).
    pub(super) fn prereduce<C: Coef>(
        &self,
        v: &Row,
        k: u16,
        p: u64,
        acc: &mut [C::Acc],
    ) -> (Row, u64) {
        let mut ops = 0u64;
        let Some(&(first, _)) = v.first() else {
            return (Vec::new(), 0);
        };
        let p2 = C::acc_from_u64(p * p);
        let zero = C::Acc::default();
        let mut hi = 0usize;
        for &(j, x) in v {
            acc[j as usize] = C::acc_from_u64(u64::from(x));
            hi = hi.max(j as usize);
        }
        let mut j = first as usize;
        loop {
            while j <= hi && C::acc_to_u64(acc[j]).is_multiple_of(p) {
                acc[j] = zero;
                j += 1;
            }
            if j > hi {
                return (Vec::new(), ops);
            }
            let x = C::acc_to_u64(acc[j]) % p;
            let ri = self.pivot[j];
            if ri == NONE || self.label[ri as usize] > k {
                let mut r: Row = Vec::new();
                for (jj, a) in acc.iter_mut().enumerate().take(hi + 1).skip(j) {
                    let y = C::acc_to_u64(std::mem::take(a)) % p;
                    if y != 0 {
                        r.push((jj as u32, y as u32));
                    }
                }
                return (r, ops);
            }
            let nf = C::acc_from_u64(p - x);
            let row = &self.rows[ri as usize];
            for &(c, y) in row {
                let a = &mut acc[c as usize];
                *a = C::lazy_add(*a, nf, C::from_u32(y), p2);
                hi = hi.max(c as usize);
            }
            ops += row.len() as u64;
            acc[j] = zero;
        }
    }

    /// Inserts a batch of `(label, vector)` by parallel rounds (as the
    /// engine's second pass): every candidate is reduced in parallel against
    /// the rows of label ≤ its own; for each leading column the survivor
    /// of smallest label (first among equals) is placed — at a free column,
    /// or in place of a row of larger label, which then goes on, minus the
    /// new row, with its own label; the others go to the next round.
    /// Every placement keeps the witness invariant (W) of PROOF.md §2.3: a
    /// row placed at column ℓ with label k is a combination of inserted
    /// vectors of label ≤ k with lead ℓ.
    fn insert_batch<C: Coef>(
        &mut self,
        mut cands: Vec<(u16, Row)>,
        p: u64,
        pool: &Pool<C>,
        set: &mut impl FnMut(u32, u16),
    ) -> (u64, u64) {
        let (mut ops, mut rounds) = (0u64, 0u64);
        while !cands.is_empty() {
            rounds += 1;
            let me = &*self;
            let pre: Vec<(u16, Row, u64)> = cands
                .par_iter()
                .with_max_len(4)
                .map(|(k, v)| {
                    let (r, o) = pool.with(|sc| me.prereduce::<C>(v, *k, p, &mut sc.acc));
                    (*k, r, o)
                })
                .collect();
            cands = Vec::new();
            // winner per leading column: smallest label, first among equals
            let mut best: std::collections::HashMap<u32, usize> = std::collections::HashMap::new();
            let mut surv: Vec<(u16, Row)> = Vec::new();
            for (k, r, o) in pre {
                ops += o;
                if r.is_empty() {
                    continue;
                }
                let i = surv.len();
                let lead = r[0].0;
                surv.push((k, r));
                match best.get(&lead) {
                    Some(&b) if surv[b].0 <= k => {}
                    _ => {
                        best.insert(lead, i);
                    }
                }
            }
            let winners: std::collections::HashSet<usize> = best.values().copied().collect();
            for (i, (k, mut r)) in surv.into_iter().enumerate() {
                if !winners.contains(&i) {
                    cands.push((k, r));
                    continue;
                }
                let lead = r[0].0 as usize;
                normalise(&mut r, p);
                let ri = self.pivot[lead];
                if ri == NONE {
                    self.pivot[lead] = self.rows.len() as u32;
                    self.rows.push(r);
                    self.label.push(k);
                    set(lead as u32, k);
                } else {
                    // held by a larger label (prereduce stopped there)
                    let ri = ri as usize;
                    debug_assert!(self.label[ri] > k);
                    let old = std::mem::replace(&mut self.rows[ri], r);
                    let ol = std::mem::replace(&mut self.label[ri], k);
                    set(lead as u32, k);
                    let mut rest: Row = Vec::new();
                    ops += sub_monic(&old, &self.rows[ri], p, &mut rest);
                    if !rest.is_empty() {
                        cands.push((ol, rest));
                    }
                }
            }
        }
        (ops, rounds)
    }
}

fn cover_hist(cover: &[Vec<u16>], space: &Space, c: u32, kappa: &[u16]) -> Vec<u64> {
    let m = kappa.iter().filter(|&&k| k != NO_COVER).count();
    let mut h = vec![0u64; (c as usize + 1) * (m + 1)];
    for (cv, part) in cover.iter().zip(&space.parts) {
        for (col, &k) in cv.iter().enumerate() {
            if k != NO_COVER {
                h[part.deg[col] as usize * (m + 1) + (k as usize).min(m)] += 1;
            }
        }
    }
    h
}

fn rank_by_deg<C: Coef>(ech: &[Echelon<C>], space: &Space, c: u32) -> Vec<u64> {
    let mut r = vec![0u64; c as usize + 1];
    for (e, part) in ech.iter().zip(&space.parts) {
        for (col, &pv) in e.pivot.iter().enumerate() {
            if pv != NONE {
                r[part.deg[col] as usize] += 1;
            }
        }
    }
    r
}

/// `out = a − b` for two rows monic at the same leading column (sparse,
/// ascending, zeros dropped).
fn sub_monic(a: &Row, b: &Row, p: u64, out: &mut Row) -> u64 {
    out.clear();
    let (mut i, mut j) = (0, 0);
    while i < a.len() || j < b.len() {
        let ca = a.get(i).map_or(u32::MAX, |t| t.0);
        let cb = b.get(j).map_or(u32::MAX, |t| t.0);
        if ca < cb {
            out.push(a[i]);
            i += 1;
        } else if cb < ca {
            out.push((cb, (p - u64::from(b[j].1)) as u32));
            j += 1;
        } else {
            let z = (u64::from(a[i].1) + p - u64::from(b[j].1)) % p;
            if z != 0 {
                out.push((ca, z as u32));
            }
            i += 1;
            j += 1;
        }
    }
    b.len() as u64
}

/// PROOF.md: the product by a variable of order `kb` of a row with leading
/// column `lead` (of `part`) lies in the final span, because `lead` is
/// covered with a smaller order. Fault 6 (negative control) also accepts
/// an equal order, fault 8 any order; the proof covers neither.
fn covered(cover: &[Vec<u16>], part: u8, lead: u32, kb: u16, fault: u8) -> bool {
    let Some(x) = cover.get(part as usize).and_then(|v| v.get(lead as usize)) else {
        return false;
    };
    *x != NO_COVER && (*x < kb || (fault == 6 && *x == kb) || fault == 8)
}

struct Scratch<C: Coef> {
    acc: Vec<C::Acc>,
    bm: Vec<u64>,
}

#[derive(Clone, Copy)]
struct Ctx<C: Coef> {
    p: u64,
    /// `p²` as an accumulator value (`p² − 1` under fault 2).
    p2: C::Acc,
    barrett_m: u64,
    simd: Simd,
    bitmap: bool,
}

/// Counts of one reduction.
#[derive(Clone, Copy, Default)]
struct Red {
    ops: u64,
    nred: u32,
    /// Of `ops`, those of phase 0 (rows of the epoch's pivots).
    ops0: u64,
    /// Work actually done: words of dense tails passed to the SIMD kernel
    /// (zeros included; `ops` counts non-zeros) and terms of sparse tails
    /// applied one by one. Not part of any decision.
    dense_words: u64,
    sparse_terms: u64,
}

impl<C: Coef> Echelon<C> {
    /// An empty echelon of `n` columns (the identity epoch).
    fn new(n: usize) -> Self {
        Self::with_epoch(vec![NONE; n], Vec::new(), (0..n as u32).collect())
    }

    /// An echelon from its checkpointed parts (`of_col` rebuilt).
    pub(super) fn with_epoch(pivot: Vec<u32>, rows: Vec<RowS<C>>, np_cols: Vec<u32>) -> Self {
        let mut of_col = vec![NONE; pivot.len()];
        for (j, &c) in np_cols.iter().enumerate() {
            of_col[c as usize] = j as u32;
        }
        Echelon {
            pivot,
            rows,
            np_cols,
            of_col,
        }
    }

    /// Index in `np_cols` of the first epoch column after column `lead`.
    #[inline]
    fn np_start(&self, lead: u32) -> usize {
        self.np_cols.partition_point(|&c| c <= lead)
    }

    /// The tail of a stored row (after its leading column), in the part's
    /// columns, ascending.
    fn tail_full(&self, row: &RowS<C>) -> Row {
        match row {
            RowS::Sparse(r) => r[1..]
                .iter()
                .map(|&(j, x)| (self.np_cols[j as usize], x.to_u32()))
                .collect(),
            RowS::Dense { lead, v, nnz } => {
                let s = self.np_start(*lead);
                let mut t = Vec::with_capacity(*nnz as usize);
                for (i, &x) in v[1..].iter().enumerate() {
                    if !x.is_zero() {
                        t.push((self.np_cols[s + i], x.to_u32()));
                    }
                }
                t
            }
        }
    }

    /// Stored row `ri` in the part's columns (monic, ascending).
    pub(super) fn row_full(&self, ri: usize) -> Row {
        let row = &self.rows[ri];
        let mut out = Vec::with_capacity(row.nnz());
        out.push((lead_of(row), 1));
        out.extend(self.tail_full(row));
        out
    }

    /// [`Echelon::row_full`] as a sparse stored row of the identity epoch
    /// (every column an epoch column), for [`verify_closed`].
    fn row_full_stored(&self, ri: usize) -> RowS<C> {
        RowS::Sparse(
            self.row_full(ri)
                .into_iter()
                .map(|(c, x)| (c, C::from_u32(x)))
                .collect(),
        )
    }

    /// A monic row in the part's columns whose tail has no pivot column of
    /// the epoch, as a sparse stored row.
    fn to_epoch(&self, r: &[(u32, u32)]) -> RowS<C> {
        let mut v: Vec<(u32, C)> = Vec::with_capacity(r.len());
        v.push((r[0].0, C::from_u32(r[0].1)));
        for &(c, x) in &r[1..] {
            let j = self.of_col[c as usize];
            assert!(
                j != NONE,
                "hky_fp_tower_fast2: a tail meets a pivot of the epoch"
            );
            v.push((j, C::from_u32(x)));
        }
        RowS::Sparse(v)
    }

    /// Storage form of a sparse stored row (dense when
    /// `nnz · den > span · num`, `span` the epoch columns from the lead on).
    fn densify(&self, row: RowS<C>, num: usize, den: usize) -> RowS<C> {
        let RowS::Sparse(r) = row else {
            return row;
        };
        let lead = r[0].0;
        let s = self.np_start(lead);
        let m = self.np_cols.len();
        let span = 1 + m - s;
        if r.len() * den > span * num {
            let mut v = vec![C::default(); span];
            v[0] = C::from_u32(1);
            for &(j, x) in &r[1..] {
                v[1 + j as usize - s] = x;
            }
            RowS::Dense {
                lead,
                v,
                nnz: r.len() as u32,
            }
        } else {
            let mut r = r;
            r.shrink_to_fit();
            RowS::Sparse(r)
        }
    }

    /// Starts a new epoch: the epoch columns that have become pivots are
    /// dropped and every row's tail is rewritten in the new coordinates.
    /// Every tail must be free of pivot columns (true right after an
    /// interreduction); otherwise this panics.
    fn new_epoch(&mut self, num: usize, den: usize, fault: u8) {
        let pivot = &self.pivot;
        let old: &[u32] = &self.np_cols;
        let mut remap = vec![NONE; old.len()];
        let mut np_new: Vec<u32> = Vec::with_capacity(old.len());
        for (j, &c) in old.iter().enumerate() {
            if pivot[c as usize] == NONE {
                remap[j] = np_new.len() as u32;
                np_new.push(c);
            }
        }
        let m_new = np_new.len();
        let start_new = |lead: u32| np_new.partition_point(|&c| c <= lead);
        let start_old = |lead: u32| old.partition_point(|&c| c <= lead);
        let rows = std::mem::take(&mut self.rows);
        let rows: Vec<RowS<C>> = rows
            .into_par_iter()
            .with_min_len(64)
            .map(|row| {
                let lead = lead_of(&row);
                let mut t: Vec<(u32, C)> = Vec::with_capacity(row.nnz());
                t.push((lead, C::from_u32(1)));
                let mut put = |j: usize, x: C| {
                    let nj = remap[j];
                    assert!(
                        nj != NONE,
                        "hky_fp_tower_fast2: new epoch: a tail meets a pivot"
                    );
                    t.push((nj, x));
                };
                match &row {
                    RowS::Sparse(r) => {
                        for &(j, x) in &r[1..] {
                            put(j as usize, x);
                        }
                    }
                    RowS::Dense { v, .. } => {
                        let s = start_old(lead);
                        for (i, &x) in v[1..].iter().enumerate() {
                            if !x.is_zero() {
                                put(s + i, x);
                            }
                        }
                    }
                }
                drop(row);
                if fault == 4 && t.len() > 2 {
                    t.pop();
                }
                let s = start_new(lead);
                let span = 1 + m_new - s;
                if t.len() * den > span * num {
                    let mut v = vec![C::default(); span];
                    v[0] = C::from_u32(1);
                    for &(j, x) in &t[1..] {
                        v[1 + j as usize - s] = x;
                    }
                    RowS::Dense {
                        lead,
                        v,
                        nnz: t.len() as u32,
                    }
                } else {
                    t.shrink_to_fit();
                    RowS::Sparse(t)
                }
            })
            .collect();
        self.rows = rows;
        self.np_cols = np_new;
        self.of_col.iter_mut().for_each(|x| *x = NONE);
        for (j, &c) in self.np_cols.iter().enumerate() {
            self.of_col[c as usize] = j as u32;
        }
    }

    /// `acc[tail] += f · tail` of a stored row, in epoch coordinates.
    /// Returns the last index touched; marks the bitmap when `mark`.
    #[inline]
    fn apply(
        &self,
        cx: &Ctx<C>,
        row: &RowS<C>,
        f: C::Acc,
        acc: &mut [C::Acc],
        bm: &mut [u64],
        mark: bool,
        red: &mut Red,
    ) -> usize {
        let p2 = cx.p2;
        match row {
            RowS::Sparse(r) => {
                red.sparse_terms += (r.len() - 1) as u64;
                if mark {
                    for &(j, x) in &r[1..] {
                        let i = j as usize;
                        acc[i] = C::lazy_add(acc[i], f, x, p2);
                        bm[i >> 6] |= 1u64 << (j & 63);
                    }
                } else {
                    for &(j, x) in &r[1..] {
                        let i = j as usize;
                        acc[i] = C::lazy_add(acc[i], f, x, p2);
                    }
                }
                if r.len() > 1 {
                    r[r.len() - 1].0 as usize
                } else {
                    0
                }
            }
            RowS::Dense { lead, v, .. } => {
                let s = self.np_start(*lead);
                red.dense_words += (v.len() - 1) as u64;
                if v.len() > 1 {
                    C::axpy_dense(cx.simd, &mut acc[s..s + v.len() - 1], &v[1..], f, p2);
                    s + v.len() - 2
                } else {
                    0
                }
            }
        }
    }

    /// Eliminates every pivot column from `r` (the part's columns, ascending,
    /// values below `p`), following the cascade, and appends the remaining
    /// terms (the part's columns, ascending, not normalised) to `out`.
    ///
    /// Phase 0: a term of `r` at a pivot column of the epoch is final (no
    /// stored tail has such a column), so its row is subtracted at once; the
    /// other terms go to the accumulator. Then the cascade over the
    /// accumulator in epoch coordinates, against the rows inserted since the
    /// epoch (their leads are epoch columns), as v2: a bitmap while sparse,
    /// then a scan. The result is the unique vector of `r + span(rows)` that
    /// is zero at every pivot column, as before; the rows subtracted and
    /// their factors are the same, so the multiply-adds are counted alike.
    fn eliminate(
        &self,
        cx: &Ctx<C>,
        r: &[(u32, u32)],
        s: &mut Scratch<C>,
        out: &mut Row,
    ) -> Red {
        let (p, bm_) = (cx.p, cx.barrett_m);
        let m = self.np_cols.len();
        let mut red = Red::default();
        if r.is_empty() {
            return red;
        }
        let acc = &mut s.acc[..m];
        let bm = &mut s.bm;
        let zero = C::Acc::default();
        // first epoch index touched, and the shape of phase 0
        let mut first = usize::MAX;
        let mut last = 0usize;
        let mut core = false;
        for &(col, _) in r {
            let j = self.of_col[col as usize];
            if j != NONE {
                first = first.min(j as usize);
                last = last.max(j as usize);
            } else {
                core = true;
                let piv = self.pivot[col as usize];
                assert!(
                    piv != NONE,
                    "hky_fp_tower_fast2: a column is neither in the epoch nor a pivot"
                );
                match &self.rows[piv as usize] {
                    RowS::Sparse(rr) => {
                        if rr.len() > 1 {
                            first = first.min(rr[1].0 as usize);
                        }
                    }
                    RowS::Dense { v, .. } => {
                        if v.len() > 1 {
                            first = first.min(self.np_start(col));
                        }
                    }
                }
            }
        }
        if first == usize::MAX {
            // only pivot columns whose rows have no tail: r reduces to 0
            for &(col, x) in r {
                let v = u64::from(x) % p;
                if v != 0 {
                    let piv = self.pivot[col as usize];
                    red.nred += 1;
                    red.ops += self.rows[piv as usize].nnz() as u64;
                    red.ops0 += self.rows[piv as usize].nnz() as u64;
                }
            }
            return red;
        }
        let span = m - first;
        let budget = (span / 4) as u64;
        let mut marking = cx.bitmap && r.len() * 8 < span;
        let marked = marking;
        for &(col, x) in r {
            let j = self.of_col[col as usize];
            if j != NONE {
                acc[j as usize] = C::acc_from_u64(u64::from(x));
                if marking {
                    bm[j as usize >> 6] |= 1u64 << (j & 63);
                }
            }
        }
        if core {
            for &(col, x) in r {
                if self.of_col[col as usize] != NONE {
                    continue;
                }
                let v = u64::from(x) % p;
                if v == 0 {
                    continue;
                }
                let row = &self.rows[self.pivot[col as usize] as usize];
                red.nred += 1;
                red.ops += row.nnz() as u64;
                red.ops0 += row.nnz() as u64;
                if matches!(row, RowS::Dense { .. }) {
                    marking = false;
                }
                let l = self.apply(cx, row, C::acc_from_u64(p - v), acc, bm, marking, &mut red);
                last = last.max(l);
                if marking && red.ops > budget {
                    marking = false;
                }
            }
        }
        let mut ci = first;
        if marking {
            // Phase A: follow the bitmap while the reduction is sparse.
            let mut w = ci >> 6;
            let mut switched = false;
            'a: loop {
                let mut word = bm[w];
                while word == 0 {
                    w += 1;
                    if w > last >> 6 {
                        break 'a;
                    }
                    word = bm[w];
                }
                ci = (w << 6) | word.trailing_zeros() as usize;
                bm[w] = word & (word - 1);
                let raw = acc[ci];
                if C::acc_is_zero(raw) {
                    continue;
                }
                acc[ci] = zero;
                let v = C::mod_p(raw, p, bm_);
                if v == 0 {
                    continue;
                }
                let col = self.np_cols[ci];
                let piv = self.pivot[col as usize];
                if piv == NONE {
                    out.push((col, v as u32));
                    continue;
                }
                let row = &self.rows[piv as usize];
                red.nred += 1;
                red.ops += row.nnz() as u64;
                let dense = matches!(row, RowS::Dense { .. });
                let l = self.apply(cx, row, C::acc_from_u64(p - v), acc, bm, !dense, &mut red);
                last = last.max(l);
                if dense || red.ops > budget {
                    switched = true;
                }
                if switched {
                    for x in &mut bm[w..=last >> 6] {
                        *x = 0;
                    }
                    ci += 1;
                    break 'a;
                }
            }
            if !switched {
                return red;
            }
        } else if marked {
            // phase 0 stopped marking: clear what it marked
            for x in &mut bm[first >> 6..=last >> 6] {
                *x = 0;
            }
        }
        // Phase B: the scan.
        self.scan(cx, acc, ci, last, &mut red, out);
        red
    }

    /// The cascade by a scan of `acc[ci..=last]` (epoch coordinates), against
    /// the rows of the pivots inserted since the epoch; leaves `acc` zero
    /// there and appends the other terms (the part's columns) to `out`.
    fn scan(
        &self,
        cx: &Ctx<C>,
        acc: &mut [C::Acc],
        mut ci: usize,
        mut last: usize,
        red: &mut Red,
        out: &mut Row,
    ) {
        let (p, bm_) = (cx.p, cx.barrett_m);
        let zero = C::Acc::default();
        while ci <= last {
            let raw = acc[ci];
            if C::acc_is_zero(raw) {
                ci += 1;
                continue;
            }
            acc[ci] = zero;
            let v = C::mod_p(raw, p, bm_);
            if v == 0 {
                ci += 1;
                continue;
            }
            let col = self.np_cols[ci];
            let piv = self.pivot[col as usize];
            if piv == NONE {
                out.push((col, v as u32));
                ci += 1;
                continue;
            }
            let row = &self.rows[piv as usize];
            red.nred += 1;
            red.ops += row.nnz() as u64;
            let l = self.apply(cx, row, C::acc_from_u64(p - v), acc, &mut [], false, red);
            last = last.max(l);
            ci += 1;
        }
    }

    /// A row reduced against the echelon and made monic (empty if zero),
    /// in the part's columns.
    fn reduce(&self, cx: &Ctx<C>, r: &[(u32, u32)], s: &mut Scratch<C>) -> (Row, Red) {
        let mut out = Vec::new();
        let mut red = self.eliminate(cx, r, s, &mut out);
        red.ops += normalise(&mut out, cx.p);
        (out, red)
    }

    /// Whether a stored row has a pivot column after its leading one.
    fn tail_meets_pivot(&self, row: &RowS<C>) -> bool {
        match row {
            RowS::Sparse(r) => r[1..]
                .iter()
                .any(|&(j, _)| self.pivot[self.np_cols[j as usize] as usize] != NONE),
            RowS::Dense { lead, v, .. } => {
                let s = self.np_start(*lead);
                v[1..]
                    .iter()
                    .zip(&self.np_cols[s..])
                    .any(|(&x, &c)| !x.is_zero() && self.pivot[c as usize] != NONE)
            }
        }
    }

    /// A monic stored row with every pivot column of its tail eliminated,
    /// in the part's columns.
    fn reduce_tail(&self, cx: &Ctx<C>, row: &RowS<C>, s: &mut Scratch<C>) -> (Row, Red) {
        let tail = self.tail_full(row);
        let mut out: Row = Vec::with_capacity(row.nnz());
        out.push((lead_of(row), 1));
        let red = self.eliminate(cx, &tail, s, &mut out);
        (out, red)
    }
}

fn lead_of<C>(row: &RowS<C>) -> u32 {
    match row {
        RowS::Sparse(r) => r[0].0,
        RowS::Dense { lead, .. } => *lead,
    }
}

pub(super) enum Item {
    Row(u8, Row),
    Prod { part: u8, row: u32, var: u16 },
}

/// What the parallel section returns for one queue item.
struct ItemOut {
    cands: Vec<(u8, Row)>,
    ops: u64,
    nred: u64,
    formed: u32,
    prod_nnz: u64,
    src_deg: u8,
    src_age: u64,
    src_nnz: u64,
    max_task: u64,
    /// Phase-0 multiply-adds; multiply-adds of products that reduced to 0.
    ops0: u64,
    zero_ops: u64,
    dense_words: u64,
    sparse_terms: u64,
    /// Tracing only: the epoch pivot rows the products need (part << 32 | row).
    core: Vec<u64>,
    /// Source class (`2 · degree + covered`, 31 for a generator row), and
    /// the covers this item's products give (part, column, κ).
    cls: u8,
    coverable: bool,
    covers: Vec<(u8, u32, u16)>,
}

struct Pool<C: Coef>(Vec<Mutex<Scratch<C>>>);

impl<C: Coef> Pool<C> {
    fn new(n: usize) -> Self {
        let k = rayon::current_num_threads() + 1;
        Pool(
            (0..k)
                .map(|_| {
                    Mutex::new(Scratch {
                        acc: vec![C::Acc::default(); n],
                        bm: vec![0u64; n / 64 + 2],
                    })
                })
                .collect(),
        )
    }
    fn with<T>(&self, f: impl FnOnce(&mut Scratch<C>) -> T) -> T {
        let i = rayon::current_thread_index().map_or(self.0.len() - 1, |i| i % (self.0.len() - 1));
        let mut g = self.0[i].lock().unwrap_or_else(|e| e.into_inner());
        f(&mut g)
    }
}

/// A raw pointer that parallel sections share; every use writes a range no
/// other task writes (see [`reduce_products`]).
struct SharedMut<A>(*mut A);
impl<A> Clone for SharedMut<A> {
    fn clone(&self) -> Self {
        *self
    }
}
impl<A> Copy for SharedMut<A> {}
// SAFETY: the tasks that receive a copy write disjoint index ranges.
unsafe impl<A> Send for SharedMut<A> {}
unsafe impl<A> Sync for SharedMut<A> {}
impl<A> SharedMut<A> {
    #[inline(always)]
    fn ptr(self) -> *mut A {
        self.0
    }
}

/// What phase 0 of one product needs, found without touching memory.
#[derive(Clone, Default)]
struct Plan {
    /// First and last epoch index the reduction writes (`first == usize::MAX`:
    /// none).
    first: usize,
    last: usize,
    /// Rows of the epoch's pivots to subtract, with their factors.
    core: Vec<(u32, u64)>,
    ops0: u64,
}

/// Prefetch hint for the next row segment a tile will read (`research/
/// msum_engine_kernel_20261219`: the sweep is bound by the first read of
/// each row segment; the hardware prefetcher restarts on every short
/// segment). Up to 4 KB, into L2. No effect on any value.
#[inline(always)]
fn prefetch_segment(ptr: *const u8, bytes: usize) {
    #[cfg(target_arch = "x86_64")]
    {
        let mut b = 0usize;
        let end = bytes.min(4096);
        while b < end {
            // SAFETY: a hint; the address is within a live slice the caller
            // will read, and prefetch does not fault on any address anyway.
            unsafe {
                std::arch::x86_64::_mm_prefetch(
                    ptr.add(b) as *const i8,
                    std::arch::x86_64::_MM_HINT_T1,
                )
            };
            b += 64;
        }
    }
    #[cfg(not(target_arch = "x86_64"))]
    {
        let _ = (ptr, bytes);
    }
}

/// The segment of a stored row's tail that lies in epoch indices
/// `[j0, j1)`, as a byte range for [`prefetch_segment`] (`None` if empty).
#[inline]
fn segment_bytes<C: Coef>(e: &Echelon<C>, row: &RowS<C>, j0: usize, j1: usize) -> Option<(*const u8, usize)> {
    match row {
        RowS::Sparse(rr) => {
            let tail = &rr[1..];
            if tail.is_empty() || (tail[0].0 as usize) >= j1 || (tail[tail.len() - 1].0 as usize) < j0
            {
                return None;
            }
            let lo = tail.partition_point(|t| (t.0 as usize) < j0);
            let hi = tail.partition_point(|t| (t.0 as usize) < j1);
            (hi > lo).then(|| (tail[lo..hi].as_ptr() as *const u8, 8 * (hi - lo)))
        }
        RowS::Dense { lead, v, .. } => {
            if v.len() <= 1 {
                return None;
            }
            let s = e.np_start(*lead);
            let a = s.max(j0);
            if a >= j1 {
                return None;
            }
            Some((v[1 + a - s..].as_ptr() as *const u8, 4 * (j1 - a)))
        }
    }
}

/// Timers and work counters [`reduce_products`] reports.
#[derive(Default)]
struct RpStats {
    sweep_s: f64,
    cascade_s: f64,
    dense_words: u64,
    sparse_terms: u64,
}

/// One accumulator of a batch cascade: its range in the shared buffer and
/// what [`Echelon::scan`] keeps per product.
struct CascadeAcc {
    off: usize,
    first: usize,
    last: usize,
    red: Red,
    out: Row,
}

/// The cascade of [`Echelon::scan`] for a batch of accumulators of one
/// part at once, by tiles of epoch columns (`research/msum_engine_kernel_20261219`).
///
/// Per product the scan visits the epoch indices in ascending order and,
/// at a non-zero entry of a column that is a pivot (a row inserted since
/// the epoch, whose tail lies after it), subtracts that row; otherwise the
/// entry is a term of the result. Here the indices are cut into tiles
/// `[j0, j1)` taken in order. For a tile, (D) every (row, factor) pair
/// determined in earlier tiles is applied to the tile's columns only, the
/// rows in the outer loop so that a row's segment is read once for all
/// its users (the sweep's pattern; the users are split in contiguous
/// product chunks, one task each, so no two tasks write one product);
/// then (C) each product, in parallel, scans its own entries of the tile,
/// applies the segment of a hit row that lies inside the tile at once and
/// records the pair for the later tiles. Every product therefore meets
/// exactly the pairs the per-product scan meets, in the same column order,
/// and its result terms come in the same order. The accumulator words are
/// the same too: each lazy addition leaves the canonical residue below
/// `p²`, so the order in which rows are added to an entry does not change
/// its value, and `barrett` sees the same word. The counts (`ops`, `nred`)
/// are per pair, hence equal.
///
/// Tasks of (D) write disjoint products; tasks of (C) write one product
/// each; tiles are sequential, so a tile's writes never overlap.
fn cascade_tiled<C: Coef>(
    e: &Echelon<C>,
    cx: &Ctx<C>,
    base: SharedMut<C::Acc>,
    accs: &mut [CascadeAcc],
    tile_bytes: usize,
) -> (u64, u64) {
    let (p, bm_, p2) = (cx.p, cx.barrett_m, cx.p2);
    let m = e.np_cols.len();
    let k_n = accs.len();
    let work = (AtomicU64::new(0), AtomicU64::new(0));
    if k_n == 0 {
        return (0, 0);
    }
    let lo = accs
        .iter()
        .filter(|a| a.first != usize::MAX)
        .map(|a| a.first)
        .min()
        .unwrap_or(usize::MAX);
    if lo == usize::MAX {
        return (0, 0);
    }
    let w = (tile_bytes / (8 * k_n)).clamp(64, m.max(64));
    let n_chunks = rayon::current_num_threads().clamp(1, k_n);
    let chunk_len = k_n.div_ceil(n_chunks);
    // Determined pairs, per product chunk: a linked list per row
    // (`head[row]` → index in `entries`), and the rows that have one.
    struct Chunk {
        head: Vec<u32>,
        entries: Vec<(u32, u64, u32)>,
        active: Vec<u32>,
    }
    let mut chunks: Vec<Chunk> = (0..n_chunks)
        .map(|_| Chunk {
            head: vec![u32::MAX; e.rows.len()],
            entries: Vec::new(),
            active: Vec::new(),
        })
        .collect();
    // Tail range of a stored row in epoch indices (inclusive), or None.
    let tail_range = |row: &RowS<C>| -> Option<(usize, usize)> {
        match row {
            RowS::Sparse(rr) if rr.len() > 1 => {
                Some((rr[1].0 as usize, rr[rr.len() - 1].0 as usize))
            }
            RowS::Dense { lead, v, .. } if v.len() > 1 => Some((e.np_start(*lead), m - 1)),
            _ => None,
        }
    };
    let mut j0 = lo - lo % w;
    let mut new_pairs: Vec<Vec<(u32, u64)>> = (0..k_n).map(|_| Vec::new()).collect();
    loop {
        let hi = accs.iter().map(|a| a.last).max().unwrap_or(0);
        if j0 > hi || j0 >= m {
            break;
        }
        let j1 = (j0 + w).min(m);
        // (D) the pairs determined so far, on this tile's columns
        let accs_ref = &*accs;
        chunks.par_iter().enumerate().for_each(|(c, ch)| {
            let k_lo = c * chunk_len;
            let k_hi = ((c + 1) * chunk_len).min(k_n);
            if k_lo >= k_hi {
                return;
            }
            let (mut dw, mut st) = (0u64, 0u64);
            for (ai, &row_i) in ch.active.iter().enumerate() {
                let row = &e.rows[row_i as usize];
                if let Some((ptr, bytes)) = ch.active[ai + 1..]
                    .iter()
                    .find_map(|&nr| segment_bytes(e, &e.rows[nr as usize], j0, j1))
                {
                    prefetch_segment(ptr, bytes);
                }
                match row {
                    RowS::Sparse(rr) => {
                        let tail = &rr[1..];
                        if tail.is_empty()
                            || (tail[0].0 as usize) >= j1
                            || (tail[tail.len() - 1].0 as usize) < j0
                        {
                            continue;
                        }
                        let a = tail.partition_point(|t| (t.0 as usize) < j0);
                        let b = tail.partition_point(|t| (t.0 as usize) < j1);
                        let seg = &tail[a..b];
                        let mut i = ch.head[row_i as usize];
                        while i != u32::MAX {
                            let (k, f, next) = ch.entries[i as usize];
                            let o = accs_ref[k as usize].off;
                            st += seg.len() as u64;
                            for &(j, x) in seg {
                                // SAFETY: column j of product k is in this
                                // tile, and k is in this task's chunk.
                                unsafe {
                                    let a = base.ptr().add(o + j as usize);
                                    *a = C::lazy_add(*a, C::acc_from_u64(f), x, p2);
                                }
                            }
                            i = next;
                        }
                    }
                    RowS::Dense { lead, v, .. } => {
                        if v.len() <= 1 {
                            continue;
                        }
                        let s = e.np_start(*lead);
                        let a = s.max(j0);
                        if a >= j1 {
                            continue;
                        }
                        let src = &v[1 + a - s..1 + j1 - s];
                        let mut i = ch.head[row_i as usize];
                        while i != u32::MAX {
                            let (k, f, next) = ch.entries[i as usize];
                            let o = accs_ref[k as usize].off;
                            dw += src.len() as u64;
                            // SAFETY: as above; this tile's columns of product k.
                            let dst = unsafe {
                                std::slice::from_raw_parts_mut(base.ptr().add(o + a), j1 - a)
                            };
                            C::axpy_dense(cx.simd, dst, src, C::acc_from_u64(f), p2);
                            i = next;
                        }
                    }
                }
            }
            work.0.fetch_add(dw, Ordering::Relaxed);
            work.1.fetch_add(st, Ordering::Relaxed);
        });
        // (C) each product's own scan of the tile
        accs.par_iter_mut()
            .zip(new_pairs.par_iter_mut())
            .with_max_len(1)
            .for_each(|(acc, pairs)| {
                if acc.first == usize::MAX || acc.first >= j1 || acc.last < j0 {
                    return;
                }
                // SAFETY: [off, off + m) belongs to this product alone, and
                // (D) has finished.
                let a = unsafe { std::slice::from_raw_parts_mut(base.ptr().add(acc.off), m) };
                let mut ci = acc.first.max(j0);
                while ci < j1 && ci <= acc.last {
                    let raw = a[ci];
                    if C::acc_is_zero(raw) {
                        ci += 1;
                        continue;
                    }
                    a[ci] = C::Acc::default();
                    let v = C::mod_p(raw, p, bm_);
                    if v == 0 {
                        ci += 1;
                        continue;
                    }
                    let col = e.np_cols[ci];
                    let piv = e.pivot[col as usize];
                    if piv == NONE {
                        acc.out.push((col, v as u32));
                        ci += 1;
                        continue;
                    }
                    let row = &e.rows[piv as usize];
                    acc.red.nred += 1;
                    acc.red.ops += row.nnz() as u64;
                    let f = p - v;
                    // the part of the tail inside this tile, now
                    match row {
                        RowS::Sparse(rr) => {
                            let tail = &rr[1..];
                            let b = tail.partition_point(|t| (t.0 as usize) < j1);
                            acc.red.sparse_terms += b as u64;
                            for &(j, x) in &tail[..b] {
                                a[j as usize] = C::lazy_add(a[j as usize], C::acc_from_u64(f), x, p2);
                            }
                        }
                        RowS::Dense { lead, v, .. } => {
                            let s = e.np_start(*lead);
                            if s < j1 && v.len() > 1 {
                                let b = (j1 - s).min(v.len() - 1);
                                acc.red.dense_words += b as u64;
                                C::axpy_dense(cx.simd, &mut a[s..s + b], &v[1..1 + b], C::acc_from_u64(f), p2);
                            }
                        }
                    }
                    if let Some((_, tl)) = tail_range(row) {
                        acc.last = acc.last.max(tl);
                        if tl >= j1 {
                            pairs.push((piv, f));
                        }
                    }
                    ci += 1;
                }
            });
        // record the new pairs, chunk by chunk (in parallel: disjoint chunks)
        let new_ref = &new_pairs;
        chunks.par_iter_mut().enumerate().for_each(|(c, ch)| {
            let k_lo = c * chunk_len;
            let k_hi = ((c + 1) * chunk_len).min(k_n);
            for k in k_lo..k_hi {
                for &(row_i, f) in &new_ref[k] {
                    let h = &mut ch.head[row_i as usize];
                    if *h == u32::MAX {
                        ch.active.push(row_i);
                    }
                    ch.entries.push((k as u32, f, *h));
                    *h = (ch.entries.len() - 1) as u32;
                }
            }
        });
        for v in new_pairs.iter_mut() {
            v.clear();
        }
        j0 = j1;
    }
    (work.0.into_inner(), work.1.into_inner())
}

/// [`Echelon::reduce_tail`] for a chunk of stored rows at once, by
/// [`cascade_tiled`] (the interreduction's blocks). A stored tail has no
/// epoch-pivot column, so its reduction is the cascade alone; the chunk's
/// tails are laid out in `buf` and reduced against `e` as it is, exactly
/// as the per-row reductions of one parallel block are. Returns, per row,
/// the reduced monic row in the part's columns and its counts. Falls back
/// to the per-row path when the chunk's accumulators exceed `max_words`.
fn reduce_tails_tiled<C: Coef>(
    e: &Echelon<C>,
    cx: &Ctx<C>,
    rows: &[u32],
    pool: &Pool<C>,
    buf: &mut Vec<C::Acc>,
    opts: &Fast2Options,
) -> Vec<(Row, Red)> {
    let m = e.np_cols.len();
    let total = rows.len() * m;
    if !opts.tiled_interreduce || rows.is_empty() || total > opts.sweep_max_words {
        return rows
            .par_iter()
            .with_max_len(1)
            .map(|&ri| pool.with(|s| e.reduce_tail(cx, &e.rows[ri as usize], s)))
            .collect();
    }
    if buf.len() < total {
        buf.resize(total, C::Acc::default());
    }
    let base = SharedMut(buf.as_mut_ptr());
    let mut accs: Vec<CascadeAcc> = rows
        .par_iter()
        .enumerate()
        .map(|(k, &ri)| {
            let o = k * m;
            let row = &e.rows[ri as usize];
            let (mut first, mut last) = (usize::MAX, 0usize);
            // SAFETY: [o, o + m) belongs to this row alone.
            let acc = unsafe { std::slice::from_raw_parts_mut(base.ptr().add(o), m) };
            match row {
                RowS::Sparse(r) => {
                    for &(j, x) in &r[1..] {
                        acc[j as usize] = C::acc_from_u64(u64::from(x.to_u32()));
                        first = first.min(j as usize);
                        last = last.max(j as usize);
                    }
                }
                RowS::Dense { lead, v, .. } => {
                    let s = e.np_start(*lead);
                    for (i, &x) in v[1..].iter().enumerate() {
                        if !x.is_zero() {
                            acc[s + i] = C::acc_from_u64(u64::from(x.to_u32()));
                            first = first.min(s + i);
                            last = last.max(s + i);
                        }
                    }
                }
            }
            let mut out: Row = Vec::with_capacity(row.nnz());
            out.push((lead_of(row), 1));
            CascadeAcc {
                off: o,
                first,
                last,
                red: Red::default(),
                out,
            }
        })
        .collect();
    let (dw, st) = cascade_tiled(e, cx, base, &mut accs, opts.sweep_tile_bytes);
    // the deferred work is not attributable to one row: put it on the first
    if let Some(a) = accs.first_mut() {
        a.red.dense_words += dw;
        a.red.sparse_terms += st;
    }
    accs.into_iter().map(|a| (a.out, a.red)).collect()
}

/// The rows `prods` (each in its part's columns) reduced against `ech`, as
/// [`Echelon::reduce`] reduces them one by one, with the same result and the
/// same counts. When the epoch has pivots and the work against their rows is
/// large ([`Fast2Options::sweep_ratio`]), phase 0 is done for the whole
/// batch at once, by tiles of epoch columns: each tile (one task, its own
/// columns of every product's accumulator) reads each needed row once and
/// subtracts it from every product that needs it, so a stored row is read
/// once per batch instead of once per product. The cascade then runs per
/// product. Otherwise every product is reduced alone.
fn reduce_products<C: Coef>(
    ech: &[Echelon<C>],
    cx: &Ctx<C>,
    prods: &[(u8, Row)],
    pool: &Pool<C>,
    sweep: &mut Vec<C::Acc>,
    opts: &Fast2Options,
    timers: &mut RpStats,
) -> (Vec<(Row, Red)>, bool) {
    let t0 = Instant::now();
    let alone = || -> Vec<(Row, Red)> {
        prods
            .par_iter()
            .with_max_len(1)
            .map(|(q, r)| pool.with(|s| ech[*q as usize].reduce(cx, r, s)))
            .collect()
    };
    let n_parts = ech.len();
    let epochs = ech.iter().all(|e| e.np_cols.len() < e.pivot.len());
    if !opts.sweep || prods.is_empty() || !epochs {
        let r = alone();
        timers.cascade_s += t0.elapsed().as_secs_f64();
        return (r, false);
    }
    let p = cx.p;
    // Phase 0, planned: which epoch-pivot rows each product needs.
    let plans: Vec<Plan> = prods
        .par_iter()
        .map(|(q, r)| {
            let e = &ech[*q as usize];
            let mut pl = Plan {
                first: usize::MAX,
                ..Plan::default()
            };
            for &(col, x) in r {
                let j = e.of_col[col as usize];
                if j != NONE {
                    pl.first = pl.first.min(j as usize);
                    pl.last = pl.last.max(j as usize);
                    continue;
                }
                let v = u64::from(x) % p;
                if v == 0 {
                    continue;
                }
                let piv = e.pivot[col as usize];
                assert!(
                    piv != NONE,
                    "hky_fp_tower_fast2: a column is neither in the epoch nor a pivot"
                );
                let row = &e.rows[piv as usize];
                pl.ops0 += row.nnz() as u64;
                pl.core.push((piv, p - v));
                match row {
                    RowS::Sparse(rr) if rr.len() > 1 => {
                        pl.first = pl.first.min(rr[1].0 as usize);
                        pl.last = pl.last.max(rr[rr.len() - 1].0 as usize);
                    }
                    RowS::Dense { v, .. } if v.len() > 1 => {
                        pl.first = pl.first.min(e.np_start(col));
                        pl.last = e.np_cols.len() - 1;
                    }
                    _ => {}
                }
            }
            pl
        })
        .collect();
    // Is the batch worth it: phase-0 work against the accumulators' size.
    let mut off = Vec::with_capacity(prods.len());
    let mut total = 0usize;
    let mut work = 0u64;
    for ((q, _), pl) in prods.iter().zip(&plans) {
        off.push(total);
        total += ech[*q as usize].np_cols.len();
        work += pl.ops0;
    }
    if work < opts.sweep_ratio * total as u64 || total > opts.sweep_max_words {
        let r = alone();
        timers.cascade_s += t0.elapsed().as_secs_f64();
        return (r, false);
    }
    if sweep.len() < total {
        sweep.resize(total, C::Acc::default());
    }
    let base = SharedMut(sweep.as_mut_ptr());
    // The rows' own epoch terms (each product writes its own range).
    prods.par_iter().zip(&off).for_each(|((q, r), &o)| {
        let e = &ech[*q as usize];
        for &(col, x) in r {
            let j = e.of_col[col as usize];
            if j != NONE {
                // SAFETY: [o, o + m_q) belongs to this product alone.
                unsafe { *base.ptr().add(o + j as usize) = C::acc_from_u64(u64::from(x)) };
            }
        }
    });
    // Runs: every (row, product, factor) of a part, by row.
    let mut runs: Vec<Vec<(u32, u32, C::Acc)>> = vec![Vec::new(); n_parts];
    for (k, ((q, _), pl)) in prods.iter().zip(&plans).enumerate() {
        for &(row, f) in &pl.core {
            runs[*q as usize].push((row, k as u32, C::acc_from_u64(f)));
        }
    }
    for r in runs.iter_mut() {
        r.par_sort_unstable_by_key(|&(row, k, _)| (row, k));
    }
    // Per needed row: its users (a range of `runs`) and the epoch indices
    // its tail covers, so a tile skips the rows that miss it cheaply.
    let meta: Vec<Vec<(u32, u32, u32, u32, u32)>> = runs
        .iter()
        .zip(ech)
        .map(|(rs, e)| {
            let mut starts: Vec<u32> = Vec::new();
            for i in 0..rs.len() {
                if i == 0 || rs[i].0 != rs[i - 1].0 {
                    starts.push(i as u32);
                }
            }
            starts.push(rs.len() as u32);
            starts
                .par_windows(2)
                .filter_map(|w| {
                    let row = rs[w[0] as usize].0;
                    let (a, b) = match &e.rows[row as usize] {
                        RowS::Sparse(rr) if rr.len() > 1 => (rr[1].0, rr[rr.len() - 1].0),
                        RowS::Dense { lead, v, .. } if v.len() > 1 => {
                            (e.np_start(*lead) as u32, (e.np_cols.len() - 1) as u32)
                        }
                        _ => return None,
                    };
                    Some((row, w[0], w[1], a, b))
                })
                .collect()
        })
        .collect();
    // Tiles of epoch columns: one task each, across both parts.
    let nprod_q: Vec<usize> = (0..n_parts)
        .map(|q| {
            prods
                .iter()
                .filter(|(pq, _)| *pq as usize == q)
                .count()
                .max(1)
        })
        .collect();
    let mut tiles: Vec<(usize, usize, usize)> = Vec::new();
    for (q, e) in ech.iter().enumerate() {
        if runs[q].is_empty() {
            continue;
        }
        let m = e.np_cols.len();
        let w = (opts.sweep_tile_bytes / (8 * nprod_q[q]))
            .min(m.div_ceil(4 * rayon::current_num_threads()))
            .clamp(64, m.max(64));
        let mut j0 = 0;
        while j0 < m {
            let j1 = (j0 + w).min(m);
            tiles.push((q, j0, j1));
            j0 = j1;
        }
    }
    let p2 = cx.p2;
    let work = (AtomicU64::new(0), AtomicU64::new(0));
    tiles.par_iter().with_max_len(1).for_each(|&(q, j0, j1)| {
        if opts.fault == 5 && j0 == 0 {
            return;
        }
        let e = &ech[q];
        let rs = &runs[q];
        let (mut dw, mut st) = (0u64, 0u64);
        let mq = &meta[q];
        for (mi, &(row_i, i0, i1, a, b)) in mq.iter().enumerate() {
            if (a as usize) >= j1 || (b as usize) < j0 {
                continue;
            }
            // the next row this tile reads: ask for its segment now
            if let Some(&(nr, _, _, _, _)) = mq[mi + 1..]
                .iter()
                .find(|&&(_, _, _, na, nb)| (na as usize) < j1 && (nb as usize) >= j0)
            {
                if let Some((ptr, bytes)) = segment_bytes(e, &e.rows[nr as usize], j0, j1) {
                    prefetch_segment(ptr, bytes);
                }
            }
            let users = &rs[i0 as usize..i1 as usize];
            match &e.rows[row_i as usize] {
                RowS::Sparse(rr) => {
                    let tail = &rr[1..];
                    if tail.is_empty()
                        || (tail[0].0 as usize) >= j1
                        || (tail[tail.len() - 1].0 as usize) < j0
                    {
                        continue;
                    }
                    let lo = tail.partition_point(|t| (t.0 as usize) < j0);
                    let hi = tail.partition_point(|t| (t.0 as usize) < j1);
                    let seg = &tail[lo..hi];
                    st += (seg.len() * users.len()) as u64;
                    for &(_, k, f) in users {
                        let o = off[k as usize];
                        for &(j, x) in seg {
                            // SAFETY: column j of product k is in this tile,
                            // which only this task writes.
                            unsafe {
                                let a = base.ptr().add(o + j as usize);
                                *a = C::lazy_add(*a, f, x, p2);
                            }
                        }
                    }
                }
                RowS::Dense { lead, v, .. } => {
                    if v.len() <= 1 {
                        continue;
                    }
                    let s = e.np_start(*lead);
                    let a = s.max(j0);
                    let b = j1; // the dense tail runs to the last epoch column
                    if a >= b {
                        continue;
                    }
                    let src = &v[1 + a - s..1 + b - s];
                    dw += (src.len() * users.len()) as u64;
                    for &(_, k, f) in users {
                        let o = off[k as usize];
                        // SAFETY: as above; the slice is this tile's columns
                        // of product k.
                        let dst =
                            unsafe { std::slice::from_raw_parts_mut(base.ptr().add(o + a), b - a) };
                        C::axpy_dense(cx.simd, dst, src, f, p2);
                    }
                }
            }
        }
        work.0.fetch_add(dw, Ordering::Relaxed);
        work.1.fetch_add(st, Ordering::Relaxed);
    });
    let t1 = Instant::now();
    timers.sweep_s += t1.duration_since(t0).as_secs_f64();
    timers.dense_words += work.0.load(Ordering::Relaxed);
    timers.sparse_terms += work.1.load(Ordering::Relaxed);
    let done: Vec<(Row, Red)> = if opts.tiled_cascade {
        // The cascade of the whole batch, part by part, by tiles.
        let mut accs: Vec<CascadeAcc> = prods
            .iter()
            .zip(&plans)
            .zip(&off)
            .map(|((_, pl), &o)| CascadeAcc {
                off: o,
                first: pl.first,
                last: pl.last,
                red: Red {
                    ops: pl.ops0,
                    nred: pl.core.len() as u32,
                    ops0: pl.ops0,
                    ..Red::default()
                },
                out: Vec::new(),
            })
            .collect();
        for (q, e) in ech.iter().enumerate() {
            let mut mine: Vec<CascadeAcc> = Vec::new();
            let mut idx: Vec<usize> = Vec::new();
            for (k, (pq, _)) in prods.iter().enumerate() {
                if *pq as usize == q {
                    idx.push(k);
                    mine.push(std::mem::replace(
                        &mut accs[k],
                        CascadeAcc {
                            off: 0,
                            first: usize::MAX,
                            last: 0,
                            red: Red::default(),
                            out: Vec::new(),
                        },
                    ));
                }
            }
            let w = cascade_tiled(e, cx, base, &mut mine, opts.sweep_tile_bytes);
            timers.dense_words += w.0;
            timers.sparse_terms += w.1;
            for (k, a) in idx.into_iter().zip(mine) {
                accs[k] = a;
            }
        }
        accs.into_par_iter()
            .map(|a| {
                let mut out = a.out;
                let mut red = a.red;
                red.ops += normalise(&mut out, p);
                (out, red)
            })
            .collect()
    } else {
        // The cascade, per product, in its own accumulator range.
        prods
            .par_iter()
            .with_max_len(1)
            .zip(plans.par_iter())
            .zip(off.par_iter())
            .map(|(((q, _), pl), &o)| {
                let e = &ech[*q as usize];
                let m = e.np_cols.len();
                let mut red = Red {
                    ops: pl.ops0,
                    nred: pl.core.len() as u32,
                    ops0: pl.ops0,
                    ..Red::default()
                };
                let mut out: Row = Vec::new();
                if pl.first != usize::MAX {
                    // SAFETY: [o, o + m) belongs to this product alone.
                    let acc = unsafe { std::slice::from_raw_parts_mut(base.ptr().add(o), m) };
                    e.scan(cx, acc, pl.first, pl.last, &mut red, &mut out);
                }
                red.ops += normalise(&mut out, p);
                (out, red)
            })
            .collect()
    };
    timers.cascade_s += t1.elapsed().as_secs_f64();
    (done, true)
}

/// The closedness check of [`Fast2Options::verify_closed`]. `W` is the span
/// of the final echelon (part by part). Every generator of degree at most
/// `c` and every product `x_v · g`, for **every** variable `v` (not only one
/// of each pair the symmetry swaps) and every final basis row `g` whose
/// leading column has degree below `c`, is reduced against `W` and must be
/// zero. The rows of degree below `c` span `W ∩ R_{<c}` (the columns are
/// sorted by degree, highest first), so this is the definition of closed.
///
/// The echelon is first copied into the part's own columns (one epoch of
/// every column; nothing of the run's epoch coordinates is kept), then
/// fully back-substituted (`research/msum_engine_kernel_20261219`): every
/// stored tail is reduced against every pivot, which keeps `W` and the
/// pivot set (the same argument as the interreduction's). After that no
/// tail has a pivot column, so reducing a product is one subtraction per
/// pivot-column term with nothing cascading, and the batch is reduced by
/// the tiled sweep of [`reduce_products`] (each pivot row read once per
/// batch, SIMD on dense rows) in a non-pivot epoch of the copy. Before this
/// change the copy was reduced row by row, sparse and scalar, against the
/// unreduced echelon, and the check took twice the closure's time.
/// Returns (reductions, how many were not 0, multiply-adds, reducer rows).
fn verify_closed<C: Coef>(
    space: &Space,
    ech: &[Echelon<C>],
    cx: &Ctx<C>,
    c: u32,
    nv: usize,
    gens: &[(u8, Row)],
    pool: &Pool<C>,
    opts: &Fast2Options,
) -> (u64, u64, u64, u64) {
    let mut full: Vec<Echelon<C>> = ech
        .iter()
        .map(|e| {
            let rows: Vec<RowS<C>> = (0..e.rows.len())
                .into_par_iter()
                .map(|ri| e.row_full_stored(ri))
                .collect();
            let mut f = Echelon::new(e.pivot.len());
            f.pivot = e.pivot.clone();
            f.rows = rows;
            f
        })
        .collect();
    let cx = Ctx {
        bitmap: false,
        ..*cx
    };
    let (mut ops, mut nred) = (0u64, 0u64);
    // Back-substitution of the copy, from the last leading column backwards,
    // in parallel blocks (as the interreduction of the main loop; every row
    // ends with no pivot column in its tail whatever the block cut), then
    // the epoch of the non-pivot columns and the storage forms.
    let dense = (opts.dense_num, opts.dense_den);
    for e in full.iter_mut() {
        let mut order: Vec<u32> = (0..e.rows.len() as u32).collect();
        order.sort_unstable_by_key(|&i| std::cmp::Reverse(lead_of(&e.rows[i as usize])));
        for chunk in order.chunks(opts.interreduce_block.max(1)) {
            let e_ref = &*e;
            let new: Vec<Option<(RowS<C>, Red)>> = chunk
                .par_iter()
                .with_max_len(1)
                .map(|&ri| {
                    let row = &e_ref.rows[ri as usize];
                    e_ref.tail_meets_pivot(row).then(|| {
                        let (r, rd) = pool.with(|s| e_ref.reduce_tail(&cx, row, s));
                        // `full` is the identity epoch: `to_epoch` only widens
                        (e_ref.to_epoch(&r), rd)
                    })
                })
                .collect();
            for (&ri, x) in chunk.iter().zip(new) {
                if let Some((row, rd)) = x {
                    ops += rd.ops;
                    nred += u64::from(rd.nred);
                    e.rows[ri as usize] = row;
                }
            }
        }
        // rows are in the part's columns (identity epoch): `to_epoch` is the
        // identity on them, and `new_epoch` rewrites them in the new one
        e.new_epoch(dense.0, dense.1, 0);
    }
    let full = &full;
    let mut sweep: Vec<C::Acc> = Vec::new();
    let mut bad = 0u64;
    let mut run = |prods: &[(u8, Row)], sweep: &mut Vec<C::Acc>| {
        let mut timers = RpStats::default();
        let (done, _) = reduce_products(full, &cx, prods, pool, sweep, opts, &mut timers);
        for (red, rd) in done {
            bad += u64::from(!red.is_empty());
            ops += rd.ops;
            nred += u64::from(rd.nred);
        }
    };
    let mut done = gens.len() as u64;
    run(gens, &mut sweep);
    let jobs: Vec<(u8, u32)> = full
        .iter()
        .enumerate()
        .flat_map(|(q, e)| {
            (0..e.rows.len() as u32)
                .filter(move |&ri| {
                    u32::from(space.parts[q].deg[lead_of(&e.rows[ri as usize]) as usize]) < c
                })
                .map(move |ri| (q as u8, ri))
        })
        .collect();
    if opts.verify_random > 0 {
        // Randomised: per part, `verify_random` combinations of the rows of
        // degree below `c`, times every variable.
        let p = cx.p;
        for (q, e) in full.iter().enumerate() {
            let n_q = e.pivot.len();
            let mine: Vec<u32> = jobs
                .iter()
                .filter(|&&(jq, _)| jq as usize == q)
                .map(|&(_, ri)| ri)
                .collect();
            if mine.is_empty() {
                continue;
            }
            for r in 0..opts.verify_random {
                // xorshift64*, seeded by the part and the round
                let mut st = 0x9e37_79b9_7f4a_7c15u64 ^ ((q as u64 + 1) << 32) ^ u64::from(r + 1);
                let mut next = || {
                    st ^= st >> 12;
                    st ^= st << 25;
                    st ^= st >> 27;
                    st.wrapping_mul(0x2545_f491_4f6c_dd1d)
                };
                let lambdas: Vec<u64> = mine.iter().map(|_| next() % p).collect();
                // h = Σ λ_g g, in the part's columns (lazy accumulator)
                let mut acc: Vec<u64> = vec![0; n_q];
                for (&ri, &lam) in mine.iter().zip(&lambdas) {
                    if lam == 0 {
                        continue;
                    }
                    for (col, x) in e.row_full(ri as usize) {
                        let i = col as usize;
                        let t = acc[i] + lam * u64::from(x);
                        acc[i] = t.min(t.wrapping_sub(p * p));
                    }
                }
                let h: Row = acc
                    .iter()
                    .enumerate()
                    .filter_map(|(i, &t)| {
                        let v = barrett(t, p, cx.barrett_m);
                        (v != 0).then_some((i as u32, v as u32))
                    })
                    .collect();
                if h.is_empty() {
                    continue;
                }
                let src = RowS::Sparse(h);
                let mut prods: Vec<(u8, Row)> = Vec::new();
                for v in 0..nv {
                    space.multiply(q, &src, v, &mut prods);
                }
                done += prods.len() as u64;
                run(&prods, &mut sweep);
            }
        }
        return (done, bad, ops, nred);
    }
    // Products by batches of source rows: the sweep's accumulators take
    // `8 · columns` bytes per product, so a batch is sized to about the
    // sweep's accumulator limit.
    let m_max = full.iter().map(|e| e.np_cols.len()).max().unwrap_or(1).max(1);
    let per_row = nv.max(1) * space.max_targets();
    let rows_per_batch = (opts.sweep_max_words / (8 * m_max * per_row)).clamp(1, 64);
    for chunk in jobs.chunks(rows_per_batch) {
        let formed: Vec<Vec<(u8, Row)>> = chunk
            .par_iter()
            .map(|&(q, ri)| {
                let e = &full[q as usize];
                let src = RowS::Sparse(e.row_full(ri as usize));
                let mut out: Vec<(u8, Row)> = Vec::new();
                for v in 0..nv {
                    space.multiply(q as usize, &src, v, &mut out);
                }
                out
            })
            .collect();
        let prods: Vec<(u8, Row)> = formed.into_iter().flatten().collect();
        done += prods.len() as u64;
        run(&prods, &mut sweep);
    }
    (done, bad, ops, nred)
}

/// `V_{F,c}` with the instrument of `opts`. The coefficient width is
/// chosen here from `opts.elem` and `p` (`hky_coef`); the two widths run
/// the same code ([`closure_fast2_with`]) and give the same result, counts
/// and rows.
pub fn closure_fast2(
    ring: &HkyRing,
    gens: &[NfPoly],
    c: u32,
    limits: &HkyLimits,
    opts: &Fast2Options,
) -> (Closure, Fast2Stats) {
    assert!(ring.p < 1 << 31, "hky_fp_tower_fast2: p < 2^31");
    match opts.elem.resolve(ring.p) {
        "u16" => closure_fast2_with::<u16>(ring, gens, c, limits, opts),
        _ => closure_fast2_with::<u32>(ring, gens, c, limits, opts),
    }
}

/// [`closure_fast2`] with coefficients of width `C`.
fn closure_fast2_with<C: Coef>(
    ring: &HkyRing,
    gens: &[NfPoly],
    c: u32,
    limits: &HkyLimits,
    opts: &Fast2Options,
) -> (Closure, Fast2Stats) {
    let started = Instant::now();
    let p = ring.p;
    assert!(p < 1 << 31, "hky_fp_tower_fast2: p < 2^31");
    assert!(
        p <= C::MAX_P,
        "hky_fp_tower_fast2: p = {p} exceeds the {} path's bound {}",
        C::NAME,
        C::MAX_P
    );
    let n_cols = count_monomials(ring.n_tower(), ring.n_free, c);
    let mut stats = Fast2Stats {
        symmetry: "off".into(),
        threads: rayon::current_num_threads(),
        skip_on: opts.skip,
        elem: C::NAME,
        ..Fast2Stats::default()
    };
    let censored = |why: &str, rows: u64, entries: u64, stats: Fast2Stats| {
        (
            Closure {
                c,
                cols: n_cols,
                dims: Vec::new(),
                contains_one: false,
                censored: Some(why.to_string()),
                rows_reduced: rows,
                entries,
                muladds: stats.muladds,
                ms: started.elapsed().as_secs_f64() * 1e3,
            },
            stats,
        )
    };
    if n_cols > limits.max_cols {
        return censored("max_cols", 0, 0, stats);
    }
    let live: Vec<NfPoly> = gens.iter().filter(|g| !g.is_empty()).cloned().collect();
    let (perms, chars) = resolve_symmetry(
        ring,
        &opts.symmetry,
        &opts.symmetry_more,
        &live,
        &mut stats.symmetry,
    );
    let space = Space::build(ring, c, perms, true);
    if !space.split() {
        let total: usize = space.parts.iter().map(|q| q.keys.len()).sum();
        assert_eq!(total as u128, n_cols, "hky_fp_tower_fast2: column count");
    }
    stats.part_cols = space.parts.iter().map(|q| q.keys.len() as u64).collect();
    let simd = detect_simd();
    stats.simd = match simd {
        Simd::Portable => "portable",
        Simd::Avx2 => "avx2",
        Simd::Avx512 => "avx512",
    };
    let cx = Ctx::<C> {
        p,
        p2: C::acc_from_u64(if opts.fault == 2 { p * p - 1 } else { p * p }),
        barrett_m: (u128::from(u64::MAX) / u128::from(p)) as u64,
        simd,
        bitmap: opts.bitmap,
    };
    let nv = ring.n_vars();
    let applies = |v: usize| space.applies(v) && !(opts.fault == 1 && v == 0);
    let max_n = space.parts.iter().map(|q| q.keys.len()).max().unwrap_or(0);
    let one_col = (space.parts[0].keys.len() - 1) as u32;
    let mut ech: Vec<Echelon<C>> = space
        .parts
        .iter()
        .map(|q| Echelon::new(q.keys.len()))
        .collect();
    let n_buckets: usize = 66 + opts.deg_weight * (c as usize + 1);
    let bucket_of = |nnz: usize, d: u32| {
        (sparse_bucket(nnz, 1) + opts.deg_weight * d as usize).min(n_buckets - 1)
    };
    let mut queue: Vec<Vec<Item>> = (0..n_buckets).map(|_| Vec::new()).collect();
    for (g, &chi) in live.iter().zip(&chars) {
        if HkyRing::degree(g) <= c {
            let (q, r) = space.gen_row(g, chi);
            if !r.is_empty() {
                queue[0].push(Item::Row(q, r));
            }
        }
    }
    let pool = Pool::<C>::new(max_n);
    // PROOF.md: the order κ of the variables whose products are formed
    let kappa: Vec<u16> = {
        let reps: Vec<usize> = (0..nv).filter(|&v| applies(v)).collect();
        let mut k = vec![NO_COVER; nv];
        for (i, &v) in reps.iter().enumerate() {
            k[v] = if opts.skip_order == 0 {
                i
            } else {
                reps.len() - 1 - i
            } as u16;
        }
        k
    };
    let mut cover: Vec<Vec<u16>> = space
        .parts
        .iter()
        .map(|q| vec![NO_COVER; q.keys.len()])
        .collect();
    // one witness space per part and degree (the vectors are homogeneous;
    // spaces of different degrees are independent), filled on demand
    let mut witness: Vec<Vec<Witness>> = space
        .parts
        .iter()
        .map(|_| (0..=c).map(|_| Witness::new(0)).collect())
        .collect();
    stats.ops_by_src = vec![0; 32];
    stats.prods_by_src = vec![0; 32];
    let mut sweep_buf: Vec<C::Acc> = Vec::new();
    let mut trace = opts.trace.as_ref().map(|path| {
        std::io::BufWriter::new(
            std::fs::OpenOptions::new()
                .create(true)
                .append(true)
                .open(path)
                .unwrap_or_else(|e| panic!("hky3 trace {path}: {e}")),
        )
    });
    let tracing = trace.is_some();
    let mut rows_reduced = 0u64;
    let mut contains_one = false;
    // Running pivot yield, in 1/65536ths (integer arithmetic: deterministic).
    let mut yield_q16: u64 = 65536;
    let mut fresh_since_ir = 0usize;
    let mut rank_at_ir = 0usize;
    stats.setup_s = started.elapsed().as_secs_f64();
    let dense = (opts.dense_num, opts.dense_den);
    // ── io hook 1 of 3 (hky_closure_io): resume from a checkpoint ──────
    let io_fp =
        crate::cryptanalysis::hky_closure_io::fingerprint(ring, gens, c, opts, &stats.part_cols);
    let mut io_clock = crate::cryptanalysis::hky_closure_io::Clock::new(&opts.io);
    let mut elapsed_before_s = 0.0f64;
    let mut io_report = crate::cryptanalysis::hky_closure_io::IoReport::default();
    if let Some(st) =
        crate::cryptanalysis::hky_closure_io::try_resume::<C>(&opts.io, &io_fp, &space, opts.skip)
    {
        (ech, queue, rows_reduced, contains_one) =
            (st.ech, st.queue, st.rows_reduced, st.contains_one);
        if opts.skip {
            cover = st.cover;
        }
        (yield_q16, fresh_since_ir, rank_at_ir) = (st.yield_q16, st.fresh_since_ir, st.rank_at_ir);
        // counters from the checkpoint; this host's facts from this process
        let here = std::mem::take(&mut stats);
        stats = Fast2Stats {
            setup_s: here.setup_s,
            symmetry: here.symmetry,
            part_cols: here.part_cols,
            threads: here.threads,
            simd: here.simd,
            elem: here.elem,
            skip_on: here.skip_on,
            ops_by_src: here.ops_by_src,
            prods_by_src: here.prods_by_src,
            ..st.stats
        };
        elapsed_before_s = st.elapsed_before_s;
        io_report = stats.io.clone();
        io_report.resumed_from = opts.io.checkpoint_dir.clone();
        io_report.resumes += 1;
    }
    // ── end io hook 1 ──────────────────────────────────────────────────
    'outer: while let Some(b) = queue.iter().position(|q| !q.is_empty()) {
        if crate::cryptanalysis::hky_closure_io::stop_requested() {
            // a checkpoint first (if configured), then a censored result
            let st = ClosureState {
                ech,
                queue,
                rows_reduced,
                contains_one,
                yield_q16,
                fresh_since_ir,
                rank_at_ir,
                stats: Fast2Stats {
                    io: io_report.clone(),
                    ..stats.clone()
                },
                elapsed_before_s: elapsed_before_s + started.elapsed().as_secs_f64(),
                cover: if opts.skip { cover } else { Vec::new() },
            };
            crate::cryptanalysis::hky_closure_io::checkpoint_now(
                &opts.io,
                &io_fp,
                &st,
                &mut io_report,
            );
            let entries: u64 = st
                .ech
                .iter()
                .flat_map(|e| &e.rows)
                .map(|r| r.nnz() as u64)
                .sum();
            stats.io = io_report;
            return censored("signal", st.rows_reduced, entries, stats);
        }
        if started.elapsed() > limits.budget {
            let entries: u64 = ech
                .iter()
                .flat_map(|e| &e.rows)
                .map(|r| r.nnz() as u64)
                .sum();
            stats.cover_hist = cover_hist(&cover, &space, c, &kappa);
            stats.part_rank = ech.iter().map(|e| e.rows.len() as u64).collect();
            stats.rank_by_deg = rank_by_deg(&ech, &space, c);
            return censored("budget", rows_reduced, entries, stats);
        }
        let want = ((opts.target_pivots as u64 * 65536).div_ceil(yield_q16.max(1)) as usize).clamp(
            opts.batch_min.max(1),
            opts.batch_max.max(opts.batch_min).max(1),
        );
        let batch: Vec<Item> = if opts.skip {
            // PROOF.md: a product x_b · r whose row's leading column is
            // covered with κ(a) < κ(b) is not formed
            let mut got: Vec<Item> = Vec::with_capacity(want);
            while got.len() < want {
                let Some(it) = queue[b].pop() else { break };
                if let Item::Prod { part, row, var } = &it {
                    let ld = lead_of(&ech[*part as usize].rows[*row as usize]);
                    if covered(&cover, *part, ld, kappa[*var as usize], opts.fault) {
                        stats.skipped_items += 1;
                        continue;
                    }
                }
                got.push(it);
            }
            got.reverse();
            got
        } else {
            let take = queue[b].len().min(want);
            let at = queue[b].len() - take;
            queue[b].drain(at..).collect()
        };
        if batch.is_empty() {
            continue 'outer;
        }
        let take = batch.len();
        stats.batches += 1;
        let t0 = Instant::now();
        let ech_ref = &ech;
        let cov = &cover;
        let kappa = &kappa;
        let formed_items: Vec<(ItemOut, Vec<(u8, Row)>)> = batch
            .par_iter()
            .with_max_len(1)
            .map(|item| {
                let mut o = ItemOut {
                    cands: Vec::new(),
                    ops: 0,
                    nred: 0,
                    formed: 0,
                    prod_nnz: 0,
                    src_deg: 0,
                    src_age: 0,
                    src_nnz: 0,
                    max_task: 0,
                    ops0: 0,
                    zero_ops: 0,
                    dense_words: 0,
                    sparse_terms: 0,
                    core: Vec::new(),
                    cls: 31,
                    coverable: false,
                    covers: Vec::new(),
                };
                let mut formed: Vec<(u8, Row)> = Vec::new();
                match item {
                    Item::Row(q, r) => formed.push((*q, r.clone())),
                    Item::Prod { part, row, var } => {
                        let e = &ech_ref[*part as usize];
                        let src = &e.rows[*row as usize];
                        // products are formed in the part's columns
                        let full = RowS::Sparse(e.row_full(*row as usize));
                        o.ops += space.multiply(*part as usize, &full, *var as usize, &mut formed);
                        // PROOF.md: covers given by this product, and whether
                        // the criterion covers it (counted when formed)
                        let ld = lead_of(src);
                        let ds = u32::from(space.parts[*part as usize].deg[ld as usize]);
                        let ka = kappa[*var as usize];
                        o.coverable = covered(cov, *part, ld, ka, opts.fault);
                        o.cls = (2 * ds.min(14) as u8
                            + u8::from(covered(cov, *part, ld, NO_COVER, 0)))
                        .min(30);
                        {
                            for (q, r) in &formed {
                                if let Some(&(pl, _)) = r.first() {
                                    let dp = u32::from(space.parts[*q as usize].deg[pl as usize]);
                                    if (dp == ds + 1 && ds + 2 <= c) || opts.fault == 7 {
                                        o.covers.push((*q, pl, ka));
                                    }
                                }
                            }
                        }
                        if tracing {
                            o.src_deg = space.parts[*part as usize].deg[lead_of(src) as usize];
                            o.src_age = (e.rows.len() - *row as usize) as u64;
                            o.src_nnz = src.nnz() as u64;
                        }
                    }
                }
                o.formed = formed.len() as u32;
                if tracing {
                    for (q, r) in &formed {
                        let e = &ech_ref[*q as usize];
                        for &(col, _) in r {
                            if e.of_col[col as usize] == NONE {
                                o.core
                                    .push(u64::from(*q) << 32 | u64::from(e.pivot[col as usize]));
                            }
                        }
                    }
                }
                (o, formed)
            })
            .collect();
        // Reduce every product of the batch (alone, or by the sweep).
        let mut prods: Vec<(u8, Row)> = Vec::new();
        let mut items: Vec<ItemOut> = Vec::with_capacity(formed_items.len());
        for (o, formed) in formed_items {
            prods.extend(formed);
            items.push(o);
        }
        stats.form_s += t0.elapsed().as_secs_f64();
        let mut timers = RpStats::default();
        let (done, swept) =
            reduce_products(&ech, &cx, &prods, &pool, &mut sweep_buf, opts, &mut timers);
        stats.sweep_s += timers.sweep_s;
        stats.cascade_s += timers.cascade_s;
        stats.dense_words += timers.dense_words;
        stats.sparse_terms += timers.sparse_terms;
        stats.swept_batches += u64::from(swept);
        let mut done = done.into_iter().zip(prods);
        let outs: Vec<ItemOut> = items
            .into_iter()
            .map(|mut o| {
                for ((red, rd), (q, r)) in done.by_ref().take(o.formed as usize) {
                    o.dense_words += rd.dense_words;
                    o.sparse_terms += rd.sparse_terms;
                    o.prod_nnz += r.len() as u64;
                    o.ops += rd.ops;
                    o.max_task = o.max_task.max(rd.ops);
                    o.nred += u64::from(rd.nred);
                    o.ops0 += rd.ops0;
                    if red.is_empty() {
                        o.zero_ops += rd.ops;
                    } else {
                        o.cands.push((q, red));
                    }
                }
                o
            })
            .collect();
        let par_dt = t0.elapsed().as_secs_f64();
        stats.parallel_s += par_dt;
        let t1 = Instant::now();
        rows_reduced += take as u64;
        // per-batch counts
        let mut b_ops = 0u64;
        let mut b_max = 0u64;
        let mut b_nred = 0u64;
        let mut b_formed = 0u64;
        let mut b_nnz = 0u64;
        let mut b_age = 0u64;
        let mut b_src = 0u64;
        let mut b_ops0 = 0u64;
        let mut b_zero_ops = 0u64;
        // tracing: epoch pivot rows needed, summed and distinct, per batch and per 8 items
        let (mut core_sum, mut core_union, mut core_union8) = (0u64, 0u64, 0u64);
        if tracing {
            let mut all: Vec<u64> = Vec::new();
            for blk in outs.chunks(8) {
                let mut v: Vec<u64> = blk.iter().flat_map(|o| o.core.iter().copied()).collect();
                core_sum += v.len() as u64;
                all.extend_from_slice(&v);
                v.sort_unstable();
                v.dedup();
                core_union8 += v.len() as u64;
            }
            all.sort_unstable();
            all.dedup();
            core_union = all.len() as u64;
        }
        let mut b_deg = [0u32; 16];
        let mut cands: Vec<(u8, Row)> = Vec::new();
        for o in outs {
            stats.dense_words += o.dense_words;
            stats.sparse_terms += o.sparse_terms;
            b_ops0 += o.ops0;
            b_zero_ops += o.zero_ops;
            b_ops += o.ops;
            b_max = b_max.max(o.max_task);
            b_nred += o.nred;
            b_formed += u64::from(o.formed);
            b_nnz += o.prod_nnz;
            b_age += o.src_age;
            b_src += o.src_nnz;
            b_deg[(o.src_deg as usize).min(15)] += 1;
            stats.ops_by_src[o.cls as usize] += o.ops;
            stats.prods_by_src[o.cls as usize] += u64::from(o.formed);
            if o.coverable {
                stats.coverable_items += 1;
                stats.coverable_ops += o.ops;
            }
            for &(q, col, ka) in &o.covers {
                let x = &mut cover[q as usize][col as usize];
                *x = (*x).min(ka);
            }
            cands.extend(o.cands);
        }
        stats.muladds += b_ops;
        stats.products += b_formed;
        stats.reducers += b_nred;
        stats.core_muladds += b_ops0;
        stats.zero_muladds += b_zero_ops;
        let b_cands = cands.len() as u64;
        stats.zero += b_formed - b_cands;
        // Second pass: reduce the survivors against each other and insert.
        let mut inserted: Vec<(u8, u32)> = Vec::new();
        let mut second_ops = 0u64;
        let mut serial = 0.0f64;
        let mut rounds = 0u64;
        if opts.par_second {
            while !cands.is_empty() {
                rounds += 1;
                let ts = Instant::now();
                // winners: the first candidate of each leading column
                let mut losers: Vec<(u8, Row)> = Vec::new();
                let mut winners: Vec<(u8, u32)> = Vec::new();
                for (q, r) in cands.drain(..) {
                    let e = &mut ech[q as usize];
                    let lead = r[0].0 as usize;
                    if e.pivot[lead] == NONE {
                        e.pivot[lead] = e.rows.len() as u32;
                        winners.push((q, e.rows.len() as u32));
                        let row = e.to_epoch(&r);
                        e.rows.push(row);
                    } else {
                        losers.push((q, r));
                    }
                }
                serial += ts.elapsed().as_secs_f64();
                let ech_ref = &ech;
                // winners: clear the other winners' columns from the tail;
                // losers: reduce again. One immutable echelon for both.
                let (wn, ln): (Vec<Option<(Row, Red)>>, Vec<(u8, Row, Red)>) = rayon::join(
                    || {
                        winners
                            .par_iter()
                            .with_max_len(1)
                            .map(|&(q, ri)| {
                                let e = &ech_ref[q as usize];
                                let row = &e.rows[ri as usize];
                                e.tail_meets_pivot(row)
                                    .then(|| pool.with(|s| e.reduce_tail(&cx, row, s)))
                            })
                            .collect()
                    },
                    || {
                        losers
                            .par_iter()
                            .with_max_len(1)
                            .map(|(q, r)| {
                                let (red, rd) =
                                    pool.with(|s| ech_ref[*q as usize].reduce(&cx, r, s));
                                (*q, red, rd)
                            })
                            .collect()
                    },
                );
                let ts = Instant::now();
                for (&(q, ri), w) in winners.iter().zip(wn) {
                    if let Some((r, rd)) = w {
                        second_ops += rd.ops;
                        stats.dense_words += rd.dense_words;
                        stats.sparse_terms += rd.sparse_terms;
                        let e = &mut ech[q as usize];
                        e.rows[ri as usize] = e.to_epoch(&r);
                    }
                    inserted.push((q, ri));
                }
                for (q, r, rd) in ln {
                    second_ops += rd.ops;
                    stats.dense_words += rd.dense_words;
                    stats.sparse_terms += rd.sparse_terms;
                    if !r.is_empty() {
                        cands.push((q, r));
                    }
                }
                serial += ts.elapsed().as_secs_f64();
            }
        } else {
            let ts = Instant::now();
            let mut fresh = vec![false; ech.len()];
            for (q, r) in cands.drain(..) {
                let qi = q as usize;
                let e = &ech[qi];
                let r = if fresh[qi] && r.iter().any(|&(c, _)| e.pivot[c as usize] != NONE) {
                    let (r, rd) = pool.with(|s| e.reduce(&cx, &r, s));
                    second_ops += rd.ops;
                    r
                } else {
                    r
                };
                if r.is_empty() {
                    continue;
                }
                let e = &mut ech[qi];
                e.pivot[r[0].0 as usize] = e.rows.len() as u32;
                inserted.push((q, e.rows.len() as u32));
                let row = e.to_epoch(&r);
                e.rows.push(row);
                fresh[qi] = true;
            }
            serial += ts.elapsed().as_secs_f64();
        }
        // Finalise the inserted rows: storage form, queue, counts.
        let ts = Instant::now();
        // storage forms in parallel (a dense form is as long as the epoch)
        let taken: Vec<RowS<C>> = inserted
            .iter()
            .map(|&(q, ri)| {
                std::mem::replace(
                    &mut ech[q as usize].rows[ri as usize],
                    RowS::Sparse(Vec::new()),
                )
            })
            .collect();
        let ech_ref = &ech;
        let forms: Vec<RowS<C>> = taken
            .into_par_iter()
            .zip(inserted.par_iter())
            .with_max_len(16)
            .map(|(row, &(q, _))| {
                assert!(matches!(row, RowS::Sparse(_)), "rows are inserted sparse");
                ech_ref[q as usize].densify(row, dense.0, dense.1)
            })
            .collect();
        for (&(q, ri), stored) in inserted.iter().zip(forms) {
            let qi = q as usize;
            let lead = lead_of(&stored);
            match stored {
                RowS::Dense { .. } => stats.dense_rows += 1,
                RowS::Sparse(_) => stats.sparse_rows += 1,
            }
            stats.stored_words += stored.words() as u64;
            let d = u32::from(space.parts[qi].deg[lead as usize]);
            if d < c {
                let bucket = bucket_of(stored.nnz(), d);
                for v in 0..nv {
                    if applies(v) {
                        stats.queued_items += 1;
                        queue[bucket].push(Item::Prod {
                            part: q,
                            row: ri,
                            var: v as u16,
                        });
                    }
                }
            }
            ech[qi].rows[ri as usize] = stored;
            if qi == 0 && lead == one_col {
                contains_one = true;
            }
        }
        // PROOF.md, witnesses at insertion: for an inserted row s of degree
        // d − 1 ≤ c − 2 and every variable a, the leading column of x_a · s
        // (each projection) when it has degree d covers that column with
        // κ(a). Only the degree-d part of x_a · s decides it, and that is
        // the degree-d part of x_a · top(s).
        if opts.skip && opts.skip_witness == 1 {
            // (1) leading columns of the single products
            let ech_ref = &ech;
            let found: Vec<(u8, u32, u16)> = inserted
                .par_iter()
                .with_max_len(1)
                .flat_map_iter(|&(q, ri)| {
                    let e = &ech_ref[q as usize];
                    let degs = &space.parts[q as usize].deg;
                    let ds = u32::from(degs[lead_of(&e.rows[ri as usize]) as usize]);
                    let mut out: Vec<(u8, u32, u16)> = Vec::new();
                    if ds + 2 <= c {
                        let top = RowS::Sparse(
                            e.row_full(ri as usize)
                                .into_iter()
                                .filter(|&(col, _)| u32::from(degs[col as usize]) == ds)
                                .collect(),
                        );
                        let mut formed: Vec<(u8, Row)> = Vec::new();
                        for v in 0..nv {
                            if !applies(v) {
                                continue;
                            }
                            formed.clear();
                            space.multiply(q as usize, &top, v, &mut formed);
                            for (q2, r) in &formed {
                                if let Some(&(pl, _)) = r.first() {
                                    let dp = u32::from(space.parts[*q2 as usize].deg[pl as usize]);
                                    if dp == ds + 1 || opts.fault == 7 {
                                        out.push((*q2, pl, kappa[v]));
                                    }
                                }
                            }
                        }
                    }
                    out
                })
                .collect();
            for (q, col, ka) in found {
                let x = &mut cover[q as usize][col as usize];
                *x = (*x).min(ka);
            }
        }
        if opts.skip && opts.skip_witness == 2 {
            let ech_ref = &ech;
            let found: Vec<(u8, u16, Row)> = inserted
                .par_iter()
                .with_max_len(1)
                .flat_map_iter(|&(q, ri)| {
                    let e = &ech_ref[q as usize];
                    let degs = &space.parts[q as usize].deg;
                    let ds = u32::from(degs[lead_of(&e.rows[ri as usize]) as usize]);
                    let mut out: Vec<(u8, u16, Row)> = Vec::new();
                    if ds + 2 <= c {
                        let top: Row = e
                            .row_full(ri as usize)
                            .into_iter()
                            .filter(|&(col, _)| u32::from(degs[col as usize]) == ds)
                            .collect();
                        let top = RowS::Sparse(top);
                        let mut formed: Vec<(u8, Row)> = Vec::new();
                        for v in 0..nv {
                            if !applies(v)
                                || (opts.skip_witness_max > 0 && kappa[v] >= opts.skip_witness_max)
                            {
                                continue;
                            }
                            formed.clear();
                            space.multiply(q as usize, &top, v, &mut formed);
                            for (q2, r) in formed.drain(..) {
                                // the degree-(ds + 1) part of the product
                                let dq = &space.parts[q2 as usize].deg;
                                let hv: Row = if opts.fault == 7 {
                                    r
                                } else {
                                    r.into_iter()
                                        .filter(|&(col, _)| u32::from(dq[col as usize]) == ds + 1)
                                        .collect()
                                };
                                if !hv.is_empty() {
                                    out.push((q2, kappa[v], hv));
                                }
                            }
                        }
                    }
                    out
                })
                .collect();
            let tw = Instant::now();
            // each part's witness space on its own task (insertion order kept)
            let mut tasks: Vec<(usize, usize, &mut Witness, Vec<(u16, &Row)>)> = Vec::new();
            for (qi, ws) in witness.iter_mut().enumerate() {
                for (d, w) in ws.iter_mut().enumerate() {
                    let mine: Vec<(u16, &Row)> = found
                        .iter()
                        .filter(|(q, _, hv)| {
                            *q as usize == qi
                                && usize::from(space.parts[qi].deg[hv[0].0 as usize]) == d
                        })
                        .map(|(_, ka, hv)| (*ka, hv))
                        .collect();
                    if !mine.is_empty() {
                        // smaller labels first: fewer swaps
                        let mut mine = mine;
                        mine.sort_by_key(|t| t.0);
                        if w.pivot.is_empty() {
                            *w = Witness::new(space.parts[qi].keys.len());
                        }
                        tasks.push((qi, d, w, mine));
                    }
                }
            }
            let (seq, mut surv) = (0.0f64, 0u64);
            let results: Vec<(usize, u64, Vec<(u32, u16)>)> = tasks
                .into_iter()
                .map(|(qi, _d, w, mine)| {
                    // by parallel rounds (Witness::insert_batch)
                    let mut set: Vec<(u32, u16)> = Vec::new();
                    let cands: Vec<(u16, Row)> =
                        mine.iter().map(|&(k, hv)| (k, hv.clone())).collect();
                    let (ops, rounds) =
                        w.insert_batch(cands, p, &pool, &mut |col, k| set.push((col, k)));
                    surv += rounds;
                    (qi, ops, set)
                })
                .collect();
            let mut ops = 0u64;
            for (qi, o, set) in results {
                ops += o;
                for (col, k) in set {
                    let x = &mut cover[qi][col as usize];
                    *x = (*x).min(k);
                }
            }
            stats.witness_muladds += ops;
            stats.witness_seq_s += seq;
            stats.witness_survivors += surv;
            stats.witness_s += tw.elapsed().as_secs_f64();
        }
        stats.peak_words = stats.peak_words.max(stats.stored_words);
        stats.muladds += second_ops;
        stats.second_muladds += second_ops;
        stats.rounds += rounds;
        fresh_since_ir += inserted.len();
        // yield: exponential average over batches, weight 1/4
        let y = (inserted.len() as u64 * 65536) / (take as u64).max(1);
        yield_q16 = (3 * yield_q16 + y) / 4;
        serial += ts.elapsed().as_secs_f64();
        stats.serial_s += serial;
        stats.second_s += t1.elapsed().as_secs_f64();
        let rank: usize = ech.iter().map(|e| e.rows.len()).sum();
        if let Some(f) = trace.as_mut() {
            let _ = writeln!(
                f,
                "{{\"ev\":\"batch\",\"c\":{c},\"i\":{},\"bucket\":{b},\"items\":{take},\"formed\":{b_formed},\"prod_nnz\":{b_nnz},\"src_nnz\":{b_src},\"zero\":{},\"cands\":{b_cands},\"pivots\":{},\"rounds\":{rounds},\"ops\":{b_ops},\"ops0\":{b_ops0},\"zero_ops\":{b_zero_ops},\"core_sum\":{core_sum},\"core_union\":{core_union},\"core_union8\":{core_union8},\"max_ops\":{b_max},\"ops2\":{second_ops},\"nred\":{b_nred},\"age\":{b_age},\"deg\":{:?},\"rank\":{rank},\"words\":{},\"par_s\":{par_dt:.6},\"sec_s\":{:.6},\"serial_s\":{serial:.6}}}",
                stats.batches,
                b_formed - b_cands,
                inserted.len(),
                &b_deg[..=(c as usize).min(15)],
                stats.stored_words,
                t1.elapsed().as_secs_f64(),
            );
        }
        if contains_one {
            break 'outer;
        }
        let entries_now: u64 = if stats.stored_words > limits.max_entries {
            ech.iter()
                .flat_map(|e| &e.rows)
                .map(|r| r.nnz() as u64)
                .sum()
        } else {
            0
        };
        if entries_now > limits.max_entries {
            return censored("max_entries", rows_reduced, entries_now, stats);
        }
        // Interreduction.
        if opts.interreduce > 0.0
            && fresh_since_ir >= opts.interreduce_min
            && fresh_since_ir as f64 >= opts.interreduce * rank_at_ir as f64
        {
            let ti = Instant::now();
            let before = stats.stored_words;
            let mut ir_ops = 0u64;
            let mut changed = 0u64;
            let mut words = 0u64;
            let (mut n_dense, mut n_sparse) = (0u64, 0u64);
            for e in ech.iter_mut() {
                let mut order: Vec<u32> = (0..e.rows.len() as u32).collect();
                order.sort_unstable_by_key(|&i| std::cmp::Reverse(lead_of(&e.rows[i as usize])));
                for chunk in order.chunks(opts.interreduce_block.max(1)) {
                    let e_ref = &*e;
                    // the rows of the chunk whose tails meet a pivot, reduced
                    // together (same reductions as one by one)
                    let todo: Vec<u32> = chunk
                        .par_iter()
                        .copied()
                        .filter(|&ri| e_ref.tail_meets_pivot(&e_ref.rows[ri as usize]))
                        .collect();
                    let reduced = reduce_tails_tiled(e_ref, &cx, &todo, &pool, &mut sweep_buf, opts);
                    let new: Vec<(RowS<C>, Red)> = reduced
                        .into_par_iter()
                        .map(|(mut r, rd)| {
                            if opts.fault == 3 && r.len() > 1 {
                                r.pop();
                            }
                            (e_ref.densify(e_ref.to_epoch(&r), dense.0, dense.1), rd)
                        })
                        .collect();
                    for (&ri, (row, rd)) in todo.iter().zip(new) {
                        ir_ops += rd.ops;
                        stats.dense_words += rd.dense_words;
                        stats.sparse_terms += rd.sparse_terms;
                        changed += 1;
                        e.rows[ri as usize] = row;
                    }
                }
                if opts.np_epochs {
                    e.new_epoch(dense.0, dense.1, opts.fault);
                }
                for r in &e.rows {
                    words += r.words() as u64;
                    match r {
                        RowS::Dense { .. } => n_dense += 1,
                        RowS::Sparse(_) => n_sparse += 1,
                    }
                }
            }
            stats.stored_words = words;
            stats.dense_rows = n_dense;
            stats.sparse_rows = n_sparse;
            stats.muladds += ir_ops;
            stats.interreduce_muladds += ir_ops;
            stats.interreductions += 1;
            if opts.rebucket {
                let old: Vec<Vec<Item>> =
                    std::mem::replace(&mut queue, (0..n_buckets).map(|_| Vec::new()).collect());
                for (bi, items) in old.into_iter().enumerate() {
                    for it in items {
                        let nb = match &it {
                            Item::Row(..) => bi,
                            Item::Prod { part, row, .. } => {
                                let r = &ech[*part as usize].rows[*row as usize];
                                bucket_of(
                                    r.nnz(),
                                    u32::from(space.parts[*part as usize].deg[lead_of(r) as usize]),
                                )
                            }
                        };
                        queue[nb].push(it);
                    }
                }
            }
            fresh_since_ir = 0;
            rank_at_ir = rank;
            let dt = ti.elapsed().as_secs_f64();
            stats.interreduce_s += dt;
            if let Some(f) = trace.as_mut() {
                // Shape of the (now fully reduced) echelon: per part, columns,
                // rank, stored terms, and the non-pivot columns after each
                // row's leading column (the most terms a reduced row can have).
                let shape: Vec<String> = ech
                    .iter()
                    .map(|e| {
                        let n_q = e.pivot.len();
                        let mut np_after = vec![0u32; n_q + 1];
                        for i in (0..n_q).rev() {
                            np_after[i] = np_after[i + 1] + u32::from(e.pivot[i] == NONE);
                        }
                        let nnz: u64 = e.rows.iter().map(|r| r.nnz() as u64).sum();
                        let room: u64 = e
                            .rows
                            .iter()
                            .map(|r| u64::from(np_after[lead_of(r) as usize + 1]) + 1)
                            .sum();
                        format!("[{n_q},{},{nnz},{room}]", e.rows.len())
                    })
                    .collect();
                let _ = writeln!(
                    f,
                    "{{\"ev\":\"interreduce\",\"c\":{c},\"i\":{},\"rank\":{rank},\"changed\":{changed},\"ops\":{ir_ops},\"words_before\":{before},\"words_after\":{words},\"s\":{dt:.6},\"shape\":[{}]}}",
                    stats.batches,
                    shape.join(",")
                );
            }
        }
        // ── io hook 2 of 3: periodic checkpoint, at a batch boundary ───
        if io_clock.due(stats.batches) {
            let st = ClosureState {
                ech,
                queue,
                rows_reduced,
                contains_one,
                yield_q16,
                fresh_since_ir,
                rank_at_ir,
                stats: Fast2Stats {
                    io: io_report.clone(),
                    ..stats.clone()
                },
                elapsed_before_s: elapsed_before_s + started.elapsed().as_secs_f64(),
                cover: std::mem::take(&mut cover),
            };
            crate::cryptanalysis::hky_closure_io::checkpoint_now(
                &opts.io,
                &io_fp,
                &st,
                &mut io_report,
            );
            (ech, queue, cover) = (st.ech, st.queue, st.cover);
            io_clock.reset();
        }
        // ── end io hook 2 ──────────────────────────────────────────────
    }
    if let Some(f) = trace.as_mut() {
        let _ = f.flush();
    }
    if opts.verify_closed && !contains_one {
        let tv = Instant::now();
        let gen_rows: Vec<(u8, Row)> = live
            .iter()
            .zip(&chars)
            .filter(|(g, _)| HkyRing::degree(g) <= c)
            .map(|(g, &chi)| space.gen_row(g, chi))
            .filter(|(_, r)| !r.is_empty())
            .collect();
        let (n, bad, ops, nred) = verify_closed(&space, &ech, &cx, c, nv, &gen_rows, &pool, opts);
        stats.verify_products = n;
        stats.verify_nonzero = bad;
        stats.verify_muladds = ops;
        stats.verify_reducers = nred;
        stats.verify_s = tv.elapsed().as_secs_f64();
    }
    stats.part_rank = ech.iter().map(|e| e.rows.len() as u64).collect();
    stats.cover_hist = cover_hist(&cover, &space, c, &kappa);
    stats.rank_by_deg = rank_by_deg(&ech, &space, c);
    stats.witness_rows = witness.iter().flatten().map(|w| w.rows.len() as u64).sum();
    stats.covered_cols = cover.iter().flatten().filter(|&&x| x != NO_COVER).count() as u64;
    stats.final_row_bytes = ech
        .iter()
        .flat_map(|e| &e.rows)
        .map(|r| match r {
            RowS::Sparse(v) => C::TERM_BYTES * v.len() as u64,
            RowS::Dense { v, .. } => C::WORD_BYTES * v.len() as u64,
        })
        .sum();
    stats.sweep_bytes = C::ACC_BYTES * sweep_buf.len() as u64;
    let entries: u64 = ech
        .iter()
        .flat_map(|e| &e.rows)
        .map(|r| r.nnz() as u64)
        .sum();
    let mut dims = vec![0u64; c as usize + 1];
    if contains_one {
        for part in &space.parts {
            for &dg in &part.deg {
                dims[dg as usize] += 1;
            }
        }
    } else {
        for (e, part) in ech.iter().zip(&space.parts) {
            for (col, &pv) in e.pivot.iter().enumerate() {
                if pv != NONE {
                    dims[part.deg[col] as usize] += 1;
                }
            }
        }
    }
    for d in 1..dims.len() {
        dims[d] += dims[d - 1];
    }
    if contains_one {
        assert_eq!(
            u128::from(dims[c as usize]),
            n_cols,
            "hky_fp_tower_fast2: full space"
        );
    }
    // ── io hook 3 of 3: export the closed basis ───────────────────────
    if let Some(path) = &opts.io.export {
        let ex = crate::cryptanalysis::hky_closure_io::export_basis(
            path,
            ring,
            &space,
            &ech,
            opts.symmetry.as_deref(),
            contains_one,
            c,
        );
        assert_eq!(
            ex.profile, dims,
            "hky_closure_io: exported profile differs from the closure's"
        );
        io_report.export = Some(ex);
    }
    io_report.elapsed_total_s = elapsed_before_s + started.elapsed().as_secs_f64();
    stats.io = io_report;
    // ── end io hook 3 ──────────────────────────────────────────────────
    (
        Closure {
            c,
            cols: n_cols,
            dims,
            contains_one,
            censored: None,
            rows_reduced,
            entries,
            muladds: stats.muladds,
            ms: started.elapsed().as_secs_f64() * 1e3,
        },
        stats,
    )
}

/// [`fall_degrees_with`](super::hky_fp_tower::fall_degrees_with) on
/// [`closure_fast2`]: the same reading of the closures, word for word.
pub fn fall_degrees_fast2_with<F: FnMut(&Closure, &Fast2Stats)>(
    ring: &HkyRing,
    gens: &[NfPoly],
    c_min: u32,
    c_max: u32,
    limits: &HkyLimits,
    opts: &Fast2Options,
    mut on_closure: F,
) -> FallDegrees {
    let mut closures: Vec<Closure> = Vec::new();
    let mut falls = Vec::new();
    let mut last_fall = None;
    for c in c_min..=c_max {
        let (cl, st) = closure_fast2(ring, gens, c, limits, opts);
        let stop = cl.contains_one || cl.censored.is_some();
        if let Some(prev) = closures.last() {
            if cl.censored.is_none()
                && prev.censored.is_none()
                && cl.dims[c as usize - 1] > prev.dim()
            {
                falls.push(c);
            }
        } else if cl.censored.is_none() && c > 0 && cl.dims[c as usize - 1] > 0 && c == c_min {
            let min_deg = gens
                .iter()
                .filter(|g| !g.is_empty())
                .map(HkyRing::degree)
                .min()
                .unwrap_or(0);
            if c_min - 1 < min_deg {
                falls.push(c);
            }
        }
        if cl.contains_one {
            last_fall = Some(c);
        }
        on_closure(&cl, &st);
        closures.push(cl);
        if stop {
            break;
        }
    }
    let first_fall = falls.first().copied();
    FallDegrees {
        closures,
        last_fall,
        first_fall,
        falls,
    }
}

pub fn fall_degrees_fast2(
    ring: &HkyRing,
    gens: &[NfPoly],
    c_min: u32,
    c_max: u32,
    limits: &HkyLimits,
    opts: &Fast2Options,
) -> FallDegrees {
    fall_degrees_fast2_with(ring, gens, c_min, c_max, limits, opts, |_, _| {})
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::cryptanalysis::f4_fp_tower::SquareRule;
    use crate::cryptanalysis::hky_fp_tower::fall_degrees;
    use crate::cryptanalysis::hky_fp_tower_fast::{swap_block_pairs, swap_first_two_blocks};

    const P: u64 = 2013265921;

    fn rules(t: usize, blocks: usize, top: u64, general: bool) -> Vec<SquareRule> {
        let mut rules = Vec::new();
        for b in 0..blocks {
            for j in 0..t {
                let last = j + 1 == t;
                let next = (!last).then_some((b * t + j + 1) as u8);
                rules.push(if general {
                    SquareRule {
                        next,
                        a: if last { 0 } else { 3 + j as u64 },
                        b: if last { 0 } else { 5 + 2 * j as u64 },
                        c: 7 + j as u64,
                        d: 11 + 3 * j as u64,
                    }
                } else {
                    SquareRule {
                        next,
                        a: 0,
                        b: u64::from(!last),
                        c: 0,
                        d: if last { top } else { 0 },
                    }
                });
            }
        }
        rules
    }

    fn symmetric_gen(ring: &HkyRing, t: usize, k: u64) -> NfPoly {
        let n = ring.n_vars();
        let e = |pairs: &[(usize, u32)]| {
            let mut v = vec![0u32; n];
            for &(i, x) in pairs {
                v[i] = x;
            }
            v
        };
        ring.from_raw(&[
            (e(&[(0, 2), (t, 2)]), 1),
            (e(&[(0, 1), (t, 1)]), 17 + k),
            (e(&[(0, 2)]), 5),
            (e(&[(t, 2)]), 5),
            (e(&[(0, 1)]), 9 + k),
            (e(&[(t, 1)]), 9 + k),
            (e(&[]), 23 + 7 * k),
        ])
    }

    /// A consistent system (see v1's tests): 1 is in no closure.
    fn consistent(t: usize) -> (HkyRing, Vec<NfPoly>) {
        let y0 = 123_456_789u64;
        let mut top = y0;
        for _ in 0..t {
            top = top * top % P;
        }
        let ring = HkyRing::new(P, rules(t, 2, top, false), 0);
        let mut point = Vec::new();
        for start in [y0, P - y0] {
            let mut y = start;
            for _ in 0..t {
                point.push(y);
                y = y * y % P;
            }
        }
        let g = symmetric_gen(&ring, t, 3);
        let value = ring.eval(&g, &point);
        let n = ring.n_vars();
        let shifted: Vec<(Vec<u32>, u64)> = g
            .iter()
            .map(|&(m, _, x)| ((0..n).map(|j| (m >> j & 1) as u32).collect(), x))
            .chain(std::iter::once((vec![0u32; n], P - value)))
            .collect();
        let h = ring.from_raw(&shifted);
        assert_eq!(ring.eval(&h, &point), 0);
        (ring, vec![h])
    }

    fn differs(a: &FallDegrees, b: &FallDegrees) -> bool {
        a.last_fall != b.last_fall
            || a.falls != b.falls
            || a.closures.len() != b.closures.len()
            || a.closures.iter().zip(&b.closures).any(|(x, y)| {
                x.dims != y.dims || x.contains_one != y.contains_one || x.censored != y.censored
            })
    }

    fn variants(perm: Option<Vec<usize>>) -> Vec<(String, Fast2Options)> {
        let mut out = Vec::new();
        for sym in [false, true] {
            for (ir, min, block) in [(0.0, 0, 1), (0.25, 1, 3), (0.01, 1, 64), (2.0, 4, 2)] {
                for par in [false, true] {
                    for (bmin, bmax, tp) in [(1, 1, 1), (5, 5, 1), (2, 64, 4), (32, 1024, 32)] {
                        for bitmap in [false, true] {
                            for rebucket in [false, true] {
                                let o = Fast2Options {
                                    symmetry: if sym { perm.clone() } else { None },
                                    symmetry_more: Vec::new(),
                                    batch_min: bmin,
                                    batch_max: bmax,
                                    target_pivots: tp,
                                    interreduce: ir,
                                    interreduce_min: min,
                                    interreduce_block: block,
                                    rebucket,
                                    par_second: par,
                                    bitmap,
                                    dense_num: 1,
                                    dense_den: 8,
                                    fault: 0,
                                    verify_closed: false,
                                    verify_random: 0,
                                    deg_weight: [0, 1, 64][(bmin + block) % 3],
                                    np_epochs: (bmin + bmax + usize::from(bitmap)) % 2 == 0,
                                    sweep: rebucket,
                                    sweep_ratio: [0, 1, 4][(bmin + block) % 3],
                                    sweep_tile_bytes: [64, 4096, 1 << 20][block % 3],
                                    sweep_max_words: 1 << 28,
                                    tiled_cascade: (bmin + bitmap as usize) % 2 == 0,
                                    tiled_interreduce: (bmax + block) % 2 == 0,
                                    skip: (bmin + block + usize::from(par)) % 2 == 0,
                                    skip_order: (bmax % 2) as u8,
                                    skip_witness: [0u8, 1, 2][(bmax + block) % 3],
                                    skip_witness_max: (block % 3) as u16,
                                    trace: None,
                                    io: Default::default(),
                                    elem: Elem::Auto,
                                };
                                out.push((format!("{o:?}"), o));
                            }
                        }
                    }
                }
            }
        }
        out
    }

    fn all_equal(ring: &HkyRing, gens: &[NfPoly], perm: Option<Vec<usize>>, cmax: u32) {
        let limits = HkyLimits::default();
        let reference = fall_degrees(ring, gens, 1, cmax, &limits);
        for (name, o) in variants(perm) {
            let got = fall_degrees_fast2(ring, gens, 1, cmax, &limits, &o);
            assert!(!differs(&reference, &got), "{name}");
            for (x, y) in reference.closures.iter().zip(&got.closures) {
                assert_eq!(x.cols, y.cols);
            }
        }
    }

    #[test]
    fn v2_equals_the_reference_on_kummer_towers() {
        for t in 2..=4 {
            let ring = HkyRing::new(P, rules(t, 2, 3, false), 0);
            let gens = vec![symmetric_gen(&ring, t, t as u64)];
            all_equal(&ring, &gens, swap_first_two_blocks(t, 2), 5);
        }
    }

    #[test]
    fn v2_equals_the_reference_on_general_rules() {
        for t in 2..=3 {
            let ring = HkyRing::new(P, rules(t, 2, 3, true), 0);
            let gens = vec![symmetric_gen(&ring, t, 1)];
            all_equal(&ring, &gens, swap_first_two_blocks(t, 2), 5);
        }
    }

    #[test]
    fn v2_equals_the_reference_without_one() {
        let t = 4;
        let (ring, gens) = consistent(t);
        let reference = fall_degrees(&ring, &gens, 1, 5, &HkyLimits::default());
        assert_eq!(reference.last_fall, None);
        all_equal(&ring, &gens, swap_first_two_blocks(t, 2), 5);
    }

    #[test]
    fn v2_free_variables_and_three_blocks() {
        let t = 2;
        let ring = HkyRing::new(P, rules(t, 3, 5, false), 1);
        let n = ring.n_vars();
        let e = |pairs: &[(usize, u32)]| {
            let mut v = vec![0u32; n];
            for &(i, x) in pairs {
                v[i] = x;
            }
            v
        };
        let u = 3 * t;
        let g1 = ring.from_raw(&[
            (e(&[(0, 1), (t, 1)]), 1),
            (e(&[(0, 1)]), 4),
            (e(&[(t, 1)]), 4),
            (e(&[(u, 1)]), P - 1),
            (e(&[]), 6),
        ]);
        let g2 = ring.from_raw(&[
            (e(&[(u, 1), (2 * t, 1)]), 1),
            (e(&[(u, 2)]), 3),
            (e(&[(2 * t, 1)]), 8),
            (e(&[]), 2),
        ]);
        let anti = ring.from_raw(&[(e(&[(0, 1), (u, 1)]), 1), (e(&[(t, 1), (u, 1)]), P - 1)]);
        let perm = swap_first_two_blocks(t, 3);
        all_equal(&ring, &[g1.clone(), g2.clone()], perm.clone(), 4);
        all_equal(&ring, &[g1, g2, anti], perm, 4);
    }

    #[test]
    fn v2_faults_are_detected_on_a_consistent_system() {
        let t = 4;
        let (ring, gens) = consistent(t);
        let limits = HkyLimits::default();
        let a = fall_degrees(&ring, &gens, 1, 5, &limits);
        for fault in [1u8, 2, 3, 4, 5] {
            for sym in [false, true] {
                let o = Fast2Options {
                    fault,
                    symmetry: if sym {
                        swap_first_two_blocks(t, 2)
                    } else {
                        None
                    },
                    interreduce: 0.05,
                    interreduce_min: 1,
                    sweep_ratio: 0,
                    ..Fast2Options::default()
                };
                let b = fall_degrees_fast2(&ring, &gens, 1, 5, &limits, &o);
                assert!(differs(&a, &b), "fault {fault} sym {sym} must not pass");
            }
        }
    }

    #[test]
    fn v2_schedule_does_not_depend_on_the_thread_count() {
        let t = 4;
        let ring = HkyRing::new(P, rules(t, 2, 3, false), 0);
        let gens = vec![symmetric_gen(&ring, t, 2)];
        let limits = HkyLimits::default();
        let o = Fast2Options {
            symmetry: swap_first_two_blocks(t, 2),
            interreduce_min: 8,
            ..Fast2Options::default()
        };
        let run = |threads: usize| {
            rayon::ThreadPoolBuilder::new()
                .num_threads(threads)
                .build()
                .unwrap()
                .install(|| closure_fast2(&ring, &gens, 5, &limits, &o).0)
        };
        let (a, b) = (run(1), run(3));
        assert_eq!(a.dims, b.dims);
        assert_eq!(a.muladds, b.muladds);
        assert_eq!(a.rows_reduced, b.rows_reduced);
        assert_eq!(a.entries, b.entries);
    }

    /// A 4-block system with the two commuting block swaps `(1 2)` and
    /// `(3 4)` as symmetries: a fully symmetric generator (character 0),
    /// one negated by both swaps (character 3) and one negated by the first
    /// swap only (character 1), so all three kinds of part are fed.
    fn four_block(t: usize) -> (HkyRing, Vec<NfPoly>) {
        let ring = HkyRing::new(P, rules(t, 4, 3, false), 0);
        let n = ring.n_vars();
        let e = |pairs: &[(usize, u32)]| {
            let mut v = vec![0u32; n];
            for &(i, x) in pairs {
                v[i] = x;
            }
            v
        };
        let x = |b: usize| b * t;
        let mut sym: Vec<(Vec<u32>, u64)> = Vec::new();
        for b in 0..4 {
            for c in b + 1..4 {
                sym.push((e(&[(x(b), 1), (x(c), 1)]), 1));
            }
            sym.push((e(&[(x(b), 1)]), 5));
        }
        sym.push((e(&[]), 7));
        let g0 = ring.from_raw(&sym);
        // (x₀ − x₁)(x₂ + x₃): −1 under the first swap, +1 under the second
        let g1 = ring.from_raw(&[
            (e(&[(x(0), 1), (x(2), 1)]), 1),
            (e(&[(x(0), 1), (x(3), 1)]), 1),
            (e(&[(x(1), 1), (x(2), 1)]), P - 1),
            (e(&[(x(1), 1), (x(3), 1)]), P - 1),
        ]);
        // (x₀ − x₁)(x₂ − x₃): −1 under both swaps
        let g3 = ring.from_raw(&[
            (e(&[(x(0), 1), (x(2), 1)]), 1),
            (e(&[(x(0), 1), (x(3), 1)]), P - 1),
            (e(&[(x(1), 1), (x(2), 1)]), P - 1),
            (e(&[(x(1), 1), (x(3), 1)]), 1),
        ]);
        (ring, vec![g0, g1, g3])
    }

    /// The `2^r` character eigenspaces are a decomposition of the whole
    /// space: same profile, same `1 ∈ V`, same total rank, and the columns
    /// of the parts add up to every monomial. The closedness check of the
    /// group split must also pass (a closed cell stays closed).
    #[test]
    fn the_character_split_reproduces_the_full_space() {
        let t = 2;
        let (ring, gens) = four_block(t);
        let limits = HkyLimits::default();
        let g = swap_block_pairs(t, 4, 2);
        assert_eq!(g.len(), 2);
        for c in 2..=4 {
            let run = |first: Option<Vec<usize>>, more: Vec<Vec<usize>>| {
                let o = Fast2Options {
                    symmetry: first,
                    symmetry_more: more,
                    verify_closed: true,
                    ..Fast2Options::default()
                };
                closure_fast2(&ring, &gens, c, &limits, &o)
            };
            let (a, sa) = run(None, Vec::new());
            let (b, sb) = run(Some(g[0].clone()), Vec::new());
            let (d, sd) = run(Some(g[0].clone()), vec![g[1].clone()]);
            assert_eq!(sa.symmetry, "off");
            assert_eq!(sb.symmetry, "split");
            assert_eq!(sd.symmetry, "group(2)");
            assert_eq!(sa.part_cols.len(), 1);
            assert_eq!(sb.part_cols.len(), 2);
            assert_eq!(sd.part_cols.len(), 4);
            for s in [&sa, &sb, &sd] {
                assert_eq!(
                    s.part_cols.iter().sum::<u64>(),
                    sa.part_cols[0],
                    "c = {c}: the parts are not a decomposition"
                );
            }
            assert_eq!(a.dims, b.dims, "c = {c}");
            assert_eq!(a.dims, d.dims, "c = {c}");
            assert_eq!(a.contains_one, d.contains_one, "c = {c}");
            if !a.contains_one {
                let rank = |s: &Fast2Stats| s.part_rank.iter().sum::<u64>();
                assert_eq!(rank(&sa), rank(&sb), "c = {c}");
                assert_eq!(rank(&sa), rank(&sd), "c = {c}");
                assert!(sd.verify_products > 0, "c = {c}");
                assert_eq!(sd.verify_nonzero, 0, "c = {c}: not closed");
                assert_eq!(sb.verify_nonzero, 0, "c = {c}: not closed");
            }
        }
    }

    /// A set of generators that is not an elementary abelian 2-group of
    /// rank `r` is refused, and the run falls back to no split.
    #[test]
    fn a_bad_symmetry_group_is_rejected() {
        let t = 2;
        let (ring, gens) = four_block(t);
        let limits = HkyLimits::default();
        let g = swap_block_pairs(t, 4, 2);
        // the same involution twice: the group has order 2, not 4
        let o = Fast2Options {
            symmetry: Some(g[0].clone()),
            symmetry_more: vec![g[0].clone()],
            ..Fast2Options::default()
        };
        let (_, st) = closure_fast2(&ring, &gens, 3, &limits, &o);
        assert!(st.symmetry.starts_with("rejected"), "{}", st.symmetry);
        assert_eq!(st.part_cols.len(), 1);
        // two swaps sharing a block are symmetries but do not commute
        let mut bad: Vec<usize> = (0..4 * t).collect();
        for j in 0..t {
            bad[t + j] = 2 * t + j;
            bad[2 * t + j] = t + j;
        }
        let o = Fast2Options {
            symmetry: Some(g[0].clone()),
            symmetry_more: vec![bad],
            ..Fast2Options::default()
        };
        let (_, st) = closure_fast2(&ring, &[gens[0].clone()], 3, &limits, &o);
        assert!(
            st.symmetry.contains("do not commute"),
            "{}",
            st.symmetry
        );
        assert_eq!(st.part_cols.len(), 1);
    }

    /// The single-swap split is the `r = 1` case of the group code and has
    /// to stay bit for bit what it was. These counters were produced by the
    /// engine as it stood before the generalisation (`cd93f26`).
    #[test]
    fn the_single_swap_split_is_unchanged() {
        let t = 3;
        let ring = HkyRing::new(P, rules(t, 2, 3, false), 0);
        let gens = vec![symmetric_gen(&ring, t, t as u64)];
        let o = Fast2Options {
            symmetry: swap_first_two_blocks(t, 2),
            ..Fast2Options::default()
        };
        let (cl, st) = closure_fast2(&ring, &gens, 5, &HkyLimits::default(), &o);
        assert_eq!(st.symmetry, "split");
        assert_eq!(st.part_cols, vec![35, 28]);
        assert_eq!(st.part_rank, vec![34, 27]);
        assert_eq!(cl.dims, vec![1, 7, 22, 42, 57, 63]);
        assert_eq!((cl.muladds, cl.rows_reduced, cl.entries), (11766, 66, 551));
        assert!(cl.contains_one);
        // a consistent system: the cell is closed, and the closedness check
        // still says so
        let (ring, gens) = consistent(4);
        for (c, cols, rank, dims, ctrs, vp) in [
            (
                4u32,
                vec![87u64, 76],
                vec![86u64, 75],
                vec![0u64, 7, 35, 91, 161],
                (250_558u64, 365u64, 2669u64),
                1457u64,
            ),
            (
                5,
                vec![115, 104],
                vec![114, 103],
                vec![0, 7, 35, 91, 161, 217],
                (576_305, 645, 3263),
                2577,
            ),
        ] {
            let o = Fast2Options {
                symmetry: swap_first_two_blocks(4, 2),
                verify_closed: true,
                ..Fast2Options::default()
            };
            let (cl, st) = closure_fast2(&ring, &gens, c, &HkyLimits::default(), &o);
            assert_eq!(st.part_cols, cols, "c = {c}");
            assert_eq!(st.part_rank, rank, "c = {c}");
            assert_eq!(cl.dims, dims, "c = {c}");
            assert_eq!(
                (cl.muladds, cl.rows_reduced, cl.entries),
                ctrs,
                "c = {c}"
            );
            assert!(!cl.contains_one, "c = {c}");
            assert_eq!(st.verify_products, vp, "c = {c}");
            assert_eq!(st.verify_nonzero, 0, "c = {c}");
        }
    }
}

#[cfg(test)]
mod opt_tests {
    //! `research/hky_engine_opt_20261118/`: the epoch coordinates and the
    //! sweep do the same reductions as v2, and the closedness check.
    use super::*;
    use crate::cryptanalysis::f4_fp_tower::SquareRule;
    use crate::cryptanalysis::hky_fp_tower_fast::swap_first_two_blocks;

    const P: u64 = 2013265921;

    fn kummer(t: usize, top: u64) -> HkyRing {
        let mut rules = Vec::new();
        for b in 0..2 {
            for j in 0..t {
                let last = j + 1 == t;
                rules.push(SquareRule {
                    next: (!last).then_some((b * t + j + 1) as u8),
                    a: 0,
                    b: u64::from(!last),
                    c: 0,
                    d: if last { top } else { 0 },
                });
            }
        }
        HkyRing::new(P, rules, 0)
    }

    /// A symmetric generator with the root `(y0, P - y0)` planted when
    /// `planted` (then 1 is in no closure).
    fn system(t: usize, planted: bool) -> (HkyRing, Vec<NfPoly>) {
        let y0 = 123_456_789u64;
        let mut top = y0;
        for _ in 0..t {
            top = top * top % P;
        }
        let ring = kummer(t, if planted { top } else { 3 });
        let n = ring.n_vars();
        let e = |pairs: &[(usize, u32)]| {
            let mut v = vec![0u32; n];
            for &(i, x) in pairs {
                v[i] = x;
            }
            v
        };
        let mut terms = vec![
            (e(&[(0, 1), (t, 1)]), 19u64),
            (e(&[(0, 1), (1, 1), (t, 1), (t + 1, 1)]), 7),
            (e(&[(0, 1), (1, 1)]), 5),
            (e(&[(t, 1), (t + 1, 1)]), 5),
            (e(&[(1, 1)]), 11),
            (e(&[(t + 1, 1)]), 11),
        ];
        let g = ring.from_raw(&terms);
        if planted {
            let mut point = Vec::new();
            for start in [y0, P - y0] {
                let mut y = start;
                for _ in 0..t {
                    point.push(y);
                    y = y * y % P;
                }
            }
            terms.push((vec![0u32; n], P - ring.eval(&g, &point)));
        } else {
            terms.push((vec![0u32; n], 29));
        }
        let g = ring.from_raw(&terms);
        (ring, vec![g])
    }

    fn opts(np: bool, sweep: bool, sym: Option<Vec<usize>>) -> Fast2Options {
        Fast2Options {
            symmetry: sym,
            interreduce: 0.1,
            interreduce_min: 8,
            np_epochs: np,
            sweep,
            sweep_ratio: 0,
            sweep_tile_bytes: 64,
            ..Fast2Options::default()
        }
    }

    #[test]
    fn epochs_and_sweep_do_the_same_reductions() {
        let mut exercised = (false, false);
        let limits = HkyLimits::default();
        for planted in [false, true] {
            for t in [3usize, 4] {
                let (ring, gens) = system(t, planted);
                for sym in [None, swap_first_two_blocks(t, 2)] {
                    for c in 3..=5 {
                        let (a, sa) = closure_fast2(
                            &ring,
                            &gens,
                            c,
                            &limits,
                            &opts(false, false, sym.clone()),
                        );
                        for (np, sw, tc) in [
                            (true, false, false),
                            (true, true, false),
                            (true, true, true),
                            (false, true, true),
                        ] {
                            let mut o = opts(np, sw, sym.clone());
                            o.tiled_cascade = tc;
                            o.tiled_interreduce = tc && np;
                            let (b, sb) = closure_fast2(&ring, &gens, c, &limits, &o);
                            let tag = format!(
                                "planted {planted} t {t} c {c} np {np} sweep {sw} tiled {tc}"
                            );
                            assert_eq!(a.dims, b.dims, "{tag}");
                            assert_eq!(a.contains_one, b.contains_one, "{tag}");
                            assert_eq!(a.muladds, b.muladds, "{tag}");
                            assert_eq!(a.rows_reduced, b.rows_reduced, "{tag}");
                            assert_eq!(a.entries, b.entries, "{tag}");
                            assert_eq!(sa.zero, sb.zero, "{tag}");
                            assert_eq!(sa.reducers, sb.reducers, "{tag}");
                            exercised.0 |= sb.core_muladds > 0;
                            exercised.1 |= sb.swept_batches > 0;
                        }
                    }
                }
            }
        }
        assert!(
            exercised.0 && exercised.1,
            "phase 0 and the sweep must both run"
        );
    }

    #[test]
    fn the_closedness_check_passes_and_sees_a_fault() {
        let limits = HkyLimits::default();
        let t = 4;
        let (ring, gens) = system(t, true);
        for (sym, random) in [
            (None, 0u32),
            (swap_first_two_blocks(t, 2), 0),
            (None, 1),
            (swap_first_two_blocks(t, 2), 2),
        ] {
            let mut o = opts(true, true, sym.clone());
            o.verify_closed = true;
            o.verify_random = random;
            let (cl, st) = closure_fast2(&ring, &gens, 5, &limits, &o);
            assert!(!cl.contains_one);
            assert!(st.verify_products > 0);
            assert_eq!(st.verify_nonzero, 0, "a correct closure is closed");
            o.fault = 1;
            let (cl, st) = closure_fast2(&ring, &gens, 5, &limits, &o);
            assert!(!cl.contains_one);
            assert!(
                st.verify_nonzero > 0,
                "products by variable 0 left out: not closed"
            );
        }
    }

    /// The operators x_v commute on every monomial (Kummer and general
    /// rules, t = 3, two blocks): the fact PROOF.md uses, x_b x_a = x_a x_b.
    #[test]
    fn variable_products_commute() {
        use crate::cryptanalysis::hky_fp_tower_fast::mul_tower_var_pub as mul;
        for general in [false, true] {
            let t = 3;
            let mut rules = Vec::new();
            for b in 0..2 {
                for j in 0..t {
                    let last = j + 1 == t;
                    rules.push(SquareRule {
                        next: (!last).then_some((b * t + j + 1) as u8),
                        a: if general && !last { 3 + j as u64 } else { 0 },
                        b: u64::from(!last) * if general { 5 } else { 1 },
                        c: if general { 7 } else { 0 },
                        d: if last {
                            11
                        } else if general {
                            13
                        } else {
                            0
                        },
                    });
                }
            }
            let ring = HkyRing::new(P, rules, 0);
            let n = 2 * t;
            let apply = |v: usize, x: &std::collections::BTreeMap<u64, u64>| {
                let mut out = std::collections::BTreeMap::new();
                for (&m, &c) in x {
                    let mut tmp = Vec::new();
                    mul(&ring, m, v, c, &mut tmp);
                    for (mm, cc) in tmp {
                        let e = out.entry(mm).or_insert(0u64);
                        *e = (*e + cc) % P;
                    }
                }
                out.retain(|_, c| *c != 0);
                out
            };
            for m in 0..(1u64 << n) {
                let x: std::collections::BTreeMap<u64, u64> = [(m, 1u64)].into();
                for a in 0..n {
                    for b in 0..n {
                        assert_eq!(
                            apply(b, &apply(a, &x)),
                            apply(a, &apply(b, &x)),
                            "m {m} a {a} b {b}"
                        );
                    }
                    // degree rises by at most one
                    let d = m.count_ones();
                    assert!(apply(a, &x).keys().all(|mm| mm.count_ones() <= d + 1));
                }
            }
        }
    }

    /// The skip gives the same space as the reference and the closedness
    /// check passes, with and without the symmetry, both orders, with and
    /// without the witness spaces; it does skip; fault 8 (skip every product
    /// of a covered row but the first by order) is seen by the check.
    #[test]
    fn the_skip_keeps_the_space() {
        let limits = HkyLimits::default();
        let mut skipped = 0u64;
        let mut fault_seen = false;
        for planted in [false, true] {
            for t in [3usize, 4] {
                let (ring, gens) = system(t, planted);
                for sym in [None, swap_first_two_blocks(t, 2)] {
                    for c in 3..=6 {
                        let (a, _) =
                            closure_fast2(&ring, &gens, c, &limits, &opts(true, true, sym.clone()));
                        for (order, wit) in [(0u8, 0u8), (1, 0), (0, 1), (1, 1), (0, 2), (1, 2)] {
                            let mut o = opts(true, true, sym.clone());
                            o.skip = true;
                            o.skip_order = order;
                            o.skip_witness = wit;
                            o.verify_closed = true;
                            let (b, sb) = closure_fast2(&ring, &gens, c, &limits, &o);
                            let tag = format!(
                                "planted {planted} t {t} c {c} order {order} witness {wit}"
                            );
                            assert_eq!(a.dims, b.dims, "{tag}");
                            assert_eq!(a.contains_one, b.contains_one, "{tag}");
                            if !b.contains_one {
                                assert_eq!(sb.verify_nonzero, 0, "{tag}");
                            }
                            skipped += sb.skipped_items;
                            o.fault = 8;
                            let (f, sf) = closure_fast2(&ring, &gens, c, &limits, &o);
                            fault_seen |= f.dims != a.dims
                                || f.contains_one != a.contains_one
                                || sf.verify_nonzero > 0;
                        }
                    }
                }
            }
        }
        assert!(skipped > 0, "the criterion must skip something");
        assert!(fault_seen, "fault 8 must be detected");
    }
}

#[cfg(test)]
mod elem_tests {
    //! `hky_coef`: the 16-bit element path (`u16` coefficients, `u32`
    //! accumulators, `p ≤ 46340`) does what the 32-bit path does: same
    //! profiles, ranks, `contains_one`, counts, and the same echelon basis
    //! (the exported `hky.basis/v1` files are byte-identical), and a
    //! checkpoint of either width resumes on the other.
    use super::*;
    use crate::cryptanalysis::f4_fp_tower::SquareRule;
    use crate::cryptanalysis::hky_closure_io::IoOptions;
    use crate::cryptanalysis::hky_fp_tower::fall_degrees;
    use crate::cryptanalysis::hky_fp_tower_fast::swap_first_two_blocks;

    /// 7681 (the paper's small prime) and the largest prime of the path.
    const PRIMES: [u64; 2] = [7681, 46337];

    fn kummer(p: u64, t: usize, top: u64) -> HkyRing {
        let mut rules = Vec::new();
        for b in 0..2 {
            for j in 0..t {
                let last = j + 1 == t;
                rules.push(SquareRule {
                    next: (!last).then_some((b * t + j + 1) as u8),
                    a: 0,
                    b: u64::from(!last),
                    c: 0,
                    d: if last { top } else { 0 },
                });
            }
        }
        HkyRing::new(p, rules, 0)
    }

    fn gen(ring: &HkyRing, t: usize, k: u64) -> NfPoly {
        let n = ring.n_vars();
        let e = |pairs: &[(usize, u32)]| {
            let mut v = vec![0u32; n];
            for &(i, x) in pairs {
                v[i] = x;
            }
            v
        };
        ring.from_raw(&[
            (e(&[(0, 2), (t, 2)]), 1),
            (e(&[(0, 1), (1, 1), (t, 1), (t + 1, 1)]), 7),
            (e(&[(0, 1), (t, 1)]), 17 + k),
            (e(&[(0, 2)]), 5),
            (e(&[(t, 2)]), 5),
            (e(&[(1, 1)]), 11),
            (e(&[(t + 1, 1)]), 11),
            (e(&[(0, 1)]), 9 + k),
            (e(&[(t, 1)]), 9 + k),
            (e(&[]), 23 + 7 * k),
        ])
    }

    /// Unit system (1 enters) or a consistent one (the root `(y0, p − y0)`
    /// planted: 1 is in no closure).
    fn system(p: u64, t: usize, planted: bool) -> (HkyRing, Vec<NfPoly>) {
        let y0 = 1234 % p;
        let mut top = y0;
        for _ in 0..t {
            top = top * top % p;
        }
        let ring = kummer(p, t, if planted { top } else { 3 });
        let g = gen(&ring, t, 3);
        if !planted {
            return (ring, vec![g]);
        }
        let mut point = Vec::new();
        for start in [y0, p - y0] {
            let mut y = start;
            for _ in 0..t {
                point.push(y);
                y = y * y % p;
            }
        }
        let value = ring.eval(&g, &point);
        let n = ring.n_vars();
        let shifted: Vec<(Vec<u32>, u64)> = g
            .iter()
            .map(|&(m, _, x)| ((0..n).map(|j| (m >> j & 1) as u32).collect(), x))
            .chain(std::iter::once((vec![0u32; n], (p - value) % p)))
            .collect();
        let h = ring.from_raw(&shifted);
        assert_eq!(ring.eval(&h, &point), 0);
        (ring, vec![h])
    }

    fn variants(t: usize) -> Vec<Fast2Options> {
        let mut out = Vec::new();
        for sym in [None, swap_first_two_blocks(t, 2)] {
            for (ir, dense_den, skip, wit) in
                [(0.0, 8, false, 0u8), (0.1, 2, false, 0), (0.1, 3, true, 1), (0.25, 8, true, 2)]
            {
                out.push(Fast2Options {
                    symmetry: sym.clone(),
                    interreduce: ir,
                    interreduce_min: 4,
                    interreduce_block: 3,
                    dense_num: 1,
                    dense_den,
                    sweep_ratio: 0,
                    sweep_tile_bytes: 64,
                    skip,
                    skip_witness: wit,
                    verify_closed: true,
                    ..Fast2Options::default()
                });
            }
        }
        out
    }

    fn same(a: &(Closure, Fast2Stats), b: &(Closure, Fast2Stats), tag: &str) {
        assert_eq!(a.0.dims, b.0.dims, "{tag}");
        assert_eq!(a.0.contains_one, b.0.contains_one, "{tag}");
        assert_eq!(a.0.censored, b.0.censored, "{tag}");
        assert_eq!(a.0.muladds, b.0.muladds, "{tag}");
        assert_eq!(a.0.rows_reduced, b.0.rows_reduced, "{tag}");
        assert_eq!(a.0.entries, b.0.entries, "{tag}");
        for (x, y) in [
            (a.1.zero, b.1.zero),
            (a.1.reducers, b.1.reducers),
            (a.1.products, b.1.products),
            (a.1.dense_rows, b.1.dense_rows),
            (a.1.sparse_rows, b.1.sparse_rows),
            (a.1.stored_words, b.1.stored_words),
            (a.1.peak_words, b.1.peak_words),
            (a.1.verify_products, b.1.verify_products),
            (a.1.verify_nonzero, b.1.verify_nonzero),
            (a.1.skipped_items, b.1.skipped_items),
        ] {
            assert_eq!(x, y, "{tag}");
        }
        assert_eq!(a.1.part_rank, b.1.part_rank, "{tag}");
    }

    #[test]
    fn u16_equals_u32_and_the_reference_on_small_primes() {
        let limits = HkyLimits::default();
        let (mut dense16, mut swept16) = (0u64, 0u64);
        for p in PRIMES {
            for t in [2usize, 3, 4] {
                for planted in [false, true] {
                    let (ring, gens) = system(p, t, planted);
                    let reference = fall_degrees(&ring, &gens, 1, 5, &limits);
                    for (i, o) in variants(t).into_iter().enumerate() {
                        let o32 = Fast2Options {
                            elem: Elem::U32,
                            ..o.clone()
                        };
                        let o16 = Fast2Options {
                            elem: Elem::U16,
                            ..o.clone()
                        };
                        let auto = fall_degrees_fast2(&ring, &gens, 1, 5, &limits, &o);
                        for (k, (x, y)) in reference.closures.iter().zip(&auto.closures).enumerate()
                        {
                            assert_eq!(x.dims, y.dims, "p {p} t {t} planted {planted} v {i} c {k}");
                            assert_eq!(x.contains_one, y.contains_one);
                        }
                        assert_eq!(reference.last_fall, auto.last_fall);
                        for c in 3..=5 {
                            let a = closure_fast2(&ring, &gens, c, &limits, &o32);
                            let b = closure_fast2(&ring, &gens, c, &limits, &o16);
                            assert_eq!(a.1.elem, "u32");
                            assert_eq!(b.1.elem, "u16");
                            same(&a, &b, &format!("p {p} t {t} planted {planted} v {i} c {c}"));
                            dense16 += b.1.dense_rows;
                            swept16 += b.1.swept_batches;
                            if planted && c == 5 {
                                assert!(!b.0.contains_one);
                                assert_eq!(b.1.verify_nonzero, 0);
                            }
                        }
                    }
                }
            }
        }
        assert!(dense16 > 0 && swept16 > 0, "dense rows and the sweep must run on u16");
    }

    fn tmp(name: &str) -> std::path::PathBuf {
        let d = std::env::temp_dir().join(format!("hky_elem_{}_{name}", std::process::id()));
        let _ = std::fs::remove_dir_all(&d);
        std::fs::create_dir_all(&d).unwrap();
        d
    }

    #[test]
    fn u16_and_u32_export_the_same_basis() {
        let limits = HkyLimits::default();
        let dir = tmp("export");
        let mut compared = 0;
        for p in PRIMES {
            for t in [3usize, 4] {
                let (ring, gens) = system(p, t, true);
                for (i, o) in variants(t).into_iter().enumerate() {
                    for c in [4u32, 5] {
                        let mut shas = Vec::new();
                        let mut files = Vec::new();
                        for (elem, name) in [(Elem::U32, "u32"), (Elem::U16, "u16")] {
                            let path = dir.join(format!("{p}-{t}-{i}-{c}-{name}.basis"));
                            let o = Fast2Options {
                                elem,
                                io: IoOptions {
                                    export: Some(path.to_string_lossy().into_owned()),
                                    ..Default::default()
                                },
                                ..o.clone()
                            };
                            let (cl, st) = closure_fast2(&ring, &gens, c, &limits, &o);
                            assert!(!cl.contains_one);
                            let ex = st.io.export.expect("exported");
                            assert!(ex.error.is_none());
                            assert_eq!(ex.profile, cl.dims);
                            shas.push(ex.content_sha256);
                            files.push(std::fs::read(&path).unwrap());
                        }
                        assert_eq!(shas[0], shas[1], "p {p} t {t} v {i} c {c}");
                        assert_eq!(files[0], files[1], "p {p} t {t} v {i} c {c}");
                        compared += 1;
                    }
                }
            }
        }
        assert!(compared >= 8);
        let _ = std::fs::remove_dir_all(&dir);
    }

    #[test]
    fn a_checkpoint_of_one_width_resumes_on_the_other() {
        let limits = HkyLimits::default();
        let dir = tmp("ckpt");
        let p = 7681;
        let t = 4;
        let (ring, gens) = system(p, t, true);
        let base = Fast2Options {
            symmetry: swap_first_two_blocks(t, 2),
            interreduce: 0.1,
            interreduce_min: 4,
            dense_den: 2,
            sweep_ratio: 0,
            sweep_tile_bytes: 64,
            skip: true,
            verify_closed: true,
            ..Fast2Options::default()
        };
        for (from, to) in [(Elem::U32, Elem::U16), (Elem::U16, Elem::U32)] {
            let c = 5;
            let ck = dir.join(format!("{from:?}-{to:?}"));
            let plain = closure_fast2(
                &ring,
                &gens,
                c,
                &limits,
                &Fast2Options {
                    elem: to,
                    ..base.clone()
                },
            );
            // a run of `from` leaves a checkpoint of some batch in the middle
            let (first, sf) = closure_fast2(
                &ring,
                &gens,
                c,
                &limits,
                &Fast2Options {
                    elem: from,
                    io: IoOptions {
                        checkpoint_dir: Some(ck.to_string_lossy().into_owned()),
                        checkpoint_every_batches: 3,
                        ..Default::default()
                    },
                    ..base.clone()
                },
            );
            assert!(sf.io.checkpoints >= 2, "{}", sf.io.checkpoints);
            assert!(sf.batches > 3);
            // `to` resumes from it and exports the basis; `plain` exports too
            let mut outs = Vec::new();
            for (resume, name) in [(true, "resumed"), (false, "plain")] {
                let path = ck.join(format!("{name}.basis"));
                let o = Fast2Options {
                    elem: to,
                    io: IoOptions {
                        checkpoint_dir: resume.then(|| ck.to_string_lossy().into_owned()),
                        resume,
                        export: Some(path.to_string_lossy().into_owned()),
                        ..Default::default()
                    },
                    ..base.clone()
                };
                let (cl, st) = closure_fast2(&ring, &gens, c, &limits, &o);
                if resume {
                    assert_eq!(st.io.resumes, 1);
                    assert!(st.io.resumed_at_batch > 0 && st.io.resumed_at_batch < sf.batches);
                }
                outs.push((cl, st, std::fs::read(&path).unwrap()));
            }
            let (r, pl) = (&outs[0], &outs[1]);
            assert_eq!(r.0.dims, plain.0.dims);
            assert_eq!(r.0.dims, first.dims);
            assert_eq!(r.0.contains_one, first.contains_one);
            assert_eq!(r.0.muladds, pl.0.muladds, "the resumed run does the rest of the same work");
            assert_eq!(r.0.rows_reduced, pl.0.rows_reduced);
            assert_eq!(r.1.verify_nonzero, 0);
            assert_eq!(r.2, pl.2, "same exported basis");
        }
        let _ = std::fs::remove_dir_all(&dir);
    }
}
