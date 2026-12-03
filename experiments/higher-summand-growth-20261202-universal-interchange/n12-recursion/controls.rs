//! N12 independent polynomial recursion and native source-fidelity controls.
//! Reuses the frozen N11 coefficient-vector/subset-determinant implementation.
//! The native module is composed only from recorded exact source byte spans.
//! Finite comparisons do not establish universal grouping or source correctness.
use std::fs;

type Poly = Vec<i128>;
type QCoeffs = [[i128; 4]; 4];

#[derive(Clone, Copy)]
struct Ring {
    // Zero denotes the integers. Positive values denote Z/modulus Z.
    modulus: i128,
}

impl Ring {
    fn norm(self, x: i128) -> i128 {
        if self.modulus == 0 { x } else { x.rem_euclid(self.modulus) }
    }
    fn add(self, x: i128, y: i128) -> i128 {
        self.norm(x.checked_add(y).expect("checked i128 addition"))
    }
    fn neg(self, x: i128) -> i128 {
        self.norm(x.checked_neg().expect("checked i128 negation"))
    }
    fn mul(self, x: i128, y: i128) -> i128 {
        self.norm(x.checked_mul(y).expect("checked i128 multiplication"))
    }
    fn pow(self, x: i128, n: usize) -> i128 {
        let mut out = self.norm(1);
        for _ in 0..n { out = self.mul(out, x); }
        out
    }
    fn poly(self, mut p: Poly) -> Poly {
        for c in &mut p { *c = self.norm(*c); }
        while p.len() > 1 && p.last() == Some(&0) { p.pop(); }
        if p.is_empty() { p.push(0); }
        p
    }
    fn poly_add(self, p: &[i128], q: &[i128]) -> Poly {
        let mut out = vec![0; p.len().max(q.len())];
        for (i, c) in out.iter_mut().enumerate() {
            *c = self.add(*p.get(i).unwrap_or(&0), *q.get(i).unwrap_or(&0));
        }
        self.poly(out)
    }
    fn poly_neg(self, p: &[i128]) -> Poly {
        self.poly(p.iter().map(|&x| self.neg(x)).collect())
    }
    fn poly_mul(self, p: &[i128], q: &[i128]) -> Poly {
        let mut out = vec![0; p.len() + q.len() - 1];
        for (i, &x) in p.iter().enumerate() {
            for (j, &y) in q.iter().enumerate() {
                out[i + j] = self.add(out[i + j], self.mul(x, y));
            }
        }
        self.poly(out)
    }
    fn label(self) -> String {
        if self.modulus == 0 { "Z".into() } else { format!("Zmod{}", self.modulus) }
    }
}

fn zero(p: &[i128]) -> bool { p.iter().all(|&x| x == 0) }

// dp[mask] is the signed sum of products using the first |mask| rows
// and exactly the selected columns. Adding j introduces one inversion
// for each previously selected column strictly greater than j.
fn determinant(m: &[Vec<Poly>], r: Ring) -> Poly {
    let n = m.len();
    assert!(n <= 16, "fixed resource bound");
    assert!(m.iter().all(|row| row.len() == n));
    let mut dp = vec![vec![0]; 1usize << n];
    dp[0] = vec![r.norm(1)];
    for mask in 0..(1usize << n) {
        let row = mask.count_ones() as usize;
        if row == n || zero(&dp[mask]) { continue; }
        for col in 0..n {
            if mask & (1 << col) != 0 || zero(&m[row][col]) { continue; }
            let mut term = r.poly_mul(&dp[mask], &m[row][col]);
            if (mask >> (col + 1)).count_ones() % 2 == 1 {
                term = r.poly_neg(&term);
            }
            let target = mask | (1 << col);
            dp[target] = r.poly_add(&dp[target], &term);
        }
    }
    dp.pop().unwrap()
}

// Construct shifted descending coefficient rows directly, independently
// of the guarded natural-subtraction indexing in the Lean definition.
fn resultant_poly(d: usize, e: usize, f: &[Poly], g: &[Poly], r: Ring) -> Poly {
    let n = d + e;
    let mut m = vec![vec![vec![0]; n]; n];
    for (row, cells) in m.iter_mut().enumerate().take(e) {
        for j in 0..=d {
            cells[row + j] = f.get(d - j).cloned().unwrap_or_else(|| vec![0]);
        }
    }
    for row in 0..d {
        for j in 0..=e {
            m[e + row][row + j] = g.get(e - j).cloned().unwrap_or_else(|| vec![0]);
        }
    }
    determinant(&m, r)
}

