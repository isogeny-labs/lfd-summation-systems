// Small deterministic qualification of fused SCC retention and slack counting.
// No frozen order-31 graph construction, no high-degree traces.
// Rust 1.90.0, edition 2021, dependency-free.
#[derive(Clone, Debug, PartialEq, Eq)]
struct Graph {
    offset: Vec<usize>,
    edge: Vec<usize>,
    coefficient: Vec<u8>,
}
#[derive(Debug, PartialEq, Eq)]
enum Stop {
    Invalid,
    Budget(&'static str),
    Overflow,
}
#[derive(Debug, PartialEq, Eq)]
struct Counts {
    vertices: usize,
    edges: usize,
    w1: u64,
    w2: u64,
    reused_scan: u64,
    additional: u64,
}
struct Meter {
    baseline: u64,
    cap: u64,
    reused: u64,
    additional: u64,
}
impl Meter {
    fn extra(&mut self, amount: u64, stage: &'static str) -> Result<(), Stop> {
        let next = self.additional.checked_add(amount).ok_or(Stop::Overflow)?;
        if self.baseline.checked_add(next).ok_or(Stop::Overflow)? > self.cap {
            return Err(Stop::Budget(stage));
        }
        self.additional = next;
        Ok(())
    }
    fn reuse(&mut self) -> Result<(), Stop> {
        self.reused = self.reused.checked_add(1).ok_or(Stop::Overflow)?;
        if self.reused > self.baseline {
            return Err(Stop::Invalid);
        }
        Ok(())
    }
}
fn product(a: u64, b: u64) -> Result<u64, Stop> {
    a.checked_mul(b).ok_or(Stop::Overflow)
}
fn add(a: u64, b: u64) -> Result<u64, Stop> {
    a.checked_add(b).ok_or(Stop::Overflow)
}
fn slack(k: u32, a: u8, s: u8, t: u8) -> Result<i32, Stop> {
    if a == 0 || u32::from(a) >= 1u32 << k || u32::from(s) >= k || u32::from(t) >= k {
        return Err(Stop::Invalid);
    }
    let r = a.trailing_zeros() as i32 + i32::from(t) - i32::from(s) - i32::from(t > 0);
    if r < 0 { Err(Stop::Invalid) } else { Ok(r) }
}
// Input CSR and SCC ids must be valid; SCC ids are supplied by predecessor.
// A censored mutation is not a valid output graph. Ownership is consumed.
// Histograms and additional charges are explicitly separate from reused scan.
// Slot limits here are only forward edge slots and histogram counters;
// predecessor allocations, capacities, and full integration are not qualified.
fn fused(mut g: Graph, ids: &[usize], s: &[u8], k: u32, mut m: Meter)
    -> Result<(Graph, Counts), Stop>
{
    if !(2..=3).contains(&k) || ids.len() != s.len() || g.offset.len() != s.len()+1
        || g.edge.len()!=g.coefficient.len() || g.offset.first()!=Some(&0)
        || g.offset.last()!=Some(&g.edge.len()) || m.baseline > m.cap
    { return Err(Stop::Invalid); }
    let n = s.len();
    // Four dense counters per input vertex, not per cyclic vertex.
    m.extra(product(n as u64, 4)?, "histogram-init")?;
    let mut arms = vec![[0u64;4]; n];
    let mut read_start = 0;
    let mut p = 0;
    let mut vertices = 0;
    for v in 0..n {
        m.reuse()?;
        let end = g.offset[v+1];
        if end < read_start || end > g.edge.len() { return Err(Stop::Invalid); }
        m.extra(1, "row-offset-write")?;
        g.offset[v] = p;
        let before = p;
        for i in read_start..end {
            m.reuse()?;
            let w = g.edge[i];
            let a = g.coefficient[i];
            if w >= n { return Err(Stop::Invalid); }
            if ids[v] != ids[w] { continue; }
            let r = slack(k,a,s[v],s[w])?;
            // Retain coefficient and destination in their original order.
            assert!(p <= i);
            m.extra(2, "edge-and-coefficient-write")?;
            g.edge[p] = w;
            g.coefficient[p] = a;
            p += 1;
            if r <= 1 && ((s[v]==0) != (s[w]==0)) {
                m.extra(1, "arm-increment")?;
                let (j,b) = if s[v]==0 {(w,r as usize)} else {(v,2+r as usize)};
                arms[j][b] = add(arms[j][b],1)?;
            }
        }
        if p != before { vertices += 1; }
        read_start = end;
    }
    m.extra(1, "terminal-offset-write")?;
    g.offset[n] = p;
    // truncate does NOT release capacity. No claim that old slots are freed.
    g.edge.truncate(p);
    g.coefficient.truncate(p);
    let mut w1=0u64;
    let mut w2=0u64;
    for v in 0..n {
        m.extra(1,"vertex-fold")?;
        if s[v]==0 { continue; }
        let [b0,b1,c0,c1]=arms[v];
        m.extra(1,"w1-term")?;
        w1=add(w1,product(b0,c0)?)?;
        if k==3 {
            m.extra(2,"w1-term")?;
            w1=add(w1,add(product(b1,c0)?,product(b0,c1)?)?)?;
            for i in g.offset[v]..g.offset[v+1] {
                m.extra(1,"compact-edge-scan")?;
                let w=g.edge[i];
                if s[w]>0 && slack(k,g.coefficient[i],s[v],s[w])?==0 {
                    m.extra(1,"w2-term")?;
                    w2=add(w2,product(b0,arms[w][2])?)?;
                }
            }
        }
    }
    Ok((g,Counts{vertices,edges:p,w1,w2,reused_scan:m.reused,additional:m.additional}))
}
fn make(n:usize, edges:&[(usize,usize,u8)]) -> Graph {
    let mut g=Graph{offset:vec![0],edge:vec![],coefficient:vec![]};
    for v in 0..n {
        for &(i,j,a) in edges {
            if i==v {g.edge.push(j);g.coefficient.push(a);}
        }
        g.offset.push(g.edge.len());
    }
    g
}
// Independent SCC membership by transitive closure (small graphs only).
fn components(n:usize, e:&[(usize,usize,u8)]) -> Vec<usize> {
    let mut reach=vec![vec![false;n];n];
    for (i,row) in reach.iter_mut().enumerate(){row[i]=true;}
    for &(i,j,_) in e {reach[i][j]=true;}
    for k in 0..n {for i in 0..n {for j in 0..n {
        let r=reach[i][k] && reach[k][j];
        if r {reach[i][j]=true;}
    }}}
    (0..n).map(|i|(0..n).find(|&j|reach[i][j]&&reach[j][i]).unwrap()).collect()
}
// Direct product enumeration, not slack arithmetic. Counts terms, not sums.
fn reference(e:&[(usize,usize,u8)],s:&[u8],k:u32)->(u64,u64) {
    let mut a=0; let mut b=0; let q=1u32<<k;
    for &(u,i,x) in e {
        if s[u]!=0 || s[i]==0 {continue;}
        for &(j,v,y) in e {
            if i!=j {continue;}
            if s[v]==0 {
                if u32::from(x)*u32::from(y)%q!=0 {a+=1;}
            } else {
                for &(h,w,z) in e {
                    if v==h && s[w]==0 && u32::from(x)*u32::from(y)*u32::from(z)%q!=0 {b+=1;}
                }
            }
        }
    }
    (a,b)
}
fn verify(s:&[u8],e:&[(usize,usize,u8)],k:u32) {
    let n=s.len(); let ids=components(n,e);
    let keep:Vec<_>=e.iter().copied().filter(|&(u,v,_)|ids[u]==ids[v]).collect();
    let base=(n+e.len()) as u64;
    let meter=|cap| Meter{baseline:base,cap,reused:0,additional:0};
    let original=make(n,e);
    let cap0=original.edge.capacity();
    let (out,c)=fused(original.clone(),&ids,s,k,meter(20_000_000)).unwrap();
    assert_eq!(out,make(n,&keep));
    assert_eq!(c.edges,keep.len());
    assert_eq!(c.vertices,(0..n).filter(|&v|keep.iter().any(|&(i,_,_)|i==v)).count());
    assert_eq!((c.w1,c.w2),reference(&keep,s,k));
    assert_eq!(c.reused_scan,base);
    assert!(out.edge.capacity()>=out.edge.len());
    // A clone can have a different capacity; no capacity reduction is inferred.
    assert!(cap0>=e.len());
    let exact=base+c.additional;
    assert!(fused(original.clone(),&ids,s,k,meter(exact)).is_ok());
    if c.additional>0 {
        assert!(matches!(fused(original,&ids,s,k,meter(exact-1)),Err(Stop::Budget(_))));
    }
}
#[test]
fn exhaustive_three_vertices() {
    let mut cases=0;
    for k in 2..=3u32 {
        for code in 0..k.pow(3) {
            let s=[(code%k) as u8,(code/k%k) as u8,(code/k/k) as u8];
            for mask in 0..512u32 {
                for delta in 0..=1i32 {
                    let mut e=Vec::new();
                    for i in 0..3 {for j in 0..3 {
                        if mask & (1<<(i*3+j))==0 {continue;}
                        // Construct valid edge valuations with two deterministic treatments.
                        let v=(i32::from(s[i])-i32::from(s[j])+i32::from(s[j]>0)).max(0)+delta;
                        if v<k as i32 { e.push((i,j,1u8<<v)); }
                    }}
                    verify(&s,&e,k);
                    cases+=1;
                }
            }
        }
    }
    assert_eq!(cases,35_840);
    println!("PASS: {cases} deterministic small-graph invocations (not distinct inputs)");
}
#[test]
fn hand_and_censorship() {
    // Inter-SCC edges before, between and after retained edges; empty row.
    verify(&[0,1,0,0,0],&[(0,4,1),(0,1,1),(0,2,3),(1,0,2),(1,1,2),(2,2,5)],3);
    verify(&[0,1,1],&[(0,1,1),(1,0,4),(0,2,1),(2,0,4)],3);
    verify(&[0,2],&[(0,1,1),(1,0,4),(1,1,2)],3);
    verify(&[],&[],2);
    verify(&[0,0,0],&[(0,1,1),(1,2,3)],3);
    assert_eq!(product(u64::MAX,2),Err(Stop::Overflow));
    assert_eq!(add(u64::MAX,1),Err(Stop::Overflow));
    let invalid=make(1,&[(0,0,1)]);
    assert_eq!(fused(invalid,&[0],&[1],3,Meter{baseline:2,cap:100,reused:0,additional:0}),Err(Stop::Invalid));
}
