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


// Append-only receipt candidate. The qualified aggregate comparator above is
// intentionally unchanged and is used as a matched control.
#[cfg(test)]
mod streamed_receipts {
    use super::*;
    use std::io::{self, Write};

    #[derive(Debug)]
    enum Cause { Arithmetic(Error), Output(io::Error) }
    impl From<Error> for Cause { fn from(e:Error)->Self { Self::Arithmetic(e) } }
    impl From<io::Error> for Cause { fn from(e:io::Error)->Self { Self::Output(e) } }

    #[derive(Debug)]
    pub(super) struct Stop { phase:&'static str, completed:usize, cause:Cause, stop_flushed:bool }

    fn line(out:&mut impl Write, s:&str)->io::Result<()> {
        out.write_all(s.as_bytes())?;
        out.write_all(b"\n")?;
        out.flush()
    }
    fn normalize(c:Core,v:&[R])->Res<(Vec<R>,R,BigInt)> {
        let g=c.content(v)?;
        let w=v.iter().map(|x|c.exact_ring(x,&g)).collect::<Res<Vec<_>>>()?;
        if c.norm(&c.content(&w)?)? != BigInt::one() { return Err(Error::Certificate); }
        let ng=c.norm(&g)?;
        if !ng.is_positive() || ng.is_even() { return Err(Error::Certificate); }
        Ok((w,g,ng))
    }

    // One newline-terminated column receipt is emitted only AFTER all checks
    // and prospective accumulator updates pass. No prefix is a full result.
    // The caller must bind the input hashes, arm and actual resource status.
    pub(super) fn compare(c:Core,acc:Core,h:&[Vec<R>],b:&[Vec<R>],det_h:&BigInt,det_b:&R,
               out:&mut impl Write)->Result<Degrees,Stop> {
        let mut phase="input";
        let mut completed=0usize;
        let run=(|| -> Result<Degrees,Cause> {
            let n=h.len();
            line(out,&format!("BEGIN n={} core={} accumulator={}",n,c.limit,acc.limit))?;
            if n==0 || b.len()!=n || h.iter().chain(b).any(|r|r.len()!=n) ||
                !det_h.is_positive() || det_h.is_even() { return Err(Error::Certificate.into()); }
            for i in 0..n { for j in 0..n {
                if c.conj(&h[i][j])?!=h[j][i] {return Err(Error::Certificate.into());}
            }}
            let nb=c.norm(det_b)?;
            if !nb.is_positive() || nb.is_even() {return Err(Error::Certificate.into());}
            phase="gram";
            line(out,"PHASE gram")?;
            let cols=(0..n).map(|j|(0..n).map(|i|b[i][j].clone()).collect::<Vec<_>>()).collect::<Vec<_>>();
            let mut k=vec![vec![R::zero();n];n];
            for j in 0..n {
                let hb=c.matvec(h,&cols[j])?;
                for i in 0..n { k[i][j]=c.inner(&cols[i],&hb)?; }
            }
            for i in 0..n {for j in 0..n {
                if !k[i][j].b.is_even() || k[i][j].a.is_odd()!=(i==j) {
                    return Err(Error::Certificate.into());
                }
            }}
            phase="bareiss";
            line(out,"PHASE bareiss")?;
            let (a,d)=c.bareiss(&k)?;
            if d[n-1]!=c.mul_i(det_h,&nb)? {return Err(Error::Certificate.into());}
            let mut totals=Degrees{raw:BigInt::one(),coordinate:BigInt::one(),original:BigInt::one()};
            let mut num=nb.clone();
            let mut den=BigInt::one();
            for j in 0..n {
                phase="column";
                line(out,&format!("PHASE column j={}",j+1))?;
                let prev=if j==0 {BigInt::one()} else {d[j-1].clone()};
                let v=c.column(&a,&d,j)?;
                c.verify_column(&k,&d,j,&v)?;
                let raw=c.mul_i(&prev,&d[j])?;
                phase="coordinate-content";
                let (w,g,ng)=normalize(c,&v)?;
                let coord=c.exact_i(&raw,&ng)?;
                phase="original-content";
                let bw=c.matvec(b,&w)?;
                let (z,hg,nh)=normalize(c,&bw)?;
                c.exact_ring(det_b,&hg)?;
                if nb.is_one() && !nh.is_one() {return Err(Error::Certificate.into());}
                let orig=c.exact_i(&coord,&nh)?;
                phase="original-norm";
                if c.inner(&z,&c.matvec(h,&z)?)? != (R{a:orig.clone(),b:BigInt::zero()}) {
                    return Err(Error::Certificate.into());
                }
                phase="accumulator";
                let next=Degrees{raw:acc.mul_i(&totals.raw,&raw)?,
                    coordinate:acc.mul_i(&totals.coordinate,&coord)?,
                    original:acc.mul_i(&totals.original,&orig)?};
                let next_num=acc.mul_i(&num,&c.mul_i(&prev,&prev)?)?;
                let next_den=acc.mul_i(&den,&c.mul_i(&ng,&nh)?)?;
                phase="column-output";
                line(out,&format!("COLUMN j={} prev={} delta={} g_a={} g_b={} ng={} h_a={} h_b={} nh={} raw={} coordinate={} original={}",
                    j+1,prev,d[j],g.a,g.b,ng,hg.a,hg.b,nh,raw,coord,orig))?;
                totals=next;num=next_num;den=next_den;completed+=1;
            }
            phase="global-determinant";
            let nz=acc.exact_i(&num,&den)?;
            if acc.mul_i(det_h,&nz)?!=totals.original {return Err(Error::Certificate.into());}
            phase="terminal-output";
            line(out,&format!("COMPLETE n={} raw={} coordinate={} original={} norm_det_z={}",
                n,totals.raw,totals.coordinate,totals.original,nz))?;
            Ok(totals)
        })();
        match run {
            Ok(v)=>Ok(v),
            Err(cause)=>{
                // After an output failure the stream may have a torn line;
                // do not append a misleading STOP onto that partial record.
                let stop_flushed=if matches!(&cause,Cause::Output(_)) {false} else {
                    line(out,&format!("STOP phase={} completed={} cause={:?}",phase,completed,cause)).is_ok()
                };
                Err(Stop{phase,completed,cause,stop_flushed})
            }
        }
    }

