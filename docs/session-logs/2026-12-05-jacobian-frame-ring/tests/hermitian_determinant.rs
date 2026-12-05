//! Independent exact H determinant from the hash-bound archived integer matrix.
//! Separate from the lattice-index proof and from Bareiss frame computation.
use num_bigint::BigInt;
use num_integer::Integer;
use num_traits::{One, ToPrimitive, Zero};
type F = (u64,u64);
type Z = (BigInt,BigInt);
type Mat = Vec<Vec<Z>>;
const N:usize=130;
const CRT:&str=include_str!("../../2026-12-04-jacobian-target-crt-matrices.txt");
fn pow(mut x:u64,mut k:u64,p:u64)->u64 {
    let mut y=1;
    while k>0 { if k&1==1 {y=y*x%p;} x=x*x%p;k>>=1; } y
}
fn prime(p:u64)->bool {
    if p<2{return false}
    if p%2==0{return p==2}
    let mut d=3;
    while d<=p/d {if p%d==0{return false}d+=2;} true
}
fn add(x:u64,y:u64,p:u64)->u64 {(x+y)%p}
fn sub(x:u64,y:u64,p:u64)->u64 {(x+p-y)%p}
fn mul(x:F,y:F,p:u64)->F {
    let bd=x.1*y.1%p;
    (sub(x.0*y.0%p,2*bd%p,p),
     sub(add(x.0*y.1%p,x.1*y.0%p,p),bd,p))
}
fn inv(x:F,p:u64)->F {
    let c=(sub(x.0,x.1,p),sub(0,x.1,p));
    let n=mul(x,c,p);
    assert_eq!(n.1,0);assert_ne!(n.0,0);
    let k=pow(n.0,p-2,p);
    let z=(c.0*k%p,c.1*k%p);
    assert_eq!(mul(x,z,p),(1,0));z
}

fn det_mod(m:&Mat,p:u64)->F {
    let n=m.len();
    let q=BigInt::from(p);
    let mut a:Vec<Vec<F>>=m.iter().map(|row|row.iter().map(|(a,b)|
        (a.mod_floor(&q).to_u64().unwrap(),b.mod_floor(&q).to_u64().unwrap())).collect()).collect();
    let mut det=(1,0);
    for i in 0..n {
        let Some(j)=(i..n).find(|&j|a[j][i]!=(0,0)) else {return (0,0)};
        if i!=j {a.swap(i,j);det=(sub(0,det.0,p),sub(0,det.1,p));}
        let pivot=a[i][i];
        det=mul(det,pivot,p);
        let pinv=inv(pivot,p);
        for j in i+1..n {
            if a[j][i]==(0,0){continue}
            let f=mul(a[j][i],pinv,p);
            for k in i+1..n {
                let v=mul(f,a[i][k],p);
                a[j][k]=(sub(a[j][k].0,v.0,p),sub(a[j][k].1,v.1,p));
            }
            a[j][i]=(0,0);
        }
    }
    det
}

fn crt_step(x:&mut BigInt,m:&BigInt,r:u64,p:u64) {
    let q=BigInt::from(p);
    let v=x.mod_floor(&q).to_u64().unwrap();
    let mm=m.mod_floor(&q).to_u64().unwrap();
    assert_ne!(mm,0);
    let t=sub(r,v,p)*pow(mm,p-2,p)%p;
    *x+=m*BigInt::from(t);
    assert_eq!(x.mod_floor(&q),BigInt::from(r));
}
fn norm(a:&BigInt,b:&BigInt)->BigInt {a*a-a*b+2*b*b}


