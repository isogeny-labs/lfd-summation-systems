// Deterministic two-pair necessary filter, not a full lattice search.
// Source premises: full-hom-fourier.md and short-norm-orbit-certificate.md.
use std::collections::BTreeMap;
const P:u128=146505763881528721;
#[derive(Clone,Copy,Debug,Eq,PartialEq)]
struct F(u128,u128);
fn add(a:u128,b:u128)->u128{(a+b)%P}
fn neg(a:u128)->u128{(P-a)%P}
fn mul(a:u128,b:u128)->u128{a*b%P}
fn signed(a:i64)->u128{if a>=0{a as u128%P}else{neg((-a) as u128%P)}}
impl F{
 fn plus(self,b:Self)->Self{Self(add(self.0,b.0),add(self.1,b.1))}
 fn times(self,b:Self)->Self{
  let t=mul(self.1,b.1);
  Self(add(mul(self.0,b.0),neg(add(t,t))),
       add(add(mul(self.0,b.1),mul(self.1,b.0)),neg(t)))
 }
 fn pow(self,mut n:u128)->Self{let(mut a,mut b)=(Self(1,0),self);while n>0{if n&1==1{a=a.times(b);}b=b.times(b);n>>=1;}a}
 fn bar(self)->Self{Self(add(self.0,neg(self.1)),neg(self.1))}
}
fn zeta()->F{
 let a=F(0,1);let b=a.bar();
 assert_eq!(a.times(b),F(2,0));assert_eq!(a.pow(P),b);
 let z=b.times(a.pow(P*P-2)).pow(66);
 assert_ne!(z,F(1,0));assert_eq!(z.pow(131),F(1,0));
 assert_eq!(z.pow(P),z.pow(130));z
}
#[derive(Clone,Copy,Debug,Eq,PartialEq,Ord,PartialOrd)]
struct Row{j:u8,a:i64,b:i64,tr:i64,val:u128}
fn rows(d:i64,z:F)->Vec<Row>{
 let mut out=Vec::new();
 for j in 1..=65u8{
  let w=z.pow(j as u128);let inv=w.bar();
  for a in -12i64..=12{for b in -8i64..=8{
   let n=a*a-a*b+2*b*b;
   if n==0||n>=d*d{continue}
   let g=F(signed(a),signed(b));
   let t=g.times(inv).plus(g.bar().times(w));
   assert_eq!(t.1,0);
   out.push(Row{j,a,b,tr:2*a-b,val:t.0});
  }}
 }
 out
}
fn complement(d:i64,r:Row)->(i64,u128){(-d-r.tr,neg(add(signed(d),r.val)))}
fn scan(d:i64,rs:&[Row])->Vec<(Row,Row)>{
 let mut map:BTreeMap<(i64,u128),Vec<Row>>=BTreeMap::new();
 for &r in rs{map.entry((r.tr,r.val)).or_default().push(r);}
 let mut hits=Vec::new();
 for &r in rs{if let Some(other)=map.get(&complement(d,r)){
  for &s in other{if r.j<s.j{assert!(hits.len()<100000,"censored: hit cap");hits.push((r,s));}}
 }}
 hits.sort_unstable();hits
}
fn brute(d:i64,rs:&[Row])->Vec<(Row,Row)>{
 let mut hits=Vec::new();
 for &r in rs{for &s in rs{if r.j<s.j&&d+r.tr+s.tr==0&&add(add(signed(d),r.val),s.val)==0{hits.push((r,s));}}}
 hits.sort_unstable();hits
}
#[test] fn matched_join_controls(){
 let r=Row{j:1,a:0,b:1,tr:-1,val:7};
 let s=Row{j:2,a:-1,b:0,tr:-2,val:P-10};
 let wrong_trace=Row{tr:-1,..s};
 let wrong_residue=Row{val:P-9,..s};
 let same_shift=Row{j:1,..s};
 let rs=[r,s,wrong_trace,wrong_residue,same_shift];
 assert_eq!(scan(3,&rs),brute(3,&rs));
 assert_eq!(scan(3,&rs),vec![(r,s)]);
}
#[test] fn field_and_direct_controls(){
 let z=zeta();let rs=rows(3,z);
 // Matched direct cross-product on a bounded prefix of 4 distinct shifts.
 let small:Vec<_>=rs.iter().copied().filter(|r|r.j<=4).collect();
 assert_eq!(scan(3,&small),brute(3,&small));
 // Independently evaluate the Laurent pair by scalar repeated powers.
 for r in &rs{
  let g=F(signed(r.a),signed(r.b));let mut w=F(1,0);
  for _ in 0..r.j{w=w.times(z);}
  let q=g.times(w.pow(130)).plus(g.bar().times(w));
  assert_eq!(q,F(r.val,0));
 }
}
#[test] fn exhaustive_two_pair_filter(){
 let z=zeta();
 for d in 3..=11{
  let rs=rows(d,z);assert!(rs.len()<=65*25*17);
  let hits=scan(d,&rs);
  println!("degree={d} rows={} surviving_necessary_pairs={}",rs.len(),hits.len());
  for (r,s) in hits{
   assert_eq!(d+r.tr+s.tr,0);
   assert_eq!(add(add(signed(d),r.val),s.val),0);
   let derivative=r.j as i64*r.b+s.j as i64*s.b;
   println!("SURVIVOR d={d} {:?} {:?} derivative_mod131={}",r,s,derivative.rem_euclid(131));
  }
 }
}