    const C:Core=Core{limit:CORE};
    const A:Core=Core{limit:ACCUMULATOR};
    fn z(a:i64)->R {R::small(a,0)}
    fn id()->Vec<Vec<R>> {vec![vec![z(1),z(0)],vec![z(0),z(1)]]}

    #[test]
    fn streamed_nonrational_and_matched_products() {
        // Frozen #407: gamma=1+2 alpha, norm seven, conjugate=-gamma.
        let h=vec![vec![z(7),R::small(2,4)],vec![R::small(-2,-4),z(5)]];
        let b=id();
        let mut log=Vec::new();
        let got=compare(C,A,&h,&b,&7.into(),&z(1),&mut log).unwrap();
        assert_eq!(got,Degrees{raw:343.into(),coordinate:49.into(),original:49.into()});
        assert_eq!(got,C.compare_frame(&h,&b,&7.into(),&z(1)).unwrap());
        let log=String::from_utf8(log).unwrap();
        assert_eq!(log.lines().filter(|l|l.starts_with("COLUMN ")).count(),2);
        assert!(log.lines().any(|l|l.starts_with("COLUMN j=2 ") &&
            l.contains(" ng=7 ") && l.ends_with("raw=49 coordinate=7 original=7")));
        assert!(log.ends_with("COMPLETE n=2 raw=343 coordinate=49 original=49 norm_det_z=7\n"));
        println!("{}",log);
        // Frozen #415 direct-lift fixture, not an actual target.
        let h=vec![vec![z(2),z(1)],vec![z(1),z(2)]];
        let b=vec![vec![R::small(-1,-1),R::small(0,1)],vec![R::small(0,1),R::small(-1,-1)]];
        let mut log=Vec::new();
        let got=compare(C,A,&h,&b,&3.into(),&R::small(1,2),&mut log).unwrap();
        assert_eq!(got,Degrees{raw:525.into(),coordinate:525.into(),original:75.into()});
        assert_eq!(got,C.compare_frame(&h,&b,&3.into(),&R::small(1,2)).unwrap());
        println!("{}",String::from_utf8(log).unwrap());
    }

    #[test]
    fn streamed_cap_preserves_only_committed_prefix() {
        let h=vec![vec![z(3),z(0)],vec![z(0),z(5)]];
        let mut log=Vec::new();
        // First degree 3 fits; second prospective raw product 135 does not.
        let e=compare(C,Core{limit:7},&h,&id(),&15.into(),&z(1),&mut log).unwrap_err();
        assert_eq!(e.completed,1);assert_eq!(e.phase,"accumulator");
        assert!(matches!(e.cause,Cause::Arithmetic(Error::Cap{..})));
        assert!(e.stop_flushed);
        let log=String::from_utf8(log).unwrap();
        assert_eq!(log.lines().filter(|l|l.starts_with("COLUMN ")).count(),1);
        assert!(!log.contains("COMPLETE "));
        assert!(log.contains("STOP phase=accumulator completed=1 cause=Arithmetic(Cap"));
        println!("{}",log);
        let mut log=Vec::new();
        let e=compare(C,A,&h,&id(),&13.into(),&z(1),&mut log).unwrap_err();
        assert_eq!(e.completed,0);assert_eq!(e.phase,"bareiss");
        assert!(matches!(e.cause,Cause::Arithmetic(Error::Certificate)));
        assert!(e.stop_flushed);
    }

