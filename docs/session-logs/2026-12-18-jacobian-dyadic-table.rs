// Deterministic outward interval generator for minimum-only Fourier table.
// Rust 1.85.1, Linux x86_64 GMP ABI, no floating point or RNG.
use std::{ffi::{c_char,c_int,c_ulong,CStr},mem::MaybeUninit,cmp::Ordering};
#[repr(C)] struct Raw { alloc:c_int,size:c_int,limbs:*mut c_ulong }
#[link(name="gmp")]
extern "C" {
 fn __gmpz_init(x:*mut Raw); fn __gmpz_clear(x:*mut Raw);
 fn __gmpz_set_si(x:*mut Raw,n:i64); fn __gmpz_set(x:*mut Raw,a:*const Raw);
 fn __gmpz_get_str(s:*mut c_char,b:c_int,x:*const Raw)->*mut c_char;
 fn __gmpz_cmp(x:*const Raw,y:*const Raw)->c_int;
 fn __gmpz_add(x:*mut Raw,a:*const Raw,b:*const Raw);
 fn __gmpz_sub(x:*mut Raw,a:*const Raw,b:*const Raw);
 fn __gmpz_mul(x:*mut Raw,a:*const Raw,b:*const Raw);
 fn __gmpz_fdiv_q(x:*mut Raw,a:*const Raw,b:*const Raw);
 fn __gmpz_cdiv_q(x:*mut Raw,a:*const Raw,b:*const Raw);
 fn __gmpz_sqrt(x:*mut Raw,a:*const Raw);
 fn __gmpz_mul_2exp(x:*mut Raw,a:*const Raw,b:c_ulong);
}
struct Z(Raw);
impl Drop for Z {fn drop(&mut self){unsafe{__gmpz_clear(&mut self.0)}}}
impl Clone for Z {fn clone(&self)->Self{let mut z=Self::new();unsafe{__gmpz_set(&mut z.0,&self.0)}z}}
impl Z {
 fn new()->Self{unsafe{let mut a=MaybeUninit::uninit();__gmpz_init(a.as_mut_ptr());Self(a.assume_init())}}
 fn n(n:i64)->Self{let mut z=Self::new();unsafe{__gmpz_set_si(&mut z.0,n)}z}
 fn pow2(b:u64)->Self{let a=Self::n(1);let mut z=Self::new();unsafe{__gmpz_mul_2exp(&mut z.0,&a.0,b as c_ulong)}z}
 fn op(&self,b:&Self,f:unsafe extern "C" fn(*mut Raw,*const Raw,*const Raw))->Self{let mut z=Self::new();unsafe{f(&mut z.0,&self.0,&b.0)}z}
 fn add(&self,b:&Self)->Self{self.op(b,__gmpz_add)}
 fn sub(&self,b:&Self)->Self{self.op(b,__gmpz_sub)}
 fn mul(&self,b:&Self)->Self{self.op(b,__gmpz_mul)}
 fn floor(&self,b:&Self)->Self{self.op(b,__gmpz_fdiv_q)}
 fn ceil(&self,b:&Self)->Self{self.op(b,__gmpz_cdiv_q)}
 fn sqrt(&self)->Self{let mut z=Self::new();unsafe{__gmpz_sqrt(&mut z.0,&self.0)}z}
 fn cmp(&self,b:&Self)->Ordering{unsafe{__gmpz_cmp(&self.0,&b.0)}.cmp(&0)}
 fn le(&self,b:&Self)->bool{self.cmp(b)!=Ordering::Greater}
 fn eq(&self,b:&Self)->bool{self.cmp(b)==Ordering::Equal}
 fn dec(&self)->String{let mut buf=[0 as c_char;1024];unsafe{__gmpz_get_str(buf.as_mut_ptr(),10,&self.0);CStr::from_ptr(buf.as_ptr()).to_str().unwrap().to_owned()}}
}
#[derive(Clone)] struct I {lo:Z,hi:Z}
impl I {
 fn new(lo:Z,hi:Z)->Self{assert!(lo.le(&hi));Self{lo,hi}}
 fn point(z:Z)->Self{Self::new(z.clone(),z)}
 fn add(&self,b:&Self)->Self{Self::new(self.lo.add(&b.lo),self.hi.add(&b.hi))}
 fn sub(&self,b:&Self)->Self{Self::new(self.lo.sub(&b.hi),self.hi.sub(&b.lo))}
 fn scale(&self,n:i64)->Self{assert!(n>=0);Self::new(self.lo.mul(&Z::n(n)),self.hi.mul(&Z::n(n)))}
 fn div(&self,n:i64)->Self{assert!(n>0);Self::new(self.lo.floor(&Z::n(n)),self.hi.ceil(&Z::n(n)))}
 // Nonnegative interval multiplication at fixed scale Q.
 fn posmul(&self,b:&Self,q:&Z)->Self{assert!(Z::n(0).le(&self.lo)&&Z::n(0).le(&b.lo));Self::new(self.lo.mul(&b.lo).floor(q),self.hi.mul(&b.hi).ceil(q))}
 fn widen(&self,e:&Z)->Self{assert!(Z::n(0).le(e));Self::new(self.lo.sub(e),self.hi.add(e))}
}
fn atan_inv(n:i64,q:&Z)->I{
 assert!(n>=3);
 let mut sum=I::point(Z::n(0));let mut power=Z::n(n);let n2=Z::n(n*n);
 for k in 0..300i64{
   let den=power.mul(&Z::n(2*k+1));
   let t=I::new(q.floor(&den),q.ceil(&den));
   sum=if k%2==0{sum.add(&t)}else{sum.sub(&t)};
   power=power.mul(&n2);
 }
 // Alternating remainder no larger than first omitted term.
 sum.widen(&q.ceil(&power.mul(&Z::n(601))))
}
fn pi(q:&Z,alt:bool)->I{
 let p=if alt{atan_inv(3,q).scale(8).add(&atan_inv(7,q).scale(4))}
 else{atan_inv(5,q).scale(16).sub(&atan_inv(239,q).scale(4))};
 assert!(q.mul(&Z::n(3)).le(&p.lo));assert!(p.hi.mul(&Z::n(7)).le(&q.mul(&Z::n(22))));p
}
fn trig(x:&I,q:&Z,sine:bool)->I{
 assert!(Z::n(0).le(&x.lo)&&x.hi.le(&q.mul(&Z::n(4))));
 let x2=x.posmul(x,q);
 let mut term=if sine{x.clone()}else{I::point(q.clone())};
 let mut sum=I::point(Z::n(0));
 for k in 0..170i64{
  sum=if k%2==0{sum.add(&term)}else{sum.sub(&term)};
  let a=2*k+1+if sine{1}else{0};
  term=term.posmul(&x2,q).div(a*(a+1));
 }
 // At this index terms are decreasing since x<=4; use a symmetric tail bound.
 sum.widen(&term.hi)
}
fn enclosures(r:usize,q:&Z,p:&I,sqrt7:&I)->(I,I){
 assert!((1..=65).contains(&r));
 let x=p.scale(2*r as i64).div(131);
 let c=trig(&x,q,false);let s=trig(&x,q,true);
 // sin(theta)>0 for 0<theta<pi. Also checked, not assumed for interval multiply.
 (c,s.posmul(sqrt7,q))
}
fn root7(q:&Z)->I{
 let n=q.mul(q).mul(&Z::n(7));let l=n.sqrt();let h=l.add(&Z::n(1));
 assert!(l.mul(&l).le(&n)&&n.cmp(&h.mul(&h))==Ordering::Less);
 I::new(l,h)
}
fn verifies(a:&I,c:&Z,step:&Z)->bool{
 let v=c.mul(step);v.sub(step).le(&a.lo)&&a.hi.le(&v.add(step))
}
fn quantize(a:&I,step:&Z)->Z{
 // Nearest integer to lower endpoint, ties up. Verify BOTH endpoints.
 let c=a.lo.add(&step.floor(&Z::n(2))).floor(step);
 assert!(verifies(a,&c,step));c
}
fn table()->Vec<(Z,Z)>{
 let q=Z::pow2(850);let step=Z::pow2(40);let p=pi(&q,false);let rt=root7(&q);
 let q2=Z::pow2(880);let step2=Z::pow2(70);let p2=pi(&q2,true);let rt2=root7(&q2);
 let mut rows=vec![(Z::pow2(810),Z::n(0))];
 for r in 1..=65{
  let (c,s)=enclosures(r,&q,&p,&rt);
  let (cc,ss)=enclosures(r,&q2,&p2,&rt2);
  let a=quantize(&c,&step);let b=quantize(&s,&step);
  assert!(verifies(&cc,&a,&step2)&&verifies(&ss,&b,&step2));
  rows.push((a,b));
 }
 rows
}
fn approx(rows:&[(Z,Z)],k:usize,d:i64,x:&[i64;66],y:&[i64;66])->Z{
 assert!((1..=130).contains(&k));
 let mut s=Z::pow2(810).mul(&Z::n(d));
 for j in 1..=65{
  let r=j*k%131;let (a,b,sign)=if r<=65{(&rows[r].0,&rows[r].1,1)}else{(&rows[131-r].0,&rows[131-r].1,-1)};
  s=s.add(&a.mul(&Z::n(x[j]))).add(&b.mul(&Z::n(sign*y[j])));
 }
 s
}
fn at(d:i64,x:&[i64;66],y:&[i64;66],j:i64)->(i64,i64){
 let r=j.rem_euclid(131) as usize;
 if r==0{(2*d,0)}else if r<=65{(x[r],y[r])}else{(x[131-r],-y[131-r])}
}
fn product_slacks(d:i64,x:&[i64;66],y:&[i64;66],j:i64,k:i64,e:i64)->[i64;6]{
 let (a,b)=at(d,x,y,k);let (c,f)=at(d,x,y,k+j);let (g,h)=at(d,x,y,k-j);
 let u=2*a+e*(c+g);let v=2*b+e*(f+h);
 let dd=2*d+e*at(d,x,y,j).0;
 [2*dd-d-u,2*dd-d+u,6*dd-2*d-u-7*v,6*dd-2*d-u+7*v,6*dd-2*d+u-7*v,6*dd-2*d+u+7*v]
}
#[test] fn certified_table_and_sign_controls(){
 let rows=table();assert_eq!(rows.len(),66);
 for (r,(c,s)) in rows.iter().enumerate(){println!("dyadic {} {} {}",r,c.dec(),s.dec());}
 // Positive minimum trace form and its negative (not collision-qualified).
 let mut x=[0i64;66];let y=[0i64;66];x[1]=-4;
 for k in 1..=130{
  let a=approx(&rows,k,4,&x,&y);
  assert!(Z::n(1).le(&a));x[1]=4;
  let b=approx(&rows,k,-4,&x,&y);
  assert!(a.add(&b).eq(&Z::n(0)));x[1]=-4;
 }
 // Deliberately wrong coefficient must fail outward verification.
 let q=Z::pow2(850);let step=Z::pow2(40);let p=pi(&q,false);let rt=root7(&q);
 let (c,_)=enclosures(1,&q,&p,&rt);
 assert!(!verifies(&c,&rows[1].0.add(&Z::n(4)),&step));
}
#[test] fn multiplier_controls(){
 let mut x=[0i64;66];let mut y=[0i64;66];x[1]=-4;
 let mut n=0;
 for j in 1..=65{for k in 1..=65{for e in [-1,1]{
  for s in product_slacks(4,&x,&y,j,k,e){assert!(s>=0);n+=1}
 }}}
 assert_eq!(n,50700);
 x[1]=-8;y[2]=2;y[4]=2;y[5]=2;
 assert_eq!(*product_slacks(8,&x,&y,1,2,1).iter().min().unwrap(),-4);
 println!("product_rows_checked={n} formal_control_min_slack=-4");
}
