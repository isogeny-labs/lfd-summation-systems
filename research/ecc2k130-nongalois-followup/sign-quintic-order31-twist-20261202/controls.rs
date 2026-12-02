//! Degree-five closed branch quintic, exact order-31 primary gate. Rust 1.90.0; no RNG.
#[cfg(test)]
mod tests {
    fn mul(mut a:u128,mut b:u128)->u128 {
        let mut c=0;while b!=0 {if b&1!=0{c^=a;}b>>=1;a<<=1;}c
    }
    fn pow(mut a:u128,mut n:usize)->u128 {
        let mut b=1;while n!=0{if n&1!=0{b=mul(b,a);}n>>=1;a=mul(a,a);}b
    }
    fn inv(a:u128)->u128 {
        assert_eq!(a&1,1);let mut v=a^1;let mut b=1;
        for _ in 0..7 {b=mul(b,1^v);v=mul(v,v);}
        assert_eq!(mul(a,b),1);b
    }
    fn local_a()->u128 {
        let mut w=0;for _ in 0..128{w=mul((1^pow(w,3))<<2,u128::MAX);}
        assert_eq!(mul(w,3),(1^pow(w,3))<<2);
        let a=mul(3,inv(1^pow(w,3)));assert_eq!(mul(w,a),4);a
    }
    fn dim(k:usize)->usize{k.max(1)}
    // Bit 32 is s^0; representative basis s^-1,s^1,...,s^(k-1).
    fn reduce(mut v:u128,k:usize,a:u128)->u64 {
        for pole in (2..=32usize).rev(){
            if v&(1u128<<(32-pole))!=0{v^=pow(a,pole/2)<<(32-pole);}
        }
        v^=v&(1u128<<32);
        assert_eq!(v&((1u128<<31)-1),0);
        let mut r=((v>>31)&1)as u64;
        for e in 1..k{r|=(((v>>(32+e))&1)as u64)<<e;}r
    }
    // t=xy+x+y = s^-5*(A^2+(s^2+s^3)*A).
    fn t_unit(a:u128)->u128 {mul(a,a)^mul(12,a)}
    fn coeff(coef:u32,e:i32,k:usize,a:u128)->u64 {
        let unit=t_unit(a);let mut v=0;
        for j in 0..32 {if coef&(1<<j)!=0 {
            let shift=32+2*e-5*j;
            assert!((0..128).contains(&shift));v^=pow(unit,j as usize)<<(shift as u32);
        }}reduce(v,k,a)
    }
    fn powers_u()->[[u32;5];21] {
        let mut p=[[0u32;5];21];p[0][0]=1;
        for n in 1..=20 {for i in 0..4{p[n][i+1]=p[n-1][i];}
            let h=p[n-1][4];p[n][0]^=h<<1;p[n][2]^=h;p[n][4]^=h;
        }p
    }
    fn rank(v:&[u64])->usize {
        let mut piv=[0u64;64];let mut n=0;
        for &x in v {let mut x=x;while x!=0{
            let k=63-x.leading_zeros()as usize;
            if piv[k]!=0{x^=piv[k];}else{piv[k]=x;n+=1;break;}
        }}n
    }
    fn apply(f:&[u64],mut x:u64)->u64{
        let mut r=0;while x!=0{let i=x.trailing_zeros()as usize;r^=f[i];x&=x-1;}r
    }
    fn prank(f:&[u64])->usize{
        let mut cols=f.to_vec();for _ in 1..f.len(){for x in &mut cols{*x=apply(f,*x);}}rank(&cols)
    }
    fn fixed(f:&[u64])->usize{
        f.len()-rank(&f.iter().enumerate().map(|(i,&x)|x^(1u64<<i)).collect::<Vec<_>>())
    }
    fn offsets(weights:&[usize])->Vec<usize>{
        let mut v=vec![0];for &k in weights{v.push(*v.last().unwrap()+dim(k));}v
    }
    fn elliptic(sign:bool,a:u128)->Vec<u64>{
        let weights=if sign{vec![0,10]}else{vec![0]};
        let off=offsets(&weights);let mut f=Vec::new();
        for (j,&k) in weights.iter().enumerate(){for i in 0..dim(k){
            let e=if i==0{-1}else{i as i32};
            f.push(if j==0{coeff(1,e,0,a)}else{
                coeff(0b11010,e,0,a)|(coeff(0b100,e,10,a)<<off[1])
            });
        }}f
    }
    fn quintic(sign:bool,a:u128)->Vec<u64>{
        let mut weights=vec![0,1,2,3,4];if sign{weights.extend(6..=10);}
        let off=offsets(&weights);let p=powers_u();let mut f=Vec::new();
        for (j,&k) in weights.iter().enumerate(){
            let i=j%5;let mut c=vec![0u32;weights.len()];
            if j<5{c[..5].copy_from_slice(&p[2*i]);}
            else{
                for d in [12,10,9,7,6,4,1]{for l in 0..5{c[l]^=p[2*i+d][l];}}
                for d in [6,4,0]{for l in 0..5{c[l+5]^=p[2*i+d][l];}}
            }
            for index in 0..dim(k){
                let e=if index==0{-1}else{index as i32};let mut v=0;
                for l in 0..weights.len(){v|=coeff(c[l],e,weights[l],a)<<off[l];}
                f.push(v);
            }
        }f
    }
    #[test]
    fn integral_equations_and_series(){
        let h=(1<<3)|(1<<2)|1;let h4=pow(h,4);let h3=pow(h,3);
        let q=(1<<12)|(1<<10)|(1<<9)|(1<<7)|(1<<6)|(1<<4)|(1<<1);
        assert_eq!(q<<6,(h4<<6)^h^(h3<<4)^mul(h4,1|4|8|16));
        let a=local_a();assert_eq!(a&15,3);assert_eq!(t_unit(a)&63,17);
        let f=inv(h);let f3=pow(f,3);
        let num=f3^(f<<4)^(1<<6)^1^(1<<2)^(1<<3)^(1<<4);
        assert_eq!(num&127,0);
        assert_eq!(reduce(a<<30,0,a),0);assert_eq!(reduce(a<<29,0,a),0);
    }
    // h(X)=X^5+X^4+X^3+X^2+1, reciprocal of the Weil factor 0x2f.
    fn h_apply(f:&[u64], x:u64)->u64 {
        let mut v=x;let mut y=x;
        for j in 1..=5{v=apply(f,v);if j>=2{y^=v;}}
        y
    }
    fn h_nullities(f:&[u64])->(usize,usize) {
        let c:Vec<u64>=(0..f.len()).map(|i|h_apply(f,1u64<<i)).collect();
        let cc:Vec<u64>=c.iter().map(|&x|apply(&c,x)).collect();
        (f.len()-rank(&c),f.len()-rank(&cc))
    }
    fn companion(poly:u64,n:usize)->Vec<u64>{
        assert_eq!(poly>>n,1);
        (0..n).map(|i|if i+1==n{poly^(1u64<<n)}else{1u64<<(i+1)}).collect()
    }
    fn pullback(a:u128)->[u64;11] {
        let mut p=[0;11];p[0]=1;
        for i in 0..10{
            let e=if i==0{-1}else{i as i32};
            let s=1u128<<((32+e)as u32);
            let t=t_unit(a)<<((27+e)as u32);
            // q=t+(t+1)u+(t+1)u^3+u^4+u^4 H.
            p[i+1]=reduce(t,0,a)|(reduce(t^s,1,a)<<1)
                |(reduce(t^s,3,a)<<4)|(reduce(s,4,a)<<7)
                |(reduce(s,10,a)<<41);
        }p
    }
    #[test]
    fn matched_primary_controls(){
        let h=0x3d;let h2=0x551;
        assert_eq!(mul(h,h),h2);
        let single=companion(h as u64,5);
        let split:Vec<u64>=single.iter().copied().chain(single.iter().map(|x|x<<5)).collect();
        let nonsplit=companion(h2 as u64,10);
        assert_eq!(h_nullities(&split),(10,10));
        assert_eq!(h_nullities(&nonsplit),(5,10));
        assert_eq!(h_nullities(&[0,2]),(0,0));
        println!("matched split=(10,10) nonsplit=(5,10) absent=(0,0)");
    }
    #[test]
    fn geometric_primary_and_naturality(){
        let a=local_a();let curves=[elliptic(false,a),quintic(false,a),elliptic(true,a),quintic(true,a)];
        let names=["E","Cdouble","Ddouble","Ydouble"];
        let dims=[1,11,11,51];let expected=[1,7,6,28];
        let mut nulls=[(0,0);4];
        for i in 0..4{
            assert_eq!(curves[i].len(),dims[i]);for &col in &curves[i]{assert_eq!(col>>dims[i],0);}
            let p=prank(&curves[i]);let fixed_dim=fixed(&curves[i]);
            nulls[i]=h_nullities(&curves[i]);
            println!("{} genus={} p_rank={} rational_fixed={} h_nullities={:?} F_columns={:x?}",names[i],dims[i],p,fixed_dim,nulls[i],curves[i]);
            assert_eq!(p,expected[i]);
        }
        assert_eq!(nulls[0],(0,0));assert_eq!(nulls[1],(5,5));
        assert_eq!(nulls[2],(0,0));assert_eq!(nulls[3].1,10);
        let p=pullback(a);assert_eq!(rank(&p),11);
        let fd=&curves[2];let fy=&curves[3];
        for j in 0..11{assert_eq!(apply(fy,p[j]),apply(&p,fd[j]));}
        println!("P_columns={:x?} rank=11 naturality=11/11",p);
        let relative=nulls[3].0-nulls[2].0;assert!([5,10].contains(&relative));
        println!("relative_h_nullity={relative} order31_primary={}",if relative==10{"split"}else{"nonsplit"});
    }

