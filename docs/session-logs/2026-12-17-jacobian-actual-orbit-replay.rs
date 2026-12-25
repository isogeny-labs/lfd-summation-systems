// Frozen determinant-three actual geometric orbit control, not a target evaluator.
// rustc +1.85.1 --edition=2021 --test this_file.rs -o replay && ./replay --test-threads=1 --nocapture
// No RNG. Inherited field, elliptic points, and section data remain unchanged.
include!("2026-12-17-jacobian-degree-three-graph-replay.rs");

fn u(x:F,a:F,s:F)->F {mul(x,sq(x)^s^a)}
fn f2(x:F,a:F)->F {sq(x^a)}
fn d2(x:F,a:F,s:F)->F {1^mul(sq(x),sq(s))^mul(mul(a,s),x)^mul(sq(a),sq(x^s))}
fn scale(a:F,s:F)->F {div(mul(a,s),sq(s^a))}
fn pair_c(x:F,a:F,s:F)->F {mul(mul(scale(a,s),mul(x,x^s)),u(x,a,s))}

// Actual ratio of the graph section and the descended concentrated reference.
// Projective chord chart failures and poles remain None, not zero.
fn orbit_g(p:Pt,spt:Pt,l:[[F;3];3],i:usize,j:usize,a:F,s:F,b0:F)->Option<F>{
    let pp=add(p,spt);let pm=add(p,neg(spt));
    let den=mul(f(l[0],pp),f(l[0],pm));
    if den==0 {return None;}
    let inv_q=match p {None=>1,Some((x,_))=>{
        let uu=u(x,a,s);if uu==0 {return None;}
        div(uu^mul(b0,f2(x,a)),uu)
    }};
    Some(mul(div(num(l,i,j,pp,pm),den),inv_q))
}
#[test]
fn actual_chords_and_quotient_fiber(){
    let(t,spt,_)=setup(); let a=t.unwrap().0;let s=spt.unwrap().0;
    assert_eq!((a,s),(0x0d,0x51));
    let b0=div(u(s,a,s),f2(s,a));assert_ne!(b0,0);
    let k=sq(s^a);
    let mut roots=Vec::new();
    for x in 0..=255u8 {
        assert_eq!(u(x,a,s)^mul(b0,f2(x,a)),mul(x^s,div(d2(x,a,s),k)));
        if d2(x,a,s)==0 {roots.push(x);}
    }
    let mut expected=vec![add(spt,t).unwrap().0,add(spt,neg(t)).unwrap().0];
    expected.sort();assert_eq!(roots,expected);assert_ne!(roots[0],roots[1]);
    assert!(!roots.contains(&0)&&!roots.contains(&s));
    assert_ne!(sq(s)^s^a,0);
    let(mut checked,mut censored)=(0,0);
    for p in points(){
        let x=match p {Some((x,_)) if x!=s=>x,_=>{censored+=1;continue;}};
        let xp=add(p,spt).unwrap().0;let xm=add(p,neg(spt)).unwrap().0;
        assert_eq!(xp^xm,div(mul(s,x),sq(x^s)));
        assert_eq!(mul(xp,xm),div(1^mul(sq(x),sq(s)),sq(x^s)));
        checked+=1;
    }
    assert_eq!((checked,censored),(285,3));
    println!("chord_checked={checked} chord_censored={censored} quotient_identity=256 roots={roots:?} b0={b0:02x}");
}
#[test]
fn actual_pairs_and_chart_censoring(){
    let(t,spt,l)=setup();let a=t.unwrap().0;let s=spt.unwrap().0;
    let b0=div(u(s,a,s),f2(s,a));
    let(mut regular,mut chart,mut pole,mut zeros,mut nonzeros,mut continuation)=(0,0,0,0,0,0);
    for p in points(){
        let pp=add(p,spt);let pm=add(p,neg(spt));
        let is_chart=mul(f(l[0],pp),f(l[0],pm))==0;
        let is_pole=matches!(p,Some((x,_)) if u(x,a,s)==0);
        if is_chart || is_pole {
            if is_chart {chart+=1;}else{pole+=1;}
            assert!(orbit_g(p,spt,l,0,1,a,s,b0).is_none());
            // Rational continuation at chart-only points is not a geometric evaluation.
            if let Some((x,_))=p {if is_chart&&!is_pole&&sq(x)^s^a!=0 {continuation+=1;}}
            continue;
        }
        let get=|i,j|orbit_g(p,spt,l,i,j,a,s,b0).unwrap()^orbit_g(neg(p),spt,l,i,j,a,s,b0).unwrap();
        let expected=match p {None=>0,Some((x,_))=>{
            let uu=u(x,a,s);
            let reduced=div(mul(scale(a,s),x^s),sq(x)^s^a);
            assert_eq!(div(pair_c(x,a,s),sq(uu)),reduced);
            reduced
        }};
        assert_eq!(get(0,1),expected);assert_eq!(get(0,2),expected);assert_eq!(get(1,2),0);
        if expected==0 {zeros+=1;}else{nonzeros+=1;}
        regular+=1;
    }
    assert_eq!(regular+chart+pole,288);assert!(nonzeros>0&&zeros>0&&chart>0&&pole>0);
    println!("regular={regular} chart_censored={chart} pole_censored={pole} paired_zero={zeros} paired_nonzero={nonzeros} chart_only_continuation={continuation}");
}
#[test]
fn actual_kernel_reference_and_character_residues(){
    let(t,spt,l)=setup();let a=t.unwrap().0;let s=spt.unwrap().0;
    let b0=div(u(s,a,s),f2(s,a));let z0=div(s,s^a);
    assert_eq!(z0,0xb1);assert_eq!(u(a,a,s),sq(a));
    let mut vals=[[0u8;3];3];
    for (k,p) in [None,t,neg(t)].into_iter().enumerate(){
        let pp=add(p,spt);let pm=add(p,neg(spt));
        assert_ne!(mul(f(l[0],pp),f(l[0],pm)),0);
        if let Some((x,_))=p {assert_eq!(f2(x,a),0);assert_ne!(u(x,a,s),0);}
        for (j,(i,h)) in [(0,1),(0,2),(1,2)].into_iter().enumerate(){vals[j][k]=orbit_g(p,spt,l,i,h,a,s,b0).unwrap();}
    }
    assert_eq!([vals[0][0],vals[1][0],vals[2][0]],[z0,z0,sq(z0)]);
    for j in 0..2 {
        assert_ne!(vals[j][1],vals[j][2]);assert_eq!(vals[j][1]^vals[j][2],z0);
        assert_eq!(vals[j][0]^vals[j][1]^vals[j][2],0);
    }
    assert_eq!(vals[2],[sq(z0);3]);assert_ne!(sq(z0),0);
    let c=pair_c(a,a,s);assert_eq!(c,mul(pow(a,4),z0));
    let trace=div(c,pow(a,4));assert_eq!(trace,z0);
    assert_eq!(trace,div(mul(scale(a,s),a^s),sq(a)^s^a));
    // Wrong-character sum is nondiscriminating at this base, so test each alone.
    assert_eq!(vals[0][0]^vals[1][0],0);
    assert_eq!(vals[0][1]^vals[0][2]^vals[1][1]^vals[1][2],0);
    println!("kernel_values={vals:?} C_alpha={c:02x} trace={trace:02x} symmetric_projector={:02x}",sq(z0));
}
