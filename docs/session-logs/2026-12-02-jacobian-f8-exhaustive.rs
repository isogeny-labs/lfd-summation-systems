// Frozen dimension-two control only. Source receipt blob b1dc1bf6d38f9636f3965b907a1a87302d5fd88d.
// No geometric fiber-action, Jacobian, or timing claim. Deterministic exhaustive test.
type V=[u8;5];
type Mat=[V;5];
const M:Mat=[[1,1,0,0,0],[1,0,1,1,1],[0,0,1,0,1],[0,0,1,1,0],[0,0,1,0,0]];
const B:[[u8;45];5]=[[1,1,1,1,0,1,0,1,0,0,0,1,1,0,1,0,0,1,1,1,0,1,0,0,0,0,0,0,0,0,1,0,0,0,1,1,0,0,0,0,0,0,0,0,0],[1,1,1,0,0,0,1,1,0,1,1,0,0,1,0,1,1,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,1,0,0,0,0,0,0,0,0],[0,0,0,1,1,1,1,0,0,1,1,1,1,1,0,0,0,0,0,0,1,0,1,0,1,1,1,0,1,0,0,1,0,0,0,1,1,1,0,0,0,1,1,0,1],[1,1,0,0,1,0,0,0,1,0,1,0,1,1,0,1,1,0,1,0,0,0,1,0,0,0,0,0,0,0,0,1,0,1,0,1,1,0,0,0,0,0,0,0,0],[1,1,1,1,1,0,1,0,1,1,0,1,0,1,1,1,0,1,0,1,1,0,1,1,0,0,1,0,0,1,0,0,1,1,1,0,1,1,0,1,1,0,0,1,0]];
const I:Mat=[[1,0,0,0,0],[0,1,0,0,0],[0,0,1,0,0],[0,0,0,1,0],[0,0,0,0,1]];
const DM:Mat=[[6,3,7,7,7],[3,5,3,3,3],[0,0,6,0,3],[0,0,4,1,7],[0,0,3,0,5]];
const DI:Mat=[[5,3,4,4,4],[3,6,3,3,3],[0,0,5,0,3],[0,0,7,1,4],[0,0,3,0,6]];
fn mul(mut a:u8,mut b:u8)->u8 {
    let mut c=0; while b!=0 {if b&1!=0{c^=a;} b>>=1;a<<=1;if a&8!=0{a^=13;}} c
}
fn reference(a:u8,b:u8)->u8 {
    let mut z=0u16;
    for i in 0..3 {if b&(1<<i)!=0{z^=(a as u16)<<i;}}
    for i in (3..=4).rev(){if z&(1<<i)!=0{z^=13u16<<(i-3);}}
    z as u8
}
fn mv(a:Mat,x:V)->V {std::array::from_fn(|i|(0..5).fold(0,|s,j|s^mul(a[i][j],x[j])))}
fn mm(a:Mat,b:Mat)->Mat {std::array::from_fn(|i|std::array::from_fn(|j|(0..5).fold(0,|s,k|s^mul(a[i][k],b[k][j]))))}
fn sigma(x:V)->V{x.map(|a|mul(a,a))}
fn fixed(a:Mat,x:V)->bool{mv(a,sigma(x))==x}
fn descent(a:Mat)->Mat{let a2=mm(a,a);std::array::from_fn(|i|std::array::from_fn(|j|mul(2,I[i][j])^mul(4,a[i][j])^mul(7,a2[i][j])))}
fn inv(a:u8)->u8{assert_ne!(a,0);(1..8).find(|&b|mul(a,b)==1).unwrap()}
fn det(mut a:Mat)->u8{
    let mut d=1;
    for j in 0..5{
        let Some(p)=(j..5).find(|&i|a[i][j]!=0) else{return 0};
        a.swap(j,p);let pivot=a[j][j];d=mul(d,pivot);
        let row=a[j];
        for i in j+1..5{let c=mul(a[i][j],inv(pivot));for k in j..5{a[i][k]^=mul(c,row[k]);}}
    }d
}
fn decode(n:usize)->V{std::array::from_fn(|j|((n>>(3*j))&7) as u8)}
fn encode(x:V)->usize{(0..5).fold(0,|n,j|n|((x[j] as usize)<<(3*j)))}
fn binary(n:usize)->V{std::array::from_fn(|j|((n>>j)&1) as u8)}
fn ambient(x:V)->[u8;45]{std::array::from_fn(|i|(0..5).fold(0,|s,j|s^mul(x[j],B[j][i])))}
fn check_basis()->[usize;5]{
    for n in 1..32{assert_ne!(ambient(binary(n)),[0;45]);}
    let mut b=B;let mut k=0;let mut cols=[0;5];
    for j in 0..45{
        if let Some(i)=(k..5).find(|&i|b[i][j]!=0){
            b.swap(k,i);let row=b[k];for i in k+1..5{if b[i][j]!=0{for l in j..45{b[i][l]^=row[l];}}}
            cols[k]=j;k+=1;if k==5{break}
        }
    }assert_eq!(k,5);
    let minor:Mat=std::array::from_fn(|i|std::array::from_fn(|j|B[j][cols[i]]));
    assert_eq!(det(minor),1);cols
}
fn check(a:Mat,expected:Mat,cols:[usize;5])->Vec<bool>{
    let d=descent(a);assert_eq!(d,expected);assert_eq!(det(d),1);
    let mut predicted=vec![false;32768];
    for n in 0..32{let x=mv(d,binary(n));let k=encode(x);assert!(!predicted[k]);predicted[k]=true;}
    let mut actual=vec![false;32768];
    for (n,flag) in actual.iter_mut().enumerate(){
        let x=decode(n);assert_eq!(encode(x),n);*flag=fixed(a,x);
        let lhs=ambient(mv(a,sigma(x)));let rhs=ambient(x);
        assert_eq!(lhs==rhs,*flag);
        let squared=ambient(sigma(x));
        for i in 0..45{assert_eq!(mul(rhs[i],rhs[i]),squared[i]);}
    }
    assert_eq!(actual,predicted);
    assert_eq!(actual.iter().filter(|&&b|b).count(),32);
    let ambient_minor:Mat=std::array::from_fn(|i|std::array::from_fn(|j|ambient(mv(d,I[j]))[cols[i]]));
    assert_eq!(det(ambient_minor),1);
    println!("matrix={d:?} determinant=1 fixed_count=32 ambient_rank=5");
    for j in 0..5{println!("ambient_column_{j}={:?}",ambient(mv(d,I[j])));}
    actual
}
fn main(){
    for a in 0..8{for b in 0..8{assert_eq!(mul(a,b),reference(a,b));}if a!=0{assert_eq!(mul(a,inv(a)),1);}}
    assert_eq!(mul(2,2),4);assert_eq!(mul(4,4),7);assert_eq!(mul(7,7),2);
    assert_eq!(2^4^7,1);
    let m2=mm(M,M);assert_eq!(mm(M,m2),I);
    let cols=check_basis();println!("ambient_pivots={cols:?}");
    let x=check(M,DM,cols);let y=check(m2,DI,cols);
    let common:Vec<usize>=(0..32768).filter(|&i|x[i]&&y[i]).collect();
    assert_eq!(common,vec![0,encode([1,0,0,1,0])]);
    let v=mv(DM,I[0]);assert!(fixed(M,v));assert!(!fixed(m2,v));
    let w=mv(DI,I[0]);assert!(fixed(m2,w));assert!(!fixed(M,w));
    println!("enumerated_per_orientation=32768 common={common:?} inverse_controls=2");
    println!("PASS: frozen F8 coefficient descent (not a geometric or Jacobian verdict)");
}
