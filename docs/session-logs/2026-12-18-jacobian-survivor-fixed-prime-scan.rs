// Deterministic exact bounded fixed-prime parity scan, no target execution.
type F = (i128,i128);
type P = Vec<F>;
const Z:F=(0,0); const O:F=(1,0);
fn f(a:i128,b:i128,m:i128)->F{(a.rem_euclid(m),b.rem_euclid(m))}
fn add(x:F,y:F,m:i128)->F{f(x.0+y.0,x.1+y.1,m)}
fn sub(x:F,y:F,m:i128)->F{f(x.0-y.0,x.1-y.1,m)}
fn mul(x:F,y:F,m:i128)->F{f(x.0*y.0-2*x.1*y.1,x.0*y.1+x.1*y.0-x.1*y.1,m)}
fn pow(mut x:F,mut n:i128,m:i128)->F{let mut a=O;while n>0{if n&1==1{a=mul(a,x,m)}x=mul(x,x,m);n>>=1;}a}
fn inv(x:F,p:i128)->F{assert_ne!(x,Z);let y=pow(x,p*p-2,p);assert_eq!(mul(x,y,p),O);y}
fn trim(a:&mut P){while a.last()==Some(&Z){a.pop();}}
fn norm(a:&P,m:i128)->P{let mut v=a.iter().map(|x|f(x.0,x.1,m)).collect();trim(&mut v);v}
fn monic(mut a:P,p:i128)->P{if let Some(&x)=a.last(){let y=inv(x,p);for v in &mut a{*v=mul(*v,y,p);}}a}
fn rem_monic(mut a:P,b:&P,m:i128)->P{assert_eq!(b.last(),Some(&O));trim(&mut a);while a.len()>=b.len(){let i=a.len()-b.len();let x=*a.last().unwrap();for(j,&y)in b.iter().enumerate(){a[i+j]=sub(a[i+j],mul(x,y,m),m)}trim(&mut a);}a}
fn gcd(mut a:P,mut b:P,p:i128)->P{while !b.is_empty(){b=monic(b,p);let c=rem_monic(a,&b,p);a=b;b=c;}monic(a,p)}
fn pmul(a:&P,b:&P,h:&P,m:i128)->P{if a.is_empty()||b.is_empty(){return vec![]}let mut c=vec![Z;a.len()+b.len()-1];for(i,&x)in a.iter().enumerate(){for(j,&y)in b.iter().enumerate(){c[i+j]=add(c[i+j],mul(x,y,m),m)}}rem_monic(c,h,m)}
fn padd(a:&P,b:&P,m:i128)->P{let mut c=vec![Z;a.len().max(b.len())];for(i,v)in c.iter_mut().enumerate(){*v=add(*a.get(i).unwrap_or(&Z),*b.get(i).unwrap_or(&Z),m)}trim(&mut c);c}
fn pscale(a:&P,s:F,m:i128)->P{let mut c=a.iter().map(|&x|mul(x,s,m)).collect();trim(&mut c);c}
fn ppow(mut a:P,mut n:usize,h:&P,m:i128)->P{let mut c=vec![O];while n>0{if n&1==1{c=pmul(&c,&a,h,m)}a=pmul(&a,&a,h,m);n>>=1;}c}
fn eval(poly:&P,x:&P,h:&P,m:i128)->P{let mut a=vec![];for &v in poly.iter().rev(){a=padd(&pmul(&a,x,h,m),&norm(&vec![v],m),m)}a}
fn candidate(terms:&[(usize,i128,i128)])->P{let n=terms.iter().map(|t|t.0).max().unwrap();let mut a=vec![Z;2*n+1];a[n]=(11,0);for &(j,c,d) in terms{a[n-j]=(c,d);a[n+j]=(c-d,-d);}a}
fn order131(p:usize)->usize{let mut a=p%131;for k in 1..=130{if a==1{return k}a=a*(p%131)%131}panic!("not a unit")}
fn lift_and_eval(poly:&P,h:&P,p:i128)->P{let m=p*p;let x=rem_monic(vec![Z,O],h,m);let e=padd(&ppow(x.clone(),131,h,m),&vec![(m-1,0)],m);assert!(e.iter().all(|v|v.0%p==0&&v.1%p==0));let inv131=pow((131%p,0),p-2,p).0; // lift inverse of 131 modulo p^2
 let i=(inv131*(2-131*inv131)).rem_euclid(m);assert_eq!((131*i)%m,1);
 let correction=pscale(&pmul(&e,&x,h,m),((-i).rem_euclid(m),0),m);
 let w=padd(&x,&correction,m);assert_eq!(ppow(w.clone(),131,h,m),vec![O]);let v=eval(poly,&w,h,m);assert!(v.iter().all(|x|x.0%p==0&&x.1%p==0));v}
