//! Local candidate, not an authenticated proof replay or a closure checker.
mod orbit_pivots;
use orbit_pivots::{Lead, Pivots, Row};
use std::collections::BTreeMap;
fn swap(m:u32,k:u32)->u32 { let b=(1<<k)-1; ((m&b)<<k)|(m>>k) }
fn key(m:u32)->(u32,u32) {(m.count_ones(),m)}
fn lead(terms:impl Iterator<Item=(u32,u32)>)->Lead {
    let (mask,coeff)=terms.max_by_key(|&(m,_)|key(m)).unwrap(); Lead{mask,coeff}
}
fn optional(mask:u32,coeff:u32)->Option<Lead> { (coeff!=0).then_some(Lead{mask,coeff}) }
fn sum(a:u32,b:u32,p:u32)->u32 { ((u64::from(a)+u64::from(b))%u64::from(p)) as u32 }
fn neg(a:u32,p:u32)->u32 { if a==0 {0}else{p-a} }
#[derive(Clone,Copy,Debug,Eq,PartialEq)]
pub enum Path { Fast, Exact }
pub struct Hybrid { k:u32,d:u32,p:u32, f:Lead,sf:Lead, symmetric:bool, row:Row }
impl Hybrid {
    pub fn new(k:u32,d:u32,p:u32,terms:&[(u32,u32)])->Self {
        let row=Row::new(k,d,p,terms);
        let map:BTreeMap<_,_>=terms.iter().copied().collect();
        let symmetric=terms.iter().all(|&(m,c)|map.get(&swap(m,k))==Some(&c));
        Self{k,d,p,f:lead(terms.iter().copied()),sf:lead(terms.iter().map(|&(m,c)|(swap(m,k),c))),symmetric,row}
    }
    pub fn project(&self,h:u32)->(Pivots,Path) {
        assert!(h<(1<<(2*self.k)) && h.count_ones()+self.f.mask.count_ones()<=self.d);
        let sh=swap(h,self.k); let p=self.p;
        // If h and f are both symmetric, the product is symmetric. This proves
        // the zero minus sector, not just cancellation of its leading term.
        if self.symmetric && h==sh && (h&self.f.mask)==0 {
            return (Pivots{plus:optional(h|self.f.mask,sum(self.f.coeff,self.f.coeff,p)),minus:None},Path::Fast);
        }
        // Both ordinary leading products are carry-free; the lemma in the
        // predecessor checkpoint gives their exact quotient leading terms.
        if h&self.f.mask==0 && sh&self.sf.mask==0 {
            let a=h|self.f.mask; let b=sh|self.sf.mask;
            let x=self.f.coeff; let y=self.sf.coeff;
            let out=match key(a).cmp(&key(b)) {
                std::cmp::Ordering::Greater=>Pivots{plus:optional(a,x),minus:optional(a,x)},
                std::cmp::Ordering::Less=>Pivots{plus:optional(b,y),minus:optional(b,neg(y,p))},
                std::cmp::Ordering::Equal=>Pivots{plus:optional(a,sum(x,y,p)),minus:optional(a,sum(x,neg(y,p),p))},
            };
            // A cancelled leading term does not prove the projection is zero.
            if out.plus.is_some() && out.minus.is_some() {return (out,Path::Fast);}
        }
        (self.row.project(h),Path::Exact)
    }
}
fn binom(n:u32,k:u32)->u64 {
    if k>n{return 0;} let mut a=1u64;
    for i in 0..k {a=a*u64::from(n-i)/u64::from(i+1);} a
}
// Exact multiplier-space dimensions, conditional on generator invertibility,
// swap symmetry, and the admissibility proof. No addition to other row counts.
pub fn cone_dimensions(k:u32,budget:u32)->(u64,u64,u64) {
    assert!(k<=14&&budget<=6);
    let total:u64=(0..=budget).map(|j|binom(2*k,j)).sum();
    let fixed:u64=(0..=budget/2).map(|j|binom(k,j)).sum();
    ((total+fixed)/2,(total-fixed)/2,total)
}
#[cfg(test)]
mod tests {
    use super::*;
    use std::collections::BTreeSet;
    fn powmod(mut a:u64,mut e:u64,p:u64)->u64 {let mut r=1;while e>0 {if e&1==1{r=r*a%p;}a=a*a%p;e>>=1;}r}
    fn prime(p:u64)->bool {p>=2 && !(2..).take_while(|d|d*d<=p).any(|d|p%d==0)}
    fn parse(src:&str,p:u32)->Vec<(u32,u32)> {
        let n:Vec<u32>=src.split_whitespace().map(|s|s.parse().unwrap()).collect();
        assert_eq!(&n[..10],&[p,2,14,0,6,1800,500000,150000000,1,9]); assert_eq!(n.len(),28);
        n[10..].chunks_exact(2).map(|q|(q[0],q[1])).collect()
    }
    fn visit(h:u32,next:u32,left:u32,n:u32,f:&mut impl FnMut(u32)) {
        f(h); if left==0{return;} for b in next..n {visit(h|(1<<b),b+1,left-1,n,f);}
    }
    #[test] fn exact_frozen_generator_identity_and_unit_condition() {
        for (p,a,t,y,src) in [(65537u64,1u64,4271u64,11720u64,include_str!("depth14-p65537-D6.txt")),(163841,3,73730,28291,include_str!("depth14-p163841-D6.txt"))] {
            assert!(prime(p)); assert_eq!((p-1)%32768,0);
            assert_eq!(powmod(t,(p-1)/2,p),p-1); assert_ne!(y,0);
            assert_eq!(y*y%p,t*(t*t%p+a)%p);
            assert_eq!(powmod((t*t+a)%p,(p-1)/2,p),p-1);
            let t2=t*t%p; let c=|x:u64| (x%p) as u32;
            let expected=vec![(0,c(a*a)),(1,c(2*p-2*a*t%p)),(2,c(t2)),(16384,c(2*p-2*a*t%p)),(16385,c(4*p-(2*t2+2*a)%p)),(16386,c(2*p-2*t%p)),(32768,c(t2)),(32769,c(2*p-2*t%p)),(32770,1)];
            assert_eq!(parse(src,p as u32),expected);
        }
    }
    #[test] fn frozen_matched_hybrid_panel() {
        for (p,src) in [(65537,include_str!("depth14-p65537-D6.txt")),(163841,include_str!("depth14-p163841-D6.txt"))] {
            let t=parse(src,p); let hybrid=Hybrid::new(14,6,p,&t);let exact=Row::new(14,6,p,&t);
            let(mut fast,mut fallback)=(0,0); let(mut plus,mut minus)=(BTreeSet::new(),BTreeSet::new());
            visit(0,0,4,28,&mut |h|{let (v,path)=hybrid.project(h);assert_eq!(v,exact.project(h)); match path{Path::Fast=>fast+=1,Path::Exact=>fallback+=1};if let Some(l)=v.plus{plus.insert(l.mask);}if let Some(l)=v.minus{minus.insert(l.mask);}});
            assert_eq!(fast+fallback,24158); assert!(fast>0&&fallback>0);
            let (rp,rm,_) = cone_dimensions(14,4);
            assert!(plus.len() as u64<=rp && minus.len() as u64<=rm);
            eprintln!("p={p} fast={fast} fallback={fallback} distinct_plus={} distinct_minus={}",plus.len(),minus.len());
        }
    }
    #[test] fn exhaustive_hybrid_equivalence() {
        for p in [17,65537,163841] {for a in 0u32..16 {for b in a..16 {for x in [1,2,p-1] {for y in [1,2,p-1] {
            let t=if a==b {let z=(x+y)%p;if z==0{continue;}vec![(a,z)]}else{vec![(a,x),(b,y)]};
            let r=Hybrid::new(2,4,p,&t);let e=Row::new(2,4,p,&t);
            for h in 0u32..16 {if h.count_ones()+r.f.mask.count_ones()<=4 {assert_eq!(r.project(h).0,e.project(h));}}
        }}}}}
    }
    #[test] fn cone_count_and_zero_divisor_control() {
        assert_eq!(cone_dimensions(14,4),(12132,12026,24158));
        // In F17[X,Y]/(X^4-1,Y^4-1), f=1-X^2 and h=1+X^2
        // are nonzero of mask degree one, but f*h=0. Hence no generic
        // injectivity assertion is valid without the unit condition.
        assert_eq!((1u32+16)%17,0); // coefficients of X^2 cancel
        assert_eq!((1u32+16)%17,0); // constant after X^4 reduces to 1
    }
}
