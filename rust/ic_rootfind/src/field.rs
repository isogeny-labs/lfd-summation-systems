//! F_(2^n), n <= 191, three 64-bit words, sparse modulus x^n + sum x^e.

pub const W: usize = 3;

#[derive(Copy, Clone, PartialEq, Eq, PartialOrd, Ord, Default, Debug, Hash)]
pub struct Fe(pub [u64; W]);

impl Fe {
    pub const ZERO: Fe = Fe([0; W]);
    pub const ONE: Fe = Fe([1, 0, 0]);
    #[inline]
    pub fn is_zero(&self) -> bool {
        (self.0[0] | self.0[1] | self.0[2]) == 0
    }
    #[inline]
    pub fn bit(&self, i: usize) -> bool {
        (self.0[i >> 6] >> (i & 63)) & 1 == 1
    }
    pub fn unit(i: usize) -> Fe {
        let mut r = Fe::ZERO;
        r.0[i >> 6] = 1u64 << (i & 63);
        r
    }
    /// Index of the highest set bit.
    pub fn top(&self) -> Option<usize> {
        for i in (0..W).rev() {
            if self.0[i] != 0 {
                return Some(64 * i + 63 - self.0[i].leading_zeros() as usize);
            }
        }
        None
    }
    #[inline]
    pub fn and_parity(&self, m: &Fe) -> bool {
        (((self.0[0] & m.0[0]).count_ones() + (self.0[1] & m.0[1]).count_ones() + (self.0[2] & m.0[2]).count_ones()) & 1) == 1
    }
    pub fn hex(&self) -> String {
        let s = format!("{:016x}{:016x}{:016x}", self.0[2], self.0[1], self.0[0]);
        let t = s.trim_start_matches('0');
        if t.is_empty() { "0".into() } else { t.into() }
    }
    pub fn from_hex(s: &str) -> Fe {
        let v = u128::from_str_radix(&format!("{:0>48}", s)[16..], 16).unwrap();
        let hi = u64::from_str_radix(&format!("{:0>48}", s)[..16], 16).unwrap();
        Fe([v as u64, (v >> 64) as u64, hi])
    }
}

impl std::ops::BitXor for Fe {
    type Output = Fe;
    #[inline]
    fn bitxor(self, o: Fe) -> Fe {
        Fe([self.0[0] ^ o.0[0], self.0[1] ^ o.0[1], self.0[2] ^ o.0[2]])
    }
}
impl std::ops::BitXorAssign for Fe {
    #[inline]
    fn bitxor_assign(&mut self, o: Fe) {
        self.0[0] ^= o.0[0];
        self.0[1] ^= o.0[1];
        self.0[2] ^= o.0[2];
    }
}

#[cfg_attr(
    any(
        all(target_arch = "x86_64", target_feature = "pclmulqdq"),
        all(target_arch = "aarch64", target_feature = "aes")
    ),
    allow(dead_code)
)]
#[inline(always)]
pub(crate) fn clmul_portable(a: u64, b: u64) -> (u64, u64) {
    let a0 = a as u128;
    let a1 = a0 << 1;
    let a2 = a0 << 2;
    let a3 = a0 << 3;
    let tab: [u128; 16] = [
        0,
        a0,
        a1,
        a1 ^ a0,
        a2,
        a2 ^ a0,
        a2 ^ a1,
        a2 ^ a1 ^ a0,
        a3,
        a3 ^ a0,
        a3 ^ a1,
        a3 ^ a1 ^ a0,
        a3 ^ a2,
        a3 ^ a2 ^ a0,
        a3 ^ a2 ^ a1,
        a3 ^ a2 ^ a1 ^ a0,
    ];
    let mut acc = 0u128;
    for i in 0..16 {
        let nib = ((b >> (4 * i)) & 0xf) as usize;
        acc ^= tab[nib] << (4 * i);
    }
    (acc as u64, (acc >> 64) as u64)
}

