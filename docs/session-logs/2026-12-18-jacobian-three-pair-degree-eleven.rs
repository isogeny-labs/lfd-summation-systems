// Frozen d=11 only. No change to coefficients, residue, moment or spectrum.
include!("2026-12-18-jacobian-three-pair-moments.rs");
const D:i64=11;
const SHARD_WIDTH:u8=1;
const PAIR_CAP:usize=8_000_000;
const HIT_CAP:usize=100_000;
fn scan_shard(d:i64,rs:&[Row],lo:u8,hi:u8)->(usize,Vec<[Row;3]>){
 let mut map:BTreeMap<(i64,u128),Vec<Row>>=BTreeMap::new();
 for &r in rs{map.entry((r.tr,r.val)).or_default().push(r);}
 let mut pairs=0usize;let mut hits=Vec::new();
 for (i,&r) in rs.iter().enumerate(){
  if r.j<lo||r.j>hi{continue}
  for &s in &rs[i+1..]{
   if r.j>=s.j{continue}
   pairs+=1;assert!(pairs<=PAIR_CAP,"censored: shard pair cap");
   let key=(-d-r.tr-s.tr,neg(add(add(signed(d),r.val),s.val)));
   if let Some(third)=map.get(&key){for &u in third{
    if s.j<u.j{
     assert!(hits.len()<HIT_CAP,"censored: shard hit cap");
     hits.push([r,s,u]);
    }
   }}
  }
 }
 hits.sort_unstable();assert!(hits.windows(2).all(|p|p[0]!=p[1]));
 (pairs,hits)
}
#[test]fn eleven_pair_shard_control(){
 let z=zeta();let small:Vec<_>=rows(D,z).into_iter().filter(|r|r.j<=4).collect();
 let (p1,mut a)=scan_shard(D,&small,1,1);
 let (p2,b)=scan_shard(D,&small,2,4);
 a.extend(b);a.sort_unstable();
 let (p0,unsharded)=triple_scan(D,&small);
 assert_eq!(p1+p2,p0);
 assert_eq!(a,unsharded);assert_eq!(a,triple_brute(D,&small));
}
#[test]fn eleven_pair_degree_eleven(){
 let z=zeta();let t=table();let rs=rows(D,z);
 assert!(rs.windows(2).all(|p|p[0]<p[1]));
 let n=rs.iter().filter(|r|r.j==1).count();
 assert_eq!(n,284);assert_eq!(rs.len(),18460);
 assert_eq!(2080*n*n,167764480);assert_eq!(64*n*n,5161984);assert!(64*n*n<=PAIR_CAP);assert!(127*n*n>PAIR_CAP);
 let mut count=[0usize;5];let mut pairs=0usize;let mut hits_total=0usize;
 for lo in (1..=65u8).step_by(SHARD_WIDTH as usize){
  let hi=(lo+SHARD_WIDTH-1).min(65);
  let (p,hits)=scan_shard(D,&rs,lo,hi);
  let expected=(lo..=hi).map(|j|65usize-j as usize).sum::<usize>()*n*n;
  assert_eq!(p,expected);pairs+=p;hits_total+=hits.len();
  assert!(hits_total<=HIT_CAP,"censored: degree hit cap");
  let mut c=[0usize;5];
  for hit in hits.iter().copied(){
   assert!(lo<=hit[0].j&&hit[0].j<=hi&&hit[0].j<hit[1].j&&hit[1].j<hit[2].j);
   assert_eq!(D+hit.iter().map(|r|r.tr).sum::<i64>(),0);
   assert_eq!(hit.iter().fold(signed(D),|a,r|add(a,r.val)),0);
   let v=moment_order(D,&hit);
   let status=match v{
    None=>{c[0]+=1;"real"},
    Some(k) if k%2==0=>{c[1]+=1;"even"},
    Some(_)=>{let (s,k,e)=triple_spectrum(D,hit,&t);
     c[2+s as usize]+=1;
     println!("ELEVEN_SPECTRUM root={k} lo={} hi={}",e.lo,e.hi);
     ["negative","positive","uncertain"][s as usize]}
   };
   println!("ELEVEN {:?} valuation={v:?} status={status}",hit);
  }
  assert_eq!(c.iter().sum::<usize>(),hits.len());
  for i in 0..5{count[i]+=c[i];}
  println!("ELEVEN_SHARD lo={lo} hi={hi} pairs={p} hits={} real={} even={} negative={} positive={} uncertain={}",hits.len(),c[0],c[1],c[2],c[3],c[4]);
 }
 assert_eq!(pairs,65*64/2*n*n);
 assert_eq!(hits_total,count.iter().sum::<usize>());
 println!("ELEVEN_TOTAL rows={} pairs={pairs} hits={hits_total} real={} even={} negative={} positive={} uncertain={}",rs.len(),count[0],count[1],count[2],count[3],count[4]);
}
