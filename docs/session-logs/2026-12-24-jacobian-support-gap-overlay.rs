// LFD-ECC2K130-JACOBIAN: separate affinity/entropy-gap overlay.
// Rust 1.85.1; preparation only, uncompiled/unexecuted.
// Do not execute until V3 and both original panel/overlay terminal receipts
// are accepted and the authorized self-hosted runner is available.
include!("2026-12-24-jacobian-support-moment-overlay.rs");

fn gap_cut(m:i128,s:i128,t:i128)->bool {
    assert!(t==866 || t==994);
    assert!(m>0 && m%8==2 && s>=0 && s%2==0);
    assert!(m<=14i128.pow(4) && s<=14i128.pow(6));
    assert!(14*s>=m*m);
    if m<=t { return true; }
    // Here m>=874, inside the proved 1/8 minorant domain m>=810.
    // Bounds above imply both cross-products <2^90, hence fit i128.
    t*(7*m*m+14*s).pow(2)>=64*m.pow(5)
}

fn incremental_class(m:i128,s:i128)->(usize,usize) {
    let baseline=overlay_class(m,s);
    let affinity=gap_cut(m,s,866);
    let entropy=gap_cut(m,s,994);
    assert!(!affinity || entropy);
    assert!(baseline==5 || affinity);
    let class=if baseline!=5 {0}
        else if affinity {if m<=866 {1} else {2}}
        else if entropy {if m<=994 {3} else {4}}
        else {5};
    (baseline,class)
}

#[test]
fn gap_controls() {
    for (i,expected) in [(0,570),(1,514),(2,586)] {
        let (_,r)=row(CSV.lines().nth(i).unwrap());
        let h=direct(&r);
        let f=signed_terms(&r);
        let g=cube_ordered(&f);
        assert_eq!(g,cube_factored(&f,&h));
        let m=moment(&h,7);
        assert_eq!(m,expected);
        assert_eq!(incremental_class(m,sixth(&g)),(0,0));
    }
    // Hypothetical moment pairs, NOT observations of realizable supports.
    assert_eq!(incremental_class(866,53570),(5,1));
    assert_eq!(incremental_class(874,54564),(5,3));
    assert_eq!(incremental_class(994,70574),(5,3));
    assert_eq!(incremental_class(1002,74018),(5,5));
    assert_eq!(incremental_class(1002,74020),(5,4));
    assert!(std::panic::catch_unwind(||gap_cut(1002,0,994)).is_err());
}

#[test]
fn gap_panel() {
    let labels=["existing_overlay","affinity_threshold","affinity_sixth",
        "entropy_threshold","entropy_sixth","retained"];
    let mut counts=[0usize;6];
    let mut old_counts=[0usize;6];
    let mut keys=BTreeSet::new();
    let mut supports=BTreeSet::new();
    let mut lines=CSV.lines();
    let mut lifts=0usize;
    for i in 0..317 {
        let line=lines.next().expect("missing frozen row");
        let (c,r)=row(line);
        assert!(keys.insert(c) && supports.insert(r.clone()));
        let h=direct(&r);
        assert_eq!(h,unordered(&r));
        let f=signed_terms(&r);
        let g=cube_ordered(&f);
        assert_eq!(g,cube_factored(&f,&h));
        let (m,s)=(moment(&h,7),sixth(&g));
        let (old,class)=incremental_class(m,s);
        for a in 1..Q {
            let rs:Vec<_>=r.iter().map(|&v|v*a%Q).collect();
            let hh=direct(&rs);
            let gg=cube_factored(&signed_terms(&rs),&hh);
            for t in 0..Q {
                assert_eq!(hh[t*a%Q],h[t]);
                assert_eq!(gg[t*a%Q],g[t]);
            }
            assert_eq!(incremental_class(moment(&hh,7),sixth(&gg)),(old,class));
            lifts+=1;
        }
        old_counts[old]+=1;
        counts[class]+=1;
        println!("gap,{},{},{},{},{},{},{},{},{}",i+1,c[0],c[1],c[2],
            line.rsplit(',').next().unwrap(),m,s,old,labels[class]);
    }
    assert_eq!(lines.next(),Some(END)); assert_eq!(lines.next(),None);
    assert_eq!(keys.len(),317); assert_eq!(supports.len(),317);
    assert_eq!(lifts,41_210);
    assert_eq!(old_counts.iter().sum::<usize>(),317);
    assert_eq!(counts.iter().sum::<usize>(),317);
    assert_eq!(counts[0],317-old_counts[5]);
    assert_eq!(counts[1..].iter().sum::<usize>(),old_counts[5]);
    println!("terminal,gap_baseline,norm1={},inherited_norm={},threshold_802={},sixth_1_over_9={},sixth_1_over_8_extra={},retained={}",
        old_counts[0],old_counts[1],old_counts[2],old_counts[3],old_counts[4],old_counts[5]);
    println!("terminal,gap_panel,normalized=317,lifts={lifts},existing_overlay={},affinity_threshold={},affinity_sixth={},entropy_threshold={},entropy_sixth={},retained={},censors=0",
        counts[0],counts[1],counts[2],counts[3],counts[4],counts[5]);
}
