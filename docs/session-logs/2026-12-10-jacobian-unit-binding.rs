// Independent denominator-cleared binding, deterministic, no target dispatch.
// rustc +1.85.1 --edition=2021 -O <this file> -o /tmp/jac-unit-bind
// timeout 120s /tmp/jac-unit-bind experiments/ecc2k130-weil-factor/explicit_ppav.json
// Residues modulo 2^640; proof of sufficient absolute bound in companion report.
use std::fs;
const N:usize=917;
type Z=[u64;10];
type V=Vec<Z>;
fn add(a:&mut Z,b:&Z){let mut c=0u128;for i in 0..10{let t=a[i] as u128+b[i] as u128+c;a[i]=t as u64;c=t>>64;}}
fn neg(a:Z)->Z{let mut b=a.map(|v|!v);let mut one=[0;10];one[0]=1;add(&mut b,&one);b}
fn sub(a:&mut Z,b:&Z){add(a,&neg(*b));}
fn dec(s:&str)->Z{let negative=s.starts_with('-');let s=s.strip_prefix('-').unwrap_or(s);assert!(!s.is_empty()&&s.len()<=120&&s.bytes().all(|b|b.is_ascii_digit()));let mut a=[0u64;10];for d in s.bytes(){let mut c=(d-b'0') as u128;for v in &mut a{let t=*v as u128*10+c;*v=t as u64;c=t>>64;}assert_eq!(c,0);}if negative{neg(a)}else{a}}
fn ints<'a>(s:&'a str,key:&str)->Vec<&'a str>{let k=format!("\"{key}\"");let start=s.find(&k).unwrap()+k.len();let s=&s[start..];let i=s.find('[').unwrap();let mut depth=0;let mut end=0;for (j,c) in s[i..].char_indices(){if c=='['{depth+=1;}if c==']'{depth-=1;if depth==0{end=i+j+1;break;}}}assert!(end>i);s[i..end].split(|c:char|c=='['||c==']'||c==','||c.is_whitespace()).filter(|x|!x.is_empty()).collect()}
fn one()->V{let mut v=vec![[0;10];N];v[0][0]=1;v}
fn binomial(v:&V,k:usize)->V{let mut w=vec![[0;10];N];for j in 0..N{add(&mut w[(j+k)%N],&v[j]);sub(&mut w[(j+N-k)%N],&v[j]);}w}
fn index(r:usize,j:usize)->usize{(0..N).find(|&k|3*k%7==r&&75*k%131==j).unwrap()}
fn reduce(v:&V)->V{let mut w=vec![[0;10];780];for (k,a) in v.iter().enumerate(){let r=3*k%7;let j=75*k%131;
for rr in 0..6{if r!=6&&r!=rr{continue;}for jj in 0..130{if j!=130&&j!=jj{continue;}if (r==6)^(j==130){sub(&mut w[rr*130+jj],a);}else{add(&mut w[rr*130+jj],a);}}}}w}
fn crt(r:usize,i:usize)->usize{(i..N).step_by(131).find(|x|x%7==r).unwrap()}
fn gcd(mut a:usize,mut b:usize)->usize{while b!=0{(a,b)=(b,a%b);}a}
fn product_check(u:&V,chosen:&[usize],hs:&[usize])->bool{let mut lhs=u.clone();let mut rhs=one();for &a in chosen{for &h in hs{lhs=binomial(&lhs,h);rhs=binomial(&rhs,a*h%N);}}reduce(&lhs)==reduce(&rhs)}
fn main(){let s=fs::read_to_string(std::env::args().nth(1).unwrap()).unwrap();
let chosen:Vec<usize>=ints(&s,"chosen_circular_units").iter().map(|x|x.parse().unwrap()).collect();
let hs:Vec<usize>=ints(&s,"norm_subgroup_exponents").iter().map(|x|x.parse().unwrap()).collect();
assert_eq!(hs,vec![crt(1,1),crt(2,1),crt(4,1)]);assert_eq!(chosen.len(),69);
assert!(chosen.iter().all(|&a|a>0&&a<=458&&gcd(a,N)==1));
assert!(chosen.windows(2).all(|w|w[0]<w[1]));
let mut signs=Vec::new();for i in 1..131{let b=crt(1,i);let mut bit=false;for &a in &chosen{for &h in &hs{bit^=a*b*h%N>458;bit^=b*h%N>458;}}if bit{signs.push(i);}}
let expected:Vec<usize>=(26..=65).chain(91..=130).collect();assert_eq!(signs,expected);
let archived_signs:Vec<usize>=ints(&s,"negative_embeddings_of_m").iter().map(|x|x.parse().unwrap()).collect();assert_eq!(signs,archived_signs);
let c=ints(&s,"unit_coefficients_1_alpha_over_zeta");assert_eq!(c.len(),260);
let mut u=vec![[0;10];N];for j in 0..130{add(&mut u[index(0,j)],&dec(c[j]));for r in [1,2,4]{add(&mut u[index(r,j)],&dec(c[130+j]));}}
assert!(product_check(&u,&chosen,&hs));
let mut bad=u.clone();add(&mut bad[0],&one()[0]);assert!(!product_check(&bad,&chosen,&hs));
assert!(product_check(&one(),&[1],&hs));let mut eta2=vec![[0;10];N];eta2[1][0]=1;eta2[N-1][0]=1;assert!(product_check(&eta2,&[2],&[1]));
let m:Vec<i64>=ints(&s,"m_numerator_coefficients_1_alpha_over_zeta").iter().map(|x|x.parse().unwrap()).collect();assert_eq!(m.len(),260);
for r in 0..130{let j=if r%2==0{r/2}else{(r+131)/2};let t=j as i64-65;assert_eq!(m[r],t);assert_eq!(m[130+r],2*t+if r==0{131}else{0});}
println!("chosen=69 signs=80 unit_coefficients=260 denominator_cleared_identity=true m_coefficients=260 mutation_rejected=true");
}
