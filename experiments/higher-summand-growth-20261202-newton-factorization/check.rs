//! Exact deterministic controls, not a replacement for the general Lean proof.
//! Compile with overflow checks enabled. No external crates or random inputs.
use std::fmt::Write as _;

type Poly = Vec<i128>;
type Matrix = Vec<Vec<i128>>;

fn coeff(p: &[i128], i: usize) -> i128 { p.get(i).copied().unwrap_or(0) }
fn mul(p: &[i128], q: &[i128]) -> Poly {
    let mut r = vec![0; p.len() + q.len() - 1];
    for (i, x) in p.iter().enumerate() {
        for (j, y) in q.iter().enumerate() { r[i+j] += x*y; }
    }
    r
}
fn prefix(alpha: &[i128], start: usize, count: usize) -> Poly {
    (start..start+count).fold(vec![1], |p, j| mul(&p, &[-alpha[j], 1]))
}
fn eval(p: &[i128], x: i128) -> i128 { p.iter().rev().fold(0, |y, c| y*x+c) }
fn zero(n: usize) -> Matrix { vec![vec![0; n]; n] }
fn mmul(a: &Matrix, b: &Matrix) -> Matrix {
    let n = a.len();
    let mut c = zero(n);
    for i in 0..n { for j in 0..n { for k in 0..n { c[i][j] += a[i][k]*b[k][j]; } } }
    c
}
// Bareiss is independent of the Newton-factorization formula under test.
fn det(a: &Matrix) -> i128 {
    let n = a.len();
    if n == 0 { return 1; }
    let mut b = a.clone();
    let (mut sign, mut previous) = (1, 1);
    for k in 0..n-1 {
        if b[k][k] == 0 {
            if let Some(pivot) = (k+1..n).find(|&i| b[i][k] != 0) {
                b.swap(k, pivot); sign = -sign;
            } else { return 0; }
        }
        let pivot = b[k][k];
        for i in k+1..n { for j in k+1..n {
            let numerator = pivot*b[i][j] - b[i][k]*b[k][j];
            assert_eq!(numerator % previous, 0, "Bareiss division not exact");
            b[i][j] = numerator / previous;
        } }
        for row in b.iter_mut().skip(k+1) { row[k] = 0; }
        previous = pivot;
    }
    sign*b[n-1][n-1]
}
fn sylvester(d: usize, e: usize, p: &[i128], q: &[i128]) -> Matrix {
    let n = d+e;
    let mut m = zero(n);
    for (i, row) in m.iter_mut().enumerate() { for (c, value) in row.iter_mut().enumerate() {
        *value = if i<e {
            if i<=c && c<=i+d { coeff(p, d-(c-i)) } else { 0 }
        } else if i-e<=c && c<=i { coeff(q, e-(c-(i-e))) } else { 0 };
    } }
    m
}
fn recurrence(alpha: &[i128], k: usize, j: usize, t: usize) -> i128 {
    if t>k { return 0; }
    if k==0 { return if t==0 { 1 } else { 0 }; }
    if t==0 { alpha[j]*recurrence(alpha,k-1,j,0) }
    else { recurrence(alpha,k-1,j+1,t-1)+alpha[j]*recurrence(alpha,k-1,j,t) }
}
// Recover coordinates by monic subtraction, independently of the recurrence.
fn coordinates(mut p: Poly, bases: &[Poly]) -> Vec<i128> {
    assert!(p.len() <= bases.len(), "polynomial exceeds the declared Newton basis");
    p.resize(bases.len(), 0);
    let mut result = vec![0; bases.len()];
    for r in (0..bases.len()).rev() {
        let leading = p[r]; result[r] = leading;
        for (k, c) in bases[r].iter().enumerate() { p[k] -= leading*c; }
    }
    assert!(p.iter().all(|&c| c==0));
    result
}
fn matrices(d: usize, e: usize, a: i128, alpha: &[i128], q: &[i128])
    -> (Matrix, Matrix, Matrix, Matrix) {
    let n = d+e;
    let bases: Vec<_> = (0..n).map(|j| prefix(alpha,0,j)).collect();
    let p: Vec<_> = prefix(alpha,0,d).iter().map(|x| a*x).collect();
    let m = sylvester(d,e,&p,q);
    let (mut t, mut u, mut h) = (zero(n),zero(n),zero(n));
    for i in 0..n {
        for c in 0..n { t[i][c] = coeff(&bases[n-1-i],n-1-c); }
        if i<e {
            let shifted = prefix(alpha,d,e-1-i);
            for c in 0..e { u[i][c] = coeff(&shifted,e-1-c); }
            h[i][i] = a;
        } else {
            for c in e..n { u[i][c] = t[i][c]; }
            let j = n-1-i;
            let independent = coordinates(mul(&bases[j],q),&bases);
            for c in 0..n {
                h[i][c] = independent[n-1-c];
                let weighted = if c<=i && i-c<=e {
                    (0..=e).map(|k| q[k]*recurrence(alpha,k,j,i-c)).sum()
                } else { 0 };
                assert_eq!(h[i][c],weighted,"independent Newton coordinates differ");
            }
        }
    }
    (m,u,h,t)
}
fn reduced(a: &Matrix, modulus: i128) -> Matrix {
    a.iter().map(|row| row.iter().map(|x| x.rem_euclid(modulus)).collect()).collect()
}
fn negative_controls() -> usize {
    let alpha = vec![2,3,4,5]; let q = vec![1,0,0];
    let (m,u,h,t) = matrices(1,2,1,&alpha,&q);
    let mut old_u = u.clone();
    for i in 0..2 { for c in 0..3 { old_u[i][c] = i128::from(i==c); } }
    assert_ne!(mmul(&old_u,&m),mmul(&h,&t),"old U was not rejected");
    let bad_p = vec![-1,1]; // Change P=X-2 to X-1; retain hF's old roots.
    assert_ne!(mmul(&u,&sylvester(1,2,&bad_p,&q)),mmul(&h,&t),"missing hF not rejected");
    let mut bad_h = h.clone(); bad_h[1][1] += 1;
    assert_ne!(mmul(&u,&m),mmul(&bad_h,&t),"corrupted coefficient not rejected");
    3
}
fn main() {
    // Independent determinant sanity cases, including the empty matrix and a swap.
    assert_eq!(det(&vec![]),1);
    assert_eq!(det(&vec![vec![0,1],vec![1,0]]),-1);
    assert_eq!(det(&vec![vec![2,3],vec![5,7]]),-1);
    let mut csv = String::from("d,e,a,roots,q,integer_determinant,expected,integer_match,residue_checks\n");
    let (mut cases,mut residues) = (0,0);
    for d in 0..=4 { for e in 0..=4 { for a in [-2,0,3] { for ap in 0..4 { for qp in 0..5 {
        let alpha: Vec<i128> = (0..10).map(|j| match ap {
            0 => j as i128-2, 1 => 2, 2 => 0, _ => if j%2==0 {-1} else {3}
        }).collect();
        let q: Vec<i128> = (0..=e).map(|k| match qp {
            0 => 0, 1 => i128::from(k==0), 2 => ((3*k+1)%5) as i128-2,
            3 => if k==e {0} else {k as i128-1}, _ => i128::from(k==e)
        }).collect();
        let (m,u,h,t) = matrices(d,e,a,&alpha,&q);
        assert_eq!(mmul(&u,&m),mmul(&h,&t),"UM=HT d={d} e={e}");
        assert_eq!(det(&u),1); assert_eq!(det(&t),1);
        let expected = a.pow(e as u32)*(0..d).map(|j|eval(&q,alpha[j])).product::<i128>();
        let actual = det(&m); assert_eq!(actual,expected,"root product d={d} e={e}");
        for modulus in [1,2,6,7] {
            let (um,mm,hm,tm) = (reduced(&u,modulus),reduced(&m,modulus),reduced(&h,modulus),reduced(&t,modulus));
            assert_eq!(reduced(&mmul(&um,&mm),modulus),reduced(&mmul(&hm,&tm),modulus));
            assert_eq!(det(&mm).rem_euclid(modulus),expected.rem_euclid(modulus));
            residues+=1;
        }
        writeln!(csv,"{d},{e},{a},{ap},{qp},{actual},{expected},true,4").unwrap();
        cases+=1;
    } } } } }
    let negatives = negative_controls();
    std::fs::write("controls.csv",csv).unwrap();
    let summary = format!("{{\n  \"integer_cases\": {cases},\n  \"residue_ring_cases\": {residues},\n  \"moduli\": [1,2,6,7],\n  \"negative_controls_rejected\": {negatives},\n  \"failures\": 0,\n  \"rng\": \"none\",\n  \"universal_proof_claimed_from_controls\": false\n}}\n");
    std::fs::write("controls-summary.json",&summary).unwrap();
    print!("{summary}");
}
