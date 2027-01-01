//! # The closure `V_{F,c}` in `S_m` multiplicity coordinates (`m = 3, 4`).
//!
//! This is the generic form of the `S_3` prototype
//! [`hky_fp_tower_sym3`](super::hky_fp_tower_sym3): the same construction,
//! with the group algebra, its primitive idempotents and the matrix units
//! built at run time for an arbitrary `S_m` instead of being written out by
//! hand for `S_3`. The proof is in
//! `records/hky_engine_sym3_20261219/SYMMETRY.md`; §2.2 of that file is the
//! `S_4` case this module implements.
//!
//! The `S_3` prototype is left untouched (except for making a handful of its
//! `F_p` linear-algebra helpers visible here instead of duplicating them), so
//! its recorded numbers stay bit-identical; [`closure_symm`] at `m = 3` is
//! checked against it in the tests (same profile, same per-component ranks,
//! same `contains_one`).
//!
//! ## The construction
//!
//! The ring of `experiments/msum-growth` with `--m` summands has `m` blocks
//! of `t = k` tower variables with identical chain rules (block `b` is
//! variables `b·t .. b·t+t−1`). `G = S_m` permutes the blocks by
//! degree-preserving `F_p`-algebra automorphisms (`π T_v π⁻¹ = T_{πv}`) and
//! the generator `NF(S_{m+1})` is `G`-invariant, so the closure `V = V_{F,c}`
//! is an `F_p[G]`-submodule of `M_{≤c}`.
//!
//! **Exactness condition.** The decomposition below is the Wedderburn
//! decomposition of `F_p[S_m]`, so it needs `p ∤ m!`; [`closure_symm`]
//! asserts it. For the paper primes `p ≡ 1 mod 2^k` with `p > 2^{k+1}` this
//! is automatic at the cells we run.
//!
//! Two facts (`SYMMETRY.md §1`):
//!
//! * **(A)** a `G`-invariant space closed under the `t` variables of block 0
//!   alone is closed under all `m·t` of them, since `T_{πv} = π T_v π⁻¹`;
//! * **(B)** every block-0 variable is fixed by `H = Stab(block 0) ≅ S_{m−1}`,
//!   so `T_v` commutes with `H` and preserves every `H`-isotypic subspace.
//!
//! The idempotents are taken **adapted to `H`**, which is what makes (B)
//! usable. We use the Gelfand–Tsetlin (Young–Jucys–Murphy) construction: the
//! YJM elements `X_k = Σ_{i<k} (i k)` of `F_p[S_m]` commute, and their joint
//! eigenspace projectors
//!
//! ```text
//! e_T = Π_{k=1}^{m−1} Π_{a ≠ c_T(k)} (X_k − a) / (c_T(k) − a)
//! ```
//!
//! — one per standard Young tableau `T` with `m` boxes, `c_T(k)` the content
//! `col − row` of the cell holding `k` — are a complete set of primitive
//! orthogonal idempotents of `F_p[S_m]`. (The inner product may range over
//! any superset of the joint spectrum containing no repeat of `c_T(k)`; we
//! use every possible content `−(m−1) .. m−1`.) They are automatically
//! adapted to the **whole** chain `S_1 ⊂ … ⊂ S_m`, hence to `H`: the
//! `H`-irrep carried by `e_T` is the shape of `T` with its largest entry
//! removed. That is the branching rule, which for symmetric groups is
//! multiplicity-free — the observation of `SYMMETRY.md §2.2` that makes a
//! canonical `p_1^λ` well defined. Here the chain's last point is **ring
//! block 0**, so the chain's `S_{m−1}` is exactly `H`.
//!
//! Tableaux of a common shape `λ` index the rows of one Wedderburn block, so
//! `e_T ↔ E_{TT}`. For each `λ` we fix the first tableau `T1(λ)` and build
//! the matrix units `e_{T,T1}` and `e_{T1,T}` (`SYMMETRY.md §2`), normalised
//! so `e_{T1,T} e_{T,T1} = e_{T1,T1}`. Then
//!
//! ```text
//! V = ⊕_λ ⊕_T e_{T,T1} U_λ,   U_λ := e_{T1,T1} V,   dim V = Σ_λ d_λ · dim U_λ
//! ```
//!
//! and only the `U_λ` are stored — one echelon each, in multiplicity
//! coordinates. Dense-style memory is `Σ_λ (#columns of U_λ)²` instead of
//! `N²` (no symmetry) or `2·(N/2)²` (the involution split the production
//! engine uses): the model is `1/|G|` of full dense, i.e. `2/|G|` of the
//! split — `×1/3` for `S_3`, `×1/12` for `S_4`.
//!
//! ## The closure step, and the copy factor
//!
//! A stored row `u ∈ U_λ` contributes `d_λ` copies `e_{T,T1}u`, one per
//! tableau `T` of shape `λ`. They are **not** related by `H` (they are
//! related by `e_{T,T1}`, which uses group elements moving block 0), so each
//! is lifted to `M` and multiplied by `T_v` separately: a bounded copy factor
//! `d_λ`, not a blow-up, and the reason the compute win is smaller than the
//! memory win. Copy `T` lies in the `H`-isotypic component `χ = htype(T)`,
//! and so does `T_v · (copy)` by (B); it is reinserted by projecting with
//! `e_{T1(λ'),T'}` for **every** `(λ', T')` with `htype(T') = χ`, since
//! `c_χ = Σ_{htype(T') = χ} e_{T'T'}` and
//! `e_{T'T'} y = e_{T',T1}(e_{T1,T'} y)` with `e_{T1,T'} y ∈ U_{λ'}`.
//!
//! Driving all `d_λ` copies is exactly what makes the scheme sound.
//! [`SymmMode::NaiveTrivial`] is the negative control: it closes `U_triv`
//! alone under `h ↦ e_triv T_v h`, which computes the least `e_triv`-closed
//! space and collapses far below `V`.
//!
//! Exact, single pass, no skipping, no interreduction: a pilot instrument.
//! It is a **memory** construction; no sparse path is implemented, so no
//! speed claim is made for it against the split engine.
//!
//! ## Parallelism
//!
//! The closure loop is parallel in both of its stages, and the schedule --
//! which products are formed, and the order in which rows meet the echelons
//! -- is the single-threaded one, whatever the thread count
//! (`symm_schedule_does_not_depend_on_the_thread_count` pins `products`,
//! `inserted` and `muladds`). A batch of queue items has its copies,
//! products and projections formed by rayon into per-worker buffers (none of
//! that reads a mutable echelon); its rows are then reduced and inserted,
//! one chain per block, the chains running in parallel because rows for
//! different blocks commute exactly.
//!
//! Blocks alone do not fill a machine: at `m = 3` there are three of them and
//! the `(2,1)` block carries most of the work. So the reduction **inside** a
//! block is parallel too (`SymmOptions::par_reduce`, on by default, after
//! `par_second` of [`hky_fp_tower_fast2`](super::hky_fp_tower_fast2)): the
//! batch's candidates are reduced against a frozen echelon in parallel and
//! accepted serially in a fixed order, round by round. Re-reducing the
//! candidates a round rejected is repeated work, so the cost counters
//! (`muladds`, `products`) move, and they depend on `SymmOptions::batch`;
//! the space -- `dims`, `block_rank`, `contains_one`, `inserted` -- does
//! not, at any thread count or batch size.

use std::collections::HashMap;
use std::sync::{Arc, Mutex};
use std::time::Instant;

use rayon::prelude::*;

use crate::cryptanalysis::hky_fp_tower::{HkyRing, NfPoly};
use crate::cryptanalysis::hky_fp_tower_fast::{
    detect_simd, mul_tower_var_pub as mul_tower_var, RowS, Simd,
};
use crate::cryptanalysis::hky_fp_tower_sym3::{
    image_basis, inverse, make_proj, mat_vec, Ctx, Ech,
};

const NONE: u32 = u32::MAX;

/// A block column that no formed product covers ([`SymmOptions::skip`]).
const NO_COVER: u16 = u16::MAX;

/// PROOF.md §3 case 3: the products of a row of block `lam` whose leading
/// block column is `lead` need not be formed for a variable of order `kb`,
/// because the column is covered with a strictly smaller order. Faults 6 and
/// 8 (negative controls) accept an equal order and any order; the proof
/// covers neither.
fn covered(cover: &[Vec<u16>], lam: usize, lead: u32, kb: u16, fault: u8) -> bool {
    let x = cover[lam][lead as usize];
    x != NO_COVER && (x < kb || (fault == 6 && x == kb) || fault == 8)
}

