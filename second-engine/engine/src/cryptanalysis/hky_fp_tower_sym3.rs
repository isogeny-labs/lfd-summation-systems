//! # Prototype: the closure `V_{F,c}` in `S_3` multiplicity coordinates.
//!
//! The ring of `experiments/msum-growth` with `--m 3` has three blocks of
//! `t = k` tower variables with identical chain rules (block `b` is variables
//! `b·t .. b·t+t−1`). The symmetric group `S_3` permuting the blocks acts on
//! the ring `R` by degree-preserving automorphisms (`π(x_v·h) = x_{πv}·π(h)`),
//! and the generator `NF(S_{m+1})` is `S_3`-invariant. So the closure
//! `V = V_{F,c}` is an `F_p[S_3]`-module (`6` is a unit for the paper primes),
//! and it is determined by three *multiplicity spaces*, one per irrep
//! `λ ∈ {triv, std, sgn}` (`dim λ = 1, 2, 1`):
//!
//! - `U_triv = e_triv V`, `U_sgn = e_sgn V`, and
//! - `U_std = e₁₁ V`, `e₁₁ = e_std·(1+τ)/2` a primitive idempotent of the
//!   `2`-dim block, `τ = (1 2)` the swap of blocks 1 and 2.
//!
//! Then `V = U_triv ⊕ U_std ⊕ e₂₁U_std ⊕ U_sgn` (`e₂₁` the matrix unit of the
//! std block mapping the `τ=+1` line to the `τ=−1` line), so
//! `dim V = dim U_triv + 2·dim U_std + dim U_sgn`, and dense-style memory is
//! `Σ_λ (dim e_λ-columns)²` instead of the two-part split's
//! `(#plus)² + (#minus)²`.
//!
//! ## Why a single variable does not commute with `S_3`, and why this is sound
//!
//! `T_v` (multiply by variable `v`) does **not** commute with `S_3`, so the
//! "naive symmetrised closure" — close `U_triv` alone under `h ↦ e_triv T_v h`
//! — is in general strictly smaller than `e_triv V` ([`Sym3Mode::NaiveTrivial`],
//! the negative control). The sound construction uses two facts:
//!
//! 1. `V` is the least `S_3`-invariant subspace containing `F` and closed
//!    under `T_v` for the `t` variables of **block 0** only: for a variable
//!    `w = πv` (`π ∈ S_3`, `v` in block 0), `T_w = π T_v π⁻¹`, so an
//!    `S_3`-invariant space closed under block-0 `T_v` is closed under all `T_w`.
//! 2. Each block-0 variable `v` is fixed by `τ`, so `T_v` commutes with `τ`
//!    and preserves the `τ`-eigenspaces `M⁺, M⁻`. `M⁺ = e_triv M ⊕ e₁₁ M`
//!    and `M⁻ = e_sgn M ⊕ e₂₂ M` (`e₂₂ = e_std·(1−τ)/2`).
//!
//! The stored spaces represent the `S_3`-submodule
//! `Ŵ = U_triv ⊕ U_std ⊕ e₂₁U_std ⊕ U_sgn`, automatically `S_3`-invariant
//! (each triv/sgn vector spans an irreducible, each pair `(g, e₂₁g)` spans a
//! std copy). The closure step makes `T_v Ŵ ⊆ Ŵ` for every block-0 `v`:
//! `Ŵ∩M⁺ = U_triv⊕U_std` and `Ŵ∩M⁻ = U_sgn⊕e₂₁U_std`, and for a stored row
//! we form the products of **both** `τ`-eigenspace copies it contributes
//! (`triv`→`M⁺`; `sgn`→`M⁻`; `std`→ the `e₁₁` copy in `M⁺` and the `e₂₁`
//! copy in `M⁻`), then project:
//!
//! | copy in | insert into |
//! |:--|:--|
//! | `M⁺` | `e_triv·(·) → U_triv`, `e₁₁·(·) → U_std` |
//! | `M⁻` | `e_sgn·(·) → U_sgn`, `e₁₂·(·) → U_std` (`e₁₂e₂₁ = e₁₁`) |
//!
//! Forming both copies is the generalisation of the involution engine's
//! "`2π₊` and `2π₋` from one representative"; the two std copies are not
//! `τ`-related (they are `e₂₁`-related, and `e₂₁` moves block 0), so both are
//! lifted and multiplied — a bounded factor, not a blow-up. The full
//! argument is in `records/hky_engine_sym3_20261219/SYMMETRY.md`.
//!
//! All idempotents and the per-orbit lift/project tables are computed at run
//! time from the group algebra `F_p[S_3]` (no hand-derived constants); the
//! unit tests check the matrix-unit relations and the orbit tables against a
//! brute-force group-algebra action, and the integration tests compare the
//! profile and `contains_one` against [`closure_fast2`](super::hky_fp_tower_fast2).
//!
//! Exact, single pass, no skipping, no interreduction: a pilot instrument.

use std::collections::HashMap;
use std::time::Instant;

use crate::cryptanalysis::hky_fp_tower::{HkyRing, NfPoly};
use crate::cryptanalysis::hky_fp_tower_fast::{
    axpy_dense, detect_simd, mul_tower_var_pub as mul_tower_var, RowS, Simd,
};

pub const TRIV: usize = 0;
pub const STD: usize = 1;
pub const SGN: usize = 2;
pub const BLOCK_DIM: [u64; 3] = [1, 2, 1];
pub const BLOCK_NAME: [&str; 3] = ["triv", "std", "sgn"];
const NONE: u32 = u32::MAX;

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum Sym3Mode {
    /// All three multiplicity spaces (sound).
    Full,
    /// `U_triv` alone, closed under `e_triv T_v` (negative control: unsound).
    NaiveTrivial,
}

#[derive(Clone, Debug)]
pub struct Sym3Options {
    pub mode: Sym3Mode,
    /// Closedness check of the reconstructed `M`-space under every variable.
    pub verify: bool,
}

impl Default for Sym3Options {
    fn default() -> Self {
        Sym3Options {
            mode: Sym3Mode::Full,
            verify: false,
        }
    }
}

#[derive(Clone, Debug, Default)]
pub struct Sym3Closure {
    pub c: u32,
    pub cols: u64,
    /// `dims[d] = dim (V ∩ M_{≤d})` = `Σ_λ dim λ · #rows of U_λ, lead-deg ≤ d`.
    pub dims: Vec<u64>,
    pub contains_one: bool,
    pub block_cols: [u64; 3],
    pub block_rank: [u64; 3],
    pub muladds: u64,
    pub products: u64,
    pub inserted: u64,
    pub verify_products: u64,
    pub verify_nonzero: u64,
    pub ms: f64,
    pub simd: &'static str,
}

