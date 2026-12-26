// Deterministic exact arithmetic certificate; no target-point operations.
// rustc +1.85.1 --edition=2021 -O <this file> -o /tmp/local-check
// /tmp/local-check experiments/ecc2k130-weil-factor/explicit_ppav.json
const P: u128 = 146505763881528721;
const A: u128 = 38531015900842053623;
const N: usize = 131;
fn gcd(mut a:u128,mut b:u128)->u128 {while b!=0 {let t=a%b;a=b;b=t;}a}
fn pow(mut a:u128,mut e:u128,p:u128)->u128 {
    assert!(p>1 && p<=P); a%=p;let mut z=1;
    while e>0 {if e&1==1 {z=z*a%p;}a=a*a%p;e>>=1;}z
}
fn td(n:u128)->bool {
    if n<2{return false;}let mut d=2;
    while d<=n/d {if n%d==0{return false;}d+=if d==2 {1}else{2};}true
}
// Complete N-1 certificate. Exact archived factors and witnesses; no factoring.
fn cert(n:u128,f:&[(u128,u32,u128)])->bool {
    if n<3||n>P{return false;}
    let mut product=1u128;
    for (i,&(q,e,a)) in f.iter().enumerate() {
        if e==0||!td(q)||f[..i].iter().any(|x|x.0==q) {return false;}
        for _ in 0..e {match product.checked_mul(q){Some(t)=>product=t,None=>return false}}
        if (n-1)%q!=0||pow(a,n-1,n)!=1 {return false;}
        let x=pow(a,(n-1)/q,n);
        if gcd((x+n-1)%n,n)!=1{return false;}
    }
    product==n-1
}
type Q=(u128,u128); // c+d*alpha, alpha^2=-alpha-2
fn mul(x:Q,y:Q,p:u128)->Q {
    let (c,d)=x;let(e,f)=y;
    ((c*e%p+p-2*(d*f%p)%p)%p,
     (c*f%p+d*e%p+p-d*f%p)%p)
}
fn qp(mut x:Q,mut n:u128,p:u128)->Q {
    let mut r=(1,0);while n>0 {if n&1==1 {r=mul(r,x,p);}x=mul(x,x,p);n>>=1;}r
}
fn projector(p:u128,split:bool,s:u128)->Vec<u128> {
    let alpha=(0,1);let beta=(p-1,p-1);
    let b2=mul(beta,beta,p);
    let ratio=mul(b2,(pow(2,p-2,p),0),p);
    let z0=qp(ratio,66,p);
    assert_ne!(z0,(1,0));assert_eq!(qp(z0,131,p),(1,0));
    assert_eq!(mul(alpha,z0,p),(s,0));
    assert_eq!(s*s%p,2);
    let zi=qp(z0,130,p);
    let mut v=Vec::new();let mut x=(1,0);
    let select=if split{(p-123,1)}else{(1,0)};
    // Common invertible 1/131 and (if split) 1/16 cancel in pivot normalization.
    for _ in 0..N {v.push(mul(x,select,p));x=mul(x,zi,p);}
    assert_eq!(x,(1,0));
    let mut w=Vec::new();
    for j in 0..2 {for k in 0..N-1 {
        let a=if j==0{v[k].0}else{v[k].1};
        let b=if j==0{v[N-1].0}else{v[N-1].1};
        w.push((a+p-b)%p);
    }}
    assert_ne!(w[0],0);let inv=pow(w[0],p-2,p);
    for a in &mut w{*a=*a*inv%p;}w
}
fn binding(v:&[u128],p:u128,expected:&[u128])->bool{
    v.len()==260&&expected.len()==260&&v[0]==1&&
    v.iter().zip(expected).all(|(&a,&b)|a<A&&a%p==b)
}
fn main(){
    let f=[(2,4,7),(3,1,3),(5,1,2),(289510489,1,2),(4001,1,2),(31,1,2),(17,1,2)];
    assert!(cert(P,&f));assert!(td(263));assert!(td(131));
    let mut bad=f;bad[3].0=289510487;assert!(!cert(P,&bad));
    let mut bad=f;bad[0].2=1;assert!(!cert(P,&bad));
    assert!(!cert(263*263,&[(2,1,5),(131,1,5)]));
    let (mut u0,mut u1)=(0i128,1i128);
    let (mut t0,mut t1)=(2i128,-1i128);
    for k in 1..=131{
        if k==2{assert_eq!(u1,-1);}
        if k==131{assert_eq!(u1,A as i128);assert_eq!(t1,-22283658519494248867);break;}
        (u0,u1)=(u1,-u1-2*u0);(t0,t1)=(t1,-t1-2*t0);
    }
    assert_eq!(263*P,A);
    let raw=std::fs::read_to_string(std::env::args().nth(1).expect("archive path")).unwrap();
    let (_,tail)=raw.split_once("\"generator_numerator\"").unwrap();
    let (_,tail)=tail.split_once('[').unwrap();let (arr,_)=tail.split_once(']').unwrap();
    let v:Vec<u128>=arr.split(',').map(|s|s.trim().parse().unwrap()).collect();
    for (p,split,s) in [(263,true,110),(P,false,14975904886999252)]{
        let w=projector(p,split,s);
        assert!(binding(&v,p,&w),"archive local line mismatch p={p}");
        let mut bad=v.clone();bad[1]=(bad[1]+1)%A;
        assert!(!binding(&bad,p,&w));println!("p={p} scalar={s} generator_residues=260/260");
    }
    println!("Lucas U131={A}, trace={t1}, prime_certificate=true, archive_generator_binding=true");
}