    #[test]
    fn streamed_output_failure_is_not_scientific_failure() {
        struct NoOutput;
        impl Write for NoOutput {
            fn write(&mut self,_:&[u8])->io::Result<usize> {
                Err(io::Error::new(io::ErrorKind::BrokenPipe,"matched output failure"))
            }
            fn flush(&mut self)->io::Result<()> {Ok(())}
        }
        let e=compare(C,A,&id(),&id(),&1.into(),&z(1),&mut NoOutput).unwrap_err();
        assert_eq!(e.completed,0);
        assert!(!e.stop_flushed);
        match e.cause {Cause::Output(err)=>assert_eq!(err.kind(),io::ErrorKind::BrokenPipe),_=>panic!("wrong failure type")}
    }
}


// Receipt consumer, deliberately independent of producer state and arithmetic.
// A prefix is evidence of reported scalar checks, not a vector/Bezout proof.
// Use only dedicated raw receipt bytes, never a mixed cargo test stdout log.
#[cfg(test)]
mod receipt_recovery {
    use super::*;
    #[derive(Debug, PartialEq, Eq)]
    pub(super) enum Terminal { None, Stop, Complete }
    #[derive(Debug, PartialEq, Eq)]
    pub(super) enum Outcome { Qualified, CensoredOrInterrupted, Unqualified }
    #[derive(Debug, PartialEq, Eq)]
    pub(super) struct Prefix {
        pub(super) columns: usize,
        pub(super) terminal: Terminal,
        pub(super) torn_bytes: usize,
        pub(super) degrees: Degrees,
        pub(super) outcome: Outcome,
    }
    // Canonical decimal syntax and bounded integer sizes. For preparse memory,
    // a b-bit integer cannot have more than b+1 decimal characters (loose).
    fn integer(s:&str, bits:u64)->Option<BigInt> {
        let digits=s.strip_prefix('-').unwrap_or(s);
        if digits.is_empty() || digits.len() as u64 > bits+1 ||
            !digits.bytes().all(|b|b.is_ascii_digit()) ||
            (digits.len()>1 && digits.starts_with('0')) || s=="-0" { return None; }
        let x=s.parse::<BigInt>().ok()?;
        if x.bits()>bits {return None}
        Some(x)
    }
    fn fields<'a>(line:&'a str, tag:&str, keys:&[&str])->Option<Vec<&'a str>> {
        let mut it=line.split(' ');
        if it.next()?!=tag {return None}
        let v=keys.iter().map(|k| {
            let (a,b)=it.next()?.split_once('=')?;
            if a!=*k || b.is_empty() {return None} Some(b)
        }).collect::<Option<Vec<_>>>()?;
        if it.next().is_some(){return None}
        Some(v)
    }
    fn multiply(a:&BigInt,b:&BigInt,cap:u64)->Option<BigInt>{
        if a.bits().saturating_add(b.bits())>cap.saturating_add(1){return None}
        let p=a*b;
        if p.bits()>cap {return None}
        Some(p)
    }
    fn norm(a:&BigInt,b:&BigInt)->BigInt {a*a-a*b+2*b*b}

    // det_h/det_b_norm and caps must come from a separately hash-bound
    // manifest, never be inferred from the receipt. Status is the external
    // harness status; None is missing, not success. 137 is not proof of OOM.
    pub(super) fn recover(bytes:&[u8],n:usize,core:u64,acc:u64,det_h:&BigInt,
               det_b_norm:&BigInt,status:Option<i32>)->Option<Prefix>{
        if n==0 || n>130 || core==0 || core>131072 || acc==0 || acc>8388608 ||
           !det_h.is_positive() || det_h.is_even() || !det_b_norm.is_positive() ||
           det_b_norm.is_even() {return None}
        let end=bytes.iter().rposition(|b|*b==b'\n').map_or(0,|i|i+1);
        let torn_bytes=bytes.len()-end;
        let data=std::str::from_utf8(&bytes[..end]).ok()?;
        let mut count=0usize;
        let mut stage=0u8; // 0 begin, 1 input, 2 gram, 3 bareiss/ready, 4 column
        let mut terminal=Terminal::None;
        let mut totals=Degrees{raw:1.into(),coordinate:1.into(),original:1.into()};
        let mut prev=BigInt::one();
        let mut num=det_b_norm.clone();
        let mut den=BigInt::one();
        for line in data.split_terminator('\n'){
            if terminal!=Terminal::None {return None}
            if stage==0 {
                if fields(line,"BEGIN",&["n","core","accumulator"])? !=
                    vec![n.to_string(),core.to_string(),acc.to_string()] {return None}
                stage=1;
            } else if line=="PHASE gram" && stage==1 {stage=2;}
            else if line=="PHASE bareiss" && stage==2 {stage=3;}
            else if line.starts_with("PHASE column ") && stage==3 && count<n {
                if line!=format!("PHASE column j={}",count+1){return None}
                stage=4;
            } else if line.starts_with("COLUMN ") && stage==4 && count<n {
                let f=fields(line,"COLUMN",&["j","prev","delta","g_a","g_b","ng","h_a","h_b","nh","raw","coordinate","original"])?;
                if f[0]!= (count+1).to_string(){return None}
                let x=f[1..].iter().map(|s|integer(s,core)).collect::<Option<Vec<_>>>()?;
                let (p,d,ga,gb,ng,ha,hb,nh,raw,coord,orig)=(&x[0],&x[1],&x[2],&x[3],&x[4],&x[5],&x[6],&x[7],&x[8],&x[9],&x[10]);
                if p!=&prev || [d,ng,nh,raw,coord,orig].iter().any(|v|!v.is_positive()||v.is_even()) ||
                    norm(ga,gb)!=*ng || norm(ha,hb)!=*nh ||
                    p*d!=*raw || coord*ng!=*raw || orig*nh!=*coord ||
                    det_b_norm % nh != BigInt::zero() {return None}
                totals.raw=multiply(&totals.raw,raw,acc)?;
                totals.coordinate=multiply(&totals.coordinate,coord,acc)?;
                totals.original=multiply(&totals.original,orig,acc)?;
                num=multiply(&num,&multiply(p,p,core)?,acc)?;
                den=multiply(&den,&multiply(ng,nh,core)?,acc)?;
                prev=d.clone();count+=1;stage=3;
            } else if line.starts_with("COMPLETE ") && stage==3 && count==n {
                let f=fields(line,"COMPLETE",&["n","raw","coordinate","original","norm_det_z"])?;
                if f[0]!=n.to_string() || prev!=det_h*det_b_norm {return None}
                let x=f[1..].iter().map(|s|integer(s,acc)).collect::<Option<Vec<_>>>()?;
                if x[0]!=totals.raw || x[1]!=totals.coordinate || x[2]!=totals.original ||
                    !x[3].is_positive() || multiply(&x[3],&den,acc)?!=num ||
                    multiply(det_h,&x[3],acc)?!=totals.original {return None}
                terminal=Terminal::Complete;
            } else if let Some(rest)=line.strip_prefix("STOP phase="){
                let (phase,rest)=rest.split_once(" completed=")?;
                let (c,cause)=rest.split_once(" cause=")?;
                if c!=count.to_string() {return None}
                let valid_phase=match stage {
                    1=>phase=="input",
                    2=>phase=="gram",
                    3 if count==n=>phase=="global-determinant",
                    3 if count==0=>phase=="bareiss",
                    4=>matches!(phase,"column"|"coordinate-content"|"original-content"|"original-norm"|"accumulator"),
                    _=>false,
                };
                if !valid_phase || !cause.starts_with("Arithmetic(") || !cause.ends_with(')'){return None}
                terminal=Terminal::Stop;
            } else {return None}
        }
        // A complete line is not enough: no trailing bytes, all n columns,
        // terminal/global checks and known successful status are necessary.
        // An external kill may leave all n columns without a COMPLETE record.
        let outcome=if terminal==Terminal::Complete && torn_bytes==0 && status==Some(0) {
            Outcome::Qualified
        } else if terminal==Terminal::None && matches!(status,Some(124)|Some(137)|Some(143)|None) {
            Outcome::CensoredOrInterrupted
        } else {Outcome::Unqualified};
        Some(Prefix{columns:count,terminal,torn_bytes,degrees:totals,outcome})
    }
    const FIX:&str=concat!(
        "BEGIN n=2 core=131072 accumulator=8388608\n",
        "PHASE gram\nPHASE bareiss\nPHASE column j=1\n",
        "COLUMN j=1 prev=1 delta=5 g_a=1 g_b=0 ng=1 h_a=1 h_b=0 nh=1 raw=5 coordinate=5 original=5\n",
        "PHASE column j=2\n",
        "COLUMN j=2 prev=5 delta=21 g_a=-1 g_b=0 ng=1 h_a=1 h_b=2 nh=7 raw=105 coordinate=105 original=15\n",
        "COMPLETE n=2 raw=525 coordinate=525 original=75 norm_det_z=25\n");
    fn parse(s:&[u8],status:Option<i32>)->Option<Prefix>{
        recover(s,2,131072,8388608,&3.into(),&7.into(),status)
    }
    #[test]
    fn recovery_every_byte_boundary_and_status(){
        let b=FIX.as_bytes();
        for i in 0..b.len(){
            let p=parse(&b[..i],Some(124)).unwrap();
            assert_ne!(p.outcome,Outcome::Qualified);
            let end=b[..i].iter().rposition(|x|*x==b'\n').map_or(0,|j|j+1);
            assert_eq!(p.torn_bytes,i-end);
            assert_eq!(p.columns,std::str::from_utf8(&b[..end]).unwrap().lines().filter(|s|s.starts_with("COLUMN ")).count());
        }
        let p=parse(b,Some(0)).unwrap();
        assert_eq!(p.outcome,Outcome::Qualified);
        assert_eq!(p.degrees,Degrees{raw:525.into(),coordinate:525.into(),original:75.into()});
        for s in [None,Some(124),Some(137),Some(143),Some(101)]{
            assert_ne!(parse(b,s).unwrap().outcome,Outcome::Qualified);
        }
        let tail=format!("{}X",FIX);
        assert_ne!(parse(tail.as_bytes(),Some(0)).unwrap().outcome,Outcome::Qualified);
    }
    #[test]
    fn recovery_rejects_corrupted_complete_records(){
        for (old,new) in [("j=2 prev=5","j=1 prev=5"),("delta=21","delta=23"),
            ("h_b=2 nh=7","h_b=3 nh=7"),("original=15\n","original=16\n"),
            ("norm_det_z=25","norm_det_z=24"),("PHASE gram\n","PHASE bareiss\n"),
            ("prev=5","prev=05"),("raw=525","raw=526")]{
            assert!(parse(FIX.replace(old,new).as_bytes(),Some(0)).is_none(),"{old}");
        }
        let extra=format!("{}PHASE gram\n",FIX);
        assert!(parse(extra.as_bytes(),Some(0)).is_none());
        let prefix=FIX.split("COMPLETE").next().unwrap();
        assert_eq!(parse(prefix.as_bytes(),Some(124)).unwrap().columns,2);
        assert_ne!(parse(prefix.as_bytes(),Some(0)).unwrap().outcome,Outcome::Qualified);
    }
    #[test]
    fn recovery_internal_stop_is_not_success(){
        let prefix=FIX.split("COLUMN j=2").next().unwrap();
        let stop=format!("{}STOP phase=accumulator completed=1 cause=Arithmetic(Cap {{ stage: \"integer multiply\", bits: 8, limit: 7 }})\n",prefix);
        let p=parse(stop.as_bytes(),Some(101)).unwrap();
        assert_eq!(p.columns,1);
        assert_eq!(p.terminal,Terminal::Stop);
        assert_eq!(p.outcome,Outcome::Unqualified);
        assert!(parse(stop.replace("completed=1","completed=2").as_bytes(),Some(101)).is_none());
        assert!(parse(stop.replace("phase=accumulator","phase=gram").as_bytes(),Some(101)).is_none());
    }
}


