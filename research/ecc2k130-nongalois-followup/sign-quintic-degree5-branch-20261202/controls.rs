//! Deterministic distinct degree-five branch control, Rust 1.90.0.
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
        let f=Field::new(m);
        let mut h=vec![0u64;f.q as usize];let mut infinity=0;
        for u in 0..f.q {
            let v=f.pow(u,5)^f.pow(u,4)^f.mul(u,u);
            h[v as usize]+=1;
            if f.pow(u,5)==1 {infinity+=1;}
        }
        let mut e=1;let mut c=infinity;let mut branches=0;
        for x in 0..f.q {
            let rhs=f.pow(x,3)^1;
            for y in 0..f.q {
                let xy=f.mul(x,y);
                if (f.mul(y,y)^xy)==rhs {
                    e+=1;let a=xy^x^y;c+=h[a as usize];
                    if a==0 {branches+=1;}
                }
            }
        }
        (e,c,branches)
    }
    fn div_rem(mut a:u32,b:u32)->(u32,u32) {
        let mut q=0;let db=deg(b);
        while a!=0 && deg(a)>=db {
            let k=deg(a)-db;q^=1<<k;a^=b<<k;
        }
        (q,a)
    }
    fn phi5_multiplicity(mut v:u32)->usize {
        assert_ne!(v,0);
        let mut count=0;
        loop {let (q,r)=div_rem(v,0b11111);if r!=0 {return count;}v=q;count+=1;}
    }
    #[test] fn exact_spectrum() {
        let mut s=[0i128;12];let mut a=[0i128;12];a[0]=1;
        let mut prev=2i128;let mut cur=-1i128;
        for m in 1..=11u32 {
            let (e,c,b)=counts(m);let q=1i128<<m;let i=m as usize;
            assert_eq!(e as i128,q+1-cur);
            (prev,cur)=(cur,-cur-2*prev);
            assert_eq!(b,if m%5==0 {5}else{0});
            if i<=3 {assert_eq!(c,[4,8,4][i-1]);}
            s[i]=q+1-c as i128;
            let numerator=-(1..=i).map(|j|s[j]*a[i-j]).sum::<i128>();
            assert_eq!(numerator%i as i128,0);a[i]=numerator/i as i128;
            println!("m={m} E={e} C={c} branches={b} Lcoef={}",a[i]);
        }
        let mut l=0u32;
        for (i,&v) in a.iter().enumerate(){if v%2!=0{l|=1<<i;}}
        let (relative,remainder)=div_rem(l,0b11);
        assert_eq!(remainder,0);assert_ne!(relative,0);
        assert_eq!(relative&15,1);
        let multiplicity=phi5_multiplicity(relative);
        assert!(multiplicity<=2);
        if multiplicity>0 && deg(relative)<=7 {assert_eq!(relative,0x21);}
        println!("p_rank_C={} L_C_mod2={l:#x} relative_mod2={relative:#x} phi5_multiplicity={multiplicity}",deg(l));
    }
    #[test] fn matched_polynomial_controls() {
        // Branch polynomial x^5+x^2+1 is irreducible:
        // no root and no factor of degree 2 (the only irreducible quadratic).
        let branch=0b100101;
        assert_ne!(rem(branch,0b10),0);
        assert_ne!(rem(branch,0b11),0);
        assert_ne!(rem(branch,0b111),0);
        let (k,r)=div_rem((1<<15)|1,(1<<5)|1);
        assert_eq!(r,0);assert_eq!(k,(1<<10)|(1<<5)|1);
        assert_eq!(phi5_multiplicity(k),0);
        // Exact old negative spectra, not rerunning the closed fixtures.
        assert_eq!(phi5_multiplicity(0xf),0);
        assert_eq!(phi5_multiplicity(0x9),0);
        // Matched positive and repeated-primary algebraic controls.
        assert_eq!(phi5_multiplicity(0x21),1);
        assert_eq!(phi5_multiplicity(0x401),2);
    }
}
