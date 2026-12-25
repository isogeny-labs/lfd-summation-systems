// Frozen deterministic small-ring and polynomial counting controls.
// Rust 1.85.1; no dependencies, randomness, or target-degree inputs.
// Binary polynomial encoding: bit i is coefficient of t^i.
fn deg(x:u32)->i32 {31-x.leading_zeros() as i32}
fn mul(mut x:u32,mut y:u32)->u32{let mut z=0;while y!=0{if y&1!=0{z^=x;}x<<=1;y>>=1;}z}
fn divrem(mut x:u32,y:u32)->(u32,u32){assert_ne!(y,0);let mut q=0;while x!=0&&deg(x)>=deg(y){let d=deg(x)-deg(y);q^=1<<d;x^=y<<d;}(q,x)}
fn rem(x:u32,y:u32)->u32{divrem(x,y).1}
fn gcd(mut x:u32,mut y:u32)->u32{while y!=0{let z=rem(x,y);x=y;y=z;}x}
fn pow(p:u32,a:u32)->u32{(0..a).fold(1,|x,_|mul(x,p))}
fn fm(x:u32,y:u32,m:u32)->u32{rem(mul(x,y),m)}
fn inv(x:u32,m:u32)->u32{let(mut r,mut s,mut u,mut v)=(m,x,0,1);while s!=0{let(q,z)=divrem(r,s);r=s;s=z;let w=u^fm(q,v,m);u=v;v=w;}assert_eq!(r,1);assert_eq!(fm(x,u,m),1);u}
fn chi(x:u32,c:u32,m:u32)->i64{if (fm(x,c,m)>>(deg(m)-1))&1==0{1}else{-1}}
#[test]
fn local_stationary_cosets(){
 let(mut cases,mut zeros,mut nonzero,mut shifts)=(0u64,0u64,0u64,0u64);
 for p in [2u32,3,7,11,13]{
  let q=1i64<<deg(p);
  for a in 1u32..=5{
   if deg(p)*a as i32>8{continue;}
   let m=pow(p,a);let size=1u32<<deg(m);
   let units:Vec<u32>=(1..size).filter(|&b|gcd(b,m)==1).collect();
   let inverses:Vec<u32>=units.iter().map(|&b|inv(b,m)).collect();
   // All primitive characters in small rings; fixed first three units in larger rings.
   let chars=if deg(m)<=4{units.len()}else{units.len().min(3)};
   let k=a/2;let small=pow(p,k);let big=pow(p,a-k);
   let reps:Vec<u32>=(1..(1u32<<deg(big))).filter(|&b|gcd(b,m)==1).collect();
   let ideal_size=1u32<<deg(small);
   for &target in &units{for &c in &units[..chars]{
    let direct:i64=units.iter().zip(&inverses).map(|(&b,&ib)|chi(b^fm(target,ib,m),c,m)).sum();
    if a==1{assert!(direct*direct<=4*q);}
    else{
     let mut predicted=0i64;
     let mut surviving=0i64;
     for &b in &reps{
      let root=rem(mul(b,b)^target,small)==0;
      let phase=chi(b^fm(target,inv(b,m),m),c,m);
      // Enumerate the entire coset independently of the stationarity test.
      let observed:i64=(0..ideal_size).map(|z|{let x=b^mul(big,z);chi(x^fm(target,inv(x,m),m),c,m)}).sum();
      let expected=if root{surviving+=1;phase*ideal_size as i64}else{0};
      assert_eq!(observed,expected,"p={p} a={a} P={target} c={c} b={b}");
      predicted+=expected;shifts+=ideal_size as u64;
     }
     assert_eq!(direct,predicted);
     assert!(surviving<=q.pow(a-2*k+k/2));
     assert!(direct.abs()<=q.pow(a-(k+1)/2));
     // Integer form of the coarser Q^(4a/5) inequality.
     assert!((direct.abs() as u128).pow(5)<=(q as u128).pow(4*a));
    }
    cases+=1;if direct==0{zeros+=1;}else{nonzero+=1;}
   }}
  }
 }
 assert!(zeros>0&&nonzero>0);
 println!("local cases={cases} zero={zeros} nonzero={nonzero} coset_elements={shifts}");
}
// Trial division by every smaller monic polynomial, independently of A^2 B^3.
fn factor(mut x:u32)->Vec<(u32,u32)>{
 let mut out=Vec::new();let mut p=2;
 while x!=1&&2*deg(p)<=deg(x){let mut a=0;while rem(x,p)==0{x=divrem(x,p).0;a+=1;}if a>0{out.push((p,a));}p+=1;}
 if x!=1{out.push((x,1));}out
}
fn derivative(x:u32)->u32{(x&0xaaaa_aaaa)>>1}
#[test]
fn squareful_and_divisor_counts(){
 let mut all=0u32;
 for n in 0u32..=10{
  let mut squareful=Vec::new();let mut divisor_sum=0u64;let mut weighted=0u64;
  for x in (1u32<<n)..(1u32<<(n+1)){
   let f=factor(x);
   assert_eq!(f.iter().fold(1,|v,&(p,a)|mul(v,pow(p,a))),x);
   if f.iter().all(|&(_,a)|a>=2){squareful.push(x);}
   divisor_sum+=f.iter().map(|&(_,a)|a as u64+1).product::<u64>();
   weighted+=1u64<<f.len();
  }
  let mut reconstructed=Vec::new();
  for j in 0..=n/3{
   if (n-3*j)%2!=0{continue;}
   let i=(n-3*j)/2;
   for b in (1u32<<j)..(1u32<<(j+1)){
    if gcd(b,derivative(b))!=1{continue;}
    for a in (1u32<<i)..(1u32<<(i+1)){reconstructed.push(mul(pow(a,2),pow(b,3)));}
   }
  }
  reconstructed.sort_unstable();
  assert_eq!(squareful,reconstructed); // also rejects multiplicity/duplicate parameterizations
  assert_eq!(divisor_sum,(n as u64+1)*(1u64<<n));
  assert!(weighted<=divisor_sum);
  assert!((squareful.len() as u64).pow(2)<16*(1u64<<n));
  println!("degree={n} squareful={} divisors={divisor_sum} weighted={weighted}",squareful.len());
  all+=1u32<<n;
 }
 assert_eq!(all,2047);
}
