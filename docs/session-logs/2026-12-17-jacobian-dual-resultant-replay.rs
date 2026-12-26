// Deterministic denominator-side dual resultant control; Rust 1.85.1, no dependencies.
// Coefficient bytes use AES GF(256); binary synthetic polynomials use its prime field.
// This is a small-control checker, not a target kernel or theta implementation.
fn mul(mut a:u8,mut b:u8)->u8 {
    let mut c=0; for _ in 0..8 { if b&1!=0 {c^=a;} let h=a&128; a<<=1; if h!=0 {a^=0x1b;} b>>=1; } c
}
fn inv(a:u8)->u8 { assert_ne!(a,0); let mut v=1; for _ in 0..254 {v=mul(v,a);} v }
#[derive(Clone,Copy,Debug,PartialEq,Eq)]
struct D(u8,u8);
impl D {
    fn add(self,b:Self)->Self { D(self.0^b.0,self.1^b.1) }
    fn mul(self,b:Self)->Self { D(mul(self.0,b.0),mul(self.0,b.1)^mul(self.1,b.0)) }
    fn inv(self)->Self { let i=inv(self.0); D(i,mul(self.1,mul(i,i))) }
}
fn shift(v:&[D],m:&[D])->Vec<D> {
    let d=m.len(); let top=v[d-1]; let mut w=vec![D(0,0);d];
    for j in 0..d {w[j]=top.mul(m[j]); if j>0 {w[j]=w[j].add(v[j-1]);}}
    w
}
fn eval(f:&[u8],m:&[D])->Vec<D> {
    let mut v=vec![D(0,0);m.len()];
    for &c in f.iter().rev() {v=shift(&v,m);v[0]=v[0].add(D(c,0));} v
}
fn matrix(f:&[u8],m:&[D])->Vec<Vec<D>> {
    let d=m.len(); let mut v=eval(f,m); let mut a=vec![vec![D(0,0);d];d];
    for j in 0..d {for i in 0..d {a[i][j]=v[i];}v=shift(&v,m);} a
}
fn dual_det(mut a:Vec<Vec<D>>)->Option<D> {
    let d=a.len(); let mut det=D(1,0);
    for j in 0..d {
        let k=(j..d).find(|&i|a[i][j].0!=0)?;
        a.swap(j,k); let p=a[j][j]; det=det.mul(p);
        let row=a[j].clone();
        for i in j+1..d {let q=a[i][j].mul(p.inv()); for l in j..d {a[i][l]=a[i][l].add(q.mul(row[l]));}}
    } Some(det)
}
fn dual_trace(f:&[u8],a:&[u8],b:&[u8])->Option<u8> {
    assert_eq!(b.last(),Some(&1)); let d=b.len()-1;
    assert!(d>0 && a.len()<=d);
    let m:Vec<_>=(0..d).map(|i|D(b[i],*a.get(i).unwrap_or(&0))).collect();
    let v=dual_det(matrix(f,&m))?; Some(mul(v.1,inv(v.0)))
}
// Independent primal trace in the kernel algebra: modular multiplication via
// full convolution and descending polynomial reduction, then field Gaussian solve.
fn pmul(a:&[u8],b:&[u8],f:&[u8])->Vec<u8> {
    let n=f.len()-1; let mut v=vec![0;a.len()+b.len()-1];
    for i in 0..a.len(){for j in 0..b.len(){v[i+j]^=mul(a[i],b[j]);}}
    for k in (n..v.len()).rev(){let c=v[k]; for j in 0..=n {v[k-n+j]^=mul(c,f[j]);}}
    v.resize(n,0);v
}
fn primal_trace(f:&[u8],a:&[u8],b:&[u8])->Option<u8> {
    let n=f.len()-1;let mut m=vec![vec![0;n+1];n];
    for j in 0..n {let mut e=vec![0;n];e[j]=1;let v=pmul(b,&e,f);for i in 0..n{m[i][j]=v[i];}}
    let rhs=pmul(a,&[1],f);for i in 0..n{m[i][n]=rhs[i];}
    for j in 0..n {
        let k=(j..n).find(|&i|m[i][j]!=0)?;m.swap(j,k);
        let c=inv(m[j][j]);for l in j..=n{m[j][l]=mul(c,m[j][l]);}
        let row=m[j].clone();
        for i in 0..n{if i!=j{let q=m[i][j];for l in j..=n{m[i][l]^=mul(q,row[l]);}}}
    }
    let g:Vec<_>=m.iter().map(|r|r[n]).collect();
    let mut tr=0;for j in 0..n{let mut e=vec![0;n];e[j]=1;tr^=pmul(&g,&e,f)[j];}Some(tr)
}
#[test]
fn actual_line() {
    let f=[13,1];let a=[1];let b=[1,1];
    assert_eq!(dual_trace(&f,&a,&b),Some(inv(12)));
    assert_eq!(dual_trace(&f,&a,&b),primal_trace(&f,&a,&b));
    assert_eq!(dual_trace(&f,&a,&f),None);
}
#[test]
fn repeated_pole_and_square_negative() {
    let f=[1,1,0,1];let b=[0,0,1];
    assert_eq!(dual_trace(&f,&[1],&b),Some(1));
    assert_eq!(primal_trace(&f,&[1],&b),Some(1));
    assert_eq!(dual_trace(&f,&[0],&b),Some(0));
    assert_eq!(dual_trace(&f,&[1],&f),None);
    let square=[1,0,1,0,0,0,1]; // f^2, deliberately invalid as an etale kernel
    assert_eq!(dual_trace(&square,&[1],&b),Some(0));
}
#[test]
fn exhaustive_binary_denominators() {
    // Fixed squarefree polynomials: X+1, X^2+X+1, X^3+X+1,
    // X^4+X+1, X(X+1). Enumerate every monic B of degrees 1..3
    // and every proper A including zero. Pole outcomes are retained.
    let fs: &[&[u8]]=&[&[1,1],&[1,1,1],&[1,1,0,1],&[1,1,0,0,1],&[0,1,1]];
    let(mut units,mut poles,mut zeros)=(0,0,0);
    for f in fs {for d in 1..=3 {for bb in 0..(1<<d) {
        let mut b:Vec<u8>=(0..d).map(|i|((bb>>i)&1) as u8).collect();b.push(1);
        for aa in 0..(1<<d) {
            let a:Vec<u8>=(0..d).map(|i|((aa>>i)&1) as u8).collect();
            let t=dual_trace(f,&a,&b);assert_eq!(t,primal_trace(f,&a,&b),"f={f:?} a={a:?} b={b:?}");
            match t {None=>poles+=1,Some(x)=>{units+=1;if x==0{zeros+=1;}}}
        }
    }}}
    assert_eq!(units+poles,420); assert!(units>0&&poles>0&&zeros>0);
    println!("binary controls: {units} units, {poles} poles, {zeros} zero traces among units");
}