// Target binding and roundtrip qualification. Actual arms stay ignored until
// a separately pinned outer harness is reviewed and qualified.
#[cfg(test)]
mod target_driver {
    use super::*;
    use super::{streamed_receipts,receipt_recovery};
    use std::io::{Read,Write};
    use std::fs::File;
    use std::path::Path;
    use std::process::{Command,Stdio};
    const N:usize=130;
    const H_LEN:usize=4_052_012;
    const H_SHA:&str="e01ecb571710b79dff8ee11033ad5c3218b5aaebe0b24c3131ed4b3655f6a452";
    const CRT:&str=include_str!("../../2026-12-04-jacobian-target-crt-matrices.txt");
    const CRT_SHA:&str="87eff42c9aa6bc29a4f36cc7a2286c96e1cdd805c7654eff33c4a874f2537d15";
    const PLU:&str=include_str!("../../2026-12-04-jacobian-target-plu-factors.txt");
    const PLU_SHA:&str="c8a9cf17b4c9173ca9fa64f8fd91b1bc8b97ae17c160149f7b13d24f246a637c";
    const DA:&str="1826810132817146320283646397473940843417905818580108376198717025313460983975843229792688945194161664341";
    const DB:&str="447632519998707651612495212668709692403621222072085821978415754625652504215533269829739796613431340362";
    const DN:&str="2920245383972073559019557230577022090162608611592944685441534038916470347740298232149643240849491847139171290934607139996453097634763857628614529482969612870705300306458122485726964531091013144690562114927";
    // 130 * 11 * ceil(131072 log10(2)) + 4 * ceil(8388608 log10(2))
    // plus signs, spaces and bounded headers fits 72 MiB.
    const RECEIPT_MAX:usize=72*1024*1024;
    const C:Core=Core{limit:CORE};
    const A:Core=Core{limit:ACCUMULATOR};
    type Matrix=Vec<Vec<R>>;

