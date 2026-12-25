// LFD-ECC2K130-JACOBIAN: first pinned balanced real completion, V2.
// V1 incorrectly reversed constant/quadratic cubic coefficients. Frozen CSV and treatment unchanged.
// Rust 1.85.1, std only, deterministic, no RNG. No geometry or spectral test.
const Q: i32 = 131;
const CSV: &str = include_str!("2026-12-22-jacobian-normalized-e7-supports.csv");
const ROW: &str = "support,0,43,69,53:82:94:95:97:116:118";
type Key = [i32; 3];
type Record = (u32, u64);

fn m(x:i32)->i32 { x.rem_euclid(Q) }
fn pow(x:i32,n:usize)->i32 { (0..n).fold(1, |a,_| m(a*x)) }
// Producer CSV order is constant, linear, quadratic (monic cubic).
fn signed_poly(c:[i32;3],r:i32)->i32 {
    let y=m(r*r);
    let h=m(m(m(y+c[2])*y+c[1])*y+c[0]);
    m(r*h+1)
}
fn key(xs:&[i32])->Key {
    let mut k=[0;3];
    for &x in xs { for j in 0..3 { k[j]=m(k[j]+pow(x,j+1)); } }
    k
}
fn pack(k:Key)->u32 { (k[0]+Q*k[1]+Q*Q*k[2]) as u32 }
fn unpack(k:u32)->Key { let n=k as i32; [n%Q,(n/Q)%Q,n/(Q*Q)] }
fn minus(a:Key,b:Key)->Key { std::array::from_fn(|i| m(a[i]-b[i])) }
fn bucket(table:&[Record],k:u32)->&[Record] {
    let l=table.partition_point(|x|x.0<k);
    let h=table.partition_point(|x|x.0<=k);
    &table[l..h]
}
fn disjoint(bucket:&[Record],mask:u64)->(Option<u64>,usize) {
    let mut checks=0;
    for &(_,v) in bucket.iter().take(5) {
        checks+=1;
        if mask&v==0 { return (Some(v),checks); }
    }
    (None,checks)
}
fn values(d:&[i32],mask:u64)->Vec<i32> {
    d.iter().enumerate().filter_map(|(i,&y)|((mask>>i)&1==1).then_some(y)).collect()
}
fn table(d:&[i32])->Vec<Record> {
    assert!(d.len()<=64);
    let n=d.len();
    let mut rows=Vec::with_capacity(n*(n-1)*(n-2)*(n-3)/24);
    let keys:Vec<Key>=d.iter().map(|&y|key(&[y])).collect();
    for a in 0..n { for b in a+1..n { for c in b+1..n { for e in c+1..n {
        let k=std::array::from_fn(|i|m(keys[a][i]+keys[b][i]+keys[c][i]+keys[e][i]));
        rows.push((pack(k),(1u64<<a)|(1u64<<b)|(1u64<<c)|(1u64<<e)));
    }}}}
    rows.sort_unstable();
    rows
}
// Check all buckets, not just those hit by the selected target.
fn audit_buckets(rows:&[Record])->(usize,usize) {
    let(mut i,mut count,mut max)=(0,0,0);
    while i<rows.len() {
        let k=rows[i].0;
        let(mut used,mut len)=(0u64,0usize);
        while i<rows.len() && rows[i].0==k {
            let v=rows[i].1;
            assert_eq!(v.count_ones(),4);
            assert_eq!(used&v,0,"equal-key masks overlap or repeat");
            used|=v; len+=1; i+=1;
        }
        assert!(len<=14); count+=1; max=max.max(len);
    }
    (count,max)
}
fn validate(s:&[i32],a:&[i32],d:&[i32],u:u64,v:u64,t:Key) {
    assert_eq!(u&v,0);
    assert_eq!((u.count_ones(),v.count_ones()),(4,4));
    let pos=values(d,u); let neg=values(d,v);
    assert_eq!((pos.len(),neg.len()),(4,4));
    assert_eq!(minus(key(&pos),key(&neg)),t);
    let mut c=[0i32;131];
    for &y in s { c[y as usize]=if a.contains(&y){1}else{-1}; }
    for &y in &pos { assert_eq!(c[y as usize],0); c[y as usize]=2; }
    for &y in &neg { assert_eq!(c[y as usize],0); c[y as usize]=-2; }
    assert_eq!(c.iter().sum::<i32>(),-3);
    assert_eq!(c.iter().map(|x|x*x).sum::<i32>(),39);
    assert_eq!(c.iter().filter(|&&x|x==1).count(),2);
    assert_eq!(c.iter().filter(|&&x|x == -1).count(),5);
    assert_eq!(c.iter().filter(|&&x|x==2).count(),4);
    assert_eq!(c.iter().filter(|&&x|x == -2).count(),4);
    for l in 1..=3 {
        assert_eq!(m((1..131).map(|y|c[y]*pow(y as i32,l)).sum()),0);
    }
    println!("witness,pos={:?},neg={:?},row_sum=-3,energy=39,even_moments=0:0:0",pos,neg);
}

