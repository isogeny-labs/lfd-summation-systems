// Bounded post-SCC count-only control; no frozen graphs or trace evaluation.
// Rust 1.90.0, edition 2021. The predecessor is included unchanged.
mod predecessor {
    include!("../sign-order31-core-excursion-oracle-20261202/fused_compaction.rs");
    pub(super) fn matched(s: &[u8], e: &[(usize,usize,u8)], k: u32)
        -> (Vec<usize>, usize, usize, u64, u64)
    {
        let ids = components(s.len(), e);
        let keep: Vec<_> = e.iter().copied().filter(|&(u,v,_)| ids[u]==ids[v]).collect();
        let (_, counts) = fused(make(s.len(),e), &ids,s,k,Meter{
            baseline:(s.len()+e.len()) as u64, cap:20_000_000,reused:0,additional:0
        }).unwrap();
        assert_eq!((counts.w1,counts.w2),reference(&keep,s,k));
        (ids,counts.vertices,counts.edges,counts.w1,counts.w2)
    }
}
const STATE_CAP: usize = 200_000;
const EDGE_CAP: usize = 2_000_000;
const WORK_CAP: u64 = 20_000_000;
const LANE_MAX: u64 = 65_535;
#[derive(Debug,PartialEq,Eq)]
enum Stop { Invalid, Overflow, Capacity, Allocation, Budget(&'static str) }
#[derive(Debug,PartialEq,Eq)]
struct Graph { offset: Vec<usize>, edge: Vec<u32>, coefficient: Vec<u8> }
#[derive(Debug,PartialEq,Eq)]
struct DeadReverse { offset: Vec<usize>, edge: Vec<u32> }
#[derive(Debug,PartialEq,Eq)]
struct Counts {
    w1:u64, w2:u64, p:u64, q:u64, cyclic_vertices:u64, cyclic_edges:u64,
    nonzero_words:u64, reused:u64, extra:u64, packed_capacity:usize,
    packed_payload_bytes:usize, reverse_offset_capacity:usize, reverse_edge_capacity:usize
}
fn sum(a:u64,b:u64)->Result<u64,Stop>{a.checked_add(b).ok_or(Stop::Overflow)}
fn mul(a:u64,b:u64)->Result<u64,Stop>{a.checked_mul(b).ok_or(Stop::Overflow)}
fn lane(word:u64,i:usize)->u64{(word>>(16*i))&LANE_MAX}
fn increment(word:&mut u64,i:usize)->Result<(),Stop>{
    if i>=4 {return Err(Stop::Invalid);}
    if lane(*word,i)==LANE_MAX {return Err(Stop::Overflow);}
    *word=sum(*word,1u64<<(16*i))?;
    Ok(())
}
fn guard_core(c:usize)->Result<(),Stop>{
    if c>LANE_MAX as usize {Err(Stop::Overflow)}else{Ok(())}
}
struct Meter { baseline:u64,cap:u64,reused:u64,extra:u64 }
impl Meter {
    fn charge(&mut self,n:u64,stage:&'static str)->Result<(),Stop>{
        let next=sum(self.extra,n)?;
        if sum(self.baseline,next)?>self.cap {return Err(Stop::Budget(stage));}
        self.extra=next; Ok(())
    }
    fn reuse(&mut self)->Result<(),Stop>{
        self.reused=sum(self.reused,1)?;
        if self.reused>self.baseline {return Err(Stop::Invalid);}
        Ok(())
    }
}
// Preconditions: SCC labels are final, aggregate edges are unique per ordered
// pair, supplied core count is certified by predecessor. Reverse ownership is
// consumed only after DFS; this function never reads the old reverse contents.
// Small controls validate uniqueness outside the projection meter. Production
// integration must certify it from class construction, not add an unpriced scan.
fn project(g:&Graph,mut rev:DeadReverse,ids:&[usize],s:&[u8],c:usize,k:u32,
           baseline:u64,cap:u64)->Result<Counts,Stop>{
    let n=s.len(); let e=g.edge.len();
    if n>STATE_CAP || e>EDGE_CAP || g.edge.capacity()>EDGE_CAP ||
        rev.edge.capacity()>EDGE_CAP || g.coefficient.capacity()>EDGE_CAP ||
        g.offset.capacity()>STATE_CAP+1 || rev.offset.capacity()>STATE_CAP+1
        {return Err(Stop::Capacity);}
    if !(2..=3).contains(&k) || c>n || ids.len()!=n || g.offset.len()!=n+1 ||
        rev.offset.len()!=n+1 || rev.edge.len()!=e || g.coefficient.len()!=e ||
        g.offset.first()!=Some(&0) || g.offset.last()!=Some(&e) ||
        cap>WORK_CAP || baseline>cap {return Err(Stop::Invalid);}
    guard_core(c)?;
    let mut meter=Meter{baseline,cap,reused:0,extra:0};
    let old_capacity=(rev.offset.capacity(),rev.edge.capacity());
    meter.charge(n as u64,"packed-init")?;
    let mut arms=Vec::<u64>::new();
    arms.try_reserve_exact(n).map_err(|_|Stop::Allocation)?;
    if arms.capacity()>STATE_CAP {return Err(Stop::Capacity);}
    arms.resize(n,0);
    let mut q=0usize; let mut p=0u64; let mut a=0u64; let mut ec=0u64;
    let mut seen_core=0usize;
    for v in 0..n {
        meter.reuse()?;
        if u32::from(s[v])>=k || g.offset[v]>g.offset[v+1] || g.offset[v+1]>e
            {return Err(Stop::Invalid);}
        if s[v]==0 {seen_core+=1;}
        meter.charge(1,"offset-write")?;
        rev.offset[v]=q;
        let before=ec;
        for i in g.offset[v]..g.offset[v+1] {
            meter.reuse()?;
            let w=g.edge[i] as usize;
            if w>=n || u32::from(s[w])>=k {return Err(Stop::Invalid);}
            if ids[v]!=ids[w] {continue;}
            ec=sum(ec,1)?;
            let x=g.coefficient[i];
            if x==0 || u32::from(x)>=1u32<<k {return Err(Stop::Invalid);}
            let r=x.trailing_zeros() as i32+i32::from(s[w])-i32::from(s[v])-i32::from(s[w]>0);
            if r<0 {return Err(Stop::Invalid);}
            if (s[v]==0)!=(s[w]==0) && r<(k-1) as i32 {
                let (j,l)=if s[v]==0 {(w,r as usize)}else{(v,2+r as usize)};
                meter.charge(1,"arm-increment")?;
                increment(&mut arms[j],l)?;
                p=sum(p,1)?;
            } else if k==3 && s[v]>0 && s[w]>0 && r==0 {
                meter.charge(1,"projected-destination-write")?;
                if q>=rev.edge.len(){return Err(Stop::Invalid);}
                rev.edge[q]=g.edge[i]; q+=1;
            }
        }
        if ec!=before {a=sum(a,1)?;}
    }
    if seen_core!=c {return Err(Stop::Invalid);}
    meter.charge(1,"terminal-offset-write")?;
    rev.offset[n]=q;
    let (mut w1,mut w2,mut nonzero)=(0u64,0u64,0u64);
    for v in 0..n {
        meter.charge(1,"vertex-fold")?;
        let word=arms[v];
        if word!=0 {
            nonzero=sum(nonzero,1)?;
            meter.charge(1,"w1-term")?;
            w1=sum(w1,mul(lane(word,0),lane(word,2))?)?;
            if k==3 {
                meter.charge(2,"w1-term")?;
                w1=sum(w1,sum(mul(lane(word,1),lane(word,2))?,
                              mul(lane(word,0),lane(word,3))?)?)?;
            }
        }
        // Important: projected edges are visited even if this packed word is zero.
        for i in rev.offset[v]..rev.offset[v+1] {
            meter.charge(1,"projected-edge-visit")?;
            meter.charge(1,"w2-term")?;
            w2=sum(w2,mul(lane(word,0),lane(arms[rev.edge[i] as usize],2))?)?;
        }
    }
    let q=q as u64;
    if meter.reused!=(n+e) as u64 || sum(p,q)?>ec || nonzero>a ||
        old_capacity!=(rev.offset.capacity(),rev.edge.capacity()){return Err(Stop::Invalid);}
    let terms=if k==3{3}else{1};
    let exact=3*n as u64+1+p+3*q+terms*nonzero;
    if meter.extra!=exact || exact>3*n as u64+1+3*a+3*ec {return Err(Stop::Invalid);}
    Ok(Counts{w1,w2,p,q,cyclic_vertices:a,cyclic_edges:ec,nonzero_words:nonzero,
        reused:meter.reused,extra:meter.extra,packed_capacity:arms.capacity(),
        packed_payload_bytes:arms.capacity().checked_mul(std::mem::size_of::<u64>()).ok_or(Stop::Overflow)?,
        reverse_offset_capacity:old_capacity.0,reverse_edge_capacity:old_capacity.1})
}
// Test setup, not production-meter work. Actual reverse CSR contents are
// deliberately poisoned after SCC labels are obtained to detect stale reads.
fn setup(n:usize,e:&[(usize,usize,u8)])->(Graph,DeadReverse){
    let mut unique=std::collections::BTreeSet::new();
    let mut g=Graph{offset:vec![0],edge:vec![],coefficient:vec![]};
    for &(v,w,_) in e {assert!(v<n && w<n && unique.insert((v,w)));}
    for v in 0..n {
        for &(i,j,x) in e {if i==v {g.edge.push(j as u32);g.coefficient.push(x);}}
        g.offset.push(g.edge.len());
    }
    (g,DeadReverse{offset:vec![usize::MAX;n+1],edge:vec![u32::MAX;e.len()]})
}
fn verify(s:&[u8],e:&[(usize,usize,u8)],k:u32){
    let (ids,a,ec,w1,w2)=predecessor::matched(s,e,k);
    let (g,rev)=setup(s.len(),e);
    let base=(s.len()+e.len()) as u64;
    let c=s.iter().filter(|&&x|x==0).count();
    let run=|cap|project(&g,DeadReverse{offset:rev.offset.clone(),edge:rev.edge.clone()},&ids,s,c,k,base,cap);
    let out=run(WORK_CAP).unwrap();
    assert_eq!((out.w1,out.w2,out.cyclic_vertices,out.cyclic_edges),(w1,w2,a as u64,ec as u64));
    assert_eq!(out.reused,base);
    assert!(out.packed_capacity>=s.len());
    assert_eq!(out.packed_payload_bytes,8*out.packed_capacity);
    assert_eq!(out.reverse_offset_capacity,rev.offset.clone().capacity());
    assert_eq!(out.reverse_edge_capacity,rev.edge.clone().capacity());
    assert_eq!(run(base+out.extra),Ok(out));
    // Even the zero-vertex case charges the terminal offset write.
    let full=run(WORK_CAP).unwrap();
    assert!(matches!(run(base+full.extra-1),Err(Stop::Budget(_))));
}
#[test]
fn packed_matched_panel(){
    let mut cases=0;
    for k in 2..=3u32 {
        for code in 0..k.pow(3) {
            let s=[(code%k) as u8,(code/k%k) as u8,(code/k/k) as u8];
            for mask in 0..512u32 {
                for delta in 0..=1i32 {
                    let mut e=Vec::new();
                    for i in 0..3 {for j in 0..3 {
                        if mask&(1<<(i*3+j))==0{continue;}
                        let v=(i32::from(s[i])-i32::from(s[j])+i32::from(s[j]>0)).max(0)+delta;
                        if v<k as i32 {e.push((i,j,1u8<<v));}
                    }}
                    verify(&s,&e,k);cases+=1;
                }
            }
        }
    }
    assert_eq!(cases,35_840);
    println!("PASS: {cases} matched deterministic packed graph invocations (not distinct inputs)");
}
#[test]
fn packed_hand_and_guards(){
    verify(&[0,1,0,0,0],&[(0,4,1),(0,1,1),(0,2,3),(1,0,2),(1,1,2),(2,2,5)],3);
    verify(&[0,1,1],&[(0,1,1),(1,0,4),(0,2,1),(2,0,4)],3);
    verify(&[0,2],&[(0,1,1),(1,0,4),(1,1,2)],3);
    verify(&[],&[],2);
    verify(&[0,0,0],&[(0,1,1),(1,2,3)],3);
    // Noncore cycle with no arms; must retain projected edges, w2=0.
    verify(&[1,1],&[(0,1,2),(1,0,2)],3);
    // Mixed slack arms, two cores and two noncore vertices.
    verify(&[0,0,1,1],&[(0,2,1),(1,2,2),(2,0,2),(2,1,4),
                        (2,3,2),(3,0,2),(0,3,1),(3,2,2)],3);
    for i in 0..4 {
        let shift=16*i;
        let mut word=u64::MAX^(1u64<<shift);
        assert_eq!(lane(word,i),65534);
        assert_eq!(increment(&mut word,i),Ok(()));
        assert_eq!(word,u64::MAX);
        assert_eq!(increment(&mut word,i),Err(Stop::Overflow));
        assert_eq!(word,u64::MAX);
    }
    assert_eq!(guard_core(65535),Ok(()));
    assert_eq!(guard_core(65536),Err(Stop::Overflow));
    assert_eq!(sum(u64::MAX,1),Err(Stop::Overflow));
    assert_eq!(mul(u64::MAX,2),Err(Stop::Overflow));
    let (g,rev)=setup(1,&[(0,0,1)]);
    assert_eq!(project(&g,rev,&[0],&[1],0,3,2,100),Err(Stop::Invalid));
    let (g,rev)=setup(1,&[]);
    assert_eq!(project(&g,rev,&[0],&[0],0,3,1,100),Err(Stop::Invalid));
}
