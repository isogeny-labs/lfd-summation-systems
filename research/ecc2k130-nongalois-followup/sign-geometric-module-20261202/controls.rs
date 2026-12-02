//! Deterministic module controls only. Rust 1.90.0; no randomness.
#[cfg(test)]
mod tests {
    type Mat = Vec<u64>;
    fn id(n: usize) -> Mat { (0..n).map(|i| 1u64<<i).collect() }
    fn apply(a:&Mat,mut x:u64)->u64 {
        let mut y=0; while x!=0 { y^=a[x.trailing_zeros() as usize]; x&=x-1; } y
    }
    fn mul(a:&Mat,b:&Mat)->Mat { b.iter().map(|&x|apply(a,x)).collect() }
    fn add(a:&Mat,b:&Mat)->Mat { a.iter().zip(b).map(|(&x,&y)|x^y).collect() }
    fn pow(a:&Mat,n:usize)->Mat { let mut x=id(a.len()); for _ in 0..n { x=mul(a,&x); } x }
    fn rank(a:&Mat)->usize {
        let mut b=[0u64;64]; let mut r=0;
        for &c in a { let mut x=c; while x!=0 { let i=x.trailing_zeros() as usize;
            if b[i]==0 {b[i]=x;r+=1;break;} x^=b[i]; } } r
    }
    fn fixed(a:&Mat,m:usize)->usize { a.len()-rank(&add(&pow(a,m),&id(a.len()))) }
    #[test]
    fn cubic_deck_action_forces_identity() {
        let r=vec![2,3]; let s=vec![1,3]; let i=id(2); let n=add(&s,&i);
        assert_eq!(pow(&r,3),i); assert_ne!(r,i);
        assert_eq!(pow(&s,2),i); assert_eq!(mul(&mul(&s,&r),&s),pow(&r,2));
        assert_eq!(rank(&n),1); assert_eq!(mul(&n,&n),vec![0;2]);
        let mut commutants=vec![];
        for a in 0..4 { for b in 0..4 { let f=vec![a,b];
            if rank(&f)==2 && mul(&f,&r)==mul(&r,&f) && mul(&f,&s)==mul(&s,&f) {commutants.push(f);}
        }}
        assert_eq!(commutants,vec![i.clone()]);
        assert_eq!(fixed(&i,1),2); assert_eq!(fixed(&i,2),2);
        assert_eq!(mul(&s,&n),mul(&n,&s)); assert_ne!(mul(&s,&r),mul(&r,&s));
        assert_eq!(fixed(&s,1),1);
    }
    #[test]
    fn higher_rank_cubic_split_control() {
        let r=vec![4,8,5,10]; let s=vec![1,2,5,10]; let n=add(&s,&id(4));
        let f=vec![2,3,8,12]; let bad=vec![2,3,9,14];
        assert_eq!(pow(&r,3),id(4)); assert_eq!(pow(&s,2),id(4));
        assert_eq!(mul(&mul(&s,&r),&s),pow(&r,2));
        assert_eq!(mul(&f,&r),mul(&r,&f)); assert_eq!(mul(&f,&s),mul(&s,&f));
        assert_eq!(rank(&n),2); assert_eq!(fixed(&f,3),4);
        assert_eq!(mul(&bad,&n),mul(&n,&bad)); assert_eq!(fixed(&bad,3),2);
        assert_ne!(mul(&bad,&r),mul(&r,&bad));
    }
    #[test]
    fn endpoint_fiber_module_control() {
        let f=vec![4,8,2,1]; let bad=vec![1,3,6,8];
        for a in [&f,&bad] { assert_eq!(pow(a,4),id(4)); }
        assert_eq!([fixed(&f,1),fixed(&f,2),fixed(&f,4)],[1,2,4]);
        assert_eq!([fixed(&bad,1),fixed(&bad,2),fixed(&bad,4)],[2,3,4]);
        let full=vec![8,16,32,2,1,4]; let base=vec![2,1];
        for m in 1..=8 { assert_eq!(fixed(&full,m)-fixed(&base,m),fixed(&f,m)); }
    }
}