    // Hash the exact bytes subsequently parsed, not a second opening of a path.
    // GNU sha256sum is part of the proposed pinned Ubuntu harness.
    fn digest(bytes:&[u8])->String {
        let mut child=Command::new("sha256sum").stdin(Stdio::piped())
            .stdout(Stdio::piped()).spawn().expect("sha256sum");
        child.stdin.take().unwrap().write_all(bytes).expect("hash input");
        let out=child.wait_with_output().expect("hash output");
        assert!(out.status.success());
        let s=String::from_utf8(out.stdout).unwrap();
        let h=s.split_whitespace().next().unwrap();
        assert_eq!(h.len(),64);
        h.to_owned()
    }
    fn bounded(path:&Path,max:usize)->Vec<u8>{
        let f=File::open(path).expect("open bounded input");
        assert!(f.metadata().unwrap().is_file());
        let mut bytes=Vec::new();
        f.take((max+1) as u64).read_to_end(&mut bytes).expect("read bounded input");
        assert!(bytes.len()<=max,"input size limit");
        bytes
    }
    fn integer(s:&str)->BigInt{
        let d=s.strip_prefix('-').unwrap_or(s);
        assert!(!d.is_empty() && d.len()<=121 && d.bytes().all(|x|x.is_ascii_digit()));
        assert!(d=="0" || !d.starts_with('0'));
        assert_ne!(s,"-0");
        let x=s.parse::<BigInt>().unwrap();
        assert!(x.bits()<=400);
        x
    }
    fn matrix(s:&str,n:usize)->Matrix{
        let m:Matrix=s.lines().map(|line|line.split_whitespace().map(|cell|{
            let (a,b)=cell.split_once(',').expect("coefficient pair");
            R{a:integer(a),b:integer(b)}
        }).collect()).collect();
        assert_eq!(m.len(),n);
        assert!(m.iter().all(|row|row.len()==n));
        m
    }
    fn bit(x:&BigInt)->u8 {u8::from(x.is_odd())}
    fn binary(l:&[&str])->Vec<Vec<u8>>{
        assert_eq!(l.len(),N);
        l.iter().map(|s|{
            assert_eq!(s.len(),N);
            s.bytes().map(|b|{assert!(b==b'0'||b==b'1');b-b'0'}).collect()
        }).collect()
    }
    fn det_h()->BigInt{38531015900842053623u128.into()}
    fn det_b(arm:&str)->R{
        match arm {
            "direct"=>R{a:integer(DA),b:integer(DB)},
            "plu"=>R::one(),
            _=>panic!("unknown arm")
        }
    }
    fn bound_inputs(h_bytes:&[u8],arm:&str)->(Matrix,Matrix,R){
        assert_eq!(h_bytes.len(),H_LEN);
        assert_eq!(digest(h_bytes),H_SHA);
        assert_eq!(digest(CRT.as_bytes()),CRT_SHA);
        assert_eq!(digest(PLU.as_bytes()),PLU_SHA);
        let h=matrix(std::str::from_utf8(h_bytes).unwrap(),N);
        let l:Vec<_>=CRT.lines().collect();
        assert_eq!(l.len(),394);
        assert_eq!((l[0],l[131],l[262]),("H(alpha=0)","H(alpha=1)","C=H(alpha=1)^-1"));
        let h0=binary(&l[1..131]);let h1=binary(&l[132..262]);let inv=binary(&l[263..393]);
        for i in 0..N {for j in 0..N{
            assert_eq!(C.conj(&h[i][j]).unwrap(),h[j][i]);
            assert_eq!(bit(&h[i][j].a),h0[i][j]);
            assert_eq!(bit(&(&h[i][j].a+&h[i][j].b)),h1[i][j]);
            assert_eq!(h0[i][j],h1[j][i]);
            assert_eq!((0..N).fold(0u8,|v,k|v^(h1[i][k]&inv[k][j])),u8::from(i==j));
        }}
        let b=match arm{
            "direct"=>(0..N).map(|i|(0..N).map(|j|{
                let d=i64::from(i==j);
                R::small(-d,i64::from(inv[i][j])-d)
            }).collect()).collect::<Matrix>(),
            "plu"=>{
                let l:Vec<_>=PLU.lines().collect();
                assert_eq!(l.len(),399);assert_eq!(l[266],"U pairs (a,b)");
                matrix(&l[267..397].join("\n"),N)
            },
            _=>panic!("unknown arm"),
        };
        for i in 0..N {for j in 0..N{
            let z=&b[i][j];
            assert!(&z.a.abs()+2u32*&z.b.abs()<=BigInt::from(476));
            assert_eq!(bit(&z.a),u8::from(i==j));
            assert_eq!(bit(&(&z.a+&z.b)),inv[i][j]);
        }}
        let db=det_b(arm);
        let nb=C.norm(&db).unwrap();
        assert_eq!(nb,if arm=="direct"{DN.parse::<BigInt>().unwrap()}else{BigInt::one()});
        (h,b,db)
    }
    // Flush means sync the current file data, not a proof of directory-entry
    // durability or atomic whole-line write. Recovery still checks newlines.
    struct Synced(File);
    impl Write for Synced {
        fn write(&mut self,b:&[u8])->std::io::Result<usize>{self.0.write(b)}
        fn flush(&mut self)->std::io::Result<()>{self.0.flush()?;self.0.sync_data()}
    }
    fn inputs()->(String,Matrix,Matrix,R){
        let arm=std::env::var("JACOBIAN_ARM").expect("arm");
        let path=std::env::var("JACOBIAN_H_MATRIX").expect("H path");
        let bytes=bounded(Path::new(&path),H_LEN);
        let (h,b,db)=bound_inputs(&bytes,&arm);
        (arm,h,b,db)
    }
    #[test]
    fn matched_driver_roundtrip(){
        assert_eq!(digest(b"abc"),"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");
        assert_eq!(digest(CRT.as_bytes()),CRT_SHA);
        assert_eq!(digest(PLU.as_bytes()),PLU_SHA);
        assert_eq!(C.norm(&det_b("direct")).unwrap(),DN.parse::<BigInt>().unwrap());
        assert_eq!(C.norm(&det_b("plu")).unwrap(),BigInt::one());
        let h=matrix("2,0 1,0\n1,0 2,0",2);
        let b=matrix("-1,-1 0,1\n0,1 -1,-1",2);
        let mut log=Vec::new();
        let d=streamed_receipts::compare(C,A,&h,&b,&3.into(),&R::small(1,2),&mut log).unwrap();
        let p=receipt_recovery::recover(&log,2,CORE,ACCUMULATOR,&3.into(),&7.into(),Some(0)).unwrap();
        assert_eq!(p.outcome,receipt_recovery::Outcome::Qualified);
        assert_eq!(p.degrees,d);
        assert_eq!(p.columns,2);
        assert_eq!(p.torn_bytes,0);
        assert!(receipt_recovery::recover(&log,2,CORE,ACCUMULATOR,&3.into(),&1.into(),Some(0)).is_none());
        let p=receipt_recovery::recover(&log,2,CORE,ACCUMULATOR,&3.into(),&7.into(),None).unwrap();
        assert_ne!(p.outcome,receipt_recovery::Outcome::Qualified);
        let mut log=Vec::new();
        let h=matrix("7,0 2,4\n-2,-4 5,0",2);
        let b=matrix("1,0 0,0\n0,0 1,0",2);
        let d=streamed_receipts::compare(C,A,&h,&b,&7.into(),&R::one(),&mut log).unwrap();
        let p=receipt_recovery::recover(&log,2,CORE,ACCUMULATOR,&7.into(),&1.into(),Some(0)).unwrap();
        assert_eq!(p.outcome,receipt_recovery::Outcome::Qualified);
        assert_eq!(p.degrees,d);
        for s in ["01,0","-0,0","1,+2","1,0 0,0"]{
            assert!(std::panic::catch_unwind(||matrix(s,1)).is_err());
        }
    }