#[cfg(all(target_arch = "x86_64", target_feature = "pclmulqdq"))]
#[inline(always)]
fn clmul(a: u64, b: u64) -> (u64, u64) {
    use std::arch::x86_64::*;
    // SAFETY: compile-time `pclmulqdq` target feature is enabled.
    unsafe {
        let p = _mm_clmulepi64_si128(_mm_set_epi64x(0, a as i64), _mm_set_epi64x(0, b as i64), 0);
        (_mm_cvtsi128_si64(p) as u64, _mm_extract_epi64(p, 1) as u64)
    }
}

#[cfg(all(target_arch = "x86_64", not(target_feature = "pclmulqdq")))]
#[target_feature(enable = "pclmulqdq")]
#[inline]
unsafe fn clmul_x86_pclmul(a: u64, b: u64) -> (u64, u64) {
    use std::arch::x86_64::*;
    let p = _mm_clmulepi64_si128(_mm_set_epi64x(0, a as i64), _mm_set_epi64x(0, b as i64), 0);
    (_mm_cvtsi128_si64(p) as u64, _mm_extract_epi64(p, 1) as u64)
}

#[cfg(all(target_arch = "x86_64", not(target_feature = "pclmulqdq")))]
#[inline(always)]
fn clmul(a: u64, b: u64) -> (u64, u64) {
    if std::arch::is_x86_feature_detected!("pclmulqdq") {
        // SAFETY: `pclmulqdq` support was checked at runtime.
        unsafe { clmul_x86_pclmul(a, b) }
    } else {
        clmul_portable(a, b)
    }
}

#[cfg(all(target_arch = "aarch64", target_feature = "aes"))]
#[inline(always)]
fn clmul(a: u64, b: u64) -> (u64, u64) {
    // SAFETY: compile-time `aes` target feature enables `PMULL` (`vmull_p64`).
    let p: u128 = unsafe { std::arch::aarch64::vmull_p64(a, b) };
    (p as u64, (p >> 64) as u64)
}

#[cfg(all(target_arch = "aarch64", not(target_feature = "aes")))]
#[target_feature(enable = "aes")]
#[inline]
unsafe fn clmul_aarch64_pmull(a: u64, b: u64) -> (u64, u64) {
    let p: u128 = std::arch::aarch64::vmull_p64(a, b);
    (p as u64, (p >> 64) as u64)
}

#[cfg(all(target_arch = "aarch64", not(target_feature = "aes")))]
#[inline(always)]
fn clmul(a: u64, b: u64) -> (u64, u64) {
    if std::arch::is_aarch64_feature_detected!("aes") {
        // SAFETY: `aes` (`PMULL`) support was checked at runtime.
        unsafe { clmul_aarch64_pmull(a, b) }
    } else {
        clmul_portable(a, b)
    }
}

#[cfg(not(any(target_arch = "x86_64", target_arch = "aarch64")))]
#[inline(always)]
fn clmul(a: u64, b: u64) -> (u64, u64) {
    clmul_portable(a, b)
}

#[derive(Clone, Debug)]
pub struct Field {
    pub n: usize,
    pub low: Vec<u32>,
    /// Packed bitmask of `sum x^e` for the low exponents (`e < 64`).
    lowmask0: u64,
}

impl Field {
    /// The lowest-weight irreducible x^n + x^k + 1 with least k, else the least pentanomial
    /// (the rule of csd.ic_dreg.binary_modulus).
    pub fn new(n: usize) -> Field {
        assert!((2..=191).contains(&n));
        for k in 1..n.min(64) {
            let f = Field::with_terms(n, &[k as u32, 0]);
            if f.irreducible() {
                return f;
            }
        }
        for k3 in 3..n.min(64) {
            for k2 in 2..k3 {
                for k1 in 1..k2 {
                    let f = Field::with_terms(n, &[k3 as u32, k2 as u32, k1 as u32, 0]);
                    if f.irreducible() {
                        return f;
                    }
                }
            }
        }
        unreachable!()
    }

    pub fn with_terms(n: usize, low: &[u32]) -> Field {
        assert!(low.iter().all(|&e| e < 64), "modulus low terms must have degree below 64");
        let mut lowmask0 = 0u64;
        for &e in low {
            lowmask0 |= 1u64 << e;
        }
        Field { n, low: low.to_vec(), lowmask0 }
    }