#[test]
fn matched_controls() {
    // Exact first-row positive and V1 reversed-column negative.
    assert_eq!(signed_poly([0,43,69],53),0);
    assert_eq!(signed_poly([69,43,0],53),51);
    let d=[1,2,5,8,10,13,16,17];
    let u=(1<<0)|(1<<3)|(1<<4)|(1<<7);
    let v=(1<<1)|(1<<2)|(1<<5)|(1<<6);
    let k=key(&values(&d,u));
    assert_eq!(k,[36,61,7]); assert_eq!(key(&values(&d,v)),k);
    assert_ne!(key(&[1,8,10,18]),k);
    let rows=table(&d);
    let b=bucket(&rows,pack(k));
    assert!(b.contains(&(pack(k),u))&&b.contains(&(pack(k),v)));
    assert_eq!(disjoint(&[(pack(k),u)],u),(None,1));
    assert_eq!(disjoint(&[(pack(k),u),(pack(k),v)],u),(Some(v),2));
    assert_eq!(disjoint(&[],u),(None,0));
    assert_eq!(disjoint(&[(0,1),(0,2),(0,4),(0,8),(0,16)],15),(Some(16),5));
    assert_eq!(unpack(pack([130,130,130])),[130,130,130]);
}

#[test]
fn first_row_first_a() {
    assert_eq!(CSV.lines().next(),Some(ROW));
    assert_eq!(CSV.lines().filter(|x|x.starts_with("support,")).count(),317);
    assert_eq!(CSV.lines().last(),Some("complete,triples=349440,cubics=2248091,normalized=317,censors=0"));
    let f:Vec<_>=ROW.split(',').collect();
    assert_eq!(f.len(),5); assert_eq!(f[0],"support");
    let c:[i32;3]=std::array::from_fn(|i| f[i+1].parse().unwrap());
    assert_eq!(c,[0,43,69]);
    let roots:Vec<i32>=f[4].split(':').map(|x|x.parse().unwrap()).collect();
    assert_eq!(roots.as_slice(),&[53,82,94,95,97,116,118]);
    for &r in &roots { assert_eq!(signed_poly(c,r),0); }
    for j in [1,3,5,7] { assert_eq!(m(roots.iter().map(|&r|pow(r,j)).sum()),if j==7{124}else{0}); }
    let mut s:Vec<i32>=roots.iter().map(|&r|m(r*r)).collect();
    s.sort_unstable(); s.dedup(); assert_eq!(s.len(),7);
    let a=&s[..2];
    let mut d:Vec<i32>=(1..=65).map(|j|m(j*j)).filter(|y|!s.contains(y)).collect();
    d.sort_unstable(); d.dedup(); assert_eq!(d.len(),58);
    let ks=key(&s); let ka=key(a);
    assert_eq!(s.as_slice(),&[38,43,58,59,94,108,117]);
    assert_eq!(a,&[38,43]);
    assert_eq!(ks,[124,49,64]); assert_eq!(ka,[81,18,104]);
    let t=std::array::from_fn(|i|m(66*ks[i]-ka[i]));
    assert_eq!(t,[112,72,59]);
    println!("input,row={},square_set={:?},A={:?},target={:?},v=8,p=2",ROW,s,a,t);
    let rows=table(&d); assert_eq!(rows.len(),424270);
    let (keys,max_bucket)=audit_buckets(&rows);
    println!("index,rows={},keys={},max_bucket={}",rows.len(),keys,max_bucket);
    let(mut scanned,mut checks)=(0usize,0usize);
    for &(k,u) in &rows {
        scanned+=1;
        let (v,c)=disjoint(bucket(&rows,pack(minus(unpack(k),t))),u);
        checks+=c;
        if let Some(v)=v {
            validate(&s,a,&d,u,v,t);
            println!("terminal,witness,scanned={},checks={},censors=0",scanned,checks);
            return;
        }
    }
    assert_eq!(scanned,424270); assert!(checks<=5*scanned);
    println!("terminal,exhausted_negative,scanned={},checks={},censors=0",scanned,checks);
}
