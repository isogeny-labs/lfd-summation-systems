//! Candidate only: exact arithmetic and deterministic synthetic controls.
//! No target loading, target execution, or timing claim in this crate.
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

#[cfg(test)]
mod tests {
    use super::*;
    const C:Core=Core{limit:CORE};
    fn z(a:i64)->R {R::small(a,0)}
    #[test]
    fn exhaustive_small_euclidean_and_bezout() {
        let mut count=0;
        for a in -3..=3 { for b in -3..=3 { for c in -3..=3 { for d in -3..=3 {
            let x=R::small(a,b);let y=R::small(c,d);
            if y.is_zero(){continue}
            let (q,r)=C.div_euclid(&x,&y).unwrap();
            assert_eq!(C.add(&C.mul(&q,&y).unwrap(),&r).unwrap(),x);
            assert!(C.norm(&r).unwrap()*16 <= C.norm(&y).unwrap()*11);
            C.gcd(&x,&y).unwrap();
            count+=1;
        }}}}
        assert_eq!(count,2352);
        // Half-integer quotient in the b coordinate; independent expected tie.
        let (q,_)=C.div_euclid(&R::small(0,1),&z(2)).unwrap();
        assert_eq!(q,R::small(0,1));
    }
    #[test]
    fn content_and_exact_division() {
        let g=R::small(1,2); // norm seven
        let col=vec![C.mul(&g,&z(2)).unwrap(),C.mul(&g,&z(3)).unwrap()];
        let (w,n)=C.primitive(&col).unwrap();
        assert_eq!(n,BigInt::from(7));
        assert_eq!(C.norm(&C.content(&w).unwrap()).unwrap(),BigInt::one());
        assert_eq!(C.exact_ring(&R::one(),&g),Err(Error::Division));
        assert_eq!(C.exact_scalar(&R::one(),&BigInt::zero()),Err(Error::ZeroDivisor));
    }
    #[test]
    fn independent_bareiss_controls() {
        let k=vec![vec![z(3),z(2)],vec![z(2),z(3)]];
        let (mut a,d)=C.bareiss(&k).unwrap();
        assert_eq!(d,vec![BigInt::from(3),BigInt::from(5)]);
        let v=C.column(&a,&d,1).unwrap();
        assert_eq!(v,vec![z(-2),z(3)]);
        C.verify_column(&k,&d,1,&v).unwrap();
        a[0][1]=z(4);
        let bad=C.column(&a,&d,1).unwrap();
        assert_eq!(C.verify_column(&k,&d,1,&bad),Err(Error::Certificate));
        let diag=vec![vec![z(3),z(0)],vec![z(0),z(5)]];
        let (a,d)=C.bareiss(&diag).unwrap();
        let v=C.column(&a,&d,1).unwrap();
        C.verify_column(&diag,&d,1,&v).unwrap();
        assert_eq!(C.primitive(&v).unwrap().1,BigInt::from(9));
        assert_eq!(C.bareiss(&[vec![z(2)]]),Err(Error::Certificate));
    }
    #[test]
    fn cap_is_not_certificate_failure() {
        let c=Core{limit:8};
        assert!(matches!(c.mul(&z(255),&z(255)),Err(Error::Cap{..})));
        let acc=Core{limit:ACCUMULATOR};
        let x=BigInt::one()<<131_072usize;
        assert!(matches!(C.check(x.clone(),"control"),Err(Error::Cap{..})));
        assert_eq!(acc.check(x.clone(),"control").unwrap(),x);
    }
}

