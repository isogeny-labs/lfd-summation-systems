// LFD-ECC2K130-JACOBIAN, deterministic fourth-moment panel, Rust 1.85.1.
// Source preparation only: uncompiled and unexecuted at publication.
// Exact frozen normalized rows; no change to the V3 experiment.
use std::collections::BTreeSet;
const Q: usize = 131;
const CSV: &str = include_str!("2026-12-22-jacobian-normalized-e7-supports.csv");
const END: &str = "complete,triples=349440,cubics=2248091,normalized=317,censors=0";
const FIRST: &str = "support,0,43,69,53:82:94:95:97:116:118";
const SECOND: &str = "support,0,64,127,10:30:35:44:45:104:125";

fn power(r: usize, k: usize) -> usize {
    (0..k).fold(1, |x, _| x*r%Q)
}
fn row(s: &str) -> ([usize;3], Vec<usize>) {
    let fields: Vec<_> = s.split(',').collect();
    assert_eq!(fields.len(),5);
    assert_eq!(fields[0],"support");
    let c: [usize;3] = [fields[1].parse().unwrap(),fields[2].parse().unwrap(),fields[3].parse().unwrap()];
    assert!(c.iter().all(|&v|v<Q));
    let roots: Vec<usize> = fields[4].split(':').map(|v|v.parse().unwrap()).collect();
    assert_eq!(roots.len(),7);
    assert!(roots.windows(2).all(|w|w[0]<w[1]));
    assert!(roots.iter().all(|&r|r>0 && r<Q));
    let squares: BTreeSet<_> = roots.iter().map(|&r|r*r%Q).collect();
    assert_eq!(squares.len(),7);
    for &r in &roots {
        assert_eq!((power(r,7)+c[2]*power(r,5)+c[1]*power(r,3)+c[0]*r+1)%Q,0);
    }
    for k in [1,3,5,7] {
        assert_eq!(roots.iter().map(|&r|power(r,k)).sum::<usize>()%Q,if k==7 {Q-7} else {0});
    }
    (c,roots)
}
// Sparse direct ordered convolution; independent of unordered sum/difference table.
fn direct(roots: &[usize]) -> [i64;Q] {
    let mut signed = Vec::new();
    let mut occupied = BTreeSet::new();
    for &r in roots {
        assert!(r>0 && r<Q && occupied.insert(r) && occupied.insert(Q-r));
        signed.push((r,1i64)); signed.push((Q-r,-1i64));
    }
    let mut h = [0i64;Q];
    for &(r,a) in &signed { for &(s,b) in &signed { h[(r+s)%Q]+=a*b; } }
    h
}
fn unordered(roots: &[usize]) -> [i64;Q] {
    let mut h = [0i64;Q]; h[0]=-2*roots.len() as i64;
    for (i,&r) in roots.iter().enumerate() {
        let d=2*r%Q;
        assert_ne!(d,0);
        h[d]+=1; h[Q-d]+=1;
        for &s in &roots[i+1..] {
            let t=(r+s)%Q; let u=(r+Q-s)%Q;
            assert!(t!=0 && u!=0);
            h[t]+=2; h[Q-t]+=2; h[u]-=2; h[Q-u]-=2;
        }
    }
    h
}
fn moment(h: &[i64;Q], e: usize) -> i128 {
    assert_eq!(h[0],-2*e as i64);
    assert_eq!(h.iter().sum::<i64>(),0);
    for t in 1..Q { assert_eq!(h[t],h[Q-t]); }
    assert_eq!(h[1..=65].iter().filter(|v|**v%2!=0).count(),e);
    let m=h.iter().map(|&x|(x as i128).pow(2)).sum::<i128>();
    assert_eq!(m%8,(4*(e as i128).pow(2)+2*e as i128)%8);
    m
}
fn cut(m:i128) -> (bool,bool) {
    assert!(m>0 && m%2==0);
    let num=131i128.pow(2)*7*7i128.pow(3);
    assert_eq!(num,41_203_561);
    (4*num>2*m*137_549,4*num>2*m*103_749)
}

#[test]
fn panel() {
    let mut lines=CSV.lines();
    let mut keys=BTreeSet::new(); let mut supports=BTreeSet::new();
    let mut hist=std::collections::BTreeMap::<i128,usize>::new();
    let mut norm1=0usize; let mut extra=0usize; let mut retained=0usize; let mut lifts=0usize;
    for i in 0..317 {
        let s=lines.next().expect("missing support");
        if i==0 { assert_eq!(s,FIRST); }
        if i==1 { assert_eq!(s,SECOND); }
        let (c,roots)=row(s);
        assert!(keys.insert(c) && supports.insert(roots.clone()));
        let h=direct(&roots); assert_eq!(h,unordered(&roots));
        let m=moment(&h,7); assert_eq!(m%8,2);
        if i==0 { assert_eq!(m,570); }
        if i==1 { assert_eq!(m,514); }
        for a in 1..Q {
            let rs:Vec<_>=roots.iter().map(|&r|r*a%Q).collect();
            let g=direct(&rs);
            assert_eq!(g,unordered(&rs));
            assert_eq!(moment(&g,7),m);
            for t in 0..Q { assert_eq!(g[t*a%Q],h[t]); }
            lifts+=1;
        }
        let (one,three)=cut(m); assert!(!one||three);
        let status=if one {norm1+=1;"norm1"} else if three {extra+=1;"inherited_norm"} else {retained+=1;"retained"};
        *hist.entry(m).or_default()+=1;
        println!("row,{},{},{},{},{},{},{}",i+1,c[0],c[1],c[2],s.rsplit(',').next().unwrap(),m,status);
    }
    assert_eq!(lines.next(),Some(END)); assert_eq!(lines.next(),None);
    assert_eq!(keys.len(),317); assert_eq!(supports.len(),317);
    assert_eq!(lifts,41_210); assert_eq!(norm1+extra+retained,317);
    assert_eq!(hist.values().sum::<usize>(),317);
    for (m,n) in hist { println!("hist,{m},{n}"); }
    println!("terminal,fourth_moment_panel,normalized=317,lifts={lifts},norm1={norm1},inherited_extra={extra},retained={retained},censors=0");
}
#[test]
fn matched_controls() {
    let (_,r)=row(FIRST); let h=direct(&r); assert_eq!(h,unordered(&r)); assert_eq!(moment(&h,7),570);
    let (_,r)=row(SECOND); let h=direct(&r); assert_eq!(h,unordered(&r)); assert_eq!(moment(&h,7),514);
    let h=direct(&[1]); assert_eq!(h,unordered(&[1])); assert_eq!(moment(&h,1),6);
    let r=[1,2,3,4,5,6,7]; let h=direct(&r); assert_eq!(h,unordered(&r)); assert!(moment(&h,7)>=888);
    assert_eq!(cut(moment(&h,7)),(false,false));
    for (m,outcome) in [(594,(true,true)),(598,(true,true)),(600,(false,true)),(602,(false,true)),(794,(false,true)),(796,(false,false)),(802,(false,false))] {
        assert_eq!(cut(m),outcome);
    }
    assert!(std::panic::catch_unwind(||row("support,0,69,43,53:82:94:95:97:116:118")).is_err());
    assert!(std::panic::catch_unwind(||row("support,0,43,69,53:53:94:95:97:116:118")).is_err());
    assert!(std::panic::catch_unwind(||direct(&[1,130])).is_err());
}