// ── F_p linear algebra (small, exact) ───────────────────────────────────

pub(in crate::cryptanalysis) fn inverse(a: u64, p: u64) -> u64 {
    assert!(a % p != 0, "sym3: inverse of 0");
    let (mut r, mut e, mut b) = (1u64, p - 2, a % p);
    while e > 0 {
        if e & 1 == 1 {
            r = r * b % p;
        }
        b = b * b % p;
        e >>= 1;
    }
    r
}

/// Pivot rows chosen while row-reducing the columns `L` (`|O|` entries each);
/// returns the row indices `R` so that `L[R, :]` is invertible, with
/// `rank = R.len()`.
pub(in crate::cryptanalysis) fn pivot_rows(l: &[Vec<u64>], p: u64) -> Vec<usize> {
    let ncoord = l.len();
    if ncoord == 0 {
        return Vec::new();
    }
    let dim = l[0].len();
    // work on the transpose: rows = coords, cols = slots
    let mut mat: Vec<Vec<u64>> = (0..ncoord).map(|j| l[j].clone()).collect();
    let mut rows = Vec::new();
    let mut r = 0usize;
    for col in 0..dim {
        if r == ncoord {
            break;
        }
        let piv = (r..ncoord).find(|&i| mat[i][col] % p != 0);
        let Some(piv) = piv else { continue };
        mat.swap(r, piv);
        rows.push(col);
        let inv = inverse(mat[r][col], p);
        for x in mat[r].iter_mut() {
            *x = *x % p * inv % p;
        }
        for i in 0..ncoord {
            if i != r && mat[i][col] % p != 0 {
                let f = mat[i][col];
                for s in 0..dim {
                    mat[i][s] = (mat[i][s] + (p - mat[r][s] * f % p)) % p;
                }
            }
        }
        r += 1;
    }
    rows
}

/// Inverse of a square `n×n` matrix over `F_p`.
pub(in crate::cryptanalysis) fn mat_inverse(a: &[Vec<u64>], p: u64) -> Vec<Vec<u64>> {
    let n = a.len();
    let mut m: Vec<Vec<u64>> = a
        .iter()
        .enumerate()
        .map(|(i, row)| {
            let mut r: Vec<u64> = row.iter().map(|&x| x % p).collect();
            r.extend((0..n).map(|j| if i == j { 1 } else { 0 }));
            r
        })
        .collect();
    for col in 0..n {
        let piv = (col..n).find(|&i| m[i][col] != 0).expect("sym3: singular");
        m.swap(col, piv);
        let inv = inverse(m[col][col], p);
        for x in m[col].iter_mut() {
            *x = *x * inv % p;
        }
        for i in 0..n {
            if i != col && m[i][col] != 0 {
                let f = m[i][col];
                for j in 0..2 * n {
                    m[i][j] = (m[i][j] + (p - m[col][j] * f % p)) % p;
                }
            }
        }
    }
    m.iter().map(|row| row[n..].to_vec()).collect()
}

// ── the group algebra F_p[S_3] ──────────────────────────────────────────

type Perm = [usize; 3];
const ID: Perm = [0, 1, 2];
const TAU: Perm = [0, 2, 1]; // (1 2), fixes block 0
const S01: Perm = [1, 0, 2]; // (0 1)

fn compose(a: Perm, b: Perm) -> Perm {
    [a[b[0]], a[b[1]], a[b[2]]]
}

fn sign(p: Perm) -> i64 {
    let mut s = 1;
    for i in 0..3 {
        for j in i + 1..3 {
            if p[i] > p[j] {
                s = -s;
            }
        }
    }
    s
}

fn act(p: Perm, mask: u64, t: usize) -> u64 {
    let full = (1u64 << t) - 1;
    let mut out = 0;
    for b in 0..3 {
        out |= ((mask >> (b * t)) & full) << (p[b] * t);
    }
    out
}

/// The idempotents and matrix units of `F_p[S_3]`, as coefficient vectors
/// over the six group elements `els`.
struct GroupAlgebra {
    p: u64,
    els: [Perm; 6],
    #[cfg_attr(not(test), allow(dead_code))]
    mult: [[usize; 6]; 6],
    e_triv: Vec<u64>,
    e_sgn: Vec<u64>,
    e11: Vec<u64>,
    #[cfg_attr(not(test), allow(dead_code))]
    e22: Vec<u64>,
    e21: Vec<u64>,
    e12: Vec<u64>,
}

impl GroupAlgebra {
    fn new(p: u64) -> GroupAlgebra {
        let els = [
            ID,
            TAU,
            S01,
            compose(S01, TAU),
            compose(TAU, S01),
            compose(TAU, compose(S01, TAU)),
        ];
        let idx = |g: Perm| els.iter().position(|&e| e == g).expect("sym3: closed");
        let mut mult = [[0usize; 6]; 6];
        for i in 0..6 {
            for j in 0..6 {
                mult[i][j] = idx(compose(els[i], els[j]));
            }
        }
        let zero = || vec![0u64; 6];
        let delta = |g: Perm| {
            let mut v = zero();
            v[idx(g)] = 1;
            v
        };
        let scale = |a: &[u64], s: u64| -> Vec<u64> { a.iter().map(|&x| x * s % p).collect() };
        let add = |a: &[u64], b: &[u64]| -> Vec<u64> {
            (0..6).map(|i| (a[i] + b[i]) % p).collect()
        };
        let sub = |a: &[u64], b: &[u64]| -> Vec<u64> {
            (0..6).map(|i| (a[i] + (p - b[i] % p)) % p).collect()
        };
        let prod = |a: &[u64], b: &[u64]| -> Vec<u64> {
            let mut c = zero();
            for i in 0..6 {
                if a[i] == 0 {
                    continue;
                }
                for j in 0..6 {
                    if b[j] == 0 {
                        continue;
                    }
                    let k = mult[i][j];
                    c[k] = (c[k] + a[i] * b[j]) % p;
                }
            }
            c
        };
        let i6 = inverse(6 % p, p);
        let i2 = inverse(2 % p, p);
        let mut e_triv = zero();
        let mut e_sgn = zero();
        for i in 0..6 {
            e_triv[i] = i6;
            e_sgn[i] = if sign(els[i]) == 1 { i6 } else { (p - i6) % p };
        }
        let e_std = sub(&sub(&delta(ID), &e_triv), &e_sgn);
        let tau = delta(TAU);
        let half_p = scale(&add(&delta(ID), &tau), i2); // (1+τ)/2
        let half_m = scale(&sub(&delta(ID), &tau), i2); // (1−τ)/2
        let e11 = prod(&e_std, &half_p);
        let e22 = prod(&e_std, &half_m);
        // e21 ∝ e22·(0 1)·e11, normalised so that e12·e21 = e11
        let s1 = delta(S01);
        let e21_raw = prod(&prod(&e22, &s1), &e11);
        let e12 = prod(&prod(&e11, &s1), &e22);
        let chk = prod(&e12, &e21_raw); // = α·e11
        // α = chk / e11 at a coefficient where e11 ≠ 0
        let pos = e11.iter().position(|&x| x != 0).expect("sym3: e11 ≠ 0");
        let alpha = chk[pos] * inverse(e11[pos], p) % p;
        let e21 = scale(&e21_raw, inverse(alpha, p));
        // sanity (checked again in tests): e12·e21 = e11, e21·e12 = e22
        debug_assert_eq!(prod(&e12, &e21), e11, "sym3: e12 e21 = e11");
        debug_assert_eq!(prod(&e21, &e12), e22, "sym3: e21 e12 = e22");
        GroupAlgebra {
            p,
            els,
            mult,
            e_triv,
            e_sgn,
            e11,
            e22,
            e21,
            e12,
        }
    }

