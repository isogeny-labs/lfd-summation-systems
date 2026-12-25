// Deterministic partial-factor Pocklington proof, no external crates or randomness.
// Frozen source: cryptanalysis@268aca02e2194730871194c7845f32643d0e6c05
// experiments/ecc2k130-isogeny-class/sweeps/pairing-transfer/embedding_degrees.json.
const P: u128 = 19678316408850118605767852657510239;
const FACTORS: [u128;8] = [2,3,11,13,131,373,10663,56104109];
const COFACTOR: u128 = 784596642205391;
fn prime_small(n:u128)->bool {
    if n<2 {return false}
    if n%2==0 {return n==2}
    let mut d=3;
    while d<=n/d {if n%d==0{return false} d+=2;}
    true
}
fn gcd(mut a:u128,mut b:u128)->u128 {
    while b!=0 {(a,b)=(b,a%b);}
    a
}
fn add(a:u128,b:u128,n:u128)->u128 {
    assert!(a<n && b<n);
    if a>=n-b {a-(n-b)} else {a+b}
}
fn mul(mut a:u128,mut b:u128,n:u128)->u128 {
    a%=n; let mut c=0;
    while b!=0 {if b&1==1 {c=add(c,a,n)}; b>>=1; if b!=0 {a=add(a,a,n)}}
    c
}
fn pow(mut a:u128,mut e:u128,n:u128)->u128 {
    a%=n; let mut z=1%n;
    while e!=0 {if e&1==1 {z=mul(z,a,n)}; e>>=1; if e!=0 {a=mul(a,a,n)}}
    z
}
fn certify(n:u128,qs:&[u128],verbose:bool)->bool {
    if n<3 || n%2==0 {return false}
    let mut f=1u128;
    for (i,&q) in qs.iter().enumerate() {
        if q>56104109 || !prime_small(q) || qs[..i].contains(&q) {return false}
        f=match f.checked_mul(q){Some(x)=>x,None=>return false};
    }
    if (n-1)%f!=0 || f<=n/f {return false}
    if verbose {println!("n={n} F={f} cofactor={} F>n/F={}",(n-1)/f,n/f);}
    for &q in qs {
        let witness=(2..=128u128).find(|&a|{
            if pow(a,n-1,n)!=1 {return false}
            let x=pow(a,(n-1)/q,n);
            gcd(if x==0 {n-1} else {x-1},n)==1
        });
        match witness {
            Some(a)=>if verbose {println!("q={q} witness={a} residue={}",pow(a,(n-1)/q,n));},
            None=>return false
        }
    }
    true
}
fn main(){
    let f=FACTORS.iter().product::<u128>();
    assert_eq!(f.checked_mul(COFACTOR),Some(P-1));
    assert!(certify(P,&FACTORS,true));
    assert!(certify(101,&[2,5],false)==false); // F=10 <= sqrt(101)
    assert!(certify(101,&[2,5,5],false)==false); // duplicate factor rejected
    assert!(certify(101,&[4,5],false)==false); // composite factor rejected
    assert!(certify(97,&[2,3],false)==false); // insufficient factor size
    assert!(certify(31,&[2,3,5],false)); // prime positive control
    for (n,qs) in [(341u128,&[5u128,17][..]),(561,&[2,5,7][..]),(2047,&[2,3,11,31][..])] {
        assert!(!certify(n,qs,false),"composite accepted {n}");
    }
    assert!(!certify(P,&FACTORS[..7],false)); // omitted decisive factor
    assert!(!certify(P-2,&FACTORS,false)); // changed target
    assert_eq!(mul(P-1,P-1,P),1);
    assert_eq!(pow(P-1,2,P),1);
    println!("PASS partial Pocklington proof and matched controls; no candidate curve evaluated");
}