    #[test]
    #[ignore="requires hash-bound reconstructed H and reviewed outer harness"]
    fn target_binding_only(){
        let (arm,h,b,db)=inputs();
        assert_eq!(h.len(),N);assert_eq!(b.len(),N);
        println!("BOUND arm={arm} det_h={} det_b_norm={}",det_h(),C.norm(&db).unwrap());
    }

    #[test]
    #[ignore="actual target arm; requires reviewed sequential resource-capped harness"]
    fn target_producer(){
        let (arm,h,b,db)=inputs();
        let path=std::env::var("JACOBIAN_RAW_RECEIPT").expect("new receipt path");
        let mut out=Synced(File::create_new(path).expect("create new receipt"));
        println!("BOUND arm={arm} H={H_SHA} CRT={CRT_SHA} PLU={PLU_SHA}");
        streamed_receipts::compare(C,A,&h,&b,&det_h(),&db,&mut out).expect("target producer censored or failed");
    }

    // Bounded phase meter: preserve the existing receipt bytes and sync
    // boundaries. Never buffer a large integer record for instrumentation.
    struct TargetMeter {
        receipt: Synced, phases: Synced, prefix: Vec<u8>,
        bytes: usize, start: std::time::Instant,
    }
    impl TargetMeter {
        fn open(receipt: &Path, phases: &Path) -> std::io::Result<Self> {
            Ok(Self {
                receipt: Synced(File::create_new(receipt)?),
                phases: Synced(File::create_new(phases)?),
                prefix: Vec::with_capacity(80), bytes: 0,
                start: std::time::Instant::now(),
            })
        }
    }
    impl Write for TargetMeter {
        fn write(&mut self, data: &[u8]) -> std::io::Result<usize> {
            let n = self.receipt.write(data)?;
            self.bytes = self.bytes.checked_add(n).ok_or_else(||
                std::io::Error::other("record byte count overflow"))?;
            let k = n.min(80 - self.prefix.len());
            self.prefix.extend_from_slice(&data[..k]);
            Ok(n)
        }
        fn flush(&mut self) -> std::io::Result<()> {
            self.receipt.flush()?;
            if self.bytes != 0 {
                let p = &self.prefix;
                let tag = if p.starts_with(b"BEGIN ") {"BEGIN"}
                    else if p.starts_with(b"PHASE gram") {"GRAM_START"}
                    else if p.starts_with(b"PHASE bareiss") {"BAREISS_START"}
                    else if p.starts_with(b"PHASE column ") {"COLUMN_START"}
                    else if p.starts_with(b"COLUMN ") {"COLUMN_COMMIT"}
                    else if p.starts_with(b"COMPLETE ") {"COMPLETE"}
                    else if p.starts_with(b"STOP ") {"STOP"}
                    else {"OTHER"};
                writeln!(self.phases, "{} {} {}", self.start.elapsed().as_nanos(), tag, self.bytes)?;
                self.phases.flush()?;
                self.bytes = 0; self.prefix.clear();
            }
            Ok(())
        }
    }

