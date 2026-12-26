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
//! -- is the single-threaded one, whatever the thread count and whatever
//! `SymmOptions::batch` is (`symm_schedule_does_not_depend_on_the_thread_count`
//! pins `products`, `inserted` and `muladds`). A batch of queue items has its
//! copies, products and projections formed by rayon into per-worker buffers
//! (none of that reads a mutable echelon); its rows are then inserted in
//! queue order, one serial chain per block, the chains running in parallel
//! because rows for different blocks commute exactly. The ceiling is
//! therefore the widest block's share of the reduction work, not the thread
//! count: on a shared 4-vCPU host, `m = 4, k = 3, D = 13` runs 3.0 s -> 0.8 s
//! but `m = 3, k = 6, D = 7` only 117.5 s -> 93.8 s.

use std::collections::HashMap;
use std::sync::{Arc, Mutex};
use std::time::Instant;

use rayon::prelude::*;

use crate::cryptanalysis::hky_fp_tower::{HkyRing, NfPoly};
use crate::cryptanalysis::hky_fp_tower_fast::{
    detect_simd, mul_tower_var_pub as mul_tower_var, Simd,
};
use crate::cryptanalysis::hky_fp_tower_sym3::{
    image_basis, inverse, make_proj, mat_vec, Ctx, Ech,
};

const NONE: u32 = u32::MAX;

/// Index of the trivial irrep (shape `(m)`); it is first by construction
/// (partitions are generated in descending lexicographic order), matching the
/// `S_3` prototype's `TRIV = 0`.
pub const TRIV: usize = 0;

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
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
    /// Worker threads for the parallel product/projection pass. `0` uses the
    /// ambient rayon pool (what [`Fast2Options`](super::hky_fp_tower_fast2)
    /// does: there the caller installs a pool); any other value builds a
    /// private pool of that size for the run. The schedule does **not**
    /// depend on it: see `symm_schedule_does_not_depend_on_the_thread_count`.
    pub threads: usize,
    /// Queue items taken at once (their products are formed and projected in
    /// parallel, then inserted serially in queue order). The schedule does
    /// not depend on this either -- product formation reads no echelon row
    /// that the batch itself could add -- so it only trades peak memory for
    /// parallel slack.
    pub batch: usize,
}

