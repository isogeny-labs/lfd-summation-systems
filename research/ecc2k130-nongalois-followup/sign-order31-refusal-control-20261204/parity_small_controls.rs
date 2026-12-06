// Deterministic scratch controls only; no frozen execution.
// rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings --test parity_small_controls.rs -o /tmp/parity-small
// timeout 90s /tmp/parity-small --nocapture --test-threads=1
type Poly = u32;
fn mul(mut a: Poly, mut b: Poly) -> Poly {
    let mut c=0;
    while b!=0 { if b&1!=0 {c^=a;} b>>=1; if b!=0 {a<<=1;} }
    c
}
fn carry(s:&[usize], b:usize)->Vec<Vec<bool>> {
    assert!([1,2,4].contains(&b));
    if s.is_empty(){return vec![];}
    let lo=*s.iter().min().unwrap()*b;
    let hi=*s.iter().max().unwrap()*b;
    assert!(hi-lo+1<=13);
    (lo..=hi).map(|c|(lo..=hi).map(|d|2*d>=c && s.iter().any(|&e|b*e==2*d-c)).collect()).collect()
}
// Sign-free permutation subset DP over F2[T], not trace inference.
fn det(a:&[Vec<bool>])->Poly {
    let n=a.len();
    assert!(n<=13 && a.iter().all(|row|row.len()==n));
    let mut dp=vec![0u32;1usize<<n]; dp[0]=1;
    for mask in 0..(1usize<<n)-1 {
        let i=mask.count_ones() as usize;
        for j in 0..n { if mask&(1<<j)==0 {
            let entry=(i==j) as u32 | ((a[i][j] as u32)<<1);
            let v=mul(dp[mask],entry);
            dp[mask|(1<<j)]^=v;
        }}
    }
    dp[(1<<n)-1]
}
fn scc_det(a:&[Vec<bool>])->(Poly,usize) {
    let n=a.len(); let mut reach=a.to_vec();
    for (i,row) in reach.iter_mut().enumerate(){row[i]=true;}
    for k in 0..n {for i in 0..n {for j in 0..n {
        let linked=reach[i][k]&&reach[k][j]; reach[i][j]|=linked;
    }}}
    let mut seen=vec![false;n]; let mut prod=1; let mut max_cyclic=0;
    for i in 0..n {
        if seen[i]{continue;}
        let block:Vec<_>=(0..n).filter(|&j|reach[i][j]&&reach[j][i]).collect();
        for &j in &block {assert!(!seen[j]);seen[j]=true;}
        if block.len()>1||a[i][i]{max_cyclic=max_cyclic.max(block.len());}
        let sub:Vec<Vec<bool>>=block.iter().map(|&j|block.iter().map(|&k|a[j][k]).collect()).collect();
        prod=mul(prod,det(&sub));
    }
    assert!(seen.iter().all(|&x|x)); (prod,max_cyclic)
}
fn gf_mul(mut a:u32,mut b:u32,m:u32,q:u32)->u32 {
    let mut c=0;
    while b!=0 {if b&1!=0{c^=a;} b>>=1;a<<=1;if a&q!=0{a^=m;}}
    c
}
fn eval(s:&[usize],x:u32,m:u32,q:u32)->u32 {
    s.iter().fold(0,|v,&e|v^(0..e).fold(1,|a,_|gf_mul(a,x,m,q)))
}
fn inv(p:Poly)->Poly {
    assert_eq!(p&1,1);let mut q=1;
    for i in 1..=4{if mul(p,q)&(1<<i)!=0{q^=1<<i;}}
    q
}
fn euler(counts:[i32;4])->(Poly,[i32;4]){
    let mut e=[0i32;4];
    for m in 1..=4 {
        let mut c=counts[m-1];
        for d in 1..m{if m%d==0{c-=d as i32*e[d-1];}}
        assert_eq!(c%m as i32,0);e[m-1]=c/m as i32;
    }
    let mut out=1;
    for d in 1..=4{
        let f=1|(1<<d);
        for _ in 0..e[d-1].unsigned_abs(){
            let a=if e[d-1]<0{f}else{(0..=4/d).fold(0,|p,j|p|(1<<(j*d)))};
            out=mul(out,a)&31;
        }
    }
    (out,e)
}
fn affine(s:&[usize])->Poly{
    // Empty subset determinants cancel between the two zero strata.
    // Full equation determinant has exponent -1 for r=1? Check signs:
    // -(-1)^(1+1)=-1, and r=0 yields +1.
    let restricted=if s.contains(&0){3}else{1};
    mul(inv(det(&carry(s,1))),restricted)&31
}
#[test]
fn matched_carry_scc(){
    let supports:[&[usize];6]=[&[],&[0],&[0,1],&[0,1,2],&[2,3],&[0,1,3]];
    for (id,s) in supports.iter().enumerate(){
        let base=det(&carry(s,1));
        for scale in [1,2,4]{
            let a=carry(s,scale);let dense=det(&a);let (block,k)=scc_det(&a);
            assert_eq!(dense,base);assert_eq!(dense,block);
            println!("support={id},scale={scale},n={},k={k},det={dense:#x}",a.len());
        }
    }
    assert_eq!(det(&carry(&[],1)),1);assert_eq!(det(&carry(&[0],1)),3);
    assert_eq!(det(&carry(&[0,1],1)),5);assert_eq!(det(&carry(&[2,3],1)),5);
}
#[test]
fn matched_signed_euler(){
    let sets:[&[usize];4]=[&[1,2],&[0,1,2],&[1],&[0,1,3]];
    let mut counts=[0i32;4];
    for (i,&m) in [3,7,11,19].iter().enumerate(){
        let q=1u32<<(i+1);
        let n:Vec<i32>=sets.iter().map(|s|(0..q).filter(|&x|eval(s,x,m,q)==0).count() as i32).collect();
        counts[i]=n[0]-n[1]-n[2]+n[3];
        println!("m={},counts={n:?},signed={}",i+1,counts[i]);
    }
    assert_eq!(counts,[1,-1,4,-1]);let (expected,e)=euler(counts);
    assert_eq!(e,[1,-1,1,0]);assert_eq!(expected,0b11011);
    let rows:Vec<_>=sets.iter().map(|s|affine(s)).collect();
    let product=mul(mul(rows[0],rows[3]),mul(inv(rows[1]),inv(rows[2])))&31;
    assert_eq!(product,expected);
}
#[test]
fn free_and_dependent(){
    let f=det(&carry(&[0,1],1));assert_eq!(mul(f,inv(f))&31,1);
    let a:Vec<Vec<bool>>=(0..4i32).map(|c|(0..4i32).map(|d|{
        let x=2*(d&1)-(c&1);let v=2*(d>>1)-(c>>1);
        (x,v)==(1,0)||(x,v)==(0,1)
    }).collect()).collect();
    assert_eq!(det(&a),5);assert_eq!(det(&carry(&[1],1)),3);
    assert_ne!(mul(det(&a),inv(3))&31,1);
}
