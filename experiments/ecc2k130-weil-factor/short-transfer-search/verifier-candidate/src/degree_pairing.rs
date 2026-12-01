//! Additive candidate for the prior quadratic-kernel crate; not compiled.
//! W = 131*u*m from the pinned polarization (canonical power basis).
use crate::{Q, member};
use num_bigint::BigInt as Z;
use num_traits::Zero;

/// Coefficient of a cyclic product, with no cyclotomic reduction yet.
fn product_slot(a: &[Q], b: &[Q], k: usize) -> Q {
    let l = a.len();
    (0..l).fold(Q::int(0), |s,i| s.add(&a[i].mul(&b[(k+l-i)%l])))
}
fn pairing_numerator(n: &[Q], w: &[Q]) -> Option<Z> {
    if n.len() != w.len() || n.len() < 2 { return None; }
    let l = n.len()+1;
    let mut a = n.to_vec(); a.push(Q::int(0));
    let mut b = vec![Q::int(0);l];
    for i in 0..l { b[(l-i)%l] = a[i].conj(); }
    let c: Vec<_> = (0..l).map(|k| product_slot(&a,&b,k)).collect();
    let mut u = w.to_vec(); u.push(Q::int(0));
    let t0 = product_slot(&u,&c,0);
    let t1 = product_slot(&u,&c,1);
    let tl = product_slot(&u,&c,l-1);
    let lin = |t:&Q| &t.0-&t.1;
    Some(Z::from(2)*lin(&t0)-lin(&t1)-lin(&tl))
}
fn degree_with_denominator(n:&[Q],w:&[Q],den:&Z)->Option<Z> {
    if den <= &Z::zero() {return None;}
    let p=pairing_numerator(n,w)?;
    if (&p%den).is_zero() {Some(p/den)} else {None}
}
/// Caller must bind W to the frozen polarization and verify its provenance.
/// Membership, exact divisibility, and positivity are checked here; target
/// action and agreement with the archived Gram remain separate gates.
pub fn pinned_degree(n:&[Q],w:&[Q])->Option<Z> {
    if n.len()!=130 || !member(n) {return None;}
    let den=Z::from(131u64*263*263);
    let q=degree_with_denominator(n,w,&den)?;
    if q>Z::zero() {Some(q)} else {None}
}
#[cfg(test)]
mod tests {
    use super::*;
    #[test] fn toy_cross_term_and_scaling() {
        // ell=3, W=1, denominator 1, not the pinned ppav.
        let w=vec![Q::int(1),Q::int(0)];
        let h=vec![Q::int(1),Q::pair(0,1)];
        assert_eq!(degree_with_denominator(&h,&w,&Z::from(1)),Some(Z::from(7)));
        let scaled:Vec<_>=h.iter().map(|x|x.mul(&Q::int(263))).collect();
        assert_eq!(degree_with_denominator(&scaled,&w,&Z::from(263u64*263)),Some(Z::from(7)));
        assert_eq!(degree_with_denominator(&h,&w,&Z::from(4)),None);
    }
    #[test] fn toy_rotation_and_alpha_scaling() {
        let w=vec![Q::int(1),Q::int(0)];
        for (n,q) in [(vec![Q::int(1),Q::int(0)],2),
                      (vec![Q::int(0),Q::int(1)],2),
                      (vec![Q::int(-1),Q::int(-1)],2),
                      (vec![Q::pair(0,1),Q::int(0)],4)] {
            assert_eq!(degree_with_denominator(&n,&w,&Z::from(1)),Some(Z::from(q)));
        }
    }
    #[test] fn toy_nonconstant_w_and_cyclic_last_slot() {
        // ell=5, W=3+zeta+zeta^-1 = 2-zeta^2-zeta^3.
        let w=vec![Q::int(2),Q::int(0),Q::int(-1),Q::int(-1)];
        let h=vec![Q::int(1),Q::int(0),Q::int(0),Q::int(0)];
        assert_eq!(degree_with_denominator(&h,&w,&Z::from(1)),Some(Z::from(4)));
        let rot=vec![Q::int(-1);4];
        assert_eq!(degree_with_denominator(&rot,&w,&Z::from(1)),Some(Z::from(4)));
        assert_eq!(pinned_degree(&h,&w),None);
    }
}
