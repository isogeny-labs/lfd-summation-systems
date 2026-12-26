// Certified interval filter of the unchanged two-pair necessary tuples.
// Integer fixed-point outward rounding only; no floating point or RNG.
include!("2026-12-17-jacobian-two-pair-filter.rs");
const S:i128=1_000_000_000_000_000;
#[derive(Clone,Copy,Debug)]
struct I {lo:i128,hi:i128}
fn ceil(a:i128,b:i128)->i128{-(-a).div_euclid(b)}
impl I{
 fn new(lo:i128,hi:i128)->Self{assert!(lo<=hi);Self{lo,hi}}
 fn int(n:i128)->Self{Self::new(n*S,n*S)}
 fn plus(self,b:Self)->Self{Self::new(self.lo+b.lo,self.hi+b.hi)}
 fn minus(self,b:Self)->Self{self.plus(b.neg())}
 fn neg(self)->Self{Self::new(-self.hi,-self.lo)}
 fn times(self,b:Self)->Self{
  let p=[self.lo*b.lo,self.lo*b.hi,self.hi*b.lo,self.hi*b.hi];
  Self::new(p.iter().min().unwrap().div_euclid(S),ceil(*p.iter().max().unwrap(),S))
 }
 fn scale(self,n:i128)->Self{if n>=0{Self::new(self.lo*n,self.hi*n)}else{Self::new(self.hi*n,self.lo*n)}}
 fn div(self,n:i128)->Self{assert!(n>0);Self::new(self.lo.div_euclid(n),ceil(self.hi,n))}
 fn pad(self,n:i128)->Self{assert!(n>=0);Self::new(self.lo-n,self.hi+n)}
 fn abs_bound(self)->i128{self.lo.abs().max(self.hi.abs())}
}
fn atan_inv(n:i128)->I{
 // 24 alternating terms; the next term bounds the remainder.
 let x=I::int(1).div(n);let x2=x.times(x);
 let(mut p,mut sum)=(x,I::int(0));
 for k in 0..24{let t=p.div(2*k+1);sum=if k%2==0{sum.plus(t)}else{sum.minus(t)};p=p.times(x2);}
 sum.pad(p.div(49).abs_bound())
}
fn pi()->I{atan_inv(5).scale(16).minus(atan_inv(239).scale(4))}
fn sqrt7()->I{
 let lo=2_645_751_311_064_590i128;let hi=lo+1;
 assert!(lo*lo<7*S*S&&hi*hi>7*S*S);I::new(lo,hi)
}
fn trig(x:I)->(I,I){
 // Taylor polynomials through degree 46/47. For |x|<=4,
 // the alternating tails from this point decrease; first omitted terms bound error.
 assert!(x.lo>=0&&x.hi<=4*S);
 let x2=x.times(x);let(mut c,mut s)=(I::int(1),x);
 let(mut tc,mut ts)=(c,s);
 for k in 1..24{
  tc=tc.times(x2).div((2*k-1)*(2*k)).neg();
  ts=ts.times(x2).div((2*k)*(2*k+1)).neg();
  c=c.plus(tc);s=s.plus(ts);
 }
 let ec=tc.times(x2).div(47*48).abs_bound();
 let es=ts.times(x2).div(48*49).abs_bound();
 (c.pad(ec),s.pad(es))
}
fn table()->Vec<(I,I)>{
 let p=pi();assert!(p.lo>3*S&&p.hi<4*S);
 let mut t=Vec::new();
 for j in 0..131{
  let k=if j<=65{j}else{131-j};
  let (c,s)=if k==0{(I::int(1),I::int(0))}else{trig(p.scale(2*k as i128).div(131))};
  t.push((c,if j<=65{s}else{s.neg()}));
 }
 t
}
fn term(r:Row,k:usize,t:&[(I,I)],q:I)->I{
 let(c,s)=t[(r.j as usize*k)%131];
 c.scale((2*r.a-r.b) as i128).plus(s.times(q).scale(r.b as i128))
}
fn spectrum(d:i64,r:Row,s:Row,t:&[(I,I)])->(u8,usize,I){
 assert_eq!(d+r.tr+s.tr,0);
 let q=sqrt7();let mut ambiguous=None;let mut minimum=(1,I::int(1000));
 for k in 1..131{
  let e=I::int(d as i128).plus(term(r,k,t,q)).plus(term(s,k,t,q));
  if e.hi<0{return(0,k,e)}
  if e.lo<=0&&ambiguous.is_none(){ambiguous=Some((k,e));}
  if e.lo<minimum.1.lo{minimum=(k,e)}
 }
 if let Some((k,e))=ambiguous{(2,k,e)}else{(1,minimum.0,minimum.1)}
}
#[test]fn certified_interval_controls(){
 let t=table();let p=pi();
 assert!(p.lo<=3_141_592_653_589_793&&p.hi>=3_141_592_653_589_794);
 for &(c,s) in &t{
  let z=c.times(c).plus(s.times(s));
  assert!(z.lo<=S&&z.hi>=S);
 }
 let a=Row{j:2,a:-3,b:-1,tr:-5,val:0};
 let b=Row{j:4,a:2,b:2,tr:2,val:0};
 assert_eq!(spectrum(3,a,b,&t).0,0);
 // Exact positive on every nontrivial root: 4(1-cos theta)+2(1-cos 2theta).
 let a=Row{j:1,a:-2,b:0,tr:-4,val:0};
 let b=Row{j:2,a:-1,b:0,tr:-2,val:0};
 assert_eq!(spectrum(6,a,b,&t).0,1);
 // Deliberately widened intervals may not be treated as negative or positive.
 let wide=vec![(I::new(-S,S),I::new(-S,S));131];
 assert_eq!(spectrum(6,a,b,&wide).0,2);
}
#[test]fn certified_two_pair_spectrum(){
 let t=table();let z=zeta();let expected=[11,14,35,52,68,84,157,166,219];
 let mut total=[0usize;3];let mut dz=[0usize;3];
 for d in 3..=11{
  let h=scan(d,&rows(d,z));assert_eq!(h.len(),expected[(d-3) as usize]);
  let mut n=[0usize;3];let mut v=[0usize;3];
  for (r,s) in h{
   let (status,k,e)=spectrum(d,r,s,&t);
   let j=status as usize;n[j]+=1;
   if (r.j as i64*r.b+s.j as i64*s.b).rem_euclid(131)==0{v[j]+=1;}
   println!("SPECTRUM d={d} j={} a={} b={} k={} c={} e={} status={status} root={k} lo={} hi={}",r.j,r.a,r.b,s.j,s.a,s.b,e.lo,e.hi);
  }
  for j in 0..3{total[j]+=n[j];dz[j]+=v[j];}
  println!("SPECTRUM_COUNTS d={d} negative={} positive={} uncertain={} derivative_zero={:?}",n[0],n[1],n[2],v);
 }
 assert_eq!(total.iter().sum::<usize>(),806);assert_eq!(dz.iter().sum::<usize>(),19);
 println!("SPECTRUM_TOTAL negative={} positive={} uncertain={} derivative_zero={:?}",total[0],total[1],total[2],dz);
}
