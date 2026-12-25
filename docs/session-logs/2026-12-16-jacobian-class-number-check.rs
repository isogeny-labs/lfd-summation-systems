// Deterministic relative class-number certificate, Rust 1.85.1, no dependencies.
// 23 reconstruction primes >= 10^9, three distinct held-out primes.
// No random inputs, no target geometry, no benchmark.
#[derive(Clone,Debug,PartialEq,Eq)]
struct Big(Vec<u32>);
impl Big {
    fn one()->Self { Self(vec![1]) }
    fn zero()->Self { Self(vec![]) }
    fn trim(&mut self) { while self.0.last()==Some(&0) {self.0.pop();} }
    fn mul_small(&mut self,b:u64) {
        let mut c=0u64;
        for a in &mut self.0 {let t=(*a as u64)*b+c; *a=t as u32; c=t>>32;}
        if c!=0 {self.0.push(c as u32);} self.trim();
    }
    fn add_shifted(&mut self,b:&Self,k:usize) {
        if self.0.len()<b.0.len()+k {self.0.resize(b.0.len()+k,0);}
        let mut c=0u64;
        for (i,&v) in b.0.iter().enumerate(){let t=self.0[i+k] as u64+v as u64+c;self.0[i+k]=t as u32;c=t>>32;}
        let mut i=b.0.len()+k;
        while c!=0 {if i==self.0.len(){self.0.push(0);}let t=self.0[i] as u64+c;self.0[i]=t as u32;c=t>>32;i+=1;}self.trim();
    }
    fn mul(&self,b:&Self)->Self {
        let mut out=Self::zero();for (i,&v) in b.0.iter().enumerate(){let mut t=self.clone();t.mul_small(v as u64);out.add_shifted(&t,i);}out
    }
    fn rem(&self,p:u64)->u64 {self.0.iter().rev().fold(0,|r,&v| ((r<<32)+v as u64)%p)}
    fn div_small(&mut self,p:u64)->u64 {let mut r=0;for v in self.0.iter_mut().rev(){let t=(r<<32)+*v as u64;*v=(t/p) as u32;r=t%p;}self.trim();r}
    fn bits(&self)->usize {self.0.last().map_or(0,|v|32*(self.0.len()-1)+32-v.leading_zeros() as usize)}
    fn dec(&self)->String {if self.0.is_empty(){return "0".into();}let mut v=self.clone();let mut s=vec![];while !v.0.is_empty(){s.push((b'0'+v.div_small(10) as u8) as char);}s.iter().rev().collect()}
}
fn pow(mut a:u64,mut n:u64,p:u64)->u64 {let mut r=1;while n>0{if n&1!=0{r=r*a%p;}a=a*a%p;n>>=1;}r}
fn sub(a:u64,b:u64,p:u64)->u64 {(a+p-b)%p}
fn reduce(a:i64,p:u64)->u64 {a.rem_euclid(p as i64) as u64}
fn prime(n:u64)->bool {if n<2{return false;}if n%2==0{return n==2;}let mut d=3;while d*d<=n{if n%d==0{return false;}d+=2;}true}
fn det(a:&[i64],negative_wrap:bool,p:u64)->u64 {
    let n=a.len();let mut m=vec![vec![0u64;n];n];
    for j in 0..n{for (i,&v) in a.iter().enumerate(){let k=i+j;m[k%n][j]=reduce(if k>=n&&negative_wrap{-v}else{v},p);}}
    let mut d=1;
    for i in 0..n{
        let k=match (i..n).find(|&k|m[k][i]!=0){Some(k)=>k,None=>return 0};
        if k!=i{m.swap(k,i);d=sub(0,d,p);}
        let x=m[i][i];d=d*x%p;let inv=pow(x,p-2,p);
        for k in i+1..n{let t=m[k][i]*inv%p;for j in i..n{let z=m[i][j]*t%p;m[k][j]=sub(m[k][j],z,p);}}
    }d
}
fn trim(a:&mut Vec<u64>){while a.last()==Some(&0){a.pop();}}
fn resultant(mut a:Vec<u64>,mut b:Vec<u64>,p:u64)->u64{
    trim(&mut a);trim(&mut b);let mut ans=1;
    loop{
        if b.is_empty(){return 0;}let m=a.len()-1;let n=b.len()-1;
        if n==0{return ans*pow(b[0],m as u64,p)%p;}
        if m<n{if m*n%2!=0{ans=sub(0,ans,p);}std::mem::swap(&mut a,&mut b);continue;}
        let lc=b[n];let inv=pow(lc,p-2,p);
        while a.len()>=b.len(){let k=a.len()-b.len();let t=*a.last().unwrap()*inv%p;for j in 0..=n{a[j+k]=sub(a[j+k],t*b[j]%p,p);}trim(&mut a);}
        if a.is_empty(){return 0;}
        let r=a.len()-1; if m*n%2!=0{ans=sub(0,ans,p);}
        ans=ans*pow(lc,(m-r) as u64,p)%p;
        std::mem::swap(&mut a,&mut b);
    }
}
fn res(a:&[i64],negative_wrap:bool,p:u64)->u64{
    let mut f=vec![0;a.len()+1];f[0]=if negative_wrap{1}else{p-1};f[a.len()]=1;
    resultant(f,a.iter().map(|&x|reduce(x,p)).collect(),p)
}
fn extend_crt(x:&mut Big,m:&Big,r:u64,p:u64){
    let t=sub(r,x.rem(p),p)*pow(m.rem(p),p-2,p)%p;
    let mut z=m.clone();z.mul_small(t);x.add_shifted(&z,0);
    assert_eq!(x.rem(p),r);
}
#[test]
fn relative_class_number_certificate(){
    let psi=[0i64,1,1,-1,1,-1,-1];
    let b=[1i64,-1,0,0,-1,1,0];
    let mut a=vec![];let mut t=vec![];let mut logs=[usize::MAX;131];let mut v=1usize;
    for i in 0..130 {assert_eq!(logs[v],usize::MAX);logs[v]=i;
        if i<65 {a.push(2*v as i64-131);t.push(b[v%7]);}
        v=2*v%131;
    }assert_eq!(v,1);
    let mut direct_a=vec![0i64;65];let mut direct_t=vec![0i64;65];
    for j in 1..131 {let i=logs[j];direct_a[i%65]+=if i<65{j as i64}else{-(j as i64)};}
    for j in 1..917 {if j%131!=0{direct_t[logs[j%131]%65]+=j as i64*psi[j%7];}}
    for z in &mut direct_t{assert_eq!(*z%1834,0);*z/=1834;}
    assert_eq!(a,direct_a);assert_eq!(t,direct_t);
    for j in 0..7 {assert_eq!((0..7).map(|k|k as i64*psi[(j+131*k)%7]).sum::<i64>(),7*b[j]);}
    assert_eq!(t.iter().sum::<i64>(),-1);
    assert_eq!((1..7).map(|i|i as i64*psi[i]).sum::<i64>(),-7);
    assert_eq!(a.iter().map(|x|x*x).sum::<i64>(),366145);
    assert_eq!(t.iter().map(|x|x*x).sum::<i64>(),37);
    let p=1_000_000_007;
    assert!(prime(p));
    for (coeff,neg,expected) in [(vec![-3,-1],true,10),(vec![3,2],true,13),(vec![3,2],false,5),(vec![1,1],false,0),(vec![0,1],true,1)]{
        assert_eq!(det(&coeff,neg,p),expected);assert_eq!(res(&coeff,neg,p),expected);
    }
    // Negative controls: wrap sign and imprimitive normalization.
    assert_ne!(det(&[3,2],true,p),det(&[3,2],false,p));
    assert_ne!(2*t.iter().sum::<i64>(),-1);
    let mut primes=vec![];let mut q=p;while primes.len()<26{if prime(q){primes.push(q);}q+=2;}
    let mut da=Big::zero();let mut dt=Big::zero();let mut modulus=Big::one();
    let mut residues=vec![];
    for (i,&q) in primes.iter().enumerate(){
        let ra=det(&a,true,q);let rt=det(&t,false,q);
        assert_eq!(ra,res(&a,true,q));assert_eq!(rt,res(&t,false,q));
        residues.push((q,ra,rt));
        if i<23{extend_crt(&mut da,&modulus,sub(0,ra,q),q);extend_crt(&mut dt,&modulus,sub(0,rt,q),q);modulus.mul_small(q);}
    }
    assert!(modulus.bits()>651);assert!(da.bits()<=650&&da.bits()>0);assert!(dt.bits()<=195&&dt.bits()>0);
    for &(q,ra,rt) in &residues{assert_eq!(da.rem(q),sub(0,ra,q));assert_eq!(dt.rem(q),sub(0,rt,q));}
    let mut cyclo=da.clone();for _ in 0..64{assert_eq!(cyclo.div_small(262),0);}
    let h0=cyclo.mul(&dt);
    for &(q,ra,rt) in &residues[23..]{assert_eq!(h0.rem(q),ra*rt%q*pow(pow(262,64,q),q-2,q)%q);}
    let mut wrong=h0.clone();wrong.mul_small(2);assert_ne!(wrong,h0);
    println!("A={a:?}\nT={t:?}\nprime_residues={residues:?}");
    println!("modulus_bits={} D_A=-{} D_T=-{}",modulus.bits(),da.dec(),dt.dec());
    println!("cyclotomic_relative_class_number={} h0={} h0_bits={}",cyclo.dec(),h0.dec(),h0.bits());
    println!("26 matrix/resultant comparisons per determinant; 3 held-out primes; zero censored");
}
