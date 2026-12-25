// Deterministic deficient-V controls. Rust 1.85.1; no dependencies or random seeds.
// n=5,6; m=n+2; r=n-2; degree P=2n+1. Direct division, not Bezout.
fn deg(x:u32)->i32 {31-x.leading_zeros() as i32}
fn mul(mut a:u32,mut b:u32)->u32 {let mut c=0;while b!=0{if b&1!=0{c^=a;}a<<=1;b>>=1;}c}
fn divrem(mut a:u32,b:u32)->(u32,u32){assert!(b!=0);let mut q=0;while a!=0&&deg(a)>=deg(b){let s=deg(a)-deg(b);q^=1<<s;a^=b<<s;}(q,a)}
fn rem(a:u32,b:u32)->u32{divrem(a,b).1}
fn gcd(mut a:u32,mut b:u32)->u32{while b!=0{let c=rem(a,b);a=b;b=c;}a}
fn fm(a:u32,b:u32,p:u32)->u32{rem(mul(a,b),p)}
fn inv(a:u32,p:u32)->u32{let(mut r,mut s,mut x,mut y)=(p,rem(a,p),0,1);while s!=0{let(q,z)=divrem(r,s);r=s;s=z;let t=x^fm(q,y,p);x=y;y=t;}assert_eq!(r,1);x}
fn irr(p:u32)->bool{let n=deg(p);let mut x=rem(2,p);for i in 1..=n{x=fm(x,x,p);if i<=n/2&&gcd(x^rem(2,p),p)!=1{return false;}}x==rem(2,p)}
fn inert(b:u32,v:u32,e:u32,p:u32,q:u32)->bool{let v=rem(v,q);if v==0{return false;}let b=rem(b,q);let a=fm(b,b,q)^fm(v,rem(e,q),q);let c=fm(v,rem(p,q),q);(0..(1<<deg(q))).all(|x|fm(fm(x,x,q),x,q)^fm(a,x,q)^c!=0)}
type Mat=[[u32;2];2];
fn mm(a:Mat,b:Mat)->Mat{let mut c=[[0;2];2];for i in 0..2{for j in 0..2{for k in 0..2{c[i][j]^=a[i][k]&b[k][j];}}}c}
fn bit(a:u32,i:u32)->u32{(a>>i)&1}

const L:u32=18;
fn wild(n:u32,b:u32,d:u32,v:u32,e:u32)->bool{
 let m=n+2;let r=n-2;let s=m+2;
 let a=[[bit(b,n),bit(d,s)],[bit(v,r),bit(e,m)]];
 let j=[[bit(b,n-1),bit(d,s-1)],[bit(v,r-1),bit(e,m-1)]];
 assert_eq!(a[0][0]&a[1][1]^a[0][1]&a[1][0],0);
 assert_eq!((a[0][0]&j[1][1])^(j[0][0]&a[1][1])^(a[0][1]&j[1][0])^(j[0][1]&a[1][0]),1);
 let ia=[[a[0][0]^1,a[0][1]],[a[1][0],a[1][1]^1]];
 a[0][0]^a[1][1]==1&&mm(mm(a,j),ia)!=[[0;2];2]
}
fn run_box(n:u32){
 let m=n+2;let r=n-2;let s=m+2;
 let mut positive=0;let mut rejected=0;let mut pairs=0;let mut has_nonconstant=0;
 for residue in 1..=3 {
  let p=(1<<(2*n+1)..1<<(2*n+2)).find(|&p|rem(p,7)==residue&&irr(p)).unwrap();
  let(mut total,mut finite,mut passing)=(0u64,0u64,0u64);
  for v in 1..1<<r {for b in 1<<n..1<<(n+1) {
   let mut rows=Vec::new();
   for e in 0..1<<(m+1) {
    let(d,z)=divrem(p^mul(b,e),v);
    if z!=0||deg(d)>s as i32 {continue;}
    rows.push((d,e));
   }
   if gcd(b,v)!=1 {assert!(rows.is_empty());continue;}
   assert_eq!(rows.len(),32);
   total+=rows.len() as u64;
   let good:Vec<_>=rows.iter().copied().filter(|&(d,e)|{
    let _=d;
    [2,3,7].iter().all(|&q|inert(b,v,e,p,q))
   }).collect();
   let expected=if gcd(v,L)!=1 {0} else {
    let c=fm(rem(p,7),inv(fm(rem(v,7),rem(v,7),7),7),7);
    if c==1 {3} else {1}
   };
   assert_eq!(good.len(),2*expected);
   finite+=good.len() as u64;
   let mut count=0;
   for &(d,e) in &good {
    let twin=(d^mul(b,L),e^mul(v,L));
    assert!(good.contains(&twin));
    let a=wild(n,b,d,v,e);
    assert_ne!(a,wild(n,b,twin.0,v,twin.1));
    if a {count+=1;}
   }
   assert_eq!(count,expected);
   passing+=count as u64;
   pairs+=expected;
   if expected==0 {rejected+=1;}else{positive+=1;if v!=1{has_nonconstant+=1;}}
  }}
  println!("n={n} P={p:#x} residue={residue} total={total} finite={finite} passing={passing}");
 }
 assert!(positive>0&&rejected>0&&pairs>0);
 if n==6 {assert!(has_nonconstant>0);}
 println!("n={n} positive first columns={positive} rejected first columns={rejected} passing pairs={pairs} nonconstant positive={has_nonconstant}");
}
#[test]fn degree_eleven_deficient_v(){run_box(5);}
#[test]fn degree_thirteen_deficient_v(){run_box(6);}
