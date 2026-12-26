// Deterministic qualification candidate; not yet compiled or run.
// rustc +1.85.1 --edition=2021 -C opt-level=2 inert.rs -o inert && ./inert
// E: y^2+xy=x^3+1. GF(256), modulus 0x11b. No random seeds.
type P = Option<(u8,u8)>;
fn mul(mut a:u8,mut b:u8)->u8 { let mut c=0; for _ in 0..8 {if b&1!=0 {c^=a;} let hi=a&128; a<<=1; if hi!=0 {a^=0x1b;} b>>=1;} c }
fn pow(mut a:u8,mut n:u16)->u8 {let mut r=1;while n>0 {if n&1!=0 {r=mul(r,a);} a=mul(a,a);n>>=1;}r}
fn div(a:u8,b:u8)->u8 {assert_ne!(b,0);mul(a,pow(b,254))}
fn neg(p:P)->P {p.map(|(x,y)|(x,x^y))}
fn add(p:P,q:P)->P {
 let (x,y)=match p {Some(v)=>v,None=>return q};
 let (u,v)=match q {Some(v)=>v,None=>return p};
 let l=if x==u {if y!=v||x==0{return None;} x^div(y,x)} else {div(y^v,x^u)};
 let z=mul(l,l)^l^x^u; Some((z,mul(l,x^z)^z^y))
}
fn fr(p:P)->P {p.map(|(x,y)|(mul(x,x),mul(y,y)))}
fn rho(p:P)->P {fr(fr(p))}
fn line(p:P,q:P)->u8 {let (x,y)=p.unwrap();let (u,v)=q.unwrap();v^y^mul(x^div(y,x),u^x)}
// MIT convention; inverse convention gives identical identity test.
fn pair(p:P,q:P)->u8 {if p.is_none()||q.is_none()||p==q {return 1;} div(line(q,p),line(p,q))}
fn tuple(p:P)->[P;3] {[p,add(p,rho(p)),rho(p)]}
fn spectral(w:[P;3])->bool {let c=[neg(w[2]),add(w[0],neg(w[2])),add(w[1],neg(w[2]))]; c.map(rho)==w}
fn main(){
 for a in 1..=255u8 {assert_eq!(mul(a,pow(a,254)),1);}
 let mut t=vec![None];
 for x in 0..=255u8 {for y in 0..=255u8 {
   if mul(y,y)^mul(x,y)==mul(mul(x,x),x)^1 {
      let p=Some((x,y)); if add(add(p,p),p).is_none(){t.push(p);}
   }
 }}
 assert_eq!(t.len(),9);
 for &p in &t {
   assert_eq!(add(p,neg(p)),None);
   assert_eq!(rho(rho(p)),neg(p)); assert!(spectral(tuple(p)));
   if p.is_some(){assert_ne!(p,fr(p));assert_ne!(neg(p),fr(p));assert_ne!(p,rho(p));assert_ne!(neg(p),rho(p));}
   for &q in &t {assert!(t.contains(&add(p,q)));let z=pair(p,q);assert_eq!(pow(z,3),1);assert_eq!(mul(z,pair(q,p)),1);
      assert_eq!(pair(fr(p),fr(q)),mul(z,z));
      for &r in &t {assert_eq!(add(add(p,q),r),add(p,add(q,r)));assert_eq!(pair(add(p,q),r),mul(pair(p,r),pair(q,r)));assert_eq!(pair(p,add(q,r)),mul(pair(p,q),pair(p,r)));}
   }
 }
 let mut spectral_count=0;
 for &a in &t {for &b in &t {for &c in &t {let w=[a,b,c];if spectral(w){spectral_count+=1;assert_eq!(w,tuple(a));}}}}
 assert_eq!(spectral_count,9);
 let mut yes=0;let mut no=0;
 for &q in t.iter().filter(|p|p.is_some()) {
    let literal=[None,q,neg(q)];let wrong=rho(q);
    assert!(!literal.contains(&wrong));assert_ne!(pair(q,wrong),1);
    for &p in &t {let accepted=pair(q,p)==1;assert_eq!(accepted,literal.contains(&p));if accepted{yes+=1;}else{no+=1;}}
    println!("reference={q:?}, wrong={wrong:?}, pairing={}",pair(q,wrong));
 }
 assert_eq!((yes,no),(24,48));
 println!("torsion=9 spectral=9 pairing_accept=24 pairing_reject=48");
}