    /// The `|O|×|O|` matrix of a group-algebra element acting on an orbit
    /// whose slots are the monomials `order` (slot `s` ↦ coefficient).
    /// `(A v)[r] = Σ_s A[r][s] v[s]`.
    fn op(&self, elt: &[u64], order: &[u64], t: usize) -> Vec<Vec<u64>> {
        let n = order.len();
        let pos: HashMap<u64, usize> = order.iter().enumerate().map(|(i, &m)| (m, i)).collect();
        let mut a = vec![vec![0u64; n]; n];
        for (i, &coef) in elt.iter().enumerate() {
            if coef == 0 {
                continue;
            }
            for (s, &m) in order.iter().enumerate() {
                let r = pos[&act(self.els[i], m, t)];
                a[r][s] = (a[r][s] + coef) % self.p;
            }
        }
        a
    }
}

// ── orbits ──────────────────────────────────────────────────────────────

struct Orbit {
    deg: u8,
    slots: Vec<u64>, // monomial columns, the orbit's slot order
    /// First block column of this orbit, per block (`NONE` if the block has
    /// no coordinate on this orbit).
    col: [u32; 3],
    /// lift[λ]: `ncoord_λ` vectors (length `|O|`) — the `M⁺` copy for triv/std,
    /// the `M⁻` copy for sgn.
    lift_triv: Vec<Vec<u64>>,
    lift_sgn: Vec<Vec<u64>>,
    lift_stdp: Vec<Vec<u64>>, // e₁₁ copy (M⁺)
    lift_stdm: Vec<Vec<u64>>, // e₂₁ copy (M⁻)
    /// proj[...]: `ncoord × |O|`, coordinate = row · slot-values.
    proj_triv: Vec<Vec<u64>>,     // from M⁺
    proj_std_plus: Vec<Vec<u64>>, // from M⁺
    proj_sgn: Vec<Vec<u64>>,      // from M⁻
    proj_std_minus: Vec<Vec<u64>>, // from M⁻ (via e₁₂)
}

/// `proj = L[R,:]⁻¹ · (E)[R,:]`, the functional giving the coordinates (in
/// the basis `l`) of `E·w` for a slot vector `w`.
pub(in crate::cryptanalysis) fn make_proj(l: &[Vec<u64>], e: &[Vec<u64>], p: u64) -> Vec<Vec<u64>> {
    let ncoord = l.len();
    if ncoord == 0 {
        return Vec::new();
    }
    let dim = l[0].len();
    let r = pivot_rows(l, p);
    assert_eq!(r.len(), ncoord, "sym3: lift basis not independent");
    let lr: Vec<Vec<u64>> = (0..ncoord)
        .map(|i| r.iter().map(|&row| l[i][row] % p).collect())
        .collect(); // ncoord×ncoord: column i of L restricted to rows R → as row i
    // lr is L[R,:]^T (coords × pivot); we need (L[R,:])^{-1}. L[R,:] has
    // entry (pivot a, coord i) = l[i][r[a]] = lr[i][a]. So L[R,:] = lr^T.
    let lrt: Vec<Vec<u64>> = (0..ncoord)
        .map(|a| (0..ncoord).map(|i| lr[i][a]).collect())
        .collect();
    let inv = mat_inverse(&lrt, p);
    // proj[i][s] = Σ_a inv[i][a] · E[r[a]][s]
    (0..ncoord)
        .map(|i| {
            (0..dim)
                .map(|s| {
                    let mut acc = 0u64;
                    for a in 0..ncoord {
                        acc = (acc + inv[i][a] * (e[r[a]][s] % p)) % p;
                    }
                    acc
                })
                .collect()
        })
        .collect()
}

/// A basis (as columns, slot vectors) of the image of operator `e`: its first
/// `rank` independent columns.
pub(in crate::cryptanalysis) fn image_basis(e: &[Vec<u64>], p: u64) -> Vec<Vec<u64>> {
    let n = e.len();
    let cols: Vec<Vec<u64>> = (0..n).map(|j| (0..n).map(|i| e[i][j] % p).collect()).collect();
    // choose independent columns greedily
    let mut chosen: Vec<Vec<u64>> = Vec::new();
    let mut basis_rref: Vec<Vec<u64>> = Vec::new(); // row-reduced for independence test
    for c in &cols {
        let mut v = c.clone();
        for b in &basis_rref {
            let piv = b.iter().position(|&x| x != 0).unwrap();
            if v[piv] != 0 {
                let f = v[piv];
                for s in 0..n {
                    v[s] = (v[s] + (p - b[s] * f % p)) % p;
                }
            }
        }
        if let Some(piv) = v.iter().position(|&x| x != 0) {
            let inv = inverse(v[piv], p);
            for x in v.iter_mut() {
                *x = *x * inv % p;
            }
            basis_rref.push(v);
            chosen.push(c.clone());
        }
    }
    chosen
}

// ── the space ───────────────────────────────────────────────────────────

struct Space {
    p: u64,
    t: usize,
    monos: Vec<u64>,
    index: HashMap<u64, u32>, // monomial mask → column
    mono_orbit: Vec<u32>, // monomial column → orbit id
    mono_slot: Vec<u8>,   // monomial column → slot index within its orbit
    orbits: Vec<Orbit>,
    col_orbit: [Vec<(u32, u8)>; 3], // block column → (orbit, coord index)
    col_deg: [Vec<u8>; 3],
    /// `x_v · m` CSR: `prod_dat[prod_off[v*|monos|+m] .. next]` = (mono col, coef).
    prod_off: Vec<u32>,
    prod_dat: Vec<(u32, u32)>,
}