    /// Rabin: x^(2^n) = x and gcd(x^(2^(n/q)) - x, f) = 1 for every prime q | n.  The gcd is taken in this
    /// "field" (arithmetic modulo f is a ring for any f), by Euclid on bit vectors.
    fn irreducible(&self) -> bool {
        let x = Fe::unit(1);
        if self.n == 1 {
            return true;
        }
        let mut t = x;
        let mut at = vec![Fe::ZERO; self.n + 1];
        for slot in at.iter_mut().take(self.n + 1).skip(1) {
            t = self.sq(t);
            *slot = t;
        }
        if at[self.n] != x {
            return false;
        }
        let mut m = self.n;
        let mut q = 2;
        let mut primes = vec![];
        while q * q <= m {
            if m.is_multiple_of(q) {
                primes.push(q);
                while m.is_multiple_of(q) {
                    m /= q;
                }
            }
            q += 1;
        }
        if m > 1 {
            primes.push(m);
        }
        for q in primes {
            let g = at[self.n / q] ^ x;
            if !self.coprime_to_modulus(g) {
                return false;
            }
        }
        true
    }

    fn coprime_to_modulus(&self, g: Fe) -> bool {
        // polynomials as u256-like [u64; 4]
        let mut a = [0u64; 4];
        a[self.n >> 6] |= 1u64 << (self.n & 63);
        for &e in &self.low {
            a[(e >> 6) as usize] |= 1u64 << (e & 63);
        }
        let mut b = [g.0[0], g.0[1], g.0[2], 0];
        let deg = |p: &[u64; 4]| -> i32 {
            for i in (0..4).rev() {
                if p[i] != 0 {
                    return (64 * i + 63 - p[i].leading_zeros() as usize) as i32;
                }
            }
            -1
        };
        loop {
            let (da, db) = (deg(&a), deg(&b));
            if db < 0 {
                return da == 0;
            }
            if da < db {
                std::mem::swap(&mut a, &mut b);
                continue;
            }
            let s = (da - db) as usize;
            let (ws, bs) = (s >> 6, s & 63);
            for i in (0..4).rev() {
                if i >= ws {
                    let mut v = b[i - ws] << bs;
                    if bs > 0 && i > ws {
                        v |= b[i - ws - 1] >> (64 - bs);
                    }
                    a[i] ^= v;
                }
            }
        }
    }

    /// Fold a 2-word polynomial `p0 + p1 * 2^64` (deg <= 2n - 2) modulo `x^n + r` for `2 <= n <= 63`.
    #[inline(always)]
    fn reduce0(&self, mut p0: u64, mut p1: u64) -> Fe {
        let nb = self.n as u32;
        let keep = (1u64 << nb) - 1;
        let r = self.lowmask0;
        loop {
            let h0 = (p0 >> nb) | (p1 << (64 - nb));
            if h0 == 0 {
                return Fe([p0, 0, 0]);
            }
            let (l, u) = clmul(h0, r);
            p0 = (p0 & keep) ^ l;
            p1 = u;
        }
    }

    /// Fold a 4-word polynomial `q[0..4]` (deg <= 2n - 2) modulo `x^n + r` for `64 <= n <= 127`.
    /// After the first 2-word fold, `deg <= (n - 2) + 63 = n + 61`, so all remaining folds fit in 1 word.
    #[inline(always)]
    fn reduce1(&self, q: [u64; 4]) -> Fe {
        let nb = (self.n & 63) as u32;
        let keep = (1u64 << nb) - 1;
        let r = self.lowmask0;
        let h0 = (q[1] >> nb) | ((q[2] << 1) << (63 - nb));
        let h1 = (q[2] >> nb) | ((q[3] << 1) << (63 - nb));
        let (l0, u0) = clmul(h0, r);
        let (l1, u1) = clmul(h1, r);
        let mut p0 = q[0] ^ l0;
        let mut p1 = (q[1] & keep) ^ u0 ^ l1;
        let mut p2 = u1;
        loop {
            let top = (p1 >> nb) | ((p2 << 1) << (63 - nb));
            if top == 0 {
                return Fe([p0, p1, 0]);
            }
            let (lt, ut) = clmul(top, r);
            p0 ^= lt;
            p1 = (p1 & keep) ^ ut;
            p2 = 0;
        }
    }

