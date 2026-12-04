// Source-bound exact Hermitian reconstruction; no external crates.
// Rust 1.85.1; pinned JSON and CRT archive, output directory supplied by caller.
// Balanced base 10^9 with 18 limbs. Intermediate magnitude bound <10^145
// for this input; all carry and scalar arithmetic uses checked i128.
use std::{env,fs,io::{BufWriter,Write},path::Path};
const N:usize=130;
const L:usize=18;
const B:i128=1_000_000_000;
const DEG:i128=38_531_015_900_842_053_623;
#[derive(Clone,Copy,Debug,PartialEq,Eq)]
struct Z([i64;L]);
const ZERO:Z=Z([0;L]);
impl Z {
    fn norm(a:[i128;L])->Self {
        let mut d=[0;L]; let mut carry=0;
        for i in 0..L {
            let x=a[i]+carry;
            carry=(x+B/2).div_euclid(B);
            d[i]=(x-carry*B) as i64;
        }
        assert_eq!(carry,0,"coefficient cap");
        Self(d)
    }
    fn add(self,b:Self)->Self {Self::norm(std::array::from_fn(|i|self.0[i] as i128+b.0[i] as i128))}
    fn scale(self,k:i128)->Self {
        assert!(k.abs()<=DEG);
        Self::norm(std::array::from_fn(|i|self.0[i] as i128*k))
    }
    fn sub(self,b:Self)->Self {self.add(b.scale(-1))}
    fn dec(s:&str)->Self {
        let (neg,d)=s.strip_prefix('-').map_or((false,s),|d|(true,d));
        assert!(!d.is_empty()&&d.len()<=117);
        let mut a=ZERO;
        for c in d.bytes() {
            assert!(c.is_ascii_digit());
            let mut t=[0;L];t[0]=(c-b'0') as i128;
            a=a.scale(10).add(Self::norm(t));
        }
        if neg {a.scale(-1)} else {a}
    }
    fn div(self,k:i128)->Option<Self> {
        assert!(k>0&&k<=DEG);
        let mut q=[0;L];let mut rem=0;
        for i in (0..L).rev(){
            let t=rem*B+self.0[i] as i128;
            q[i]=t/k; rem=t%k;
        }
        if rem!=0{return None}
        let v=Self::norm(q);assert_eq!(v.scale(k),self);Some(v)
    }
    fn positive(self)->bool {self.0.iter().rev().find(|&&x|x!=0).is_some_and(|&x|x>0)}
    fn parity(self)->u8 {self.0[0].rem_euclid(2) as u8}
    fn residue(self,p:i64)->i64 {self.0.iter().rev().fold(0i64,|r,&x|(r*(B as i64%p)+x).rem_euclid(p))}
    fn decimal(self)->String{
        if self==ZERO{return "0".to_string()}
        let neg=!self.positive();
        let a=if neg{self.scale(-1)}else{self};
        let mut d=[0i128;L];let mut carry=0;
        for (i,v) in d.iter_mut().enumerate(){
            let x=a.0[i] as i128+carry;
            *v=x.rem_euclid(B);carry=x.div_euclid(B);
        }
        assert_eq!(carry,0);
        let top=d.iter().rposition(|&x|x!=0).unwrap();
        let mut s=format!("{}{}",if neg{"-"}else{""},d[top]);
        for i in (0..top).rev(){s.push_str(&format!("{:09}",d[i]));}
        s
    }
}
type Pair=[Z;2];
fn add(a:Pair,b:Pair)->Pair{[a[0].add(b[0]),a[1].add(b[1])]}
fn sub(a:Pair,b:Pair)->Pair{[a[0].sub(b[0]),a[1].sub(b[1])]}
fn scale(a:Pair,k:i128)->Pair{[a[0].scale(k),a[1].scale(k)]}
fn conj(a:Pair)->Pair{[a[0].sub(a[1]),a[1].scale(-1)]}
fn mul_small(a:Pair,b:[i128;2])->Pair{
    [a[0].scale(b[0]).sub(a[1].scale(2*b[1])),
     a[0].scale(b[1]).add(a[1].scale(b[0]-b[1]))]
}
fn ints<'a>(s:&'a str,key:&str)->Vec<&'a str>{
    let marker=format!("\"{}\"",key);
    let mut hits=s.match_indices(&marker);
    let (i,_)=hits.next().unwrap();assert!(hits.next().is_none());
    let t=&s[i+marker.len()..];let start=t.find('[').unwrap();let mut depth=0;let mut end=None;
    for (i,c) in t[start..].char_indices(){match c{
        '['=>depth+=1,']'=>{depth-=1;if depth==0{end=Some(start+i+1);break}},_=>{}
    }}
    t[start..end.unwrap()].split(|c:char|c=='['||c==']'||c==','||c.is_whitespace())
        .filter(|v|!v.is_empty()).collect()
}
fn scalar<'a>(s:&'a str,key:&str)->&'a str{
    let marker=format!("\"{}\"",key);
    let mut it=s.match_indices(&marker);
    let (i,_)=it.next().unwrap();assert!(it.next().is_none());
    s[i+marker.len()..].split_once(':').unwrap().1.trim_start().split(|c:char|c==','||c.is_whitespace()||c=='}').next().unwrap()
}
// The pivot is paired with itself, not with the old basis vector.
fn principal_entry(o:Z,mixed:&[Z],i:usize,j:usize)->Z{
    if i==0&&j==0{ZERO}else if j==0{mixed[i]}else if i==0{mixed[j].scale(-1)}else{o}
}
fn controls(){
    // Omega=[[0,7],[-7,0]], v=(1,1), a=7, mixed=(1,-1).
    let one=Z::dec("1");let neg=one.scale(-1);let m=[one,neg];
    assert_ne!(m[0],ZERO);
    assert_eq!(m[0].add(m[1]),ZERO);
    assert_eq!(principal_entry(ZERO,&m,0,0),ZERO);
    assert_eq!(principal_entry(Z::dec("7"),&m,0,1),one);
    assert_eq!(principal_entry(Z::dec("-7"),&m,1,0),neg);
    assert_eq!(principal_entry(ZERO,&m,1,1),ZERO);
    for x in [-1_000_000_001i128,-500_000_000,-499_999_999,-131,-1,0,1,131,499_999_999,500_000_000,1_000_000_001]{
        let z=Z::dec(&x.to_string());
        assert_eq!(z.decimal(),x.to_string());
        assert_eq!(z.scale(DEG).div(DEG),Some(z));
        assert_eq!(z.scale(131).div(131),Some(z));
        assert_eq!(z.div(131).is_some(),x%131==0);
        assert_eq!(z.parity() as i128,x.rem_euclid(2));
    }
    let x=Z::dec("999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999");
    assert_eq!(x.scale(DEG).div(DEG),Some(x));
    let a=[Z::dec("3"),Z::dec("-2")];
    assert_eq!(conj(conj(a)),a);
    assert_eq!(mul_small([ZERO,Z::dec("1")],[0,1]),[Z::dec("-2"),Z::dec("-1")]);
    assert!(Z::dec("132").div(131).is_none());
}
// Independent field determinant over the three inert primes 3,5,13.
// Finite-field checks are not an exact determinant proof.
fn det_mod(h:&[Vec<Pair>],p:i64)->[i64;2]{
    let mul=|a:[i64;2],b:[i64;2]|[
        (a[0]*b[0]-2*a[1]*b[1]).rem_euclid(p),
        (a[0]*b[1]+a[1]*b[0]-a[1]*b[1]).rem_euclid(p)];
    let one=[1,0];let zero=[0,0];
    assert!((0..p).all(|x|(x*x+x+2)%p!=0));
    let mut a:Vec<Vec<[i64;2]>>=h.iter().map(|r|r.iter().map(|x|[x[0].residue(p),x[1].residue(p)]).collect()).collect();
    let n=a.len();let mut d=one;
    for k in 0..n{
        let Some(i)=(k..n).find(|&i|a[i][k]!=zero) else{return zero};
        if i!=k{a.swap(i,k);d=mul(d,[p-1,0]);}
        let pivot=a[k][k];d=mul(d,pivot);
        let inv=(0..p).flat_map(|x|(0..p).map(move|y|[x,y])).find(|&x|mul(x,pivot)==one).unwrap();
        let row=a[k].clone();
        for r in a.iter_mut().skip(k+1){
            let f=mul(r[k],inv);
            for j in k..n{let x=mul(f,row[j]);r[j]=[(r[j][0]-x[0]).rem_euclid(p),(r[j][1]-x[1]).rem_euclid(p)];}
            assert_eq!(r[k],zero);
        }
    }
    d
}
fn omega(h:&[Vec<Pair>],i:usize,j:usize)->Z{
    let [a,b]=h[i%N][j%N];
    match(i/N,j/N){(0,0)=>b,(0,1)=>a.sub(b),(1,0)=>a.scale(-1),(1,1)=>b.scale(2),_=>unreachable!()}
}
fn main(){
    controls();
    let args:Vec<_>=env::args().collect();assert_eq!(args.len(),4);
    let s=fs::read_to_string(&args[1]).unwrap();
    let crt=fs::read_to_string(&args[2]).unwrap();let lines:Vec<_>=crt.lines().collect();
    assert_eq!(lines.len(),394);assert_eq!(lines[0],"H(alpha=0)");assert_eq!(lines[131],"H(alpha=1)");
    assert_eq!(scalar(&s,"m_denominator"),"131");assert_eq!(scalar(&s,"degree").parse::<i128>().unwrap(),DEG);
    assert_eq!(scalar(&s,"pivot"),"0");
    let u=ints(&s,"unit_coefficients_1_alpha_over_zeta");
    let m=ints(&s,"m_numerator_coefficients_1_alpha_over_zeta");
    assert_eq!(u.len(),2*N);assert_eq!(m.len(),2*N);
    let u:Vec<Pair>=(0..N).map(|i|[Z::dec(u[i]),Z::dec(u[N+i])]).collect();
    let m:Vec<[i128;2]>=(0..N).map(|i|[m[i].parse().unwrap(),m[N+i].parse().unwrap()]).collect();
    assert!(m.iter().flatten().all(|x|x.abs()<1000));
    // Cyclic convolution, then reduction modulo Phi_131.
    let mut r=vec![[ZERO;2];N+1];
    for i in 0..N{for j in 0..N{
        let k=(i+j)%(N+1);r[k]=add(r[k],mul_small(u[i],m[j]));
    }}
    let r:Vec<Pair>=(0..N).map(|i|sub(r[i],r[N])).collect();
    let mut h=vec![vec![[ZERO;2];N];N];
    for j in 0..N{
        let mut col=vec![[ZERO;2];N+1];
        for k in 0..N{col[(k+j)%(N+1)]=r[k]}
        let c:Vec<Pair>=(0..N).map(|i|sub(col[i],col[N])).collect();
        for i in 0..N{
            let mut a=scale(c[i],2);
            if i>0{a=sub(a,c[i-1])}if i+1<N{a=sub(a,c[i+1])}
            h[i][j]=[a[0].div(131).expect("nonintegral H real"),a[1].div(131).expect("nonintegral H alpha")];
        }
    }
    let mut max_digits=0;
    for i in 0..N{
        assert_eq!(h[i][i][1],ZERO);assert!(h[i][i][0].positive());
        assert_eq!(lines[i+1].len(),N);assert_eq!(lines[i+132].len(),N);
        for j in 0..N{
            let [a,b]=h[i][j];assert_eq!(h[j][i],conj(h[i][j]));
            assert_eq!(a.parity()+b'0',lines[i+1].as_bytes()[j]);
            assert_eq!((a.parity()^b.parity())+b'0',lines[i+132].as_bytes()[j]);
            max_digits=max_digits.max(a.decimal().trim_start_matches('-').len()).max(b.decimal().trim_start_matches('-').len());
        }
    }
    println!("integral_H_entries={} CRT_checks={} max_decimal_digits={max_digits}",N*N,2*N*N);
    // Reconstruct the original alternating form and its principal overlattice
    // from H, not from the constructor's matrix. Digest is checked by shell.
    let v=ints(&s,"generator_numerator");
    assert_eq!(v.len(),2*N);
    let v:Vec<i128>=v.iter().map(|x|x.parse().unwrap()).collect();
    assert_eq!(v[0],1);assert!(v.iter().all(|&x|(0..DEG).contains(&x)));
    for p in [3,5,13]{
        assert_eq!(det_mod(&h,p),[(DEG%p as i128) as i64,0]);
        let one=[Z::dec("1"),ZERO];
        let zero=[ZERO;2];
        assert_eq!(det_mod(&[vec![one,zero],vec![zero,one]],p),[1,0]);
        assert_eq!(det_mod(&[vec![one,one],vec![one,one]],p),[0,0]);
        println!("det_mod_{p}=passed");
    }
    let wrong_coordinate=(1..2*N).find(|&j|(0..2*N).any(|i|omega(&h,i,j).div(DEG).is_none())).expect("no off-kernel coordinate");
    let mut mixed=vec![ZERO;2*N];
    let mut wrong=false;
    for i in 0..2*N{
        let mut x=ZERO;
        for (j,&val) in v.iter().enumerate(){
            let o=omega(&h,i,j);
            assert_eq!(o,omega(&h,j,i).scale(-1));
            x=x.add(o.scale(val));
        }
        // Add one to the first actual off-kernel coordinate.
        wrong |= x.add(omega(&h,i,wrong_coordinate)).div(DEG).is_none();
        mixed[i]=x.div(DEG).expect("off-kernel input");
    }
    // Alternating Omega gives v^t Omega v=0, not e_0^t Omega v=0.
    let mut self_pair=ZERO;
    for (i,&val) in v.iter().enumerate(){self_pair=self_pair.add(mixed[i].scale(val));}
    assert_eq!(self_pair,ZERO);assert!(wrong,"wrong generator was not rejected");
    println!("mixed_pivot_nonzero={} self_pair_zero=true",mixed[0]!=ZERO);
    let out=Path::new(&args[3]);fs::create_dir_all(out).unwrap();
    let mut hfile=BufWriter::new(fs::File::create(out.join("exact-h-v2-matrix.txt")).unwrap());
    for row in &h{for (j,[a,b]) in row.iter().enumerate(){
        if j>0{write!(hfile," ").unwrap()}
        write!(hfile,"{},{}",a.decimal(),b.decimal()).unwrap();
    }writeln!(hfile).unwrap()}hfile.flush().unwrap();
    let mut pfile=BufWriter::new(fs::File::create(out.join("exact-h-v2-principal.txt")).unwrap());
    for i in 0..2*N{for j in 0..2*N{
        let a=principal_entry(omega(&h,i,j),&mixed,i,j);
        assert_eq!(a,principal_entry(omega(&h,j,i),&mixed,j,i).scale(-1));
        if j>0{write!(pfile,",").unwrap()}write!(pfile,"{}",a.decimal()).unwrap();
    }writeln!(pfile).unwrap()}pfile.flush().unwrap();
    println!("PASS: exact H reconstruction internal checks; external principal digest required");
}