impl Space {
    fn build(ring: &HkyRing, t: usize, c: u32) -> Space {
        let p = ring.p;
        let nt = 3 * t;
        let ga = GroupAlgebra::new(p);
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
            monos.iter().enumerate().map(|(i, &m)| (m, i as u32)).collect();
        let mut mono_orbit = vec![NONE; monos.len()];
        let mut mono_slot = vec![0u8; monos.len()];
        let mut orbits: Vec<Orbit> = Vec::new();
        let mut col_orbit: [Vec<(u32, u8)>; 3] = Default::default();
        let mut col_deg: [Vec<u8>; 3] = Default::default();
        for (mi, &m) in monos.iter().enumerate() {
            if mono_orbit[mi] != NONE {
                continue;
            }
            // slot order: distinct images under the six elements, de-duplicated
            // in first-seen order (the representative m first).
            let mut order: Vec<u64> = Vec::new();
            for &g in &ga.els {
                let x = act(g, m, t);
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
            // idempotent operators on this orbit
            let m_triv = ga.op(&ga.e_triv, &order, t);
            let m_sgn = ga.op(&ga.e_sgn, &order, t);
            let m_e11 = ga.op(&ga.e11, &order, t);
            let m_e12 = ga.op(&ga.e12, &order, t);
            let m_e21 = ga.op(&ga.e21, &order, t);
            let lift_triv = image_basis(&m_triv, p);
            let lift_sgn = image_basis(&m_sgn, p);
            let lift_stdp = image_basis(&m_e11, p);
            let lift_stdm: Vec<Vec<u64>> = lift_stdp
                .iter()
                .map(|b| mat_vec(&m_e21, b, p))
                .collect();
            let proj_triv = make_proj(&lift_triv, &m_triv, p);
            let proj_sgn = make_proj(&lift_sgn, &m_sgn, p);
            let proj_std_plus = make_proj(&lift_stdp, &m_e11, p);
            let proj_std_minus = make_proj(&lift_stdp, &m_e12, p);
            let deg = m.count_ones() as u8;
            let mut col = [NONE; 3];
            let ncoord = [lift_triv.len(), lift_stdp.len(), lift_sgn.len()];
            for b in 0..3 {
                if ncoord[b] > 0 {
                    col[b] = col_orbit[b].len() as u32;
                    for j in 0..ncoord[b] {
                        col_orbit[b].push((oid, j as u8));
                        col_deg[b].push(deg);
                    }
                }
            }
            orbits.push(Orbit {
                deg,
                slots: order,
                col,
                lift_triv,
                lift_sgn,
                lift_stdp,
                lift_stdm,
                proj_triv,
                proj_std_plus,
                proj_sgn,
                proj_std_minus,
            });
        }
        // product table
        let mut prod_off = Vec::with_capacity(nt * monos.len() + 1);
        let mut prod_dat = Vec::new();
        let mut tmp = Vec::new();
        prod_off.push(0u32);
        for v in 0..nt {
            for &m in &monos {
                tmp.clear();
                mul_tower_var(ring, m, v, 1, &mut tmp);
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
                            m.count_ones() == c,
                            "sym3: product left M_{{≤c}} from degree < c"
                        ),
                    }
                }
                prod_off.push(prod_dat.len() as u32);
            }
        }
        Space {
            p,
            t,
            monos,
            index,
            mono_orbit,
            mono_slot,
            orbits,
            col_orbit,
            col_deg,
            prod_off,
            prod_dat,
        }
    }

    fn prod(&self, v: usize, mono: usize) -> &[(u32, u32)] {
        let i = v * self.monos.len() + mono;
        &self.prod_dat[self.prod_off[i] as usize..self.prod_off[i + 1] as usize]
    }
}

pub(in crate::cryptanalysis) fn mat_vec(a: &[Vec<u64>], v: &[u64], p: u64) -> Vec<u64> {
    a.iter()
        .map(|row| {
            let mut acc = 0u64;
            for (x, &y) in row.iter().zip(v) {
                acc = (acc + x % p * (y % p)) % p;
            }
            acc
        })
        .collect()
}

// ── echelon over block columns ──────────────────────────────────────────

pub(in crate::cryptanalysis) struct ERow {
    pub(in crate::cryptanalysis) lead: u32,
    pub(in crate::cryptanalysis) deg: u8,
    /// Monic, leading column first. Upstream's hybrid representation
    /// (`hky_fp_tower_fast::RowS`): `Sparse` is an ascending `(column,
    /// coefficient)` list whose first entry is the lead; `Dense` is
    /// dense-from-lead with trailing zeros trimmed, as this store was
    /// before 2026-12-26.
    pub(in crate::cryptanalysis) data: RowS<u32>,
}

impl ERow {
    /// The row's non-zero `(column, coefficient)` entries, ascending.
    pub(in crate::cryptanalysis) fn for_each(&self, f: impl FnMut(u32, u32)) {
        self.data.for_each(f);
    }
    /// Non-zero count, the width a sparse row would occupy.
    pub(in crate::cryptanalysis) fn nnz(&self) -> usize {
        self.data.nnz()
    }
    /// Stored width, the width the row actually occupies.
    pub(in crate::cryptanalysis) fn words(&self) -> usize {
        self.data.words()
    }
    /// Bytes the row's coefficient store actually occupies. A sparse entry
    /// is a `(u32, u32)` pair, so it costs **8** bytes against a dense
    /// word's 4: a sparse row is smaller only below half density. The
    /// 2026-12-25 census compared `words`, which hides this factor.
    pub(in crate::cryptanalysis) fn bytes(&self) -> usize {
        match &self.data {
            RowS::Sparse(r) => r.len() * 8,
            RowS::Dense { v, .. } => v.len() * 4,
        }
    }
    pub(in crate::cryptanalysis) fn is_sparse(&self) -> bool {
        matches!(self.data, RowS::Sparse(_))
    }
    /// The entries as a vector, for the lift paths that need to iterate twice.
    pub(in crate::cryptanalysis) fn entries(&self) -> Vec<(u32, u64)> {
        let mut v = Vec::with_capacity(self.nnz());
        self.for_each(|c, x| v.push((c, u64::from(x))));
        v
    }
}

