//! # Coefficient widths of the hky3 engine (`hky_fp_tower_fast2`).
//!
//! The engine stores echelon rows as sparse `(column, coefficient)` pairs or
//! dense coefficient slices and reduces products in an accumulator with
//! *lazy* reduction: an entry holds a value below `p²` and every
//! multiply-add `acc += f · x` is followed by one conditional subtraction of
//! `p²`; the value is reduced modulo `p` once, when its column is visited.
//! The engine is memory-bandwidth bound (`research/…/msum-growth`), so the
//! width of a stored coefficient and of an accumulator entry is the cost.
//!
//! [`Coef`] abstracts the width. Two implementations:
//!
//! - `u32` coefficients with `u64` accumulators: the engine as it was, for
//!   every `p < 2³¹`. `acc + f·x < 2 p² < 2⁶³`.
//! - `u16` coefficients with `u32` accumulators, for `p² ≤ 2³¹`
//!   (`p ≤ 46340`, [`U16_MAX_P`]).
//!
//! ## Exactness of the 16-bit path
//!
//! The invariant the engine maintains on every accumulator entry `a` is
//! `0 ≤ a < p²` at every point where it is read; the entries it writes are
//! (i) a coefficient `x < p` of the product being reduced (so `a = x <
//! p²`), (ii) `a ← lazy(a + f·x)` with `f = p − v` for some `1 ≤ v < p`
//! (so `1 ≤ f ≤ p − 1`) and `x < p` a stored coefficient, where
//! `lazy(t) = t` if `t < p²` and `t − p²` otherwise, and (iii) zero. Given
//! `a < p²`, `f ≤ p − 1`, `x ≤ p − 1`:
//!
//! ```text
//! t = a + f·x ≤ (p² − 1) + (p − 1)² = 2p² − 2p < 2p².
//! ```
//!
//! The subtraction brings `t` back below `p²` (one step suffices because
//! `t < 2p²`). So the arithmetic is exact in an integer type that holds
//! `2p² − 2p`; `u32` does when `2p² ≤ 2³²`, i.e. `p² ≤ 2³¹`, i.e.
//! `p ≤ 46340` (`46340² = 2 147 395 600 ≤ 2³¹ < 46341²`). Products `f·x`
//! and sums are therefore computed in `u32` without overflow, and
//! `t.min(t.wrapping_sub(p²))` is `lazy(t)` because `t.wrapping_sub(p²)`
//! is `t − p²` when `t ≥ p²` and wraps to a value `> t` otherwise. The
//! reduction of an accumulator entry modulo `p` ([`Coef::mod_p`]) widens it
//! to `u64` and uses the same Barrett step as the 32-bit path, which is exact
//! for every input below `p² < 2⁶⁴`. Hence for `p ≤ 46340` the 16-bit path
//! computes exactly what the 32-bit path computes, term for term.
//!
//! For `46340 < p < 2¹⁶` the stored coefficients would fit `u16` but
//! `a + f·x` can reach `2p² − 2p ≥ 2³²`, so a `u32` accumulator with this
//! lazy scheme is **not** exact; those primes stay on the 32-bit path
//! ([`Elem::Auto`]). (A reduction that keeps the accumulator below `p`
//! after every step would allow them at the cost of a reduction per
//! multiply-add; not done here.)
//!
//! The fault-injection control `fault = 2` of `Fast2Options` sets
//! `p² − 1` in place of `p²`; it is a deliberate miscomputation and the
//! bound above still holds for it.

use super::fp_gemm::{
    add_f64_reduced_into_u64, cvt_u32_to_f64, pack_b_put_u32_row, reduce_f64_to_u32, GemmSimd,
};
use super::hky_fp_tower_fast::{axpy_dense as axpy_dense_u32, barrett, Simd};

/// The largest `p` the 16-bit path is exact for: `p² ≤ 2³¹`.
pub const U16_MAX_P: u64 = 46340;