    // New twist panel: the inherited fixture and original three tests are unchanged.
    // For an unsquared Cech representative the Laurent exponent is e, not 2e.
    fn coeff_at(coef:u32,e:i32,k:usize,a:u128)->u64 {
        let unit=t_unit(a);let mut v=0;
        for j in 0..32 {if coef&(1<<j)!=0 {
            let shift=32+e-5*j;
            assert!((0..128).contains(&shift));v^=pow(unit,j as usize)<<(shift as u32);
        }}reduce(v,k,a)
    }
    fn identity(n:usize)->Vec<u64>{(0..n).map(|i|1u64<<i).collect()}
    fn compose(f:&[u64],g:&[u64])->Vec<u64>{g.iter().map(|&x|apply(f,x)).collect()}
    // Deck action: q -> q+t^2, H -> H+(u^3+u^2+1)^2.
    // Direct twist of the AS equation adds t^4 or (u^3+u^2+1)^4 to its constant term.
    fn deck_and_direct_twist(sign_base:bool,a:u128,f:&[u64])->(Vec<u64>,Vec<u64>){
        let mut s=identity(f.len());let mut ft=f.to_vec();
        if sign_base{
            for index in 0..10{
                let e=if index==0{-1}else{index as i32};
                s[1+index]^=coeff_at(1<<2,e,0,a);
                ft[1+index]^=coeff_at(1<<4,2*e,0,a);
            }
        }else{
            let weights=[0,1,2,3,4,6,7,8,9,10];
            let off=offsets(&weights);let p=powers_u();
            for i in 0..5{
                let mut deck=[0u32;5];let mut twist=[0u32;5];
                for d in [0,4,6]{for l in 0..5{deck[l]^=p[i+d][l];}}
                for d in [0,8,12]{for l in 0..5{twist[l]^=p[2*i+d][l];}}
                for index in 0..weights[i+5]{
                    let e=if index==0{-1}else{index as i32};
                    let j=off[i+5]+index;
                    for l in 0..5{
                        s[j]^=coeff_at(deck[l],e,weights[l],a)<<off[l];
                        ft[j]^=coeff_at(twist[l],2*e,weights[l],a)<<off[l];
                    }
                }
            }
        }
        assert_eq!(compose(&s,&s),identity(f.len()));
        assert_eq!(compose(&s,f),compose(f,&s));
        assert_eq!(compose(&s,f),ft);
        (s,ft)
    }
    // Column elimination retaining dependency masks, i.e. an exact right kernel.
    fn kernel(cols:&[u64])->Vec<u64>{
        let mut pivot=[0u64;64];let mut rel=[0u64;64];let mut basis=Vec::new();
        for (i,&col) in cols.iter().enumerate(){
            let mut x=col;let mut w=1u64<<i;
            while x!=0{
                let k=63-x.leading_zeros() as usize;
                if pivot[k]==0{pivot[k]=x;rel[k]=w;break;}
                x^=pivot[k];w^=rel[k];
            }
            if x==0{assert_eq!(apply(cols,w),0);basis.push(w);}
        }
        assert_eq!(basis.len(),cols.len()-rank(cols));assert_eq!(rank(&basis),basis.len());basis
    }
    fn polynomial(f:&[u64],mask:u32,mut x:u64)->u64{
        let mut out=0;let mut mask=mask;
        while mask!=0{if mask&1!=0{out^=x;}mask>>=1;x=apply(f,x);}
        out
    }
    fn primary(f:&[u64])->Vec<u64>{
        let hh:Vec<u64>=(0..f.len()).map(|i|h_apply(f,h_apply(f,1u64<<i))).collect();
        kernel(&hh)
    }
    fn n_apply(s:&[u64],x:u64)->u64{apply(s,x)^x}
    fn power_apply(f:&[u64],mut x:u64,n:usize)->u64{
        for _ in 0..n{x=apply(f,x);}x
    }
    // On the free rank-one residue-field[C2] primary, F^31+I=c(F)N.
    // c is unique as a polynomial of degree <5, evaluated on N(primary).
    fn scalar(f:&[u64],s:&[u64])->u32{
        let w=primary(f);assert_eq!(w.len(),10);
        let im:Vec<u64>=w.iter().map(|&x|n_apply(s,x)).collect();
        assert_eq!(rank(&im),5);
        for &x in &im{assert_eq!(h_apply(f,x),0);assert_eq!(n_apply(s,x),0);}
        for &x in &w{assert_eq!(h_apply(f,h_apply(f,apply(s,x))),0);}
        let matches:Vec<u32>=(0..32).filter(|&c|w.iter().all(|&x|
            (power_apply(f,x,31)^x)==polynomial(f,c,n_apply(s,x)))).collect();
        assert_eq!(matches.len(),1);matches[0]
    }
    fn discrepancy(c:u32)->u32{
        // (H_- - H_+)/2 mod 2 = c X h'(X) mod h = c*0x15 mod 0x3d.
        let mut p=mul(c as u128,0x15);
        for j in (5..=8).rev(){if p&(1<<j)!=0{p^=0x3d<<(j-5);}}
        assert!(p<32);p as u32
    }
    #[test]
    fn matched_scalar_controls(){
        let t0=companion(0x3d,5);
        let t:Vec<u64>=t0.iter().copied().chain(t0.iter().map(|x|x<<5)).collect();
        let mut s=identity(10);for i in 0..5{s[i+5]^=1<<i;}
        for c in [0u32,1,2]{
            let f:Vec<u64>=(0..10).map(|i|{
                let x=1u64<<i;apply(&t,x^polynomial(&t,c,n_apply(&s,x)))
            }).collect();
            let ft=compose(&s,&f);
            assert_eq!(scalar(&f,&s),c);assert_eq!(scalar(&ft,&s),c^1);
            assert_eq!(h_nullities(&f),(if c==0{10}else{5},10));
            assert_eq!(h_nullities(&ft),(if c==1{10}else{5},10));
            assert_eq!(discrepancy(c^1),discrepancy(c)^0x15);
            println!("matched scalar={c:#x} twisted={:#x} delta={:#x}",c^1,discrepancy(c));
        }
    }
    #[test]
    fn geometric_constant_twist_and_scalar(){
        let a=local_a();let e=elliptic(false,a);let c=quintic(false,a);
        let d=elliptic(true,a);let y=quintic(true,a);
        // Match the actual executed #300 receipt, not only rank summaries.
        assert_eq!(e,vec![0x1]);
        assert_eq!(c,vec![0x1, 0x4, 0x80, 0x200, 0x97, 0x243, 0x3, 0xee, 0x27e, 0x16, 0x28]);
        assert_eq!(d,vec![0x1, 0x2a1, 0x2a2, 0x2a, 0x82, 0x222, 0x201, 0x8, 0x20, 0x81, 0x201]);
        assert_eq!(y,vec![0x1, 0x4, 0x80, 0x200, 0x97, 0x243, 0x3, 0xee, 0x27e, 0x16, 0x28, 0x15151ff7760, 0x40436fff6, 0x101012cc96, 0x4040451124, 0x10000104404, 0x410000, 0x17f7f01f802, 0x1b1b00d880, 0x18989004a80, 0x2222011082, 0x8888004082, 0x2020010000, 0x8080000200, 0x8073, 0x88b7, 0xaa94, 0x8a4, 0x8887, 0x0, 0x2203, 0x8003, 0x500007b3, 0x510005e6, 0x150004b9, 0x41000175, 0x11000442, 0x0, 0x400007f, 0x10000017, 0x40000028, 0x2a0000000004c, 0x2a2000000004e, 0x2a0000000076, 0x82000000004b, 0x2220000000053, 0x2000000000001, 0x80000000030, 0x200000000010, 0x800000000021, 0x2000000000001]);
        let (sd,dt)=deck_and_direct_twist(true,a,&d);
        let (sy,yt)=deck_and_direct_twist(false,a,&y);
        let p=pullback(a);
        for j in 0..11{
            assert_eq!(apply(&sy,p[j]),apply(&p,sd[j]));
            assert_eq!(apply(&yt,p[j]),apply(&p,dt[j]));
        }
        assert_eq!(prank(&dt),6);assert_eq!(prank(&yt),28);
        assert_eq!(h_nullities(&d),(0,0));assert_eq!(h_nullities(&dt),(0,0));
        assert_eq!(h_nullities(&y),(5,10));
        let class=scalar(&y,&sy);let twisted=scalar(&yt,&sy);
        assert_ne!(class,0);assert_eq!(twisted,class^1);
        assert_eq!(h_nullities(&yt),(if class==1{10}else{5},10));
        assert_eq!(fixed(&yt)-fixed(&dt),1); // rational split -> nonsplit
        assert_eq!(discrepancy(twisted),discrepancy(class)^0x15);
        println!("deck D={:x?} deck Y={:x?}",sd,sy);
        println!("twist D={:x?} twist Y={:x?}",dt,yt);
        println!("matched geometric scalar={class:#x} twisted={twisted:#x} delta={:#x} twisted_delta={:#x} nullities={:?}",discrepancy(class),discrepancy(twisted),h_nullities(&yt));
    }

}