pub(in crate::cryptanalysis) struct Ech {
    pub(in crate::cryptanalysis) pivot: Vec<u32>,
    pub(in crate::cryptanalysis) rows: Vec<ERow>,
    /// A reduced row is stored dense when `nnz · dense_den > span ·
    /// dense_num`, the rule and the `1/3` default of the production engine
    /// (`Fast2Options::dense_num`, `dense_den`). `dense_num == 0` forces every
    /// row dense, which reproduces the pre-2026-12-26 store exactly;
    /// `dense_den == 0` forces every row sparse.
    pub(in crate::cryptanalysis) dense_num: usize,
    pub(in crate::cryptanalysis) dense_den: usize,
}

pub(in crate::cryptanalysis) struct Ctx {
    pub(in crate::cryptanalysis) p: u64,
    pub(in crate::cryptanalysis) p2: u64,
    pub(in crate::cryptanalysis) simd: Simd,
}

impl Ech {
    pub(in crate::cryptanalysis) fn new(n: usize) -> Ech {
        Ech {
            pivot: vec![NONE; n],
            rows: Vec::new(),
            dense_num: 1,
            dense_den: 3,
        }
    }

    /// An echelon whose rows are all stored dense, i.e. the row store as it
    /// was before the hybrid path; kept so a run can be compared against it.
    pub(in crate::cryptanalysis) fn new_dense(n: usize) -> Ech {
        Ech {
            pivot: vec![NONE; n],
            rows: Vec::new(),
            dense_num: 0,
            dense_den: 1,
        }
    }

    /// An echelon whose rows are all stored sparse: the floor of the row
    /// store, and the upper bound on what a sparse path can save.
    pub(in crate::cryptanalysis) fn new_sparse(n: usize) -> Ech {
        Ech {
            pivot: vec![NONE; n],
            rows: Vec::new(),
            dense_num: 1,
            dense_den: 0,
        }
    }

    /// Build the stored form of a reduced row given as ascending
    /// `(column, coefficient)` entries with a non-zero first entry.
    fn store(&self, lead: u32, entries: Vec<(u32, u32)>, ncol: usize) -> RowS<u32> {
        let span = ncol - lead as usize;
        if entries.len() * self.dense_den > span * self.dense_num {
            let last = entries[entries.len() - 1].0 as usize;
            let mut v = vec![0u32; last + 1 - lead as usize];
            for &(c, x) in &entries {
                v[(c - lead) as usize] = x;
            }
            RowS::Dense {
                lead,
                v,
                nnz: entries.len() as u32,
            }
        } else {
            RowS::Sparse(entries)
        }
    }

    /// Reduce the dense accumulator `acc` (entries below `p²`) against the
    /// rows from column `from`; return the normalised remainder and muladds.
    pub(in crate::cryptanalysis) fn reduce(
        &self,
        cx: &Ctx,
        acc: &mut [u64],
        from: usize,
    ) -> (Option<(u32, RowS<u32>)>, u64) {
        let p = cx.p;
        let n = acc.len();
        let mut muladds = 0u64;
        let mut col = from;
        while col < n {
            let v = acc[col] % p;
            if v == 0 {
                acc[col] = 0;
                col += 1;
                continue;
            }
            let r = self.pivot[col];
            if r == NONE {
                let inv = inverse(v, p);
                let mut entries: Vec<(u32, u32)> = Vec::new();
                for (i, &a) in acc[col..].iter().enumerate() {
                    let x = a % p * inv % p;
                    if x != 0 {
                        entries.push((col as u32 + i as u32, x as u32));
                    }
                }
                debug_assert_eq!(entries.first().map(|e| e.1), Some(1));
                return (Some((col as u32, self.store(col as u32, entries, n))), muladds);
            }
            let f = p - v;
            match &self.rows[r as usize].data {
                // `axpy_dense` touches the whole stored slice, zeros
                // included, so the dense branch costs `dv.len()` multiply-adds,
                // not `nnz`. Counting `nnz` here (as #720 did) made `muladds`
                // independent of the store but no longer the work done, and it
                // broke the pre-2026-12-26 regression anchor that
                // `RowStore::Dense` exists to reproduce. Restored in the
                // 2026-12-26 reconciliation; `nnz` is still what the sparse
                // branch costs, so `muladds` now depends on the store, which is
                // what `SymmOptions::store` documents.
                RowS::Dense { v: dv, .. } => {
                    axpy_dense(cx.simd, &mut acc[col..col + dv.len()], dv, f, cx.p2);
                    muladds += dv.len() as u64;
                }
                // Scatter-subtract: the lead entry is handled by the
                // explicit zeroing below, exactly as in the dense branch.
                RowS::Sparse(row) => {
                    for &(c2, x) in &row[1..] {
                        let i = c2 as usize;
                        let t = acc[i] + f * u64::from(x);
                        acc[i] = t.min(t.wrapping_sub(cx.p2));
                    }
                    muladds += row.len() as u64;
                }
            }
            acc[col] = 0;
            col += 1;
        }
        (None, muladds)
    }

    pub(in crate::cryptanalysis) fn insert(&mut self, lead: u32, deg: u8, data: RowS<u32>) {
        debug_assert_eq!(self.pivot[lead as usize], NONE);
        self.pivot[lead as usize] = self.rows.len() as u32;
        self.rows.push(ERow { lead, deg, data });
    }
}

// ── the closure ─────────────────────────────────────────────────────────

/// A newly inserted row, to process for products.
#[derive(Clone, Copy)]
struct Todo {
    block: u8,
    row: u32,
}