/// Which coefficient width `closure_fast2` uses.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Default)]
pub enum Elem {
    /// `u16` coefficients when `p ≤ U16_MAX_P`, `u32` otherwise.
    #[default]
    Auto,
    /// `u32` coefficients, `u64` accumulators (the engine as it was).
    U32,
    /// `u16` coefficients, `u32` accumulators; panics when `p > U16_MAX_P`.
    U16,
}

impl Elem {
    /// The width used for `p`: `"u16"` or `"u32"`.
    pub fn resolve(self, p: u64) -> &'static str {
        match self {
            Elem::U32 => "u32",
            Elem::U16 => {
                assert!(
                    p <= U16_MAX_P,
                    "hky_coef: the u16 element path needs p <= {U16_MAX_P} (p = {p})"
                );
                "u16"
            }
            Elem::Auto => {
                if p <= U16_MAX_P {
                    "u16"
                } else {
                    "u32"
                }
            }
        }
    }
}

/// A stored coefficient width with its accumulator type.
///
/// Values are always below `p`; accumulator entries below `p²` (see the
/// module documentation). Every conversion here is a plain cast; callers
/// guarantee the ranges.
pub(super) trait Coef:
    Copy + Send + Sync + Default + PartialEq + Eq + std::fmt::Debug + 'static
{
    /// The accumulator entry type, holding values below `2p²`.
    type Acc: Copy + Send + Sync + Default + PartialEq + Eq + std::fmt::Debug + 'static;
    /// `"u16"` or `"u32"`.
    const NAME: &'static str;
    /// The largest `p` the path is exact for.
    const MAX_P: u64;

    fn from_u32(x: u32) -> Self;
    fn to_u32(self) -> u32;
    fn is_zero(self) -> bool;

    fn acc_from_u64(x: u64) -> Self::Acc;
    fn acc_to_u64(a: Self::Acc) -> u64;
    fn acc_is_zero(a: Self::Acc) -> bool;

    /// `lazy(a + f·x)`: `a < p²`, `f < p`, `x < p`; result below `p²`.
    fn lazy_add(a: Self::Acc, f: Self::Acc, x: Self, p2: Self::Acc) -> Self::Acc;

    /// `acc[i] ← lazy(acc[i] + f·row[i])` for every `i`, vectorised.
    fn axpy_dense(simd: Simd, acc: &mut [Self::Acc], row: &[Self], f: Self::Acc, p2: Self::Acc);

    /// `self as f64` (the value is below `p`, so exact).
    fn to_f64(self) -> f64;

    /// `dst[i] ← src[i] as f64` for every `i`, for the f64 GEMM cascade
    /// (`fp_gemm`). The 32-bit path keeps upstream's vectorised
    /// conversion; the 16-bit path widens term by term (the cascade is
    /// bounded by the GEMM, not by this).
    fn cvt_to_f64(simd: GemmSimd, src: &[Self], dst: &mut [f64]);

    /// `dst[i] ← lazy(dst[i] + (c[i] mod p))` for the dense GEMM tiles of
    /// the sweep (`fp_gemm`); `c[i]` is a non-negative integer below
    /// `2⁵²`. The 32-bit path keeps upstream's kernel; the 16-bit path
    /// adds term by term, exact because `dst[i] < p² ≤ 2³¹` and the
    /// added residue is below `p`.
    fn add_f64_reduced_into_acc(dst: &mut [Self::Acc], c: &[f64], p: u64, m: u64, p2: Self::Acc);

    /// `dst[i] ← src[i] mod p`, returning how many are not zero: the way a
    /// dense stored row is read off an f64 panel (`fp_gemm`). The default
    /// is the scalar form; the 32-bit path overrides it with upstream's
    /// kernel.
    fn reduce_f64_into(_simd: GemmSimd, src: &[f64], dst: &mut [Self], p: u64, m: u64) -> u32 {
        let mut nnz = 0u32;
        for (d, &x) in dst.iter_mut().zip(src.iter()) {
            let v = barrett(x as u64, p, m) as u32;
            *d = Self::from_u32(v);
            if v != 0 {
                nnz += 1;
            }
        }
        nnz
    }

    /// `fp_gemm::pack_b_put_u32_row` for a row of width `Self`: writes
    /// `src` into row `kk` of a packed B panel at tile column `col_off`.
    /// The default re-packs through [`Coef::cvt_to_f64`]; the 32-bit path
    /// overrides it with upstream's kernel.
    fn pack_b_put_row(
        simd: GemmSimd,
        b_pack: &mut [f64],
        kc: usize,
        nr: usize,
        kk: usize,
        col_off: usize,
        src: &[Self],
    ) {
        if src.is_empty() {
            return;
        }
        let end = col_off + src.len();
        let mut c = col_off;
        while c < end {
            let p_idx = c / nr;
            let in_p = c - p_idx * nr;
            let take = (nr - in_p).min(end - c);
            let dst = &mut b_pack[p_idx * kc * nr + kk * nr + in_p..][..take];
            Self::cvt_to_f64(simd, &src[c - col_off..][..take], dst);
            c += take;
        }
    }

    /// `a mod p` for `a < p²`; `m = ⌊2⁶⁴ / p⌋`.
    #[inline(always)]
    fn mod_p(a: Self::Acc, p: u64, m: u64) -> u64 {
        barrett(Self::acc_to_u64(a), p, m)
    }

    /// Bytes of one sparse `(u32, Self)` term as stored, and of one dense word.
    const TERM_BYTES: u64 = std::mem::size_of::<(u32, Self)>() as u64;
    const WORD_BYTES: u64 = std::mem::size_of::<Self>() as u64;
    const ACC_BYTES: u64 = std::mem::size_of::<Self::Acc>() as u64;
}

