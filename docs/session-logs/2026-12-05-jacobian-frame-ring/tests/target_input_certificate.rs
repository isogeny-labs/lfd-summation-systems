//! Independent determinant certificate for archived lifts; no frame execution.
use num_bigint::BigInt;
use num_integer::Integer;
use num_traits::{One, ToPrimitive, Zero};

type Z = (i64,i64);
type F = (u64,u64);
type Mat = Vec<Vec<Z>>;
const N: usize = 130;
const CRT: &str = include_str!("../../2026-12-04-jacobian-target-crt-matrices.txt");
const PLU: &str = include_str!("../../2026-12-04-jacobian-target-plu-factors.txt");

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
    let mut a:Vec<Vec<F>>=m.iter().map(|row|row.iter().map(|&(a,b)|
        (a.rem_euclid(p as i64) as u64,b.rem_euclid(p as i64) as u64)).collect()).collect();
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

// Exact via Hadamard + CRT: P is a bound on N(det).
// In the complex embedding |b| <= 2/sqrt(7)*sqrt(P) and
// |a| <= sqrt(P)+|b|/2 < 2*sqrt(P). M^2 > 16P is sufficient.
fn certify(m:&Mat,verbose:bool)->(BigInt,BigInt) {
    let n=m.len();assert!(n>0&&n<=N&&m.iter().all(|r|r.len()==n));
    let mut bound=BigInt::one();
    for row in m {
        let mut s=BigInt::zero();
        for &(a,b) in row {
            assert!(a.unsigned_abs()<=476&&b.unsigned_abs()<=476);
            s+=norm(&BigInt::from(a),&BigInt::from(b));
        }
        if s.is_zero(){return (0.into(),0.into())}
        bound*=s;
    }
    let mut modulus=BigInt::one();
    let(mut a,mut b)=(BigInt::zero(),BigInt::zero());
    let mut p=2_147_483_647u64;
    let mut count=0usize;
    let mut residues=Vec::new();
    // All products in the field routines fit u64 since p < 2^31.
    while &modulus*&modulus<=&bound*16 {
        while !(prime(p)&&pow(p-7,(p-1)/2,p)==p-1) {p-=2;assert!(p>1_000_000_000);}
        let (ra,rb)=det_mod(m,p);
        crt_step(&mut a,&modulus,ra,p);crt_step(&mut b,&modulus,rb,p);
        modulus*=p;
        count+=1;assert!(count<=256);
        residues.push((p,ra,rb));
        if verbose {println!("residue {count} p={p} a={ra} b={rb}");}
        p-=2;
    }
    assert!(&modulus*&modulus>&bound*16);
    if &a+&a>modulus {a-=&modulus;}
    if &b+&b>modulus {b-=&modulus;}
    for (p,ra,rb) in residues {
        assert_eq!(a.mod_floor(&BigInt::from(p)),BigInt::from(ra));
        assert_eq!(b.mod_floor(&BigInt::from(p)),BigInt::from(rb));
    }
    assert!(norm(&a,&b)<=bound);
    if verbose {
        println!("hadamard_norm_bound={bound}");
        println!("crt_modulus={modulus}");
        println!("det_a={a} det_b={b} norm={}",norm(&a,&b));
    }
    (a,b)
}
fn binary(lines:&[&str])->Vec<Vec<u8>> {
    assert_eq!(lines.len(),N);
    lines.iter().map(|s|{
        assert_eq!(s.len(),N);
        s.bytes().map(|b|{assert!(b==b'0'||b==b'1');b-b'0'}).collect()
    }).collect()
}
fn inputs()->(Mat,Mat) {
    let l:Vec<_>=CRT.lines().collect();
    assert_eq!(l.len(),394);assert_eq!(l[0],"H(alpha=0)");
    assert_eq!(l[131],"H(alpha=1)");assert_eq!(l[262],"C=H(alpha=1)^-1");
    let h0=binary(&l[1..131]);let h1=binary(&l[132..262]);let c=binary(&l[263..393]);
    for i in 0..N {for j in 0..N {
        assert_eq!(h0[i][j],h1[j][i]);
        let hc=(0..N).fold(0u8,|v,k|v^(h1[i][k]&c[k][j]));
        assert_eq!(hc,u8::from(i==j));
    }}
    let direct=(0..N).map(|i|(0..N).map(|j|{
        let delta=(if i==j {1i64}else{0});(-delta,i64::from(c[i][j])-delta)
    }).collect()).collect::<Mat>();
    let l:Vec<_>=PLU.lines().collect();
    assert_eq!(l.len(),399);assert_eq!(l[266],"U pairs (a,b)");
    let u=l[267..397].iter().map(|line|{
        let row=line.split_whitespace().map(|s|{
            let (a,b)=s.split_once(',').unwrap();
            (a.parse::<i64>().unwrap(),b.parse::<i64>().unwrap())
        }).collect::<Vec<_>>();
        assert_eq!(row.len(),N);row
    }).collect::<Mat>();
    for b in [&direct,&u] {for i in 0..N {for j in 0..N {
        let (a,t)=b[i][j];
        assert!(a.unsigned_abs()+2*t.unsigned_abs()<=476);
        assert_eq!(a.rem_euclid(2),(if i==j {1i64}else{0}));
        assert_eq!((a+t).rem_euclid(2),i64::from(c[i][j]));
    }}}
    (direct,u)
}
#[test]
fn matched_determinant_controls() {
    let z=(0,0);let one=(1,0);let alpha=(0,1);let beta=(-1,-1);
    assert_eq!(certify(&vec![vec![one,z],vec![z,one]],false),(1.into(),0.into()));
    assert_eq!(certify(&vec![vec![z,one],vec![one,z]],false),((-1).into(),0.into()));
    assert_eq!(certify(&vec![vec![one,one],vec![one,one]],false),(0.into(),0.into()));
    assert_eq!(certify(&vec![vec![beta,alpha],vec![alpha,beta]],false),(1.into(),2.into()));
    // Multiple CRT primes and negative reconstruction: det of diagonal (-476)^5.
    let m=(0..5).map(|i|(0..5).map(|j|if i==j {(-476,0)}else{z}).collect()).collect();
    assert_eq!(certify(&m,false),(BigInt::from(-476).pow(5),0.into()));
    // Norm-seven content fixture has full Hermitian determinant 7.
    let m=vec![vec![(7,0),(2,4)],[(-2,-4),(5,0)].to_vec()];
    assert_eq!(certify(&m,false),(7.into(),0.into()));
}
#[test]
fn direct_target_determinant() {
    let (direct,_)=inputs();
    let (a,b)=certify(&direct,true);
    assert!(!norm(&a,&b).is_zero());
    assert_eq!(norm(&a,&b).mod_floor(&BigInt::from(2)),BigInt::one());
}
#[test]
fn plu_target_determinant() {
    let (_,u)=inputs();
    assert_eq!(certify(&u,true),(1.into(),0.into()));
}
