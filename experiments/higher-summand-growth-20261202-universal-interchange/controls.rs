//! Independent division-free controls for canonical padded interchange.
//! No field inversion, polynomial roots, interpolation, or degree stripping
//! enters the positive checker. Finite controls are not a universal proof.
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

fn q_w(q: &QCoeffs, r: Ring) -> Vec<Poly> {
    (0..3).map(|i| r.poly((0..3).map(|j| q[i][j]).collect())).collect()
}

fn q_z(q: &QCoeffs, r: Ring) -> Vec<Poly> {
    (0..3).map(|j| r.poly((0..3).map(|i| q[i][j]).collect())).collect()
}

fn q_eval(q: &QCoeffs, x: i128, y: i128, r: Ring) -> i128 {
    let mut out = 0;
    for (i, row) in q.iter().enumerate().take(3) {
        for (j, &c) in row.iter().enumerate().take(3) {
            out = r.add(out, r.mul(c, r.mul(r.pow(x, i), r.pow(y, j))));
        }
    }
    out
}

struct Observation {
    left: i128,
    right: i128,
    left_inner: Poly,
    right_inner: Poly,
}

fn canonical(d: usize, f: &[i128], l: &[i128], q: &QCoeffs, r: Ring) -> Observation {
    let left_inner = resultant_poly(d, 2, &constants(f, r), &q_w(q, r), r);
    // Canonical order is Q first, L second. Both formal degrees are 2.
    let right_inner = resultant_poly(2, 2, &q_z(q, r), &constants(l, r), r);
    assert!(left_inner.len() - 1 <= 2 * d);
    assert!(right_inner.len() - 1 <= 4);
    Observation {
        left: resultant_scalar(2 * d, 2, &left_inner, l, r),
        right: resultant_scalar(d, 4, f, &right_inner, r),
        left_inner,
        right_inner,
    }
}

fn actual_degree(p: &[Poly]) -> usize {
    p.iter().rposition(|c| !zero(c)).unwrap_or(0)
}

// Deliberately wrong for the padded target: used only as a mutation control.
fn stripped(f: &[i128], l: &[i128], q: &QCoeffs, r: Ring) -> (i128, i128) {
    let fp = constants(f, r);
    let lp = constants(l, r);
    let qw = q_w(q, r);
    let qz = q_z(q, r);
    let left_inner = resultant_poly(actual_degree(&fp), actual_degree(&qw), &fp, &qw, r);
    let right_inner = resultant_poly(actual_degree(&qz), actual_degree(&lp), &qz, &lp, r);
    (
        resultant_scalar(left_inner.len() - 1, actual_degree(&lp), &left_inner, l, r),
        resultant_scalar(actual_degree(&fp), right_inner.len() - 1, f, &right_inner, r),
    )
}

fn permutation_determinant(m: &[Vec<i128>], r: Ring) -> i128 {
    fn visit(m: &[Vec<i128>], r: Ring, used: &mut [bool], cols: &mut Vec<usize>, out: &mut i128) {
        let n = m.len();
        if cols.len() == n {
            let mut term = r.norm(1);
            let mut inversions = 0;
            for i in 0..n {
                term = r.mul(term, m[i][cols[i]]);
                for j in i + 1..n { inversions += usize::from(cols[i] > cols[j]); }
            }
            if inversions % 2 == 1 { term = r.neg(term); }
            *out = r.add(*out, term);
            return;
        }
        for col in 0..n {
            if !used[col] {
                used[col] = true;
                cols.push(col);
                visit(m, r, used, cols, out);
                cols.pop();
                used[col] = false;
            }
        }
    }
    let mut out = 0;
    visit(m, r, &mut vec![false; m.len()], &mut Vec::new(), &mut out);
    out
}

fn coefficient(state: &mut u64) -> i128 {
    *state = state.wrapping_mul(6364136223846793005).wrapping_add(1442695040888963407);
    ((*state >> 32) % 5) as i128 - 2
}

fn product_of_repeated_root(a: i128, root: i128, d: usize, r: Ring) -> Poly {
    let mut p = vec![r.norm(a)];
    for _ in 0..d { p = r.poly_mul(&p, &[r.neg(root), r.norm(1)]); }
    p
}

