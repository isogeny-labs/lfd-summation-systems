// Separate candidate generator. Frozen producer unchanged.
use num_bigint::BigInt;
use num_integer::Integer;
use num_traits::{One, Zero, Signed};

const CORE: u64 = 131_072;
const ACCUMULATOR: u64 = 8_388_608;
#[derive(Debug, PartialEq, Eq)]
enum Error { Cap { stage: &'static str, bits: u64, limit: u64 }, Division, ZeroDivisor, Certificate }
type Res<T> = Result<T, Error>;

#[derive(Clone, Debug, PartialEq, Eq)]
struct R { a: BigInt, b: BigInt }
impl R {
    fn small(a: i64, b: i64) -> Self { Self { a: a.into(), b: b.into() } }
    fn zero() -> Self { Self::small(0,0) }
    fn one() -> Self { Self::small(1,0) }
    fn is_zero(&self) -> bool { self.a.is_zero() && self.b.is_zero() }
}
#[derive(Clone, Copy)]
struct Core { limit: u64 }
impl Core {
    fn check(self, x: BigInt, stage: &'static str) -> Res<BigInt> {
        let bits = x.bits();
        if bits > self.limit { Err(Error::Cap { stage, bits, limit: self.limit }) } else { Ok(x) }
    }
    fn add_i(self, a: &BigInt, b: &BigInt) -> Res<BigInt> { self.check(a+b, "integer add") }
    fn sub_i(self, a: &BigInt, b: &BigInt) -> Res<BigInt> { self.check(a-b, "integer subtract") }
    fn mul_i(self, a: &BigInt, b: &BigInt) -> Res<BigInt> {
        // For nonzero integers the result has at least bits(a)+bits(b)-1.
        if !a.is_zero() && !b.is_zero() {
            let lower = a.bits().saturating_add(b.bits()).saturating_sub(1);
            if lower > self.limit { return Err(Error::Cap { stage: "integer multiply lower bound", bits: lower, limit: self.limit }); }
        }
        self.check(a*b, "integer multiply")
    }
    fn add(self, x: &R, y: &R) -> Res<R> {
        Ok(R { a: self.add_i(&x.a,&y.a)?, b: self.add_i(&x.b,&y.b)? })
    }
    fn sub(self, x: &R, y: &R) -> Res<R> {
        Ok(R { a: self.sub_i(&x.a,&y.a)?, b: self.sub_i(&x.b,&y.b)? })
    }
    fn conj(self, x: &R) -> Res<R> {
        Ok(R { a: self.sub_i(&x.a,&x.b)?, b: self.check(-&x.b,"conjugation")? })
    }
    fn mul(self, x: &R, y: &R) -> Res<R> {
        let ac=self.mul_i(&x.a,&y.a)?;
        let bd=self.mul_i(&x.b,&y.b)?;
        let ad=self.mul_i(&x.a,&y.b)?;
        let bc=self.mul_i(&x.b,&y.a)?;
        Ok(R { a:self.sub_i(&ac,&self.add_i(&bd,&bd)?)?,
               b:self.sub_i(&self.add_i(&ad,&bc)?,&bd)? })
    }
    fn norm(self, x: &R) -> Res<BigInt> {
        let aa=self.mul_i(&x.a,&x.a)?;
        let ab=self.mul_i(&x.a,&x.b)?;
        let bb=self.mul_i(&x.b,&x.b)?;
        let n=self.add_i(&self.sub_i(&aa,&ab)?,&self.add_i(&bb,&bb)?)?;
        if n.is_negative() || (n.is_zero() != x.is_zero()) { return Err(Error::Certificate); }
        Ok(n)
    }
    fn exact_i(self, a: &BigInt, d: &BigInt) -> Res<BigInt> {
        if d.is_zero() { return Err(Error::ZeroDivisor); }
        let (q,r)=a.div_rem(d);
        if !r.is_zero() { return Err(Error::Division); }
        self.check(q,"exact quotient")
    }
    fn exact_scalar(self, z: &R, d: &BigInt) -> Res<R> {
        Ok(R { a:self.exact_i(&z.a,d)?, b:self.exact_i(&z.b,d)? })
    }
    fn exact_ring(self, z: &R, d: &R) -> Res<R> {
        if d.is_zero() { return Err(Error::ZeroDivisor); }
        if d.b.is_zero() { return self.exact_scalar(z,&d.a); }
        let q=self.exact_scalar(&self.mul(z,&self.conj(d)?)?,&self.norm(d)?)?;
        if self.mul(&q,d)? != *z { return Err(Error::Certificate); }
        Ok(q)
    }
    // floor(x/d + 1/2), with positive d; ties toward +infinity.
    fn nearest(self, x: &BigInt, d: &BigInt) -> Res<BigInt> {
        if !d.is_positive() { return Err(Error::Certificate); }
        let n=self.add_i(&self.add_i(x,x)?,d)?;
        let den=self.add_i(d,d)?;
        self.check(n.div_floor(&den),"nearest quotient")
    }
    // In the complex embedding N(u+v alpha)=(u-v/2)^2+7v^2/4.
    // First round v, then u-residual_v/2. This gives N(remainder)
    // <= 11/16 N(divisor), including ties. No floating point.
    fn div_euclid(self, x: &R, y: &R) -> Res<(R,R)> {
        if y.is_zero() { return Err(Error::ZeroDivisor); }
        let n=self.norm(y)?;
        let p=self.mul(x,&self.conj(y)?)?;
        let qb=self.nearest(&p.b,&n)?;
        let vb=self.sub_i(&p.b,&self.mul_i(&qb,&n)?)?;
        let qa=self.nearest(&self.sub_i(&self.add_i(&p.a,&p.a)?,&vb)?,&self.add_i(&n,&n)?)?;
        let q=R {a:qa,b:qb};
        let rem=self.sub(x,&self.mul(&q,y)?)?;
        if self.norm(&rem)? >= n { return Err(Error::Certificate); }
        Ok((q,rem))
    }
    // Certified extended gcd: invariant r_i = s_i*x + t_i*y.
    // A cap during witness construction is a censor, not a failed theorem.
    fn gcd(self, x: &R, y: &R) -> Res<(R,R,R)> {
        let (mut a,mut b)=(x.clone(),y.clone());
        let (mut s,mut u)=(R::one(),R::zero());
        let (mut t,mut v)=(R::zero(),R::one());
        while !b.is_zero() {
            let (q,rem)=self.div_euclid(&a,&b)?;
            let ns=self.sub(&s,&self.mul(&q,&u)?)?;
            let nt=self.sub(&t,&self.mul(&q,&v)?)?;
            (a,b)=(b,rem); (s,u)=(u,ns); (t,v)=(v,nt);
        }
        if self.add(&self.mul(&s,x)?,&self.mul(&t,y)?)? != a { return Err(Error::Certificate); }
        if !a.is_zero() {
            self.exact_ring(x,&a)?;
            self.exact_ring(y,&a)?;
        } else if !x.is_zero() || !y.is_zero() { return Err(Error::Certificate); }
        Ok((a,s,t))
    }
    fn content(self, col: &[R]) -> Res<R> {
        let mut g=R::zero();
        for x in col { g=self.gcd(&g,x)?.0; }
        if g.is_zero() { return Err(Error::ZeroDivisor); }
        for x in col { self.exact_ring(x,&g)?; }
        Ok(g)
    }
    fn primitive(self, col: &[R]) -> Res<(Vec<R>,BigInt)> {
        let g=self.content(col)?;
        let w=col.iter().map(|x|self.exact_ring(x,&g)).collect::<Res<Vec<_>>>()?;
        if self.norm(&self.content(&w)?)? != BigInt::one() { return Err(Error::Certificate); }
        Ok((w,self.norm(&g)?))
    }
    fn bareiss(self, k: &[Vec<R>]) -> Res<(Vec<Vec<R>>,Vec<BigInt>)> {
        let n=k.len();
        if n==0 || k.iter().any(|r|r.len()!=n) { return Err(Error::Certificate); }
        for i in 0..n { for j in 0..n {
            if self.conj(&k[i][j])? != k[j][i] { return Err(Error::Certificate); }
        }}
        let mut a=k.to_vec(); let mut prev=BigInt::one(); let mut deltas=Vec::new();
        for i in 0..n {
            let pivot=a[i][i].clone();
            if !pivot.b.is_zero() || !pivot.a.is_positive() || pivot.a.is_even() { return Err(Error::Certificate); }
            for j in i+1..n { for l in j..n {
                let num=self.sub(&self.mul(&pivot,&a[j][l])?,&self.mul(&a[j][i],&a[i][l])?)?;
                let value=self.exact_scalar(&num,&prev)?;
                a[j][l]=value.clone();
                if j!=l { a[l][j]=self.conj(&value)?; }
            }}
            prev=pivot.a;
            deltas.push(prev.clone());
        }
        Ok((a,deltas))
    }
    fn column(self, a: &[Vec<R>], d: &[BigInt], j: usize) -> Res<Vec<R>> {
        let mut v=vec![R::zero();d.len()];
        v[j]=R { a:if j==0 { BigInt::one() } else { d[j-1].clone() }, b:BigInt::zero() };
        for i in (0..j).rev() {
            let mut sum=R::zero();
            for l in i+1..=j { sum=self.add(&sum,&self.mul(&a[i][l],&v[l])?)?; }
            v[i]=self.exact_scalar(&self.sub(&R::zero(),&sum)?,&d[i])?;
        }
        Ok(v)
    }
    fn verify_column(self,k:&[Vec<R>],d:&[BigInt],j:usize,v:&[R]) -> Res<()> {
        if v.len()!=d.len() || v[j].b!=BigInt::zero() ||
           v[j].a!=(if j==0 { BigInt::one() } else { d[j-1].clone() }) ||
           v[j+1..].iter().any(|x|!x.is_zero()) { return Err(Error::Certificate); }
        for i in 0..=j {
            let mut sum=R::zero();
            for l in 0..=j { sum=self.add(&sum,&self.mul(&k[i][l],&v[l])?)?; }
            let expected=if i==j { R {a:d[j].clone(),b:BigInt::zero()} } else { R::zero() };
            if sum!=expected { return Err(Error::Certificate); }
        }
        Ok(())
    }
}


// Candidate generation only; not the frozen producer or target driver.
// Core copied from pinned src/lib.rs blob d310a94c22cf7c105c5f660e37a0a031d47523f3.
// The independent parent replay uses its own arithmetic.
use super::{Witness, Binding, Stop, WireError, HEADER, MAX_STREAM, DIM};
use std::io::Write;

const MATRIX_PAYLOAD: usize = 24 * 1024 * 1024;
#[derive(Debug, PartialEq, Eq)]
enum GenError { Arithmetic(Error), Wire(WireError), Shape, Io, MatrixCap }
impl From<Error> for GenError { fn from(e:Error)->Self { Self::Arithmetic(e) } }
impl From<WireError> for GenError { fn from(e:WireError)->Self { Self::Wire(e) } }
type GRes<T> = Result<T,GenError>;
fn from_parent(x:&super::R)->R { R{a:x.0.clone(),b:x.1.clone()} }
fn to_parent(x:R)->super::R { super::R(x.a,x.b) }
fn vec_parent(x:Vec<R>)->Vec<super::R> { x.into_iter().map(to_parent).collect() }
fn bytes(x:&R)->usize { ((x.a.bits()+7)/8+(x.b.bits()+7)/8) as usize }
fn cap_replace(total:&mut usize,old:usize,new:usize,budget:usize)->GRes<()> {
    let next=total.checked_sub(old).and_then(|x|x.checked_add(new)).ok_or(GenError::MatrixCap)?;
    if next>budget { return Err(GenError::MatrixCap); }
    *total=next; Ok(())
}
fn dot(c:Core,x:&[R],y:&[R])->Res<R> {
    if x.len()!=y.len() {return Err(Error::Certificate);}
    let mut s=R::zero(); for (a,b) in x.iter().zip(y) {s=c.add(&s,&c.mul(a,b)?)?;} Ok(s)
}
// Fold gcds with a full Bezout row, not just its norm. If g is a unit
// early, the remaining coefficients can be zero. The exact divisions
// and replay below still cover every coordinate.
fn content_witness(c:Core,v:&[R])->Res<(R,Vec<R>,Vec<R>)> {
    let mut g=R::zero(); let mut u=vec![R::zero();v.len()];
    for (i,x) in v.iter().enumerate() {
        if c.norm(&g)?==BigInt::one() {break;}
        let (next,s,t)=c.gcd(&g,x)?;
        for a in &mut u[..i] {*a=c.mul(a,&s)?;}
        u[i]=t; g=next;
    }
    if g.is_zero() {return Err(Error::ZeroDivisor);}
    let w=v.iter().map(|x|c.exact_ring(x,&g)).collect::<Res<Vec<_>>>()?;
    if dot(c,&u,&w)?!=R::one() {return Err(Error::Certificate);}
    Ok((g,w,u))
}
struct Generator<'a> {
    c:Core, b:&'a [Vec<super::R>], a:Vec<Vec<R>>, d:Vec<BigInt>,
    payload:usize,budget:usize
}
impl<'a> Generator<'a> {
    fn new(h:&[Vec<super::R>],b:&'a [Vec<super::R>],limit:u64,budget:usize)->GRes<Self> {
        let n=h.len();
        if n==0||n>DIM||b.len()!=n||h.iter().chain(b).any(|r|r.len()!=n)
           ||limit==0||limit>CORE||budget>MATRIX_PAYLOAD {return Err(GenError::Shape);}
        let c=Core{limit};
        for x in h.iter().chain(b).flatten() {
            c.check(x.0.clone(),"input")?; c.check(x.1.clone(),"input")?;
        }
        for i in 0..n {for j in 0..n {
            if c.conj(&from_parent(&h[i][j]))?!=from_parent(&h[j][i]) {return Err(GenError::Shape);}
        }}
        let mut a=vec![vec![R::zero();n];n]; let mut payload=0;
        // Only one H*B column at a time; retain upper triangle for backsolve.
        for j in 0..n {
            let mut hb=Vec::with_capacity(n);
            for row in h {
                let mut s=R::zero();
                for (x,br) in row.iter().zip(b) {s=c.add(&s,&c.mul(&from_parent(x),&from_parent(&br[j]))?)?;}
                hb.push(s);
            }
            for i in 0..=j {
                let mut s=R::zero();
                for (br,x) in b.iter().zip(&hb) {
                    s=c.add(&s,&c.mul(&c.conj(&from_parent(&br[i]))?,x)?)?;
                }
                cap_replace(&mut payload,0,bytes(&s),budget)?;
                a[i][j]=s;
            }
        }
        Ok(Self{c,b,a,d:Vec::with_capacity(n),payload,budget})
    }
    fn witness(&mut self)->GRes<Witness> {
        let j=self.d.len(); let c=self.c;
        if j>=self.a.len(){return Err(GenError::Shape);}
        let pivot=&self.a[j][j];
        // Preserve the frozen odd positive pivot restriction.
        if !pivot.b.is_zero()||!pivot.a.is_positive()||pivot.a.is_even(){return Err(Error::Certificate.into());}
        let delta=pivot.a.clone();
        self.d.push(delta.clone());
        let v=c.column(&self.a,&self.d,j)?;
        let (g,w,u)=content_witness(c,&v)?;
        let bw=self.b.iter().map(|row| {
            let br:Vec<R>=row[..=j].iter().map(from_parent).collect();
            dot(c,&br,&w)
        }).collect::<Res<Vec<_>>>()?;
        let (h,x,t)=content_witness(c,&bw)?;
        let prev=if j==0 {BigInt::one()} else {self.d[j-1].clone()};
        let degree=c.exact_i(&c.mul_i(&prev,&delta)?,&c.mul_i(&c.norm(&g)?,&c.norm(&h)?)?)?;
        Ok(Witness{delta,degree,v:vec_parent(v),g:to_parent(g),w:vec_parent(w),u:vec_parent(u),h:to_parent(h),x:vec_parent(x),t:vec_parent(t)})
    }
    // A row is emitted BEFORE advancing the suffix. If this update hits
    // the cap, the already-written prefix remains replayable.
    fn advance(&mut self)->GRes<()> {
        let i=self.d.len()-1; let n=self.a.len(); let c=self.c;
        let prev=if i==0 {BigInt::one()} else {self.d[i-1].clone()};
        let pivot=self.a[i][i].clone();
        for j in i+1..n {for l in j..n {
            let num=c.sub(&c.mul(&pivot,&self.a[j][l])?,
                &c.mul(&c.conj(&self.a[i][j])?,&self.a[i][l])?)?;
            let value=c.exact_scalar(&num,&prev)?;
            cap_replace(&mut self.payload,bytes(&self.a[j][l]),bytes(&value),self.budget)?;
            self.a[j][l]=value;
        }}
        Ok(())
    }
}
fn write_all(w:&mut impl Write,b:&[u8])->GRes<()> {w.write_all(b).map_err(|_|GenError::Io)}
fn censor_code(e:&GenError)->Option<u8> {
    match e {GenError::Arithmetic(Error::Cap{..})=>Some(1),
        GenError::Wire(WireError::Cap)=>Some(2),GenError::MatrixCap=>Some(4),_=>None}
}
// cap includes the two-byte terminal reservation. A complete marker uses
// one byte. An I/O error is not a valid typed censor, nor is a bad pivot.
fn generate(w:&mut impl Write,h:&[Vec<super::R>],b:&[Vec<super::R>],binding:&Binding,
            limit:u64,budget:usize,cap:usize)->GRes<Stop> {
    if cap<HEADER+2||cap>MAX_STREAM {return Err(GenError::Shape);}
    let n=h.len();
    write_all(w,&super::header(n,binding)?)?;
    let mut used=HEADER;
    let result=(||->GRes<()> {
        let mut g=Generator::new(h,b,limit,budget)?;
        for j in 1..=n {
            let row=super::encode_row(n,j,&g.witness()?)?;
            if row.len()>cap-used-2 {return Err(GenError::Wire(WireError::Cap));}
            write_all(w,&row)?; used+=row.len();
            g.advance()?;
        }
        Ok(())
    })();
    match result {
        Ok(())=>{write_all(w,&[2])?;Ok(Stop::Complete)}
        Err(e)=>match censor_code(&e) {
            Some(code)=>{write_all(w,&[3,code])?;Ok(Stop::Censored(code))}
            None=>Err(e)
        }
    }
}
#[test]
fn generated_matched_controls() {
    let h=super::diag(3,5); let b=super::diag(1,1);
    let binding=[[19;32];4]; let mut s=Vec::new();
    assert_eq!(generate(&mut s,&h,&b,&binding,CORE,MATRIX_PAYLOAD,MAX_STREAM),Ok(Stop::Complete));
    assert_eq!(super::replay(s.as_slice(),&h,&b,&binding,MAX_STREAM),
        super::Report{verified:2,outcome:Ok(Stop::Complete)});
    // Nonrational and nonunimodular original-content fixtures from the checker.
    let h=vec![vec![super::z(7),super::r(2,4)],vec![super::r(-2,-4),super::z(5)]];
    for b in [super::diag(1,1),super::diag(3,1)] {
        let mut s=Vec::new();
        assert_eq!(generate(&mut s,&h,&b,&binding,CORE,MATRIX_PAYLOAD,MAX_STREAM),Ok(Stop::Complete));
        assert_eq!(super::replay(s.as_slice(),&h,&b,&binding,MAX_STREAM),
            super::Report{verified:2,outcome:Ok(Stop::Complete)});
    }
}
#[test]
fn generated_censored_prefix_and_shape() {
    let h=super::diag(3,5); let b=super::diag(1,1); let binding=[[0;32];4];
    let mut all=Vec::new();
    generate(&mut all,&h,&b,&binding,CORE,MATRIX_PAYLOAD,MAX_STREAM).unwrap();
    let len=u32::from_be_bytes(all[HEADER+1..HEADER+5].try_into().unwrap()) as usize;
    let cap=HEADER+5+len+2;
    let mut s=Vec::new();
    assert_eq!(generate(&mut s,&h,&b,&binding,CORE,MATRIX_PAYLOAD,cap),Ok(Stop::Censored(2)));
    assert_eq!(super::replay(s.as_slice(),&h,&b,&binding,cap),
        super::Report{verified:1,outcome:Ok(Stop::Censored(2))});
    let mut s=Vec::new();
    assert_eq!(generate(&mut s,&h,&b,&binding,CORE,0,MAX_STREAM),Ok(Stop::Censored(4)));
    assert_eq!(super::replay(s.as_slice(),&h,&b,&binding,MAX_STREAM),
        super::Report{verified:0,outcome:Ok(Stop::Censored(4))});
    let mut s=Vec::new();
    assert_eq!(generate(&mut s,&h,&b,&binding,2,MATRIX_PAYLOAD,MAX_STREAM),Ok(Stop::Censored(1)));
    assert_eq!(super::replay(s.as_slice(),&h,&b,&binding,MAX_STREAM),
        super::Report{verified:0,outcome:Ok(Stop::Censored(1))});
    // Even pivot is outside the candidate's odd-frame contract, not resource censorship.
    let mut s=Vec::new();
    assert_eq!(generate(&mut s,&super::diag(2,5),&b,&binding,CORE,MATRIX_PAYLOAD,MAX_STREAM),
        Err(GenError::Arithmetic(Error::Certificate)));
}