    #[test]
    #[ignore="matched metered writer qualification in isolated outer harness"]
    fn matched_metered_writer() {
        let root=std::path::PathBuf::from(std::env::var_os("JACOBIAN_METER_ROOT").expect("control root"));
        let h=matrix("2,0 1,0\n1,0 2,0",2);
        let b=matrix("-1,-1 0,1\n0,1 -1,-1",2);
        let mut baseline=Vec::new();
        let expected=streamed_receipts::compare(C,A,&h,&b,&3.into(),&R::small(1,2),&mut baseline).unwrap();
        let rp=root.join("receipt.txt"); let pp=root.join("phases.txt");
        let mut meter=TargetMeter::open(&rp,&pp).unwrap();
        let actual=streamed_receipts::compare(C,A,&h,&b,&3.into(),&R::small(1,2),&mut meter).unwrap();
        drop(meter);
        assert_eq!(actual,expected);
        assert_eq!(std::fs::read(&rp).unwrap(),baseline);
        let events=std::fs::read_to_string(&pp).unwrap();
        let tags=["BEGIN","GRAM_START","BAREISS_START","COLUMN_START","COLUMN_COMMIT","COLUMN_START","COLUMN_COMMIT","COMPLETE"];
        let mut last=0u128;
        let rows:Vec<_>=events.lines().collect();
        assert_eq!(rows.len(),tags.len());
        assert_eq!(baseline.split_inclusive(|b| *b==b'\n').count(),tags.len());
        for ((event,tag),record) in rows.iter().zip(tags).zip(baseline.split_inclusive(|b| *b==b'\n')) {
            let parts:Vec<_>=event.split_whitespace().collect();
            assert_eq!(parts.len(),3);
            let t=parts[0].parse::<u128>().unwrap();
            assert!(t>=last);last=t;
            assert_eq!(parts[1],tag);
            assert_eq!(parts[2].parse::<usize>().unwrap(),record.len());
        }
        let p=receipt_recovery::recover(&baseline,2,CORE,ACCUMULATOR,&3.into(),&7.into(),Some(0)).unwrap();
        assert_eq!(p.outcome,receipt_recovery::Outcome::Qualified);
        assert!(TargetMeter::open(&rp,&pp).is_err());
        println!("METER_CONTROL records={} receipt_bytes={}",rows.len(),baseline.len());
    }

    #[test]
    #[ignore="actual target arm; requires reviewed sequential resource-capped harness"]
    fn target_metered_producer() {
        let (arm,h,b,db)=inputs();
        let path=std::env::var("JACOBIAN_RAW_RECEIPT").expect("new receipt path");
        let phases=std::env::var("JACOBIAN_PHASE_RECEIPT").expect("new phase path");
        let mut out=TargetMeter::open(Path::new(&path),Path::new(&phases)).expect("create new outputs");
        println!("BOUND arm={arm} H={H_SHA} CRT={CRT_SHA} PLU={PLU_SHA}");
        streamed_receipts::compare(C,A,&h,&b,&det_h(),&db,&mut out).expect("target producer censored or failed");
    }

    #[test]
    #[ignore="requires outer harness-owned process status and immutable run manifest"]
    fn target_consumer(){
        let (arm,_h,_b,db)=inputs();
        let path=std::env::var("JACOBIAN_RAW_RECEIPT").expect("receipt path");
        let bytes=bounded(Path::new(&path),RECEIPT_MAX);
        let status=std::env::var("JACOBIAN_PRODUCER_STATUS").ok().map(|s|s.parse::<i32>().expect("external status"));
        let p=receipt_recovery::recover(&bytes,N,CORE,ACCUMULATOR,&det_h(),&C.norm(&db).unwrap(),status)
            .expect("invalid scalar receipt");
        println!("RECOVERY arm={arm} sha256={} status={status:?} columns={} torn={} terminal={:?} outcome={:?} product_bits={}/{}/{}",
            digest(&bytes),p.columns,p.torn_bytes,p.terminal,p.outcome,p.degrees.raw.bits(),
            p.degrees.coordinate.bits(),p.degrees.original.bits());
        // A valid partial recovery is not a completed scientific result.
        assert_eq!(p.outcome,receipt_recovery::Outcome::Qualified,"not a qualified full frame");
    }
}


// Matched external process-kill controls only. The existing producer and
// consumer are unmodified; the actual target arms remain ignored.
#[cfg(all(test,unix))]
mod termination_controls {
    use super::*;
    use std::fs::{self,File};
    use std::io::{self,Write};
    use std::os::unix::process::ExitStatusExt;
    use std::path::{Path,PathBuf};
    use std::process::{Child,Command,ExitStatus,Stdio};
    use std::time::{Duration,Instant};
    use std::thread;

