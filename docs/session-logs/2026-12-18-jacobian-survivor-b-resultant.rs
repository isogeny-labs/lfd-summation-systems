// Deterministic exact relative resultant and bounded factor removal.
// No dependencies, RNG, floating point or target geometry.
type F=(i128,i128);
type P=Vec<F>;
const Z:F=(0,0); const O:F=(1,0);
fn f(a:i128,b:i128,p:i128)->F{(a.rem_euclid(p),b.rem_euclid(p))}
fn add(a:F,b:F,p:i128)->F{f(a.0+b.0,a.1+b.1,p)}
fn sub(a:F,b:F,p:i128)->F{f(a.0-b.0,a.1-b.1,p)}
fn mul(a:F,b:F,p:i128)->F{f(a.0*b.0-2*a.1*b.1,a.0*b.1+a.1*b.0-a.1*b.1,p)}
fn pow(mut a:F,mut n:usize,p:i128)->F{let mut b=O;while n>0{if n&1==1{b=mul(b,a,p)}a=mul(a,a,p);n>>=1;}b}
fn inv(a:F,p:i128)->F{let b=f(a.0-a.1,-a.1,p);let n=mul(a,b,p);assert_eq!(n.1,0);assert_ne!(n.0,0);let x=mul(b,pow(n,(p-2)as usize,p),p);assert_eq!(mul(a,x,p),O);x}
fn trim(a:&mut P){while a.last()==Some(&Z){a.pop();}}
fn resultant(mut a:P,mut b:P,p:i128)->F{
    trim(&mut a);trim(&mut b);let mut acc=O;
    loop{
        if b.is_empty(){return Z}
        if b.len()==1{return mul(acc,pow(b[0],a.len()-1,p),p)}
        if a.len()<b.len(){if (a.len()-1)*(b.len()-1)%2==1{acc=sub(Z,acc,p)}std::mem::swap(&mut a,&mut b);continue}
        let m=a.len()-1;let n=b.len()-1;let lc=b[n];let ilc=inv(lc,p);
        while a.len()>=b.len(){let k=a.len()-b.len();let c=mul(*a.last().unwrap(),ilc,p);for j in 0..=n{a[k+j]=sub(a[k+j],mul(c,b[j],p),p)}trim(&mut a);}
        if a.is_empty(){return Z}
        if m*n%2==1{acc=sub(Z,acc,p)}
        acc=mul(acc,pow(lc,m-(a.len()-1),p),p);
        std::mem::swap(&mut a,&mut b);
    }
}
fn candidate(p:i128)->P{let mut a=vec![Z;17];a[8]=(11,0);for (j,c,d) in [(2usize,-2,1),(5,0,1),(8,-3,-1)]{a[8-j]=f(c,d,p);a[8+j]=f(c-d,-d,p);}a}
fn relative(p:u64)->u64{let p=p as i128;let v=resultant(vec![O;131],candidate(p),p);assert_eq!(v.1,0);v.0 as u64}
fn absolute_mod(p:u64)->u64{let p=p as i128;let a=candidate(p);let b:P=a.iter().map(|x|f(x.0-x.1,-x.1,p)).collect();let mut c=vec![Z;33];for i in 0..17{for j in 0..17{c[i+j]=add(c[i+j],mul(a[i],b[j],p),p)}}assert!(c.iter().all(|x|x.1==0));let v=resultant(vec![O;131],c,p);assert_eq!(v.1,0);v.0 as u64}
fn is_prime(p:u64)->bool{if p<2{return false}if p%2==0{return p==2}let mut i=3;while i<=p/i{if p%i==0{return false}i+=2;}true}
fn inert(p:u64)->bool{matches!(p%7,3|5|6)}
// Base 2^32 unsigned integer, little endian, canonical nonempty representation.
type Big=Vec<u32>;
fn mod_small(a:&Big,p:u64)->u64{let mut r=0u128;for &v in a.iter().rev(){r=((r<<32)+v as u128)%p as u128;}r as u64}
fn scale(a:&mut Big,c:u64){let mut carry=0u128;for v in a.iter_mut(){let x=*v as u128*c as u128+carry;*v=x as u32;carry=x>>32;}while carry!=0{a.push(carry as u32);carry>>=32;}}
fn add_scaled(a:&mut Big,b:&Big,c:u64){let mut carry=0u128;a.resize(a.len().max(b.len()),0);for i in 0..a.len(){let x=a[i] as u128+(*b.get(i).unwrap_or(&0) as u128)*c as u128+carry;a[i]=x as u32;carry=x>>32;}while carry!=0{a.push(carry as u32);carry>>=32;}}
fn div_small(a:&mut Big,p:u64)->u64{let mut r=0u128;for v in a.iter_mut().rev(){let x=(r<<32)+*v as u128;*v=(x/p as u128)as u32;r=x%p as u128;}while a.len()>1&&a.last()==Some(&0){a.pop();}r as u64}
fn hex(a:&Big)->String{let mut s=format!("{:x}",a.last().unwrap());for v in a.iter().rev().skip(1){s.push_str(&format!("{:08x}",v));}s}
fn decimal(a:&Big)->String{let mut b=a.clone();let mut s=Vec::new();while b!=vec![0]{s.push(div_small(&mut b,10)as u8+b'0');}if s.is_empty(){return "0".into()}s.reverse();String::from_utf8(s).unwrap()}
fn crt_push(x:&mut Big,m:&mut Big,p:u64,r:u64){let t=(r+p-mod_small(x,p))%p;let im=inv((mod_small(m,p)as i128,0),p as i128).0 as u64;let c=(t as u128*im as u128%p as u128)as u64;add_scaled(x,m,c);scale(m,p);assert_eq!(mod_small(x,p),r);}
fn order(p:u64)->u64{let mut r=p%131;for k in 1..=130{if r==1{return k}r=r*(p%131)%131;}panic!("not a unit")}
fn take_factor(a:&mut Big,p:u64)->u32{let mut e=0;while mod_small(a,p)==0{assert_ne!(*a,vec![0]);assert_eq!(div_small(a,p),0);e+=1;}e}
#[test] fn matched_controls(){
    let p=523;assert_eq!(resultant(vec![((-3i128).rem_euclid(p),0),O],vec![((-5i128).rem_euclid(p),0),O],p),(p-2,0));
    assert_eq!(resultant(vec![O;131],vec![(p-1,0),O],p),(131,0));
    assert_eq!(resultant(vec![O;131],vec![Z,O],p),O);
    assert_eq!(resultant(vec![(p-1,0),O],vec![(p-1,0),O],p),Z);
    let mut x=vec![0];let mut m=vec![1];crt_push(&mut x,&mut m,101,12345%101);crt_push(&mut x,&mut m,127,12345%127);assert_eq!(x,vec![12345]);assert_eq!(decimal(&x),"12345");assert_eq!(div_small(&mut x,5),0);assert_eq!(x,vec![2469]);
}
#[test] fn exact_b_resultant(){
    // Each prime >2^29, 23 primes give modulus >2^667 > 26^130.
    let mut x=vec![0];let mut m=vec![1];let mut primes=Vec::new();let mut p=1_000_000_007u64;
    while primes.len()<23{if inert(p)&&is_prime(p){assert!(p>1<<29);let r=relative(p);crt_push(&mut x,&mut m,p,r);primes.push((p,r));}p+=2;}
    assert_ne!(x,vec![0]);assert!(x.len()<=21); // bound 650 bits, also follows from exact CRT proof
    for &(p,r) in &primes{assert_eq!(mod_small(&x,p),r);println!("crt prime={} residue={}",p,r)}
    // Disjoint checks of the absolute resultant, including split quadratic primes.
    for p in [101u64,103,107,109,113,127,137,139]{assert!(is_prime(p));let r=mod_small(&x,p);assert_eq!(absolute_mod(p),(r*r)%p);println!("absolute check p={} residue={}",p,absolute_mod(p));}
    println!("relative_resultant_decimal={}",decimal(&x));println!("relative_resultant_hex={}",hex(&x));println!("crt_modulus_hex={}",hex(&m));
    let mut q=x.clone();let ell=146505763881528721u64;
    let e=take_factor(&mut q,ell);println!("known_factor={} exponent={}",ell,e);
    let mut sieve=vec![true;1_000_001];sieve[0]=false;sieve[1]=false;for i in 2..=1000{if sieve[i]{for j in (i*i..=1_000_000).step_by(i){sieve[j]=false;}}}
    for p in 2..=1_000_000u64{if sieve[p as usize]{let e=take_factor(&mut q,p);if e>0{println!("factor={} exponent={} inert={} order={}",p,e,inert(p),if p==131{0}else{order(p)});}}}
    println!("residual_decimal={}",decimal(&q));println!("residual_hex={}",hex(&q));
    // Complete factorization is not asserted unless residual is one.
}
