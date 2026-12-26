//! Finite Cech control replay, not a target ppav section evaluator.
//! Parent: 51526ee97686a26e21d1a135eaae844c5c49cfe9.
//! rustc +1.85.1 --edition=2021 --test this_file.rs -o replay
//! Deterministic exhaustive small controls, no RNG.
use std::collections::BTreeSet;
type Term = (i32, bool); // x exponent, y exponent (0 or 1)
type Laurent = BTreeSet<Term>;
fn toggle(p: &mut Laurent, t: Term) {
    if !p.insert(t) { p.remove(&t); }
}
fn mon(t: Term) -> Laurent { [t].into_iter().collect() }
fn add(a: &Laurent, b: &Laurent) -> Laurent {
    a.symmetric_difference(b).copied().collect()
}
fn mul(g: i32, a: &Laurent, b: &Laurent) -> Laurent {
    let mut out = Laurent::new();
    for &(i,y) in a { for &(j,z) in b {
        if y && z { // y^2 = y + x^(2g+1)
            toggle(&mut out,(i+j,true));
            toggle(&mut out,(i+j+2*g+1,false));
        } else { toggle(&mut out,(i+j,y||z)); }
    }}
    out
}
// V allows poles <=2 at infinity R, P,Q absent; kill precisely its monomials.
fn project(g: i32, a: &Laurent) -> Laurent {
    a.iter().copied().filter(|&(i,y)| if y { i > -g } else { i > 1 }).collect()
}
// H1 basis: y/x,...,y/x^(g-1) for fixed, remove y/x for nonfixed.
fn is_low(g: i32, nonfixed: bool, (i,y): Term) -> bool {
    y && i > -g && i <= if nonfixed {-2} else {-1}
}
fn low(g: i32, nf: bool, a: &Laurent) -> Laurent {
    a.iter().copied().filter(|&t|is_low(g,nf,t)).collect()
}
// Lift every projected high monomial to an actual U section.
// In nonfixed control y/x lifts as (y+1)/x, NOT y/x (pole at Q).
fn lift_high(g:i32,nf:bool,a:&Laurent)->Laurent {
    let mut out=Laurent::new();
    for &t in a {
        if is_low(g,nf,t) { continue; }
        assert!(if t.1 {t.0>=0 || (nf&&t.0 == -1)} else {t.0>=2});
        toggle(&mut out,t);
        if nf && t==(-1,true) {toggle(&mut out,(-1,false));}
    }
    assert_eq!(project(g,&out), add(a,&low(g,nf,a)));
    out
}
// F2[s]/s^3, bits coefficients.
fn rmul(a:u8,b:u8)->u8 {
    let mut out=0;
    for i in 0..3 { if (a>>i)&1!=0 {out ^= b<<i;} }
    out&7
}
fn det(m:[[u8;2];2])->u8 {rmul(m[0][0],m[1][1])^rmul(m[0][1],m[1][0])}
fn direction(g:i32,nf:bool,v:u32)->u8 {
    assert!((g==3&&!nf)||(g==4&&nf));
    let f:Laurent=(1..=g).filter(|&i|(v>>(i-1))&1!=0).map(|i|(-i,true)).collect();
    let mut m=[[0u8;2];2];
    let first=if nf {-2} else {-1};
    for j in 0..2 {
        let u0=mon((j as i32,false));
        assert!(project(g,&u0).is_empty());
        let p1=project(g,&mul(g,&f,&u0));
        let u1=lift_high(g,nf,&p1);
        let p2=project(g,&mul(g,&f,&u1));
        let u2=lift_high(g,nf,&p2);
        // Direct substitution of u0+s*u1+s^2*u2 into (1+s*f)u.
        let c1=project(g,&add(&u1,&mul(g,&f,&u0)));
        let c2=project(g,&add(&u2,&mul(g,&f,&u1)));
        assert_eq!(c1,low(g,nf,&p1)); assert_eq!(c2,low(g,nf,&p2));
        for i in 0..2 {
            let t=(first-i as i32,true);
            m[i][j]=2*u8::from(c1.contains(&t))+4*u8::from(c2.contains(&t));
        }
    }
    det(m)
}
fn bit(v:u32,i:usize)->u8 { ((v>>i)&1) as u8 }
fn reconstruct(n:usize,eval:impl Fn(u32)->u8)->Vec<u8>{
    assert_eq!(eval(0),0);
    let mut out=Vec::new();
    for i in 0..n { let x=eval(1<<i); assert_eq!(x&3,0); out.push((x>>2)&1); }
    for i in 0..n {for j in i+1..n {
        let x=eval((1<<i)|(1<<j)); assert_eq!(x&3,0);
        out.push(((x>>2)&1)^out[i]^out[j]);
    }}
    out
}
fn quad(n:usize,c:&[u8],v:u32)->u8 {
    let mut out=0; let mut k=n;
    for i in 0..n {out^=c[i]&bit(v,i);}
    for i in 0..n {for j in i+1..n {out^=c[k]&bit(v,i)&bit(v,j); k+=1;}}
    out
}
fn invariants(n:usize,c:&[u8])->(usize,bool,usize) {
    // Exhaustive only on tiny frozen controls (n<=4).
    assert!(n<=4);
    let rad:Vec<_>=(0..1u32<<n).filter(|&v|
        (0..n).all(|i|quad(n,c,v^(1<<i))^quad(n,c,v)^quad(n,c,1<<i)==0)
    ).collect();
    assert!(rad.len().is_power_of_two());
    (n-rad.len().trailing_zeros() as usize,
     rad.iter().any(|&v|quad(n,c,v)!=0),
     (0..1u32<<n).filter(|&v|quad(n,c,v)==0).count())
}
fn check(n:usize,eval:impl Fn(u32)->u8+Copy,expected:impl Fn(u32)->u8,inv:(usize,bool,usize)) {
    let c=reconstruct(n,eval);
    for v in 0..1u32<<n {
        assert_eq!(eval(v),expected(v)<<2);
        assert_eq!(quad(n,&c,v),expected(v));
    }
    assert_eq!(invariants(n,&c),inv);
    // Invertible elementary chart transformation v0 <- v0+v1;
    // multiply local generator by unit 1+s. Exact double jet unchanged by unit.
    let gauged=|v:u32|rmul(3,eval(v^(((v>>1)&1)<<0)));
    let cg=reconstruct(n,gauged);
    for v in 0..1u32<<n {assert_eq!(quad(n,&cg,v)<<2,gauged(v));}
    assert_eq!(invariants(n,&cg),inv);
}
#[test] fn fixed_picard() {
    check(3,|v|direction(3,false,v),|v|(bit(v,0)&bit(v,2))^bit(v,1),(2,true,4));
}
#[test] fn nonfixed_picard() {
    check(4,|v|direction(4,true,v),|v|(bit(v,1)&bit(v,3))^bit(v,2),(2,true,8));
    let p=mon((-1,true));
    assert_eq!(lift_high(4,true,&p),[(-1,true),(-1,false)].into_iter().collect());
}
#[test] fn product_and_square_loss() {
    check(2,|v|rmul(2*bit(v,0),2*bit(v,1)),|v|bit(v,0)&bit(v,1),(2,false,3));
    // Dropping pure squares leaves same polar rank, wrong radical restriction.
    let c=reconstruct(3,|v|direction(3,false,v));
    let mut dropped=c.clone(); dropped[..3].fill(0);
    assert_eq!(invariants(3,&dropped),(2,false,6));
    assert_ne!(quad(3,&c,2),quad(3,&dropped,2));
}
