//! Candidate independent replay adjunct. No standalone custody, proof or closure claim.
//! Two cyclic chains only, no auxiliaries. Coefficient index built once per replayed row.
use std::collections::BTreeMap;
#[derive(Clone,Copy,Debug,Eq,PartialEq)]
pub struct Lead { pub mask:u32, pub coeff:u32 }
#[derive(Clone,Copy,Debug,Default,Eq,PartialEq)]
pub struct Pivots { pub plus:Option<Lead>, pub minus:Option<Lead> }
fn key(m:u32)->(u32,u32) {(m.count_ones(),m)}
fn swap(m:u32,k:u32)->u32 {let b=(1<<k)-1; ((m&b)<<k)|(m>>k)}
fn shift(m:u32,h:u32,k:u32)->u32 {
    let b=(1<<k)-1;
    (((m&b)+(h&b))&b)|(((((m>>k)+(h>>k)))&b)<<k)
}
fn unshift(m:u32,h:u32,k:u32)->u32 {
    let b=(1<<k)-1;
    ((m&b).wrapping_sub(h&b)&b)|(((m>>k).wrapping_sub(h>>k)&b)<<k)
}
fn improve(best:&mut Option<Lead>,m:u32,c:u32) {
    if c!=0 && best.map_or(true,|old|key(m)>key(old.mask)) {*best=Some(Lead{mask:m,coeff:c});}
}
/// Construct from the full independently replayed polynomial, not serialized leads.
/// Caller must verify input, prime, proof and source symmetry; this does not do so.
pub struct Row { k:u32,d:u32,p:u32,degree:u32,terms:BTreeMap<u32,u32> }
impl Row {
    pub fn new(k:u32,d:u32,p:u32,terms:&[(u32,u32)])->Self {
        assert!((1..=14).contains(&k)&&d<=6&&p>2&&p%2==1&&!terms.is_empty());
        let mut map=BTreeMap::new();let mut degree=0;
        for &(m,c) in terms {assert!(m<(1<<(2*k))&&c>0&&c<p&&m.count_ones()<=d);
            assert!(map.insert(m,c).is_none(),"duplicate replayed monomial");degree=degree.max(m.count_ones());}
        Self{k,d,p,degree,terms:map}
    }
    /// Exact leads of NF(h*f) +/- swap(NF(h*f)), or None iff that projection is zero.
    /// Includes overlapping and wrap-around products, not just the carry-free cone.
    pub fn project(&self,h:u32)->Pivots {
        assert!(h<(1<<(2*self.k))&&h.count_ones()+self.degree<=self.d,"inadmissible multiplier");
        let mut out=Pivots::default();
        let p=u64::from(self.p);
        for (&m,&c) in &self.terms {
            let w=shift(m,h,self.k); let s=swap(w,self.k);let r=w.max(s);
            if [out.plus,out.minus].iter().all(|b|b.map_or(false,|l|key(l.mask)>=key(r))) {continue;}
            // The coefficient of s in NF(h*f) is a single inverse-shift lookup.
            let other=self.terms.get(&unshift(s,h,self.k)).copied().unwrap_or(0);
            let (a,b)=if w==r {(c,other)}else{(other,c)};
            improve(&mut out.plus,r,((u64::from(a)+u64::from(b))%p) as u32);
            improve(&mut out.minus,r,((u64::from(a)+p-u64::from(b))%p) as u32);
        }
        out
    }
}
#[cfg(test)]
mod tests {
    use super::*;
    // Independent oracle: repeated square rewrites, accumulation, then projection.
    // Does not call shift/unshift/swap or production lead selection.
    fn oracle(terms:&[(u32,u32)],h:u32,k:u32,p:u32)->Pivots {
        let mut coeffs=BTreeMap::<u32,i64>::new();
        for &(m,c) in terms {
            let mut e=vec![0u32;(2*k) as usize];
            for i in 0..2*k {e[i as usize]=((m>>i)&1)+((h>>i)&1);}
            while let Some(i)=e.iter().position(|&v|v>=2) {
                e[i]-=2;let j=i+1;if j%k as usize!=0 {e[j]+=1;}
            }
            let w=e.iter().enumerate().map(|(i,&v)|v<<i).sum::<u32>();
            *coeffs.entry(w).or_default()+=i64::from(c);
        }
        let mut plus=BTreeMap::<u32,i64>::new();let mut minus=BTreeMap::<u32,i64>::new();
        for (&m,&c) in &coeffs {
            let mut s=0;for i in 0..2*k {s|=((m>>i)&1)<<((i+k)%(2*k));}
            *plus.entry(m).or_default()+=c;*plus.entry(s).or_default()+=c;
            *minus.entry(m).or_default()+=c;*minus.entry(s).or_default()-=c;
        }
        let lead=|v:BTreeMap<u32,i64>|v.into_iter().map(|(m,c)|(m,c.rem_euclid(i64::from(p)) as u32))
            .filter(|&(_,c)|c!=0).max_by_key(|&(m,_)|(m.count_ones(),m)).map(|(mask,coeff)|Lead{mask,coeff});
        Pivots{plus:lead(plus),minus:lead(minus)}
    }
    #[test] fn skipped_orientation_recovered(){
        let r=Row::new(2,2,17,&[(1,1),(4,1)]);
        assert_eq!(r.project(1),Pivots{plus:Some(Lead{mask:5,coeff:2}),minus:Some(Lead{mask:8,coeff:16})});
        assert_eq!(r.project(4),Pivots{plus:Some(Lead{mask:5,coeff:2}),minus:Some(Lead{mask:8,coeff:1})});
    }
    #[test] fn wrap_and_cancellation(){
        let r=Row::new(2,2,17,&[(2,1)]);
        assert_eq!(r.project(2),Pivots{plus:Some(Lead{mask:0,coeff:2}),minus:None});
        let r=Row::new(2,2,17,&[(1,1),(4,16)]);
        assert_eq!(r.project(0).plus,None);
        assert_eq!(r.project(0).minus,Some(Lead{mask:4,coeff:15}));
    }
    #[test] fn exhaustive_small_oracle(){
        for p in [17,65537,163841] {for a in 0u32..16 {for b in a..16 {
            for c in [1,2,p-1] {for e in [1,2,p-1] {
                let t=if a==b {let s=(c+e)%p;if s==0 {continue;}vec![(a,s)]}else{vec![(a,c),(b,e)]};
                let r=Row::new(2,4,p,&t);
                for h in 0u32..16 {if h.count_ones()+r.degree<=4 {assert_eq!(r.project(h),oracle(&t,h,2,p));}}
            }}
        }}}
    }
    #[test] fn frozen_generator_overlap_control(){
        for (p,src,expected) in [(65537,include_str!("depth14-p65537-D6.txt"),42450),
            (163841,include_str!("depth14-p163841-D6.txt"),34385)] {
            let nums:Vec<u32>=src.split_whitespace().map(|x|x.parse().unwrap()).collect();
            assert_eq!(&nums[..5],&[p,2,14,0,6]);assert_eq!(&nums[8..10],&[1,9]);assert_eq!(nums.len(),28);
            let terms:Vec<(u32,u32)>=nums[10..].chunks_exact(2).map(|q|(q[0],q[1])).collect();
            let row=Row::new(14,6,p,&terms);
            let result=row.project(32770);
            assert_eq!(result,Pivots{plus:Some(Lead{mask:49155,coeff:expected}),minus:None});
            assert_eq!(result,oracle(&terms,32770,14,p));
        }
    }
    #[test] #[should_panic] fn reject_duplicate(){Row::new(2,4,17,&[(1,1),(1,2)]);}
    #[test] #[should_panic] fn reject_inadmissible(){Row::new(2,1,17,&[(1,1)]).project(1);}
}