impl Default for SymmOptions {
    fn default() -> Self {
        SymmOptions { mode: SymmMode::Full, verify: false, threads: 0, batch: 64 }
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
    /// Density census of the stored echelons: `Σ row.data.len()` (what the
    /// dense-from-lead rows occupy) and `Σ` non-zeros (what a sparse row
    /// representation would occupy). Read-only, computed after the run.
    pub row_words: u64,
    pub row_nnz: u64,
    pub muladds: u64,
    pub products: u64,
    pub inserted: u64,
    pub verify_products: u64,
    pub verify_nonzero: u64,
    pub ms: f64,
    pub simd: &'static str,
    /// Threads the parallel pass actually ran on (not answer-bearing).
    pub threads: usize,
    /// Batches the BFS loop consumed (not answer-bearing).
    pub batches: u64,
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

/// Insert one batch's rows: per block, in queue order, blocks in parallel.
///
/// Rows headed for different blocks touch different echelons and nothing
/// else, so the per-block chains commute **exactly**: block `λ`'s echelon
/// sees the same prior rows as it would in one serial pass (every row that
/// can affect it is a `λ` row, and those stay in order), `muladds` is a sum
/// over the same reductions, and the new queue entries are merged back by
/// their position in the serial order. Same pivots, same stored rows, same
/// counters.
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
) {
    let done: Vec<(u64, u64, Vec<(u32, u32)>)> = ech
        .par_iter_mut()
        .zip(rows.into_par_iter())
        .enumerate()
        .map(|(block, (e, list))| {
            if list.is_empty() {
                return (0, 0, Vec::new());
            }
            let ncol = sp.col_orbit[block].len();
            let mut acc = vec![0u64; ncol];
            let (mut muladds, mut inserted) = (0u64, 0u64);
            let mut made: Vec<(u32, u32)> = Vec::new();
            for (gi, row) in list {
                let mut from = ncol;
                for &(c, x) in &row {
                    acc[c as usize] = u64::from(x);
                    from = from.min(c as usize);
                }
                let (rem, ma) = e.reduce(cx, &mut acc[..ncol], from);
                muladds += ma;
                match rem {
                    // `reduce` returns early at a new pivot, leaving acc[lead..] dirty.
                    Some((lead, data)) => {
                        for x in acc[lead as usize..ncol].iter_mut() {
                            *x = 0;
                        }
                        let deg = sp.col_deg[block][lead as usize];
                        made.push((gi, e.rows.len() as u32));
                        e.insert(lead, deg, data);
                        inserted += 1;
                    }
                    // the None path already zeroed acc[from..ncol]
                    None => debug_assert!(acc[..ncol].iter().all(|&x| x == 0)),
                }
            }
            (muladds, inserted, made)
        })
        .collect();
    let mut merged: Vec<(u32, u16, u32)> = Vec::new();
    for (block, (muladds, inserted, made)) in done.into_iter().enumerate() {
        out.muladds += muladds;
        out.inserted += inserted;
        merged.extend(made.into_iter().map(|(gi, ri)| (gi, block as u16, ri)));
    }
    merged.sort_unstable();
    queue.extend(merged.into_iter().map(|(_, block, row)| Todo { block, row }));
}

/// The `M`-space copies a stored row contributes: one per tableau of its
/// shape, tagged with the `H`-isotypic type it lives in.
fn row_copies(sp: &Space, ech: &Ech, td: Todo) -> Vec<(usize, Vec<(u32, u32)>)> {
    let lam = td.block as usize;
    let r = &ech.rows[td.row as usize];
    let cols: Vec<(u32, u64)> = r
        .data
        .iter()
        .enumerate()
        .filter(|(_, &x)| x != 0)
        .map(|(i, &x)| (r.lead + i as u32, x as u64))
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
    let mut ech: Vec<Ech> = (0..nblk).map(|b| Ech::new(sp.col_orbit[b].len())).collect();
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
    while qi < queue.len() {
        let hi = (qi + batch).min(queue.len());
        // products would leave M_{≤c} for a lead degree already at c
        let items: Vec<Todo> = queue[qi..hi]
            .iter()
            .copied()
            .filter(|td| u32::from(ech[td.block as usize].rows[td.row as usize].deg) < c)
            .collect();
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
                for v in 0..sp.t {
                    tasks.push((i as u32, ci as u32, v as u32));
                }
            }
        }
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
        // Serial order of the batch's rows; the insert chains then run one
        // per block, in parallel (`insert_batch`).
        let mut by_block: Vec<Vec<(u32, Vec<(u32, u32)>)>> =
            (0..nblk).map(|_| Vec::new()).collect();
        let mut gi = 0u32;
        for rows in formed {
            out.products += 1;
            for (lam2, row) in rows {
                if !row.is_empty() {
                    by_block[lam2].push((gi, row));
                }
                gi += 1;
            }
        }
        insert_batch(&sp, &mut ech, &cx, by_block, &mut queue, &mut out);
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
            out.row_words += r.data.len() as u64;
            out.row_nnz += r.data.iter().filter(|&&x| x != 0).count() as u64;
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
            let run = |threads: usize, batch: usize, mode: SymmMode| {
                closure_symm(
                    &ring,
                    std::slice::from_ref(&g),
                    c,
                    t,
                    m,
                    &SymmOptions { mode, verify: false, threads, batch },
                )
            };
            for mode in [SymmMode::Full, SymmMode::NaiveTrivial] {
                let base = run(1, 64, mode);
                for (threads, batch) in [(1usize, 1usize), (2, 64), (4, 64), (4, 1), (4, 1024)] {
                    let x = run(threads, batch, mode);
                    let at = format!("m={m} t={t} c={c} {mode:?} threads={threads} batch={batch}");
                    assert_eq!(base.dims, x.dims, "profile {at}");
                    assert_eq!(base.block_rank, x.block_rank, "block_rank {at}");
                    assert_eq!(base.contains_one, x.contains_one, "contains_one {at}");
                    assert_eq!(base.products, x.products, "products {at}");
                    assert_eq!(base.inserted, x.inserted, "inserted {at}");
                    assert_eq!(base.muladds, x.muladds, "muladds {at}");
                    assert_eq!(base.row_words, x.row_words, "row_words {at}");
                    assert_eq!(base.row_nnz, x.row_nnz, "row_nnz {at}");
                }
            }
        }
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
