// LFD-ECC2K130-JACOBIAN: deterministic control-only qualification.
// Rust 1.85.1, std only. No target tuple, random inputs or timings.
// rustc +1.85.1 --edition=2021 --test <this-file> -o /tmp/jacobian-frob-check
// /tmp/jacobian-frob-check --test-threads=1
type Poly = Vec<usize>; // sorted, distinct exponents with coefficient 1
type Matrix = Vec<Vec<u8>>;
type Vector = Vec<u8>;

fn xor_product(a: &[usize], b: &[usize], c: &[usize], d: &[usize]) -> Poly {
    let mut support = std::collections::BTreeSet::new();
    for (u,v) in [(a,b),(c,d)] {
        for &i in u { for &j in v {
            if !support.insert(i+j) { support.remove(&(i+j)); }
        }}
    }
    support.into_iter().collect()
}
fn valid(p: &[usize], bound: usize) -> bool {
    p.windows(2).all(|w| w[0]<w[1]) && p.iter().all(|&e| e<=bound)
}
fn coeff(p: &[usize], e: isize) -> u8 {
    (e>=0 && p.binary_search(&(e as usize)).is_ok()) as u8
}
// Input blocks are B,V,D,E, from x^2=B*x+V*z and z^2=D*x+E*z.
// Algebraic gate checks necessary degree and determinant conditions only;
// geometric maximality, infinity basis and actual field are external obligations.
fn matrix(n: usize, m: usize, b: &[usize], v: &[usize], d: &[usize],
          e: &[usize], p: &[usize]) -> Option<Matrix> {
    if n<2 || m<n || m>132 || 2*n<m { return None; }
    if !valid(b,n) || !valid(v,2*n-m) || !valid(d,2*m-n)
        || !valid(e,m) || !valid(p,n+m-1)
        || p.last()!=Some(&(n+m-1))
        || xor_product(b,e,v,d).as_slice()!=p { return None; }
    let dims=[n-1,m-1]; let offsets=[0,n-1];
    let blocks=[[b,d],[v,e]];
    let mut f=vec![vec![0;n+m-2];n+m-2];
    for row in 0..2 { for col in 0..2 {
        for j in 1..=dims[row] { for i in 1..=dims[col] {
            f[offsets[row]+j-1][offsets[col]+i-1] =
                coeff(blocks[row][col],2*i as isize-j as isize);
        }}
    }}
    Some(f)
}
// Separate monomial-push implementation: reduce t^(a-2i) modulo
// the two Cech chart lattices, rather than gather coefficients by row.
fn push_matrix(n: usize,m: usize,b:&[usize],v:&[usize],
               d:&[usize],e:&[usize]) -> Matrix {
    let dims=[n-1,m-1]; let offsets=[0,n-1];
    let mut f=vec![vec![0;n+m-2];n+m-2];
    for (input,output,poly) in [(0,0,b),(0,1,v),(1,0,d),(1,1,e)] {
        for i in 1..=dims[input] { for &a in poly {
            if 2*i>a {
                let j=2*i-a;
                if j<=dims[output] {f[offsets[output]+j-1][offsets[input]+i-1]^=1;}
            }
        }}
    }
    f
}
fn unit(g:usize,i:usize)->Vector {
    let mut v=vec![0;g]; v[i]=1; v
}
fn apply(f:&Matrix,v:&[u8])->Vector {
    assert_eq!(f.len(),v.len());
    f.iter().map(|r| {
        assert_eq!(r.len(),v.len());
        r.iter().zip(v).fold(0,|s,(&a,&b)|s^(a&b))
    }).collect()
}
fn rank(mut f:Matrix)->usize {
    let mut r=0;
    for c in 0..f.len() {
        if let Some(p)=(r..f.len()).find(|&i| f[i][c]!=0) {
            f.swap(r,p);
            let pivot=f[r].clone();
            for i in r+1..f.len() {
                if f[i][c]!=0 {
                    for j in c..f.len(){ f[i][j]^=pivot[j]; }
                }
            }
            r+=1;
        }
    }
    r
}
fn orbit_sum(f:&Matrix,v:&[u8])->Vector {
    assert!(v.iter().any(|&x|x!=0));
    let mut w=v.to_vec();let mut s=w.clone();
    for _ in 0..f.len(){
        w=apply(f,&w);
        for (a,b) in s.iter_mut().zip(&w){*a^=*b;}
    }
    s
}
fn target(f:&Matrix)->bool {
    // Phi_131 irreducibility is independently asserted below; this
    // predicate is only a mod-2 characteristic-polynomial test.
    f.len()==130 && orbit_sum(f,&unit(130,0)).iter().all(|&x|x==0)
}
fn companion(g:usize)->Matrix {
    let mut f=vec![vec![0;g];g];
    for i in 0..g-1 {f[i+1][i]=1;}
    for row in &mut f {row[g-1]=1;}
    f
}
fn control(u:&[usize])->Matrix {
    let p=[0,2,5];
    let f=matrix(2,4,&[],&[0],&p,u,&p).unwrap();
    assert_eq!(f,push_matrix(2,4,&[],&[0],&p,u));
    f
}
#[test]
fn frozen_square_and_nonsquare() {
    let f=control(&[4]);
    assert_eq!(rank(f.clone()),2);
    for i in 0..4 {
        assert_eq!(apply(&f,&apply(&f,&apply(&f,&unit(4,i)))),vec![0;4]);
    }
    let g=control(&[1,4]);
    assert_eq!(rank(g.clone()),4);
    assert_eq!(apply(&g,&unit(4,0)),unit(4,2));
    assert_eq!(apply(&g,&unit(4,1)),unit(4,1));
    assert_eq!(apply(&g,&unit(4,2)),unit(4,3));
    assert_eq!(apply(&g,&unit(4,3)),vec![1,0,1,0]);
}
#[test]
fn nonzero_chart_correction_and_negative_gates() {
    let p=[0,2,5];
    let old=control(&[1,4]);
    // z'=z+t^2*x, allowed because deg(t^2)=m-n.
    let f=matrix(2,4,&[2],&[0],&[0,2,3,5],&[1],&p).unwrap();
    assert_eq!(f,push_matrix(2,4,&[2],&[0],&[0,2,3,5],&[1]));
    // old coordinates of new basis: Z3'=Z3+X1, others fixed.
    let change=|mut a:Vector| {let z=a[3];a[0]^=z;a};
    for i in 0..4 {
        let v=unit(4,i);
        assert_eq!(change(apply(&f,&v)),apply(&old,&change(v)));
    }
    assert!(matrix(2,4,&[2],&[0],&[0,2,5],&[1],&p).is_none()); // wrong determinant
    assert!(matrix(2,4,&[3],&[0],&[0,2,4,5],&[1],&p).is_none()); // correct determinant, bad bound
}
#[test]
fn exact_cyclotomic_controls() {
    let mut a=1;
    for i in 1..=130 {
        a=a*2%131;
        assert_eq!(a==1,i==130);
    }
    let f=companion(130);
    assert!(target(&f));
    assert_eq!(rank(f.clone()),130);
    let mut identity=vec![vec![0;130];130];
    let mut blocks=identity.clone();
    for i in 0..130 {identity[i][i]=1;}
    for i in (0..130).step_by(2) {
        blocks[i+1][i]=1;blocks[i][i+1]=1;blocks[i+1][i+1]=1;
    }
    assert!(!target(&identity));
    assert_eq!(rank(blocks.clone()),130);
    assert!(!target(&blocks)); // invertible and fixed-point-free, but reducible
    assert!(!target(&vec![vec![0;130];130]));
    assert!(orbit_sum(&companion(4),&unit(4,0)).iter().all(|&x|x==0));
}