    /// Fold a 6-word polynomial `q[0..6]` (deg <= 2n - 2) modulo `x^n + r` for `128 <= n <= 191`.
    /// Pass 1 drops degree to `<= (n - 2) + 63 = n + 61`; Pass 2 folds at most 62 bits against `deg(r) <= 63`,
    /// yielding `deg <= 124 < 128 <= n` in two branch-free passes.
    #[inline(always)]
    fn reduce2(&self, q: [u64; 6]) -> Fe {
        let nb = (self.n & 63) as u32;
        let keep = (1u64 << nb) - 1;
        let r = self.lowmask0;
        let h0 = (q[2] >> nb) | ((q[3] << 1) << (63 - nb));
        let h1 = (q[3] >> nb) | ((q[4] << 1) << (63 - nb));
        let h2 = (q[4] >> nb) | ((q[5] << 1) << (63 - nb));
        let (l0, u0) = clmul(h0, r);
        let (l1, u1) = clmul(h1, r);
        let (l2, u2) = clmul(h2, r);
        let mut p0 = q[0] ^ l0;
        let mut p1 = q[1] ^ u0 ^ l1;
        let mut p2 = (q[2] & keep) ^ u1 ^ l2;
        let p3 = u2;
        let top = (p2 >> nb) | ((p3 << 1) << (63 - nb));
        p2 &= keep;
        let (lt, ut) = clmul(top, r);
        p0 ^= lt;
        p1 ^= ut;
        Fe([p0, p1, p2])
    }

    /// a * x (one shift and one conditional fold).
    #[inline(always)]
    pub fn mulx(&self, a: Fe) -> Fe {
        let n = self.n;
        let carry = (a.0[(n - 1) >> 6] >> ((n - 1) & 63)) & 1;
        let mut t = [a.0[0] << 1, (a.0[1] << 1) | (a.0[0] >> 63), (a.0[2] << 1) | (a.0[1] >> 63)];
        t[n >> 6] &= !(1u64 << (n & 63));
        t[0] ^= self.lowmask0 & carry.wrapping_neg();
        Fe(t)
    }

    #[inline(always)]
    pub fn mul(&self, a: Fe, b: Fe) -> Fe {
        let (a, b) = (a.0, b.0);
        if self.n < 64 {
            let (l, h) = clmul(a[0], b[0]);
            self.reduce0(l, h)
        } else if self.n == 64 {
            let (l, h) = clmul(a[0], b[0]);
            self.reduce1([l, h, 0, 0])
        } else if self.n < 128 {
            let (l0, h0) = clmul(a[0], b[0]);
            let (l2, h2) = clmul(a[1], b[1]);
            let (lm, hm) = clmul(a[0] ^ a[1], b[0] ^ b[1]);
            self.reduce1([l0, h0 ^ lm ^ l0 ^ l2, l2 ^ hm ^ h0 ^ h2, h2])
        } else if self.n == 128 {
            let (l0, h0) = clmul(a[0], b[0]);
            let (l2, h2) = clmul(a[1], b[1]);
            let (lm, hm) = clmul(a[0] ^ a[1], b[0] ^ b[1]);
            self.reduce2([l0, h0 ^ lm ^ l0 ^ l2, l2 ^ hm ^ h0 ^ h2, h2, 0, 0])
        } else {
            // 3-way Karatsuba over F_2[x]: 6 carryless 64x64 multiplies instead of 9 schoolbook multiplies.
            let (l00, h00) = clmul(a[0], b[0]);
            let (l11, h11) = clmul(a[1], b[1]);
            let (l22, h22) = clmul(a[2], b[2]);
            let (l01, h01) = clmul(a[0] ^ a[1], b[0] ^ b[1]);
            let (l02, h02) = clmul(a[0] ^ a[2], b[0] ^ b[2]);
            let (l12, h12) = clmul(a[1] ^ a[2], b[1] ^ b[2]);
            let q = [
                l00,
                h00 ^ l01 ^ l00 ^ l11,
                h01 ^ h00 ^ h11 ^ l11 ^ l02 ^ l00 ^ l22,
                h11 ^ h02 ^ h00 ^ h22 ^ l12 ^ l11 ^ l22,
                h12 ^ h11 ^ h22 ^ l22,
                h22,
            ];
            self.reduce2(q)
        }
    }

