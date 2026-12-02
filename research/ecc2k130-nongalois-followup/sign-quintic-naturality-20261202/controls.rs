//! Deterministic full naturality gate; frozen #255 matrix receipt, no RNG.
#[cfg(test)]
mod tests {
    const FD: [u64;11]=[0x1,0x2a3,0x8,0x2a0,0x23,0xaa,0x21,0x89,0x220,0x81,0x201];
    const FY: [u64;51]=[0x1,0x4,0x80,0x200,0x94,0x240,0x3,0x90,0x200,0x3e,0x28,0x15151a00896,0x404f9c400,0x10102619b2,0x4040945524,0x10000514404,0x410000,0x15050008082,0x1fcfc01e200,0x1313009802,0x4a4a005082,0x12828014282,0xa0a0010000,0x8080000200,0x8884,0x2240,0x8033,0x88a4,0xaa84,0x8003,0x2200,0x8003,0x51000015,0x4000600,0x5000019b,0x11000535,0x55000415,0x1000003f,0x44000028,0x1000003f,0x40000028,0x2a20000000002,0x80000000000,0x2a0000000002d,0x22000000000a,0xaa0000000043,0x200000000031,0x880000000061,0x2200000000030,0x800000000021,0x2000000000001];
    fn mul(mut a:u128,mut b:u128)->u128 {
        let mut c=0; while b!=0 {if b&1!=0 {c^=a;} b>>=1; a<<=1;} c
    }
    fn pow(mut a:u128,mut n:usize)->u128 {
        let mut b=1; while n!=0 {if n&1!=0 {b=mul(b,a);} n>>=1; a=mul(a,a);} b
    }
    fn inv(a:u128)->u128 {
        assert_eq!(a&1,1); let mut v=a^1; let mut b=1;
        for _ in 0..7 {b=mul(b,1^v); v=mul(v,v);}
        assert_eq!(mul(a,b),1); b
    }
    fn local_a()->u128 {
        let mut w=0; for _ in 0..128 {w=mul((1^pow(w,3))<<2,u128::MAX);}
        assert_eq!(mul(w,3),(1^pow(w,3))<<2);
        let a=mul(3,inv(1^pow(w,3))); assert_eq!(mul(w,a),4); a
    }
    // Identical reduction convention to #246: bit 32 is s^0.
    fn reduce(mut v:u128,k:usize,a:u128)->u64 {
        for pole in (2..=32usize).rev() {
            if v&(1u128<<(32-pole))!=0 {v^=pow(a,pole/2)<<(32-pole);}
        }
        v^=v&(1u128<<32);
        assert_eq!(v&((1u128<<31)-1),0);
        let mut r=((v>>31)&1) as u64;
        for e in 1..k {r|=(((v>>(32+e))&1) as u64)<<e;} r
    }
    fn pullback()->[u64;11] {
        let a=local_a();
        let t_unit=mul(a,a)^(1<<5);
        let mut p=[0;11]; p[0]=1;
        for i in 0..10 {
            let e=if i==0 {-1} else {i as i32};
            let s=1u128<<((32+e) as u32);
            let t=t_unit<<((27+e) as u32);
            // q=t+(t+1)u+(t+1)u^3+u^4+u^4 H.
            p[i+1]=reduce(t,0,a)
                | (reduce(t^s,1,a)<<1)
                | (reduce(t^s,3,a)<<4)
                | (reduce(s,4,a)<<7)
                | (reduce(s,10,a)<<41);
        } p
    }
    fn apply(f:&[u64],mut x:u64)->u64 {
        let mut r=0; while x!=0 {let i=x.trailing_zeros() as usize; r^=f[i]; x&=x-1;} r
    }
    fn rank(v:&[u64])->usize {
        let mut piv=[0u64;64]; let mut n=0;
        for &x in v {let mut x=x; while x!=0 {
            let k=63-x.leading_zeros() as usize;
            if piv[k]!=0 {x^=piv[k];} else {piv[k]=x; n+=1; break;}
        }} n
    }
    fn failures(p:&[u64;11],fd:&[u64;11])->Vec<usize> {
        (0..11).filter(|&j|apply(&FY,p[j])!=apply(p,fd[j])).collect()
    }
    #[test]
    fn full_frozen_naturality() {
        let p=pullback();
        let low=[0x81,0x100,0x200,0x413,0x33,0x40,0x20,0x40,0,0];
        assert_eq!(p[0],1);
        for i in 0..10 {assert_eq!(p[i+1],(1u64<<(41+i))|low[i]);}
        assert_eq!(rank(&p),11);
        assert!(failures(&p,&FD).is_empty());
        println!("P_columns={:x?} rank=11 naturality=11/11",p);
    }
    #[test]
    fn matched_rejection_controls() {
        let p=pullback();
        // Flip E coordinate in one FD column; exactly that column must fail.
        for j in 0..11 {let mut bad=FD; bad[j]^=1; assert_eq!(failures(&p,&bad),vec![j]);}
        let mut bad=p; bad[10]=0; assert_eq!(rank(&bad),10);
        println!("single_column_corruptions_rejected=11/11 rank_deficient_rejected=1/1");
    }
}
