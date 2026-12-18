// Deterministic root-row generator and typed integer certificate kernel.
// No solver or text proof parser. Rust 1.85.1, Linux x86_64 GMP ABI.
// Use only with the exact input manifest in the accompanying receipt.
include!("2026-12-18-jacobian-dyadic-table.rs");
use std::{collections::BTreeMap,ffi::CString};
mod collision {
    include!("2026-12-17-jacobian-two-pair-filter.rs");
    pub fn coefficients() -> Vec<(i64,i64)> {
        let z=zeta();
        (1..=65).map(|j| {
            let w=z.pow(j); let inv=w.bar();
            let c=inv.plus(w);
            let a=F(0,1); let e=a.times(inv).plus(a.bar().times(w));
            assert_eq!((c.1,e.1),(0,0));
            (c.0 as i64,e.0 as i64)
        }).collect()
    }
}
const ELL:i64=146505763881528721;
const BITS:usize=4096;
const STEPS:usize=10_000;
const DEPTH:usize=128;
const FANIN:usize=32;
#[link(name="gmp")]
extern "C" {
    fn __gmpz_set_str(x:*mut Raw,s:*const c_char,b:c_int)->c_int;
    fn __gmpz_sizeinbase(x:*const Raw,b:c_int)->usize;
}
fn bits(z:&Z)->usize {unsafe{__gmpz_sizeinbase(&z.0,2)}}
fn zero(z:&Z)->bool {z.eq(&Z::n(0))}
fn nz(z:&Z)->bool {!zero(z)}
fn small(z:&Z)->bool {bits(z)<=BITS}
fn negz(z:&Z)->Z {Z::n(0).sub(z)}
fn parse_z(s:&str)->Option<Z> {
    let digits=s.strip_prefix('-').unwrap_or(s);
    if digits.is_empty()||digits.len()>1234||!digits.bytes().all(|b|b.is_ascii_digit())
       ||(digits.len()>1&&digits.starts_with('0'))||s=="-0" {return None}
    let c=CString::new(s).ok()?; let mut z=Z::new();
    if unsafe{__gmpz_set_str(&mut z.0,c.as_ptr(),10)}!=0||!small(&z) {return None}
    Some(z)
}
fn archived_table()->Vec<(Z,Z)> {
    let t=include_str!("2026-12-18-jacobian-dyadic-table.txt");
    assert!(t.ends_with('\n'));
    let mut rows=Vec::new();
    for (i,l) in t.lines().enumerate() {
        let v:Vec<_>=l.split(' ').collect();
        assert_eq!(v.len(),4);assert_eq!(v[0],"dyadic");
        assert_eq!(v[1],i.to_string());
        let a=parse_z(v[2]).unwrap();let b=parse_z(v[3]).unwrap();
        assert!(bits(&a)<=811&&bits(&b)<=812);
        rows.push((a,b));
    }
    assert_eq!(rows.len(),66);assert!(rows[0].0.eq(&Z::pow2(810))&&zero(&rows[0].1));
    rows
}
// Every row is sum(coeff_i * integer_variable_i) >= rhs.
// Canonical sparse form: increasing indices and no zero terms.
#[derive(Clone)]
struct Row { terms:BTreeMap<usize,Z>, rhs:Z }
impl Row {
    fn empty(rhs:i64)->Self{Self{terms:BTreeMap::new(),rhs:Z::n(rhs)}}
    fn add(&mut self,i:usize,z:Z) {
        let v=match self.terms.remove(&i){Some(a)=>a.add(&z),None=>z};
        if nz(&v){self.terms.insert(i,v);}
    }
    fn negative(&self)->Self {
        Self{terms:self.terms.iter().map(|(&i,z)|(i,negz(z))).collect(),rhs:negz(&self.rhs)}
    }
    fn unit(i:usize,c:i64,rhs:i64)->Self {
        let mut r=Self::empty(rhs);r.add(i,Z::n(c));r
    }
    fn valid(&self,n:usize)->bool {
        small(&self.rhs)&&self.terms.iter().all(|(&i,z)|i<n&&nz(z)&&small(z))
    }
    fn slack(&self,v:&[i64])->Z {
        let mut s=negz(&self.rhs);
        for (&i,a) in &self.terms{s=s.add(&a.mul(&Z::n(v[i])));}
        s
    }
}
fn a_idx(j:usize)->usize{2*(j-1)}
fn b_idx(j:usize)->usize{2*(j-1)+1}
// A linear expression >= 0; accumulate constant separately from variables.
struct Lin { c:i64, a:BTreeMap<usize,i64> }
impl Lin {
    fn new(c:i64)->Self{Self{c,a:BTreeMap::new()}}
    fn add(&mut self,i:usize,v:i64){*self.a.entry(i).or_insert(0)+=v;}
    fn x(&mut self,d:i64,j:i64,v:i64){
        let r=j.rem_euclid(131) as usize;
        if r==0{self.c+=2*d*v;}else{
            let s=r.min(131-r);self.add(a_idx(s),2*v);self.add(b_idx(s),-v);
        }
    }
    fn y(&mut self,j:i64,v:i64){
        let r=j.rem_euclid(131) as usize;
        if r!=0{let s=r.min(131-r);self.add(b_idx(s),if r<=65{v}else{-v});}
    }
    fn xp(&mut self,d:i64,j:i64,k:i64,e:i64,v:i64){
        self.x(d,k,2*v);self.x(d,k+j,e*v);self.x(d,k-j,e*v);
    }
    fn yp(&mut self,j:i64,k:i64,e:i64,v:i64){
        self.y(k,2*v);self.y(k+j,e*v);self.y(k-j,e*v);
    }
    fn row(self)->Row{let mut r=Row::empty(-self.c);for (i,v) in self.a{r.add(i,Z::n(v));}r}
}
fn equality(rows:&mut Vec<Row>,r:Row){rows.push(r.negative());rows.push(r);}
fn pow131(j:usize,k:usize)->i64{
    let mut x=1;for _ in 0..k{x=x*j%131;}x as i64
}
struct Root {n:usize, rows:Vec<Row>, intervals:usize, products:usize, spectra:usize}
fn roots(d:i64,odd:usize,t:&[(Z,Z)])->Root {
    assert!((3..=11).contains(&d)&&odd>=1&&odd<=129&&odd%2==1);
    let n=132+odd;let mut rows=Vec::new();
    // A_j,B_j, collision quotient, M_1..M_odd quotients, nonzero remainder.
    for i in 0..n {
        let (lo,hi)=if i<130{if i%2==0{(-8,8)}else{(-6,6)}}
            else if i==130{(-910,910)}else if i==n-1{(1,130)}else{(-711,711)};
        rows.push(Row::unit(i,1,lo));rows.push(Row::unit(i,-1,-hi));
    }
    for j in 1..=65i64 {
        for s in [-1,1] {
            let mut l=Lin::new(d);l.x(d,j,-s);rows.push(l.row());
            for u in [-1,1] {
                let mut l=Lin::new(4*d);l.x(d,j,-s);l.y(j,-7*u);rows.push(l.row());
            }
        }
    }
    let mut l=Lin::new(d);for j in 1..=65{l.x(d,j,1);}equality(&mut rows,l.row());
    let mut l=Lin::new(d);
    for (i,(c,e)) in collision::coefficients().into_iter().enumerate(){
        l.add(2*i,c);l.add(2*i+1,e);
    }
    l.add(130,-ELL);equality(&mut rows,l.row());
    for k in 1..=odd {
        let mut l=Lin::new(0);
        for j in 1..=65{
            let a=pow131(j,k);
            if k%2==1{l.y(j as i64,a);}else{l.x(d,j as i64,a);}
        }
        l.add(130+k,-131);if k==odd{l.add(n-1,-1);}
        equality(&mut rows,l.row());
    }
    let intervals=rows.len();
    // Reversal of step does not affect x, so 1..65 covers all nonzero steps.
    for k in 1..=65i64 {for m in 2..=130i64 {
        let mut l=Lin::new((m-1)*d);
        for a in 1..m{l.x(d,a*k,m-a);}
        rows.push(l.row());
    }}
    let products=rows.len();
    for j in 1..=65i64 {for k in 1..=65i64 {for e in [-1,1] {for s in [-1,1]{
        let mut l=Lin::new(3*d);l.x(d,j,2*e);l.xp(d,j,k,e,-s);rows.push(l.row());
        for u in [-1,1]{
            let mut l=Lin::new(10*d);l.x(d,j,6*e);
            l.xp(d,j,k,e,-s);l.yp(j,k,e,-7*u);rows.push(l.row());
        }
    }}}}
    let spectra=rows.len();
    for k in 1..=130 {
        let mut r=Row::empty(0);r.rhs=Z::n(1).sub(&Z::pow2(810).mul(&Z::n(d)));
        for j in 1..=65 {
            let h=j*k%131;
            let (c,s)=if h<=65{(t[h].0.clone(),t[h].1.clone())}
                else{(t[131-h].0.clone(),negz(&t[131-h].1))};
            r.add(a_idx(j),c.mul(&Z::n(2)));r.add(b_idx(j),s.sub(&c));
        }
        rows.push(r);
    }
    assert_eq!(products-intervals,8385);
    assert_eq!(spectra-products,50700);
    assert_eq!(rows.len()-spectra,130);
    assert_eq!(rows.len(),59873+4*odd);
    assert!(rows.iter().all(|r|r.valid(n)));
    Root{n,rows,intervals,products,spectra}
}
// Integer combination + exact division with ceil of RHS covers rational
// nonnegative combinations whose final LHS is integral. No rounding of LHS.
enum Derive { Combine(Vec<(usize,Z)>), DivideCeil(usize,Z) }
enum End { Contradiction(usize), Split{var:usize,m:i64,low:Box<Block>,high:Box<Block>} }
struct Block { steps:Vec<Derive>, end:End }
fn get<'a>(root:&'a [Row],local:&'a [Row],i:usize)->Option<&'a Row>{
    if i<root.len(){root.get(i)}else{local.get(i-root.len())}
}
fn derive(root:&[Row],local:&[Row],s:&Derive,n:usize)->Option<Row>{
    let r=match s {
        Derive::Combine(v)=>{
            if v.is_empty()||v.len()>FANIN{return None}
            let mut out=Row::empty(0);
            for (i,w) in v {
                if !small(w)||w.cmp(&Z::n(0))!=Ordering::Greater{return None}
                let a=get(root,local,*i)?;
                out.rhs=out.rhs.add(&a.rhs.mul(w));
                if !small(&out.rhs){return None}
                for (&j,z) in &a.terms{
                    let b=z.mul(w);if !small(&b){return None}
                    out.add(j,b);if out.terms.get(&j).is_some_and(|z|!small(z)){return None}
                }
            }
            out
        }
        Derive::DivideCeil(i,q)=>{
            if !small(q)||q.cmp(&Z::n(0))!=Ordering::Greater{return None}
            let a=get(root,local,*i)?;let mut out=Row::empty(0);
            for (&j,z) in &a.terms{
                let b=z.floor(q);
                if !b.mul(q).eq(z){return None}
                out.add(j,b);
            }
            out.rhs=a.rhs.ceil(q);out
        }
    };
    if r.valid(n){Some(r)}else{None}
}
fn tick(b:&mut usize)->bool{if *b==0{false}else{*b-=1;true}}
fn block(root:&[Row],local:&mut Vec<Row>,p:&Block,n:usize,depth:usize,b:&mut usize)->bool{
    let mark=local.len();
    let ok=(||{
        if depth>DEPTH||!tick(b){return false}
        for s in &p.steps{
            if !tick(b){return false}
            match derive(root,local,s,n){Some(r)=>local.push(r),None=>return false}
        }
        match &p.end{
            End::Contradiction(i)=>get(root,local,*i).is_some_and(|r|r.terms.is_empty()&&r.rhs.cmp(&Z::n(0))==Ordering::Greater),
            End::Split{var,m,low,high}=>{
                if *var>=n||*m < -1_000_000||*m>1_000_000{return false}
                let cut=local.len();local.push(Row::unit(*var,-1,-*m));
                let left=block(root,local,low,n,depth+1,b);
                local.truncate(cut);if !left{return false}
                local.push(Row::unit(*var,1,*m+1));
                let right=block(root,local,high,n,depth+1,b);
                local.truncate(cut);right
            }
        }
    })();
    local.truncate(mark);ok
}
fn check(root:&[Row],n:usize,p:&Block)->bool{
    if n==0||n>261||root.len()>60400||!root.iter().all(|r|r.valid(n)){return false}
    block(root,&mut Vec::new(),p,n,0,&mut { STEPS })
}
fn combination(i:usize,j:usize)->Derive{Derive::Combine(vec![(i,Z::n(1)),(j,Z::n(1))])}
#[test] fn exact_kernel_rounding_and_rejections(){
    let r=[Row::unit(0,2,1),Row::unit(0,-2,-1)];
    let p=Block{steps:vec![Derive::DivideCeil(0,Z::n(2)),Derive::DivideCeil(1,Z::n(2)),combination(2,3)],end:End::Contradiction(4)};
    assert!(check(&r,1,&p)); // real relaxation x=1/2 is feasible.
    let invalid=Block{steps:vec![Derive::DivideCeil(0,Z::n(3))],end:End::Contradiction(2)};
    assert!(!check(&r,1,&invalid));
    let invalid=Block{steps:vec![Derive::Combine(vec![(0,Z::n(-1))])],end:End::Contradiction(2)};
    assert!(!check(&r,1,&invalid));
    let invalid=Block{steps:vec![combination(0,1)],end:End::Contradiction(2)};
    assert!(!check(&r,1,&invalid)); // 0>=0 is not contradiction.
    let invalid=Block{steps:vec![Derive::Combine(vec![(999,Z::n(1))])],end:End::Contradiction(2)};
    assert!(!check(&r,1,&invalid));
    let huge=Z::pow2(4096);
    let invalid=Block{steps:vec![Derive::Combine(vec![(0,huge)])],end:End::Contradiction(2)};
    assert!(!check(&r,1,&invalid));
}
#[test] fn exact_kernel_split_scope(){
    let r=[Row::unit(0,1,1),Row::unit(0,-1,0)];
    let leaf=|i|Box::new(Block{steps:vec![combination(i,2)],end:End::Contradiction(3)});
    let p=Block{steps:vec![],end:End::Split{var:0,m:0,low:leaf(0),high:leaf(1)}};
    assert!(check(&r,1,&p));
    let p=Block{steps:vec![],end:End::Split{var:0,m:0,low:leaf(0),high:Box::new(Block{steps:vec![],end:End::Contradiction(3)})}};
    assert!(!check(&r,1,&p)); // left-derived row cannot be referenced on right.
}
#[test] fn exact_kernel_root_controls(){
    let t=archived_table();let r=roots(4,1,&t);
    let mut v=vec![0;r.n];v[0]=-2;
    // True minimum toy d=4,g1=-2; not target collision or moment qualified.
    for a in &r.rows[r.intervals..]{assert!(a.slack(&v).cmp(&Z::n(0))!=Ordering::Less);}
    for k in 1..=130{
        let mut x=[0;66];let y=[0;66];x[1]=-4;
        let s=approx(&t,k,4,&x,&y).sub(&Z::n(1));
        assert!(s.eq(&r.rows[r.spectra+k-1].slack(&v)));
    }
    drop(r);
    let r=roots(8,129,&t);let mut v=vec![0;r.n];v[0]=-4;
    for j in [2,4,5]{v[a_idx(j)]=1;v[b_idx(j)]=2;}
    assert!(r.rows[r.intervals..r.products].iter().all(|a|a.slack(&v).cmp(&Z::n(0))!=Ordering::Less));
    assert!(r.rows[r.products..r.spectra].iter().any(|a|a.slack(&v).cmp(&Z::n(0))==Ordering::Less));
    println!("root_counts odd1=59877 odd129={} variables={} interval_rows=8385 product_rows=50700 spectral_rows=130",r.rows.len(),r.n);
}