fn main() {
    let rings: Vec<Ring> = [0, 1, 2, 4, 6, 7, 8, 9, 12, 17]
        .into_iter().map(|modulus| Ring { modulus }).collect();
    let mut state = 20261202u64;
    let mut csv = String::from("ring,d,family,index,left,right,status\n");
    let mut cases = 0usize;
    let mut tail_checks = 0usize;
    let mut repeated_product_checks = 0usize;
    let mut determinant_checks = 0usize;
    for &r in &rings[..6] {
        for n in 0..=5 {
            for trial in 0..3 {
                let m: Vec<Vec<i128>> = (0..n).map(|i| (0..n)
                    .map(|j| r.norm(((i * 7 + j * 11 + trial * 3) % 5) as i128 - 2))
                    .collect()).collect();
                let poly_m: Vec<Vec<Poly>> = m.iter().map(|row| constants(row, r)).collect();
                let got = determinant(&poly_m, r);
                assert_eq!(got, vec![permutation_determinant(&m, r)]);
                determinant_checks += 1;
            }
        }
    }
    for &r in &rings {
        for d in 0..=4 {
            for trial in 0..32 {
                let mut f: Vec<i128> = (0..d + 3).map(|_| r.norm(coefficient(&mut state))).collect();
                let mut l: Vec<i128> = (0..5).map(|_| r.norm(coefficient(&mut state))).collect();
                let mut q = [[0; 4]; 4];
                for row in &mut q { for c in row { *c = r.norm(coefficient(&mut state)); } }
                match trial % 8 {
                    1 => f[d] = 0,
                    2 => l[2] = 0,
                    3 => f[..=d].fill(0),
                    4 => l[..3].fill(0),
                    5 => { for row in &mut q[..3] { row[..3].fill(0); } }
                    6 => { for row in &mut q[..3] { row[..3].fill(0); } q[0][0] = r.norm(1); }
                    _ => {}
                }
                let obs = canonical(d, &f, &l, &q, r);
                assert_eq!(obs.left, obs.right, "dense case ring={} d={} trial={}", r.label(), d, trial);
                if d == 0 { assert_eq!(obs.left, r.pow(f[0], 4)); }
                csv.push_str(&format!("{},{},dense,{},{},{},passed\n", r.label(), d, trial, obs.left, obs.right));
                cases += 1;
                if trial % 16 == 0 {
                    f[d + 1] = r.add(f[d + 1], 7);
                    f[d + 2] = r.add(f[d + 2], 9);
                    l[3] = r.add(l[3], 11);
                    l[4] = r.add(l[4], 13);
                    for i in 0..4 { q[3][i] = r.add(q[3][i], 17); q[i][3] = r.add(q[i][3], 19); }
                    let tail = canonical(d, &f, &l, &q, r);
                    assert_eq!((tail.left, tail.right, tail.left_inner, tail.right_inner),
                        (obs.left, obs.right, obs.left_inner, obs.right_inner));
                    tail_checks += 1;
                }
            }
            let mut trial = 0;
            for root in [-1, 0, 1] {
                for a in [-2, 0, 2] {
                    for b in [-1, 0, 3] {
                        for mode in 0..2 {
                            let s = root + mode;
                            let mut f = product_of_repeated_root(a, root, d, r);
                            f.resize(d + 3, 0);
                            f[d + 1] = r.norm(23);
                            let mut l = product_of_repeated_root(b, s, 2, r);
                            l.resize(5, 0);
                            l[3] = r.norm(29);
                            let mut q = [[0; 4]; 4];
                            if mode == 0 { q[1][0] = 1; q[0][1] = -1; }
                            else { q[0][0] = 1; q[1][0] = 1; q[0][1] = 2; q[1][1] = 1; q[2][2] = 1; }
                            q[3][3] = 31;
                            let obs = canonical(d, &f, &l, &q, r);
                            let expected = r.mul(r.pow(a, 4), r.mul(r.pow(b, 2*d), r.pow(q_eval(&q, root, s, r), 2*d)));
                            assert_eq!((obs.left, obs.right), (expected, expected),
                                "repeated case ring={} d={} trial={}", r.label(), d, trial);
                            csv.push_str(&format!("{},{},repeated,{},{},{},passed\n", r.label(), d, trial, obs.left, obs.right));
                            trial += 1;
                            cases += 1;
                            repeated_product_checks += 1;
                        }
                    }
                }
            }
        }
    }
    let z = Ring { modulus: 0 };
    let f = [-2, 2];
    let l = [24, -18, 3];
    let mut q = [[0; 4]; 4]; q[1][0] = 1; q[0][1] = 1;
    let control = canonical(1, &f, &l, &q, z);
    assert_eq!((control.left, control.right), (2160, 2160));
    assert_eq!(stripped(&f, &l, &q, z), (180, 180));
    let wrong_outer = resultant_scalar(1, 2, &control.left_inner, &l, z);
    assert_eq!(wrong_outer, 720);
    assert_ne!(control.left, wrong_outer);
    q[0][0] = 1; q[0][1] = 2;
    let asymmetric = canonical(1, &f, &l, &q, z);
    let mut qt = [[0; 4]; 4];
    for (i, row) in q.iter().enumerate() { for (j, &c) in row.iter().enumerate() { qt[j][i] = c; } }
    let changed_right = canonical(1, &f, &l, &qt, z).right;
    assert_eq!((asymmetric.left, asymmetric.right, changed_right), (8640, 8640, 5040));
    let odd = resultant_scalar(1, 1, &[-1, 1], &[-3, 1], z);
    let odd_swap = resultant_scalar(1, 1, &[-3, 1], &[-1, 1], z);
    assert_eq!((odd, odd_swap), (-2, 2));
    assert_ne!(odd, odd_swap);
    let constant_padded = resultant_scalar(2, 2, &[1], &[1], z);
    let constant_stripped = resultant_scalar(0, 0, &[1], &[1], z);
    assert_eq!((constant_padded, constant_stripped), (0, 1));
    let z4 = Ring { modulus: 4 };
    assert_ne!(z4.norm(2), 0);
    assert_eq!(z4.mul(2, 2), 0);
    let z5 = Ring { modulus: 5 };
    let alias = [0, -1, 0, 0, 0, 1];
    assert!(!zero(&z5.poly(alias.to_vec())));
    for x in 0..5 {
        let v = alias.iter().enumerate().fold(0, |acc, (i, &c)| z5.add(acc, z5.mul(c, z5.pow(x, i))));
        assert_eq!(v, 0);
    }
    assert_eq!(cases, 4300);
    assert_eq!(tail_checks, 100);
    assert_eq!(repeated_product_checks, 2700);
    assert_eq!(determinant_checks, 108);
    fs::write("controls.csv", csv).unwrap();
    let summary = format!(concat!(
        "{{\n  \"status\": \"passed\",\n  \"positive_cases\": {},\n",
        "  \"ring_count\": 10,\n  \"prescribed_degrees\": [0,1,2,3,4],\n",
        "  \"tail_checks\": {},\n  \"repeated_product_checks\": {},\n",
        "  \"independent_determinant_checks\": {},\n  \"negative_controls_detected\": 5,\n",
        "  \"assumption_controls\": 2,\n  \"seed\": 20261202,\n",
        "  \"negative_witnesses\": {{\"fixed\":2160,\"stripped\":180,\"wrong_outer_degree\":720,",
        "\"asymmetric\":8640,\"transposed_right\":5040,\"odd\":-2,\"odd_swap\":2,",
        "\"constant_padded\":0,\"constant_stripped\":1}},\n",
        "  \"scope\": \"Finite exact controls only; no universal proof or source/grouping/growth claim\"\n}}\n"
    ), cases, tail_checks, repeated_product_checks, determinant_checks);
    fs::write("controls-summary.json", &summary).unwrap();
    println!("PASS: {} canonical interchange cases, {} repeated-product checks, {} tail checks, {} determinant checks, 5 negative controls, 2 assumption controls", cases, repeated_product_checks, tail_checks, determinant_checks);
}
