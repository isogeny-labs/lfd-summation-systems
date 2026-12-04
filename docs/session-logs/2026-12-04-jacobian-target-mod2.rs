// Deterministic exact binary matrix checker. Prepared, not yet compiled/run.
// Input: explicit_ppav.json, git blob 8b81c7415eafe7dc98d05ba4b84bd616a13b5333.
// rustc +1.85.1 --edition=2021 -C opt-level=2 this_file.rs -o /tmp/jacobian-mod2
// timeout 120 /tmp/jacobian-mod2 experiments/ecc2k130-weil-factor/explicit_ppav.json
use std::{env, fs};
type Mat = Vec<Vec<u8>>;
const N: usize = 130;

// Read the two archived coefficient arrays without narrowing large decimal integers.
// This is a deliberately restricted parser for the pinned JSON numeric-array fields.
fn coeff(s: &str, key: &str) -> Vec<Vec<u8>> {
    let needle = format!("\"{}\"", key);
    let (_, tail) = s.split_once(&needle).expect("missing key");
    let (_, tail) = tail.split_once(':').expect("missing colon");
    let b = tail.trim_start().as_bytes();
    assert_eq!(b[0], b'[');
    let mut depth = 0;
    let mut out = Vec::new();
    let mut row = Vec::new();
    let mut i = 0;
    while i < b.len() {
        match b[i] {
            b'[' => { depth += 1; assert!(depth <= 2); }
            b']' => {
                if depth == 2 { out.push(std::mem::take(&mut row)); }
                depth -= 1;
                if depth == 0 { break; }
            }
            b'-' | b'0'..=b'9' => {
                assert_eq!(depth, 2);
                if b[i] == b'-' { i += 1; }
                assert!(b[i].is_ascii_digit());
                let mut last = 0;
                while i < b.len() && b[i].is_ascii_digit() {
                    last = (b[i] - b'0') & 1; i += 1;
                }
                row.push(last); continue;
            }
            b',' | b' ' | b'\r' | b'\n' | b'\t' => {}
            _ => panic!("unexpected array byte"),
        }
        i += 1;
    }
    assert_eq!(depth, 0);
    assert_eq!(out.len(), 2);
    assert!(out.iter().all(|v| v.len() == N));
    out
}
fn id(n: usize) -> Mat {
    (0..n).map(|i| (0..n).map(|j| u8::from(i == j)).collect()).collect()
}
fn tr(a: &Mat) -> Mat {
    let n = a.len();
    (0..n).map(|i| (0..n).map(|j| a[j][i]).collect()).collect()
}
fn mul(a: &Mat, b: &Mat) -> Mat {
    let n = a.len();
    let mut c = vec![vec![0; n]; n];
    for i in 0..n { for k in 0..n { if a[i][k] != 0 {
        for j in 0..n { c[i][j] ^= b[k][j]; }
    }}}
    c
}
fn inv(a: &Mat) -> Option<Mat> {
    let n = a.len(); let mut b = a.clone(); let mut c = id(n);
    for j in 0..n {
        let k = (j..n).find(|&k| b[k][j] == 1)?;
        b.swap(j,k); c.swap(j,k);
        for i in 0..n { if i != j && b[i][j] == 1 {
            for l in 0..n {
                let x = b[j][l]; let y = c[j][l];
                b[i][l] ^= x; c[i][l] ^= y;
            }
        }}
    }
    assert_eq!(b,id(n)); Some(c)
}
// multiplication by z in F2[z]/(1+...+z^130)
fn shift(v: &[u8]) -> Vec<u8> {
    let last = v[N-1];
    (0..N).map(|i| last ^ if i == 0 {0} else {v[i-1]}).collect()
}
fn ringmat(v: &[u8]) -> Mat {
    let mut a=vec![vec![0;N];N]; let mut col=v.to_vec();
    for j in 0..N {
        for i in 0..N { a[i][j]=col[i]; }
        col=shift(&col);
    }
    a
}
fn cartan(n:usize)->Mat {
    (0..n).map(|i|(0..n).map(|j|u8::from(i.abs_diff(j)==1)).collect()).collect()
}
fn eval(v:&[Vec<u8>], a:u8)->Vec<u8> {
    (0..N).map(|i|v[0][i]^(a&v[1][i])).collect()
}
// Independent cyclic convolution, using the 131-term lift and final Phi reduction.
fn cyclic(a:&[u8],b:&[u8])->Vec<u8> {
    let mut c=vec![0;N+1];
    for i in 0..N { for j in 0..N { c[(i+j)%(N+1)] ^= a[i]&b[j]; }}
    (0..N).map(|i|c[i]^c[N]).collect()
}
fn dump(name:&str,a:&Mat) {
    println!("{}",name);
    for row in a { println!("{}",row.iter().map(|x| if *x==0 {'0'} else {'1'}).collect::<String>()); }
}
fn main() {
    assert_eq!(inv(&id(2)),Some(id(2)));
    assert_eq!(inv(&cartan(2)),Some(cartan(2)));
    assert!(inv(&vec![vec![1,0],vec![0,0]]).is_none());
    assert!(inv(&cartan(3)).is_none());
    let args:Vec<_>=env::args().collect(); assert_eq!(args.len(),2);
    let s=fs::read_to_string(&args[1]).expect("read pinned input");
    let u=coeff(&s,"unit_coefficients_1_alpha_over_zeta");
    let m=coeff(&s,"m_numerator_coefficients_1_alpha_over_zeta");
    let mut z=vec![0;N]; z[1]=1;
    let zi=vec![1;N]; // z^130 = 1+...+z^129
    let den:Vec<_>=(0..N).map(|i|z[i]^zi[i]).collect();
    let g=cartan(N); assert!(inv(&g).is_some());
    let mut hs=Vec::new();
    for a in 0..=1 {
        let ua=eval(&u,a); let ma=eval(&m,a);
        // The pinned denominator 131 reduces to one.
        assert_eq!(cyclic(&den,&ma),if a==0 {zi.clone()} else {z.clone()});
        let r=cyclic(&ua,&ma);
        let mm=mul(&ringmat(&ua),&ringmat(&ma));
        assert_eq!(mm,ringmat(&r));
        let h=mul(&g,&mm);
        assert!(inv(&h).is_some());
        hs.push(h);
    }
    assert_eq!(hs[1],tr(&hs[0]));
    let c=inv(&hs[1]).expect("CRT inverse");
    assert_eq!(mul(&tr(&c),&hs[0]),id(N));
    assert_eq!(mul(&hs[1],&c),id(N));
    assert_eq!(mul(&c,&hs[1]),id(N));
    // Matched mutation: clearing an entire column of C breaks the identity.
    let mut bad=c.clone(); for row in &mut bad { row[0]=0; }
    assert_ne!(mul(&hs[1],&bad),id(N));
    dump("H(alpha=0)",&hs[0]); dump("H(alpha=1)",&hs[1]); dump("C=H(alpha=1)^-1",&c);
    println!("PASS: exact CRT congruence and matched controls");
}