fn constants(p: &[i128], r: Ring) -> Vec<Poly> {
    p.iter().map(|&x| vec![r.norm(x)]).collect()
}

fn resultant_scalar(d: usize, e: usize, f: &[i128], g: &[i128], r: Ring) -> i128 {
    let p = resultant_poly(d, e, &constants(f, r), &constants(g, r), r);
    assert_eq!(p.len(), 1);
    p[0]
}

mod native {
    include!("native-fragment.rs");
    pub fn eval(p: u64, a: u64, b: u64, xs: &[u64]) -> u64 {
        s_val(Curve { p, a, b }, xs)
    }
}

fn coeff(state: &mut u64, modulus: u64) -> i128 {
    *state = state.wrapping_mul(6364136223846793005).wrapping_add(1442695040888963407);
    ((*state >> 32) % modulus) as i128
}

fn s3_coeffs(a: i128, b: i128, x: i128, y: i128, r: Ring) -> Poly {
    let sum = r.add(x, y);
    let product = r.mul(x, y);
    let c = r.add(r.pow(r.add(product, r.neg(a)), 2), r.neg(r.mul(r.mul(4, b), sum)));
    let b1 = r.neg(r.mul(2, r.add(r.mul(sum, r.add(product, a)), r.mul(2, b))));
    let a2 = r.pow(r.add(x, r.neg(y)), 2);
    r.poly(vec![c, b1, a2])
}

// Rows are z powers and columns are w powers in S3(u,w,z).
fn s3_tensor(a: i128, b: i128, u: i128, r: Ring) -> QCoeffs {
    let mut q = [[0; 4]; 4];
    q[0][0] = r.add(r.pow(a, 2), r.neg(r.mul(r.mul(4, b), u)));
    q[0][1] = r.neg(r.add(r.mul(r.mul(2, a), u), r.mul(4, b)));
    q[1][0] = q[0][1];
    q[0][2] = r.pow(u, 2);
    q[2][0] = q[0][2];
    q[1][1] = r.neg(r.mul(2, r.add(r.pow(u, 2), a)));
    q[1][2] = r.neg(r.mul(2, u));
    q[2][1] = q[1][2];
    q[2][2] = r.norm(1);
    q
}

fn q_w(q: &QCoeffs, r: Ring) -> Vec<Poly> {
    (0..3).map(|i| r.poly((0..3).map(|j| q[i][j]).collect())).collect()
}

// Construct the literal S3 formula in a polynomial ring, without the table.
fn literal_s3_in_z(a: i128, b: i128, u: i128, r: Ring) -> Vec<Poly> {
    let up = r.poly(vec![u]);
    let w = r.poly(vec![0, 1]);
    let sum = r.poly_add(&up, &w);
    let pr = r.poly_mul(&up, &w);
    let e = r.poly_add(&pr, &r.poly(vec![r.neg(a)]));
    let c = r.poly_add(&r.poly_mul(&e, &e),
        &r.poly_neg(&r.poly_mul(&r.poly(vec![r.mul(4, b)]), &sum)));
    let inner = r.poly_add(&r.poly_mul(&sum, &r.poly_add(&pr, &r.poly(vec![a]))),
        &r.poly(vec![r.mul(2, b)]));
    let b1 = r.poly_neg(&r.poly_mul(&r.poly(vec![2]), &inner));
    let delta = r.poly_add(&up, &r.poly_neg(&w));
    let a2 = r.poly_mul(&delta, &delta);
    vec![c, b1, a2]
}

fn eval_poly(poly: &[i128], x: i128, r: Ring) -> i128 {
    poly.iter().rev().fold(0, |v, &c| r.add(r.mul(v, x), c))
}

// P_level consumes exactly u[0..level+2]; all later entries are unused.
fn canonical_poly(level: usize, a: i128, b: i128, u: &[i128], r: Ring) -> Poly {
    assert!(u.len() >= level + 2);
    let mut p = s3_coeffs(a, b, u[0], u[1], r);
    for j in 1..=level {
        let d = 1usize << j;
        p = resultant_poly(d, 2, &constants(&p, r), &q_w(&s3_tensor(a, b, u[j + 1], r), r), r);
    }
    p
}

fn s4_formula(a: i128, b: i128, xs: &[i128], r: Ring) -> i128 {
    let mut f = s3_coeffs(a, b, xs[0], xs[1], r); f.resize(3, 0);
    let mut g = s3_coeffs(a, b, xs[2], xs[3], r); g.resize(3, 0);
    let cross = |x: i128, y: i128, z: i128, w: i128| r.add(r.mul(x, y), r.neg(r.mul(z, w)));
    r.add(r.pow(cross(f[2], g[0], f[0], g[2]), 2),
        r.neg(r.mul(cross(f[2], g[1], f[1], g[2]), cross(f[1], g[0], f[0], g[1]))))
}

