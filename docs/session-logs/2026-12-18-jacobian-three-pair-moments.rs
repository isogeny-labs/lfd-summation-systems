// New deterministic three-pair stratum d=3..5; no full-lattice inference.
// Uses the unchanged, certified predecessor field and interval implementations.
include!("2026-12-17-jacobian-two-pair-spectrum.rs");
const Q:i64=131;
fn pow131(mut x:i64,mut n:usize)->i64 {
 let mut a=1;while n>0{if n&1==1{a=(a*x).rem_euclid(Q);}
 x=(x*x).rem_euclid(Q);n>>=1;}a
}
// For nonreal tuples, exact valuation at the ramified P_131.
// Return None only if all B vanish (already excluded by separate proof).
fn moment_order(d:i64,rs:&[Row])->Option<usize>{
 assert_eq!(d+rs.iter().map(|r|r.tr).sum::<i64>(),0);
 let m=rs.iter().filter(|r|r.b.rem_euclid(Q)!=0).count();
 if m==0{return None;}
 assert!(m<=65);
 for k in 1..=2*m-1{
  let v=rs.iter().map(|r|pow131(r.j as i64,k)*
    if k%2==1{r.b}else{r.tr}).sum::<i64>().rem_euclid(Q);
  if v!=0{return Some(k);}
 }
 panic!("Vandermonde invariant failed")
}
fn triple_spectrum(d:i64,rs:[Row;3],t:&[(I,I)])->(u8,usize,I){
 let q=sqrt7();let mut ambiguous=None;let mut minimum=(1,I::int(1000));
 for k in 1..131{
  let e=rs.iter().fold(I::int(d as i128),|e,r|e.plus(term(*r,k,t,q)));
  if e.hi<0{return(0,k,e);}
  if e.lo<=0&&ambiguous.is_none(){ambiguous=Some((k,e));}
  if e.lo<minimum.1.lo{minimum=(k,e);}
 }
 if let Some((k,e))=ambiguous{(2,k,e)}else{(1,minimum.0,minimum.1)}
}
// Exact triple meet-in-the-middle: stream ordered pairs, index single rows.
// Never build a quadratic pair table. Cap hits explicitly; exceeding is censor.
fn triple_scan(d:i64,rs:&[Row])->(usize,Vec<[Row;3]>){
 let mut map:BTreeMap<(i64,u128),Vec<Row>>=BTreeMap::new();
 for &r in rs{map.entry((r.tr,r.val)).or_default().push(r);}
 let mut pairs=0usize;let mut hits=Vec::new();
 for (i,&r) in rs.iter().enumerate(){for &s in &rs[i+1..]{
  if r.j>=s.j{continue;}
  pairs+=1;assert!(pairs<=8_000_000,"censored: pair cap");
  let key=(-d-r.tr-s.tr,neg(add(add(signed(d),r.val),s.val)));
  if let Some(third)=map.get(&key){for &u in third{
   if s.j<u.j{
    assert!(hits.len()<100_000,"censored: hit cap");
    hits.push([r,s,u]);
   }
  }}
 }}
 hits.sort_unstable();assert!(hits.windows(2).all(|p|p[0]!=p[1]));
 (pairs,hits)
}
fn triple_brute(d:i64,rs:&[Row])->Vec<[Row;3]>{
 let mut out=Vec::new();
 for &r in rs{for &s in rs{for &u in rs{
  if r.j<s.j&&s.j<u.j&&d+r.tr+s.tr+u.tr==0
    &&add(add(add(signed(d),r.val),s.val),u.val)==0{out.push([r,s,u]);}
 }}}
 out.sort_unstable();out
}
fn control(j:u8,a:i64,b:i64,val:u128)->Row{Row{j,a,b,tr:2*a-b,val}}
#[test]fn three_pair_moment_controls(){
 let a=control(2,-2,-2,0);let b=control(4,-1,1,0);
 assert_eq!(moment_order(5,&[a,b]),Some(2));
 // First odd moment nonzero, or derivative cancellation followed by even term.
 assert_eq!(moment_order(3,&[control(1,-1,1,0)]),Some(1));
 // Two nonreal rows with zero first and second moments mod 131:
 // j=1,2; B=2,-1; traces= -4,1; d=3; third moment -6.
 assert_eq!(moment_order(3,&[control(1,-1,2,0),control(2,0,-1,0)]),Some(3));
 assert_eq!(moment_order(6,&[control(1,-1,0,0),control(2,-2,0,0)]),None);
}
#[test]fn three_pair_join_controls(){
 let a=control(1,0,1,7);let b=control(2,-1,0,9);
 let c=control(3,0,0,P-19); // synthetic key; zero coeff deliberately allowed in control only
 let wrong=Row{val:P-18,..c};let wrong_trace=Row{tr:1,..c};
 let same=Row{j:2,..c};let mut rs=vec![a,b,same,c,wrong,wrong_trace];
 rs.sort_unstable();
 assert_eq!(triple_scan(3,&rs).1,triple_brute(3,&rs));
 assert_eq!(triple_scan(3,&rs).1,vec![[a,b,c]]);
 let z=zeta();let small:Vec<_>=rows(3,z).into_iter().filter(|r|r.j<=3).collect();
 assert_eq!(triple_scan(3,&small).1,triple_brute(3,&small));
}
#[test]fn three_pair_bounded_d3_to_d5(){
 let z=zeta();let t=table();
 for (d,expected_rows) in [(3,1430),(4,2080),(5,3770)]{
  let rs=rows(d,z);assert_eq!(rs.len(),expected_rows);
  let (pairs,hits)=triple_scan(d,&rs);
  let mut count=[0usize;5];
  for hit in hits.iter().copied(){
   assert_eq!(d+hit.iter().map(|r|r.tr).sum::<i64>(),0);
   assert_eq!(hit.iter().fold(signed(d),|a,r|add(a,r.val)),0);
   let v=moment_order(d,&hit);
   let status=match v{
    None=>{count[0]+=1;"real"},
    Some(k) if k%2==0=>{count[1]+=1;"even"},
    Some(_)=>{let (s,k,e)=triple_spectrum(d,hit,&t);
      count[2+s as usize]+=1;
      println!("THREE_SPECTRUM d={d} root={k} lo={} hi={}",e.lo,e.hi);
      ["negative","positive","uncertain"][s as usize]}
   };
   println!("THREE d={d} {:?} valuation={v:?} status={status}",hit);
  }
  assert_eq!(count.iter().sum::<usize>(),hits.len());
  println!("THREE_COUNTS d={d} rows={} pairs={pairs} hits={} real={} even={} negative={} positive={} uncertain={}",rs.len(),hits.len(),count[0],count[1],count[2],count[3],count[4]);
 }
}