impl Coef for u32 {
    type Acc = u64;
    const NAME: &'static str = "u32";
    const MAX_P: u64 = (1 << 31) - 1;

    #[inline(always)]
    fn from_u32(x: u32) -> Self {
        x
    }
    #[inline(always)]
    fn to_u32(self) -> u32 {
        self
    }
    #[inline(always)]
    fn is_zero(self) -> bool {
        self == 0
    }
    #[inline(always)]
    fn acc_from_u64(x: u64) -> u64 {
        x
    }
    #[inline(always)]
    fn acc_to_u64(a: u64) -> u64 {
        a
    }
    #[inline(always)]
    fn acc_is_zero(a: u64) -> bool {
        a == 0
    }
    #[inline(always)]
    fn lazy_add(a: u64, f: u64, x: u32, p2: u64) -> u64 {
        let t = a + f * u64::from(x);
        t.min(t.wrapping_sub(p2))
    }
    #[inline(always)]
    fn axpy_dense(simd: Simd, acc: &mut [u64], row: &[u32], f: u64, p2: u64) {
        // the kernel of the 32-bit engine, unchanged
        axpy_dense_u32(simd, acc, row, f, p2)
    }
    #[inline(always)]
    fn to_f64(self) -> f64 {
        self as f64
    }
    #[inline(always)]
    fn cvt_to_f64(simd: GemmSimd, src: &[u32], dst: &mut [f64]) {
        // the kernel of the 32-bit engine, unchanged
        cvt_u32_to_f64(simd, src, dst)
    }
    #[inline(always)]
    fn add_f64_reduced_into_acc(dst: &mut [u64], c: &[f64], p: u64, m: u64, p2: u64) {
        // the kernel of the 32-bit engine, unchanged
        add_f64_reduced_into_u64(dst, c, p, m, p2)
    }
    #[inline(always)]
    fn reduce_f64_into(simd: GemmSimd, src: &[f64], dst: &mut [u32], p: u64, m: u64) -> u32 {
        // the kernel of the 32-bit engine, unchanged
        reduce_f64_to_u32(simd, src, dst, p, m)
    }
    #[inline]
    fn pack_b_put_row(
        simd: GemmSimd,
        b_pack: &mut [f64],
        kc: usize,
        nr: usize,
        kk: usize,
        col_off: usize,
        src: &[u32],
    ) {
        // the kernel of the 32-bit engine, unchanged
        pack_b_put_u32_row(simd, b_pack, kc, nr, kk, col_off, src)
    }
}

