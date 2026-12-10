// Deterministic certificate; Rust 1.85.1, no dependencies.
// rustc +1.85.1 --edition=2021 -O docs/session-logs/2026-12-10-jacobian-unit-signature-check.rs -o /tmp/jacobian-signature-check
// /tmp/jacobian-signature-check
// Not executed at publication. No randomness or timing.
const N: usize = 130;
fn h(b: usize) -> bool {
    [1, 2, 4].iter().fold(false, |v, &j| v ^ (2 * ((7*b+131*j)%917) > 917))
}
fn h_intervals(b: usize) -> bool {
    (1..=28).contains(&b) || (47..=56).contains(&b) ||
    (94..=112).contains(&b) || (122..=130).contains(&b)
}
fn sign(a: usize, b: usize) -> bool {
    [1, 2, 4].iter().fold(false, |v, &j| {
        let s=(7*b+131*j)%917;
        v ^ (2*((a*s)%917)>917) ^ (2*s>917)
    })
}
fn gcd_int(mut a: usize, mut b: usize) -> usize {
    while b != 0 { (a,b)=(b,a%b); } a
}
fn rank(rows: impl IntoIterator<Item=[bool;N]>) -> usize {
    let mut pivots=[[false;N];N];
    let mut n=0;
    for mut row in rows {
        for j in 0..N {
            if !row[j] { continue; }
            if pivots[j][j] {
                for k in j..N { row[k] ^= pivots[j][k]; }
            } else {
                pivots[j]=row; n+=1; break;
            }
        }
    }
    n
}
fn degree(p: u128) -> u32 { assert!(p!=0); 127-p.leading_zeros() }
fn rem(mut a:u128,b:u128)->u128 {
    assert!(b!=0);
    while a!=0 && degree(a)>=degree(b) { a ^= b<<(degree(a)-degree(b)); }
    a
}
fn gcd_poly(mut a:u128,mut b:u128)->u128 {
    while b!=0 {(a,b)=(b,rem(a,b));} a
}
fn main() {
    let mut bs=[0usize;N]; let mut b=1;
    let mut seen=[false;131];
    for x in &mut bs {
        assert!(!seen[b]); seen[b]=true; *x=b; b=2*b%131;
    }
    assert_eq!(b,1); assert_eq!(bs[65],130);
    for b in 1..=130 { assert_eq!(h(b),h_intervals(b)); }
    assert_eq!((1..=130).filter(|&b|h(b)).count(),66);
    let w=(0..65).fold(0u128, |v,i| v | (((h(bs[i])^h(bs[i+65])) as u128)<<i));
    let expected=[4,5,9,11,12,15,16,18,20,22,26,28,29,32,34,37,40,41,43,44,47,50,51,53,54,56,62,63];
    assert_eq!(w,expected.iter().fold(0u128,|v,&i|v|(1u128<<i)));
    let r5=rem(w,(1u128<<5)|1); let r13=rem(w,(1u128<<13)|1);
    assert_eq!(r5,1|(1<<3));
    assert_eq!(r13,1|(1<<4)|(1<<5)|(1<<6)|(1<<7)|(1<<10));
    let q=(1u128<<65)-1; // (X^65+1)/(X+1)
    let g=gcd_poly(w,q);
    println!("fold=0x{w:x} gcd=0x{g:x} gcd_degree={}",degree(g));
    // Full direct matrix, independently of folded gcd criterion.
    let mut direct=vec![[true;N]];
    for a in 1..917 {
        if gcd_int(a,917)!=1 {continue;}
        let row=std::array::from_fn(|i|sign(a,bs[i]));
        assert_eq!(row.iter().filter(|&&x|x).count()%2,0);
        if a==1 {assert_eq!(row,[false;N]);}
        if a==916 {assert_eq!(row,[true;N]);}
        direct.push(row);
    }
    let mut cyclic=vec![[true;N]];
    for k in 0..N {
        cyclic.push(std::array::from_fn(|i|h(bs[i])^h(bs[(i+k)%N])));
    }
    let rd=rank(direct); let rc=rank(cyclic); assert_eq!(rd,rc);
    assert_eq!(rd==129,g==1);
    assert!(rd>=33 && rd<=129);
    println!("direct_rank={rd} cyclic_rank={rc} full_deficiency_one_certified={}",rd==129);
}
