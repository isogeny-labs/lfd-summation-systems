//! Proposed exact Hasse-Witt gate, F2, Rust 1.90.0, deterministic.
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
    fn coeff(coef:u32,e:i32,k:usize,a:u128)->u64 {
        let unit=mul(a,a)^(1<<5);let mut v=0;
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
        let a=local_a();assert_eq!(a&15,3);
        let f=inv(h);let f3=pow(f,3);
        let num=f3^(f<<4)^(1<<6)^1^(1<<2)^(1<<3)^(1<<4);
        assert_eq!(num&127,0);
        assert_eq!(reduce(a<<30,0,a),0);assert_eq!(reduce(a<<29,0,a),0);
    }
    #[test]
    fn rational_primary_fixed_dimensions(){
        let a=local_a();let curves=[elliptic(false,a),quintic(false,a),elliptic(true,a),quintic(true,a)];
        let names=["E","Cprime","Dprime","Yprime"];
        let dims=[1,11,11,51];let expected=[1,4,6,22];
        for i in 0..4{
            assert_eq!(curves[i].len(),dims[i]);for &col in &curves[i]{assert_eq!(col>>dims[i],0);}
            let p=prank(&curves[i]);let f=fixed(&curves[i]);
            println!("{} genus={} p_rank={} rational_fixed={} F_columns={:x?}",names[i],dims[i],p,f,curves[i]);
            assert_eq!(p,expected[i]);
        }
        let fy=fixed(&curves[3]);let fd=fixed(&curves[2]);assert!(fy>=fd);
        let relative=fy-fd;assert!((1..=2).contains(&relative));
        println!("relative_rational_fixed={relative} rational_primary={}",if relative==2{"split"}else{"nonsplit"});
    }
}
