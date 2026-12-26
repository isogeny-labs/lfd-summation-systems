// Deterministic small-box replay of the fixed determinant aggregate formula.
// Rust 1.85.1, no dependencies, no target-degree table enumeration.
fn deg(x:u32)->i32 { 31-x.leading_zeros() as i32 }
fn rem(mut a:u32,b:u32)->u32 { assert!(b!=0); while a!=0 && deg(a)>=deg(b) { a^=b<<(deg(a)-deg(b)); } a }
fn divrem(mut a:u32,b:u32)->(u32,u32) { assert!(b!=0); let mut q=0; while a!=0 && deg(a)>=deg(b) { let s=deg(a)-deg(b); q^=1<<s; a^=b<<s; } (q,a) }
fn mul(mut a:u32,mut b:u32)->u32 { let mut c=0; while b!=0 {if b&1!=0 {c^=a;} b>>=1; a<<=1;} c }
fn gcd(mut a:u32,mut b:u32)->u32 {while b!=0 {let c=rem(a,b);a=b;b=c;}a}
fn irreducible(p:u32)->bool { let n=deg(p); if n<1 {return false;} let mut x=rem(2,p); for i in 1..=n {x=rem(mul(x,x),p); if i<=n/2 && gcd(x^rem(2,p),p)!=1{return false;}} x==rem(2,p) }
fn coeff_mul(a:&[i128],b:&[i128])->Vec<i128>{let mut c=vec![0;a.len()+b.len()-1];for(i,&x)in a.iter().enumerate(){for(j,&y)in b.iter().enumerate(){c[i+j]+=x*y;}}c}
fn series(num:&[i128],den:&[i128],n:usize)->Vec<i128>{assert_eq!(den[0],1);let mut v=vec![0;n+1];for j in 0..=n{let mut x=*num.get(j).unwrap_or(&0);for k in 1..=j.min(den.len()-1){x-=den[k]*v[j-k];}v[j]=x;}v}
fn weighted_series(n:usize,e:i128)->Vec<i128>{
    let a=series(&coeff_mul(&coeff_mul(&coeff_mul(&[1,-2],&[1,-2]),&[1,-2]),&[1,0,-4]),
        &coeff_mul(&coeff_mul(&coeff_mul(&[1,-4],&[1,-1]),&[1,-1]),&[1,0,-1]),n);
    let c=series(&[1,0,0,-8],&[1,0,0,-1],n);
    a.iter().zip(c).map(|(&a,c)|{let v=5*a+2*e*c;assert_eq!(v%3,0);v/3}).collect()
}
fn weighted_direct(j:usize,root:u32)->i128{
    let mut total=0;
    for v in (1<<j)..(1<<(j+1)) {
        if gcd(v,0b10010)!=1 {continue;}
        let phi=(0..(1<<j)).filter(|&b|gcd(b,v)==1).count() as i128;
        total+=phi*if rem(v,7)==root {3}else{1};
    } total
}
// Coefficient of (1/(1-z)+2z)W(z), scaled by 2^r.
fn scaled_sum(w:&[i128],r:usize)->i128{
    (0..=r).map(|j|w[j]<<(r-j)).sum::<i128>()+if r>0 {4*w[r-1]}else{0}
}
fn fm(a:u32,b:u32,p:u32)->u32{rem(mul(a,b),p)}
fn inert(b:u32,v:u32,e:u32,p:u32,place:u32)->bool{
    let v=rem(v,place);if v==0{return false;}
    // x^3+(B^2+VE)x+VP, no division or h parametrization.
    let b=rem(b,place);let e=rem(e,place);
    let a=fm(b,b,place)^fm(v,e,place);let c=fm(v,rem(p,place),place);
    (0..(1<<deg(place))).all(|x|fm(fm(x,x,place),x,place)^fm(a,x,place)^c!=0)
}
type Mat=[[u32;2];2];
fn mm(a:Mat,b:Mat)->Mat{let mut c=[[0;2];2];for i in 0..2{for j in 0..2{for k in 0..2{c[i][j]^=a[i][k]&b[k][j];}}}c}
fn bit(a:u32,i:u32)->u32{(a>>i)&1}
fn infinity(b:u32,d:u32,v:u32,e:u32,n:u32,m:u32)->bool{
    let r=2*n-m;let s=2*m-n;
    let a=[[bit(b,n),bit(d,s)],[bit(v,r),bit(e,m)]];
    let j=[[bit(b,n-1),bit(d,s-1)],[bit(v,r-1),bit(e,m-1)]];
    let det=a[0][0]&a[1][1]^a[0][1]&a[1][0];assert_eq!(det,0);
    let der=(a[0][0]&j[1][1])^(j[0][0]&a[1][1])^(a[0][1]&j[1][0])^(j[0][1]&a[1][0]);assert_eq!(der,1);
    let ia=[[a[0][0]^1,a[0][1]],[a[1][0],a[1][1]^1]];
    (a[0][0]^a[1][1])==1 && mm(mm(a,j),ia)!=[[0;2];2]
}
fn direct_box(p:u32,n:u32,m:u32)->(u64,u64){
    let r=2*n-m;let s=2*m-n;let(mut total,mut pass)=(0,0);
    // Independently enumerate B,V,E and solve D by exact division, not Bezout.
    for b in 1..(1<<(n+1)){for v in 1..(1<<(r+1)){for e in 0..(1<<(m+1)){
        let(d,rr)=divrem(p^mul(b,e),v);
        if rr!=0 || deg(d)>s as i32 {continue;}
        total+=1;
        if [2,3,7].iter().all(|&q|inert(b,v,e,p,q)) && infinity(b,d,v,e,n,m){pass+=1;}
    }}}
    (total,pass)
}
#[test] fn totient_series_vs_exhaustive_residues(){
    for root in 1..=3 {
        let w=weighted_series(10,if root==1 {2}else{-1});
        for j in 0..=10{assert_eq!(w[j],weighted_direct(j,root),"root={root} degree={j}");}
    }
}
#[test] fn widest_analogue_fixed_full_determinant(){
    // n=6,m=9,r=3,k=6, degree P=14. First monic irreducible in
    // each nonzero q-residue class, ordered by binary coefficient mask.
    for residue in 1..=3 {
        let p=((1<<14)..(1<<15)).find(|&p|rem(p,7)==residue&&irreducible(p)).unwrap();
        let (total,pass)=direct_box(p,6,9);
        assert_eq!(total,9*(1<<14));
        let expected=if residue==1 {1216}else{1152};
        assert_eq!(pass,expected,"P={p:#x}");
        let w=weighted_series(3,if residue==1 {2}else{-1});
        assert_eq!(pass as i128,scaled_sum(&w,3)<<5);
        println!("P={p:#x} total={total} pass={pass}");
    }
}
#[test] fn target_degree_series_difference_only(){
    // Counts divided by 256 fit i128; no degree-131 tables are built.
    let a=scaled_sum(&weighted_series(60,2),60);
    let b=scaled_sum(&weighted_series(60,-1),60);
    assert_eq!(a-b,2);assert!(b>0);
    println!("marked table counts / 256: {a}, {b}");
}
