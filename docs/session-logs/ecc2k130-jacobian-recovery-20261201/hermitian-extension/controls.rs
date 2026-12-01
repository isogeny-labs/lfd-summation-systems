// Deterministic algebraic controls, not a genus-130 theta evaluator.
// R = Z[a], a^2+a+2=0. Small control coefficients fit i128.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
struct R(i128, i128);
impl R {
    fn add(self, b: Self) -> Self { Self(self.0+b.0,self.1+b.1) }
    fn sub(self, b: Self) -> Self { Self(self.0-b.0,self.1-b.1) }
    fn scale(self, k: i128) -> Self { Self(self.0*k,self.1*k) }
    fn bar(self) -> Self { Self(self.0-self.1,-self.1) }
    fn norm(self) -> i128 { self.0*self.0-self.0*self.1+2*self.1*self.1 }
    fn div(self, k: i128) -> Option<Self> {
        if self.0%k==0 && self.1%k==0 {Some(Self(self.0/k,self.1/k))} else {None}
    }
}
const Z:R=R(0,0);
const ONE:R=R(1,0);
const A:R=R(0,1);
fn moment(h:&[R])->R { h.iter().enumerate().fold(Z,|s,(j,&x)|s.add(x.scale(j as i128))) }
fn lap(m:&[R])->Vec<R> {
    let n=m.len(); (0..n).map(|j|m[j].scale(2).sub(m[(j+n-1)%n]).sub(m[(j+1)%n])).collect()
}
fn herm(h:&[R])->bool { let n=h.len(); (0..n).all(|j|h[j]==h[(n-j)%n].bar()) }
fn lift(h:&[R])->Option<Vec<R>> {
    assert!(herm(h)); assert_eq!(h.iter().copied().fold(Z,R::add),Z);
    let n=h.len(); let mut d=moment(h).scale(-1).div(n as i128)?;
    let d0=d; let mut m=vec![Z;n];
    for j in 1..n { d=d.sub(h[j-1]); m[j]=m[j-1].add(d); }
    assert_eq!(Z.sub(m[n-1]),d0);
    assert!(herm(&m)); assert_eq!(lap(&m),h);
    Some(m)
}
fn main(){
    let h=vec![R(2,0),R(-1,0),R(-1,0)];
    assert_eq!(lift(&h),Some(vec![Z,R(-1,0),R(-1,0)]));
    let bad=vec![R(3,0),A.sub(ONE),A.bar().sub(ONE)];
    assert_eq!(9-bad[1].norm(),5);
    assert!(lift(&bad).is_none());
    let triple:Vec<_>=bad.iter().map(|&x|x.scale(3)).collect();
    assert_eq!(lift(&triple),Some(vec![Z,A.sub(R(4,0)),A.bar().sub(R(4,0))]));
    let n=131usize;
    let mut m=vec![Z;n];m[0]=ONE;
    let cartan=lap(&m);assert_eq!(moment(&cartan),R(-131,0));
    assert!(lift(&cartan).is_some());
    let mut generator=vec![Z;n];generator[0]=ONE;generator[1]=A;generator[n-1]=A.bar();
    for k in 0..131i128 {
        let h:Vec<_>=generator.iter().map(|&x|x.scale(k)).collect();
        assert_eq!(lift(&h).is_some(),k==0);
        let scaled:Vec<_>=h.iter().map(|&x|x.scale(131)).collect();
        assert!(lift(&scaled).is_some());
    }
    let a=263i128*146505763881528721i128;
    assert_eq!(a,38531015900842053623i128);assert_ne!(a%131,0);
    println!("PASS: integral Laplacian controls; 131 obstruction multiples; frozen determinant coprimality");
}
