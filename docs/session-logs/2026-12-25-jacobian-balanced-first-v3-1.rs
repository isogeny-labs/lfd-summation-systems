// LFD-ECC2K130-JACOBIAN: V3 exact outward-rounded spectral filter.
// Includes immutable V2 controls and index; same first row, first A, v=8,p=2.
// Rust 1.85.1, std only. No RNG. Run with --test-threads=1 under existing caps.
// No determinant, lattice or geometric inference. An ambiguous interval is retained.
include!("2026-12-23-jacobian-balanced-first-v2.rs");

const SCALE:i128=1_000_000_000;
type Iv=(i128,i128);
fn add(a:Iv,b:Iv)->Iv {(a.0+b.0,a.1+b.1)}
fn neg(a:Iv)->Iv {(-a.1,-a.0)}
fn sub(a:Iv,b:Iv)->Iv {add(a,neg(b))}
fn mul_int(a:Iv,k:i128)->Iv {
    if k>=0 {(a.0*k,a.1*k)} else {(a.1*k,a.0*k)}
}
fn ceil_pos(n:i128,d:i128)->i128 {assert!(n>=0&&d>0);n/d+if n%d!=0{1}else{0}}
fn positive_mul_div(a:Iv,b:Iv,d:i128)->Iv {
    assert!(a.0>=0&&b.0>=0&&a.1>=a.0&&b.1>=b.0&&d>0);
    (a.0*b.0/d,ceil_pos(a.1*b.1,d))
}
fn product(a:Iv,b:Iv)->Iv {
    let z=[a.0*b.0,a.0*b.1,a.1*b.0,a.1*b.1];
    let lo=*z.iter().min().unwrap();let hi=*z.iter().max().unwrap();
    (lo.div_euclid(SCALE),-(-hi).div_euclid(SCALE))
}
// atan(1/q): n=0..terms-1, next omitted term bounds alternating remainder.
fn atan_inv(q:i128,terms:u32)->Iv {
    let mut a=(0,0);
    for n in 0..=terms {
        let den=(2*n+1) as i128*q.pow(2*n+1);
        let v=(SCALE/den,ceil_pos(SCALE,den));
        if n==terms {
            return if n%2==0 {add(a,(0,v.1))} else {add(a,(-v.1,0))};
        }
        a=if n%2==0 {add(a,v)} else {sub(a,v)};
    }
    unreachable!()
}
fn pi_bounds()->Iv {
    // Machin identity: pi=16 atan(1/5)-4 atan(1/239).
    let p=sub(mul_int(atan_inv(5,8),16),mul_int(atan_inv(239,4),4));
    assert!(3*SCALE<p.0&&p.0<=p.1&&p.1<4*SCALE);
    p
}
fn sqrt7()->Iv {
    let (l,h)=(2_645_751_311i128,2_645_751_312i128);
    assert!(l*l<7*SCALE*SCALE&&h*h>7*SCALE*SCALE);
    (l,h)
}
// x in [0,pi]; alternating Taylor sum 0..11, remainder in [0,t_12].
fn trig(x:Iv,sine:bool)->Iv {
    let x2=positive_mul_div(x,x,SCALE);
    let mut term=if sine{x}else{(SCALE,SCALE)};
    let mut sum=(0,0);
    for n in 0..12i128 {
        sum=if n%2==0{add(sum,term)}else{sub(sum,term)};
        let k=2*n+if sine{2}else{1};
        term=positive_mul_div(term,x2,SCALE*k*(k+1));
    }
    add(sum,(0,term.1))
}
fn trig_table()->Vec<(Iv,Iv)> {
    let p=pi_bounds();
    (0..131i128).map(|r|{
        let j=r.min(131-r);
        let x=(2*j*p.0/131,ceil_pos(2*j*p.1,131));
        let c=trig(x,false);
        let s=trig(x,true);
        (c,if r<=65{s}else{neg(s)})
    }).collect()
}
fn representative(y:i32)->i32 {
    (1..=65).find(|&j|m(j*j)==y).expect("quadratic residue")
}
struct Frame {a:Iv,b:Iv,real:Vec<Iv>}
fn frames(roots:&[i32],s:&[i32],a:&[i32],d:&[i32])->Vec<Frame> {
    let t=trig_table();
    (1..=65).map(|l|{
        let mut real=(3*SCALE,3*SCALE);
        let mut imag=(0,0);
        for &r in roots {
            imag=add(imag,t[m(l*r) as usize].1);
        }
        for &y in s {
            let j=representative(y);
            real=add(real,mul_int(t[m(l*j) as usize].0,if a.contains(&y){1}else{-1}));
        }
        Frame {a:real,b:product(imag,sqrt7()),real:d.iter().map(|&y|
            mul_int(t[m(l*representative(y)) as usize].0,2)).collect()}
    }).collect()
}
fn mask_sum(mut mask:u64,real:&[Iv])->Iv {
    let mut sum=(0,0);
    while mask!=0 {
        let j=mask.trailing_zeros() as usize;
        sum=add(sum,real[j]);mask &= mask-1;
    }
    sum
}
fn pair(f:&Frame,u:u64,v:u64)->(Iv,Iv) {
    let a=add(f.a,sub(mask_sum(u,&f.real),mask_sum(v,&f.real)));
    (add(a,f.b),sub(a,f.b))
}
// 0 = certified reject, 1 = certified positive, 2 = retained undecided.
fn classify(fs:&[Frame],u:u64,v:u64)->u8 {
    let mut uncertain=false;
    for f in fs {
        let (x,y)=pair(f,u,v);
        if x.1<=0||y.1<=0{return 0;}
        if x.0<=0||y.0<=0{uncertain=true;}
    }
    if uncertain{2}else{1}
}
fn mask_for(d:&[i32],ys:&[i32])->u64 {
    ys.iter().fold(0,|v,y|v|(1u64<<d.iter().position(|z|z==y).unwrap()))
}
#[test]
fn v3_full_first_a_spectral_filter() {
    assert_eq!(CSV.lines().next(),Some(ROW));
    assert_eq!(CSV.lines().filter(|x|x.starts_with("support,")).count(),317);
    assert_eq!(CSV.lines().last(),Some("complete,triples=349440,cubics=2248091,normalized=317,censors=0"));
    let roots=[53,82,94,95,97,116,118];
    for &r in &roots {assert_eq!(signed_poly([0,43,69],r),0);}
    for j in [1,3,5,7] {assert_eq!(m(roots.iter().map(|&r|pow(r,j)).sum()),if j==7{124}else{0});}
    let mut s:Vec<i32>=roots.iter().map(|&r|m(r*r)).collect();s.sort_unstable();s.dedup();
    assert_eq!(s,[38,43,58,59,94,108,117]);
    let a=&s[..2];
    let mut d:Vec<i32>=(1..=65).map(|j|m(j*j)).filter(|y|!s.contains(y)).collect();
    d.sort_unstable();d.dedup();assert_eq!(d.len(),58);
    let t=std::array::from_fn(|i|m(66*key(&s)[i]-key(a)[i]));
    assert_eq!(t,[112,72,59]);
    let fs=frames(&roots,&s,a,&d);
    assert_eq!(fs.len(),65);
    let tab=trig_table();
    assert_eq!(tab[0],((SCALE,SCALE),(0,0)));
    assert_eq!(tab[1].0,tab[130].0);assert_eq!(tab[1].1,neg(tab[130].1));
    let control=Frame{a:(3*SCALE,3*SCALE),b:(0,0),real:vec![]};
    assert_eq!(classify(&[control],0,0),1);
    let ambiguous=Frame{a:(-1,1),b:(0,0),real:vec![]};
    assert_eq!(classify(&[ambiguous],0,0),2);
    let u0=mask_for(&d,&[7,20,33,77]);let v0=mask_for(&d,&[16,49,109,113]);
    validate(&s,a,&d,u0,v0,t);
    assert!(pair(&fs[0],u0,v0).0.1 < -3*SCALE/4);
    assert_eq!(classify(&fs,u0,v0),0);
    let rows=table(&d);assert_eq!(rows.len(),424270);
    let (keys,max_bucket)=audit_buckets(&rows);assert_eq!((keys,max_bucket),(395092,4));
    let(mut scanned,mut checks,mut overlaps,mut matches)=(0usize,0usize,0usize,0usize);
    let mut counts=[0usize;3];let mut known=0;
    for &(k,u) in &rows {
        scanned+=1;
        // Unlike V2, never stop after the first disjoint member; all completions count.
        for &(_,v) in bucket(&rows,pack(minus(unpack(k),t))) {
            checks+=1;
            if u&v!=0{overlaps+=1;continue;}
            matches+=1;
            let status=classify(&fs,u,v);
            counts[status as usize]+=1;
            if (u,v)==(u0,v0){known+=1;assert_eq!(status,0);}
            if status!=0 {
                validate(&s,a,&d,u,v,t);
                println!("retained,status={},positive_mask={:016x},negative_mask={:016x}",status,u,v);
            }
        }
    }
    assert_eq!(scanned,424270);assert_eq!(known,1);
    assert!(checks<=max_bucket*scanned);
    assert_eq!(checks,overlaps+matches);assert_eq!(matches,counts.iter().sum::<usize>());
    println!("terminal,v3,scanned={},checks={},overlaps={},matches={},rejected={},positive={},undecided={},censors=0",scanned,checks,overlaps,matches,counts[0],counts[1],counts[2]);
}