    #[inline(always)]
    pub fn sq(&self, a: Fe) -> Fe {
        let a = a.0;
        if self.n < 64 {
            let (l, h) = clmul(a[0], a[0]);
            self.reduce0(l, h)
        } else if self.n == 64 {
            let (l, h) = clmul(a[0], a[0]);
            self.reduce1([l, h, 0, 0])
        } else if self.n < 128 {
            let (l0, h0) = clmul(a[0], a[0]);
            let (l1, h1) = clmul(a[1], a[1]);
            self.reduce1([l0, h0, l1, h1])
        } else if self.n == 128 {
            let (l0, h0) = clmul(a[0], a[0]);
            let (l1, h1) = clmul(a[1], a[1]);
            self.reduce2([l0, h0, l1, h1, 0, 0])
        } else {
            let (l0, h0) = clmul(a[0], a[0]);
            let (l1, h1) = clmul(a[1], a[1]);
            let (l2, h2) = clmul(a[2], a[2]);
            self.reduce2([l0, h0, l1, h1, l2, h2])
        }
    }

    /// x^(2^n - 2) by Itoh-Tsujii.
    pub fn inv(&self, x: Fe) -> Fe {
        let e = self.n - 1;
        let top = usize::BITS as usize - 1 - e.leading_zeros() as usize;
        let mut have = 1usize;
        let mut t = x;
        for i in (0..top).rev() {
            let mut s = t;
            for _ in 0..have {
                s = self.sq(s);
            }
            t = self.mul(s, t);
            have *= 2;
            if (e >> i) & 1 == 1 {
                t = self.mul(self.sq(t), x);
                have += 1;
            }
        }
        self.sq(t)
    }

    /// out[i] = 1/in[i]; zeros are skipped and stay zero.  One inversion and three multiplications each.
    pub fn batch_inv(&self, input: &[Fe], out: &mut [Fe]) {
        let mut acc = Fe::ONE;
        for i in 0..input.len() {
            out[i] = acc;
            if !input[i].is_zero() {
                acc = self.mul(acc, input[i]);
            }
        }
        acc = self.inv(acc);
        for i in (0..input.len()).rev() {
            if input[i].is_zero() {
                out[i] = Fe::ZERO;
                continue;
            }
            out[i] = self.mul(out[i], acc);
            acc = self.mul(acc, input[i]);
        }
    }

