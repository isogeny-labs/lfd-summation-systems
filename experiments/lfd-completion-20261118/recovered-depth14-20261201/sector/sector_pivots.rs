//! Candidate checker-side rank certificate; not a standalone proof verifier.
//! Call only after full input binding and row replay, with exact leads of f and swap(f).
//! No solver, paid compute, or changes to the frozen proof format.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Lead { pub mask: u32, pub coeff: u32 }
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Pivot { pub mask: u32, pub plus: bool, pub minus: bool }
fn swap(m: u32, k: u32) -> u32 {
    let low = (1u32 << k)-1;
    ((m & low)<<k) | (m>>k)
}
/// Compare ordinary squarefree monomial m against ordinary product a*b,
/// BEFORE chain reductions, with both total degrees equal.
fn dominates(m: u32, a: u32, b: u32) -> std::cmp::Ordering {
    let doubled = a & b;
    let single = a ^ b;
    let diff = (m ^ single) | doubled;
    if diff == 0 { return std::cmp::Ordering::Equal; }
    let bit = 1u32 << (31-diff.leading_zeros());
    if doubled & bit != 0 || m & bit == 0 { std::cmp::Ordering::Less }
    else { std::cmp::Ordering::Greater }
}
/// One orientation of a carry-free multiplier. Try both (f,swap(f)) and
/// (swap(f),f). If result is None it is unknown, not an exclusion proof.
/// k<=14,d<=6, p odd. The caller must establish exact generator symmetry,
/// coefficient/lead validity and primality. This helper does not authorize inputs.
pub fn sector_pivot(k: u32, d: u32, p: u32, f: Lead, sf: Lead, h: u32) -> Option<Pivot> {
    assert!((1..=14).contains(&k) && d<=6 && p>2 && p%2==1);
    let lim=1u32<<(2*k);
    assert!(f.mask<lim && sf.mask<lim && h<lim);
    assert!(f.coeff>0 && f.coeff<p && sf.coeff>0 && sf.coeff<p);
    assert_eq!(f.mask.count_ones(),sf.mask.count_ones());
    assert!(f.mask.count_ones()+h.count_ones()<=d);
    if f.mask & h != 0 { return None; }
    let m=f.mask|h;
    use std::cmp::Ordering::*;
    let (plus,minus)=match dominates(m,swap(h,k),sf.mask) {
        Less => return None,
        Greater => (true,true),
        Equal => ((u64::from(f.coeff)+u64::from(sf.coeff))%u64::from(p)!=0,
                  f.coeff!=sf.coeff),
    };
    // Since a surviving projection is an eigenvector, its true leading
    // monomial is the larger representative of its swap orbit.
    assert!(m>=swap(m,k));
    assert!(!minus || m!=swap(m,k));
    Some(Pivot{mask:m,plus,minus})
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::collections::{BTreeMap,BTreeSet};
    fn l(mask:u32,coeff:u32)->Lead{ Lead{mask,coeff} }
    fn key(m:u32)->(u32,u32){(m.count_ones(),m)}
    fn lead(row:&BTreeMap<u32,u32>)->Option<Lead>{
        row.iter().filter(|(_,c)| **c!=0).max_by_key(|(m,_)|key(**m)).map(|(&m,&c)|l(m,c))
    }
    fn shifted(m:u32,h:u32,k:u32)->u32{
        let mask=(1<<k)-1;
        (((m&mask)+(h&mask))&mask) | ((((m>>k)+(h>>k))&mask)<<k)
    }
    fn add(r:&mut BTreeMap<u32,u32>,m:u32,c:u32,p:u32){
        let z=r.entry(m).or_default(); *z=((u64::from(*z)+u64::from(c))%u64::from(p)) as u32;
    }
    fn actual(row:&BTreeMap<u32,u32>,h:u32,k:u32,p:u32,minus:bool)->Option<Lead>{
        let mut r=BTreeMap::new();
        for (&m,&c) in row {
            let z=shifted(m,h,k);
            add(&mut r,z,c,p);
            add(&mut r,swap(z,k),if minus { (p-c)%p } else { c },p);
        }
        lead(&r)
    }
    #[test] fn opposite_sectors_same_ordinary_lead(){
        let p=65537; let m=1u32<<14;
        assert_eq!(sector_pivot(14,6,p,l(m,1),l(m,1),0),Some(Pivot{mask:m,plus:true,minus:false}));
        assert_eq!(sector_pivot(14,6,p,l(m,1),l(m,p-1),0),Some(Pivot{mask:m,plus:false,minus:true}));
        assert_eq!(sector_pivot(14,6,p,l(m,2),l(m,1),0),Some(Pivot{mask:m,plus:true,minus:true}));
    }
    #[test] fn strict_and_carry_controls(){
        // f=x0+y0, h=y1 gives strict dominance; h=x0 is conservatively skipped.
        assert_eq!(sector_pivot(2,2,17,l(4,1),l(4,1),8),Some(Pivot{mask:12,plus:true,minus:true}));
        assert_eq!(sector_pivot(2,2,17,l(4,1),l(4,1),1),None);
        assert_eq!(sector_pivot(2,2,17,l(4,1),l(4,1),4),None);
    }
    #[test] fn exact_small_quotient_oracle(){
        // Exhaustive two-term rows (including one-term controls), both orientations,
        // all 16 multipliers, coefficients from {1,2,-1}. No random seeds.
        let k=2; let d=4; let p=17;
        for a in 0..16 { for b in a..16 { for c in [1,2,16] { for e in [1,2,16] {
            let mut row=BTreeMap::new(); add(&mut row,a,c,p); add(&mut row,b,e,p);
            row.retain(|_,v|*v!=0);
            let Some(f)=lead(&row) else {continue};
            let sr:BTreeMap<_,_>=row.iter().map(|(&m,&v)|(swap(m,k),v)).collect();
            let sf=lead(&sr).unwrap();
            for (r,u,v) in [(&row,f,sf),(&sr,sf,f)] { for h in 0u32..16 {
                if h.count_ones()+u.mask.count_ones()>d {continue;}
                if let Some(q)=sector_pivot(k,d,p,u,v,h) {
                    if q.plus {assert_eq!(actual(r,h,k,p,false).unwrap().mask,q.mask);}
                    if q.minus {assert_eq!(actual(r,h,k,p,true).unwrap().mask,q.mask);}
                }
            }}
        }}}}
    }
    #[test] fn frozen_generator_cone_counts(){
        fn walk(h:u32,next:u32,left:u32,lm:u32,visit:&mut impl FnMut(u32)){
            visit(h); if left==0 {return;}
            for b in next..28 { let bit=1u32<<b; if lm&bit==0 {walk(h|bit,b+1,left-1,lm,visit);} }
        }
        for p in [65537,163841] {
            let f=l(32770,1); let mut plus=BTreeSet::new(); let mut minus=BTreeSet::new();
            walk(0,0,4,f.mask,&mut |h| {
                if let Some(q)=sector_pivot(14,6,p,f,f,h) {
                    if q.plus {plus.insert(q.mask);} if q.minus {minus.insert(q.mask);}
                }
            });
            assert_eq!(plus.len(),8997); assert_eq!(minus.len(),8905);
        }
    }
}
