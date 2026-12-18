// Frozen deterministic integer factorization screen, no RNG or target geometry.
// Rust 1.85.1 with Ubuntu GMP 6.x C ABI, exact divisibility checks.
use std::{ffi::{c_char,c_int,c_ulong,CString,CStr},mem::MaybeUninit};
#[repr(C)] struct Raw { alloc:c_int, size:c_int, limbs:*mut c_ulong }
#[link(name="gmp")]
extern "C" {
 fn __gmpz_init(x:*mut Raw); fn __gmpz_clear(x:*mut Raw);
 fn __gmpz_set_str(x:*mut Raw,s:*const c_char,b:c_int)->c_int;
 fn __gmpz_get_str(s:*mut c_char,b:c_int,x:*const Raw)->*mut c_char;
 fn __gmpz_set_ui(x:*mut Raw,n:c_ulong);
 fn __gmpz_cmp_ui(x:*const Raw,n:c_ulong)->c_int;
 fn __gmpz_cmp(x:*const Raw,y:*const Raw)->c_int;
 fn __gmpz_add(x:*mut Raw,a:*const Raw,b:*const Raw);
 fn __gmpz_sub(x:*mut Raw,a:*const Raw,b:*const Raw);
 fn __gmpz_mul(x:*mut Raw,a:*const Raw,b:*const Raw);
 fn __gmpz_mod(x:*mut Raw,a:*const Raw,m:*const Raw);
 fn __gmpz_powm_ui(x:*mut Raw,a:*const Raw,e:c_ulong,m:*const Raw);
 fn __gmpz_gcd(x:*mut Raw,a:*const Raw,b:*const Raw);
 fn __gmpz_divexact(x:*mut Raw,a:*const Raw,b:*const Raw);
 fn __gmpz_divisible_p(a:*const Raw,b:*const Raw)->c_int;
 fn __gmpz_fdiv_ui(a:*const Raw,b:c_ulong)->c_ulong;
 fn __gmpz_probab_prime_p(a:*const Raw,reps:c_int)->c_int;
}
struct Z(Raw);
impl Drop for Z {fn drop(&mut self){unsafe{__gmpz_clear(&mut self.0)}}}
impl Z {
 fn new()->Self{unsafe{let mut a=MaybeUninit::uninit();__gmpz_init(a.as_mut_ptr());Self(a.assume_init())}}
 fn ui(n:u64)->Self{let mut a=Self::new();unsafe{__gmpz_set_ui(&mut a.0,n as c_ulong)}a}
 fn parse(s:&str)->Self{let mut a=Self::new();let s=CString::new(s).unwrap();assert_eq!(unsafe{__gmpz_set_str(&mut a.0,s.as_ptr(),10)},0);a}
 fn dec(&self)->String{let mut buf=[0 as c_char;512];unsafe{__gmpz_get_str(buf.as_mut_ptr(),10,&self.0);CStr::from_ptr(buf.as_ptr()).to_str().unwrap().to_owned()}}
 fn eq(&self,b:&Self)->bool{unsafe{__gmpz_cmp(&self.0,&b.0)==0}}
 fn one(&self)->bool{unsafe{__gmpz_cmp_ui(&self.0,1)==0}}
 fn rem(&self,p:u64)->u64{unsafe{__gmpz_fdiv_ui(&self.0,p as c_ulong) as u64}}
 fn op(&self,b:&Self,fun:unsafe extern "C" fn(*mut Raw,*const Raw,*const Raw))->Self{let mut a=Self::new();unsafe{fun(&mut a.0,&self.0,&b.0)}a}
 fn add(&self,b:&Self,n:&Self)->Self{self.op(b,__gmpz_add).op(n,__gmpz_mod)}
 fn sub(&self,b:&Self,n:&Self)->Self{self.op(b,__gmpz_sub).op(n,__gmpz_mod)}
 fn mul(&self,b:&Self,n:&Self)->Self{self.op(b,__gmpz_mul).op(n,__gmpz_mod)}
 fn gcd(&self,b:&Self)->Self{self.op(b,__gmpz_gcd)}
 fn pow(&self,e:u64,n:&Self)->Self{let mut a=Self::new();unsafe{__gmpz_powm_ui(&mut a.0,&self.0,e as c_ulong,&n.0)}a}
 fn proper(&self,n:&Self)->bool{!self.one()&&!self.eq(n)}
 fn quotient(&self,d:&Self)->Self{assert_ne!(unsafe{__gmpz_divisible_p(&self.0,&d.0)},0);self.op(d,__gmpz_divexact)}
 fn prime_status(&self)->i32{unsafe{__gmpz_probab_prime_p(&self.0,32)}}
}
fn primes(b:usize)->Vec<u64>{let mut s=vec![true;b+1];s[0]=false;s[1]=false;for i in 2..=b{if s[i]&&i<=b/i{for j in (i*i..=b).step_by(i){s[j]=false}}}s.iter().enumerate().filter(|(_,x)|**x).map(|(i,_)|i as u64).collect()}
fn pp(p:u64,b:u64)->u64{let mut q=p;while q<=b/p{q*=p}q}
fn pm1(n:&Z,base:u64,b1:u64,b2:u64,ps:&[u64])->Option<Z>{
 let one=Z::ui(1);let mut a=Z::ui(base);let d=a.gcd(n);if d.proper(n){return Some(d)}
 for &p in ps.iter().take_while(|&&p|p<=b1){a=a.pow(pp(p,b1),n);let d=a.sub(&one,n).gcd(n);if d.proper(n){return Some(d)}if d.eq(n){return None}}
 for &p in ps.iter().filter(|&&p|p>b1&&p<=b2){let d=a.pow(p,n).sub(&one,n).gcd(n);if d.proper(n){return Some(d)}}
 None
}
struct Point {x:Z,z:Z}
fn dbl(p:&Point,a:&Z,b:&Z,n:&Z)->Point{
 let t=p.x.add(&p.z,n).pow(2,n);let u=p.x.sub(&p.z,n).pow(2,n);let d=t.sub(&u,n);
 Point{x:t.mul(&u,n).mul(b,n),z:d.mul(&u.mul(b,n).add(&a.mul(&d,n),n),n)}
}
fn diffadd(p:&Point,q:&Point,d:&Point,n:&Z)->Point{
 let a=p.x.add(&p.z,n).mul(&q.x.sub(&q.z,n),n);
 let b=p.x.sub(&p.z,n).mul(&q.x.add(&q.z,n),n);
 Point{x:d.z.mul(&a.add(&b,n).pow(2,n),n),z:d.x.mul(&a.sub(&b,n).pow(2,n),n)}
}
fn scalar(p:&Point,k:u64,a:&Z,b:&Z,n:&Z)->Point{
 assert!(k>0);let mut r=Point{x:p.x.op(n,__gmpz_mod),z:p.z.op(n,__gmpz_mod)};let mut s=dbl(p,a,b,n);
 for j in (0..(63-k.leading_zeros())).rev(){if k>>j&1==0{s=diffadd(&r,&s,p,n);r=dbl(&r,a,b,n)}else{r=diffadd(&r,&s,p,n);s=dbl(&s,a,b,n)}}r
}
fn ecm(n:&Z,sigma:u64,bound:u64,ps:&[u64])->Option<Z>{
 let s=Z::ui(sigma);let u=s.pow(2,n).sub(&Z::ui(5),n);let v=s.mul(&Z::ui(4),n);
 let mut p=Point{x:u.pow(3,n),z:v.pow(3,n)};
 let a=v.sub(&u,n).pow(3,n).mul(&u.mul(&Z::ui(3),n).add(&v,n),n);
 let b=p.x.mul(&v,n).mul(&Z::ui(16),n);
 let d=b.mul(&a,n).mul(&a.sub(&b,n),n).gcd(n);if d.proper(n){return Some(d)}if d.eq(n){return None}
 for &q in ps.iter().take_while(|&&q|q<=bound){p=scalar(&p,pp(q,bound),&a,&b,n);let d=p.z.gcd(n);if d.proper(n){return Some(d)}if d.eq(n){return None}}
 None
}
fn inert_sign(a:&Z)->bool{matches!(a.rem(7),3|5|6)}
fn report(n:&Z,d:&Z){
 assert!(d.proper(n));let q=n.quotient(d);assert!(d.op(&q,__gmpz_mul).eq(n));let g=d.gcd(&q);
 println!("factor={} cofactor={} gcd={} factor_mod7={} cofactor_mod7={} factor_gmp_prime_status={} cofactor_gmp_prime_status={}",d.dec(),q.dec(),g.dec(),d.rem(7),q.rem(7),d.prime_status(),q.prime_status());
 println!("coprime_inert_sign_obstruction={}",g.one()&&(inert_sign(d)||inert_sign(&q)));
}
#[test] fn matched_controls(){
 let ps=primes(100);
 let n=Z::ui(5917);let d=pm1(&n,2,5,5,&ps).expect("known smooth factor");assert_eq!(d.dec(),"61");report(&n,&d);
 let n=Z::ui(101);assert!(pm1(&n,2,5,100,&ps).is_none());assert!(ecm(&n,6,100,&ps).is_none());
 let n=Z::ui(523*263);assert!(inert_sign(&Z::ui(523)));assert!(!inert_sign(&Z::ui(263)));report(&n,&Z::ui(523));
 let n=Z::ui(523*523);assert!(!Z::ui(523).gcd(&n.quotient(&Z::ui(523))).one());
 // Positive ECM factor control: deterministic short sigma list on small semiprime.
 let n=Z::ui(101*103);let d=(6..=24).find_map(|s|ecm(&n,s,30,&ps)).expect("small ECM control");report(&n,&d);
}
#[test] fn frozen_b_factorization(){
 let n=Z::parse("276770985244720149112285968411882898467780316713339545393722103390230886324273100441890605905927443");
 let ps=primes(1_000_000);println!("C={} mod7={} gmp_prime_status={}",n.dec(),n.rem(7),n.prime_status());
 for base in [2,3,5]{println!("pminus1 base={} B1=100000 B2=1000000",base);if let Some(d)=pm1(&n,base,100_000,1_000_000,&ps){report(&n,&d);return}println!("no_factor");}
 for sigma in 6..=21{println!("ecm sigma={} B1=20000",sigma);if let Some(d)=ecm(&n,sigma,20_000,&ps){report(&n,&d);return}println!("no_factor_or_degenerate");}
 println!("bounded_no_factor; not primality or norm certificate");
}