fn parse(s:&str,n:usize)->Mat {
    let rows:Mat=s.lines().map(|line|line.split_whitespace().map(|cell|{
        let (a,b)=cell.split_once(',').expect("missing comma");
        (a.parse().expect("bad first coefficient"),b.parse().expect("bad second coefficient"))
    }).collect()).collect();
    assert_eq!(rows.len(),n);
    assert!(rows.iter().all(|row|row.len()==n));
    rows
}
fn hermitian(m:&Mat) {
    let n=m.len();assert!(n>0&&n<=N&&m.iter().all(|r|r.len()==n));
    for i in 0..n {for j in 0..n {
        let (a,b)=&m[i][j];let (c,d)=&m[j][i];
        assert_eq!(a,&(c-d));assert_eq!(b,&(-d));
        assert!(a.magnitude().bits()<=400&&b.magnitude().bits()<=400);
    }}
}
fn parity(m:&Mat) {
    let lines:Vec<_>=CRT.lines().collect();
    assert_eq!(lines.len(),394);
    assert_eq!(lines[0],"H(alpha=0)");assert_eq!(lines[131],"H(alpha=1)");
    for i in 0..N {
        let l=lines[i+1].as_bytes();let r=lines[i+132].as_bytes();
        assert_eq!(l.len(),N);assert_eq!(r.len(),N);
        for j in 0..N {
            let (a,b)=&m[i][j];
            assert_eq!(a.mod_floor(&2.into()).to_u8().unwrap()+b'0',l[j]);
            assert_eq!((a+b).mod_floor(&2.into()).to_u8().unwrap()+b'0',r[j]);
        }
    }
}
fn certify(m:&Mat,verbose:bool)->BigInt {
    hermitian(m);
    // No positivity premise: row-norm Hadamard and det H = conjugate(det H)
    // imply integer det with det^2 <= product of row squared norms.
    let mut bound=BigInt::one();
    for row in m {
        let s:BigInt=row.iter().map(|(a,b)|norm(a,b)).sum();
        if s.is_zero(){return BigInt::zero()}
        bound*=s;
    }
    let mut modulus=BigInt::one();let mut a=BigInt::zero();
    let mut p=2_147_483_647u64;let mut residues=Vec::new();
    if verbose {println!("bound_bits={}",bound.magnitude().bits());}
    while &modulus*&modulus<=&bound*4 {
        while !(prime(p)&&pow(p-7,(p-1)/2,p)==p-1) {p-=2;assert!(p>1_000_000_000);}
        assert!(residues.len()<2048,"prime-count censor");
        let (ra,rb)=det_mod(m,p);assert_eq!(rb,0,"non-real residue");
        crt_step(&mut a,&modulus,ra,p);modulus*=p;
        residues.push((p,ra));
        if verbose {println!("residue {} p={p} a={ra} modulus_bits={}",residues.len(),modulus.magnitude().bits());}
        p-=2;
    }
    assert!(&modulus*&modulus>&bound*4);
    if &a+&a>modulus {a-=&modulus;}
    for (p,r) in &residues {assert_eq!(a.mod_floor(&BigInt::from(*p)),BigInt::from(*r));}
    assert!(&a*&a<=bound);
    if verbose {println!("hadamard_norm_bound={bound}\ncrt_modulus={modulus}\ndet={a}\ncertified_primes={}",residues.len());}
    a
}
#[test]
fn matched_hermitian_controls() {
    for (s,n,d) in [("1,0 0,0\n0,0 1,0",2,1),("0,0 1,0\n1,0 0,0",2,-1),("1,0 1,0\n1,0 1,0",2,0),("7,0 2,4\n-2,-4 5,0",2,7),("0,0 0,0\n0,0 1,0",2,0)] {
        assert_eq!(certify(&parse(s,n),false),BigInt::from(d));
    }
    let x=BigInt::from(10u32).pow(118);
    let m=vec![vec![(x.clone(),0.into()),(0.into(),0.into())],vec![(0.into(),0.into()),(-&x,0.into())]];
    assert_eq!(certify(&m,false),-&x*&x);
    let wrong=parse("7,0 2,4\n2,-4 5,0",2);
    assert!(std::panic::catch_unwind(||certify(&wrong,false)).is_err());
}
#[test]
fn exact_target_h_determinant() {
    let path=std::env::var("JACOBIAN_H_MATRIX").expect("verified matrix path");
    let bytes=std::fs::read(path).expect("read H");
    assert_eq!(bytes.len(),4_052_012);
    let h=parse(std::str::from_utf8(&bytes).unwrap(),N);
    hermitian(&h);parity(&h);
    assert_eq!(certify(&h,true),BigInt::parse_bytes(b"38531015900842053623",10).unwrap());
}
