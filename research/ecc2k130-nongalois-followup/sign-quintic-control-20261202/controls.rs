//! Deterministic S5 geometry replay; Rust 1.90.0; no seeds.
#[cfg(test)]
mod tests {
    fn deg(x:u32)->u32 { assert_ne!(x,0); 31-x.leading_zeros() }
    fn rem(mut a:u32,b:u32)->u32 {let d=deg(b);while a!=0 && deg(a)>=d {a^=b<<(deg(a)-d);}a}
    fn gcd(mut a:u32,mut b:u32)->u32 {while b!=0 {let r=rem(a,b);a=b;b=r;}a}
    #[derive(Clone,Copy)] struct Field{q:u32,p:u32}
    impl Field {
        fn mul(self,mut a:u32,mut b:u32)->u32 {
            let mut r=0;while b!=0 {if b&1!=0 {r^=a;}b>>=1;a<<=1;if a&self.q!=0 {a^=self.p;}}r
        }
        fn pow(self,mut a:u32,mut e:u32)->u32 {
            let mut r=1;while e!=0 {if e&1!=0 {r=self.mul(r,a);}e>>=1;a=self.mul(a,a);}r
        }
        fn new(m:u32)->Self {
            let q=1<<m;
            for p in (q+1..2*q).step_by(2) {
                let f=Self{q,p};let x=rem(2,p);let mut r=x;let mut ok=true;
                for i in 1..=m {r=f.mul(r,r);if i<=m/2 && gcd(r^x,p)!=1 {ok=false;break;}}
                if ok && r==x {return f;}
            }
            panic!("no irreducible modulus")
        }
    }
    fn counts(m:u32)->(u64,u64,u64) {
        let f=Field::new(m);let mut h=vec![0u64;f.q as usize];let mut infinity=0;
        for u in 0..f.q {let v=f.pow(u,5)^f.mul(u,u);h[v as usize]+=1;if f.pow(u,5)==1 {infinity+=1;}}
        let mut e=1;let mut c=infinity;let mut branches=0;
        for x in 0..f.q {let rhs=f.pow(x,3)^1;for y in 0..f.q {let xy=f.mul(x,y);
            if (f.mul(y,y)^xy)==rhs {e+=1;let a=xy^1;c+=h[a as usize];if a==0 {branches+=1;}}
        }}
        assert_eq!(branches,if m%4==0 {5}else{1});(e,c,branches)
    }
    #[test] fn frozen_counts_and_prank() {
        let mut t=[0i128;12];let mut a=[0i128;12];a[0]=1;
        let mut prev=2i128;let mut cur=-1i128;
        for m in 1..=11 {
            let(e,c,b)=counts(m);let q=1i128<<m;assert_eq!(e as i128,q+1-cur);
            (prev,cur)=(cur,-cur-2*prev);
            if m<=3 {assert_eq!(c,[3,5,3][(m-1) as usize]);}
            t[m as usize]=q+1-c as i128;let n=m as usize;
            let numerator=-(1..=n).map(|j|t[j]*a[n-j]).sum::<i128>();
            assert_eq!(numerator%n as i128,0);a[n]=numerator/n as i128;
            println!("m={m} E={e} C={c} branches={b} Lcoef={}",a[n]);
        }
        let pc=(0..=11).rev().find(|&i|a[i]%2!=0).unwrap();assert!((1..=11).contains(&pc));
        println!("p_rank_C={pc} p_rank_D=6 p_rank_Y={} dim_W={} rank_N={}",2*pc+14,2*pc+8,pc-1);
    }
    fn igcd(mut a:usize,mut b:usize)->usize {while b!=0 {let r=a%b;a=b;b=r;}a}
    #[test] fn actual_branch_module_and_matched_negative() {
        for m in 1..=16 {
            let full=[1,2,4,4,4].iter().map(|&l|igcd(m,l)).sum::<usize>();
            let base=[1,4].iter().map(|&l|igcd(m,l)).sum::<usize>();
            let rel=[2,4,4].iter().map(|&l|igcd(m,l)).sum::<usize>();
            assert_eq!(full-base,rel);
        }
        let nullity=|blocks:&[usize],k:usize|blocks.iter().map(|&b|b.min(k)).sum::<usize>();
        let good=[2usize,4,4];let bad=[3usize,3,4];
        for k in [1,2,4] {assert_eq!(nullity(&good,k),nullity(&bad,k));}
        assert_eq!(nullity(&good,3),8);assert_eq!(nullity(&bad,3),9);
        assert!(good.iter().all(|x|x.is_power_of_two()));assert!(!bad.iter().all(|x|x.is_power_of_two()));
    }
}
