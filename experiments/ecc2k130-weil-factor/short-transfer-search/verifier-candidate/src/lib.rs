//! Standalone deterministic candidate; not an admitted SVP search.
//! Coefficients use Z[alpha], alpha^2+alpha+2=0, and the canonical
//! zeta power basis with the final coefficient c[L-1] = 0.
// Recovered modules from #170; registered for compilation and test discovery.
// Integration is not an independent replay receipt.
pub mod degree_pairing;
pub mod valuation;

use num_bigint::BigInt as Z;
use num_traits::{Zero, One};
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Q(pub Z, pub Z);
impl Q {
    pub fn int(a: i64) -> Self { Self(Z::from(a), Z::zero()) }
    pub fn pair(a: i64,b: i64) -> Self { Self(Z::from(a), Z::from(b)) }
    pub fn add(&self, b: &Self) -> Self { Self(&self.0+&b.0,&self.1+&b.1) }
    pub fn sub(&self, b: &Self) -> Self { Self(&self.0-&b.0,&self.1-&b.1) }
    pub fn alpha(&self) -> Self { Self(-Z::from(2)*&self.1,&self.0-&self.1) }
    pub fn mul(&self,b:&Self)->Self {
        Self(&self.0*&b.0-Z::from(2)*&self.1*&b.1,
             &self.0*&b.1+&self.1*&b.0-&self.1*&b.1)
    }
    pub fn conj(&self)->Self { Self(&self.0-&self.1,-&self.1) }
    pub fn norm(&self)->Z { &self.0*&self.0-&self.0*&self.1+Z::from(2)*&self.1*&self.1 }
    pub fn divide(&self,b:&Self)->Option<Self> {
        let den=b.norm(); assert!(!den.is_zero());
        let n=self.mul(&b.conj());
        if (&n.0 % &den).is_zero() && (&n.1 % &den).is_zero() {
            Some(Self(n.0/&den,n.1/&den))
        } else { None }
    }
}
/// S_L = sum alpha^j, computed without any target root or characteristic polynomial.
pub fn geometric_sum(l:usize)->Q {
    assert!(l>=3); let mut s=Q::int(0);
    for _ in 0..l { s=s.alpha().add(&Q::int(1)); } s
}
/// C = sum alpha^(L-1-j)c_j, with c_(L-1)=0.
pub fn contraction(n:&[Q])->Q {
    assert!(n.len()>=2); let mut c=Q::int(0);
    for x in n { c=c.alpha().add(x); } c.alpha()
}
/// Return exact quotient m with (alpha*zeta-1)m=n, or reject integral divisibility.
/// Input membership in 263H, model pin and gcd check are separate gates.
pub fn divide_f_minus_one(n:&[Q])->Option<Vec<Q>> {
    let s=geometric_sum(n.len()+1);
    let t=contraction(n).divide(&s)?;
    let mut prev=Q::int(0); let mut out=Vec::with_capacity(n.len());
    for c in n {
        prev=prev.alpha().sub(c).add(&t); out.push(prev.clone());
    }
    assert_eq!(prev.alpha().add(&t),Q::int(0));
    assert_eq!(f_minus_one(&out),n);
    Some(out)
}
/// Independent cyclic multiplication and reduction to the canonical basis.
pub fn f_minus_one(n:&[Q])->Vec<Q> {
    let tail=n.last().expect("nonempty").alpha();
    let mut out=Vec::with_capacity(n.len());
    for j in 0..n.len() {
        let prev=if j==0 {Q::int(0)} else {n[j-1].alpha()};
        out.push(prev.sub(&tail).sub(&n[j]));
    }
    out
}
fn mod_pos(a:&Z,p:&Z)->Z { ((a%p)+p)%p }
/// Pinned original basis membership, separate from target test.
pub fn member(n:&[Q])->bool {
    if n.len()!=130 {return false;}
    let d=Z::from(263); let c=mod_pos(&n[0].0,&d); let mut u=Z::one();
    for x in n {
        if mod_pos(&x.0,&d)!=mod_pos(&(&c*&u),&d) ||
            mod_pos(&x.1,&d)!=mod_pos(&(Z::from(62)*&c*&u),&d) {return false;}
        u=mod_pos(&(Z::one()+Z::from(18)*u),&d);
    }
    true
}
fn eval_target(n:&[Q], a:&Z,z:&Z,r:&Z)->Z {
    let mut out=Z::zero();
    for x in n.iter().rev(){out=mod_pos(&(out*z+&x.0+a*&x.1),r);} out
}
#[cfg(test)]
mod tests {
 use super::*;
 #[test] fn toy_nontrivial_and_wrap() {
     let s=geometric_sum(5); assert_eq!(s,Q::pair(3,2)); assert_eq!(s.norm(),Z::from(11));
     let mut m=vec![Q::int(0);4]; m[3]=Q::int(1);
     let n=f_minus_one(&m); assert_eq!(contraction(&n),s.mul(&Q::pair(0,-1)));
     assert_eq!(divide_f_minus_one(&n),Some(m));
     let mut one=vec![Q::int(0);4]; one[0]=Q::int(1);
     assert!(divide_f_minus_one(&one).is_none());
 }
 #[test] fn norm_only_is_unsound() {
     let s=geometric_sum(5); let mut n=vec![Q::int(0);4]; n[0]=s.conj();
     assert!((contraction(&n).norm()%s.norm()).is_zero());
     assert!(divide_f_minus_one(&n).is_none());
 }
 #[test] fn genuine_fractional_positive_and_negative() {
     let r=Z::parse_bytes(b"680564733841876926932320129493409985129",10).unwrap();
     let a=Z::parse_bytes(b"196511074115861092422032515080945363956",10).unwrap();
     let z=Z::parse_bytes(b"242026829863007917255143807206232310586",10).unwrap();
     let d=Z::from(263); let s=geometric_sum(131); assert_eq!(s.norm(),r);
     assert_eq!(mod_pos(&(&a*&z),&r),Z::one());
     let mut u=1i64; let frac:Vec<_>=(0..130).map(|_| {let x=Q::pair(u,62*u%263); u=(1+18*u)%263; x}).collect();
     assert!(member(&frac));
     let zero=f_minus_one(&frac);
     assert!(member(&zero)); assert_eq!(mod_pos(&zero[0].0,&d),Z::from(109));
     assert_eq!(eval_target(&zero,&a,&z,&r),Z::zero());
     assert_eq!(divide_f_minus_one(&zero),Some(frac));
     let mut good=zero.clone(); good[0].0+=&d;
     assert!(member(&good)); assert_eq!(mod_pos(&good[0].0,&d),Z::from(109));
     assert_eq!(eval_target(&good,&a,&z,&r),d);
     assert!(divide_f_minus_one(&good).is_none());
     good[1].0+=Z::one(); assert!(!member(&good));
 }
}
