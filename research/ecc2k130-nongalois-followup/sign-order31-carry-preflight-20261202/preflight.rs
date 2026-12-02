//! Deterministic support preflight. Does not evaluate high-degree traces.
use std::collections::BTreeMap;
type Exp = [u16;4];
type Poly = BTreeMap<Exp,u32>;
const PAIR_CAP:u64=20_000_000;
const EDGE_CAP:u64=2_000_000;
const STATE_CAP:u64=200_000;
fn one()->Poly { BTreeMap::from([([0;4],1)]) }
fn poly(es:&[Exp])->Poly { es.iter().map(|&e|(e,1)).collect() }
fn mul(a:&Poly,b:&Poly,mask:u32)->Option<Poly>{
    if (a.len() as u64)*(b.len() as u64)>PAIR_CAP{return None}
    let mut c=Poly::new();
    for (e,v) in a {for (f,w) in b {
        let g=std::array::from_fn(|i|e[i]+f[i]);
        let n=(c.get(&g).copied().unwrap_or(0)+v*w)&mask;
        if n==0 {c.remove(&g);} else {c.insert(g,n);}
    }}
    Some(c)
}
fn power(mut p:Poly,k:u32)->Option<Poly>{
    for _ in 1..k {p=mul(&p,&p,(1<<k)-1)?;}
    Some(p)
}
fn restrict(p:&Poly,z:u32)->Poly {
    p.iter().filter(|(e,_)|(0..4).all(|i| z&(1<<i)==0||e[i]==0))
        .map(|(&e,&v)|(e,v)).collect()
}
fn equations()->[Poly;3]{
    // E, C over E, integral AS equation over C, lifted coefficient 1.
    [
      poly(&[[0,2,0,0],[1,1,0,0],[3,0,0,0],[0,0,0,0]]),
      poly(&[[0,0,5,0],[0,0,4,0],[0,0,2,0],[1,1,0,0],[1,0,0,0],[0,1,0,0]]),
      poly(&[[0,0,0,2],[0,0,6,1],[0,0,4,1],[0,0,0,1],
        [0,0,12,0],[0,0,10,0],[0,0,9,0],[0,0,7,0],[0,0,6,0],[0,0,4,0],[0,0,1,0]])
    ]
}
#[derive(Debug,PartialEq)]
struct Box4{lo:Exp,hi:Exp,span:[usize;4]}
impl Box4{
    fn new(p:&Poly)->Option<Self>{
        let lo=std::array::from_fn(|i|p.keys().map(|e|e[i]).min().unwrap_or(0));
        let hi=std::array::from_fn(|i|p.keys().map(|e|e[i]).max().unwrap_or(0));
        if p.is_empty(){return None}
        Some(Self{lo,hi,span:std::array::from_fn(|i|(hi[i]-lo[i]+1) as usize)})
    }
    fn size(&self)->u64{self.span.iter().map(|&x|x as u64).product()}
    fn decode(&self,mut n:usize)->Exp{
        std::array::from_fn(|i|{let x=n%self.span[i];n/=self.span[i];self.lo[i]+x as u16})
    }
    fn encode(&self,e:Exp)->usize{
        let mut n=0;for i in (0..4).rev(){n=n*self.span[i]+(e[i]-self.lo[i]) as usize;}n
    }
    fn edge_count(&self,p:&Poly)->u64{
        p.keys().map(|e|(0..4).map(|i|{
            let first=self.lo[i]+((self.lo[i]^e[i])&1);
            if first>self.hi[i]{0}else{1+((self.hi[i]-first)/2) as u64}
        }).product::<u64>()).sum()
    }
    fn dest(&self,c:Exp,e:Exp)->Option<usize>{
        if (0..4).any(|i|(c[i]^e[i])&1!=0){return None}
        let d=std::array::from_fn(|i|(c[i]+e[i])/2);
        Some(self.encode(d))
    }
}
struct Graph{offset:Vec<usize>,edge:Vec<u32>}
impl Graph{
    fn neighbors(&self,v:usize)->&[u32]{&self.edge[self.offset[v]..self.offset[v+1]]}
}
fn graph(b:&Box4,p:&Poly,edges:u64)->Option<(Graph,Graph)>{
    let n=b.size();if n>STATE_CAP||edges>EDGE_CAP||n*p.len() as u64>PAIR_CAP{return None}
    let n=n as usize;
    let mut offset=Vec::with_capacity(n+1);
    let mut edge=Vec::with_capacity(edges as usize);
    let mut indeg=vec![0usize;n];
    for v in 0..n{
        offset.push(edge.len());
        let c=b.decode(v);
        for &e in p.keys(){if let Some(w)=b.dest(c,e){
            edge.push(w as u32);indeg[w]+=1;
        }}
    }
    offset.push(edge.len());assert_eq!(edge.len() as u64,edges);
    let mut rev_offset=vec![0usize;n+1];
    for v in 0..n{rev_offset[v+1]=rev_offset[v]+indeg[v];}
    let mut cursor=rev_offset[..n].to_vec();
    let mut rev_edge=vec![0u32;edge.len()];
    for v in 0..n{for &w in &edge[offset[v]..offset[v+1]]{
        let w=w as usize;rev_edge[cursor[w]]=v as u32;cursor[w]+=1;
    }}
    Some((Graph{offset,edge},Graph{offset:rev_offset,edge:rev_edge}))
}
// Exact vertices and edges on at least one directed cycle of the nonzero support graph.
fn cyclic(g:&Graph,r:&Graph)->(usize,usize,usize){
    let n=g.offset.len()-1;let mut seen=vec![false;n];let mut finish=Vec::with_capacity(n);
    for root in 0..n{if seen[root]{continue}seen[root]=true;
        let mut stack=vec![(root,0usize)];
        while let Some((v,i))=stack.pop(){
            let ns=g.neighbors(v);
            if i==ns.len(){finish.push(v);continue}
            stack.push((v,i+1));let w=ns[i] as usize;
            if !seen[w]{seen[w]=true;stack.push((w,0));}
        }
    }
    let mut ids=vec![usize::MAX;n];let mut sizes=Vec::new();
    for &root in finish.iter().rev(){if ids[root]!=usize::MAX{continue}
        let id=sizes.len();let mut count=0;ids[root]=id;let mut stack=vec![root];
        while let Some(v)=stack.pop(){count+=1;for &w in r.neighbors(v){
            let w=w as usize;if ids[w]==usize::MAX{ids[w]=id;stack.push(w);}
        }}
        sizes.push(count);
    }
    let mut vertices=0;let mut edges=0;
    for v in 0..n{
        let mut looped=false;
        for &w in g.neighbors(v){let w=w as usize;if ids[v]==ids[w]{edges+=1;looped=true;}}
        if sizes[ids[v]]>1||looped{vertices+=1;}
    }
    (vertices,edges,sizes.len())
}
fn report(k:u32,z:u32,j:u32,p:&Poly){
    let Some(b)=Box4::new(p) else{println!("{k},{z},{j},0,0,0,0,0,0,zero");return};
    let n=b.size();let edges=b.edge_count(p);
    // Exact forward+reverse CSR payload on a 64-bit target, not RSS.
    let bytes=16*(n+1)+8*edges;
    if let Some((g,r))=graph(&b,p,edges){
        let (v,e,_)=cyclic(&g,&r);
        println!("{k},{z},{j},{},{n},{edges},{bytes},{v},{e},ok",p.len());
    }else{
        println!("{k},{z},{j},{},{n},{edges},{bytes},NA,NA,graph_cap",p.len());
    }
}
fn main(){
    println!("k,zero_mask,subset,support,states,edges,csr_bytes,cyclic_vertices,cyclic_edges,status");
    let eq=equations();
    for k in [2,3]{for z in 0..16{
        let powers:Vec<_>=eq.iter().map(|f|power(restrict(f,z),k)).collect();
        for j in 0..8{
            let mut p=Some(one());
            for i in 0..3{if j&(1<<i)!=0{
                p=match (p.as_ref(),powers[i].as_ref()){
                    (Some(a),Some(b))=>mul(a,b,(1<<k)-1),_=>None};
            }}
            match p {Some(p)=>report(k,z,j,&p),
                None=>println!("{k},{z},{j},NA,NA,NA,NA,NA,NA,polynomial_cap")}
        }
    }}
}
#[cfg(test)]
mod tests{
    use super::*;
    fn x(e:u16)->Exp{[e,0,0,0]}
    #[test]fn square_and_graph(){
        let p=power(poly(&[x(0),x(1)]),2).unwrap();
        assert_eq!(p,BTreeMap::from([(x(0),1),(x(1),2),(x(2),1)]));
        let b=Box4::new(&p).unwrap();assert_eq!(b.size(),3);assert_eq!(b.edge_count(&p),5);
        let(g,r)=graph(&b,&p,5).unwrap();assert_eq!(cyclic(&g,&r),(3,3,3));
    }
    #[test]fn cancellation_and_shift(){
        let p=power(poly(&[x(0),x(1)]),3).unwrap();
        assert_eq!(p.get(&x(2)),Some(&6));assert_eq!(p.get(&x(1)),Some(&4));
        let q=poly(&[x(3)]);let b=Box4::new(&q).unwrap();
        assert_eq!(b.size(),1);assert_eq!(b.edge_count(&q),1);
        assert_eq!(b.dest(x(3),x(3)),Some(0));
        assert!(Box4::new(&Poly::new()).is_none());
    }
    #[test]fn brute_parity_controls(){
        for mask in 1u32..32{
            let es:Vec<_>=(0..5).filter(|i|mask&(1<<i)!=0)
                .map(|i|[i as u16,(i%3) as u16,0,0]).collect();
            let p=poly(&es);let b=Box4::new(&p).unwrap();
            let mut count=0;
            for c in 0..b.size() as usize{for d in 0..b.size() as usize{
                let c=b.decode(c);let d=b.decode(d);
                let e: [i32;4]=std::array::from_fn(|i|2*d[i] as i32-c[i] as i32);
                if e.iter().all(|&v|v>=0)&&p.contains_key(&e.map(|v|v as u16)){count+=1;}
            }}
            assert_eq!(b.edge_count(&p),count);
        }
    }
    #[test]fn scc_two_cycle_and_dead_edge(){
        let g=Graph{offset:vec![0,1,3,3],edge:vec![1,0,2]};
        let r=Graph{offset:vec![0,1,2,3],edge:vec![1,0,1]};
        assert_eq!(cyclic(&g,&r),(2,2,2));
    }
    #[test]fn frozen_equation_support(){
        let eq=equations();assert_eq!(eq.map(|p|p.len()),[4,6,11]);
        let q=equations();assert_eq!(restrict(&q[2],4),poly(&[[0,0,0,2],[0,0,0,1]]));
    }
}
