//! Exact S5 sign quotient and normalized fiber replay; Rust 1.90.0; no seeds.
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
    fn trim(p:&mut Vec<u32>) {while p.last()==Some(&0) {p.pop();}}
    fn prem(f:Field,mut a:Vec<u32>,b:&[u32])->Vec<u32> {
        assert!(!b.is_empty());
        let inv=f.pow(*b.last().unwrap(),f.q-2);
        trim(&mut a);
        while a.len()>=b.len() {
            let d=a.len()-b.len();
            let k=f.mul(*a.last().unwrap(),inv);
            for (i,&x) in b.iter().enumerate(){a[i+d]^=f.mul(k,x);}
            trim(&mut a);
        }
        a
    }
    fn pgcd(f:Field,mut a:Vec<u32>,mut b:Vec<u32>)->Vec<u32> {
        trim(&mut a);trim(&mut b);
        while !b.is_empty(){let c=prem(f,a,&b);a=b;b=c;}
        a
    }
    fn square_mod(f:Field,a:&[u32],p:&[u32])->Vec<u32> {
        let mut r=vec![0;2*a.len()];
        for (i,&v) in a.iter().enumerate(){r[2*i]=f.mul(v,v);}
        prem(f,r,p)
    }
    fn odd_sign(f:Field,a:u32)->bool {
        assert_ne!(a,0);
        let mut v=1^f.pow(f.pow(a,f.q-2),3);
        let mut tr=0;
        for _ in 0..f.q.trailing_zeros(){tr^=v;v=f.mul(v,v);}
        assert!(tr<=1);tr==1
    }
    fn factor_parity(f:Field,a:u32)->bool {
        assert_ne!(a,0);
        let p=vec![a,0,1,0,0,1];
        let mut r=vec![0,1];let mut n=[0usize;6];
        for j in 1..=5{
            for _ in 0..f.q.trailing_zeros(){r=square_mod(f,&r,&p);}
            let mut d=r.clone();d.resize(d.len().max(2),0);d[1]^=1;
            let g=pgcd(f,p.clone(),d);
            let total=g.len()-1;
            let lower=(1..j).filter(|i|j%i==0).map(|i|i*n[i]).sum::<usize>();
            assert!(total>=lower);assert_eq!((total-lower)%j,0);
            n[j]=(total-lower)/j;
        }
        assert_eq!((1..=5).map(|j|j*n[j]).sum::<usize>(),5);
        (5-n.iter().sum::<usize>())%2==1
    }
    fn counts(m:u32)->[u64;4] {
        let f=Field::new(m);let mut hist=vec![0u64;f.q as usize];
        let mut infinity=0u64;
        for u in 0..f.q{
            hist[(f.pow(u,5)^f.mul(u,u)) as usize]+=1;
            if f.pow(u,5)==1{infinity+=1;}
        }
        let even=m%2==0;
        let mut out=[1,infinity,if even{2}else{0},if even{2*infinity}else{0}];
        let signs=(1..f.q).map(|a|odd_sign(f,a)).collect::<Vec<_>>();
        let mut branches=0;
        for x in 0..f.q{
            let rhs=f.pow(x,3)^1;
            for y in 0..f.q{
                let xy=f.mul(x,y);
                if f.mul(y,y)^xy!=rhs{continue;}
                out[0]+=1;
                let a=xy^1;let k=hist[a as usize];out[1]+=k;
                if a==0{
                    branches+=1;out[2]+=1;
                    assert_eq!(k,if even{4}else{2});
                    out[3]+=if even{5}else{1};
                }else if !signs[(a-1) as usize]{
                    out[2]+=2;out[3]+=2*k;
                }
            }
        }
        assert_eq!(branches,if m%4==0{5}else{1});out
    }
    fn lpoly(t:&[i128;12])->[i128;12]{
        let mut a=[0i128;12];a[0]=1;
        for n in 1..=11{
            let num=-(1..=n).map(|i|t[i]*a[n-i]).sum::<i128>();
            assert_eq!(num%n as i128,0);a[n]=num/n as i128;
        }
        a
    }
    fn mod2(a:[i128;12])->[u8;12]{a.map(|v|(v&1) as u8)}
    fn mul(a:[u8;12],b:[u8;12])->[u8;12]{
        let mut c=[0;12];for i in 0..12{for j in 0..12-i{c[i+j]^=a[i]&b[j];}}c
    }
    fn branch(degrees:&[usize])->[u8;12]{
        let mut a=[0;12];a[0]=1;
        for &d in degrees{for j in (d..12).rev(){a[j]^=a[j-d];}}a
    }
    #[test]
    fn independent_factorization_parity(){
        let mut checked=0;
        for m in 1..=8{
            let f=Field::new(m);
            for a in 1..f.q{assert_eq!(odd_sign(f,a),factor_parity(f,a),"m={m} a={a}");checked+=1;}
        }
        assert_eq!(checked,502);
        println!("sign parity controls={checked}");
    }
    #[test]
    fn normalized_fibers_and_relative_zeta(){
        let mut t=[[0i128;12];4];
        for m in 1..=11{
            let c=counts(m);
            if m<=3{assert_eq!(c,[[4,3,5,1],[8,5,15,7],[4,3,5,1]][(m-1) as usize]);}
            for i in 0..4{t[i][m as usize]=(1i128<<m)+1-c[i] as i128;}
            println!("m={m} E={} C={} D={} Y={}",c[0],c[1],c[2],c[3]);
        }
        let [e,c,d,y]=t.map(|row| lpoly(&row)).map(mod2);
        let pc=(0..12).rev().find(|&i|c[i]!=0).unwrap();
        let pd=(0..12).rev().find(|&i|d[i]!=0).unwrap();
        assert_eq!(pd,6);
        // Source-bound negative primitive-spectrum control from PR219 CI.
        assert_eq!(pc,4);
        assert_eq!(c,[1,0,0,0,1,0,0,0,0,0,0,0]);
        assert_eq!(e,[1,1,0,0,0,0,0,0,0,0,0,0]);
        assert_eq!(mul(mul(y,mul(e,e)),branch(&[1,4])),
                   mul(mul(d,mul(c,c)),branch(&[1,2,4,4,4])));
        println!("L_C mod 2={c:?} L_D mod 2={d:?} L_Y mod 2 (truncated)={y:?}");
        println!("p_rank_C={pc} p_rank_D={pd} predicted_p_rank_Y={} predicted_dim_W={} rank_N={}",2*pc+14,2*pc+8,pc-1);
    }
}