pub fn closure_sym3(
    ring: &HkyRing,
    gens: &[NfPoly],
    c: u32,
    t: usize,
    opts: &Sym3Options,
) -> Sym3Closure {
    let started = Instant::now();
    assert_eq!(ring.n_tower(), 3 * t, "sym3: ring must have 3 blocks of t");
    assert_eq!(ring.n_free, 0, "sym3: no free variables");
    let p = ring.p;
    let simd = detect_simd();
    let cx = Ctx {
        p,
        p2: p * p,
        simd,
    };
    let sp = Space::build(ring, t, c);
    let nmono = sp.monos.len();
    let mut ech: Vec<Ech> = (0..3).map(|b| Ech::new(sp.col_orbit[b].len())).collect();
    let mut out = Sym3Closure {
        c,
        cols: nmono as u64,
        block_cols: [
            sp.col_orbit[0].len() as u64,
            sp.col_orbit[1].len() as u64,
            sp.col_orbit[2].len() as u64,
        ],
        simd: match simd {
            Simd::Portable => "portable",
            Simd::Avx2 => "avx2",
            Simd::Avx512 => "avx512",
        },
        ..Default::default()
    };
    let mut queue: Vec<Todo> = Vec::new();

    // ── insert the generators (S_3-invariant → pure trivial block) ──
    for g in gens {
        if HkyRing::degree(g) > c {
            continue;
        }
        // coefficient per monomial column
        let mut cval: HashMap<u32, u64> = HashMap::new();
        for &(m, _f, x) in g {
            if x % p != 0 {
                cval.insert(sp.mono_orbit_col(m), x % p);
            }
        }
        // triv coordinate of each orbit = Σ_slots proj_triv·(values)
        let row = project_block(&sp, TRIV, &cval, p);
        insert_row(&sp, &mut ech[TRIV], &cx, TRIV as u8, row, &mut queue, &mut out);
    }

    // ── BFS closure ──
    let mut qi = 0usize;
    while qi < queue.len() {
        let td = queue[qi];
        qi += 1;
        let (lead_deg, _) = {
            let r = &ech[td.block as usize].rows[td.row as usize];
            (r.deg, r.lead)
        };
        if lead_deg as u32 >= c {
            continue; // products would leave M_{≤c}
        }
        // the M-copies this row contributes, by τ-eigenspace
        let copies = row_copies(&sp, &ech[td.block as usize], td);
        for (eps_minus, mvec) in &copies {
            for v in 0..t {
                out.products += 1;
                // T_v · mvec  → dense monomial accumulator (< p²)
                let mut acc = vec![0u64; nmono];
                for &(mono, coeff) in mvec {
                    let f = coeff as u64;
                    for &(col, pc) in sp.prod(v, mono as usize) {
                        let a = &mut acc[col as usize];
                        *a += f * pc as u64;
                        if *a >= cx.p2 {
                            *a -= cx.p2;
                        }
                    }
                }
                // group touched monomials by orbit, then project
                let mut touched: HashMap<u32, Vec<(u8, u64)>> = HashMap::new();
                for (col, a) in acc.iter().enumerate() {
                    let r = a % p;
                    if r != 0 {
                        touched
                            .entry(sp.mono_orbit[col])
                            .or_default()
                            .push((sp.mono_slot[col], r));
                    }
                }
                let (blk_a, blk_b): (usize, usize) = if *eps_minus {
                    (SGN, STD) // M⁻: → U_sgn and U_std (via e₁₂)
                } else {
                    (TRIV, STD) // M⁺: → U_triv and U_std (via e₁₁)
                };
                if opts.mode == Sym3Mode::NaiveTrivial {
                    // unsound control: only the trivial projection, from M⁺
                    let row = project_touched(&sp, TRIV, &touched, p, false);
                    insert_row(&sp, &mut ech[TRIV], &cx, TRIV as u8, row, &mut queue, &mut out);
                    continue;
                }
                let row_a = project_touched(&sp, blk_a, &touched, p, *eps_minus);
                insert_row(&sp, &mut ech[blk_a], &cx, blk_a as u8, row_a, &mut queue, &mut out);
                let row_b = project_touched(&sp, blk_b, &touched, p, *eps_minus);
                insert_row(&sp, &mut ech[blk_b], &cx, blk_b as u8, row_b, &mut queue, &mut out);
            }
        }
    }

    // ── results ──
    for b in 0..3 {
        out.block_rank[b] = ech[b].rows.len() as u64;
    }
    let mut dims = vec![0u64; c as usize + 1];
    for b in 0..3 {
        for r in &ech[b].rows {
            for d in r.deg as usize..=c as usize {
                dims[d] += BLOCK_DIM[b];
            }
        }
    }
    out.dims = dims;
    out.inserted = out.block_rank.iter().sum();
    // contains_one: the degree-0 orbit (empty mask) is a trivial column; 1 ∈ V
    // iff that column is a pivot of the trivial echelon.
    let one_col = sp.col_orbit[TRIV]
        .iter()
        .position(|&(o, _)| sp.orbits[o as usize].deg == 0)
        .map(|c| ech[TRIV].pivot[c] != NONE)
        .unwrap_or(false);
    out.contains_one = one_col;

    if opts.verify && !out.contains_one {
        let (pr, nz) = verify_closed(&sp, &ech, &cx, c);
        out.verify_products = pr;
        out.verify_nonzero = nz;
    }
    out.ms = started.elapsed().as_secs_f64() * 1e3;
    out
}

impl Space {
    fn mono_orbit_col(&self, m: u64) -> u32 {
        *self
            .index
            .get(&m)
            .expect("sym3: generator monomial not in M_{≤c}")
    }
}

/// Project a monomial→value map onto block `blk`, yielding a sparse block row.
fn project_block(sp: &Space, blk: usize, cval: &HashMap<u32, u64>, p: u64) -> Vec<(u32, u32)> {
    let mut touched: HashMap<u32, Vec<(u8, u64)>> = HashMap::new();
    for (&col, &x) in cval {
        touched
            .entry(sp.mono_orbit[col as usize])
            .or_default()
            .push((sp.mono_slot[col as usize], x % p));
    }
    project_touched(sp, blk, &touched, p, false)
}

/// Project the orbit-grouped monomial values `touched` onto block `blk`.
/// `from_minus` selects the `M⁻` projector (sgn / std-via-e₁₂) over the
/// `M⁺` one (triv / std-via-e₁₁).
fn project_touched(
    sp: &Space,
    blk: usize,
    touched: &HashMap<u32, Vec<(u8, u64)>>,
    p: u64,
    from_minus: bool,
) -> Vec<(u32, u32)> {
    let mut row: Vec<(u32, u32)> = Vec::new();
    for (&oid, slots) in touched {
        let ob = &sp.orbits[oid as usize];
        if ob.col[blk] == NONE {
            continue;
        }
        let proj = match (blk, from_minus) {
            (TRIV, _) => &ob.proj_triv,
            (SGN, _) => &ob.proj_sgn,
            (STD, false) => &ob.proj_std_plus,
            (STD, true) => &ob.proj_std_minus,
            _ => unreachable!(),
        };
        if proj.is_empty() {
            continue;
        }
        let base = ob.col[blk];
        for (j, prow) in proj.iter().enumerate() {
            let mut acc = 0u64;
            for &(s, val) in slots {
                acc = (acc + prow[s as usize] % p * (val % p)) % p;
            }
            if acc != 0 {
                row.push((base + j as u32, acc as u32));
            }
        }
    }
    row.sort_unstable_by_key(|t| t.0);
    row
}