    struct Meter {
        receipt:File, events:File, ready:PathBuf, mode:String,
        line:Vec<u8>, start:Instant,
    }
    impl Meter {
        fn event(&mut self,tag:&str)->io::Result<()> {
            writeln!(self.events,"{} {}",self.start.elapsed().as_nanos(),tag)?;
            self.events.sync_data()
        }
        fn park(&mut self)->io::Result<()> {
            // Parent observes this only after receipt and meter data sync.
            File::create_new(&self.ready)?.sync_all()?;
            loop {thread::park();}
        }
    }
    impl Write for Meter {
        fn write(&mut self,bytes:&[u8])->io::Result<usize> {
            if self.mode=="torn" && bytes==b"PHASE column j=2" {
                self.receipt.write_all(&bytes[..8])?;
                self.receipt.sync_data()?;
                self.event("INJECTED_TORN_SUFFIX")?;
                self.park()?;
            }
            self.receipt.write_all(bytes)?;
            self.line.extend_from_slice(bytes);
            Ok(bytes.len())
        }
        fn flush(&mut self)->io::Result<()> {
            self.receipt.sync_data()?;
            let line=std::mem::take(&mut self.line);
            let tag=if line.starts_with(b"COLUMN ") {"COLUMN"}
                else if line.starts_with(b"COMPLETE ") {"COMPLETE"}
                else if line.starts_with(b"BEGIN ") {"BEGIN"}
                else if line==b"PHASE gram\n" {"GRAM"}
                else if line==b"PHASE bareiss\n" {"BAREISS"}
                else if line==b"PHASE column j=1\n" {"COLUMN_1_START"}
                else if line==b"PHASE column j=2\n" {"COLUMN_2_START"}
                else {"OTHER"};
            self.event(tag)?;
            if (self.mode=="first" && tag=="COLUMN") ||
                (self.mode=="terminal" && tag=="COMPLETE") {
                self.park()?;
            }
            Ok(())
        }
    }
    #[test]
    #[ignore="spawned only by matched external termination parent"]
    fn child() {
        let root=PathBuf::from(std::env::var_os("JACOBIAN_KILL_CHILD_ROOT").expect("child root"));
        let mode=std::env::var("JACOBIAN_KILL_MODE").expect("child mode");
        assert!(matches!(mode.as_str(),"complete"|"first"|"torn"|"terminal"));
        let mut out=Meter {
            receipt:File::create_new(root.join("receipt.txt")).unwrap(),
            events:File::create_new(root.join("phases.txt")).unwrap(),
            ready:root.join("ready"),mode,line:Vec::new(),start:Instant::now(),
        };
        let h=vec![vec![R::small(2,0),R::small(1,0)],vec![R::small(1,0),R::small(2,0)]];
        let b=vec![vec![R::small(-1,-1),R::small(0,1)],vec![R::small(0,1),R::small(-1,-1)]];
        let d=streamed_receipts::compare(Core{limit:CORE},Core{limit:ACCUMULATOR},
            &h,&b,&3.into(),&R::small(1,2),&mut out).unwrap();
        assert_eq!(d,Degrees{raw:525.into(),coordinate:525.into(),original:75.into()});
    }
    struct Guard(Child);
    impl Drop for Guard {
        fn drop(&mut self) {
            if !matches!(self.0.try_wait(),Ok(Some(_))) {
                let _=self.0.kill();
                let _=self.0.wait();
            }
        }
    }
    fn run_child(root:&Path,mode:&str)->ExitStatus {
        fs::create_dir(root).unwrap();
        let mut child=Guard(Command::new(std::env::current_exe().unwrap())
            .args(["--ignored","--exact","termination_controls::child","--test-threads=1","--nocapture"])
            .env("JACOBIAN_KILL_CHILD_ROOT",root)
            .env("JACOBIAN_KILL_MODE",mode)
            .stdin(Stdio::null())
            .stdout(File::create_new(root.join("child.stdout")).unwrap())
            .stderr(File::create_new(root.join("child.stderr")).unwrap())
            .spawn().unwrap());
        let start=Instant::now();
        let status=loop {
            if let Some(s)=child.0.try_wait().unwrap() {
                assert_eq!(mode,"complete","child exited before handshake");
                break s;
            }
            if mode!="complete" && root.join("ready").is_file() {
                child.0.kill().unwrap();
                break child.0.wait().unwrap();
            }
            assert!(start.elapsed()<Duration::from_secs(10),"handshake deadline");
            thread::sleep(Duration::from_millis(5));
        };
        let code=status.code().unwrap_or_else(||128+status.signal().unwrap());
        fs::write(root.join("process.status"),format!("{code}\n")).unwrap();
        status
    }
    #[test]
    #[ignore="requires isolated outer 120s/512MiB qualification harness"]
    fn parent() {
        let root=PathBuf::from(std::env::var_os("JACOBIAN_TERMINATION_ROOT").expect("control output root"));
        let mut baseline=Vec::new();
        for mode in ["complete","first","torn","terminal"] {
            let dir=root.join(mode);
            let status=run_child(&dir,mode);
            let code=status.code().unwrap_or_else(||128+status.signal().unwrap());
            let bytes=fs::read(dir.join("receipt.txt")).unwrap();
            let p=receipt_recovery::recover(&bytes,2,CORE,ACCUMULATOR,&3.into(),&7.into(),Some(code)).unwrap();
            let events=fs::read_to_string(dir.join("phases.txt")).unwrap();
            let mut last=0u128;
            let tags:Vec<_>=events.lines().map(|line|{
                let (t,tag)=line.split_once(' ').unwrap();
                let t=t.parse::<u128>().unwrap();
                assert!(t>=last);last=t;tag
            }).collect();
            let expected=["BEGIN","GRAM","BAREISS","COLUMN_1_START","COLUMN","COLUMN_2_START","COLUMN","COMPLETE"];
            if mode=="complete" {
                assert_eq!(code,0);
                assert_eq!(p.outcome,receipt_recovery::Outcome::Qualified);
                assert_eq!(p.degrees,Degrees{raw:525.into(),coordinate:525.into(),original:75.into()});
                assert_eq!(tags,expected);
                baseline=bytes.clone();
            } else {
                assert_eq!(status.signal(),Some(9));
                assert_eq!(code,137);
                assert_ne!(p.outcome,receipt_recovery::Outcome::Qualified);
                assert!(baseline.starts_with(&bytes));
                match mode {
                    "first"=>{
                        assert_eq!((p.columns,p.torn_bytes),(1,0));
                        assert_eq!(p.terminal,receipt_recovery::Terminal::None);
                        assert_eq!(tags,&expected[..5]);
                    },
                    "torn"=>{
                        assert_eq!((p.columns,p.torn_bytes),(1,8));
                        assert_eq!(p.terminal,receipt_recovery::Terminal::None);
                        assert_eq!(&tags[..5],&expected[..5]);
                        assert_eq!(tags.len(),6);
                        assert_eq!(tags[5],"INJECTED_TORN_SUFFIX");
                    },
                    "terminal"=>{
                        assert_eq!((p.columns,p.torn_bytes),(2,0));
                        assert_eq!(p.terminal,receipt_recovery::Terminal::Complete);
                        assert_eq!(bytes,baseline);
                        assert_eq!(tags,expected);
                    },
                    _=>unreachable!(),
                }
            }
            println!("EXTERNAL_CONTROL mode={mode} code={code} signal={:?} columns={} torn={} terminal={:?} outcome={:?}",
                status.signal(),p.columns,p.torn_bytes,p.terminal,p.outcome);
        }
    }
}
