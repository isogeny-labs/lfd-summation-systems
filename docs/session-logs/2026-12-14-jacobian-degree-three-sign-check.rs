// Deterministic F8 controls only; no target-degree computation, random seeds or timing.
type F = u32;
const QS:[F;2]=[0b1011,0b1101];
const L:F=0b10010;
fn deg(x:F)->i32{31-x.leading_zeros() as i32}
fn rem(mut x:F,m:F)->F{while x!=0&&deg(x)>=deg(m){x^=m<<(deg(x)-deg(m));}x}
fn mul(mut x:F,mut y:F)->F{let mut z=0;while y!=0{if y&1!=0{z^=x;}x<<=1;y>>=1;}z}
fn p(x:F,y:F,m:F)->F{rem(mul(x,y),m)}
fn pow(mut x:F,mut n:u32,m:F)->F{let mut y=1;while n!=0{if n&1!=0{y=p(y,x,m);}x=p(x,x,m);n>>=1;}y}
fn inv(x:F,m:F)->F{assert_ne!(x,0);pow(x,6,m)}
fn tr(x:F,m:F)->F{let y=x^pow(x,2,m)^pow(x,4,m);assert!(y<=1);y}
fn sign(x:F)->i32{if x==0{1}else{-1}}
fn lambda(m:F)->F{inv(7,m)}
fn cubic(a:F,c:F,m:F)->F{tr(1^p(pow(a,3,m),inv(pow(c,2,m),m),m),m)}
fn walsh(f:&[F;8],l:F,m:F)->i32{(0..8).map(|x|sign(f[x as usize]^tr(p(l,x,m),m))).sum()}
fn functions(m:F)->Vec<[F;8]>{
 let mut out=Vec::new();
 for c in 1..8{for a in 0..8{out.push(std::array::from_fn(|h|cubic(a^(h as F),c,m)));}}
 for s in 1..8{for b in 0..2{out.push(std::array::from_fn(|h|b^tr(p(s,h as F,m),m)));}}
 out
}
#[test]
fn local_sign_and_exact_support(){
 let mut cubics=0;let mut affine=0;let mut columns=0;
 for m in QS{
  for c in 1..8{for a in 0..8{
   let f:[F;8]=std::array::from_fn(|h|cubic(a^(h as F),c,m));
   let rad=pow(c,3,m);
   assert_eq!(f.iter().sum::<F>(),4);
   for h in 0..8{
    let aa=a^h;let roots=(0..8).filter(|&x|pow(x,3,m)^p(aa,x,m)^c==0).count();
    assert_eq!(f[h as usize],(roots==1) as F);
    assert_eq!(f[h as usize]^f[(h^rad) as usize],1);
    cubics+=1;
   }
   for l in 0..8{let w=walsh(&f,l,m);assert_eq!(w.abs(),if tr(p(l,rad,m),m)==1{4}else{0});}
  }}
  for e in 1..8{for b in 1..8{for d in 0..8{
   let f=tr(p(p(d,b,m),inv(pow(e,2,m),m),m),m);
   let roots=(0..8).filter(|&x|pow(x,2,m)^p(e,x,m)^p(d,b,m)==0).count();
   assert_eq!(f,(roots==0) as F);affine+=1;
  }}}
  for det in 1..8{
   let mut active=0;
   for v in 0..8{for b in 0..8{
    if b==0&&v==0{continue;}
    let l=lambda(m);
    let ok=if v!=0{
     let c=p(det,inv(pow(v,2,m),m),m);
     let f:[F;8]=std::array::from_fn(|h|cubic(h as F,c,m));
     let lhs=tr(p(l,p(pow(det,3,m),v,m),m),m)==1;
     assert_eq!(walsh(&f,l,m)!=0,lhs);lhs
    }else{
     let e=p(det,inv(b,m),m);
     let s=p(pow(b,2,m),inv(pow(e,2,m),m),m);
     let f:[F;8]=std::array::from_fn(|h|tr(p(s,h as F,m),m));
     let lhs=p(pow(b,4,m),inv(pow(det,2,m),m),m)==l;
     assert_eq!(walsh(&f,l,m)!=0,lhs);lhs
    };
    active+=ok as usize;columns+=1;
   }}
   assert_eq!(active,33);
  }
 }
 println!("cubic_root_controls={cubics} quadratic_root_controls={affine} column_controls={columns}");
}
#[test]
fn crt_slice_and_joint_counts(){
 let m=QS[0];let n=QS[1];let l1=lambda(m);let l2=lambda(n);
 let mut slices=0;
 for tau in 0..2{
  let mut seen=[[false;8];8];
  for k in 0..32{
   let x=rem(mul(L,k),m)^tau; // translate by a fixed bit; derive actual parity below
   let y=rem(mul(L,k),n);
   assert!(!seen[x as usize][y as usize]);seen[x as usize][y as usize]=true;
   let t=tr(p(l1,tau,m),m);
   assert_eq!(tr(p(l1,x,m),m)^tr(p(l2,y,n),n),t);
  }
  let t=tr(p(l1,tau,m),m);
  for x in 0..8{for y in 0..8{assert_eq!(seen[x as usize][y as usize],tr(p(l1,x,m),m)^tr(p(l2,y,n),n)==t);slices+=1;}}
 }
 let fs=functions(m);let gs=functions(n);let mut pairs=0;let mut small=0;
 for f in &fs{for g in &gs{
  assert_eq!(f.iter().sum::<F>(),4);assert_eq!(g.iter().sum::<F>(),4);
  for t in 0..2{
   let mut j=0;
   for x in 0..8{for y in 0..8{
    if tr(p(l1,x,m),m)^tr(p(l2,y,n),n)==t&&f[x as usize]==1&&g[y as usize]==1{j+=1;}
   }}
   assert_eq!(8*j,64+sign(t)*walsh(f,l1,m)*walsh(g,l2,n));
   pairs+=1;
  }
  for h1 in 0..8{for h2 in 0..8{
   let mut j=0;let mut corr=0;
   for k in 0..8{
    let a=f[(h1^rem(mul(L,k),m)) as usize];let b=g[(h2^rem(mul(L,k),n)) as usize];
    j+=(a==1&&b==1) as i32;corr+=sign(a^b);
   }
   assert_eq!(4*j,8+corr);small+=1;
  }}
 }}
 println!("crt_membership_controls={slices} pair_slice_controls={pairs} small_affine_lift_controls={small}");
}
