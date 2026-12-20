// Standalone deterministic exact arithmetic overlay; no solver or target dispatch.
// rustc +1.85.1 --edition=2021 --test -O <this file> -o variance-check
use std::cmp::Ordering;
const MANIFEST: &str = include_str!("2026-12-18-jacobian-discriminant-coverage.txt");
const ELL: u64 = 146505763881528721;
const SCALE: u64 = 1000;
const BASE: u64 = 1_000_000_000;

#[derive(Debug, Clone, PartialEq, Eq)]
struct Nat(Vec<u64>);
impl Nat {
    fn one() -> Self { Self(vec![1]) }
    fn mul(&mut self, m: u64) {
        let mut carry = 0u128;
        for x in &mut self.0 {
            let v = *x as u128 * m as u128 + carry;
            *x = (v % BASE as u128) as u64;
            carry = v / BASE as u128;
        }
        while carry != 0 {
            self.0.push((carry % BASE as u128) as u64);
            carry /= BASE as u128;
        }
        while self.0.len() > 1 && self.0.last() == Some(&0) { self.0.pop(); }
    }
    fn times_pow(&mut self, m: u64, e: u64) { for _ in 0..e { self.mul(m); } }
    fn cmp(&self, rhs: &Self) -> Ordering {
        self.0.len().cmp(&rhs.0.len()).then_with(|| self.0.iter().rev().cmp(rhs.0.iter().rev()))
    }
}
// Return floor(sqrt(a/b)) via integer comparison; also prove the two endpoints.
fn floor_sqrt_ratio(a: u128, b: u128) -> u64 {
    assert!(b > 0);
    let mut lo = 0u64;
    let mut hi = 1u64;
    let ok = |v: u64| (v as u128).checked_mul(v as u128).and_then(|z| z.checked_mul(b)).map_or(false, |z| z <= a);
    while ok(hi) { hi = hi.checked_mul(2).expect("sqrt bracket overflow"); }
    while hi-lo > 1 {
        let m = lo+(hi-lo)/2;
        if ok(m) { lo=m; } else { hi=m; }
    }
    assert!(ok(lo) && !ok(lo+1));
    lo
}
// Product upper bound evaluated at LOWER t, since P(t) decreases on 0<=t<S.
// Returns (strict contradiction, t floor, order of upper numerator vs lower numerator).
fn bound(n:u64, s:u64, q:u64, lower:&Nat) -> (bool,u64,Ordering) {
    assert!(n>=2 && s>0);
    if q as u128 >= (s as u128).pow(2) { return (true,0,Ordering::Less); }
    let n_q=n as u128*q as u128;
    let s2=(s as u128).pow(2);
    let t=if n_q<=s2 {0} else {floor_sqrt_ratio((n_q-s2)*(SCALE as u128).pow(2),(n-1) as u128)};
    let a=s*SCALE-t;
    let b=s*SCALE+(n-1)*t;
    let mut upper=Nat::one(); upper.times_pow(a,n-1); upper.mul(b);
    let mut rhs=lower.clone(); rhs.times_pow(n*SCALE,n);
    let cmp=upper.cmp(&rhs);
    (cmp==Ordering::Less,t,cmp)
}
fn row(d:u64,k:u64)->(bool,u64,Ordering) {
    let mut lower=Nat::one(); lower.mul(ELL); lower.times_pow(131,k);
    bound(130,131*d,131*(d*d+2*(k+1)),&lower)
}
#[test]
fn variance_controls() {
    assert_eq!(floor_sqrt_ratio(611901*1_000_000,129),68872); // exact floor verified by endpoint assertion
    assert_eq!(floor_sqrt_ratio(9,1),3);
    assert_eq!(floor_sqrt_ratio(8,1),2);
    let mut twenty=Nat::one(); twenty.mul(20);
    assert_eq!(bound(3,9,33,&twenty),(false,3000,Ordering::Equal));
    let mut twentyone=Nat::one(); twentyone.mul(21);
    assert_eq!(bound(3,9,33,&twentyone),(true,3000,Ordering::Less));
    let mut sixteen=Nat::one(); sixteen.mul(16);
    assert!(!bound(3,9,33,&sixteen).0);
    assert!(!bound(3,9,27,&twentyone).0); // AM-GM fallback, no false exclusion
    assert!(bound(3,9,81,&Nat::one()).0); // strict positivity impossible
    assert!(row(3,17).0);
    assert!(!row(3,1).0);
}
#[test]
fn variance_coverage() {
    let mut all=0usize; let mut retained=0usize; let mut excluded=0usize;
    let mut prior=0usize;
    for line in MANIFEST.lines().filter(|l| l.as_bytes().first().map_or(false,|x| x.is_ascii_digit())) {
        let f:Vec<_>=line.split_whitespace().collect(); assert_eq!(f.len(),5);
        let d:u64=f[0].parse().unwrap(); let k:u64=f[1].parse().unwrap();
        assert_eq!((d,k),(3+(all/65) as u64,1+2*(all%65) as u64)); all+=1;
        if f[4]=="-" {prior+=1; continue;}
        retained+=1;
        assert!(matches!(f[4],"1"|"1,5")); // actual frozen trace survivors; bound is independent of r
        let (cut,t,cmp)=row(d,k);
        if cut {excluded+=1;}
        println!("variance-row d={d} k={k} t_floor_milli={t} cmp={cmp:?} disposition={}",if cut {"conditional-exclusion"} else {"unresolved"});
    }
    assert_eq!((all,prior,retained),(585,415,170));
    assert!(excluded>=1);
    println!("variance-summary all={all} prior={prior} overlay_excluded={excluded} total_conditional={} unresolved={} solver_certified=0",prior+excluded,retained-excluded);
}
