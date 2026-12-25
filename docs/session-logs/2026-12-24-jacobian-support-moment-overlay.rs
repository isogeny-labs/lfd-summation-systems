// LFD-ECC2K130-JACOBIAN: separate support-moment overlay, Rust 1.85.1.
// Prepared only; uncompiled/unexecuted. Do not run until original panel
// has a complete accepted terminal receipt and runner admission is available.
// Reuse immutable parser and two fourth-moment convolutions.
include!("2026-12-24-jacobian-support-fourth-moment-panel.rs");

fn signed_terms(roots: &[usize]) -> Vec<(usize,i64)> {
    let mut seen = BTreeSet::new();
    let mut f = Vec::new();
    for &r in roots {
        assert!(r > 0 && r < Q && seen.insert(r) && seen.insert(Q-r));
        f.push((r,1)); f.push((Q-r,-1));
    }
    f
}
fn cube_ordered(f: &[(usize,i64)]) -> [i64;Q] {
    let mut g=[0i64;Q];
    for &(r,a) in f { for &(s,b) in f { for &(t,c) in f {
        g[(r+s+t)%Q] += a*b*c;
    }}}
    g
}
fn cube_factored(f: &[(usize,i64)], h: &[i64;Q]) -> [i64;Q] {
    let mut g=[0i64;Q];
    for (t,&v) in h.iter().enumerate() {
        for &(r,a) in f { g[(t+r)%Q] += a*v; }
    }
    g
}
fn sixth(g: &[i64;Q]) -> i128 {
    assert_eq!(g[0],0);
    for t in 1..Q { assert_eq!(g[t],-g[Q-t]); }
    let s=g.iter().map(|&v|i128::from(v).pow(2)).sum::<i128>();
    let neg_ct=- (0..Q).map(|t|i128::from(g[t])*i128::from(g[(Q-t)%Q])).sum::<i128>();
    assert_eq!(s,neg_ct);
    assert_eq!(s%2,0);
    s
}
fn sixth_predicate(m:i128,s:i128,k:i128)->bool {
    assert!(m>802 && m%8==2 && s>=0 && s%2==0);
    assert!(m<=14i128.pow(4) && s<=14i128.pow(6));
    assert!(14*s>=m*m);
    assert!(k==8 || k==9);
    802*((k-1)*m*m+14*s).pow(2)>=k*k*m.pow(5)
}
fn overlay_class(m:i128,s:i128)->usize {
    assert!(m>0 && m%8==2 && s>=0 && s%2==0);
    assert!(14*s>=m*m);
    let (one,old)=cut(m);
    if one {0}
    else if old {1}
    else if m<=802 {2}
    else if sixth_predicate(m,s,9) {
        assert!(sixth_predicate(m,s,8));
        3
    }
    else if sixth_predicate(m,s,8) {4}
    else {5}
}
#[test]
fn overlay_controls() {
    let f=signed_terms(&[1]); let h=direct(&[1]);
    let g=cube_ordered(&f); assert_eq!(g,cube_factored(&f,&h));
    assert_eq!(sixth(&g),20);
    for (i,expected) in [(0,570),(1,514),(2,586)] {
        let (_,r)=row(CSV.lines().nth(i).unwrap());
        let h=direct(&r); let f=signed_terms(&r);
        let g=cube_ordered(&f); assert_eq!(g,cube_factored(&f,&h));
        let m=moment(&h,7); let s=sixth(&g);
        assert_eq!(m,expected);
        assert_eq!(overlay_class(m,s),0);
    }
    // Hypothetical integer moment pair, not a measured frozen row.
    assert!(!sixth_predicate(810,48740,9));
    assert!(sixth_predicate(810,48740,8));
    assert_eq!(overlay_class(810,48740),4);
    assert_eq!(overlay_class(810,49208),3);
    assert_eq!(overlay_class(810,46866),5);
    assert_eq!(overlay_class(802,45944),2);
}
#[test]
fn overlay_panel() {
    let labels=["norm1","inherited_norm","threshold_802","sixth_1_over_9","sixth_1_over_8_extra","retained"];
    let mut count=[0usize;6]; let mut keys=BTreeSet::new();
    let mut supports=BTreeSet::new(); let mut lines=CSV.lines();
    let mut lift_checks=0usize;
    for i in 0..317 {
        let line=lines.next().expect("missing frozen row");
        let (c,r)=row(line);
        assert!(keys.insert(c) && supports.insert(r.clone()));
        let h=direct(&r); assert_eq!(h,unordered(&r));
        let m=moment(&h,7); let f=signed_terms(&r);
        let g=cube_ordered(&f); assert_eq!(g,cube_factored(&f,&h));
        let s=sixth(&g); assert!(14*s>=m*m);
        for a in 1..Q {
            let rs:Vec<_>=r.iter().map(|&v|v*a%Q).collect();
            let ff=signed_terms(&rs); let hh=direct(&rs);
            let gg=cube_factored(&ff,&hh);
            for t in 0..Q { assert_eq!(hh[t*a%Q],h[t]); assert_eq!(gg[t*a%Q],g[t]); }
            assert_eq!(sixth(&gg),s); lift_checks+=1;
        }
        let class=overlay_class(m,s);
        count[class]+=1;
        println!("overlay,{},{},{},{},{},{},{},{}",i+1,c[0],c[1],c[2],
            line.rsplit(',').next().unwrap(),m,s,labels[class]);
    }
    assert_eq!(lines.next(),Some(END)); assert_eq!(lines.next(),None);
    assert_eq!(keys.len(),317); assert_eq!(supports.len(),317);
    assert_eq!(lift_checks,41_210); assert_eq!(count.iter().sum::<usize>(),317);
    println!("terminal,moment_overlay,normalized=317,lifts={lift_checks},norm1={},inherited_norm={},threshold_802={},sixth_1_over_9={},sixth_1_over_8_extra={},retained={},censors=0",
        count[0],count[1],count[2],count[3],count[4],count[5]);
}