impl Coef for u16 {
    type Acc = u32;
    const NAME: &'static str = "u16";
    const MAX_P: u64 = U16_MAX_P;

    #[inline(always)]
    fn from_u32(x: u32) -> Self {
        debug_assert!(x <= u32::from(u16::MAX));
        x as u16
    }
    #[inline(always)]
    fn to_u32(self) -> u32 {
        u32::from(self)
    }
    #[inline(always)]
    fn is_zero(self) -> bool {
        self == 0
    }
    #[inline(always)]
    fn acc_from_u64(x: u64) -> u32 {
        debug_assert!(x <= u64::from(u32::MAX));
        x as u32
    }
    #[inline(always)]
    fn acc_to_u64(a: u32) -> u64 {
        u64::from(a)
    }
    #[inline(always)]
    fn acc_is_zero(a: u32) -> bool {
        a == 0
    }
    #[inline(always)]
    fn lazy_add(a: u32, f: u32, x: u16, p2: u32) -> u32 {
        // a < p², f·x ≤ (p−1)², p² ≤ 2³¹: no overflow (module doc)
        let t = a + f * u32::from(x);
        t.min(t.wrapping_sub(p2))
    }
    #[inline(always)]
    fn axpy_dense(simd: Simd, acc: &mut [u32], row: &[u16], f: u32, p2: u32) {
        axpy_dense_u16(simd, acc, row, f, p2)
    }
    #[inline(always)]
    fn to_f64(self) -> f64 {
        f64::from(self)
    }
    #[inline(always)]
    fn cvt_to_f64(_simd: GemmSimd, src: &[u16], dst: &mut [f64]) {
        for (d, &x) in dst.iter_mut().zip(src.iter()) {
            *d = f64::from(x);
        }
    }
    #[inline(always)]
    fn add_f64_reduced_into_acc(dst: &mut [u32], c: &[f64], p: u64, m: u64, p2: u32) {
        for (d, &x) in dst.iter_mut().zip(c.iter()) {
            if x != 0.0 {
                // d < p² ≤ 2³¹ and the residue is below p: no overflow
                let t = *d + barrett(x as u64, p, m) as u32;
                *d = if t >= p2 { t - p2 } else { t };
            }
        }
    }
}

// ── the 16-bit dense kernel ──────────────────────────────────────────────

/// `acc[i] ← lazy(acc[i] + f·row[i])`: inputs below `p²`, `f < p`,
/// `row[i] < p`, `p² ≤ 2³¹`, so the sum is below `2³²` and one conditional
/// subtraction of `p²` (as an unsigned min) brings it back below `p²`.
#[inline(always)]
fn axpy16_body(acc: &mut [u32], row: &[u16], f: u32, p2: u32) {
    for (a, &x) in acc.iter_mut().zip(row.iter()) {
        let t = *a + f * u32::from(x);
        *a = t.min(t.wrapping_sub(p2));
    }
}

#[inline(never)]
fn axpy16_portable(acc: &mut [u32], row: &[u16], f: u32, p2: u32) {
    axpy16_body(acc, row, f, p2)
}

#[cfg(target_arch = "x86_64")]
#[target_feature(enable = "avx2")]
#[inline(never)]
unsafe fn axpy16_avx2(acc: &mut [u32], row: &[u16], f: u32, p2: u32) {
    axpy16_body(acc, row, f, p2)
}

#[cfg(target_arch = "x86_64")]
#[target_feature(enable = "avx512f,avx512dq,avx512vl,avx512bw")]
#[inline(never)]
unsafe fn axpy16_avx512(acc: &mut [u32], row: &[u16], f: u32, p2: u32) {
    axpy16_body(acc, row, f, p2)
}