/// Reduce a sparse block row against the echelon; on survival insert it and
/// queue it.
fn insert_row(
    sp: &Space,
    ech: &mut Ech,
    cx: &Ctx,
    block: u8,
    row: Vec<(u32, u32)>,
    queue: &mut Vec<Todo>,
    out: &mut Sym3Closure,
) {
    if row.is_empty() {
        return;
    }
    let ncol = sp.col_orbit[block as usize].len();
    let mut acc = vec![0u64; ncol];
    let mut from = ncol;
    for &(c, x) in &row {
        acc[c as usize] = x as u64;
        from = from.min(c as usize);
    }
    let (rem, ma) = ech.reduce(cx, &mut acc, from);
    out.muladds += ma;
    if let Some((lead, data)) = rem {
        let deg = sp.col_deg[block as usize][lead as usize];
        let ri = ech.rows.len() as u32;
        ech.insert(lead, deg, data);
        queue.push(Todo { block, row: ri });
    }
}

/// The `M`-space copies a stored row contributes, each tagged with its
/// `τ`-eigenspace (`true` = `M⁻`). Returned as sparse monomial vectors.
fn row_copies(sp: &Space, ech: &Ech, td: Todo) -> Vec<(bool, Vec<(u32, u32)>)> {
    let r = &ech.rows[td.row as usize];
    // the stored block row's non-zeros, whichever representation it is in
    let cols: Vec<(u32, u64)> = r.entries();
    let p = sp.p;
    let lift =
        |choose: &dyn Fn(&Orbit) -> &Vec<Vec<u64>>| -> Vec<(u32, u32)> {
            let mut m: HashMap<u32, u64> = HashMap::new();
            for &(col, x) in &cols {
                let (oid, j) = sp.col_orbit[td.block as usize][col as usize];
                let ob = &sp.orbits[oid as usize];
                let lv = &choose(ob)[j as usize];
                for (s, &coef) in lv.iter().enumerate() {
                    if coef != 0 {
                        let e = m.entry(sp.mono_col_of_slot(oid, s)).or_default();
                        *e = (*e + coef % p * (x % p)) % p;
                    }
                }
            }
            m.into_iter()
                .filter(|&(_, v)| v != 0)
                .map(|(c, v)| (c, v as u32))
                .collect()
        };
    match td.block as usize {
        TRIV => vec![(false, lift(&|o| &o.lift_triv))],
        SGN => vec![(true, lift(&|o| &o.lift_sgn))],
        STD => vec![
            (false, lift(&|o| &o.lift_stdp)),
            (true, lift(&|o| &o.lift_stdm)),
        ],
        _ => unreachable!(),
    }
}

impl Space {
    /// Monomial column of slot `s` within orbit `oid`.
    fn mono_col_of_slot(&self, oid: u32, s: usize) -> u32 {
        self.index[&self.orbits[oid as usize].slots[s]]
    }
}

