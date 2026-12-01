//! Draft scheduling-only module for the chain-only depth-14 D6 checker.
//! Input IDs must refer to independently replayed, nonzero, monic rows with
//! recomputed leading masks. No polynomial identity is verified in this module.
//! Caller must check all input reductions and execute each emitted obligation;
//! a callback failure/cap is terminal. Not a closedness or historical certificate.
use std::collections::BTreeMap;

#[derive(Debug,Clone,Copy,PartialEq,Eq)]
pub enum Check { Pair(usize,usize), Carry(usize,u32) }
#[derive(Debug,Clone,Copy,PartialEq,Eq,Default)]
pub struct Counts { pub duplicate_pairs:u64, pub forest_pairs:u64,
    pub coprime_bridges:u64, pub carries:u64, pub masks:u64 }
fn root(parent:&mut [usize], mut i:usize)->usize {
    while parent[i]!=i { let p=parent[i]; parent[i]=parent[p]; i=parent[i]; }
    i
}
fn join(parent:&mut [usize],i:usize,j:usize) {
    let a=root(parent,i);let b=root(parent,j); if a!=b {parent[b]=a;}
}
fn masks_of_size<E,F:FnMut(u32)->Result<(),E>>(n:u32,k:u32,start:u32,mask:u32,f:&mut F)->Result<(),E> {
    if k==0 {return f(mask);}
    for j in start..=n-k {masks_of_size(n,k-1,j+1,mask|(1<<j),f)?;}
    Ok(())
}
/// Poll must enforce existing wall/RSS/proof/disk limits. Check must return Ok
/// only for an independently verified zero standard remainder, not a queued job.
/// Error type may distinguish timeout, negative remainder and malformed input.
pub fn plan<E,F,P>(n:u32,d:u32,leads:&[u32],mut check:F,mut poll:P)
    ->Result<Counts,E>
where F:FnMut(Check)->Result<(),E>, P:FnMut()->Result<(),E> {
    // This is an internal typed adapter; production parser must refuse invalid
    // dimensions and row metadata before invoking it. Panics cannot mean pass.
    assert!(n<=28 && d<=6 && d<=n);
    assert!(leads.iter().all(|&l| l<(1u32<<n) && l.count_ones()<=d));
    let mut reps=BTreeMap::<u32,usize>::new(); let mut counts=Counts::default();
    for (i,&l) in leads.iter().enumerate(){
        poll()?;
        if let Some(&j)=reps.get(&l){check(Check::Pair(j,i))?;counts.duplicate_pairs+=1;}
        else {reps.insert(l,i);}
    }
    // Process squarefree L by increasing degree. Every proper-lcm edge has
    // already been certified by induction; same-L bridges require checks.
    for w in 0..=d {
        masks_of_size(n,w,0,0,&mut |l| -> Result<(),E> {
            poll()?;counts.masks+=1;
            let mut rows=Vec::<(u32,usize)>::new(); let mut s=l;
            loop {if let Some(&i)=reps.get(&s){rows.push((s,i));}
                if s==0 {break;} s=(s-1)&l;
            }
            if rows.len()<2 {return Ok(());}
            let mut parent:Vec<usize>=(0..rows.len()).collect();
            // A proper-lcm edge exists iff both leads omit a common bit of L.
            let mut bucket=[None::<usize>;28];
            for (i,&(m,_)) in rows.iter().enumerate(){
                let mut missing=l^m;
                while missing!=0 {
                    let b=missing.trailing_zeros() as usize;missing&=missing-1;
                    if let Some(j)=bucket[b]{join(&mut parent,i,j);}else{bucket[b]=Some(i);}
                }
            }
            // Prefer free coprime bridges (bounded by 64 representatives at D6).
            for i in 0..rows.len(){for j in 0..i{
                if rows[i].0 & rows[j].0==0 && root(&mut parent,i)!=root(&mut parent,j){
                    join(&mut parent,i,j);counts.coprime_bridges+=1;
                }
            }}
            for i in 1..rows.len(){
                if root(&mut parent,i)!=root(&mut parent,0){
                    debug_assert_eq!(rows[i].0|rows[0].0,l);
                    check(Check::Pair(rows[0].1,rows[i].1))?;
                    join(&mut parent,0,i);counts.forest_pairs+=1;
                }
            }
            Ok(())
        })?;
    }
    // Only inclusion-minimal distinct leads need carry checks. For nonminimal
    // leads, use their G/G pair and a strict-divisor carry or coprime chain pair.
    for (&l,&i) in &reps {
        poll()?;
        if l.count_ones()>=d || l==0 {continue;}
        let mut s=(l-1)&l; let mut nonminimal=false;
        loop {if reps.contains_key(&s){nonminimal=true;break;}
            if s==0{break;}s=(s-1)&l;
        }
        if nonminimal{continue;}
        let mut bits=l;
        while bits!=0{poll()?;let b=bits.trailing_zeros();bits&=bits-1;
            check(Check::Carry(i,b))?;counts.carries+=1;}
    }
    Ok(counts)
}
#[cfg(test)]
mod tests {
    use super::*;
    fn run(leads:&[u32])->(Counts,Vec<Check>){let mut checks=Vec::new();
        let c=plan::<(),_,_>(3,3,leads,|x|{checks.push(x);Ok(())},||Ok(())).unwrap();(c,checks)}
    #[test]fn triangle_needs_two_edges(){let(c,_)=run(&[3,5,6]);assert_eq!((c.forest_pairs,c.carries,c.masks),(2,6,8));}
    #[test]fn lower_lcm_and_free_bridge(){let(c,_)=run(&[1,3,6]);assert_eq!((c.forest_pairs,c.carries),(1,3));assert!(c.coprime_bridges>=1);}
    #[test]fn duplicate_lead_not_silently_discarded(){let(c,v)=run(&[3,3]);assert_eq!((c.duplicate_pairs,c.forest_pairs,c.carries),(1,0,2));assert!(v.contains(&Check::Pair(0,1)));}
    #[test]fn negative_callback_stops(){let r=plan::<&str,_,_>(3,3,&[3,5,6],|_|Err("nonzero remainder"),||Ok(()));assert_eq!(r,Err("nonzero remainder"));}
    #[test]fn poll_cap_stops_even_when_no_pairs(){let r=plan::<&str,_,_>(3,3,&[],|_|Ok(()),||Err("capped"));assert_eq!(r,Err("capped"));}
    #[test]fn six_complements(){let v:Vec<u32>=(0..6).map(|b|63^(1<<b)).collect();let c=plan::<(),_,_>(6,6,&v,|_|Ok(()),||Ok(())).unwrap();assert_eq!((c.forest_pairs,c.carries),(5,30));}
    #[test]fn degree_budget(){let(c,_)=run(&[7]);assert_eq!((c.forest_pairs,c.carries),(0,0));}
}