#[inline]
fn axpy_dense_u16(simd: Simd, acc: &mut [u32], row: &[u16], f: u32, p2: u32) {
    match simd {
        Simd::Portable => axpy16_portable(acc, row, f, p2),
        #[cfg(target_arch = "x86_64")]
        // SAFETY: `detect_simd` returned the variant only after the CPU
        // reported the features the function is compiled for (avx512bw is
        // implied by the avx512f/dq/vl set on every CPU that has them).
        Simd::Avx2 => unsafe { axpy16_avx2(acc, row, f, p2) },
        #[cfg(target_arch = "x86_64")]
        // SAFETY: as above.
        Simd::Avx512 => unsafe { axpy16_avx512(acc, row, f, p2) },
        #[cfg(not(target_arch = "x86_64"))]
        _ => axpy16_portable(acc, row, f, p2),
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::cryptanalysis::hky_fp_tower_fast::detect_simd;

    /// Both widths agree with the definition on random data at the largest
    /// prime of the 16-bit path (and at a small one), through many lazy
    /// steps without an intermediate reduction.
    #[test]
    fn lazy_kernels_match_the_definition_at_the_bound() {
        use rand::{Rng, SeedableRng};
        let mut rng = rand::rngs::StdRng::seed_from_u64(7);
        for p in [7681u64, 46337, 46340 /* not prime: the bound itself */] {
            let p2 = p * p;
            let n = 1000;
            let m = (u128::from(u64::MAX) / u128::from(p)) as u64;
            let mut exact: Vec<u64> = vec![0; n];
            let mut a32: Vec<u64> = vec![0; n];
            let mut a16: Vec<u32> = vec![0; n];
            let mut s32: Vec<u64> = vec![0; n];
            let mut s16: Vec<u32> = vec![0; n];
            for _ in 0..200 {
                let f = rng.gen_range(1..p);
                let row: Vec<u32> = (0..n).map(|_| rng.gen_range(0..p) as u32).collect();
                let row16: Vec<u16> = row.iter().map(|&x| x as u16).collect();
                for i in 0..n {
                    exact[i] = (exact[i] + f * u64::from(row[i])) % p;
                    s32[i] = <u32 as Coef>::lazy_add(s32[i], f, row[i], p2);
                    s16[i] = <u16 as Coef>::lazy_add(s16[i], f as u32, row16[i], p2 as u32);
                }
                <u32 as Coef>::axpy_dense(detect_simd(), &mut a32, &row, f, p2);
                <u16 as Coef>::axpy_dense(detect_simd(), &mut a16, &row16, f as u32, p2 as u32);
                <u16 as Coef>::axpy_dense(Simd::Portable, &mut [0u32; 0], &[], 1, p2 as u32);
            }
            for i in 0..n {
                assert!(u64::from(a32[i]) < p2 && u64::from(a16[i]) < p2);
                assert_eq!(<u32 as Coef>::mod_p(a32[i], p, m), exact[i]);
                assert_eq!(<u16 as Coef>::mod_p(a16[i], p, m), exact[i]);
                assert_eq!(<u32 as Coef>::mod_p(s32[i], p, m), exact[i]);
                assert_eq!(<u16 as Coef>::mod_p(s16[i], p, m), exact[i]);
            }
        }
    }

    #[test]
    fn the_width_is_chosen_from_p() {
        assert_eq!(Elem::Auto.resolve(7681), "u16");
        assert_eq!(Elem::Auto.resolve(46340), "u16");
        assert_eq!(Elem::Auto.resolve(46341), "u32");
        assert_eq!(Elem::Auto.resolve(65521), "u32");
        assert_eq!(Elem::U32.resolve(7681), "u32");
        assert_eq!(Elem::U16.resolve(7681), "u16");
        assert_eq!(46340u64 * 46340, 2_147_395_600);
        assert!(46340u64 * 46340 <= 1 << 31 && 46341u64 * 46341 > 1 << 31);
    }

    #[test]
    #[should_panic(expected = "needs p <= 46340")]
    fn forcing_u16_on_a_large_prime_is_refused() {
        Elem::U16.resolve(65521);
    }
}
