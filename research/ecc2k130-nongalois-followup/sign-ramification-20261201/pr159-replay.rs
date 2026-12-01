fn trace(t: i128, k: usize) -> i128 {
    if k == 0 { return 2; }
    let (mut a, mut b) = (2, t);
    for _ in 1..k { (a,b) = (b,t*b-2*a); }
    b
}
fn gcd(mut a: i128, mut b: i128) -> i128 {
    while b != 0 { (a,b) = (b,a%b); }
    a.abs()
}
fn factorial_residue(m: i128, k: i128) -> i128 {
    (2..=k).fold(1, |a,i| (a*i)%m)
}
fn main() {
    let s = trace(-1,131);
    assert_eq!(s,-22283658519494248867);
    assert_eq!((6-(-2i128).pow(2)-(2-(-2)))/2,-1);
    for (t,want,residue) in [
        (0,22283658519494248867,4539959131542898236),
        (1,22283658519494248867,4539959131542898236),
        (2,-17167772591781319199,13777985963460660637),
    ] {
        let numerator=trace(t,131)-s;
        assert_eq!(numerator%(t+1),0);
        let h=numerator/(t+1);
        assert_eq!(h,want);
        let r=factorial_residue(h.abs(),14148);
        assert_eq!(r,residue);
        assert_eq!(gcd(h.abs(),r),1);
        println!("{t} {h} {r}");
    }
    let m=131*263*146505763881528721i128;
    assert_eq!(gcd(m,factorial_residue(m,390)),34453);
    let small=(trace(0,3)-trace(-1,3)).abs();
    assert_eq!(gcd(small,factorial_residue(small,390)),5);
}