/// Independent closedness check: reconstruct every stored multiplicity row
/// into its `M`-vectors, and verify that `x_v · (row)` lies back in the
/// reconstructed space `Ŵ` for **every** variable `v` and every row of
/// degree `< c`. Returns (products checked, how many were non-zero / escaped).
fn verify_closed(sp: &Space, ech: &[Ech], cx: &Ctx, c: u32) -> (u64, u64) {
    let p = sp.p;
    let nmono = sp.monos.len();
    let nt = 3 * sp.t;
    // Build a plain monomial-column echelon of Ŵ = ⊕ all M-copies.
    let mut wech = Ech::new(nmono);
    let mut deg_of = vec![0u8; nmono];
    for (ci, &m) in sp.monos.iter().enumerate() {
        deg_of[ci] = m.count_ones() as u8;
    }
    let reduce_insert = |mvec: &[(u32, u32)], wech: &mut Ech| {
        if mvec.is_empty() {
            return;
        }
        let mut acc = vec![0u64; nmono];
        let mut from = nmono;
        for &(c, x) in mvec {
            acc[c as usize] = x as u64;
            from = from.min(c as usize);
        }
        if let (Some((lead, data)), _) = wech.reduce(cx, &mut acc, from) {
            let d = deg_of[lead as usize];
            wech.insert(lead, d, data);
        }
    };
    for b in 0..3 {
        for ri in 0..ech[b].rows.len() {
            for (_, mvec) in row_copies(sp, &ech[b], Todo { block: b as u8, row: ri as u32 }) {
                let mut v: Vec<(u32, u32)> = mvec;
                v.sort_unstable_by_key(|t| t.0);
                reduce_insert(&v, &mut wech);
            }
        }
    }
    // Now check closedness: every variable times every stored M-copy of
    // degree < c reduces to zero against wech.
    let mut products = 0u64;
    let mut nonzero = 0u64;
    for b in 0..3 {
        for ri in 0..ech[b].rows.len() {
            for (_, mvec) in row_copies(sp, &ech[b], Todo { block: b as u8, row: ri as u32 }) {
                // degree of this copy = lead degree of the row
                let deg = ech[b].rows[ri].deg;
                if deg as u32 >= c {
                    continue;
                }
                for v in 0..nt {
                    products += 1;
                    let mut acc = vec![0u64; nmono];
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
                    if rem.is_some() {
                        nonzero += 1;
                    }
                }
            }
        }
    }
    let _ = p;
    (products, nonzero)
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::cryptanalysis::f4_fp_tower::SquareRule;
    use crate::cryptanalysis::hky_fp_tower::HkyLimits;
    use crate::cryptanalysis::hky_fp_tower_fast::swap_first_two_blocks;
    use crate::cryptanalysis::hky_fp_tower_fast2::{closure_fast2, Fast2Options};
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

    /// Matrix-unit relations of the computed idempotents.
    #[test]
    fn idempotents_are_matrix_units() {
        let ga = GroupAlgebra::new(P);
        let prod = |a: &[u64], b: &[u64]| -> Vec<u64> {
            let mut c = vec![0u64; 6];
            for i in 0..6 {
                for j in 0..6 {
                    let k = ga.mult[i][j];
                    c[k] = (c[k] + a[i] * b[j]) % P;
                }
            }
            c
        };
        // idempotent
        assert_eq!(prod(&ga.e11, &ga.e11), ga.e11);
        assert_eq!(prod(&ga.e_triv, &ga.e_triv), ga.e_triv);
        assert_eq!(prod(&ga.e_sgn, &ga.e_sgn), ga.e_sgn);
        // orthogonality of the τ-split
        assert_eq!(prod(&ga.e11, &ga.e22), vec![0u64; 6]);
        // matrix units
        assert_eq!(prod(&ga.e12, &ga.e21), ga.e11);
        assert_eq!(prod(&ga.e21, &ga.e12), ga.e22);
        assert_eq!(prod(&ga.e21, &ga.e11), ga.e21);
        assert_eq!(prod(&ga.e22, &ga.e21), ga.e21);
        // completeness: e_triv + e11 + e22 + e_sgn = 1
        let mut one = vec![0u64; 6];
        for e in [&ga.e_triv, &ga.e11, &ga.e22, &ga.e_sgn] {
            for i in 0..6 {
                one[i] = (one[i] + e[i]) % P;
            }
        }
        let mut id = vec![0u64; 6];
        id[0] = 1;
        assert_eq!(one, id);
    }

    /// A stored multiplicity row lifts to M and projects back to itself.
    #[test]
    fn lift_project_roundtrip() {
        let t = 3;
        let ring = HkyRing::new(P, kummer_rules(t, 3), 0);
        let sp = Space::build(&ring, t, 4);
        // for each orbit and block, lift each coordinate basis vector, then
        // project: must give the standard unit coordinate.
        for ob in &sp.orbits {
            for (blk, (lift, proj)) in [
                (TRIV, (&ob.lift_triv, &ob.proj_triv)),
                (STD, (&ob.lift_stdp, &ob.proj_std_plus)),
                (SGN, (&ob.lift_sgn, &ob.proj_sgn)),
            ] {
                let _ = blk;
                for (j, lv) in lift.iter().enumerate() {
                    for (i, prow) in proj.iter().enumerate() {
                        let mut acc = 0u64;
                        for (s, &coef) in lv.iter().enumerate() {
                            acc = (acc + prow[s] % P * (coef % P)) % P;
                        }
                        assert_eq!(acc, if i == j { 1 } else { 0 }, "roundtrip orbit");
                    }
                }
            }
        }
    }

    /// Returns (contains_one, verify_ran) for the aggregate check in the
    /// caller, after asserting the sym3 closure matches `closure_fast2`.
    fn compare(m: usize, t: usize, c: u32) -> (bool, bool) {
        assert_eq!(m, 3);
        let ring = HkyRing::new(P, kummer_rules(t, 3), 0);
        // a deterministic S_3-invariant generator: symmetrise a random poly.
        // Use the real driver path instead in integration; here a simple
        // invariant generator built by summing a monomial over its S_3 orbit.
        let g = symmetric_gen(&ring, t, c);
        let limits = HkyLimits {
            max_cols: u128::MAX,
            max_entries: 1_000_000_000,
            budget: Duration::from_secs(600),
            ..HkyLimits::default()
        };
        let opts = Fast2Options {
            symmetry: swap_first_two_blocks(t, 3),
            verify_closed: false,
            ..Fast2Options::default()
        };
        let (cl, _st) = closure_fast2(&ring, &[g.clone()], c, &limits, &opts);
        let s3 = closure_sym3(&ring, &[g], c, t, &Sym3Options { mode: Sym3Mode::Full, verify: true });
        assert_eq!(cl.dims, s3.dims, "profile t={t} c={c}");
        assert_eq!(cl.contains_one, s3.contains_one, "contains_one t={t} c={c}");
        let rank_fast = cl.dims.last().copied().unwrap_or(0);
        let rank_s3 = s3.dims.last().copied().unwrap_or(0);
        assert_eq!(rank_fast, rank_s3, "rank t={t} c={c}");
        // The verify only forms products for stored rows of degree < c; on
        // these tiny cells every row sits at degree c, so verify is vacuous
        // (verify_products == 0). It is exercised non-vacuously by
        // `verify_detects_non_closure` below and, at scale, by the k6 D7 run.
        if !s3.contains_one {
            assert_eq!(s3.verify_nonzero, 0, "closedness t={t} c={c}");
        }
        (s3.contains_one, s3.verify_products > 0)
    }

    /// An S_3-invariant generator: Σ over the S_3-orbit of a fixed mixed
    /// monomial of each block, scaled, so all three irreps can appear in V.
    fn symmetric_gen(ring: &HkyRing, t: usize, c: u32) -> NfPoly {
        // pick a handful of monomials and symmetrise each over S_3
        use crate::cryptanalysis::hky_fp_tower::MAX_FREE;
        let els = GroupAlgebra::new(ring.p).els;
        let mut raw: Vec<(Vec<u32>, u64)> = Vec::new();
        let seeds: [u64; 3] = [
            1 | (1 << t),                  // block0 var0 · block1 var0
            1 | (1 << (2 * t)),            // block0 var0 · block2 var0
            (1 << 1) | (1 << (t + 1)) | (1 << (2 * t)), // degree 3 mix
        ];
        for (si, &seed) in seeds.iter().enumerate() {
            if (seed.count_ones()) > c {
                continue;
            }
            let mut seen = std::collections::HashSet::new();
            for &g in &els {
                let m = act(g, seed, t);
                if !seen.insert(m) {
                    continue;
                }
                let mut e = vec![0u32; 3 * t];
                for j in 0..3 * t {
                    if (m >> j) & 1 == 1 {
                        e[j] = 1;
                    }
                }
                raw.push((e, (si as u64 + 2)));
            }
        }
        let _ = MAX_FREE;
        ring.from_raw(&raw)
    }

    #[test]
    fn matches_fast2_small() {
        compare(3, 2, 3);
        compare(3, 3, 3);
        compare(3, 3, 4);
    }

    /// The closedness verify is not vacuous and actually detects non-closure:
    /// a hand-built one-row space (a single degree-1 S_3-invariant) is NOT
    /// closed, since `x_v · (degree-1 invariant)` is degree 2 and leaves the
    /// 1-dimensional span. `verify_closed` must report a non-zero escape.
    #[test]
    fn verify_detects_non_closure() {
        let t = 3;
        let c = 3;
        let ring = HkyRing::new(P, kummer_rules(t, 3), 0);
        let sp = Space::build(&ring, t, c);
        let cx = Ctx {
            p: P,
            p2: P * P,
            simd: crate::cryptanalysis::hky_fp_tower_fast::detect_simd(),
        };
        // find a trivial-block column whose orbit has degree 1
        let (col, _) = sp.col_orbit[TRIV]
            .iter()
            .enumerate()
            .find(|(_, &(o, _))| sp.orbits[o as usize].deg == 1)
            .map(|(i, &oc)| (i as u32, oc))
            .expect("sym3: a degree-1 trivial column exists");
        let mut ech: Vec<Ech> = (0..3).map(|b| Ech::new(sp.col_orbit[b].len())).collect();
        ech[TRIV].insert(col, 1, RowS::Sparse(vec![(col, 1)])); // the degree-1 invariant, monic
        let (products, nonzero) = verify_closed(&sp, &ech, &cx, c);
        assert!(products > 0, "verify must form products for a degree-1 row");
        assert!(nonzero > 0, "a lone degree-1 invariant is not closed");
    }
}
