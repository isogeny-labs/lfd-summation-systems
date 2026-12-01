//! Standalone, deterministic controls for the core-cancellation rank lemma.
//! Not a historical proof replayer; not a closedness or lift certificate.
use std::collections::BTreeMap;
type Poly = BTreeMap<u32, u64>;
const K: u32 = 14;
const N: u32 = 1 << K;
const LOW: u32 = N - 1;
const CORE: u32 = 3 | (3 << K);
fn add(out: &mut Poly, m: u32, c: u64, p: u64) {
    let v = (out.get(&m).copied().unwrap_or(0) + c) % p;
    if v == 0 { out.remove(&m); } else { out.insert(m, v); }
}
fn mulmask(a: u32, b: u32) -> u32 {
    (((a & LOW) + (b & LOW)) & LOW) |
    (((((a >> K) & LOW) + ((b >> K) & LOW)) & LOW) << K)
}
fn multiply(a: &Poly, b: &Poly, p: u64) -> Poly {
    let mut out = Poly::new();
    for (&i, &x) in a { for (&j, &y) in b { add(&mut out, mulmask(i,j), x*y%p,p); } }
    out
}
fn degree(a: &Poly) -> u32 { a.keys().map(|x| x.count_ones()).max().unwrap_or(0) }
fn mon(m: u32) -> Poly { [(m,1)].into_iter().collect() }
fn masks() -> Vec<u32> {
    (0..16u32).map(|i| (i&3) | ((i>>2)<<K)).collect()
}
fn choose(n: u64, k: u64) -> u64 { (0..k).fold(1, |v,i| v*(n-i)/(i+1)) }
fn pow(mut a:u64,mut e:u64,p:u64)->u64 { let mut v=1; while e>0 { if e&1==1 {v=v*a%p;} a=a*a%p;e>>=1;} v }
fn input(s:&str,p:u64,a:u64,t:u64,v:u64)->Poly {
    let nums:Vec<u64>=s.split_whitespace().map(|s|s.parse().unwrap()).collect();
    assert_eq!(&nums[..9], &[p,2,14,0,6,1800,500000,150000000,1]);
    assert_eq!(nums[9],9); assert_eq!(nums.len(),28);
    let f:Poly=nums[10..].chunks_exact(2).map(|s|(s[0] as u32,s[1])).collect();
    let neg=|x:u64| (p-x%p)%p;
    let expected:Poly=[(0,a*a%p),(1,neg(2*a*t)),(2,t*t%p),(1<<K,neg(2*a*t)),
      ((1<<K)|1,neg(2*(t*t+a))),((1<<K)|2,neg(2*t)),(2<<K,t*t%p),
      ((2<<K)|1,neg(2*t)),((2<<K)|2,1)].into_iter().collect();
    assert_eq!(f,expected); assert_eq!(f.len(),9); assert_eq!(degree(&f),2);
    assert!(p>2 && (2..).take_while(|d|d*d<=p).all(|d|p%d!=0));
    assert_eq!((p-1)%(2*N as u64),0);
    assert_eq!(v*v%p,t*((t*t+a)%p)%p); assert_ne!(v%p,0);
    assert_eq!(pow(t,(p-1)/2,p),p-1);
    assert_eq!(pow((t*t+a)%p,(p-1)/2,p),p-1);
    f
}
fn control(f:&Poly,p:u64) {
    // For degree-two multipliers, top degree-four projection has exactly
    // one possible monomial CORE. Its coefficient on h0 is 1.
    let h0=1|(1<<K);
    let prod0=multiply(f,&mon(h0),p);
    assert_eq!(prod0.get(&CORE),Some(&1));
    let mut kernel_dim=0;
    for m in masks().into_iter().filter(|m|m.count_ones()==2) {
        let prod=multiply(f,&mon(m),p);
        assert!(prod.keys().all(|q|q.count_ones()<4 || *q==CORE));
        if m==h0 {continue;}
        let c=prod.get(&CORE).copied().unwrap_or(0);
        let mut h=mon(m); add(&mut h,h0,(p-c)%p,p);
        let g=multiply(f,&h,p);
        assert!(!g.is_empty()); assert!(degree(&g)<=3);
        // Each kernel basis row owns its non-h0 coordinate.
        assert_eq!(h.get(&m),Some(&1));
        kernel_dim+=1;
    }
    assert_eq!(kernel_dim,5);
    for m in masks().into_iter().filter(|m|m.count_ones()>=3) {
        let g=multiply(f,&mon(m),p); assert!(!g.is_empty()); assert!(degree(&g)<=4);
    }
    let base:u64=(0..=4).map(|j|choose(28,j)).sum();
    let extra=5*choose(24,3)+4*choose(24,2)+24+choose(24,2);
    assert_eq!((base,extra,base+extra),(24158,11524,35682));
    // Swap trace on the new quotient multiplier spaces: only the full-core
    // weight-four tensor with external degree two contributes trace 12.
    let trace:u64=(0..=2).map(|j|choose(14,j)).sum::<u64>()+12;
    assert_eq!(((base+extra+trace)/2,(base+extra-trace)/2),(17900,17782));
}
#[test] fn frozen_65537(){let p=65537;control(&input(include_str!("depth14-p65537-D6.txt"),p,1,4271,11720),p);}
#[test] fn frozen_163841(){let p=163841;control(&input(include_str!("depth14-p163841-D6.txt"),p,3,73730,28291),p);}
#[test] fn negative_noncancelled_core(){
    let p=65537;let f=input(include_str!("depth14-p65537-D6.txt"),p,1,4271,11720);
    assert_eq!(degree(&multiply(&f,&mon(1|(1<<K)),p)),4);
}
#[test] fn carry_degree_control(){
    for a in masks(){for b in masks(){
        let overlap=(a&b).count_ones();
        assert!(mulmask(a,b).count_ones()<=a.count_ones()+b.count_ones()-overlap);
    }}
    assert_eq!(mulmask(1<<(K-1),1<<(K-1)),0);
}