/// Index of the trivial irrep (shape `(m)`); it is first by construction
/// (partitions are generated in descending lexicographic order), matching the
/// `S_3` prototype's `TRIV = 0`.
pub const TRIV: usize = 0;

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum RowStore {
    /// Upstream's rule: dense when `nnz · 3 > span`.
    Hybrid,
    /// Every row dense from its lead (the pre-2026-12-26 store).
    Dense,
    /// Every row sparse.
    Sparse,
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum SymmMode {
    /// All multiplicity spaces (sound).
    Full,
    /// `U_triv` alone, closed under `e_triv T_v` (negative control: unsound).
    NaiveTrivial,
}

#[derive(Clone, Debug)]
pub struct SymmOptions {
    pub mode: SymmMode,
    /// Closedness check of the reconstructed `M`-space under every variable.
    pub verify: bool,
    /// Which row store the per-block echelons use. The hybrid sparse/dense
    /// store is the default; `Dense` is the representation this engine used
    /// before 2026-12-26, kept so a run can be compared against the one the
    /// recorded numbers were taken with, and `Sparse` is the floor. The
    /// choice must not change any output but `row_words`, `row_bytes`,
    /// `sparse_rows`, `dense_rows`, `muladds` and the time.
    pub store: RowStore,
    /// Worker threads for the parallel product/projection pass. `0` uses the
    /// ambient rayon pool (what [`Fast2Options`](super::hky_fp_tower_fast2)
    /// does: there the caller installs a pool); any other value builds a
    /// private pool of that size for the run. The schedule does **not**
    /// depend on it: see `symm_schedule_does_not_depend_on_the_thread_count`.
    pub threads: usize,
    /// Queue items taken at once (their products are formed and projected in
    /// parallel, then reduced and inserted). Which products are formed does
    /// not depend on it -- product formation reads no echelon row that the
    /// batch itself could add -- so with [`SymmOptions::par_reduce`] off the
    /// whole schedule is independent of it and it only trades peak memory
    /// for parallel slack. With `par_reduce` on it also sets how many
    /// candidates a reduction round sees, so it moves the cost counters
    /// (not the space): see `par_reduce`.
    pub batch: usize,
    /// The lead-cover skip (`records/hky_engine_symm_skip_20261226/PROOF.md`,
    /// the isotypic adaptation of
    /// `records/hky_engine_skip_20261118/PROOF.md`). Fix an injective order
    /// `κ` on the `t` block-0 variables. When a formed product's raw
    /// projection into block `λ` has its leading column `ℓ` one degree above
    /// the source row, `ℓ` is *covered* in `λ` with `κ(a)` for the variable
    /// `a` that made it; a queued item `(r, b)` whose row `r` of block `λ`
    /// has leading column covered with some `κ₀ < κ(b)` is dropped — before
    /// `r` is lifted to its `d_λ` copies, so the whole fan-out is saved.
    /// The final span, hence `dims`, `block_rank` and `contains_one`, is
    /// unchanged; only the counters and the stored basis differ.
    ///
    /// **Default `false`.** Only honoured in [`SymmMode::Full`]: the proof
    /// is about the true closure, not about the `NaiveTrivial` control.
    ///
    /// Covers from formed products alone turn out to skip almost nothing
    /// here (46 of 33,190 items at m=3, k=5), because this engine serves one
    /// row at a time, so a cover minted while an item is served arrives after
    /// the rows that could have used it. The witness source below is what
    /// buys the saving; upstream's labelled semi-echelon is not implemented.
    pub skip: bool,
    /// `κ`: 0 increasing in the block-0 variable index, anything else
    /// (the upstream default) decreasing. Main's `skip_order_desc: bool`
    /// (PR #720), dropped in the 2026-12-26 reconciliation, is this field:
    /// its `true` is `skip_order == 1`, its `false` is `skip_order == 0`.
    pub skip_order: u8,
    /// Witnesses at insertion (PROOF.md §2.3, upstream's `skip_witness`).
    /// 0: only the covers of formed products — which on these cells is
    /// almost nothing, because a cover minted while an item is served
    /// arrives after the rows that could use it were served. 1: when a row
    /// `s` of degree `d − 1 ≤ c − 2` is inserted, the leading column of
    /// every projection of `x_a · (copy of s)` that has degree `d` covers
    /// that column with `κ(a)`. Only `top_{d−1}(s)` decides those leads, so
    /// the pass lifts and multiplies the top-degree part alone and never
    /// reduces; the saving it buys is the echelon work of the items it lets
    /// the server drop. Upstream's labelled semi-echelon (`skip_witness 2`)
    /// is not implemented here.
    pub skip_witness: u8,
    /// Negative controls outside the proof, as upstream: 6 also skips when
    /// `κ₀ = κ(b)`, 7 takes covers from leads of any degree, 8 skips
    /// whenever the leading column is covered at all. 0: the proved rule.
    pub skip_fault: u8,
    /// Parallelise the reduction **inside** a block (round scheme, after
    /// `hky_fp_tower_fast2`'s `par_second`). With it off, a block's batch is
    /// one serial reduce-and-insert chain, as before 2026-12-26; blocks still
    /// run in parallel with each other. With it on, a block's batch is driven
    /// in deterministic rounds: every pending candidate is reduced against a
    /// *frozen* echelon in parallel, then, serially and in the candidates'
    /// fixed order, a candidate whose leading column is still free is
    /// inserted; the rest are re-reduced in the next round against the
    /// enlarged echelon.
    ///
    /// The re-reduction is repeated work, so `muladds` rises
    /// ([`SymmClosure::requeue_muladds`] is exactly how much). The span is
    /// not affected: a batch still ends with the same echelon span, and the
    /// set of leading columns of a space is independent of the order rows
    /// meet it, so `dims`, `block_rank`, `contains_one` and `inserted` are
    /// the same. The *stored rows* differ above their leads (an echelon is
    /// not unique), so later products, and with them `products`, `muladds`
    /// and the skip's covers, do differ.
    ///
    /// Rounds are deterministic: the parallel phase only reads an immutable
    /// echelon and the serial phase runs in a fixed order, so every counter
    /// is identical at 1, 2 and 4 threads
    /// (`symm_schedule_does_not_depend_on_the_thread_count`). Unlike the
    /// serial path, the cost counters **do** depend on [`SymmOptions::batch`]
    /// — a wider batch offers more candidates per round, so more of them
    /// collide and are re-reduced. The space does not.
    pub par_reduce: bool,
}

impl Default for SymmOptions {
    fn default() -> Self {
        SymmOptions {
            mode: SymmMode::Full,
            verify: false,
            store: RowStore::Hybrid,
            threads: 0,
            batch: 64,
            skip: false,
            skip_order: 1,
            skip_witness: 1,
            skip_fault: 0,
            par_reduce: true,
        }
    }
}

#[derive(Clone, Debug, Default)]
pub struct SymmClosure {
    pub m: usize,
    pub c: u32,
    pub cols: u64,
    /// `dims[d] = dim (V ∩ M_{≤d}) = Σ_λ d_λ · #rows of U_λ with lead deg ≤ d`.
    pub dims: Vec<u64>,
    pub contains_one: bool,
    /// Irrep labels, e.g. `["(4)", "(3,1)", "(2,2)", "(2,1,1)", "(1,1,1,1)"]`.
    pub block_name: Vec<String>,
    /// `d_λ`: how much each stored row of block `λ` contributes to `dim V`.
    pub block_dim: Vec<u64>,
    pub block_cols: Vec<u64>,
    pub block_rank: Vec<u64>,
    /// Density census of the stored echelons: `Σ` stored width and `Σ`
    /// non-zeros. Read-only, computed after the run. With the hybrid store
    /// `row_words` is what the rows actually occupy; with `dense_rows` it is
    /// what a dense-from-lead store occupies, which is what the 2026-12-25
    /// census measured.
    pub row_words: u64,
    pub row_nnz: u64,
    /// How the stored rows split between the two representations.
    pub sparse_rows: u64,
    pub dense_rows: u64,
    /// Bytes the stored rows actually occupy (sparse entries cost 8, dense
    /// words 4). This, not `row_words`, is what the stores cost.
    pub row_bytes: u64,
    /// Covers recorded by source 1 (formed products), and projections whose
    /// lead fell below `deg(s) + 1` so that they covered nothing (a degree
    /// fall). Source 1 only: the witness pass has its own counter,
    /// `witness_products`.
    pub covers_set: u64,
    pub cover_falls: u64,
    pub muladds: u64,
    pub products: u64,
    pub inserted: u64,
    pub verify_products: u64,
    pub verify_nonzero: u64,
    /// [`SymmOptions::skip`]: whether the skip was active in this run.
    pub skip_on: bool,
    /// Product items (stored row × block-0 variable) that reached the
    /// server, and of those the ones dropped by the lead-cover criterion.
    /// The items actually served are `queued_items - skipped_items` (what
    /// main's `served_items` counted before the two skips were reconciled).
    pub queued_items: u64,
    pub skipped_items: u64,
    /// [`SymmOptions::skip_witness`]: products formed by the witness pass
    /// (top-degree parts, never reduced) and the seconds it took.
    pub witness_products: u64,
    pub witness_ms: f64,
    /// Block columns carrying a cover at the end of the run (0 with the
    /// skip off, where no cover is recorded).
    pub covered_cols: u64,
    pub ms: f64,
    pub simd: &'static str,
    /// Threads the parallel pass actually ran on (not answer-bearing).
    pub threads: usize,
    /// Batches the BFS loop consumed (not answer-bearing).
    pub batches: u64,
    /// [`SymmOptions::par_reduce`]: reduction rounds run (summed over blocks
    /// and batches; one per block-batch with the round scheme off), pending
    /// candidates sent to a later round because their leading column was
    /// claimed first, and the `muladds` spent in rounds after a block-batch's
    /// first. A requeued candidate resumes where the round left it
    /// ([`Cand::Reduced`]), so `requeue_muladds` is continuation, not
    /// repetition; what the scheme costs against the serial chain is the
    /// difference in total `muladds` (and the per-round rescan, which is not
    /// a `muladd`).
    pub rounds: u64,
    pub requeued: u64,
    pub requeue_muladds: u64,
    /// Bytes of coefficient payload the batched loop holds in flight, the
    /// largest any single batch reached: the lifted row copies, the formed
    /// projections waiting to be inserted, and (with the round scheme) the
    /// candidates a block still has pending, summed over blocks. These are
    /// the allocations peak RSS carries on top of the stored echelons and
    /// the space, so they are what `SymmOptions::batch` actually buys and
    /// costs. Payload only: `Vec` headers and allocator slack are not
    /// counted, so each is a floor on the real cost, not a bound.
    pub copies_bytes_peak: u64,
    pub formed_bytes_peak: u64,
    pub pending_bytes_peak: u64,
}

// ── permutations of the m blocks ────────────────────────────────────────

type Perm = Vec<u8>;

/// Every permutation of `0..m`, lexicographically; the identity is first.
fn all_perms(m: usize) -> Vec<Perm> {
    let mut cur: Perm = (0..m as u8).collect();
    let mut out = vec![cur.clone()];
    loop {
        let mut i = m;
        while i > 1 && cur[i - 2] >= cur[i - 1] {
            i -= 1;
        }
        if i <= 1 {
            break;
        }
        let mut j = m - 1;
        while cur[j] <= cur[i - 2] {
            j -= 1;
        }
        cur.swap(i - 2, j);
        cur[i - 1..].reverse();
        out.push(cur.clone());
    }
    out
}

fn compose(a: &[u8], b: &[u8]) -> Perm {
    b.iter().map(|&i| a[i as usize]).collect()
}

/// `π` applied to a square-free monomial mask: block `b` moves to `π(b)`.
fn act(p: &[u8], mask: u64, t: usize) -> u64 {
    let full = (1u64 << t) - 1;
    let mut out = 0;
    for (b, &pb) in p.iter().enumerate() {
        out |= ((mask >> (b * t)) & full) << (pb as usize * t);
    }
    out
}

/// `F_p[S_m]`: elements are coefficient vectors over `els`.
struct Group {
    m: usize,
    p: u64,
    els: Vec<Perm>,
    mult: Vec<Vec<usize>>,
    n: usize,
}

impl Group {
    fn new(m: usize, p: u64) -> Group {
        let els = all_perms(m);
        let n = els.len();
        let idx: HashMap<Perm, usize> =
            els.iter().cloned().enumerate().map(|(i, g)| (g, i)).collect();
        let mult: Vec<Vec<usize>> = (0..n)
            .map(|i| (0..n).map(|j| idx[&compose(&els[i], &els[j])]).collect())
            .collect();
        Group { m, p, els, mult, n }
    }

    fn zero(&self) -> Vec<u64> {
        vec![0u64; self.n]
    }
    fn delta(&self, g: usize) -> Vec<u64> {
        let mut v = self.zero();
        v[g] = 1 % self.p;
        v
    }
    fn one(&self) -> Vec<u64> {
        self.delta(0)
    }
    fn add(&self, a: &[u64], b: &[u64]) -> Vec<u64> {
        (0..self.n).map(|i| (a[i] + b[i]) % self.p).collect()
    }
    fn sub(&self, a: &[u64], b: &[u64]) -> Vec<u64> {
        (0..self.n).map(|i| (a[i] + (self.p - b[i] % self.p)) % self.p).collect()
    }
    fn scale(&self, a: &[u64], s: u64) -> Vec<u64> {
        a.iter().map(|&x| x % self.p * (s % self.p) % self.p).collect()
    }
    fn prod(&self, a: &[u64], b: &[u64]) -> Vec<u64> {
        let mut c = self.zero();
        for i in 0..self.n {
            if a[i] == 0 {
                continue;
            }
            for j in 0..self.n {
                if b[j] == 0 {
                    continue;
                }
                let k = self.mult[i][j];
                c[k] = (c[k] + a[i] * b[j]) % self.p;
            }
        }
        c
    }
    fn is_zero(&self, a: &[u64]) -> bool {
        a.iter().all(|&x| x % self.p == 0)
    }

    /// Transposition of the two **chain points** `i`, `j` (`0..m−1`). The
    /// chain's last point `m−1` is ring block 0, so the chain's `S_{m−1}`
    /// (points `0..m−2`) is exactly `H = Stab(block 0)`.
    fn chain_transposition(&self, i: usize, j: usize) -> Vec<u64> {
        let rb = |x: usize| (x + 1) % self.m;
        let mut g: Perm = (0..self.m as u8).collect();
        g.swap(rb(i), rb(j));
        let pos = self.els.iter().position(|e| *e == g).expect("symm: group closed");
        self.delta(pos)
    }

    /// Young–Jucys–Murphy element `X_k = Σ_{i<k} (i k)`, in chain points.
    fn yjm(&self, k: usize) -> Vec<u64> {
        let mut x = self.zero();
        for i in 0..k {
            x = self.add(&x, &self.chain_transposition(i, k));
        }
        x
    }

    /// The `|O|×|O|` matrix of a group-algebra element acting on an orbit
    /// with slot order `order`: `(A v)[r] = Σ_s A[r][s] v[s]`.
    fn op(&self, elt: &[u64], order: &[u64], t: usize) -> Vec<Vec<u64>> {
        let n = order.len();
        let pos: HashMap<u64, usize> = order.iter().enumerate().map(|(i, &m)| (m, i)).collect();
        let mut a = vec![vec![0u64; n]; n];
        for (i, &coef) in elt.iter().enumerate() {
            if coef == 0 {
                continue;
            }
            for (s, &m) in order.iter().enumerate() {
                let r = pos[&act(&self.els[i], m, t)];
                a[r][s] = (a[r][s] + coef) % self.p;
            }
        }
        a
    }
}

// ── partitions, standard Young tableaux, branching ──────────────────────

/// Partitions of `m`, descending lexicographic: `(m)` first, `(1^m)` last.
fn partitions(m: usize) -> Vec<Vec<usize>> {
    fn rec(left: usize, max: usize, cur: &mut Vec<usize>, out: &mut Vec<Vec<usize>>) {
        if left == 0 {
            out.push(cur.clone());
            return;
        }
        for part in (1..=max.min(left)).rev() {
            cur.push(part);
            rec(left - part, part, cur, out);
            cur.pop();
        }
    }
    let mut out = Vec::new();
    rec(m, m, &mut Vec::new(), &mut out);
    out
}

/// A standard Young tableau with entries `0..m−1`, as `cell[e] = (row, col)`.
#[derive(Clone, Debug, PartialEq, Eq)]
struct Tab {
    cell: Vec<(usize, usize)>,
}

impl Tab {
    /// Content vector `c(k) = col − row` of the cell holding `k`.
    fn contents(&self) -> Vec<i64> {
        self.cell.iter().map(|&(r, c)| c as i64 - r as i64).collect()
    }
    /// Shape of the tableau with its largest entry removed: the `H`-irrep
    /// carried by `e_T` (branching rule).
    fn restricted_shape(&self) -> Vec<usize> {
        let m = self.cell.len();
        let mut rows: Vec<usize> = Vec::new();
        for &(r, _) in &self.cell[..m - 1] {
            if rows.len() <= r {
                rows.resize(r + 1, 0);
            }
            rows[r] += 1;
        }
        rows
    }
}

/// Standard Young tableaux of a shape, in a fixed order; the first one fills
/// row 0 first and is used as the canonical stored row `T1`.
fn standard_tableaux(shape: &[usize]) -> Vec<Tab> {
    fn rec(
        e: usize,
        m: usize,
        shape: &[usize],
        lens: &mut Vec<usize>,
        cell: &mut Vec<(usize, usize)>,
        out: &mut Vec<Tab>,
    ) {
        if e == m {
            out.push(Tab { cell: cell.clone() });
            return;
        }
        for r in 0..shape.len() {
            if lens[r] >= shape[r] || (r > 0 && lens[r - 1] <= lens[r]) {
                continue;
            }
            cell[e] = (r, lens[r]);
            lens[r] += 1;
            rec(e + 1, m, shape, lens, cell, out);
            lens[r] -= 1;
        }
    }
    let m: usize = shape.iter().sum();
    let mut out = Vec::new();
    rec(0, m, shape, &mut vec![0; shape.len()], &mut vec![(0, 0); m], &mut out);
    out
}

fn shape_name(shape: &[usize]) -> String {
    let body: Vec<String> = shape.iter().map(|x| x.to_string()).collect();
    format!("({})", body.join(","))
}

/// One Wedderburn block of `F_p[S_m]`, in `H`-adapted (Gelfand–Tsetlin) form.
struct Irrep {
    shape: Vec<usize>,
    /// `e_{T,T1}` per tableau `T` of this shape (`e_{T1,T1}` at index 0).
    from_t1: Vec<Vec<u64>>,
    /// `e_{T1,T}` per tableau `T` (`e_{T1,T1}` at index 0).
    to_t1: Vec<Vec<u64>>,
    /// `H`-irrep index (into `partitions(m−1)`) carried by each `e_{T,T}`.
    htype: Vec<usize>,
}

/// The `H`-adapted decomposition of `F_p[S_m]`.
struct Reps {
    irreps: Vec<Irrep>,
    /// `targets[χ]` = every `(λ, i)` with `htype(λ,i) = χ`: the projections
    /// to apply to a product landing in the `χ`-isotypic component.
    targets: Vec<Vec<(usize, usize)>>,
}

impl Reps {
    fn new(g: &Group) -> Reps {
        let m = g.m;
        let p = g.p;
        let hparts = partitions(m - 1);
        let hindex: HashMap<Vec<usize>, usize> =
            hparts.iter().cloned().enumerate().map(|(i, s)| (s, i)).collect();
        let xs: Vec<Vec<u64>> = (0..m).map(|k| g.yjm(k)).collect();
        let span = (m - 1) as i64;
        let candidates: Vec<i64> = (-span..=span).collect();
        let mut irreps: Vec<Irrep> = Vec::new();
        let mut all_prim: Vec<Vec<u64>> = Vec::new();
        for shape in partitions(m) {
            let tabs = standard_tableaux(&shape);
            let prim: Vec<Vec<u64>> = tabs
                .iter()
                .map(|tab| {
                    let cont = tab.contents();
                    let mut e = g.one();
                    for k in 1..m {
                        let ck = cont[k];
                        for &a in &candidates {
                            if a == ck {
                                continue;
                            }
                            let shift = (((a % p as i64) + p as i64) as u64) % p;
                            let factor = g.sub(&xs[k], &g.scale(&g.one(), shift));
                            let den = (((ck - a) % p as i64 + p as i64) as u64) % p;
                            e = g.scale(&g.prod(&e, &factor), inverse(den, p));
                        }
                    }
                    e
                })
                .collect();
            for e in &prim {
                assert!(
                    !g.is_zero(e),
                    "symm: the Gelfand-Tsetlin idempotent of shape {} vanished",
                    shape_name(&shape)
                );
                assert_eq!(g.prod(e, e), *e, "symm: e_T is not idempotent");
                all_prim.push(e.clone());
            }
            let d = tabs.len();
            let mut from_t1 = vec![prim[0].clone()];
            let mut to_t1 = vec![prim[0].clone()];
            for i in 1..d {
                // e_T F_p[G] e_T1 is one-dimensional and non-zero (same block)
                let a = (0..g.n)
                    .map(|gi| g.prod(&g.prod(&prim[i], &g.delta(gi)), &prim[0]))
                    .find(|x| !g.is_zero(x))
                    .expect("symm: e_T F_p[G] e_T1 non-zero");
                let b = (0..g.n)
                    .map(|gi| g.prod(&g.prod(&prim[0], &g.delta(gi)), &prim[i]))
                    .find(|x| !g.is_zero(x))
                    .expect("symm: e_T1 F_p[G] e_T non-zero");
                let chk = g.prod(&b, &a); // = α · e_{T1,T1}
                let pos = prim[0].iter().position(|&x| x % p != 0).unwrap();
                let alpha = chk[pos] % p * inverse(prim[0][pos] % p, p) % p;
                assert!(alpha != 0, "symm: matrix-unit normalisation degenerate");
                let b = g.scale(&b, inverse(alpha, p));
                assert_eq!(g.prod(&b, &a), prim[0], "symm: e_T1T e_TT1 = e_T1T1");
                assert_eq!(g.prod(&a, &b), prim[i], "symm: e_TT1 e_T1T = e_TT");
                from_t1.push(a);
                to_t1.push(b);
            }
            let htype: Vec<usize> =
                tabs.iter().map(|t| hindex[&t.restricted_shape()]).collect();
            irreps.push(Irrep { shape, from_t1, to_t1, htype });
        }
        let mut sum = g.zero();
        for e in &all_prim {
            sum = g.add(&sum, e);
        }
        assert_eq!(sum, g.one(), "symm: Σ_T e_T ≠ 1");
        for i in 0..all_prim.len() {
            for j in 0..i {
                assert!(
                    g.is_zero(&g.prod(&all_prim[i], &all_prim[j])),
                    "symm: primitive idempotents are not orthogonal"
                );
            }
        }
        let mut targets = vec![Vec::new(); hparts.len()];
        for (li, ir) in irreps.iter().enumerate() {
            for (ti, &h) in ir.htype.iter().enumerate() {
                targets[h].push((li, ti));
            }
        }
        Reps { irreps, targets }
    }
}

// ── orbits ──────────────────────────────────────────────────────────────

/// Per-orbit lift/project tables, shared between orbits of the same type
/// (identical slot-permutation action), which is where most of the build
/// cost and the table memory would otherwise go.
struct Tables {
    /// `lift[λ][i]`: the `e_{T_i,T1}` images of this orbit's `U_λ` basis
    /// (`ncoord[λ]` slot vectors of length `|O|`).
    lift: Vec<Vec<Vec<Vec<u64>>>>,
    /// `proj[λ][i]`: `ncoord[λ] × |O|`, the `e_{T1,T_i}` coordinate functional.
    proj: Vec<Vec<Vec<Vec<u64>>>>,
    ncoord: Vec<usize>,
}

struct Orbit {
    deg: u8,
    slots: Vec<u64>,
    /// First block column of this orbit per irrep (`NONE` if `ncoord = 0`).
    col: Vec<u32>,
    tab: Arc<Tables>,
}

fn build_tables(g: &Group, reps: &Reps, order: &[u64], t: usize, p: u64) -> Tables {
    let mut lift = Vec::with_capacity(reps.irreps.len());
    let mut proj = Vec::with_capacity(reps.irreps.len());
    let mut ncoord = Vec::with_capacity(reps.irreps.len());
    for ir in &reps.irreps {
        let m11 = g.op(&ir.from_t1[0], order, t);
        let base = image_basis(&m11, p);
        ncoord.push(base.len());
        let mut lifts = Vec::with_capacity(ir.from_t1.len());
        let mut projs = Vec::with_capacity(ir.to_t1.len());
        for i in 0..ir.from_t1.len() {
            if base.is_empty() {
                lifts.push(Vec::new());
                projs.push(Vec::new());
                continue;
            }
            let mi = g.op(&ir.from_t1[i], order, t);
            lifts.push(base.iter().map(|b| mat_vec(&mi, b, p)).collect());
            let mti = g.op(&ir.to_t1[i], order, t);
            projs.push(make_proj(&base, &mti, p));
        }
        lift.push(lifts);
        proj.push(projs);
    }
    Tables { lift, proj, ncoord }
}

// ── the space ───────────────────────────────────────────────────────────

struct Space {
    p: u64,
    t: usize,
    m: usize,
    nblk: usize,
    monos: Vec<u64>,
    index: HashMap<u64, u32>,
    mono_orbit: Vec<u32>,
    mono_slot: Vec<u8>,
    orbits: Vec<Orbit>,
    col_orbit: Vec<Vec<(u32, u8)>>,
    col_deg: Vec<Vec<u8>>,
    prod_off: Vec<u32>,
    prod_dat: Vec<(u32, u32)>,
    /// `d_λ`.
    dim: Vec<u64>,
    htype: Vec<Vec<usize>>,
    targets: Vec<Vec<(usize, usize)>>,
    names: Vec<String>,
}

impl Space {
    fn build(ring: &HkyRing, m: usize, t: usize, c: u32) -> Space {
        let p = ring.p;
        let nt = m * t;
        let g = Group::new(m, p);
        let reps = Reps::new(&g);
        let nblk = reps.irreps.len();
        let mut monos: Vec<u64> = Vec::new();
        fn rec(start: usize, nt: usize, left: u32, cur: u64, out: &mut Vec<u64>) {
            out.push(cur);
            if left == 0 {
                return;
            }
            for j in start..nt {
                rec(j + 1, nt, left - 1, cur | 1 << j, out);
            }
        }
        rec(0, nt, c, 0, &mut monos);
        monos.sort_unstable_by(|a, b| (b.count_ones(), b).cmp(&(a.count_ones(), a)));
        let index: HashMap<u64, u32> =
            monos.iter().enumerate().map(|(i, &x)| (x, i as u32)).collect();
        let mut mono_orbit = vec![NONE; monos.len()];
        let mut mono_slot = vec![0u8; monos.len()];
        let mut orbits: Vec<Orbit> = Vec::new();
        let mut col_orbit: Vec<Vec<(u32, u8)>> = vec![Vec::new(); nblk];
        let mut col_deg: Vec<Vec<u8>> = vec![Vec::new(); nblk];
        let mut cache: HashMap<Vec<Vec<u8>>, Arc<Tables>> = HashMap::new();
        for (mi, &mask) in monos.iter().enumerate() {
            if mono_orbit[mi] != NONE {
                continue;
            }
            let mut order: Vec<u64> = Vec::new();
            for e in &g.els {
                let x = act(e, mask, t);
                if !order.contains(&x) {
                    order.push(x);
                }
            }
            let oid = orbits.len() as u32;
            for (s, &x) in order.iter().enumerate() {
                let col = index[&x];
                mono_orbit[col as usize] = oid;
                mono_slot[col as usize] = s as u8;
            }
            let spos: HashMap<u64, u8> =
                order.iter().enumerate().map(|(i, &x)| (x, i as u8)).collect();
            let key: Vec<Vec<u8>> = g
                .els
                .iter()
                .map(|e| order.iter().map(|&x| spos[&act(e, x, t)]).collect())
                .collect();
            let tab = cache
                .entry(key)
                .or_insert_with(|| Arc::new(build_tables(&g, &reps, &order, t, p)))
                .clone();
            let deg = mask.count_ones() as u8;
            let mut col = vec![NONE; nblk];
            for b in 0..nblk {
                if tab.ncoord[b] > 0 {
                    col[b] = col_orbit[b].len() as u32;
                    for j in 0..tab.ncoord[b] {
                        col_orbit[b].push((oid, j as u8));
                        col_deg[b].push(deg);
                    }
                }
            }
            orbits.push(Orbit { deg, slots: order, col, tab });
        }
        let mut prod_off: Vec<u32> = Vec::with_capacity(nt * monos.len() + 1);
        let mut prod_dat: Vec<(u32, u32)> = Vec::new();
        let mut tmp = Vec::new();
        prod_off.push(0);
        for v in 0..nt {
            for &mask in &monos {
                tmp.clear();
                mul_tower_var(ring, mask, v, 1, &mut tmp);
                tmp.sort_unstable();
                let mut i = 0;
                while i < tmp.len() {
                    let k = tmp[i].0;
                    let mut sum = 0u64;
                    while i < tmp.len() && tmp[i].0 == k {
                        sum = (sum + tmp[i].1) % p;
                        i += 1;
                    }
                    if sum == 0 {
                        continue;
                    }
                    match index.get(&k) {
                        Some(&col) => prod_dat.push((col, sum as u32)),
                        None => assert!(
                            mask.count_ones() == c,
                            "symm: product left M_{{≤c}} from degree < c"
                        ),
                    }
                }
                prod_off.push(prod_dat.len() as u32);
            }
        }
        Space {
            p,
            t,
            m,
            nblk,
            monos,
            index,
            mono_orbit,
            mono_slot,
            orbits,
            col_orbit,
            col_deg,
            prod_off,
            prod_dat,
            dim: reps.irreps.iter().map(|r| r.from_t1.len() as u64).collect(),
            htype: reps.irreps.iter().map(|r| r.htype.clone()).collect(),
            targets: reps.targets.clone(),
            names: reps.irreps.iter().map(|r| shape_name(&r.shape)).collect(),
        }
    }

    fn prod(&self, v: usize, mono: usize) -> &[(u32, u32)] {
        let i = v * self.monos.len() + mono;
        &self.prod_dat[self.prod_off[i] as usize..self.prod_off[i + 1] as usize]
    }

    fn mono_col_of_slot(&self, oid: u32, s: usize) -> u32 {
        self.index[&self.orbits[oid as usize].slots[s]]
    }
}

// ── the closure ─────────────────────────────────────────────────────────

#[derive(Clone, Copy)]
struct Todo {
    block: u16,
    row: u32,
}

/// Reusable scatter buffers; clearing costs what was touched, not `|M|`.
struct Buf {
    acc: Vec<u64>,
    seen: Vec<bool>,
    touched: Vec<u32>,
    bucket: Vec<Vec<(u8, u64)>>,
    bucket_list: Vec<u32>,
}

impl Buf {
    fn new(nmono: usize, norb: usize) -> Buf {
        Buf {
            acc: vec![0u64; nmono],
            seen: vec![false; nmono],
            touched: Vec::new(),
            bucket: (0..norb).map(|_| Vec::new()).collect(),
            bucket_list: Vec::new(),
        }
    }
    #[inline]
    fn note(&mut self, col: usize) {
        if !self.seen[col] {
            self.seen[col] = true;
            self.touched.push(col as u32);
        }
    }
    /// Move the scattered accumulator into per-orbit slot buckets, clearing it.
    fn bucketise(&mut self, sp: &Space, p: u64) {
        for i in 0..self.touched.len() {
            let col = self.touched[i] as usize;
            let r = self.acc[col] % p;
            self.acc[col] = 0;
            self.seen[col] = false;
            if r == 0 {
                continue;
            }
            let oid = sp.mono_orbit[col];
            if self.bucket[oid as usize].is_empty() {
                self.bucket_list.push(oid);
            }
            self.bucket[oid as usize].push((sp.mono_slot[col], r));
        }
        self.touched.clear();
    }
    fn clear_buckets(&mut self) {
        for &o in &self.bucket_list {
            self.bucket[o as usize].clear();
        }
        self.bucket_list.clear();
    }
}

/// One scatter buffer per worker, as [`hky_fp_tower_fast2`]'s `Pool` does:
/// the buffers are `|M|`-sized, so they are reused across the whole run
/// rather than allocated per task.
struct BufPool(Vec<Mutex<Buf>>);

impl BufPool {
    fn new(nmono: usize, norb: usize) -> BufPool {
        let k = rayon::current_num_threads() + 1;
        BufPool((0..k).map(|_| Mutex::new(Buf::new(nmono, norb))).collect())
    }
    fn with<T>(&self, f: impl FnOnce(&mut Buf) -> T) -> T {
        let i = rayon::current_thread_index().map_or(self.0.len() - 1, |i| i % (self.0.len() - 1));
        let mut g = self.0[i].lock().unwrap_or_else(|e| e.into_inner());
        f(&mut g)
    }
}

/// Project the bucketed monomial values onto `U_λ` through `e_{T1(λ), T_i}`.
fn project(sp: &Space, buf: &Buf, lam: usize, ti: usize, p: u64) -> Vec<(u32, u32)> {
    let mut row: Vec<(u32, u32)> = Vec::new();
    for &oid in &buf.bucket_list {
        let ob = &sp.orbits[oid as usize];
        if ob.col[lam] == NONE {
            continue;
        }
        let pr = &ob.tab.proj[lam][ti];
        let slots = &buf.bucket[oid as usize];
        let base = ob.col[lam];
        for (j, prow) in pr.iter().enumerate() {
            let mut acc = 0u64;
            for &(s, val) in slots {
                acc = (acc + prow[s as usize] % p * val) % p;
            }
            if acc != 0 {
                row.push((base + j as u32, acc as u32));
            }
        }
    }
    row.sort_unstable_by_key(|x| x.0);
    row
}

fn insert_row(
    sp: &Space,
    ech: &mut Ech,
    cx: &Ctx,
    block: usize,
    row: Vec<(u32, u32)>,
    acc: &mut [u64],
    queue: &mut Vec<Todo>,
    out: &mut SymmClosure,
) {
    if row.is_empty() {
        return;
    }
    let ncol = sp.col_orbit[block].len();
    let mut from = ncol;
    for &(c, x) in &row {
        acc[c as usize] = x as u64;
        from = from.min(c as usize);
    }
    let (rem, ma) = ech.reduce(cx, &mut acc[..ncol], from);
    out.muladds += ma;
    match rem {
        // `reduce` returns early at a new pivot, leaving acc[lead..] dirty.
        Some((lead, data)) => {
            for x in acc[lead as usize..ncol].iter_mut() {
                *x = 0;
            }
            let deg = sp.col_deg[block][lead as usize];
            let ri = ech.rows.len() as u32;
            ech.insert(lead, deg, data);
            queue.push(Todo { block: block as u16, row: ri });
            out.inserted += 1;
        }
        // the None path already zeroed acc[from..ncol]
        None => debug_assert!(acc[..ncol].iter().all(|&x| x == 0)),
    }
}

/// What one block's batch did, merged by [`insert_batch`].
#[derive(Default)]
struct BlockOut {
    muladds: u64,
    /// Largest coefficient payload this block's pending candidates reached
    /// over the batch's rounds (`Cand` payload only).
    pending_bytes_peak: u64,
    inserted: u64,
    /// (position in the batch's serial order, row index in the echelon)
    made: Vec<(u32, u32)>,
    rounds: u64,
    requeued: u64,
    requeue_muladds: u64,
}

/// One block's batch as a single serial reduce-and-insert chain
/// ([`SymmOptions::par_reduce`] off): the pre-2026-12-26 path.
fn insert_block_serial(
    sp: &Space,
    e: &mut Ech,
    cx: &Ctx,
    block: usize,
    list: Vec<(u32, Vec<(u32, u32)>)>,
) -> BlockOut {
    let ncol = sp.col_orbit[block].len();
    let mut acc = vec![0u64; ncol];
    let mut o = BlockOut { rounds: 1, ..BlockOut::default() };
    // The serial chain holds the whole list, then one row at a time in `acc`.
    o.pending_bytes_peak = list.iter().map(|(_, r)| (r.len() * 8) as u64).sum();
    for (gi, row) in list {
        let mut from = ncol;
        for &(c, x) in &row {
            acc[c as usize] = u64::from(x);
            from = from.min(c as usize);
        }
        let (rem, ma) = e.reduce(cx, &mut acc[..ncol], from);
        o.muladds += ma;
        match rem {
            // `reduce` returns early at a new pivot, leaving acc[lead..] dirty.
            Some((lead, data)) => {
                for x in acc[lead as usize..ncol].iter_mut() {
                    *x = 0;
                }
                let deg = sp.col_deg[block][lead as usize];
                o.made.push((gi, e.rows.len() as u32));
                e.insert(lead, deg, data);
                o.inserted += 1;
            }
            // the None path already zeroed acc[from..ncol]
            None => debug_assert!(acc[..ncol].iter().all(|&x| x == 0)),
        }
    }
    o
}

/// A candidate row waiting to be inserted into a block's echelon: either as
/// the caller handed it over (sparse, ascending) or as a round left it —
/// reduced against that round's echelon, monic, dense from its leading
/// column, every column below it zero.
enum Cand {
    Sparse(Vec<(u32, u32)>),
    /// A row as `Ech::reduce` handed it back: its leading column, then the
    /// row in the echelon's own store (`RowS`, main's hybrid representation).
    Reduced(u32, RowS<u32>),
}

impl Cand {
    /// Coefficient payload in bytes: a sparse entry is `(u32, u32)`, a dense
    /// word is `u32`. `Vec` headers are not counted.
    fn bytes(&self) -> u64 {
        match self {
            Cand::Sparse(row) => (row.len() * 8) as u64,
            Cand::Reduced(_, data) => match data {
                RowS::Sparse(r) => (r.len() * 8) as u64,
                RowS::Dense { v, .. } => (v.len() * 4) as u64,
            },
        }
    }
    /// Load into the (clean) dense accumulator; return the first column that
    /// can be non-zero.
    fn load(&self, acc: &mut [u64]) -> usize {
        match self {
            Cand::Sparse(row) => {
                let mut from = acc.len();
                for &(c, x) in row {
                    acc[c as usize] = u64::from(x);
                    from = from.min(c as usize);
                }
                from
            }
            Cand::Reduced(lead, data) => {
                data.for_each(|c, x| acc[c as usize] = u64::from(x));
                *lead as usize
            }
        }
    }
}

/// One block's batch in deterministic parallel rounds
/// ([`SymmOptions::par_reduce`] on), after `par_second` of
/// [`hky_fp_tower_fast2`](super::hky_fp_tower_fast2).
///
/// Each round reduces **every** pending candidate against the block's
/// echelon frozen as it stands, in parallel (`Ech::reduce` takes `&self` and
/// a private accumulator, so this reads only immutable state); then,
/// serially and in the candidates' fixed order, a candidate whose leading
/// column is still free — not a pivot, and not claimed by an earlier
/// candidate accepted in this same round — is inserted. The rest wait for
/// the next round, which reduces them further against the echelon this one
/// enlarged.
///
/// A rejected candidate is carried forward **as the round reduced it**
/// (`Cand::Reduced`), not as it arrived, so the next round resumes at its
/// leading column instead of redoing the elimination below it: the work a
/// round does is never thrown away. What the scheme does cost against one
/// serial chain is the rescan of the candidate's dense tail once per round
/// it survives, and the arithmetic that follows from the different stored
/// rows (below).
///
/// Why the span is unaffected. Every candidate is either reduced to zero
/// (already in the span) or inserted, having only been scaled and had
/// multiples of echelon rows subtracted, so after the batch the echelon
/// spans exactly `span(before) + span(batch rows)` — what the serial chain
/// spans. The set of leading columns of an echelon basis is an invariant of
/// the space it spans, so the pivots, their degrees, the per-block ranks and
/// `inserted` are the same as the serial chain's. Only the entries of a
/// stored row *above* its lead can differ: accepting two candidates in one
/// round leaves each unreduced against the other, which a non-interreduced
/// echelon (`Ech::insert` only pushes) allows. Those differences do reach
/// the counters, because later products are formed from stored rows.
///
/// Why it is deterministic. The parallel phase is a pure map over an
/// immutable echelon and `collect` keeps the order; the serial phase walks
/// that order. So the rounds, the winners, and every counter are the same at
/// any thread count. They are **not** the same at every `opts.batch`: a
/// wider batch puts more candidates in a round, so more of them collide.
fn insert_block_rounds(
    sp: &Space,
    e: &mut Ech,
    cx: &Ctx,
    block: usize,
    list: Vec<(u32, Vec<(u32, u32)>)>,
) -> BlockOut {
    let ncol = sp.col_orbit[block].len();
    let mut o = BlockOut::default();
    let mut pending: Vec<(u32, Cand)> =
        list.into_iter().map(|(gi, row)| (gi, Cand::Sparse(row))).collect();
    let mut next: Vec<(u32, Cand)> = Vec::new();
    while !pending.is_empty() {
        let first = o.rounds == 0;
        o.rounds += 1;
        let held: u64 = pending.iter().map(|(_, c)| c.bytes()).sum();
        o.pending_bytes_peak = o.pending_bytes_peak.max(held);
        let frozen: &Ech = e;
        // One private accumulator per rayon job, reused across its items;
        // `reduce` leaves it clean (we zero the tail it returns dirty).
        let red: Vec<(Option<(u32, RowS<u32>)>, u64)> = pending
            .par_iter()
            .map_init(
                || vec![0u64; ncol],
                |acc, (_gi, cand)| {
                    let from = cand.load(&mut acc[..ncol]);
                    let (rem, ma) = frozen.reduce(cx, &mut acc[..ncol], from);
                    match &rem {
                        // `reduce` returns early at a new pivot, leaving acc[lead..] dirty.
                        Some((lead, _)) => {
                            for x in acc[*lead as usize..ncol].iter_mut() {
                                *x = 0;
                            }
                        }
                        // the None path already zeroed acc[from..ncol]
                        None => debug_assert!(acc[..ncol].iter().all(|&x| x == 0)),
                    }
                    (rem, ma)
                },
            )
            .collect();
        next.clear();
        for ((gi, _), (rem, ma)) in pending.drain(..).zip(red) {
            o.muladds += ma;
            if !first {
                o.requeue_muladds += ma;
            }
            let Some((lead, data)) = rem else { continue };
            if e.pivot[lead as usize] == NONE {
                let deg = sp.col_deg[block][lead as usize];
                o.made.push((gi, e.rows.len() as u32));
                e.insert(lead, deg, data);
                o.inserted += 1;
            } else {
                // claimed this round (or already a pivot): carry the reduced
                // row to the next round, which resumes at `lead`.
                o.requeued += 1;
                next.push((gi, Cand::Reduced(lead, data)));
            }
        }
        std::mem::swap(&mut pending, &mut next);
    }
    o
}

/// Insert one batch's rows: per block, blocks in parallel.
///
/// Rows headed for different blocks touch different echelons and nothing
/// else, so the per-block chains commute **exactly**: block `λ`'s echelon
/// sees the same prior rows as it would in one serial pass (every row that
/// can affect it is a `λ` row, and those stay in order), and the new queue
/// entries are merged back by their position in the serial order.
///
/// Within a block the work is either one serial chain or
/// [`insert_block_rounds`] ([`SymmOptions::par_reduce`]); either way the
/// batch ends with the same span and the same pivots, and the queue is
/// extended in the batch's serial order.
///
/// `rows[block]` is `(position in the serial order, row)`, ascending; empty
/// rows are dropped by the caller (the serial path returned early on them).
fn insert_batch(
    sp: &Space,
    ech: &mut [Ech],
    cx: &Ctx,
    rows: Vec<Vec<(u32, Vec<(u32, u32)>)>>,
    queue: &mut Vec<Todo>,
    out: &mut SymmClosure,
    par_reduce: bool,
) {
    let done: Vec<BlockOut> = ech
        .par_iter_mut()
        .zip(rows.into_par_iter())
        .enumerate()
        .map(|(block, (e, list))| {
            if list.is_empty() {
                BlockOut::default()
            } else if par_reduce {
                insert_block_rounds(sp, e, cx, block, list)
            } else {
                insert_block_serial(sp, e, cx, block, list)
            }
        })
        .collect();
    let mut merged: Vec<(u32, u16, u32)> = Vec::new();
    let pending_now: u64 = done.iter().map(|o| o.pending_bytes_peak).sum();
    out.pending_bytes_peak = out.pending_bytes_peak.max(pending_now);
    for (block, o) in done.into_iter().enumerate() {
        out.muladds += o.muladds;
        out.inserted += o.inserted;
        out.rounds += o.rounds;
        out.requeued += o.requeued;
        out.requeue_muladds += o.requeue_muladds;
        merged.extend(o.made.into_iter().map(|(gi, ri)| (gi, block as u16, ri)));
    }
    merged.sort_unstable();
    queue.extend(merged.into_iter().map(|(_, block, row)| Todo { block, row }));
}

/// The `M`-space copies a stored row contributes: one per tableau of its
/// shape, tagged with the `H`-isotypic type it lives in.
fn row_copies(sp: &Space, ech: &Ech, td: Todo) -> Vec<(usize, Vec<(u32, u32)>)> {
    row_copies_part(sp, ech, td, None)
}

/// `row_copies`, optionally restricted to the columns of one degree
/// (`top`): the witness pass of PROOF.md §2.3 needs `top_{d−1}(s)` only,
/// because `top_d(x_a · s)` depends on nothing else.
fn row_copies_part(
    sp: &Space,
    ech: &Ech,
    td: Todo,
    top: Option<u8>,
) -> Vec<(usize, Vec<(u32, u32)>)> {
    let lam = td.block as usize;
    let r = &ech.rows[td.row as usize];
    // the stored block row's non-zeros, whichever representation it is in
    let cols: Vec<(u32, u64)> = r
        .entries()
        .into_iter()
        .filter(|&(col, _)| top.is_none_or(|d| sp.col_deg[lam][col as usize] == d))
        .collect();
    let p = sp.p;
    (0..sp.dim[lam] as usize)
        .map(|ti| {
            let mut mv: HashMap<u32, u64> = HashMap::new();
            for &(col, x) in &cols {
                let (oid, j) = sp.col_orbit[lam][col as usize];
                let ob = &sp.orbits[oid as usize];
                let lv = &ob.tab.lift[lam][ti][j as usize];
                for (s, &coef) in lv.iter().enumerate() {
                    if coef != 0 {
                        let e = mv.entry(sp.mono_col_of_slot(oid, s)).or_default();
                        *e = (*e + coef % p * x) % p;
                    }
                }
            }
            let mut v: Vec<(u32, u32)> = mv
                .into_iter()
                .filter(|&(_, x)| x != 0)
                .map(|(c, x)| (c, x as u32))
                .collect();
            v.sort_unstable_by_key(|x| x.0);
            (sp.htype[lam][ti], v)
        })
        .collect()
}

/// PROOF.md §2.3, source (1) in isotypic form: for the newly inserted row
/// `s = ech[λ].rows[ri]` of degree `d − 1 ≤ c − 2` and every block-0 variable
/// `a`, the leading column of each projection of `x_a · e_{T,T1} s` covers
/// that column with `κ(a)` when it has degree `d`. `top_d(x_a · s)` depends
/// only on `top_{d−1}(s)`, so the pass lifts the top-degree part alone; it
/// never reduces and never inserts, so it changes no stored row.
#[allow(clippy::too_many_arguments)]
fn mint_witness_covers(
    sp: &Space,
    ech: &[Ech],
    td: Todo,
    c: u32,
    kappa: &[u16],
    fault: u8,
    buf: &mut Buf,
    cover: &mut [Vec<u16>],
    out: &mut SymmClosure,
) {
    let lam = td.block as usize;
    let ds = ech[lam].rows[td.row as usize].deg;
    if u32::from(ds) + 2 > c {
        return; // the proof needs s ∈ U_{≤d−1} with d ≤ c − 1
    }
    let p = sp.p;
    let p2 = p * p;
    for (ht, mvec) in &row_copies_part(sp, &ech[lam], td, Some(ds)) {
        if mvec.is_empty() {
            continue;
        }
        for (v, &ka) in kappa.iter().enumerate() {
            out.witness_products += 1;
            for &(mono, coeff) in mvec {
                let f = coeff as u64;
                for &(col, pc) in sp.prod(v, mono as usize) {
                    buf.note(col as usize);
                    let a = &mut buf.acc[col as usize];
                    *a += f * pc as u64;
                    if *a >= p2 {
                        *a -= p2;
                    }
                }
            }
            buf.bucketise(sp, p);
            for ti in 0..sp.targets[*ht].len() {
                let (lam2, ti2) = sp.targets[*ht][ti];
                let row = project(sp, buf, lam2, ti2, p);
                if let Some(&(pl, _)) = row.first() {
                    if sp.col_deg[lam2][pl as usize] == ds + 1 || fault == 7 {
                        let x = &mut cover[lam2][pl as usize];
                        *x = (*x).min(ka);
                    }
                }
            }
            buf.clear_buckets();
        }
    }
}

/// The column structure of a cell, without running its closure.
///
/// `Space::build` is the only expensive step here, and it is linear in the
/// monomial count, so this answers for cells whose closure cannot be run at
/// all. It is what a sizing projection needs: the per-block column counts,
/// the irrep dimensions `d_λ`, and how the columns of each block fall by
/// degree. It allocates the space and drops it, so its own peak is the
/// space's, not a run's.
#[derive(Clone, Debug, Default)]
pub struct SymmSpaceCensus {
    pub m: usize,
    pub t: usize,
    pub c: u32,
    /// Monomials of `M_{<=c}`, i.e. columns before the isotypic split.
    pub cols: u64,
    pub block_name: Vec<String>,
    /// `d_lambda`: how much one stored row of the block contributes to `dim V`.
    pub block_dim: Vec<u64>,
    pub block_cols: Vec<u64>,
    /// `cols_by_deg[b][d]`: columns of block `b` whose degree is `d`.
    pub cols_by_deg: Vec<Vec<u64>>,
}

/// Build a cell's space and report its column structure, running no closure.
pub fn symm_space_census(ring: &HkyRing, c: u32, t: usize, m: usize) -> SymmSpaceCensus {
    assert!(m >= 2, "symm: need at least two blocks");
    assert_eq!(ring.n_tower(), m * t, "symm: ring must have m blocks of t");
    let sp = Space::build(ring, m, t, c);
    let cols_by_deg = (0..sp.nblk)
        .map(|b| {
            let mut h = vec![0u64; c as usize + 1];
            for &d in &sp.col_deg[b] {
                h[d as usize] += 1;
            }
            h
        })
        .collect();
    SymmSpaceCensus {
        m,
        t,
        c,
        cols: sp.monos.len() as u64,
        block_name: sp.names.clone(),
        block_dim: sp.dim.clone(),
        block_cols: (0..sp.nblk).map(|b| sp.col_orbit[b].len() as u64).collect(),
        cols_by_deg,
    }
}

pub fn closure_symm(
    ring: &HkyRing,
    gens: &[NfPoly],
    c: u32,
    t: usize,
    m: usize,
    opts: &SymmOptions,
) -> SymmClosure {
    if opts.threads == 0 {
        closure_symm_in_pool(ring, gens, c, t, m, opts)
    } else {
        rayon::ThreadPoolBuilder::new()
            .num_threads(opts.threads)
            .build()
            .expect("symm: could not build the thread pool")
            .install(|| closure_symm_in_pool(ring, gens, c, t, m, opts))
    }
}

fn closure_symm_in_pool(
    ring: &HkyRing,
    gens: &[NfPoly],
    c: u32,
    t: usize,
    m: usize,
    opts: &SymmOptions,
) -> SymmClosure {
    let started = Instant::now();
    assert!(m >= 2, "symm: need at least two blocks");
    assert_eq!(ring.n_tower(), m * t, "symm: ring must have m blocks of t");
    assert_eq!(ring.n_free, 0, "symm: no free variables");
    let p = ring.p;
    // Exactness: F_p[S_m] is semisimple iff p ∤ m!.
    let fact: u64 = (1..=m as u64).product();
    assert!(
        fact % p != 0,
        "symm: p = {p} divides m! = {fact}, so F_p[S_m] is not semisimple and \
         the isotypic decomposition does not exist"
    );
    let simd = detect_simd();
    let cx = Ctx { p, p2: p * p, simd };
    let sp = Space::build(ring, m, t, c);
    let nmono = sp.monos.len();
    let nblk = sp.nblk;
    let mut ech: Vec<Ech> = (0..nblk)
        .map(|b| {
            let n = sp.col_orbit[b].len();
            match opts.store {
                RowStore::Hybrid => Ech::new(n),
                RowStore::Dense => Ech::new_dense(n),
                RowStore::Sparse => Ech::new_sparse(n),
            }
        })
        .collect();
    let mut out = SymmClosure {
        m,
        c,
        cols: nmono as u64,
        block_name: sp.names.clone(),
        block_dim: sp.dim.clone(),
        block_cols: (0..nblk).map(|b| sp.col_orbit[b].len() as u64).collect(),
        block_rank: vec![0; nblk],
        simd: match simd {
            Simd::Portable => "portable",
            Simd::Avx2 => "avx2",
            Simd::Avx512 => "avx512",
        },
        ..Default::default()
    };
    let mut buf = Buf::new(nmono, sp.orbits.len());
    let widest = (0..nblk).map(|b| sp.col_orbit[b].len()).max().unwrap_or(0);
    let mut racc = vec![0u64; widest];
    let mut queue: Vec<Todo> = Vec::new();

    // ── the lead-cover skip (PROOF.md of records/hky_engine_symm_skip_20261226)
    // The proof is about the true closure; the NaiveTrivial control is out of
    // its scope, so the skip is inert there.
    let skip_on = opts.skip && opts.mode == SymmMode::Full;
    out.skip_on = skip_on;
    // κ on the t block-0 variables — fact (A): they are the only variables
    // whose products the engine forms, so they are the proof's representatives.
    let kappa: Vec<u16> = (0..sp.t)
        .map(|v| if opts.skip_order == 0 { v } else { sp.t - 1 - v } as u16)
        .collect();
    // one u16 per block column; empty (and never read) with the skip off
    let mut cover: Vec<Vec<u16>> = if skip_on {
        (0..nblk).map(|b| vec![NO_COVER; sp.col_orbit[b].len()]).collect()
    } else {
        Vec::new()
    };

    // ── the generators are S_m-invariant: pure trivial component ──
    for gpoly in gens {
        if HkyRing::degree(gpoly) > c {
            continue;
        }
        for &(mask, _f, x) in gpoly {
            if x % p != 0 {
                let col = *sp
                    .index
                    .get(&mask)
                    .expect("symm: generator monomial outside M_{≤c}")
                    as usize;
                buf.note(col);
                buf.acc[col] = (buf.acc[col] + x % p) % p;
            }
        }
        buf.bucketise(&sp, p);
        let row = project(&sp, &buf, TRIV, 0, p);
        buf.clear_buckets();
        insert_row(&sp, &mut ech[TRIV], &cx, TRIV, row, &mut racc, &mut queue, &mut out);
    }

    // ── BFS closure ──
    //
    // Batched, and parallel in the two pure stages. A queue item's copies
    // (`row_copies`) read one echelon row that was frozen when it was
    // inserted -- `Ech::insert` only pushes, nothing interreduces -- and
    // product formation and `project` read no echelon at all. Only the
    // insertion touches the echelons and the queue. So a batch's products
    // are formed and projected in parallel into per-worker buffers; the rows
    // are then inserted **in queue order**, one serial chain per block, the
    // chains in parallel (`insert_batch` -- rows for different blocks commute
    // exactly). Hence the schedule -- which products are formed, in which
    // order rows meet the echelon -- depends on neither the thread count nor
    // `opts.batch`.
    let pool = BufPool::new(nmono, sp.orbits.len());
    let naive = opts.mode == SymmMode::NaiveTrivial;
    let batch = opts.batch.max(1);
    let mut qi = 0usize;
    // (index into `items`, copy index, variable)
    let mut tasks: Vec<(u32, u32, u32)> = Vec::new();
    let mut item_vars: Vec<Vec<usize>> = Vec::new();
    let mut wpend = 0usize;
    let do_witness = skip_on && opts.skip_witness == 1;
    while qi < queue.len() {
        // Witnesses for every row queued so far, minted at the batch
        // boundary, before the batch's skip decisions read `cover`. PROOF.md:
        // a cover is sound whenever it is minted; minting early is only what
        // makes it useful. `buf` is clean here (the parallel pass uses the
        // per-worker buffers of `pool`, never this one).
        if do_witness {
            let w0 = Instant::now();
            while wpend < queue.len() {
                let t2 = queue[wpend];
                wpend += 1;
                mint_witness_covers(
                    &sp, &ech, t2, c, &kappa, opts.skip_fault, &mut buf, &mut cover, &mut out,
                );
            }
            out.witness_ms += w0.elapsed().as_secs_f64() * 1e3;
        }
        let hi = (qi + batch).min(queue.len());
        // Which items of this batch are formed, and for which block-0
        // variables. Both decisions are taken here, against the `cover` table
        // as it stands at the batch boundary, and for the whole row at once:
        // PROOF.md case 2 needs *all* `d_λ` copies of a formed item, so a
        // variable is either formed for every copy or for none. Reading
        // `cover` only at the boundary is what keeps the schedule independent
        // of the thread count -- a cover minted by this batch's own products
        // is applied from the next batch. It costs almost nothing: covers
        // from formed products skip 46 of 33,190 items at m=3, k=5, against
        // the witness pass's thousands.
        let mut items: Vec<Todo> = Vec::new();
        item_vars.clear();
        for &td in &queue[qi..hi] {
            let r = &ech[td.block as usize].rows[td.row as usize];
            // products would leave M_{≤c} for a lead degree already at c
            if u32::from(r.deg) >= c {
                continue;
            }
            let lead = r.lead;
            out.queued_items += sp.t as u64;
            let mut vars: Vec<usize> = Vec::with_capacity(sp.t);
            for (v, &ka) in kappa.iter().enumerate() {
                if skip_on && covered(&cover, td.block as usize, lead, ka, opts.skip_fault) {
                    out.skipped_items += 1;
                } else {
                    vars.push(v);
                }
            }
            if vars.is_empty() {
                continue; // dropped before the lift: the whole fan-out is saved
            }
            items.push(td);
            item_vars.push(vars);
        }
        qi = hi;
        if items.is_empty() {
            continue;
        }
        out.batches += 1;
        let ech_ref = &ech;
        let copies: Vec<Vec<(usize, Vec<(u32, u32)>)>> = items
            .par_iter()
            .with_max_len(1)
            .map(|&td| row_copies(&sp, &ech_ref[td.block as usize], td))
            .collect();
        tasks.clear();
        for (i, cs) in copies.iter().enumerate() {
            for ci in 0..cs.len() {
                for &v in &item_vars[i] {
                    tasks.push((i as u32, ci as u32, v as u32));
                }
            }
        }
        let copies_bytes: u64 = copies
            .iter()
            .map(|cs| cs.iter().map(|(_, mv)| (mv.len() * 8) as u64).sum::<u64>())
            .sum();
        out.copies_bytes_peak = out.copies_bytes_peak.max(copies_bytes);
        let formed: Vec<Vec<(usize, Vec<(u32, u32)>)>> = tasks
            .par_iter()
            .with_max_len(1)
            .map(|&(i, ci, v)| {
                let (ht, mvec) = &copies[i as usize][ci as usize];
                pool.with(|buf| {
                    for &(mono, coeff) in mvec {
                        let f = coeff as u64;
                        for &(col, pc) in sp.prod(v as usize, mono as usize) {
                            buf.note(col as usize);
                            let a = &mut buf.acc[col as usize];
                            *a += f * pc as u64;
                            if *a >= cx.p2 {
                                *a -= cx.p2;
                            }
                        }
                    }
                    buf.bucketise(&sp, p);
                    let rows: Vec<(usize, Vec<(u32, u32)>)> = if naive {
                        vec![(TRIV, project(&sp, buf, TRIV, 0, p))]
                    } else {
                        sp.targets[*ht]
                            .iter()
                            .map(|&(lam2, ti2)| (lam2, project(&sp, buf, lam2, ti2, p)))
                            .collect()
                    };
                    buf.clear_buckets();
                    rows
                })
            })
            .collect();
        let formed_bytes: u64 = formed
            .iter()
            .map(|rs| rs.iter().map(|(_, r)| (r.len() * 8) as u64).sum::<u64>())
            .sum();
        out.formed_bytes_peak = out.formed_bytes_peak.max(formed_bytes);
        // Serial order of the batch's rows; the insert chains then run one
        // per block, in parallel (`insert_batch`).
        let mut by_block: Vec<Vec<(u32, Vec<(u32, u32)>)>> =
            (0..nblk).map(|_| Vec::new()).collect();
        let mut gi = 0u32;
        for (ti_, rows) in formed.into_iter().enumerate() {
            out.products += 1;
            // PROOF.md (W), source 1: the *raw* projection
            // `e_{T1(λ₂),T'} · x_v · e_{T,T1} · s` is a one-term covering
            // vector. It is a cover for its leading column only when that
            // column has degree `deg s + 1` (a product whose top degree fell
            // certifies nothing at this degree -- fault 7), and only below
            // the truncation, since `s ∈ U_{≤d−1}` needs `d − 1 ≤ c − 2`.
            // Recorded here, before `insert_batch` reduces anything:
            // reduction mixes in rows of `W` that are not of the form (W)
            // asks for. This runs in the batch's serial order, so the table
            // does not depend on how the parallel pass interleaved.
            let (i, _ci, v) = tasks[ti_];
            let src = items[i as usize];
            let ds = u32::from(ech[src.block as usize].rows[src.row as usize].deg);
            for (lam2, row) in rows {
                if skip_on && !naive {
                    if let Some(&(pl, _)) = row.first() {
                        let dp = u32::from(sp.col_deg[lam2][pl as usize]);
                        // main's #720 census of source 1: a projection whose
                        // top degree fell certifies nothing at `ds + 1`.
                        if dp != ds + 1 {
                            out.cover_falls += 1;
                        }
                        if (dp == ds + 1 && ds + 2 <= c) || opts.skip_fault == 7 {
                            let x = &mut cover[lam2][pl as usize];
                            if kappa[v as usize] < *x {
                                *x = kappa[v as usize];
                                out.covers_set += 1;
                            }
                        }
                    }
                }
                if !row.is_empty() {
                    by_block[lam2].push((gi, row));
                }
                gi += 1;
            }
        }
        insert_batch(&sp, &mut ech, &cx, by_block, &mut queue, &mut out, opts.par_reduce);
    }
    out.threads = rayon::current_num_threads();

    // ── results ──
    for b in 0..nblk {
        out.block_rank[b] = ech[b].rows.len() as u64;
    }
    // Read-only density census of the stored echelons (added 2026-12-25 with
    // the port to the refreshed engine; it changes no arithmetic). `words` is
    // what the dense-from-lead rows occupy, `nnz` what a sparse row would.
    for b in 0..nblk {
        for r in &ech[b].rows {
            out.row_words += r.words() as u64;
            out.row_nnz += r.nnz() as u64;
            out.row_bytes += r.bytes() as u64;
            if r.is_sparse() { out.sparse_rows += 1 } else { out.dense_rows += 1 }
        }
    }
    let mut dims = vec![0u64; c as usize + 1];
    for b in 0..nblk {
        for r in &ech[b].rows {
            for d in r.deg as usize..=c as usize {
                dims[d] += sp.dim[b];
            }
        }
    }
    out.dims = dims;
    out.covered_cols = cover.iter().flatten().filter(|&&x| x != NO_COVER).count() as u64;
    out.contains_one = sp.col_orbit[TRIV]
        .iter()
        .position(|&(o, _)| sp.orbits[o as usize].deg == 0)
        .map(|col| ech[TRIV].pivot[col] != NONE)
        .unwrap_or(false);
    if opts.verify && !out.contains_one {
        let (pr, nz) = verify_closed(&sp, &ech, &cx, c);
        out.verify_products = pr;
        out.verify_nonzero = nz;
    }
    out.ms = started.elapsed().as_secs_f64() * 1e3;
    out
}

/// Independent closedness check: reconstruct every stored multiplicity row
/// into its `M`-copies and verify `x_v · (copy) ∈ Ŵ` for **every** variable
/// and every copy of degree `< c`. Returns (products, escapes).
fn verify_closed(sp: &Space, ech: &[Ech], cx: &Ctx, c: u32) -> (u64, u64) {
    let nmono = sp.monos.len();
    let nt = sp.m * sp.t;
    let mut wech = Ech::new(nmono);
    let deg_of: Vec<u8> = sp.monos.iter().map(|m| m.count_ones() as u8).collect();
    let mut acc = vec![0u64; nmono];
    let clear_tail = |acc: &mut Vec<u64>, lead: usize| {
        for x in acc[lead..].iter_mut() {
            *x = 0;
        }
    };
    for b in 0..sp.nblk {
        for ri in 0..ech[b].rows.len() {
            for (_, mvec) in row_copies(sp, &ech[b], Todo { block: b as u16, row: ri as u32 }) {
                if mvec.is_empty() {
                    continue;
                }
                let mut from = nmono;
                for &(col, x) in &mvec {
                    acc[col as usize] = x as u64;
                    from = from.min(col as usize);
                }
                if let (Some((lead, data)), _) = wech.reduce(cx, &mut acc, from) {
                    clear_tail(&mut acc, lead as usize);
                    let d = deg_of[lead as usize];
                    wech.insert(lead, d, data);
                }
            }
        }
    }
    let mut products = 0u64;
    let mut nonzero = 0u64;
    for b in 0..sp.nblk {
        for ri in 0..ech[b].rows.len() {
            if ech[b].rows[ri].deg as u32 >= c {
                continue;
            }
            for (_, mvec) in row_copies(sp, &ech[b], Todo { block: b as u16, row: ri as u32 }) {
                for v in 0..nt {
                    products += 1;
                    let mut from = nmono;
                    for &(mono, coeff) in &mvec {
                        let f = coeff as u64;
                        for &(col, pc) in sp.prod(v, mono as usize) {
                            let a = &mut acc[col as usize];
                            *a += f * pc as u64;
                            if *a >= cx.p2 {
                                *a -= cx.p2;
                            }
                            from = from.min(col as usize);
                        }
                    }
                    let (rem, _) = wech.reduce(cx, &mut acc, from.min(nmono));
                    if let Some((lead, _)) = rem {
                        nonzero += 1;
                        clear_tail(&mut acc, lead as usize);
                    }
                }
            }
        }
    }
    (products, nonzero)
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::cryptanalysis::f4_fp_tower::SquareRule;
    use crate::cryptanalysis::hky_fp_tower::HkyLimits;
    use crate::cryptanalysis::hky_fp_tower_fast::swap_first_two_blocks;
    use crate::cryptanalysis::hky_fp_tower_fast2::{closure_fast2, Fast2Options};
    use crate::cryptanalysis::hky_fp_tower_sym3::{closure_sym3, Sym3Mode, Sym3Options};
    use std::time::Duration;

    const P: u64 = 2013265921;

    fn kummer_rules(t: usize, blocks: usize) -> Vec<SquareRule> {
        let mut rules = Vec::new();
        for _ in 0..blocks {
            for j in 0..t {
                let top = j == t - 1;
                rules.push(SquareRule {
                    next: if top { None } else { Some((rules.len() + 1) as u8) },
                    a: 0,
                    b: if top { 0 } else { 1 },
                    c: 0,
                    d: if top { 1 } else { 0 },
                });
            }
        }
        rules
    }

    /// An `S_m`-invariant generator: a few seed monomials, each summed over
    /// its `S_m`-orbit, so every irrep can appear in the closure.
    fn symmetric_gen(ring: &HkyRing, m: usize, t: usize, c: u32) -> NfPoly {
        let els = all_perms(m);
        let mut raw: Vec<(Vec<u32>, u64)> = Vec::new();
        let seeds: [u64; 3] = [
            1 | (1 << t),
            1 | (1 << (2 * t)),
            (1 << 1) | (1 << (t + 1)) | (1 << (2 * t)),
        ];
        for (si, &seed) in seeds.iter().enumerate() {
            if seed.count_ones() > c {
                continue;
            }
            let mut seen = std::collections::HashSet::new();
            for g in &els {
                let mask = act(g, seed, t);
                if !seen.insert(mask) {
                    continue;
                }
                let mut e = vec![0u32; m * t];
                for j in 0..m * t {
                    if (mask >> j) & 1 == 1 {
                        e[j] = 1;
                    }
                }
                raw.push((e, si as u64 + 2));
            }
        }
        ring.from_raw(&raw)
    }

    /// The branching `S_m ↓ S_{m−1}` is multiplicity-free, so the
    /// Gelfand–Tsetlin idempotents exist and the matrix units close up; all
    /// of that is asserted inside `Reps::new`. This pins the shapes, the
    /// dimensions and the `H`-type bookkeeping.
    fn reps_shape_check(m: usize, want_dims: &[usize]) {
        let g = Group::new(m, P);
        let reps = Reps::new(&g);
        let dims: Vec<usize> = reps.irreps.iter().map(|r| r.from_t1.len()).collect();
        assert_eq!(dims, want_dims, "irrep dimensions for S_{m}");
        assert_eq!(dims.iter().map(|d| d * d).sum::<usize>(), g.n, "Σ d_λ² = |S_m|");
        let mut per_h = vec![0usize; reps.targets.len()];
        for ir in &reps.irreps {
            for &h in &ir.htype {
                per_h[h] += 1;
            }
        }
        assert_eq!(
            per_h.iter().sum::<usize>(),
            dims.iter().sum::<usize>(),
            "every row carries exactly one H-type"
        );
    }

    #[test]
    fn s3_and_s4_decompositions_exist() {
        reps_shape_check(3, &[1, 2, 1]);
        reps_shape_check(4, &[1, 3, 2, 3, 1]);
    }

    /// `e_{T1,T_i}` is a left inverse of `e_{T_i,T1}` on every orbit.
    #[test]
    fn lift_project_roundtrip() {
        for m in [3usize, 4] {
            let t = 2;
            let ring = HkyRing::new(P, kummer_rules(t, m), 0);
            let sp = Space::build(&ring, m, t, 3);
            for ob in &sp.orbits {
                for lam in 0..sp.nblk {
                    for ti in 0..sp.dim[lam] as usize {
                        let lift = &ob.tab.lift[lam][ti];
                        let proj = &ob.tab.proj[lam][ti];
                        for (j, lv) in lift.iter().enumerate() {
                            for (i, prow) in proj.iter().enumerate() {
                                let mut acc = 0u64;
                                for (s, &coef) in lv.iter().enumerate() {
                                    acc = (acc + prow[s] % P * (coef % P)) % P;
                                }
                                assert_eq!(acc, u64::from(i == j), "roundtrip m={m} l={lam}");
                            }
                        }
                    }
                }
            }
        }
    }

    fn fast2_reference(ring: &HkyRing, g: &NfPoly, m: usize, t: usize, c: u32) -> (Vec<u64>, bool) {
        let limits = HkyLimits {
            max_cols: u128::MAX,
            max_entries: 1_000_000_000,
            budget: Duration::from_secs(600),
            ..HkyLimits::default()
        };
        let opts = Fast2Options {
            symmetry: swap_first_two_blocks(t, m),
            verify_closed: false,
            ..Fast2Options::default()
        };
        let (cl, _) = closure_fast2(ring, std::slice::from_ref(g), c, &limits, &opts);
        (cl.dims.clone(), cl.contains_one)
    }

    /// `closure_symm` reproduces the definitional engine for `m = 3, 4`, and
    /// `dim V = Σ_λ d_λ · rank_λ` holds.
    #[test]
    fn matches_fast2_small() {
        for (m, t, c) in [(3usize, 2usize, 3u32), (3, 3, 4), (4, 2, 3), (4, 2, 4)] {
            let ring = HkyRing::new(P, kummer_rules(t, m), 0);
            let g = symmetric_gen(&ring, m, t, c);
            let (dims, one) = fast2_reference(&ring, &g, m, t, c);
            let s = closure_symm(
                &ring,
                std::slice::from_ref(&g),
                c,
                t,
                m,
                &SymmOptions { mode: SymmMode::Full, verify: true, ..SymmOptions::default() },
            );
            assert_eq!(dims, s.dims, "profile m={m} t={t} c={c}");
            assert_eq!(one, s.contains_one, "contains_one m={m} t={t} c={c}");
            let recon: u64 =
                (0..s.block_rank.len()).map(|b| s.block_dim[b] * s.block_rank[b]).sum();
            assert_eq!(recon, *s.dims.last().unwrap(), "Σ d_λ rank_λ = dim V, m={m}");
            if !s.contains_one {
                assert_eq!(s.verify_nonzero, 0, "closedness m={m} t={t} c={c}");
            }
        }
    }

    /// The lead-cover skip must not change what is computed: same profile,
    /// same `contains_one`, same per-block ranks as the unskipped run, in
    /// both `κ` orders. The run is also required to skip something and to
    /// stay closed, so a skip that silently did nothing — or one that
    /// dropped a needed item — fails here rather than passing vacuously.
    ///
    /// Main's test (PR #720), carried over onto the reconciled skip: its
    /// `skip_order_desc: desc` is `skip_order: desc as u8` (`true` ↔ 1), and
    /// its `served_items` is `queued_items - skipped_items`.
    #[test]
    fn skip_reproduces_full_closure() {
        let (mut total_skipped, mut total_served) = (0u64, 0u64);
        for (m, t, c) in [
            (3usize, 2usize, 3u32),
            (3, 3, 4),
            (3, 3, 5),
            (3, 4, 5),
            (4, 2, 3),
            (4, 2, 4),
            (4, 3, 5),
        ] {
            let ring = HkyRing::new(P, kummer_rules(t, m), 0);
            let g = symmetric_gen(&ring, m, t, c);
            let base = closure_symm(
                &ring,
                std::slice::from_ref(&g),
                c,
                t,
                m,
                &SymmOptions { mode: SymmMode::Full, verify: false, ..Default::default() },
            );
            assert_eq!(base.skipped_items, 0, "skip off must skip nothing");
            for desc in [true, false] {
                let sk = closure_symm(
                    &ring,
                    std::slice::from_ref(&g),
                    c,
                    t,
                    m,
                    &SymmOptions {
                        mode: SymmMode::Full,
                        verify: true,
                        skip: true,
                        skip_order: u8::from(desc),
                        ..Default::default()
                    },
                );
                assert_eq!(base.dims, sk.dims, "profile m={m} t={t} c={c} desc={desc}");
                assert_eq!(
                    base.contains_one, sk.contains_one,
                    "contains_one m={m} t={t} c={c} desc={desc}"
                );
                assert_eq!(
                    base.block_rank, sk.block_rank,
                    "block ranks m={m} t={t} c={c} desc={desc}"
                );
                if !sk.contains_one {
                    assert_eq!(sk.verify_nonzero, 0, "closedness m={m} t={t} c={c}");
                }
                let served = sk.queued_items - sk.skipped_items;
                total_served += served;
                total_skipped += sk.skipped_items;
                println!(
                    "m={m} t={t} c={c} desc={desc}: served={served} skipped={} covers={} falls={} inserted={}",
                    sk.skipped_items, sk.covers_set, sk.cover_falls, sk.inserted
                );
            }
        }
        assert!(total_served > 0, "no item was ever served: the test is vacuous");
        assert!(total_skipped > 0, "the skip never fired: the test is vacuous");
    }

    /// At `m = 3` the generic engine agrees with the frozen `S_3` prototype,
    /// component by component (the prototype itself is untouched).
    #[test]
    fn agrees_with_sym3_prototype() {
        for (t, c) in [(2usize, 3u32), (3, 3), (3, 4)] {
            let ring = HkyRing::new(P, kummer_rules(t, 3), 0);
            let g = symmetric_gen(&ring, 3, t, c);
            let s3 = closure_sym3(
                &ring,
                std::slice::from_ref(&g),
                c,
                t,
                &Sym3Options { mode: Sym3Mode::Full, verify: false },
            );
            let sm = closure_symm(
                &ring,
                std::slice::from_ref(&g),
                c,
                t,
                3,
                &SymmOptions { mode: SymmMode::Full, verify: false, ..SymmOptions::default() },
            );
            assert_eq!(s3.dims, sm.dims, "profile t={t} c={c}");
            assert_eq!(s3.contains_one, sm.contains_one, "contains_one t={t} c={c}");
            assert_eq!(s3.block_cols.to_vec(), sm.block_cols, "block_cols t={t} c={c}");
            assert_eq!(s3.block_rank.to_vec(), sm.block_rank, "block_rank t={t} c={c}");
        }
    }

    /// The parallel schedule is the single-threaded one: identical answers
    /// **and** identical answer-bearing counters at 1, 2 and 4 threads, and
    /// across batch sizes. Mirrors
    /// `hky_fp_tower_fast2::tests::v2_schedule_does_not_depend_on_the_thread_count`.
    #[test]
    fn symm_schedule_does_not_depend_on_the_thread_count() {
        for (m, t, c) in [(3usize, 3usize, 4u32), (4, 2, 4)] {
            let ring = HkyRing::new(P, kummer_rules(t, m), 0);
            let g = symmetric_gen(&ring, m, t, c);
            let run = |threads: usize,
                       batch: usize,
                       mode: SymmMode,
                       skip: bool,
                       par: bool,
                       store: RowStore| {
                closure_symm(
                    &ring,
                    std::slice::from_ref(&g),
                    c,
                    t,
                    m,
                    &SymmOptions {
                        mode,
                        verify: false,
                        store,
                        threads,
                        batch,
                        skip,
                        par_reduce: par,
                        ..SymmOptions::default()
                    },
                )
            };
            // The row store (main's PR #720) is a representation choice: it
            // may move `row_words`, `row_bytes`, `sparse_rows`, `dense_rows`
            // and `muladds`, and nothing else.
            for skip in [false, true] {
                for par in [false, true] {
                    let base = run(1, 64, SymmMode::Full, skip, par, RowStore::Dense);
                    for store in [RowStore::Hybrid, RowStore::Sparse] {
                        let x = run(1, 64, SymmMode::Full, skip, par, store);
                        let at = format!("m={m} t={t} c={c} {store:?} skip={skip} par={par}");
                        assert_eq!(base.dims, x.dims, "profile {at}");
                        assert_eq!(base.block_rank, x.block_rank, "block_rank {at}");
                        assert_eq!(base.contains_one, x.contains_one, "contains_one {at}");
                        assert_eq!(base.inserted, x.inserted, "inserted {at}");
                        assert_eq!(base.products, x.products, "products {at}");
                        assert_eq!(base.row_nnz, x.row_nnz, "row_nnz {at}");
                        assert_eq!(base.skipped_items, x.skipped_items, "skipped_items {at}");
                        assert_eq!(base.queued_items, x.queued_items, "queued_items {at}");
                        assert_eq!(base.covered_cols, x.covered_cols, "covered_cols {at}");
                    }
                }
            }
            for mode in [SymmMode::Full, SymmMode::NaiveTrivial] {
            for store in [RowStore::Dense, RowStore::Hybrid] {
                // With the skip on too: the batch reads `cover` only at its
                // boundary, so which items are dropped must not depend on the
                // thread count either.
                for skip in [false, true] {
                for par in [false, true] {
                // Every counter, cost counters included, at every thread
                // count — for each batch size separately.
                for batch in [1usize, 64, 1024] {
                    let base = run(1, batch, mode, skip, par, store);
                    for threads in [1usize, 2, 4] {
                        let x = run(threads, batch, mode, skip, par, store);
                        let at = format!(
                            "m={m} t={t} c={c} {mode:?} threads={threads} batch={batch} \
                             skip={skip} par_reduce={par} store={store:?}"
                        );
                        assert_eq!(base.dims, x.dims, "profile {at}");
                        assert_eq!(base.block_rank, x.block_rank, "block_rank {at}");
                        assert_eq!(base.contains_one, x.contains_one, "contains_one {at}");
                        assert_eq!(base.products, x.products, "products {at}");
                        assert_eq!(base.inserted, x.inserted, "inserted {at}");
                        assert_eq!(base.muladds, x.muladds, "muladds {at}");
                        assert_eq!(base.row_words, x.row_words, "row_words {at}");
                        assert_eq!(base.row_nnz, x.row_nnz, "row_nnz {at}");
                        assert_eq!(base.row_bytes, x.row_bytes, "row_bytes {at}");
                        assert_eq!(base.sparse_rows, x.sparse_rows, "sparse_rows {at}");
                        assert_eq!(base.dense_rows, x.dense_rows, "dense_rows {at}");
                        assert_eq!(base.queued_items, x.queued_items, "queued_items {at}");
                        assert_eq!(base.skipped_items, x.skipped_items, "skipped_items {at}");
                        assert_eq!(base.covers_set, x.covers_set, "covers_set {at}");
                        assert_eq!(base.cover_falls, x.cover_falls, "cover_falls {at}");
                        assert_eq!(base.covered_cols, x.covered_cols, "covered_cols {at}");
                        assert_eq!(base.rounds, x.rounds, "rounds {at}");
                        assert_eq!(base.requeued, x.requeued, "requeued {at}");
                        assert_eq!(
                            base.requeue_muladds, x.requeue_muladds,
                            "requeue_muladds {at}"
                        );
                        assert_eq!(
                            base.copies_bytes_peak, x.copies_bytes_peak,
                            "copies_bytes_peak {at}"
                        );
                        assert_eq!(
                            base.formed_bytes_peak, x.formed_bytes_peak,
                            "formed_bytes_peak {at}"
                        );
                        assert_eq!(
                            base.pending_bytes_peak, x.pending_bytes_peak,
                            "pending_bytes_peak {at}"
                        );
                    }
                }
                // The batch size never moves the space. With `par_reduce`
                // off it does not move the cost counters either (the
                // pre-2026-12-26 guarantee, unchanged); with it on a wider
                // batch offers a round more candidates to collide, so the
                // cost counters are allowed to move — and `inserted` is not,
                // because the echelon only ever pushes rows and the total
                // inserted is the final rank.
                let base = run(4, 64, mode, skip, par, store);
                for batch in [1usize, 1024] {
                    let x = run(4, batch, mode, skip, par, store);
                    let at = format!(
                        "m={m} t={t} c={c} {mode:?} batch={batch} skip={skip} \
                         par_reduce={par} store={store:?}"
                    );
                    assert_eq!(base.dims, x.dims, "profile {at}");
                    assert_eq!(base.block_rank, x.block_rank, "block_rank {at}");
                    assert_eq!(base.contains_one, x.contains_one, "contains_one {at}");
                    assert_eq!(base.inserted, x.inserted, "inserted {at}");
                    assert_eq!(
                        base.inserted,
                        base.block_rank.iter().sum::<u64>(),
                        "inserted is the final rank {at}"
                    );
                    if !par {
                        assert_eq!(base.products, x.products, "products {at}");
                        assert_eq!(base.muladds, x.muladds, "muladds {at}");
                        assert_eq!(base.row_words, x.row_words, "row_words {at}");
                        assert_eq!(base.row_nnz, x.row_nnz, "row_nnz {at}");
                        assert_eq!(base.skipped_items, x.skipped_items, "skipped_items {at}");
                        assert_eq!(base.covered_cols, x.covered_cols, "covered_cols {at}");
                    }
                }
                }
                }
            }
            }
        }
    }

    /// The round scheme ([`SymmOptions::par_reduce`]) spans the same space as
    /// the serial chain, block for block, and pays for it in repeated work.
    #[test]
    fn par_reduce_keeps_the_space() {
        let mut requeued = 0u64;
        for (m, t, c) in [(3usize, 3usize, 4u32), (3, 3, 5), (4, 2, 4), (3, 4, 4)] {
            let ring = HkyRing::new(P, kummer_rules(t, m), 0);
            let g = symmetric_gen(&ring, m, t, c);
            for skip in [false, true] {
                let run = |par: bool| {
                    closure_symm(
                        &ring,
                        std::slice::from_ref(&g),
                        c,
                        t,
                        m,
                        &SymmOptions {
                            verify: true,
                            skip,
                            par_reduce: par,
                            ..SymmOptions::default()
                        },
                    )
                };
                let (a, b) = (run(false), run(true));
                let at = format!("m={m} t={t} c={c} skip={skip}");
                assert_eq!(a.dims, b.dims, "profile {at}");
                assert_eq!(a.block_cols, b.block_cols, "block_cols {at}");
                assert_eq!(a.block_rank, b.block_rank, "block_rank {at}");
                assert_eq!(a.contains_one, b.contains_one, "contains_one {at}");
                assert_eq!(a.inserted, b.inserted, "inserted {at}");
                assert_eq!(0, b.verify_nonzero, "closedness {at}");
                assert_eq!(0, a.requeued, "the serial chain never re-queues {at}");
                assert!(b.requeue_muladds <= b.muladds, "later rounds {at}");
                requeued += b.requeued;
            }
        }
        assert!(requeued > 0, "the round scheme must actually collide somewhere");
    }

    /// The census must agree with a real run, or a projection built on it
    /// is describing a different cell.
    #[test]
    fn the_space_census_agrees_with_a_run() {
        for (m, t, c) in [(3usize, 3usize, 4u32), (3, 3, 5), (4, 2, 4), (3, 4, 4)] {
            let ring = HkyRing::new(P, kummer_rules(t, m), 0);
            let g = symmetric_gen(&ring, m, t, c);
            let run = closure_symm(
                &ring,
                std::slice::from_ref(&g),
                c,
                t,
                m,
                &SymmOptions::default(),
            );
            let cen = symm_space_census(&ring, c, t, m);
            let at = format!("m={m} t={t} c={c}");
            assert_eq!(run.cols, cen.cols, "cols {at}");
            assert_eq!(run.block_cols, cen.block_cols, "block_cols {at}");
            assert_eq!(run.block_dim, cen.block_dim, "block_dim {at}");
            assert_eq!(run.block_name, cen.block_name, "block_name {at}");
            // Every column of a block falls in exactly one degree class.
            for (b, h) in cen.cols_by_deg.iter().enumerate() {
                assert_eq!(
                    h.iter().sum::<u64>(),
                    cen.block_cols[b],
                    "cols_by_deg sums to block_cols, block {b}, {at}"
                );
            }
        }
    }

    fn skip_opts(order: u8, witness: u8, fault: u8) -> SymmOptions {
        SymmOptions {
            mode: SymmMode::Full,
            verify: true,
            skip: true,
            skip_order: order,
            skip_witness: witness,
            skip_fault: fault,
            ..SymmOptions::default()
        }
    }

    /// The lead-cover skip gives the same space as the engine without it —
    /// profile, `contains_one`, per-block columns and ranks — and the
    /// independent closedness check passes, for both orders of `κ` and with
    /// and without the witness pass. It must skip something, and the
    /// negative controls outside the proof (faults 6 and 8, which skip on an
    /// equal order and on any order) must be visible to those same checks.
    #[test]
    fn the_skip_keeps_the_space() {
        let mut skipped = 0u64;
        let mut closedness_cells = 0u32;
        let mut fault_seen = [false; 2];
        for (m, t, c) in [
            (3usize, 2usize, 3u32),
            (3, 3, 4),
            (3, 3, 5),
            (3, 3, 6),
            (3, 4, 4),
            (3, 4, 5),
            (4, 2, 3),
            (4, 2, 4),
            (4, 2, 5),
        ] {
            let ring = HkyRing::new(P, kummer_rules(t, m), 0);
            let g = symmetric_gen(&ring, m, t, c);
            let base = closure_symm(
                &ring,
                std::slice::from_ref(&g),
                c,
                t,
                m,
                &SymmOptions { mode: SymmMode::Full, verify: true, ..SymmOptions::default() },
            );
            assert!(!base.skip_on && base.skipped_items == 0, "skip is off by default");
            for order in [0u8, 1] {
                for witness in [0u8, 1] {
                    let tag = format!("m={m} t={t} c={c} order={order} witness={witness}");
                    let sk = closure_symm(
                        &ring,
                        std::slice::from_ref(&g),
                        c,
                        t,
                        m,
                        &skip_opts(order, witness, 0),
                    );
                    assert_eq!(base.dims, sk.dims, "profile {tag}");
                    assert_eq!(base.contains_one, sk.contains_one, "contains_one {tag}");
                    assert_eq!(base.block_cols, sk.block_cols, "block_cols {tag}");
                    assert_eq!(base.block_rank, sk.block_rank, "block_rank {tag}");
                    if !sk.contains_one {
                        assert_eq!(sk.verify_nonzero, 0, "closedness {tag}");
                        closedness_cells += u32::from(sk.verify_products > 0);
                    }
                    assert!(sk.products <= base.products, "the skip may not add products {tag}");
                    skipped += sk.skipped_items;
                    for (i, fault) in [6u8, 8].into_iter().enumerate() {
                        let f = closure_symm(
                            &ring,
                            std::slice::from_ref(&g),
                            c,
                            t,
                            m,
                            &skip_opts(order, witness, fault),
                        );
                        fault_seen[i] |= f.dims != base.dims
                            || f.contains_one != base.contains_one
                            || f.block_rank != base.block_rank
                            || f.verify_nonzero > 0;
                    }
                }
            }
        }
        assert!(skipped > 0, "the criterion must skip something");
        // The independent closedness check is the real guard against a skip
        // that drops a product it should not; it only runs on a closure that
        // is not all of `M_{≤c}`, so insist that some cell is one.
        assert!(closedness_cells > 0, "some cell must exercise the closedness check");
        assert!(fault_seen[0], "fault 6 must be detected");
        assert!(fault_seen[1], "fault 8 must be detected");
    }

    /// The skip is inert in the `NaiveTrivial` control: the proof is about
    /// the true closure, so the option must not change that engine's answer.
    #[test]
    fn the_skip_is_inert_in_the_naive_control() {
        let (m, t, c) = (3usize, 3usize, 4u32);
        let ring = HkyRing::new(P, kummer_rules(t, m), 0);
        let g = symmetric_gen(&ring, m, t, c);
        let mut o = skip_opts(1, 1, 0);
        o.mode = SymmMode::NaiveTrivial;
        o.verify = false;
        let a = closure_symm(&ring, std::slice::from_ref(&g), c, t, m, &o);
        o.skip = false;
        let b = closure_symm(&ring, std::slice::from_ref(&g), c, t, m, &o);
        assert!(!a.skip_on && a.skipped_items == 0);
        assert_eq!(a.dims, b.dims);
        assert_eq!(a.products, b.products);
        assert_eq!(a.muladds, b.muladds);
    }

    /// The negative control collapses: closing `U_triv` alone under
    /// `e_triv T_v` is strictly smaller than the true closure.
    #[test]
    fn naive_control_collapses() {
        for (m, t, c) in [(3usize, 3usize, 4u32), (4, 2, 4)] {
            let ring = HkyRing::new(P, kummer_rules(t, m), 0);
            let g = symmetric_gen(&ring, m, t, c);
            let full = closure_symm(
                &ring,
                std::slice::from_ref(&g),
                c,
                t,
                m,
                &SymmOptions { mode: SymmMode::Full, verify: false, ..SymmOptions::default() },
            );
            let naive = closure_symm(
                &ring,
                std::slice::from_ref(&g),
                c,
                t,
                m,
                &SymmOptions { mode: SymmMode::NaiveTrivial, verify: false, ..SymmOptions::default() },
            );
            let (fr, nr) = (*full.dims.last().unwrap(), *naive.dims.last().unwrap());
            assert!(nr < fr, "naive control must collapse: m={m} {nr} vs {fr}");
        }
    }
}
