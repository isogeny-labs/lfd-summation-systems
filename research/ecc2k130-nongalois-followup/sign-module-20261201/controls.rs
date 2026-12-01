//! Deterministic abstract cohomology module controls. Not a curve construction.
//! rustc +1.90.0 --edition=2021 -C overflow-checks=yes -D warnings --test controls.rs -o /tmp/sign-module-tests
#[cfg(test)]
mod tests {
    type Mat = Vec<u128>; // column vectors in F2^n; n<=128
    fn id(n: usize) -> Mat { (0..n).map(|i| 1u128 << i).collect() }
    fn apply(a: &Mat, mut x: u128) -> u128 {
        let mut v=0;
        while x!=0 {
            let i=x.trailing_zeros() as usize;
            v ^= a[i]; x &= x-1;
        }
        v
    }
    fn mul(a: &Mat,b: &Mat) -> Mat { b.iter().map(|&x| apply(a,x)).collect() }
    fn add(a: &Mat,b: &Mat) -> Mat { assert_eq!(a.len(),b.len()); a.iter().zip(b).map(|(&x,&y)| x^y).collect() }
    fn pow(a: &Mat,mut m: usize) -> Mat {
        let mut r=id(a.len()); let mut b=a.clone();
        while m!=0 { if m&1!=0 {r=mul(&b,&r);} m>>=1; b=mul(&b,&b); }
        r
    }
    fn rank(a: &Mat) -> usize {
        let mut basis=[0u128;128]; let mut r=0;
        for &col in a {
            let mut x=col;
            while x!=0 {
                let i=x.trailing_zeros() as usize;
                if basis[i]==0 {basis[i]=x; r+=1; break;}
                x^=basis[i];
            }
        }
        r
    }
    fn fixed(a: &Mat,m: usize) -> usize { a.len()-rank(&add(&pow(a,m),&id(a.len()))) }
    fn cycles(lengths: &[usize]) -> Mat {
        let mut f=vec![]; let mut start=0;
        for &l in lengths {assert!(l>0 && start+l<=128); for i in 0..l {f.push(1u128<<(start+(i+1)%l));} start+=l;}
        f
    }
    fn jordan(lengths: &[usize]) -> Mat {
        let mut f=vec![]; let mut start=0;
        for &l in lengths {assert!(l>0 && start+l<=128); for i in 0..l {f.push((1u128<<(start+i)) ^ if i>0 {1u128<<(start+i-1)} else {0});} start+=l;}
        f
    }
    fn fiber(lengths: &[usize],m: usize) -> usize {
        lengths.iter().copied().filter(|&l| m%l==0).sum()
    }
    #[test]
    fn branch_profiles_separate_equal_characteristic_polynomials() {
        let a=cycles(&[128]); let b=cycles(&[64,64]); let c=jordan(&[127,1]);
        // All are unipotent (F^128=I) with dimension 128.
        for f in [&a,&b,&c] {assert_eq!(pow(f,128),id(128));}
        for (f,want) in [(&a,[1,2,64]),(&b,[2,4,128]),(&c,[2,3,65])] {
            assert_eq!([fixed(f,1),fixed(f,2),fixed(f,64)],want);
        }
        // The Jordan 127 block is not allowed for a permutation quotient.
        assert!(!127usize.is_power_of_two());
        for m in 1..=4 {
            assert!(fiber(&[128,1],m)<=1usize<<m);
            assert!(fiber(&[64,64,1],m)<=1usize<<m);
        }
        assert_eq!(fiber(&[1;129],1),129);
        assert!(fiber(&[1;129],1)>2);
    }
    #[test]
    fn primitive_factor_extension_control() {
        let split=vec![2,3,8,12];
        let nonsplit=vec![2,3,9,14];
        let n=vec![0,0,1,2];
        assert_eq!(rank(&n),2);
        assert_eq!(mul(&n,&n),vec![0;4]);
        for f in [&split,&nonsplit] {
            assert_eq!(mul(f,&n),mul(&n,f));
            // (F^2+F+I)^2=0, dimension 4, Phi_3 irreducible.
            let phi=add(&add(&pow(f,2),f),&id(4));
            assert_eq!(mul(&phi,&phi),vec![0;4]);
        }
        assert_eq!(fixed(&split,3),4);
        assert_eq!(fixed(&nonsplit,3),2);
        assert_eq!(pow(&nonsplit,6),id(4));
        let zero=vec![0;4]; assert_ne!(rank(&zero),2);
    }
}
