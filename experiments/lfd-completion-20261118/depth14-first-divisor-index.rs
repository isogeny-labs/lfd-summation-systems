//! LFD-DEPTH14-INPUT-CERTIFICATE; k=14,D=6, p=65537 and 163841 only.
//! Written proof and uncompiled Rust candidate, not a closedness certificate.
//!
//! The independent compact_conditions_independent.py (blob
//! 04e2029744f904067f86e243efa5a3b77eb04764) scans all candidate leads in their
//! original order at each reduction step. For chain-only squarefree masks,
//! divisibility is subset inclusion. Let E(M) be the earliest exact lead ID
//! at M or infinity. Let F(M) be the earliest ID among all leads contained in M.
//! Then F(M)=min(E(M), min_{b in M} F(M without b)), since every proper subset
//! omits a bit. Induction on weight proves the recurrence, including empty
//! mask, duplicates and absent divisors. It preserves the original first
//! divisor, not just any divisor. Thus with identical polynomials and
//! normal-form arithmetic each reduction step and remainder is unchanged.
//! A graded colex index offsets each weight by sum of smaller binomials and
//! ranks set-bit positions b_1<...<b_w by sum_i C(b_i,i). This is bijective:
//! subsets ordered by largest bit occupy consecutive binomial-sized blocks,
//! then apply induction to the remaining bits. Colex within weight is numeric
//! mask order. Every deletion lies in the prior weight. No auxiliary variables.
//! D6 n28: 499178 slots, 1996712 bytes of u32 payload; exactly 2844352 deletion
//! comparisons (28*sum_{j=0}^5 C(27,j)), plus row insertion and rank costs.
//! Each query takes <=6 binomial lookups, versus up to |G| divisibility tests;
//! no measured speedup, and preflight time/RSS must be charged.
//! This does not change membership replay, pair/carry proof or frozen hashes.
//! Source review: compact_replay.rs eef7348aff226af08d8d93ba03ad73039a8c88cf
//! checks row identities, not closedness. Forest scheduler blob
//! 988c2c51fd4ed4227d5b06dd238879d81b33bfe6 can use this index only with
//! an actual independently verified standard-remainder callback.
//! Hand control leads [3,1,3,0,4]: queries 3->0, 4->3, 2->3;
//! duplicate lead retains first ID, earlier constant beats later exact row.
//! A lowest-degree selection changes the trace at mask 3 and is not this arm.
//! All prepared tests below are UNEXECUTED.
//!
//! Run report: GPT-6.2, exact serving build/effort/run hash unknown; no
//! worker/cap controls exposed, peak one coordinator, no independent review.
//! Main startup 69f9bedca02ba0ae40aca7c513afc9a69c84e49a; successor base
//! a93d1ff4b82c59dfcde855b727cfa59581ed571e. #166/#167/#179/#192 merged;
//! #197 externally marked ready before substantive push; #198 successor.
//! AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; goal_brief
//! 3a3e94b050f1960a7ea721aea729f582f8885dfd; scoped AGENTS and daily log 404.
//! README 8a13b1f738976627a5c9fc118e9de1ea057a492c; previous rank gate
//! 83d78a43255bce046eab3d1da94b37ad98760e9c read. Exact lead search in
//! research-kb, knowledge, workspace no matches, dedicated service not exposed.
//! Workspace index 418a8fe17f13640d3d12c931894d37ce306b51b5 no depth14 entry;
//! no settled result to promote. This file is the draft handoff.
//! Requirements 54c43bed76dd00a1d49d2c35ae0073d1a9d60438: both flags false;
//! p65537 eeac52ef422214ffe21d411fa9b6da488de2b63e20871875dbd94e81cb3d8c38
//! / a58c6c7d982c6f3e1144d8a79223e23aeba34bd965f940ffe8a9182defd0fb24;
//! p163841 e0c4afd72517d56c3b0f78369ce9aaee4a7872b087cdaf383b4c682e5676c170
//! / 44a89923b4cee5ef2a831892a83a24f0df98a325fbcbafbc70ec0bb77efde905.
//! These are frozen metadata, not recovered historical basis/proof bytes.
//! command -v rustc cargo git gh: git only; git ls-remote DNS failure.
//! No Rust tests, paid compute, random draws, replay, new lifts, timings.
//! Next: on authorized local host authenticate actual archives, record
//! rustc --version --verbose and run rustc --edition=2021 --test
//! depth14-first-divisor-index.rs -o /tmp/depth14-index-tests;
//! /tmp/depth14-index-tests --test-threads=1. Compare linear/indexed reducer
//! traces including failed/capped cases on same frozen small controls, then
//! exhaustive versus forest on authenticated inputs. Retain existing limits,
//! require independent review. Complete original replay or replacement+lift.
//! Disposition active 0/2; no completion flag or resource limit changed.
const NONE:u32=u32::MAX;
#[derive(Debug,PartialEq,Eq)]
pub enum Error{Domain,RowCount,Mask,Cap}
pub struct PivotIndex{n:u32,d:u32,c:[[usize;7];29],off:[usize;7],first:Vec<u32>}
impl PivotIndex{
    fn rank(&self,mut m:u32)->usize{
        let mut r=self.off[m.count_ones() as usize];
        let mut i=1;
        while m!=0{r+=self.c[m.trailing_zeros() as usize][i];m&=m-1;i+=1;}
        r
    }
    fn valid(&self,m:u32)->bool{m<(1u32<<self.n)&&m.count_ones()<=self.d}
    pub fn build<F:FnMut()->bool>(n:u32,d:u32,leads:&[u32],mut poll:F)->Result<Self,Error>{
        if n>28||d>6||d>n{return Err(Error::Domain)}
        if leads.len()>=NONE as usize{return Err(Error::RowCount)}
        let mut c=[[0usize;7];29];
        for i in 0..=28{c[i][0]=1;for j in 1..=6{if i>0{c[i][j]=c[i-1][j-1]+c[i-1][j];}}}
        let mut off=[0usize;7];
        for w in 1..=d as usize{off[w]=off[w-1]+c[n as usize][w-1];}
        let size=off[d as usize]+c[n as usize][d as usize];
        if !poll(){return Err(Error::Cap)}
        let mut a=Self{n,d,c,off,first:vec![NONE;size]};
        for (i,&m) in leads.iter().enumerate(){
            if !poll(){return Err(Error::Cap)}
            if !a.valid(m){return Err(Error::Mask)}
            let j=a.rank(m);a.first[j]=a.first[j].min(i as u32);
        }
        for w in 1..=d{
            let mut m=(1u32<<w)-1;
            while m<(1u32<<n){
                if !poll(){return Err(Error::Cap)}
                let j=a.rank(m);let mut b=m;let mut v=a.first[j];
                while b!=0{let bit=b&b.wrapping_neg();v=v.min(a.first[a.rank(m^bit)]);b^=bit;}
                a.first[j]=v;
                let low=m&m.wrapping_neg();let next=m+low;
                m=next|(((m^next)>>2)/low);
            }
        }
        if !poll(){return Err(Error::Cap)}
        Ok(a)
    }
    pub fn first_divisor(&self,m:u32)->Result<Option<usize>,Error>{
        if !self.valid(m){return Err(Error::Mask)}
        let v=self.first[self.rank(m)];Ok(if v==NONE{None}else{Some(v as usize)})
    }
}
#[cfg(test)]
mod tests{
    use super::*;
    fn linear(g:&[u32],m:u32)->Option<usize>{g.iter().position(|&l|l&m==l)}
    #[test]fn duplicates_and_order(){
        let g=[3,1,3,0,4];let a=PivotIndex::build(3,3,&g,||true).unwrap();
        for m in 0..8{assert_eq!(a.first_divisor(m).unwrap(),linear(&g,m));}
        assert_eq!(a.first_divisor(3),Ok(Some(0)));assert_eq!(a.first_divisor(4),Ok(Some(3)));
    }
    #[test]fn exhaustive_small_sets(){
        let all:Vec<u32>=(0u32..16).filter(|m|m.count_ones()<=2).collect();
        for sel in 0..(1usize<<all.len()){
            let mut g:Vec<u32>=all.iter().enumerate().filter_map(|(i,&m)|if sel&(1<<i)!=0{Some(m)}else{None}).collect();
            for _ in 0..2{let a=PivotIndex::build(4,2,&g,||true).unwrap();
                for &m in &all{assert_eq!(a.first_divisor(m).unwrap(),linear(&g,m));}g.reverse();}
        }
    }
    #[test]fn refusals(){
        assert!(matches!(PivotIndex::build(29,6,&[],||true),Err(Error::Domain)));
        assert!(matches!(PivotIndex::build(3,2,&[8],||true),Err(Error::Mask)));
        assert!(matches!(PivotIndex::build(3,2,&[7],||true),Err(Error::Mask)));
        let mut c=0;assert!(matches!(PivotIndex::build(3,2,&[1],||{c+=1;c<4}),Err(Error::Cap)));
        let a=PivotIndex::build(3,2,&[],||true).unwrap();assert_eq!(a.first_divisor(7),Err(Error::Mask));assert_eq!(a.first_divisor(1),Ok(None));
    }
    #[test]fn frozen_bijection(){
        let a=PivotIndex::build(28,6,&[0],||true).unwrap();assert_eq!(a.first.len(),499178);
        let mut seen=vec![false;a.first.len()];
        fn visit(a:&PivotIndex,s:&mut[bool],start:u32,left:u32,m:u32){
            if left==0{let j=a.rank(m);assert!(!s[j]);s[j]=true;assert_eq!(a.first_divisor(m),Ok(Some(0)));return}
            for b in start..=a.n-left{visit(a,s,b+1,left-1,m|(1<<b));}
        }
        for w in 0..=6{visit(&a,&mut seen,0,w,0);}assert!(seen.iter().all(|v|*v));
    }
}
