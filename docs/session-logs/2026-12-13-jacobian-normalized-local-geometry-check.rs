// LFD-ECC2K130-JACOBIAN: local geometry gate, deterministic controls only.
// Rust 1.85.1, std only. Frozen Frobenius checker is a separate file.
// rustc +1.85.1 --edition=2021 --test <this-file> -o /tmp/jacobian-local
// /tmp/jacobian-local --test-threads=1
// Polynomial coefficients over F2, little endian, canonical trimmed vectors.
#[derive(Clone, Debug, PartialEq, Eq)]
struct P(Vec<u8>);
impl P {
    fn new(mut v: Vec<u8>) -> Self {
        while v.last() == Some(&0) { v.pop(); }
        Self(v)
    }
    fn exps(es: &[usize]) -> Self {
        let mut v = vec![0; es.iter().copied().max().map_or(0, |i| i+1)];
        for &i in es { v[i] ^= 1; }
        Self::new(v)
    }
    fn zero(&self) -> bool { self.0.is_empty() }
    fn deg(&self) -> Option<usize> { self.0.len().checked_sub(1) }
    fn within(&self, d: usize) -> bool { self.deg().map_or(true, |k| k<=d) }
    fn add(&self, b: &Self) -> Self {
        let mut c=vec![0; self.0.len().max(b.0.len())];
        for (i,&a) in self.0.iter().enumerate() { c[i]^=a; }
        for (i,&a) in b.0.iter().enumerate() { c[i]^=a; }
        Self::new(c)
    }
    fn mul(&self, b: &Self) -> Self {
        if self.zero() || b.zero() { return Self::new(vec![]); }
        let mut c=vec![0; self.0.len()+b.0.len()-1];
        for (i,&a) in self.0.iter().enumerate() {
            for (j,&v) in b.0.iter().enumerate() { c[i+j]^=a&v; }
        }
        Self::new(c)
    }
    fn sq(&self) -> Self { self.mul(self) }
    fn derivative(&self) -> Self {
        Self::new(self.0.iter().skip(1).enumerate().map(|(i,&a)| if i%2==0 {a} else {0}).collect())
    }
    fn rem(&self, m: &Self) -> Self {
        assert!(!m.zero());
        let mut r=self.clone();
        let d=m.deg().unwrap();
        while let Some(k)=r.deg() {
            if k<d {break;}
            for (j,&a) in m.0.iter().enumerate() {r.0[j+k-d]^=a;}
            r=Self::new(r.0);
        }
        r
    }
    fn gcd(mut self, mut b: Self) -> Self {
        while !b.zero() { let r=self.rem(&b); self=b; b=r; }
        self
    }
    fn reverse_at(&self, d:usize) -> Self {
        assert!(self.within(d));
        let mut c=vec![0;d+1];
        for (i,&a) in self.0.iter().enumerate(){c[d-i]=a;}
        Self::new(c)
    }
}
// Exact Rabin test: x^(2^n)=x mod p and gcd(p,x^(2^(n/l))-x)=1
// for each prime divisor l of n. Degree-one polynomials are included.
fn irreducible(p:&P)->bool {
    let n=match p.deg(){Some(n) if n>0=>n,_=>return false};
    let x=P::exps(&[1]).rem(p); let one=P::exps(&[0]);
    let mut checkpoints=Vec::new();let mut left=n;let mut l=2;
    while l<=left/l {
        if left%l==0 {checkpoints.push(n/l);while left%l==0{left/=l;}}
        l+=1;
    }
    if left>1{checkpoints.push(n/left);}
    let mut y=x.clone();
    for i in 1..=n {
        y=y.sq().rem(p);
        if checkpoints.contains(&i)&&y.add(&x).gcd(p.clone())!=one{return false;}
    }
    y==x
}
#[derive(Clone)]
struct Table {b:P,v:P,d:P,e:P}
#[derive(Debug, PartialEq, Eq, Clone, Copy)]
enum Verdict { Wild21, Total3, Singular }
#[derive(Debug, PartialEq, Eq)]
enum Error { Bounds, Determinant, ResidueNotField, NotSimple, NoGenerator, Disagreement }
impl Table {
    fn determinant(&self)->P { self.b.mul(&self.e).add(&self.v.mul(&self.d)) }
    fn rows(&self)->[(P,P);3] {
        let q=self.b.add(&self.v).add(&self.d).add(&self.e);
        [(self.v.clone(),self.b.sq().add(&self.v.mul(&self.e))),
         (self.d.clone(),self.e.sq().add(&self.d.mul(&self.b))),
         (q.clone(),self.b.add(&self.d).sq().add(&q.mul(&self.d.add(&self.e))))]
    }
    fn infinity(&self,n:usize,m:usize)->Self {
        Self{b:self.b.reverse_at(n),v:self.v.reverse_at(2*n-m),
             d:self.d.reverse_at(2*m-n),e:self.e.reverse_at(m)}
    }
}
// Check all available monogenic rows, rather than assuming the x row works.
// Derivative is taken BEFORE reduction: derivative is not defined on F2[t]/p.
fn local(table:&Table, modulus:&P)->Result<(Verdict,usize),Error> {
    if !irreducible(modulus){return Err(Error::ResidueNotField);}
    let h=table.determinant();
    if !h.rem(modulus).zero() || h.derivative().rem(modulus).zero(){
        return Err(Error::NotSimple);
    }
    let hp=h.derivative().rem(modulus);
    let mut result=None;let mut count=0;
    for (q,u) in table.rows() {
        let qr=q.rem(modulus);
        if qr.zero(){continue;}
        let ur=u.rem(modulus);
        let up=u.derivative().rem(modulus);
        let gate=ur.mul(&up.sq()).add(&hp.mul(&qr).sq()).rem(modulus);
        let verdict=if ur.zero(){Verdict::Total3}
            else if gate.zero(){Verdict::Singular}else{Verdict::Wild21};
        if result.map_or(false,|prior|prior!=verdict){return Err(Error::Disagreement);}
        result=Some(verdict);count+=1;
    }
    result.map(|v|(v,count)).ok_or(Error::NoGenerator)
}
fn geometry(n:usize,m:usize,t:&Table,p:&P)->Result<(Verdict,Verdict),Error> {
    if n<2 || m<n || m>132 || 2*n<m ||
        !t.b.within(n)||!t.v.within(2*n-m)||!t.d.within(2*m-n)||!t.e.within(m){
        return Err(Error::Bounds);
    }
    if p.deg()!=Some(n+m-1)||t.determinant()!=*p{return Err(Error::Determinant);}
    let finite=local(t,p)?.0;
    let inf=t.infinity(n,m);
    if inf.determinant()!=p.reverse_at(n+m){return Err(Error::Determinant);}
    Ok((finite,local(&inf,&P::exps(&[1]))?.0))
}
fn table(b:&[usize],v:&[usize],d:&[usize],e:&[usize])->Table {
    Table{b:P::exps(b),v:P::exps(v),d:P::exps(d),e:P::exps(e)}
}
#[test]
fn frozen_local_controls(){
    let t=P::exps(&[1]);
    assert_eq!(local(&table(&[],&[0],&[1],&[0]),&t),Ok((Verdict::Wild21,1)));
    assert_eq!(local(&table(&[],&[0],&[1],&[1]),&t),Ok((Verdict::Total3,2)));
    assert_eq!(local(&table(&[],&[0],&[1],&[0,1,2]),&t),Ok((Verdict::Singular,1)));
    assert_eq!(local(&table(&[0],&[],&[],&[1]),&t),Ok((Verdict::Singular,1)));
}
#[test]
fn two_chart_genus_four_controls(){
    let p=P::exps(&[0,2,5]);
    let square=table(&[],&[0],&[0,2,5],&[4]);
    let nonsquare=table(&[],&[0],&[0,2,5],&[1,4]);
    let corrected=table(&[2],&[0],&[0,2,3,5],&[1]);
    for t in [&square,&nonsquare,&corrected] {
        assert_eq!(geometry(2,4,t,&p),Ok((Verdict::Wild21,Verdict::Wild21)));
    }
    assert_eq!(geometry(2,4,&table(&[2],&[0],&[0,2,5],&[1]),&p),Err(Error::Determinant));
    assert_eq!(geometry(2,4,&table(&[3],&[0],&[0,2,4,5],&[1]),&p),Err(Error::Bounds));
    assert_eq!(local(&table(&[],&[0],&[2],&[0]),&P::exps(&[1])),Err(Error::NotSimple));
    assert_eq!(local(&square,&P::exps(&[0,2])),Err(Error::ResidueNotField));
}
#[test]
fn residue_and_derivative_controls(){
    assert!(irreducible(&P::exps(&[0,2,5])));
    assert!(!irreducible(&P::exps(&[0,2])));
    // Derivative must precede reduction; t^2+t+1 has derivative 1.
    let p=P::exps(&[0,1,2]);
    assert!(irreducible(&p));
    assert_eq!(p.derivative().rem(&p),P::exps(&[0]));
    assert!(p.rem(&p).derivative().zero());
    // Non-rational simple root: h=p, q=1, u=1 yields wild at both roots.
    assert_eq!(local(&table(&[],&[0],&[0,1,2],&[0]),&p),Ok((Verdict::Wild21,1)));
}
