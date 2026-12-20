// Deterministic small-box controls only. Rust 1.85.1, no external dependencies.
// n=5,m=7,r=3,deg P=11: same k=4 as archived middle scroll.
// No randomized inputs, no target-degree computation.
fn deg(x:u32)->i32 {31-x.leading_zeros() as i32}
fn mul(mut a:u32,mut b:u32)->u32 {let mut c=0;while b!=0{if b&1!=0{c^=a;}a<<=1;b>>=1;}c}
fn divrem(mut a:u32,b:u32)->(u32,u32){assert!(b!=0);let mut q=0;while a!=0&&deg(a)>=deg(b){let s=deg(a)-deg(b);q^=1<<s;a^=b<<s;}(q,a)}
fn rem(a:u32,b:u32)->u32{divrem(a,b).1}
fn gcd(mut a:u32,mut b:u32)->u32{while b!=0{let c=rem(a,b);a=b;b=c;}a}
fn fm(a:u32,b:u32,p:u32)->u32{rem(mul(a,b),p)}
fn inv(a:u32,p:u32)->u32{let(mut r,mut s,mut x,mut y)=(p,rem(a,p),0,1);while s!=0{let(q,z)=divrem(r,s);r=s;s=z;let t=x^fm(q,y,p);x=y;y=t;}assert_eq!(r,1);x}
fn irr(p:u32)->bool{let n=deg(p);let mut x=rem(2,p);for i in 1..=n{x=fm(x,x,p);if i<=n/2&&gcd(x^rem(2,p),p)!=1{return false;}}x==rem(2,p)}
fn ell(x:u32,v:u32)->u32{(fm(x,inv(18,v),v)>>(deg(v)-1))&1}
fn ell_eval(x:u32,v:u32)->u32{let mut z=0;for p in [2,3,7]{let a=fm(rem(x,p),inv(rem(v,p),p),p);z^=if p==7{a^fm(a,a,p)}else{a};}assert!(z<=1);z}
fn sign(x:u32)->i64{if x==0{1}else{-1}}
fn ksum(p:u32,v:u32)->i64{(0..(1<<deg(v))).filter(|&b|gcd(b,v)==1).map(|b|sign(ell(b,v)^ell(fm(p,inv(b,v),v),v))).sum()}
fn inert(b:u32,v:u32,e:u32,p:u32,q:u32)->bool{let v=rem(v,q);if v==0{return false;}let b=rem(b,q);let a=fm(b,b,q)^fm(v,rem(e,q),q);let c=fm(v,rem(p,q),q);(0..(1<<deg(q))).all(|x|fm(fm(x,x,q),x,q)^fm(a,x,q)^c!=0)}
type Mat=[[u32;2];2];
fn mm(a:Mat,b:Mat)->Mat{let mut c=[[0;2];2];for i in 0..2{for j in 0..2{for k in 0..2{c[i][j]^=a[i][k]&b[k][j];}}}c}
fn bit(a:u32,i:u32)->u32{(a>>i)&1}
fn wild(b:u32,d:u32,v:u32,e:u32)->bool{
 let a=[[bit(b,5),bit(d,9)],[bit(v,3),bit(e,7)]];
 let j=[[bit(b,4),bit(d,8)],[bit(v,2),bit(e,6)]];
 assert_eq!(a[0][0]&a[1][1]^a[0][1]&a[1][0],0);
 assert_eq!((a[0][0]&j[1][1])^(j[0][0]&a[1][1])^(a[0][1]&j[1][0])^(j[0][1]&a[1][0]),1);
 let ia=[[a[0][0]^1,a[0][1]],[a[1][0],a[1][1]^1]];
 a[0][0]^a[1][1]==1&&mm(mm(a,j),ia)!=[[0;2];2]
}
fn direct(p:u32,v:u32)->(i64,i64){let(mut total,mut pass)=(0,0);for b in 0..64{for e in 0..256{let(d,r)=divrem(p^mul(b,e),v);if r!=0||deg(d)>9{continue;}total+=1;if [2,3,7].iter().all(|&q|inert(b,v,e,p,q))&&wild(b,d,v,e){pass+=1;}}}(total,pass)}
#[test]fn full_degree_middle_direct_vs_character(){
 for residue in 1..=3{let p=(2048..4096).find(|&p|rem(p,7)==residue&&irr(p)).unwrap();
 for v in 8..16{if gcd(v,18)!=1{assert_eq!(direct(p,v).1,0);continue;}
 let phi=(0..8).filter(|&b|gcd(b,v)==1).count() as i64;
 let c=fm(rem(p,7),inv(fm(rem(v,7),rem(v,7),7),7),7);
 let(n,sigma)=if c==1{(3,-1)}else{(1,1)};
 let k=ksum(p,v);let(t,passed)=direct(p,v);
 assert_eq!(t,256*phi);assert_eq!(passed,4*(n*phi+sigma*k),"P={p:#x} V={v:#x}");
 println!("P={p:#x} V={v:#x} K={k} total={t} passing={passed}");
 }}
}
#[test]fn primitive_character_and_matched_residue_controls(){
 for v in 8..16{if gcd(v,18)!=1{continue;}for x in 0..8{assert_eq!(ell(x,v),ell_eval(x,v));}}
 assert_eq!(ksum(1,11),3);
 assert_eq!(4*(3*7-ksum(1,11)),72);
 assert_eq!(4*(7+ksum(1,11)),40);
}
#[test]fn prime_power_cancellation_and_crt(){
 let p=11;let p2=mul(p,p);let p4=mul(p2,p2);
 assert_eq!(ksum(2,p4),0); // derivative 1
 // Square P=1: record exact value; the vanishing criterion is not a converse.
 println!("K(1,p^4)={}",ksum(1,p4));
 let q=13;let v=mul(p2,q);
 let ep=fm(q,inv(q,p2),v);let eq=fm(p2,inv(p2,q),v);
 assert_eq!(ep^eq,1);
 for a in [1,2,3] {let local=|modulus:u32,idem:u32|->i64{(0..(1<<deg(modulus))).filter(|&b|gcd(b,modulus)==1).map(|b|sign(ell(fm(idem,b^fm(a,inv(b,modulus),modulus),v),v))).sum()};
 assert_eq!(ksum(a,v),local(p2,ep)*local(q,eq));}
}