#[derive(Debug, PartialEq, Eq)]
struct Degrees { raw: BigInt, coordinate: BigInt, original: BigInt }
impl Core {
    fn matvec(self, m:&[Vec<R>], v:&[R]) -> Res<Vec<R>> {
        if m.iter().any(|row|row.len()!=v.len()) { return Err(Error::Certificate); }
        m.iter().map(|row| {
            let mut sum=R::zero();
            for (a,b) in row.iter().zip(v) { sum=self.add(&sum,&self.mul(a,b)?)?; }
            Ok(sum)
        }).collect()
    }
    fn inner(self, x:&[R], y:&[R]) -> Res<R> {
        if x.len()!=y.len() { return Err(Error::Certificate); }
        let mut sum=R::zero();
        for (a,b) in x.iter().zip(y) { sum=self.add(&sum,&self.mul(&self.conj(a)?,b)?)?; }
        Ok(sum)
    }
    // Supplied determinants must be independently certified by caller.
    // This implementation does NOT yet have the target parser/custody or runtime meter.
    fn compare_frame(self,h:&[Vec<R>],b:&[Vec<R>],det_h:&BigInt,det_b:&R) -> Res<Degrees> {
        let n=h.len();
        if n==0 || b.len()!=n || h.iter().chain(b).any(|row|row.len()!=n) ||
            !det_h.is_positive() || det_h.is_even() { return Err(Error::Certificate); }
        for i in 0..n { for j in 0..n {
            if self.conj(&h[i][j])?!=h[j][i] { return Err(Error::Certificate); }
        }}
        let norm_b=self.norm(det_b)?;
        if !norm_b.is_positive() || norm_b.is_even() { return Err(Error::Certificate); }
        let cols=(0..n).map(|j|(0..n).map(|i|b[i][j].clone()).collect::<Vec<_>>()).collect::<Vec<_>>();
        let mut k=vec![vec![R::zero();n];n];
        for j in 0..n {
            let hb=self.matvec(h,&cols[j])?;
            for i in 0..n { k[i][j]=self.inner(&cols[i],&hb)?; }
        }
        for i in 0..n { for j in 0..n {
            if !k[i][j].b.is_even() || k[i][j].a.is_odd()!=(i==j) { return Err(Error::Certificate); }
        }}
        let (a,d)=self.bareiss(&k)?;
        if d[n-1]!=self.mul_i(det_h,&norm_b)? { return Err(Error::Certificate); }
        let acc=Core{limit:ACCUMULATOR};
        let mut out=Degrees{raw:BigInt::one(),coordinate:BigInt::one(),original:BigInt::one()};
        let mut norm_det_z_num=norm_b.clone();
        let mut norm_det_z_den=BigInt::one();
        for j in 0..n {
            let prev=if j==0 {BigInt::one()} else {d[j-1].clone()};
            let v=self.column(&a,&d,j)?;
            self.verify_column(&k,&d,j,&v)?;
            let raw=self.mul_i(&prev,&d[j])?;
            let (w,ng)=self.primitive(&v)?;
            if !ng.is_positive() || ng.is_even() { return Err(Error::Certificate); }
            let coord=self.exact_i(&raw,&ng)?;
            let bw=self.matvec(b,&w)?;
            let h_g=self.content(&bw)?;
            self.exact_ring(det_b,&h_g)?;
            let (z,nh)=self.primitive(&bw)?;
            if !nh.is_positive() || nh.is_even() ||
               (norm_b.is_one() && !nh.is_one()) { return Err(Error::Certificate); }
            let orig=self.exact_i(&coord,&nh)?;
            if self.inner(&z,&self.matvec(h,&z)?)? != (R{a:orig.clone(),b:BigInt::zero()}) { return Err(Error::Certificate); }
            out.raw=acc.mul_i(&out.raw,&raw)?;
            out.coordinate=acc.mul_i(&out.coordinate,&coord)?;
            out.original=acc.mul_i(&out.original,&orig)?;
            norm_det_z_num=acc.mul_i(&norm_det_z_num,&self.mul_i(&prev,&prev)?)?;
            norm_det_z_den=acc.mul_i(&norm_det_z_den,&self.mul_i(&ng,&nh)?)?;
        }
        let norm_det_z=acc.exact_i(&norm_det_z_num,&norm_det_z_den)?;
        if acc.mul_i(det_h,&norm_det_z)?!=out.original { return Err(Error::Certificate); }
        Ok(out)
    }
}
#[cfg(test)]
mod frame_controls {
    use super::*;
    const C:Core=Core{limit:CORE};
    fn z(a:i64)->R {R::small(a,0)}
    fn id()->Vec<Vec<R>> {vec![vec![z(1),z(0)],vec![z(0),z(1)]]}
    #[test]
    fn all_three_degrees() {
        assert_eq!(C.compare_frame(&id(),&id(),&1.into(),&z(1)).unwrap(),
            Degrees{raw:1.into(),coordinate:1.into(),original:1.into()});
        let h=vec![vec![z(3),z(0)],vec![z(0),z(5)]];
        assert_eq!(C.compare_frame(&h,&id(),&15.into(),&z(1)).unwrap(),
            Degrees{raw:135.into(),coordinate:15.into(),original:15.into()});
        let h=vec![vec![z(2),z(1)],vec![z(1),z(2)]];
        let beta=R::small(-1,-1);let alpha=R::small(0,1);
        let b=vec![vec![beta.clone(),alpha.clone()],vec![alpha,beta]];
        let det_b=R::small(1,2);
        assert_eq!(C.compare_frame(&h,&b,&3.into(),&det_b).unwrap(),
            Degrees{raw:525.into(),coordinate:525.into(),original:75.into()});
        assert_eq!(C.compare_frame(&h,&b,&3.into(),&z(1)),Err(Error::Certificate));
    }
}
