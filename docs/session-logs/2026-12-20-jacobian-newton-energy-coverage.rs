// Newton-floor packed-pair overlay; frozen manifest and original checker unchanged; no RNG or external solver.
use std::cmp::Ordering;
const MANIFEST: &str = include_str!("2026-12-18-jacobian-discriminant-coverage.txt");
const ELL: u64 = 146505763881528721;
const SCALE: u64 = 1_000_000;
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

// Exact floor square root, bounded by the u128 arithmetic domain.
fn floor_sqrt(x:u128)->u64 {
    let mut lo=0u64; let mut hi=1u64;
    while (hi as u128).pow(2)<=x {hi=hi.checked_mul(2).expect("sqrt bound");}
    while hi-lo>1 {let m=lo+(hi-lo)/2;if (m as u128).pow(2)<=x {lo=m;}else{hi=m;}}
    assert!((lo as u128).pow(2)<=x && ((lo+1) as u128).pow(2)>x);
    lo
}
fn ceil_sqrt(x:u128)->u64 {let s=floor_sqrt(x);s+u64::from((s as u128).pow(2)!=x)}
// q4=4*Q, cap4=4*U; twice_a=2*A.
// Infeasible-positive pack or strict norm contradiction only. Equality is retained.
fn packed(n:u64,twice_a:u64,q4:u64,cap4:u64,lower:&Nat)->(bool,u64,Ordering) {
    assert!(n>0 && twice_a>0 && cap4>0 && q4<=n*cap4);
    let mut active=vec![cap4;q4.div_euclid(cap4) as usize];
    if q4%cap4!=0 {active.push(q4%cap4);}
    let r=active.len() as u64; assert!(r<=n);
    assert_eq!(active.iter().sum::<u64>(),q4);
    let rad=|c:u64,u:u64| (c as u128).pow(2)+u as u128*(SCALE as u128).pow(2);
    let sum_lo=|c:u64| (2*n-r)*c+active.iter().map(|&u|floor_sqrt(rad(c,u))).sum::<u64>();
    let target=twice_a*SCALE;
    if sum_lo(0)>=target {return (true,0,Ordering::Less);}
    let mut lo=0u64;
    let mut hi=(target+2*n-1)/(2*n); // a_i(c)>=c, including floor enclosure
    assert!(sum_lo(hi)>=target);
    while hi-lo>1 {let m=lo+(hi-lo)/2;if sum_lo(m)>=target {hi=m;}else{lo=m;}}
    assert!(sum_lo(lo)<target && sum_lo(hi)>=target);
    // c* <= hi/SCALE, a_i(c*) <= (hi+ceil_sqrt(rad(hi,u)))/(2*SCALE).
    // Product at optimum = c^(2n-r) * product a_i. Clear denominators.
    let mut lhs=Nat::one();lhs.times_pow(hi,2*n-r);
    for &u in &active {lhs.mul(hi+ceil_sqrt(rad(hi,u)));}
    let mut rhs=lower.clone();rhs.times_pow(SCALE,2*n);rhs.times_pow(2,r);
    let cmp=lhs.cmp(&rhs);(cmp==Ordering::Less,hi,cmp)
}
fn energy_floor(d:u64,k:u64)->u64 { k+u64::from(k%2!=d%2) }
fn row(d:u64,k:u64)->(bool,u64,u64) {
    assert!((3..=11).contains(&d)&&k%2==1);
    let mut e=energy_floor(d,k); assert!(e>=k && e%2==d%2);
    let mut lower=Nat::one();lower.mul(ELL);lower.times_pow(131,k);
    let mut tested=0;let mut survivors=0;
    loop {
        let q4=917*e;
        let cap4=q4.min(28*e*e);
        let (cut,c,cmp)=packed(65,131*d,q4,cap4,&lower);
        let tail=e>=33;
        println!("energy-case d={d} k={k} E={e} tail={tail} q4={q4} cap4={cap4} c_upper_micro={c} cmp={cmp:?} cut={cut}");
        tested+=1;if !cut {survivors+=1;}
        if tail {break;}e+=2;
    }
    (survivors==0,tested,survivors)
}
fn nat(n:u64)->Nat {let mut x=Nat::one();x.mul(n);x}
#[test]
fn paired_controls() {
    assert_eq!(floor_sqrt(0),0);assert_eq!(floor_sqrt(8),2);assert_eq!(ceil_sqrt(8),3);
    assert_eq!(ceil_sqrt(9),3);
    assert_eq!(packed(2,14,60,60,&nat(40)),(false,2*SCALE,Ordering::Equal));
    assert!(packed(2,14,60,60,&nat(41)).0);
    assert!(!packed(2,14,60,60,&nat(39)).0);
    assert!(packed(2,14,60,30,&nat(23)).0); // capped spread versus pack
    assert!(!packed(2,14,60,60,&nat(23)).0);
    assert!(packed(2,14,196,196,&nat(1)).0); // strict positivity impossible at equality
    assert_eq!(packed(2,8,0,1,&nat(16)),(false,2*SCALE,Ordering::Equal));
    assert!(packed(2,8,0,1,&nat(17)).0);
    assert_eq!(energy_floor(3,9),9); assert_eq!(energy_floor(4,9),10);
    assert_eq!(energy_floor(5,35),35); assert_eq!(energy_floor(6,35),36);
    assert!(row(3,9).0);
    assert!(row(3,15).0);
    assert!(!row(3,1).0);
}
#[test]
fn paired_coverage() {
    let(mut all,mut prior,mut retained,mut cuts,mut overlap,mut new_cuts,mut cases)=(0usize,0usize,0usize,0usize,0usize,0usize,0u64);
    for line in MANIFEST.lines().filter(|l|l.as_bytes().first().map_or(false,|x|x.is_ascii_digit())) {
        let f:Vec<_>=line.split_whitespace().collect();assert_eq!(f.len(),5);
        let d:u64=f[0].parse().unwrap();let k:u64=f[1].parse().unwrap();
        assert_eq!((d,k),(3+(all/65) as u64,1+2*(all%65) as u64));all+=1;
        if f[4]=="-" {prior+=1;continue;}retained+=1;assert!(matches!(f[4],"1"|"1,5"));
        let(cut,tested,survivors)=row(d,k);cases+=tested;
        let already=matches!((d,k),(3,9|11|13|15|17)|(4,21|23)|(5,29)|(6,35));
        if already { assert!(cut,"prior conditional cut not reproduced: {d},{k}"); }
        if cut {cuts+=1;if already {overlap+=1;}else{new_cuts+=1;}}
        println!("paired-row d={d} k={k} cases={tested} surviving_cases={survivors} paired_cut={cut} prior_overlay={already} disposition={}",if cut||already {"conditional-exclusion"}else{"unresolved"});
    }
    assert_eq!((all,prior,retained),(585,415,170));assert_eq!(overlap,9);
    println!("paired-summary all={all} prior={prior} retained={retained} energy_cases={cases} paired_cuts={cuts} overlap={overlap} additional={new_cuts} total_conditional={} unresolved={} solver_certified=0",prior+9+new_cuts,retained-9-new_cuts);
}