    /// Bit-by-bit product, for the self-test of `mul`.
    pub fn mul_slow(&self, a: Fe, b: Fe) -> Fe {
        let mut r = Fe::ZERO;
        let mut t = a;
        for i in 0..self.n {
            if b.bit(i) {
                r ^= t;
            }
            // t *= x
            let carry = t.bit(self.n - 1);
            t = Fe([t.0[0] << 1, (t.0[1] << 1) | (t.0[0] >> 63), (t.0[2] << 1) | (t.0[1] >> 63)]);
            if carry {
                t.0[self.n >> 6] &= !(1u64 << (self.n & 63));
                for &e in &self.low {
                    t ^= Fe::unit(e as usize);
                }
            }
        }
        r
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn clmul_bit_by_bit(a: u64, b: u64) -> (u64, u64) {
        let (mut lo, mut hi) = (0u64, 0u64);
        for i in 0..64 {
            if (b >> i) & 1 == 1 {
                lo ^= a << i;
                if i > 0 {
                    hi ^= a >> (64 - i);
                }
            }
        }
        (lo, hi)
    }

    fn next_u64(state: &mut u64) -> u64 {
        *state = state.wrapping_add(0x9E3779B97F4A7C15);
        let mut z = *state;
        z = (z ^ (z >> 30)).wrapping_mul(0xBF58476D1CE4E5B9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94D049BB133111EB);
        z ^ (z >> 31)
    }

    fn rand_fe(state: &mut u64, n: usize) -> Fe {
        let mut v = [next_u64(state), next_u64(state), next_u64(state)];
        for (i, w) in v.iter_mut().enumerate() {
            let base = 64 * i;
            if base >= n {
                *w = 0;
            } else if base + 64 > n {
                *w &= (1u64 << (n - base)) - 1;
            }
        }
        Fe(v)
    }

    #[test]
    fn clmul_hardware_and_portable_match_bit_by_bit() {
        let edges = [
            0u64,
            1,
            2,
            3,
            u64::MAX,
            u64::MAX - 1,
            1u64 << 63,
            (1u64 << 63) | 1,
            0x5555_5555_5555_5555,
            0xAAAA_AAAA_AAAA_AAAA,
            0x8000_0000_0000_0001,
        ];
        for &a in &edges {
            for &b in &edges {
                let want = clmul_bit_by_bit(a, b);
                assert_eq!(clmul(a, b), want);
                assert_eq!(clmul_portable(a, b), want);
            }
        }
        let mut st = 0x1234_5678_9ABC_DEF0u64;
        for _ in 0..5000 {
            let (a, b) = (next_u64(&mut st), next_u64(&mut st));
            let want = clmul_bit_by_bit(a, b);
            assert_eq!(clmul(a, b), want);
            assert_eq!(clmul_portable(a, b), want);
        }
    }

    #[test]
    fn field_ops_match_slow_across_all_limb_boundaries_and_high_lowterms() {
        let mut st = 42u64;
        for &n in &[2usize, 3, 4, 7, 16, 31, 62, 63, 64, 65, 66, 97, 126, 127, 128, 129, 131, 163, 190, 191] {
            let f = Field::new(n);
            let max_el = {
                let mut m = [u64::MAX; 3];
                for (i, w) in m.iter_mut().enumerate() {
                    let base = 64 * i;
                    if base >= n {
                        *w = 0;
                    } else if base + 64 > n {
                        *w &= (1u64 << (n - base)) - 1;
                    }
                }
                Fe(m)
            };
            let specials = [Fe::ZERO, Fe::ONE, Fe::unit(1), Fe::unit(n - 1), max_el];
            for &a in &specials {
                for &b in &specials {
                    assert_eq!(f.mul(a, b), f.mul_slow(a, b), "special mul n={n}");
                }
                assert_eq!(f.sq(a), f.mul_slow(a, a), "special sq n={n}");
                assert_eq!(f.mulx(a), f.mul_slow(a, Fe::unit(1)), "special mulx n={n}");
                if !a.is_zero() {
                    assert_eq!(f.mul(a, f.inv(a)), Fe::ONE, "special inv n={n}");
                }
            }
            for _ in 0..250 {
                let (a, b) = (rand_fe(&mut st, n), rand_fe(&mut st, n));
                assert_eq!(f.mul(a, b), f.mul_slow(a, b), "rand mul n={n}");
                assert_eq!(f.sq(a), f.mul_slow(a, a), "rand sq n={n}");
                assert_eq!(f.mulx(a), f.mul_slow(a, Fe::unit(1)), "rand mulx n={n}");
            }
        }
        // Stress adversarial maximum low-term exponent e = 63 across 1-, 2-, and 3-word boundaries.
        for &n in &[64usize, 65, 127, 128, 129, 131, 191] {
            let f = Field::with_terms(n, &[63, 62, 1, 0]);
            for _ in 0..200 {
                let (a, b) = (rand_fe(&mut st, n), rand_fe(&mut st, n));
                assert_eq!(f.mul(a, b), f.mul_slow(a, b), "high-lowterm mul n={n}");
                assert_eq!(f.sq(a), f.mul_slow(a, a), "high-lowterm sq n={n}");
                assert_eq!(f.mulx(a), f.mul_slow(a, Fe::unit(1)), "high-lowterm mulx n={n}");
            }
        }
    }
}
