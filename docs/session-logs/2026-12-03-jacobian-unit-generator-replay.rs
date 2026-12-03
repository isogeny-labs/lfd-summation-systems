// Independent exact replay of the fixed genus-130 ppav unit and lattice.
// Rust 1.85.1, no dependencies, no random inputs. Input is the pinned
// explicit_ppav.json (verify Git blob in the runner before invocation).
use std::fs;
const N: usize = 917;
const L: usize = 32;
type Wide = [u64; L];
const ZERO: Wide = [0; L];

fn add(a: Wide, b: Wide) -> Wide {
    let mut out = ZERO;
    let mut carry = 0u128;
    for i in 0..L {
        let t = a[i] as u128 + b[i] as u128 + carry;
        out[i] = t as u64;
        carry = t >> 64;
    }
    out
}
fn neg(a: Wide) -> Wide {
    let mut b = a.map(|v| !v);
    let mut carry = 1u64;
    for x in &mut b {
        let (v, c) = x.overflowing_add(carry);
        *x = v;
        carry = u64::from(c);
    }
    b
}
fn sub(a: Wide, b: Wide) -> Wide { add(a, neg(b)) }
fn decimal(s: &str) -> Wide {
    let (negative, digits) = match s.strip_prefix('-') {
        Some(d) => (true, d),
        None => (false, s),
    };
    // The frozen archive has at most 388-bit unit coefficients.
    assert!(!digits.is_empty() && digits.len() <= 120);
    let mut a = ZERO;
    for d in digits.bytes() {
        assert!(d.is_ascii_digit());
        let mut carry = (d-b'0') as u128;
        for v in &mut a {
            let t = (*v as u128)*10 + carry;
            *v = t as u64;
            carry = t >> 64;
        }
        assert_eq!(carry, 0);
    }
    if negative { neg(a) } else { a }
}
// Minimal bracketed integer extraction for the exact, separately pinned input.
// No floating point JSON parsing; nested arrays flatten in row order.
fn integers<'a>(s: &'a str, key: &str) -> Vec<&'a str> {
    let marker = format!("\"{key}\"");
    let mut it = s.match_indices(&marker);
    let (i, _) = it.next().expect("missing key");
    assert!(it.next().is_none(), "duplicate key");
    let tail = &s[i+marker.len()..];
    let start = tail.find('[').expect("array");
    let mut depth = 0i32;
    let mut end = None;
    for (j, ch) in tail[start..].char_indices() {
        match ch {
            '[' => depth += 1,
            ']' => { depth -= 1; if depth == 0 { end = Some(start+j+1); break; } },
            _ => {}
        }
    }
    tail[start..end.expect("closing bracket")]
        .split(|c: char| c == '[' || c == ']' || c == ',' || c.is_whitespace())
        .filter(|v| !v.is_empty()).collect()
}
fn gcd(mut a: usize, mut b: usize) -> usize {
    while b != 0 { let r = a%b; a=b; b=r; }
    a
}
// Multiply in Z[C_917] by sum_{j=0}^{a-1} T^((a-1-2j)h).
// Use one cyclic sliding window, not cyclotomic polynomial division.
// All true coefficients before reduction are nonnegative and their sum
// is <= 257^207 < 2^1863. Every signed reduction accumulator also has
// absolute value <= this sum; 2048-bit two's-complement is therefore exact.
fn multiply_eta(x: &[Wide], a: usize, h: usize) -> Vec<Wide> {
    let d = N-(2*h)%N;
    assert!(d < N && gcd(d,N)==1);
    let shift = ((a-1)*h)%N;
    let mut y = vec![ZERO;N];
    let mut w = ZERO;
    for j in 0..a { w=add(w,x[(N-(j*d)%N)%N]); }
    let mut k=0usize;
    for _ in 0..N {
        y[(k+shift)%N] = w;
        let next=(k+d)%N;
        w=add(sub(w,x[(k+N-((a-1)*d)%N)%N]),x[next]);
        k=next;
    }
    assert_eq!(k,0);
    let mut initial=ZERO;
    for j in 0..a { initial=add(initial,x[(N-(j*d)%N)%N]); }
    assert_eq!(w,initial);
    y
}
fn signature(a: &[usize], h: &[usize], i: usize) -> bool {
    let b=(i..N).step_by(131).find(|v| v%7==1).unwrap();
    let mut bit=false;
    for &k in a {
        for &j in h {
            bit ^= (k*b*j)%N>N/2;
            bit ^= (b*j)%N>N/2;
        }
    }
    bit
}
fn expected_sign(i: usize) -> bool {
    (26..=65).contains(&i) || (91..=130).contains(&i)
}
fn unit(s: &str) {
    let chosen: Vec<usize>=integers(s,"chosen_circular_units").iter().map(|v|v.parse().unwrap()).collect();
    let h: Vec<usize>=integers(s,"norm_subgroup_exponents").iter().map(|v|v.parse().unwrap()).collect();
    assert_eq!(chosen.len(),69);
    assert_eq!(h,[1,394,263]);
    assert!(chosen.windows(2).all(|w|w[0]<w[1]));
    assert!(chosen.iter().all(|&a| a<=257 && gcd(a,N)==1));
    let negatives: Vec<usize>=integers(s,"negative_embeddings_of_m").iter().map(|v|v.parse().unwrap()).collect();
    assert_eq!(negatives,(1..=130).filter(|&i|expected_sign(i)).collect::<Vec<_>>());
    let mut mismatches=0;
    for i in 1..=130 {
        let bit=signature(&chosen,&h,i);
        assert_eq!(bit,expected_sign(i),"signature {i}");
        if !bit != expected_sign(i) { mismatches+=1; }
    }
    assert_eq!(mismatches,130); // multiply unit by -1 control
    let mut x=vec![ZERO;N];
    x[0][0]=1;
    for &a in &chosen { for &j in &h { x=multiply_eta(&x,a,j); } }
    // T = zeta_7^3 zeta_131^75; reduce both prime cyclotomic sums.
    let mut c=vec![vec![ZERO;130];6];
    for (k,&v) in x.iter().enumerate() {
        let r=3*k%7;
        let j=75*k%131;
        for (rr,row) in c.iter_mut().enumerate() {
            if r!=6 && r!=rr { continue; }
            for (jj,dst) in row.iter_mut().enumerate() {
                if j!=130 && j!=jj { continue; }
                *dst=if (r==6)^(j==130) { sub(*dst,v) } else { add(*dst,v) };
            }
        }
    }
    assert_eq!(c[1],c[2]);
    assert_eq!(c[1],c[4]);
    assert!(c[3].iter().chain(&c[5]).all(|v|*v==ZERO));
    let archived=integers(s,"unit_coefficients_1_alpha_over_zeta");
    assert_eq!(archived.len(),260);
    for (i,(v,dec)) in c[0].iter().chain(&c[1]).zip(archived).enumerate() {
        let expected=decimal(dec);
        assert_eq!(*v,expected,"unit coefficient {i}");
        let mut one=ZERO; one[0]=1;
        assert_ne!(*v,add(expected,one)); // matched coefficient mutation
    }
    println!("unit_coefficients=260 signatures=130 wrong_signs=130 coefficient_mutations=260");
}
type Pair=Vec<u128>;
fn addp(a:u128,b:u128,p:u128)->u128 {(a+b)%p}
fn subp(a:u128,b:u128,p:u128)->u128 {(a+p-b)%p}
fn mulp(a:u128,b:u128,p:u128)->u128 {a*b%p}
fn shift(a:&[u128], j:usize,p:u128)->Pair {
    let mut t=vec![0u128;131];
    for (i,&x) in a.iter().enumerate(){t[(i+j)%131]=x;}
    (0..130).map(|i|subp(t[i],t[130],p)).collect()
}
fn scale(a:&[u128],s:u128,p:u128)->Pair {a.iter().map(|&x|mulp(x,s,p)).collect()}
fn alpha(v:&[u128],p:u128)->Pair {
    let (c,d)=v.split_at(130);
    d.iter().map(|&x|subp(0,mulp(2,x,p),p))
        .chain(c.iter().zip(d).map(|(&x,&y)|subp(x,y,p))).collect()
}
fn f(v:&[u128],p:u128)->Pair {
    let a=alpha(v,p);
    shift(&a[..130],1,p).into_iter().chain(shift(&a[130..],1,p)).collect()
}
fn vop(v:&[u128],p:u128)->Pair {
    let a=alpha(v,p);
    let b:Pair=v.iter().zip(a).map(|(&x,y)|subp(0,addp(x,y,p),p)).collect();
    shift(&b[..130],130,p).into_iter().chain(shift(&b[130..],130,p)).collect()
}
fn conjugate(v:&[u128],p:u128)->Pair {
    let (c,d)=v.split_at(130);
    let mut a=vec![0u128;131];
    let mut b=vec![0u128;131];
    for i in 0..130 {
        let j=(131-i)%131;
        a[j]=subp(c[i],d[i],p);
        b[j]=subp(0,d[i],p);
    }
    (0..130).map(|i|subp(a[i],a[130],p))
        .chain((0..130).map(|i|subp(b[i],b[130],p))).collect()
}
fn generator(s:&str) {
    let archived:Pair=integers(s,"generator_numerator").iter().map(|v|v.parse().unwrap()).collect();
    assert_eq!(archived.len(),260);
    assert_eq!(archived[0],1);
    let ell=146505763881528721u128;
    let degree=263*ell;
    assert_eq!(degree,38531015900842053623);
    assert!(archived.iter().all(|&x|x<degree));
    let scalar=20232771320537962750u128;
    for (p,root) in [(263u128,110u128),(ell,14975904886999252u128)] {
        assert_eq!(scalar%p,root);
        assert_eq!(mulp(root,root,p),2);
        let a:Pair=archived.iter().map(|x|x%p).collect();
        let expected=scale(&a,root,p);
        assert_eq!(f(&a,p),expected);
        assert_eq!(vop(&a,p),expected);
        assert_ne!(f(&a,p),scale(&a,p-root,p)); // wrong Frobenius sign
        let mut wrong=a.clone(); wrong[0]=addp(wrong[0],1,p);
        assert_ne!(f(&wrong,p),scale(&wrong,root,p)); // off-kernel
        if p==263 {
            assert_eq!(alpha(&a,p),scale(&a,139,p));
            assert_ne!(alpha(&a,p),scale(&a,123,p));
        } else {
            assert_eq!(conjugate(&a,p),a); // scalar line in inert residue factor
            let wrong=alpha(&a,p);
            assert_ne!(conjugate(&wrong,p),wrong);
        }
        println!("prime={p} F_and_V_entries=520 local_line_check=passed controls=3");
    }
}
fn main() {
    let path=std::env::args().nth(1).expect("explicit_ppav.json path");
    let s=fs::read_to_string(path).expect("pinned archive");
    unit(&s);
    generator(&s);
    println!("PASS: exact unit and local generator replay; no Jacobian verdict");
}