fn main() {
    let rings: Vec<Ring> = [0, 1, 2, 4, 6, 7, 8, 9, 12, 17]
        .into_iter().map(|modulus| Ring { modulus }).collect();
    let z = Ring { modulus: 0 };
    let mut state = 20261203u64;
    let mut tensor_checks = 0;
    let mut basechange_checks = 0;
    let mut tail_checks = 0;
    let mut native_checks = 0;
    let mut degree_checks = 0;
    let mut s4_checks = 0;
    let mut csv = String::from("family,ring,n,trial,canonical,reference,status\n");

    for &r in &rings {
        for a in [-1, 0, 1] {
            for b in [-1, 0, 1] {
                for u in [-1, 0, 1] {
                    assert_eq!(q_w(&s3_tensor(a, b, u, r), r), literal_s3_in_z(a, b, u, r));
                    tensor_checks += 1;
                }
            }
        }
    }

    for n in 3..=5 {
        for trial in 0..12 {
            let mut a = coeff(&mut state, 3) - 1;
            let mut b = coeff(&mut state, 3) - 1;
            let mut xs: Vec<i128> = (0..n).map(|_| coeff(&mut state, 3) - 1).collect();
            match trial % 6 {
                1 => xs[1] = xs[0],
                2 => xs.fill(0),
                3 => { a = 0; b = 0; }
                4 => xs[n - 1] = xs[n - 2],
                5 => { xs[0] = 0; xs[1] = 0; a = 0; b = -1; }
                _ => {}
            }
            let integer_poly = canonical_poly(n - 3, a, b, &xs, z);
            for &r in &rings {
                let poly = canonical_poly(n - 3, a, b, &xs, r);
                assert_eq!(poly, r.poly(integer_poly.clone()), "base change n={} trial={} ring={}", n, trial, r.label());
                let value = eval_poly(&poly, xs[n - 1], r);
                let expected = r.norm(eval_poly(&integer_poly, xs[n - 1], z));
                assert_eq!(value, expected);
                assert!(poly.len() - 1 <= 1usize << (n - 2));
                degree_checks += 1;
                basechange_checks += 1;
                let mut tail = xs.clone();
                tail[n - 1] = r.add(tail[n - 1], 5);
                tail.extend([7, 11, 13]);
                assert_eq!(canonical_poly(n - 3, a, b, &tail, r), poly);
                tail_checks += 1;
                if n == 4 {
                    assert_eq!(value, s4_formula(a, b, &xs, r));
                    s4_checks += 1;
                }
                csv.push_str(&format!("basechange,{},{},{},{},{},passed\n", r.label(), n, trial, value, expected));
            }
        }
    }

    for prime in [17u64, 257, 65537] {
        let r = Ring { modulus: prime as i128 };
        for n in 3..=6 {
            for trial in 0..24 {
                let mut a = coeff(&mut state, prime);
                let mut b = coeff(&mut state, prime);
                let mut xs: Vec<i128> = (0..n).map(|_| coeff(&mut state, prime)).collect();
                match trial % 8 {
                    1 => xs[1] = xs[0],
                    2 => xs.fill(0),
                    3 => { a = 0; b = 0; }
                    4 => xs[n - 1] = xs[n - 2],
                    5 => { xs[0] = 0; xs[1] = 0; a = 0; b = prime as i128 - 1; }
                    6 => xs.fill(1),
                    _ => {}
                }
                assert!((1usize << (n - 3)) < prime as usize);
                let poly = canonical_poly(n - 3, a, b, &xs, r);
                assert!(poly.len() - 1 <= 1usize << (n - 2));
                degree_checks += 1;
                let value = eval_poly(&poly, xs[n - 1], r);
                let native_xs: Vec<u64> = xs.iter().map(|&x| x as u64).collect();
                let expected = native::eval(prime, a as u64, b as u64, &native_xs) as i128;
                assert_eq!(value, expected, "native correspondence p={} n={} trial={}", prime, n, trial);
                native_checks += 1;
                if n == 4 {
                    assert_eq!(value, s4_formula(a, b, &xs, r));
                    s4_checks += 1;
                }
                csv.push_str(&format!("native,{},{},{},{},{},passed\n", r.label(), n, trial, value, expected));
            }
        }
    }

    // Mutation 1: dropping the -2a part of Q[1][1].
    let good_tensor = s3_tensor(1, 0, 2, z);
    let mut bad_tensor = good_tensor; bad_tensor[1][1] = -8;
    let tensor_value = |q: &QCoeffs| q_w(q, z).iter().map(|row| eval_poly(row, 1, z)).sum::<i128>();
    assert_eq!((tensor_value(&good_tensor), tensor_value(&bad_tensor)), (-16, -14));

    // Mutation 2: append u1 instead of u2 in the first successor.
    let base = s3_coeffs(0, -1, 0, 1, z);
    let correct = canonical_poly(1, 0, -1, &[0, 1, 2], z);
    let wrong_prefix = resultant_poly(2, 2, &constants(&base, z), &q_w(&s3_tensor(0, -1, 1, z), z), z);
    assert_eq!((eval_poly(&correct, 3, z), eval_poly(&wrong_prefix, 3, z)), (29584, 6561));
    assert_eq!(resultant_scalar(2, 2, &base, &s3_coeffs(0, -1, 2, 3, z), z), 29584);

    // Mutation 3: raw m=3 must use j=m-2=1, not j=m-1=2.
    let wrong_raw_level = canonical_poly(2, 0, -1, &[0, 1, 2, 0], z);
    assert_eq!(eval_poly(&wrong_raw_level, 3, z), 7573504);
    assert_ne!(eval_poly(&correct, 3, z), eval_poly(&wrong_raw_level, 3, z));

    // Mutation 4: stripping the degree-one S3(0,0,z)=4z loses padding.
    let dropped = s3_coeffs(0, -1, 0, 0, z);
    let padded = canonical_poly(1, 0, -1, &[0, 0, 1], z);
    let stripped = resultant_poly(dropped.len() - 1, 2, &constants(&dropped, z),
        &q_w(&s3_tensor(0, -1, 1, z), z), z);
    assert_eq!((eval_poly(&padded, 3, z), eval_poly(&stripped, 3, z)), (1600, 400));

    // Existing main's numerical parameter guards accept m=5,k=1,p=7,
    // but native n=6 asks for nodes 0..8; their Vandermonde matrix is singular.
    let (m, k, p) = (5usize, 1usize, 7u64);
    assert!(m >= 3 && k >= 1 && p < 1 << 31);
    assert!((p - 1) % (1u64 << k) == 0 && p > 2 * (1u64 << k));
    assert!((1usize << (m - 2)) >= p as usize);
    let hook = std::panic::take_hook();
    std::panic::set_hook(Box::new(|_| {}));
    let invalid = std::panic::catch_unwind(|| native::eval(p, 0, 1, &[0, 1, 2, 3, 4, 5]));
    std::panic::set_hook(hook);
    assert!(invalid.is_err(), "invalid-node control must reject this native interpolation");

    assert_eq!(tensor_checks, 270);
    assert_eq!(basechange_checks, 360);
    assert_eq!(tail_checks, 360);
    assert_eq!(native_checks, 288);
    assert_eq!(degree_checks, 648);
    assert_eq!(s4_checks, 192);
    fs::write("controls.csv", csv).unwrap();
    let summary = format!(concat!(
        "{{\n  \"status\": \"passed\",\n  \"positive_cases\": {},\n",
        "  \"tensor_literal_checks\": {},\n  \"basechange_checks\": {},\n",
        "  \"tail_checks\": {},\n  \"native_correspondence_checks\": {},\n",
        "  \"degree_checks\": {},\n  \"s4_formula_checks\": {},\n",
        "  \"negative_mutations_detected\": 4,\n  \"invalid_interpolation_guard_detected\": true,\n",
        "  \"native_primes\": [17,257,65537],\n  \"native_n\": [3,4,5,6],\n",
        "  \"seed\": 20261203,\n",
        "  \"negative_witnesses\": {{\"tensor\":[-16,-14],\"prefix\":[29584,6561],",
        "\"raw_index\":[29584,7573504],\"padding\":[1600,400]}},\n",
        "  \"scope\": \"Finite source-fidelity controls with d<p only; no universal grouping, native verification, DFT, target existence or growth claim\"\n}}\n"
    ), basechange_checks + native_checks, tensor_checks, basechange_checks, tail_checks,
        native_checks, degree_checks, s4_checks);
    fs::write("controls-summary.json", summary).unwrap();
    println!("PASS: {} base-change cases, {} native comparisons, {} tensor checks, {} tail checks, {} degree checks, {} S4 checks, 4 mutations, 1 invalid-node guard", basechange_checks, native_checks, tensor_checks, tail_checks, degree_checks, s4_checks);
}

