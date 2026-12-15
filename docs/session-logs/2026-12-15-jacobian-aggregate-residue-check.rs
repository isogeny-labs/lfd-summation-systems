// Deterministic, standalone controls for the weighted-residue lemma.
// Rust 1.85.1, edition 2021; no dependencies, RNG, or target table enumeration.
// rustc +1.85.1 --edition=2021 --test -O <this-file> -o /tmp/jacobian-residue
// /tmp/jacobian-residue --nocapture --test-threads=1
use std::collections::BTreeMap;
fn deg(x:u32)->u32 { assert_ne!(x,0); 31-x.leading_zeros() }
fn rem(mut a:u32,b:u32)->u32 {
    let d=deg(b);
    while a!=0 && deg(a)>=d { a^=b<<(deg(a)-d); } a
}
fn div_exact(mut a:u32,b:u32)->u32 {
    let d=deg(b); let mut q=0;
    while a!=0 && deg(a)>=d { let s=deg(a)-d; a^=b<<s; q^=1<<s; }
    assert_eq!(a,0); q
}
fn gcd(mut a:u32,mut b:u32)->u32 {
    while b!=0 { let c=rem(a,b); a=b;b=c; } a
}
fn mul(mut a:u32,mut b:u32)->u32 {
    let mut c=0; while b!=0 { if b&1!=0 {c^=a;} b>>=1;a<<=1; } c
}
fn irreducible(p:u32)->bool {
    let d=deg(p); if d==0{return false;}
    for k in 1..=d/2 { for q in (1<<k)..(2<<k) {
        if rem(p,q)==0 {return false;}
    }} true
}
fn phi(v:u32, primes:&[u32])->u128 {
    let j=deg(v); let mut n=v; let mut value=1u128; let mut rad_deg=0;
    for &p in primes {
        if n==1 || 2*deg(p)>deg(n) {break;}
        if rem(n,p)==0 {
            let d=deg(p); value*= (1u128<<d)-1; rad_deg+=d;
            while rem(n,p)==0 { n=div_exact(n,p); }
        }
    }
    if n!=1 {let d=deg(n);value*=(1u128<<d)-1;rad_deg+=d;}
    value<<(j-rad_deg)
}
const L:[u32;3]=[2,3,7];
const C:[u32;5]=[2,3,7,11,13];
const Q:[u32;8]=[2,3,7,11,13,19,25,31];
fn wnum(a:u32, factors:&[u32])->u128 {
    factors.iter().map(|&p| {let k=1u128<<deg(p);
        if rem(a,p)==0{k-1}else{k}}).product()
}
#[test]
fn weighted_residue() {
    let primes:Vec<u32>=(2..512).filter(|&p|irreducible(p)).collect();
    let mut total_controls=0u64; let mut repeated=0u64;
    for j in 0..=16 {
        let mut maps=[BTreeMap::<u32,u128>::new(),BTreeMap::new(),
            BTreeMap::new(),BTreeMap::new()];
        let sets:[&[u32];4]=[&L[..1],&L,&C,&Q];
        let mods=sets.map(|s|s.iter().copied().fold(1,mul));
        for v in (1u32<<j)..(2u32<<j) {
            let k=phi(v,&primes);
            if j<=8 {
                let brute=(0..(1u32<<j)).filter(|&a|gcd(a,v)==1).count() as u128;
                assert_eq!(k,brute,"phi v={v:#x}");total_controls+=1;
            }
            if primes.iter().any(|&p|deg(p)*2<=j && rem(v,mul(p,p))==0) {repeated+=1;}
            for i in 0..4 {*maps[i].entry(rem(v,mods[i])).or_default()+=k;}
        }
        for i in 0..4 {
            let m=deg(mods[i]); let s=sets[i];
            let d=2*s.iter().map(|&p|(1u128<<(2*deg(p)))-1).product::<u128>();
            let scale=1u128<<j; let cap=(m as u128+1)*scale*d;
            for (&a,&sum) in &maps[i] {
                let lhs=sum*d;let rhs=scale*scale*wnum(a,s);
                assert!(lhs.abs_diff(rhs)<=cap,"j={j} m={m} a={a:#x}");
                total_controls+=1;
            }
            // For the small moduli explicitly check every absent class too.
            if m<=10 {
                for a in 0..(1u32<<m) {if !maps[i].contains_key(&a) {
                    assert!(scale*scale*wnum(a,s)<=cap);total_controls+=1;
                }}
            } else {
                // At j<=16<m=22 all missing classes satisfy the uniform
                // maximum bound, without allocating a 2^22 table.
                assert!(scale*scale*(1u128<<m)<=cap);
            }
        }
    }
    assert!(repeated>0);
    println!("weighted residue comparisons={total_controls}, repeated inputs={repeated}");
}
#[test]
fn exact_local_mass_and_controls() {
    for &p in &Q {assert!(irreducible(p));}
    assert_eq!(Q.iter().map(|&p|deg(p)).sum::<u32>(),22);
    for &p in &Q[3..] {
        let q=1u32<<deg(p);
        let total:u128=(0..q).map(|a|wnum(a,&[p])).sum();
        assert_eq!(total,(q*q-1) as u128);
        assert_eq!(wnum(0,&[p]),(q-1) as u128);
        for a in 1..q {assert_eq!(wnum(a,&[p]),q as u128);}
        if q==16 {
            let mut cubes=std::collections::BTreeSet::new();
            for x in 1..q {cubes.insert(rem(mul(rem(mul(x,x),p),x),p));}
            assert_eq!(cubes.len(),5);
            for determinant in 1..q {
                let count=(1..q).filter(|&v| {
                    let v2=rem(mul(v,v),p);
                    cubes.iter().any(|&c|rem(mul(c,v2),p)==determinant)
                }).count();
                assert_eq!(count,5);
            }
        }
    }
    // Matched short-degree and repeated-factor controls.
    assert_eq!(phi(1,&[]),1); assert_eq!(phi(2,&[2,3]),1);
    assert_eq!(phi(4,&[2,3]),2); // t^2, not squarefree
    assert_eq!(phi(6,&[2,3]),1); // t(t+1)
    // Deliberately wrong uniform weight at a zero residue.
    assert_ne!(wnum(0,&[11]),wnum(1,&[11]));
    println!("local masses and matched controls passed");
}

#[test]
fn extended_modulus_selected_complete_cosets() {
    // Full enumeration inside each frozen coset, not a global degree-22+
    // residue sweep. Includes repeated factors, units and nonunits.
    let primes:Vec<u32>=(2..32768).filter(|&p|irreducible(p)).collect();
    let modulus=Q.iter().copied().fold(1,mul);
    let m=deg(modulus);
    let d=2*Q.iter().map(|&p|(1u128<<(2*deg(p)))-1).product::<u128>();
    let residues=[0,1,2,3,7,11,13,19,25,31,modulus^(1<<22),(1<<22)-1];
    let mut controls=0;
    for j in 22..=28 {
        let scale=1u128<<j;
        let cap=(m as u128+1)*scale*d;
        for &a in &residues {
            assert!(a==0 || deg(a)<m);
            let mut sum=0u128;
            for u in (1u32<<(j-m))..(2u32<<(j-m)) {
                let v=mul(modulus,u)^a;
                assert_eq!(deg(v),j);assert_eq!(rem(v,modulus),a);
                sum+=phi(v,&primes);
            }
            assert!((sum*d).abs_diff(scale*scale*wnum(a,&Q))<=cap);
            controls+=1;
        }
    }
    assert_eq!(controls,84);
    println!("complete selected degree-22+ cosets={controls}");
}
