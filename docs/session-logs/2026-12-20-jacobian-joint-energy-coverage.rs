// Separate joint energy overlay; original manifest and checkers unchanged.
// Deterministic, exact, no solver; row-sum MOD 8 relaxation, not full row-sum DP.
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

mod previous {
    include!("2026-12-20-jacobian-newton-energy-coverage.rs");
    pub fn cut(d:u64,k:u64,e:u64)->bool {
        let mut lower=Nat::one(); lower.mul(ELL); lower.times_pow(131,k);
        let q4=917*e;
        packed(65,131*d,q4,q4.min(28*e*e),&lower).0
    }
}
const M:usize=8;
fn occupancy(d:usize,n:usize)->Vec<[i32;M]> {
    let maxb=4*d/7;
    let cap=n*maxb*maxb;
    let mut opts=vec![[-1i32;M];maxb*maxb+1];
    for b in 0..=maxb {
        for c in -(d as i32)..=d as i32 {
            if c.rem_euclid(2)!=b as i32%2 || c.unsigned_abs() as usize+7*b>4*d {continue;}
            let r=c.rem_euclid(M as i32) as usize;
            opts[b*b][r]=opts[b*b][r].max(c*c);
        }
    }
    let mut transitions=Vec::new();
    for (b2,rr) in opts.iter().enumerate(){for (r,&c2) in rr.iter().enumerate(){if c2>=0{transitions.push((b2,r,c2));}}}
    let mut dp=vec![[-1;M];cap+1];dp[0][0]=0;
    for i in 0..n {
        let mut next=vec![[-1;M];cap+1];
        for e in 0..=i*maxb*maxb {
            for r in 0..M {
                let a=dp[e][r];if a<0{continue;}
                for &(b2,s,c2) in &transitions{
                    let dest=&mut next[e+b2][(r+s)%M];*dest=(*dest).max(a+c2);
                }
            }
        }
        dp=next;
    }
    dp
}
fn lower(k:u64)->Nat {let mut n=Nat::one();n.mul(ELL);n.times_pow(131,k);n}
fn d_min(k:u64)->u64 {
    let mut rhs=lower(k);rhs.times_pow(65,65);
    let ok=|d:u64|{let mut lhs=Nat::one();lhs.times_pow(131*d,65);lhs.cmp(&rhs)!=Ordering::Less};
    let(mut lo,mut hi)=(0,1);while !ok(hi){hi*=2;}
    while hi-lo>1{let mid=lo+(hi-lo)/2;if ok(mid){hi=mid;}else{lo=mid;}}
    assert!(ok(hi)&&!ok(hi-1));hi
}
// For n positive values with sum S and squared sum >=q: upper product
// is ((S-t)/n)^(n-1)*(S+(n-1)t)/n. Enclose t downwards.
// Compare power=1 (lambda) or power=2 (twice a) with optional rational factor.
fn variance_cut(n:u64,s:u64,q:u64,power:u64,num:u64,den:u64,lower:&Nat)->bool{
    assert!(den>0 && num<=den && n>=2 && s>0);
    if q as u128 >= (s as u128).pow(2) || num==0{return true;}
    let s2=(s as u128).pow(2);let nq=n as u128*q as u128;
    let t=if nq<=s2{0}else{floor_sqrt_ratio((nq-s2)*(SCALE as u128).pow(2),(n-1) as u128)};
    let a=s*SCALE-t;let b=s*SCALE+(n-1)*t;
    let mut lhs=Nat::one();lhs.times_pow(a,(n-1)*power);lhs.times_pow(b,power);lhs.mul(num);
    let mut rhs=lower.clone();rhs.times_pow(n*SCALE,n*power);rhs.mul(den);
    if power==2 {rhs.times_pow(2,2*n);} // x=2a, N <= product(x)^2/4^n
    lhs.cmp(&rhs)==Ordering::Less
}
fn prior_cut(d:u64,k:u64)->bool{
    matches!((d,k),(3,9|11|13|15|17)|(4,21|23)|(5,29)|(6,35)|(7,39)|(8,43))
}
fn row(d:u64,k:u64,dp:&[[i32;M]],dm:u64)->(u64,u64,u64,u64,u64,u64) {
    let mut e=k+u64::from(k%2!=d%2);let target=(- (d as i32)).rem_euclid(M as i32) as usize;
    let l=lower(k);let s=131*d;
    let(mut occupancy_cut,mut variance,mut pair,mut packing,mut survive,mut tail)=(0,0,0,0,0,0);
    // Every E_B is at most 65 floor(4d/7)^2. For each parity-compatible
    // value, first apply the exact occupancy and integral D gates.
    while (e as usize)<dp.len() {
        let max_a=dp[e as usize][target];
        let amin=(d as i64).max(k as i64+1-d as i64).max(2*k as i64-e as i64);
        let from_d=7*e as i64-2*(d*d) as i64+4*dm as i64;
        let mut floor=amin.max(from_d);
        // E_A == E_B (mod 4), so round upwards in that residue.
        floor+=(e as i64-floor).rem_euclid(4);
        if (max_a as i64)<floor{occupancy_cut+=1;e+=2;continue;}
        let dl=(2*(d*d) as i64+floor-7*e as i64)/4;
        assert!(dl>=dm as i64);
        // Baseline D_min variance test is monotone in E and covers the tail.
        if variance_cut(130,s,131*(7*e+2*dm),1,1,1,&l){
            tail=1;break;
        }
        if variance_cut(130,s,131*(7*e+2*dl as u64),1,1,1,&l){
            variance+=1;e+=2;continue;
        }
        let amax2=2*d*d+max_a as u64;
        let num=amax2-7*e;assert!(num>0);
        // product(1-b_i^2/a_i^2) <= 1-Q_b/Q_a <= 1-7E/(2d^2+max E_A).
        if variance_cut(65,s,131*(2*d*d+floor as u64),2,num,amax2,&l){
            pair+=1;e+=2;continue;
        }
        if previous::cut(d,k,e) {
            if e>=33{tail=2;break;}
            packing+=1;e+=2;continue;
        }
        survive+=1;e+=2;
    }
    (occupancy_cut,variance,pair,packing,survive,tail)
}
#[test]
fn joint_controls(){
    let one=occupancy(3,1);assert_eq!(one[1][1],1);assert_eq!(one[1][3],9);assert_eq!(one[1][0],-1);
    let two=occupancy(3,2);assert_eq!(two[0][4],8);assert_eq!(two[2][0],18);assert_eq!(two[1][0],-1);
    assert_eq!(d_min(7),2);
    let mut twenty=Nat::one();twenty.mul(20);
    assert!(!variance_cut(3,9,33,1,1,1,&twenty));
    let mut twentyone=Nat::one();twentyone.mul(21);
    assert!(variance_cut(3,9,33,1,1,1,&twentyone));
    // n=2, x=(4,4), a=(2,2), product a^2=16. Apply factor 1/2.
    let mut eight=Nat::one();eight.mul(8);
    assert!(!variance_cut(2,8,32,2,1,2,&eight));
    let mut nine=Nat::one();nine.mul(9);
    assert!(variance_cut(2,8,32,2,1,2,&nine));
}
#[test]
fn joint_coverage(){
    let dps:Vec<_>=(3..=11).map(|d|occupancy(d,65)).collect();
    let ds:Vec<_>=(1..=129).step_by(2).map(d_min).collect();
    let(mut all,mut old,mut retained,mut newcuts)=(0usize,0usize,0usize,0usize);
    for line in MANIFEST.lines().filter(|l|l.as_bytes().first().map_or(false,|x|x.is_ascii_digit())){
        let f:Vec<_>=line.split_whitespace().collect();assert_eq!(f.len(),5);
        let d:u64=f[0].parse().unwrap();let k:u64=f[1].parse().unwrap();
        assert_eq!((d,k),(3+(all/65) as u64,1+2*(all%65) as u64));all+=1;
        if f[4]=="-"||prior_cut(d,k){old+=1;continue;}
        assert!(matches!(f[4],"1"|"1,5"));retained+=1;
        let dm=ds[(k/2) as usize];
        let(o,v,p,b,s,t)=row(d,k,&dps[(d-3) as usize],dm);
        if s==0{newcuts+=1;}
        println!("joint-row d={d} k={k} D_min={dm} occupancy_cut={o} variance_cut={v} pair_cut={p} packing_cut={b} survivors={s} tail={t} disposition={}",if s==0{"conditional-exclusion"}else{"unresolved"});
    }
    assert_eq!((all,old,retained),(585,426,159));
    println!("joint-summary all={all} prior={old} retained={retained} additional={newcuts} total_conditional={} unresolved={} solver_certified=0",old+newcuts,retained-newcuts);
}
