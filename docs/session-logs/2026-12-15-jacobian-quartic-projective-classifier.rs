// Independent projective cubic classifier; frozen V2 comparator, Rust 1.85.1.
// Deterministic exhaustive local coefficient controls, not global lift boxes.
include!("2026-12-15-jacobian-mixed-quartic-capacity-check-v2.rs");

mod projective {
    // Separate field implementation: shift and reduce after each bit.
    pub fn product(mut a: u8, mut b: u8, q: u8) -> u8 {
        let mut s = 0;
        for _ in 0..4 {
            if b & 1 != 0 { s ^= a; }
            b >>= 1;
            a <<= 1;
            if a & 16 != 0 { a ^= q; }
        }
        s
    }
    fn trim(a: &mut Vec<u8>) {
        while a.last() == Some(&0) { a.pop(); }
    }
    fn inverse(a: u8, q: u8) -> u8 {
        assert_ne!(a, 0);
        (1..16).find(|&b| product(a,b,q)==1).unwrap()
    }
    fn residue(mut a: Vec<u8>, b: &[u8], q: u8) -> Vec<u8> {
        assert!(!b.is_empty());
        let inv = inverse(*b.last().unwrap(),q);
        trim(&mut a);
        while a.len() >= b.len() {
            let shift = a.len()-b.len();
            let c = product(*a.last().unwrap(),inv,q);
            for (i,&v) in b.iter().enumerate() { a[i+shift] ^= product(c,v,q); }
            trim(&mut a);
        }
        a
    }
    pub fn classify(b:u8,v:u8,d:u8,e:u8,q:u8)->Option<usize> {
        if product(b,e,q)^product(v,d,q)==0 { return None; }
        let mut f=vec![d,e,b,v]; trim(&mut f);
        let mut frob=vec![0u8;17]; frob[1]=1; frob[16]=1;
        let mut r=residue(frob,&f,q);
        while !r.is_empty() {
            let next=residue(f,&r,q); f=r; r=next;
        }
        let n=f.len()-1+usize::from(v==0);
        Some(match n {3=>0,1=>1,0=>2,_=>panic!("unexpected projective root count {n}")})
    }
    pub fn category(p:u8,v:u8,q:u8)->usize {
        if v==0 {return 0;}
        let iv=inverse(v,q);
        let c=product(p,product(iv,iv,q),q);
        if (1..16).any(|x|product(product(x,x,q),x,q)==c) {1} else {2}
    }
}
#[test]
fn independent_projective_full_local_population() {
    let mut accepted=0u64;
    let mut singular=0u64;
    for q in [0x13u8,0x19,0x1f] {
        let mut counts=[[[0u32;3];3];16];
        for b in 0..16u8 {for v in 0..16u8 {for d in 0..16u8 {for e in 0..16u8 {
            let p=projective::product(b,e,q)^projective::product(v,d,q);
            let t=projective::classify(b,v,d,e,q);
            if p==0 {assert_eq!(t,None);singular+=1;continue;}
            let t=t.unwrap();
            assert_eq!(t,qfiber(b.into(),v.into(),d.into(),e.into(),p.into(),q.into()));
            let c=projective::category(p,v,q);
            assert_eq!(c,qcategory(p.into(),v.into(),q.into()));
            counts[p as usize][c][t]+=1;
            accepted+=1;
        }}}}
        assert_eq!(counts[0],[[0;3];3]);
        for p in 1..16 {
            assert_eq!(counts[p],[[120,120,0],[80,960,240],[480,960,1120]]);
        }
        println!("q={q:#x}: all fifteen nonzero determinant profiles match");
    }
    assert_eq!(accepted,183600);
    assert_eq!(singular,13008);
    println!("nonsingular comparisons={accepted} singular controls={singular}");
}
