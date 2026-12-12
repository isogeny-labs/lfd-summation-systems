// LFD-ECC2K130-JACOBIAN. Deterministic GF(8) local-jet adapter, not a theta constructor.
// Pin: rustc 1.85.1 --edition=2021 --test FILE -o /tmp/lfd-jet && /tmp/lfd-jet
// F8 = F2[r]/(r^3+r^2+1). No randomized inputs or target dispatch.
type V = [u8;3];
type M = [[u8;3];3];
type B = [[u8;2];2];
fn mul(mut a:u8, mut b:u8)->u8 {
    let mut c=0; while b!=0 { if b&1!=0 {c^=a;} b>>=1; a<<=1; if a&8!=0 {a^=13;} } c
}
fn inv(a:u8)->u8 {assert_ne!(a,0); let mut z=1; for _ in 0..6 {z=mul(z,a);} z}
fn dot(a:V,b:V)->u8 {(0..3).fold(0,|s,i|s^mul(a[i],b[i]))}
fn mv(m:M,v:V)->V {m.map(|row|dot(row,v))}
fn square(v:V)->V {v.map(|x|mul(x,x))}
const CYCLE:M=[[0,1,0],[0,0,1],[1,0,0]];
const ID:M=[[1,0,0],[0,1,0],[0,0,1]];
// Input f = a.x + m01*x0*x1 + m02*x0*x2 + m12*x1*x2 + pure squares.
// Pure squares do not enter invariant iterated derivations in char 2.
// P columns give the restricted square of basis derivations. Coordinates are
// normalized at p: D_i x_j = delta_ij, mixed frame first derivatives vanish.
fn ambient(a:V,p:M,m:V)->M {
    let mut h=[[0;3];3];
    for i in 0..3 {h[i][i]=dot(a,[p[0][i],p[1][i],p[2][i]]);}
    h[0][1]=m[0];h[1][0]=m[0];h[0][2]=m[1];h[2][0]=m[1];
    h[1][2]=m[2];h[2][1]=m[2];h
}
fn restrict(a:V,p:M,m:V,t:[V;2])->B {
    assert_ne!(a,[0;3]);assert_ne!(t[0],[0;3]);assert_ne!(t[1],[0;3]);
    assert!((0..3).any(|i|(i+1..3).any(|j|mul(t[0][i],t[1][j])!=mul(t[0][j],t[1][i]))));
    let h=ambient(a,p,m);
    let b=t.map(|u|t.map(|v|dot(u,mv(h,v))));
    for i in 0..2 {assert_eq!(dot(a,t[i]),0);assert_eq!(b[i][i],dot(a,mv(p,square(t[i]))));}
    assert_eq!(b[0][1],b[1][0]);b
}
fn rank(b:B)->usize {
    if mul(b[0][0],b[1][1])^mul(b[0][1],b[1][0])!=0 {2}
    else if b==[[0;2];2] {0} else {1}
}
fn gauge(a:V,m:V,b:V)->V {
    [m[0]^mul(a[0],b[1])^mul(a[1],b[0]),m[1]^mul(a[0],b[2])^mul(a[2],b[0]),m[2]^mul(a[1],b[2])^mul(a[2],b[1])]
}
#[test] fn frozen_reconstructed_jet_controls() {
    let r=2;assert_eq!(mul(mul(r,r),r)^mul(r,r)^1,0);
    let cases=[
        ([1,1,0],CYCLE,[0,inv(r),0],[[0,0,1],[r,r,1]],[[1,0],[0,mul(r,r)^1]],2),
        ([0,0,1],CYCLE,[0;3],[[1,0,0],[0,1,0]],[[1,0],[0,0]],1),
        ([1,1,1],CYCLE,[0,1,0],[[1,1,0],[0,1,1]],[[0;2];2],0),
        ([1,0,0],ID,[0;3],[[0,1,0],[0,0,1]],[[0;2];2],0)
    ];
    for (a,p,m,t,expected,k) in cases {
        let b=restrict(a,p,m,t); assert_eq!(b,expected);assert_eq!(rank(b),k);
        for i in 0..8 {for j in 0..8 {for l in 0..8 {
            assert_eq!(restrict(a,p,gauge(a,m,[i,j,l]),t),b);
        }}}
        for s in 1..8 {assert_eq!(restrict(a.map(|x|mul(s,x)),p,m.map(|x|mul(s,x)),t),b.map(|row|row.map(|x|mul(s,x))));}
    }
}
#[test] fn wrong_frame_and_dropped_diagonal_controls() {
    let a=[0,0,1];let t=[[1,0,0],[0,1,0]];
    assert_ne!(restrict(a,ID,[0;3],t),[[1,0],[0,0]]);
    let mut h=ambient(a,CYCLE,[0;3]); h[0][0]=0;
    assert_ne!(dot(t[0],mv(h,t[0])),dot(a,mv(CYCLE,square(t[0]))));
}
#[test] #[should_panic] fn rejects_dependent_tangent_basis() {
    restrict([0,0,1],CYCLE,[0;3],[[1,0,0],[2,0,0]]);
}
#[test] #[should_panic] fn rejects_off_tangent_basis() {
    restrict([0,0,1],CYCLE,[0;3],[[1,0,0],[0,0,1]]);
}
