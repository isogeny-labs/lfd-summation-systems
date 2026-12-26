// Deterministic small-box qualification, no target computation.
// rustc +1.85.1 --edition=2021 --test FILE -o checker
// ./checker --test-threads=1 --nocapture
type P = u32;
type M = [P; 4];
const L:P=0b10010; // t^4+t
const Q:P=7;
const DET:P=0b1000011011; // t^9+t^4+t^3+t+1
fn deg(a:P)->i32 {31-a.leading_zeros() as i32}
fn mul(mut a:P,mut b:P)->P {let mut c=0;while b!=0 {if b&1!=0 {c^=a;} b>>=1;a<<=1;}c}
fn divrem(mut a:P,b:P)->(P,P){assert_ne!(b,0);let mut q=0;while a!=0&&deg(a)>=deg(b){let s=deg(a)-deg(b);q^=1<<s;a^=b<<s;}(q,a)}
fn rem(a:P,b:P)->P{divrem(a,b).1}
fn gcd(mut a:P,mut b:P)->P{while b!=0{let r=rem(a,b);a=b;b=r;}a}
fn prod(a:P,b:P,m:P)->P{rem(mul(a,b),m)}
fn inverse(a:P,m:P)->Option<P>{(1..(1<<deg(m))).find(|&x|prod(a,x,m)==1)}
fn tr(m:M)->P{m[0]^m[3]}
fn det(m:M)->P{mul(m[0],m[3])^mul(m[1],m[2])}
fn mm(a:M,b:M)->M{[mul(a[0],b[0])^mul(a[1],b[2]),mul(a[0],b[1])^mul(a[1],b[3]),mul(a[2],b[0])^mul(a[3],b[2]),mul(a[2],b[1])^mul(a[3],b[3])]}
fn jet(m:M,n:i32)->M{m.map(|x|(x>>n)&1)}
fn plus(a:M,b:M)->M{[a[0]^b[0],a[1]^b[1],a[2]^b[2],a[3]^b[3]]}
const ID:M=[1,0,0,1];
fn gate(m:M,n:i32)->bool{
 let a=jet(m,n);let b=jet(m,n-1);
 if tr(a)!=1||mm(a,a)!=a||mm(mm(a,b),plus(ID,a))==[0;4]{return false;}
 for f in [2,3,Q] {
  let r=m.map(|x|rem(x,f));
  let s=if f==Q{mm(r,r.map(|x|prod(x,x,Q))).map(|x|rem(x,Q))}else{r};
  // F2-linear Frobenius after one closed-place period acts on 3 nonzero vectors.
  if tr(s)!=1||rem(det(s),f)!=1{return false;}
 }
 true
}
fn finite_vec(x:P)->P{rem(x,2)|(rem(x,3)<<1)|(rem(x,Q)<<2)}
fn parity(a:P)->i64{if a.count_ones()%2==0{1}else{-1}}
fn fc(c:P,lam:P)->i64{(0..4).filter(|&u|if c==1{u!=1}else{u==1}).map(|u|parity(lam&(u<<2))).sum()}
fn top(a:P,n:i32)->P{(a>>(n-1))&1}
fn representative(lam:P,square:bool)->P{
 (0..16).find(|&a|(0..16).all(|x|{
  let z=if square{prod(x,x,L)}else{x};
  parity(lam&finite_vec(z))==parity(top(prod(a,x,L),4))
 })).unwrap()
}
fn irr(p:P)->bool{let n=deg(p);(1..=n/2).all(|d|((1<<d)..(1<<(d+1))).all(|f|rem(p,f)!=0))}
#[test]
fn direct_box_orbits_and_fourier(){
 assert!(irr(DET));let n=5;let limit=1<<(n+1);
 let mut counts=[0u64;16];let mut rejected=0;
 // Exhaust every first column and every E; D uniquely recovered since V=0 impossible.
 for b in 0..limit{for v in 1..limit{for e in 0..limit{
  let(d,r)=divrem(DET^mul(b,e),v);
  if r!=0||d>=limit{continue;}
  let m=[b,d,v,e];assert_eq!(det(m),DET);
  if !gate(m,n){rejected+=1;continue;}
  let a=jet(m,n);let k=a[0]|a[1]<<1|a[2]<<2|a[3]<<3;counts[k as usize]+=1;
  for s0 in 0..16{let s=[s0&1,(s0>>1)&1,(s0>>2)&1,(s0>>3)&1];
   if det(s)!=1{continue;}let inv=[s[3],s[1],s[2],s[0]];
   let z=mm(mm(inv,m),s);assert_eq!(det(z),DET);assert!(gate(z,n));
  }
 }}}
 let nonzero:Vec<_>=counts.iter().filter(|&&x|x!=0).collect();
 assert_eq!(nonzero.len(),6);assert!(nonzero.iter().all(|x|*x==nonzero[0]));assert!(rejected>0);
 let mut sum=0i64;let mut direct=0i64;let mut main=0i64;
 for v in (1<<n)..limit{if gcd(v,L)!=1{continue;}
  let inv_l=inverse(rem(v,L),L).unwrap();let c=prod(rem(DET,Q),inverse(prod(rem(v,Q),rem(v,Q),Q),Q).unwrap(),Q);
  for b in 1..(1<<n){let Some(ib)=inverse(b,v) else{continue;};
   let e=prod(rem(DET,v),ib,v);let bf=prod(b,inv_l,L);let ef=prod(e,inv_l,L);
   let f=finite_vec(prod(bf,bf,L)^ef);let bit=top(e,n);
   if f&3==0&&bit==0&&if c==1{f>>2!=1}else{f>>2==1}{direct+=1;}
   main+=fc(c,0);
   let mut per=0;for lam in 0..16{for nu in 0..2{per+=fc(c,lam)*parity((lam&f)^(nu*bit));}}
   assert!(per==0||per==32);sum+=per;
  }
 }
 assert_eq!(sum,32*direct);assert_eq!(counts.iter().sum::<u64>(),(6*direct) as u64);
 println!("direct_counts={:?} rejected={} full_v_residues={} fourier={} zero_frequency={}",counts,rejected,direct,sum,main);
}
#[test]
fn weighted_crt_and_repeated_bad_primes(){
 let mut cases=0u64;let mut bad_repeated=0u64;let mut unit_controls=0;
 for n in [5,6,7]{for v in (1<<n)..(1<<(n+1)){
  if gcd(v,L)!=1{continue;}assert_eq!(gcd(v,DET),1);
  let inv_l=inverse(rem(v,L),L).unwrap();let l_v=inverse(rem(L,v),v).unwrap();
  let mut unit_sum=0i64;
  for b in 1..(1<<n){let Some(ib)=inverse(b,v) else{continue;};let e=prod(DET,ib,v);
   let bf=prod(b,inv_l,L);let ef=prod(e,inv_l,L);
   let f=finite_vec(prod(bf,bf,L)^ef);let bit=top(e,n);unit_sum+=parity(bit);
   for lam in 0..16{let a=representative(lam,false);let ap=representative(lam,true);
    for nu in 0..2{
     let term=prod(prod(ap,l_v,v),b,v)^prod(prod(a^(nu*L),l_v,v),e,v);
     assert_eq!(parity(top(term,n)),parity((lam&f)^(nu*bit)));cases+=1;
     for p in [0b1011,0b1101] {if rem(v,mul(p,p))==0&&rem(mul(ap,a^(nu*L)),p)==0&&lam!=0{bad_repeated+=1;}}
    }
   }
  }
  let mut mu=1;
  for d in 1..=n{for p in (1<<d)..(1<<(d+1)){if irr(p)&&rem(v,p)==0{if rem(v,mul(p,p))==0{mu=0;}else{mu=-mu;}}}}
  assert_eq!(unit_sum,mu);unit_controls+=1;
 }}
 assert!(bad_repeated>0);println!("weighted_cases={} repeated_bad_frequency_elements={} additive_unit_controls={}",cases,bad_repeated,unit_controls);
}
