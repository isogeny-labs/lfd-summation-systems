//! Separate candidate witness replay; not part of the frozen --lib driver.
//! Only in-memory, source-bound deterministic fixtures. No receipt parser or target admission.
use num_bigint::BigInt;
use num_traits::{One, Zero, Signed};

const LIMIT: u64 = 131_072;
const DIM: usize = 130;
#[derive(Debug, PartialEq, Eq)]
enum Error { Shape, Cap, Minor, Content, Degree }
type Res<T> = Result<T, Error>;
#[derive(Clone, Debug, PartialEq, Eq)]
struct R(BigInt, BigInt); // alpha^2 + alpha + 2 = 0
fn z(a: i64) -> R { r(a, 0) }
fn r(a: i64, b: i64) -> R { R(a.into(), b.into()) }
fn checked(x: BigInt) -> Res<BigInt> {
    if x.bits() > LIMIT { Err(Error::Cap) } else { Ok(x) }
}
fn mul_i(a: &BigInt, b: &BigInt) -> Res<BigInt> {
    if !a.is_zero() && !b.is_zero() &&
        a.bits().saturating_add(b.bits()).saturating_sub(1) > LIMIT {
        return Err(Error::Cap);
    }
    checked(a*b)
}
impl R {
    fn check(&self) -> Res<()> {
        if self.0.bits().max(self.1.bits()) > LIMIT { Err(Error::Cap) } else { Ok(()) }
    }
    fn add(&self, y: &R) -> Res<R> {
        Ok(R(checked(&self.0+&y.0)?, checked(&self.1+&y.1)?))
    }
    fn conj(&self) -> Res<R> {
        Ok(R(checked(&self.0-&self.1)?, checked(-&self.1)?))
    }
    fn mul(&self, y: &R) -> Res<R> {
        let ac=mul_i(&self.0,&y.0)?;
        let bd=mul_i(&self.1,&y.1)?;
        let ad=mul_i(&self.0,&y.1)?;
        let bc=mul_i(&self.1,&y.0)?;
        let two_bd=checked(&bd+&bd)?;
        Ok(R(checked(ac-two_bd)?, checked(checked(ad+bc)?-bd)?))
    }
    fn norm(&self) -> Res<BigInt> {
        let t=self.mul(&self.conj()?)?;
        if !t.1.is_zero() || !t.0.is_positive() { return Err(Error::Content); }
        Ok(t.0)
    }
}
fn dot(x: &[R], y: &[R], hermitian: bool) -> Res<R> {
    if x.len()!=y.len() { return Err(Error::Shape); }
    let mut s=z(0);
    for (a,b) in x.iter().zip(y) {
        let a=if hermitian { a.conj()? } else { a.clone() };
        s=s.add(&a.mul(b)?)?;
    }
    Ok(s)
}
fn mv(m: &[Vec<R>], x: &[R]) -> Res<Vec<R>> {
    m.iter().map(|row|dot(row,x,false)).collect()
}
#[derive(Clone)]
struct Witness {
    delta: BigInt,
    v: Vec<R>, // supported prefix only
    g: R,
    w: Vec<R>, // v/g
    u: Vec<R>, // non-Hermitian Bezout row
    h: R,
    x: Vec<R>, // B*w/h, full original lattice
    t: Vec<R>, // non-Hermitian Bezout row
    degree: BigInt,
}
// Returns exact verified prefix length ONLY, not target acceptance. Caller must
// bind inputs, certify determinants, validate stream custody and enforce process caps.
fn verify(h: &[Vec<R>], b: &[Vec<R>], ws: &[Witness]) -> Res<usize> {
    let n=h.len();
    if n==0 || n>DIM || b.len()!=n || ws.len()>n ||
        h.iter().chain(b).any(|row|row.len()!=n) { return Err(Error::Shape); }
    for a in h.iter().chain(b).flatten() { a.check()?; }
    for i in 0..n { for j in 0..n {
        if h[i][j].conj()?!=h[j][i] { return Err(Error::Shape); }
    }}
    let mut prev=BigInt::one();
    for (j,c) in ws.iter().enumerate() {
        let p=j+1;
        if c.v.len()!=p || c.w.len()!=p || c.u.len()!=p ||
            c.x.len()!=n || c.t.len()!=n { return Err(Error::Shape); }
        for a in c.v.iter().chain(&c.w).chain(&c.u).chain(&c.x).chain(&c.t)
            .chain([&c.g,&c.h]) { a.check()?; }
        if c.delta.bits().max(c.degree.bits())>LIMIT { return Err(Error::Cap); }
        if !c.delta.is_positive() || !c.degree.is_positive() ||
            c.v[j]!=R(prev.clone(),BigInt::zero()) { return Err(Error::Minor); }
        // Compute B*v and H*B*v; then each row of B^* gives the exact prefix
        // equation. No Bareiss or trusted precomputed K.
        let bv: Vec<R>=b.iter().map(|row|dot(&row[..p],&c.v,false)).collect::<Res<_>>()?;
        let hbv=mv(h,&bv)?;
        for i in 0..p {
            let bi: Vec<R>=b.iter().map(|row|row[i].clone()).collect();
            let expected=if i==j { R(c.delta.clone(),BigInt::zero()) } else { z(0) };
            if dot(&bi,&hbv,true)?!=expected { return Err(Error::Minor); }
        }
        for i in 0..p {
            if c.g.mul(&c.w[i])?!=c.v[i] { return Err(Error::Content); }
        }
        if dot(&c.u,&c.w,false)?!=z(1) { return Err(Error::Content); }
        let bw: Vec<R>=b.iter().map(|row|dot(&row[..p],&c.w,false)).collect::<Res<_>>()?;
        for i in 0..n {
            if c.h.mul(&c.x[i])?!=bw[i] { return Err(Error::Content); }
        }
        if dot(&c.t,&c.x,false)?!=z(1) { return Err(Error::Content); }
        let ng=c.g.norm()?;
        let nh=c.h.norm()?;
        if mul_i(&mul_i(&c.degree,&ng)?,&nh)?!=mul_i(&prev,&c.delta)? ||
            dot(&c.x,&mv(h,&c.x)?,true)?!=R(c.degree.clone(),BigInt::zero()) {
            return Err(Error::Degree);
        }
        prev=c.delta.clone();
    }
    Ok(ws.len())
}
fn diag(a:i64,b:i64)->Vec<Vec<R>> { vec![vec![z(a),z(0)],vec![z(0),z(b)]] }
fn first(delta:i64,h:i64,degree:i64)->Witness {
    Witness{delta:delta.into(),v:vec![z(1)],g:z(1),w:vec![z(1)],u:vec![z(1)],
        h:z(h),x:vec![z(1),z(0)],t:vec![z(1),z(0)],degree:degree.into()}
}
fn second(delta:i64,prev:i64,degree:i64)->Witness {
    Witness{delta:delta.into(),v:vec![z(0),z(prev)],g:z(prev),w:vec![z(0),z(1)],
        u:vec![z(0),z(1)],h:z(1),x:vec![z(0),z(1)],t:vec![z(0),z(1)],
        degree:degree.into()}
}
#[test]
fn scalar_false_positives() {
    let h=diag(3,5); let b=diag(1,1);
    let ok=vec![first(3,1,3),second(15,3,5)];
    assert_eq!(verify(&h,&b,&ok),Ok(2));
    assert_eq!(verify(&h,&b,&ok[..1]),Ok(1));
    let bad=vec![first(5,1,5),second(15,5,3)];
    assert_eq!(verify(&h,&b,&bad),Err(Error::Minor));
    let mut bad=ok.clone();
    bad[1].g=z(1); bad[1].w=vec![z(0),z(3)];
    bad[1].x=vec![z(0),z(3)]; bad[1].degree=45.into();
    assert_eq!(verify(&h,&b,&bad),Err(Error::Content));
}
#[test]
fn nonrational_and_wrong_conjugation() {
    let h=vec![vec![z(7),r(2,4)],vec![r(-2,-4),z(5)]];
    let w=Witness{delta:7.into(),v:vec![r(-2,-4),z(7)],g:r(1,2),
        w:vec![z(-2),r(-1,-2)],u:vec![r(0,1),z(-1)],h:z(1),
        x:vec![z(-2),r(-1,-2)],t:vec![r(0,1),z(-1)],degree:7.into()};
    let mut ws=vec![first(7,1,7),w];
    assert_eq!(verify(&h,&diag(1,1),&ws),Ok(2));
    ws[1].u[0]=r(-1,-1);
    assert_eq!(verify(&h,&diag(1,1),&ws),Err(Error::Content));
}
#[test]
fn direct_nonunimodular_original_content() {
    let h=diag(3,5); let b=diag(3,1);
    let mut ws=vec![first(27,3,3),second(135,27,5)];
    assert_eq!(verify(&h,&b,&ws),Ok(2));
    ws[0].h=z(1); ws[0].x=vec![z(3),z(0)]; ws[0].degree=27.into();
    assert_eq!(verify(&h,&b,&ws),Err(Error::Content));
}
#[test]
fn malformed_degree_and_cap() {
    let h=diag(3,5); let b=diag(1,1);
    let mut w=first(3,1,3);
    w.degree=5.into();
    assert_eq!(verify(&h,&b,&[w.clone()]),Err(Error::Degree));
    w.t.clear();
    assert_eq!(verify(&h,&b,&[w.clone()]),Err(Error::Shape));
    w.t=vec![z(1),z(0)]; w.delta=BigInt::one()<<LIMIT as usize;
    assert_eq!(verify(&h,&b,&[w]),Err(Error::Cap));
}
