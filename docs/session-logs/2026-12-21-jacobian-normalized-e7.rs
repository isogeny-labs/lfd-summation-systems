//! Conditional odd-support enumeration, (d,k)=(3,7), E_B=7.
//! Standalone std-only Rust 1.85.1; no RNG, no external solver.
//! Two complete algorithms must agree before any count is accepted.
use std::collections::{BTreeMap, BTreeSet};
const P: i32 = 131;
type Cubic = [i32; 3]; // constant, linear, quadratic; leading coefficient 1
fn m(x: i32) -> i32 { x.rem_euclid(P) }
fn pow(mut x: i32, mut n: u32) -> i32 {
    let mut a = 1;
    while n != 0 {
        if n & 1 != 0 { a = m(a*x); }
        x = m(x*x); n >>= 1;
    }
    a
}
fn inv(x: i32) -> i32 { assert_ne!(m(x),0); pow(m(x),129) }
fn eval(c: Cubic, y: i32) -> i32 {
    m(m(m(y+c[2])*y+c[1])*y+c[0])
}
fn squares() -> Vec<(i32,i32)> {
    (1..=65).map(|j| (j,m(j*j))).collect()
}
// R(y_i)=-1/r_i. Lagrange interpolation after subtracting y_i^3.
fn interp(r: [i32;3], y: [i32;3], inverse: &[i32;131]) -> Cubic {
    let mut c = [0;3];
    for i in 0..3 {
        let j = (i+1)%3;
        let k = (i+2)%3;
        let denom = m((y[i]-y[j])*(y[i]-y[k]));
        assert_ne!(denom,0);
        let f = m((-inverse[m(r[i]) as usize]-pow(y[i],3))*inverse[denom as usize]);
        c[0] = m(c[0]+m(f*y[j])*y[k]);
        c[1] = m(c[1]-f*(y[j]+y[k]));
        c[2] = m(c[2]+f);
    }
    c
}
// Direct evaluation of the signed polynomial X R(X^2)+1.
fn roots(c:Cubic) -> Vec<i32> {
    (1..P).filter(|&r| m(r*eval(c,m(r*r))+1)==0).collect()
}
fn hpoly(c:Cubic) -> Vec<i32> {
    let a = [c[0],c[1],c[2],1];
    let mut h = vec![0;8];
    h[0]=P-1;
    for i in 0..4 { for j in 0..4 {
        h[i+j+1]=m(h[i+j+1]+a[i]*a[j]);
    }}
    h
}
// Independent long division by monic H, not a root-count test.
fn divides_square_domain(h:&[i32]) -> bool {
    assert!(h.len()>=2 && h.len()<=66 && h[h.len()-1]==1);
    let d=h.len()-1;
    let mut f=[0;66]; f[0]=P-1; f[65]=1;
    for k in (d..=65).rev() {
        let a=f[k];
        for j in 0..=d { f[k-d+j]=m(f[k-d+j]-a*h[j]); }
    }
    f.iter().all(|&x|x==0)
}
fn check(c:Cubic) -> Vec<i32> {
    let rs=roots(c);
    assert_eq!(rs.len(),7);
    assert_eq!(rs.iter().map(|&r|m(r*r)).collect::<BTreeSet<_>>().len(),7);
    for k in [1,3,5] {
        assert_eq!(m(rs.iter().map(|&r|pow(r,k)).sum()),0);
    }
    assert_eq!(m(rs.iter().map(|&r|pow(r,7)).sum()),P-7);
    assert!(divides_square_domain(&hpoly(c)));
    rs
}
fn triple_arm() -> BTreeMap<Cubic,u32> {
    let sq=squares();
    let mut inverse=[0;131];
    for a in 1..P { inverse[a as usize]=inv(a); }
    let mut hits=BTreeMap::new();
    let mut visited=0u32;
    for i in 0..65 { for j in i+1..65 { for k in j+1..65 {
        let y=[sq[i].1,sq[j].1,sq[k].1];
        for mask in 0..8 {
            let mut r=[sq[i].0,sq[j].0,sq[k].0];
            for t in 0..3 { if (mask>>t)&1 != 0 { r[t]=P-r[t]; } }
            let c=interp(r,y,&inverse);
            for t in 0..3 { assert_eq!(m(r[t]*eval(c,y[t])+1),0); }
            visited+=1;
            // Degree-seven H: seven distinct square roots iff it divides Y^65-1.
            let count=sq.iter().filter(|&&(_,y)| {
                let z=eval(c,y); m(m(y*z)*z)==1
            }).count();
            assert!(count<=7);
            if count==7 { *hits.entry(c).or_insert(0)+=1; }
        }
    }}}
    assert_eq!(visited,349440);
    assert!(hits.len()<=9984);
    assert!(hits.values().all(|&v|v==35));
    hits
}
// Exhaust all 131^3 monic cubics by an incidence histogram.
// Fix quadratic and linear coefficients. Each signed r contributes to exactly
// one constant term. No interpolation or H evaluation is used in this arm.
fn coefficient_arm() -> BTreeSet<Cubic> {
    let sq=squares();
    let vals:Vec<_>=sq.iter().map(|&(r,y)|(y,inv(r),pow(y,3),m(y*y))).collect();
    let mut hits=BTreeSet::new();
    let mut visited=0u32;
    for b in 0..P { for a in 0..P {
        let mut count=[0u8;131];
        for &(y,ri,y3,y2) in &vals {
            let z=m(y3+a*y+b*y2);
            count[m(-ri-z) as usize]+=1;
            count[m(ri-z) as usize]+=1;
        }
        for c in 0..P {
            visited+=1;
            assert!(count[c as usize]<=7);
            if count[c as usize]==7 { assert!(hits.insert([c,a,b])); }
        }
    }}
    assert_eq!(visited,2248091);
    hits
}
#[test]
fn matched_arithmetic_controls() {
    let mut inverse=[0;131];
    for a in 1..P { inverse[a as usize]=inv(a); assert_eq!(m(a*inverse[a as usize]),1); }
    assert_eq!(interp([1,2,3],[1,4,9],&inverse),[37,82,10]);
    assert!(divides_square_domain(&[P-1,1])); // root 1
    assert!(!divides_square_domain(&[1,P-2,1])); // repeated root 1
    assert!(!divides_square_domain(&[P-2,1])); // 2 is a nonsquare mod 131
    assert!(!divides_square_domain(&[0,1])); // zero excluded
    assert!(divides_square_domain(&[4,P-5,1])); // roots 1,4
    let c=[37,82,10];
    let rs=roots(c);
    assert!(rs.contains(&1)&&rs.contains(&2)&&rs.contains(&3));
    assert_eq!(rs.len(),squares().iter().filter(|&&(_,y)| {
        let z=eval(c,y); m(m(y*z)*z)==1
    }).count());
}
#[test]
fn exact_normalized_e7() {
    let a=triple_arm();
    let b=coefficient_arm();
    assert_eq!(a.keys().copied().collect::<BTreeSet<_>>(),b);
    for c in b.iter().copied() {
        let rs=check(c);
        println!("support,{},{},{},{}",c[0],c[1],c[2],
                 rs.iter().map(i32::to_string).collect::<Vec<_>>().join(":"));
    }
    println!("complete,triples=349440,cubics=2248091,normalized={},censors=0",b.len());
}