fn root_gcd(poly:&P,p:i128)->P{gcd(norm(poly,p),vec![O;131],p)}
#[test] fn matched_lift_controls(){let p=523i128;assert_eq!(order131(p as usize),2);assert_eq!(pow(((-7i128).rem_euclid(p),0),(p-1)/2,p),(p-1,0));let mut root=Z;for a in 0..p{let w=pow((a,1),(p*p-1)/131,p);if w!=O{root=w;break}}assert_ne!(root,Z);
 let h=vec![sub(Z,root,p),O];let m=p*p;let x=rem_monic(vec![Z,O],&h,m);let e=padd(&ppow(x.clone(),131,&h,m),&vec![(m-1,0)],m);let i=pow((131,0),p-2,p).0;let i=(i*(2-131*i)).rem_euclid(m);let w=padd(&x,&pscale(&pmul(&e,&x,&h,m),((-i).rem_euclid(m),0),m),m);assert_eq!(w.len(),1);
 let zero=vec![sub(Z,w[0],m),O];let mut one=zero.clone();one[0]=add(one[0],(p,0),m);
 assert_eq!(root_gcd(&zero,p),h);assert_eq!(root_gcd(&one,p),h);assert!(lift_and_eval(&zero,&h,p).is_empty());assert_eq!(lift_and_eval(&one,&h,p),vec![(p,0)]);assert_eq!(root_gcd(&vec![O],p),vec![O]);}
#[test] fn bounded_scan(){const LIMIT:usize=1_000_000;let mut prime=vec![true;LIMIT+1];prime[0]=false;prime[1]=false;for k in 2..=1000{if prime[k]{for j in (k*k..=LIMIT).step_by(k){prime[j]=false;}}}
 let polys=[candidate(&[(2,-2,0),(3,-3,-2),(5,-1,1)]),candidate(&[(2,-2,1),(5,0,1),(8,-3,-1)])];
 let mut counts=[0usize;3];let mut hits=[0usize;2];let mut odd=[0usize;2];
 for p in 3..=LIMIT{if !prime[p]||p==7||p==131{continue}let q=p as i128;if pow(((-7i128).rem_euclid(q),0),(q-1)/2,q)!=(q-1,0){continue}let ord=order131(p);let i=match ord{2=>0,10=>1,26=>2,_=>continue};counts[i]+=1;for(c,poly)in polys.iter().enumerate(){let h=root_gcd(poly,q);assert!(!h.is_empty());if h.len()==1{continue}assert_eq!((h.len()-1)%(ord/2),0);hits[c]+=1;let v=lift_and_eval(poly,&h,q);if !v.is_empty(){odd[c]+=1}println!("hit candidate={} p={} ord={} gcd={:?} eval_mod_p2={:?} exact_v1_some={}",c,p,ord,h,v,!v.is_empty());}}
 println!("limit={} eligible={:?} hits={:?} exact_v1_prime_counts={:?}",LIMIT,counts,hits,odd);}
