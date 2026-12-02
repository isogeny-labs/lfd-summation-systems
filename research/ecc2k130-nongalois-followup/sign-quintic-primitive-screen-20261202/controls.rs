//! Distinct matched quintic primitive-spectrum screen. Rust 1.90.0, deterministic.
//! Frozen #214 source is not modified; field routines copied for matched control.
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
    fn counts(m:u32,variant:bool)->(u64,u64,u64) {
        let f=Field::new(m);let mut h=vec![0u64;f.q as usize];let mut infinity=0;
        for u in 0..f.q {let v=f.pow(u,5)^f.mul(u,u)^if variant {f.pow(u,4)}else{0};h[v as usize]+=1;if f.pow(u,5)==1 {infinity+=1;}}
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
            let(e,c,b)=counts(m,false);let q=1i128<<m;assert_eq!(e as i128,q+1-cur);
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

    // Polynomial arithmetic in F2[T], bit i is coefficient of T^i.
    fn div_rem(mut a:u32,b:u32)->(u32,u32) {
        let mut q=0;let db=deg(b);
        while a!=0 && deg(a)>=db {
            let k=deg(a)-db;q^=1<<k;a^=b<<k;
        }
        (q,a)
    }
    #[test] fn matched_primitive_screen() {
        let baseline=[3u64,5,3,29,43,65,115,333,507,1025,1851];
        for variant in [false,true] {
            let mut t=[0i128;12];let mut a=[0i128;12];a[0]=1;
            for m in 1..=11u32 {
                let(e,c,b)=counts(m,variant);
                let i=m as usize;
                assert_eq!(b,if m%4==0 {5}else{1});
                if !variant {assert_eq!(c,baseline[i-1]);}
                if variant && m<=3 {assert_eq!(c,[4,8,7][i-1]);}
                t[i]=(1i128<<m)+1-c as i128;
                let numerator=-(1..=i).map(|j|t[j]*a[i-j]).sum::<i128>();
                assert_eq!(numerator%i as i128,0);
                a[i]=numerator/i as i128;
                println!("variant={variant} m={m} E={e} C={c} Lcoef={}",a[i]);
            }
            let mut l=0u32;for (i,&v) in a.iter().enumerate(){if v%2!=0{l|=1<<i;}}
            let (relative,remainder)=div_rem(l,0b11);
            assert_eq!(remainder,0);assert_ne!(relative,0);
            let mut v=relative;let mut multiplicity=0;
            loop {let (q,r)=div_rem(v,0b11111);if r!=0{break;}v=q;multiplicity+=1;}
            if !variant {assert_eq!(l,0b10001);assert_eq!(relative,0b1111);assert_eq!(multiplicity,0);}
            assert!(multiplicity<=2);
            println!("variant={variant} p_rank_C={} L_C_mod2={l:#x} relative_mod2={relative:#x} phi5_multiplicity={multiplicity}",deg(l));
        }
    }
    #[test] fn new_branch_module_is_primitive_clean() {
        // Three unramified sheets cycle over both the degree-one and degree-four branches.
        // The total cycles 3,12 have fiber-sum quotient cycles 1,4.
        for m in 1..=24 {
            let fixed = igcd(m,3)+igcd(m,12)-igcd(m,1)-igcd(m,4);
            let expected = if m%3==0 {2+2*igcd(m,4)}else{0};
            assert_eq!(fixed,expected);
        }
        // K has reciprocal characteristic polynomial (1+T+T^2)^5.
        let mut poly=1u32;for _ in 0..5 {poly=poly^(poly<<1)^(poly<<2);}
        assert_eq!(deg(poly),10);assert_ne!(rem(poly,0b11111),0);
    }
}
