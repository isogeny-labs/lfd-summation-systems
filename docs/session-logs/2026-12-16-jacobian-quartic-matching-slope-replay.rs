// Deterministic frozen qualification, Rust 1.85.1; no RNG, no target.
// Includes the unchanged kernel-pair checker and its four pinned sources.
// Local: all 3 remaining places, 15 c, 225 slope pairs, 16 offsets,
// both affine signs. Actual: first lexicographic unit B in each of
// opposing, selected-matching, unselected-matching categories; no fallback.
include!("2026-12-15-jacobian-quartic-kernel-pair-replay.rs");

fn ms_eval(s:u32,k:u32)->i32 {(s&k).count_ones() as i32 & 1}
fn ms_unit_slope(b:u32,p:u32,q:u32)->u32 {
    (0..5).map(|i|u32::from(bit_formula(b,p,q,1<<i))<<i).sum()
}
fn ms_inert(c:u32,offset:u32,q:u32,k:u32)->bool {
    let a=offset^rem(mul(L,k),q);
    let root_free=(0..16).all(|x|fm(fm(x,x,q),x,q)^fm(a,x,q)^c!=0);
    assert_eq!(root_free,projective::classify(0,1,c as u8,a as u8,q as u8)==Some(2));
    root_free
}
fn ms_category(c:u32,q:u32)->usize {
    projective::category(c as u8,1,q as u8)
}
fn ms_mask(c:u32,offset:u32,q:u32)->u32 {
    (0..16).filter(|&k|ms_inert(c,offset,q,k)).map(|k|1u32<<k).sum()
}
fn ms_walsh(mask:u32,s:u32)->i32 {
    (0..16).filter(|&k|mask&(1<<k)!=0).map(|k|1-2*ms_eval(s,k)).sum()
}
// 0 opposing; 1 matching with the theorem's selected slope; 2 other matching.
fn ms_event(mask:u32,s:u32,q:u32,cat:usize)->usize {
    if ms_eval(s,q)!=0 {return 0;}
    let w=ms_walsh(mask,s).abs();
    if (cat==1&&w==1)||(cat==2&&w==1) {1}else{2}
}
fn ms_local(){
    let mut cells=0u64;
    for j in 0..3 {
        let q=Q4[j];let z:Vec<u32>=Q4.into_iter().filter(|&a|a!=q).collect();
        let mut slopes=[Vec::new(),Vec::new()];
        for i in 0..2 {
            // Every nonzero local determinant p yields exactly the same slope set.
            for p in 1..16 {
                let mut a:Vec<u32>=(1..16).map(|b|ms_unit_slope(b,p,z[i])).collect();
                a.sort_unstable();
                let expected:Vec<u32>=(1..32).filter(|&s|ms_eval(s,z[i])==0).collect();
                assert_eq!(a,expected);
                if p==1 {slopes[i]=a;}
            }
        }
        let mut multiplicity=[0u32;32];
        for &a in &slopes[0] {for &b in &slopes[1]{multiplicity[(a^b) as usize]+=1;}}
        for s in 0..32u32 {
            assert_eq!(multiplicity[s as usize],8-(ms_eval(s,z[0])==0) as u32
                -(ms_eval(s,z[1])==0) as u32+(s==0) as u32);
        }
        assert_eq!(multiplicity.iter().sum::<u32>(),225);
        for c in 1..16u32 {
            let cat=ms_category(c,q);let cap=if cat==1 {3}else{7};
            let base=ms_mask(c,0,q);
            assert_eq!(base.count_ones(),cap);
            let match_slopes:Vec<u32>=(0..32).filter(|&s|ms_eval(s,q)==0).collect();
            assert_eq!(match_slopes.len(),16);
            let parseval:i32=match_slopes.iter().map(|&s|ms_walsh(base,s).pow(2)).sum();
            assert_eq!(parseval,16*cap as i32);
            let selected=match_slopes.iter().filter(|&&s|ms_walsh(base,s).abs()==1).count();
            if cat==1 {assert_eq!(selected,12);}else{assert!(selected>=9);}
            let mut counts=[0u32;3];
            for &a in &slopes[0] {for &b in &slopes[1] {counts[ms_event(base,a^b,q,cat)]+=1;}}
            assert_eq!(counts[0],112);
            assert_eq!(counts[1]+counts[2],113);
            assert!(counts[1]>=if cat==1 {72}else{54});
            assert_eq!(ms_event(base,0,q,cat),2);
            for offset in 0..16 {
                let mask=ms_mask(c,offset,q);
                for s in 0..32u32 {
                    if ms_eval(s,q)==0 {assert_eq!(ms_walsh(mask,s).abs(),ms_walsh(base,s).abs());}
                }
                for &a in &slopes[0] {for &b in &slopes[1] {
                    let s=a^b;let event=ms_event(mask,s,q,cat);
                    assert_eq!(event,ms_event(base,s,q,cat));
                    for sign in 0..2 {
                        let direct=(0..32u32).filter(|&k| {
                            let kk=rem(k,q);
                            mask&(1<<kk)!=0 && (ms_eval(a,k)^ms_eval(b,k)^sign)==1
                        }).count();
                        let pair_count:usize=(0..16u32).filter(|&k|mask&(1<<k)!=0).map(|k|
                            [k,k^q].into_iter().filter(|&kk|ms_eval(s,kk)^sign==1).count()).sum();
                        assert_eq!(direct,pair_count);
                        match event {0=>assert_eq!(direct,cap as usize),
                            1=>assert!(direct<=if cat==1{4}else{8}),
                            _=>assert!(direct<=2*cap as usize)}
                        cells+=1;
                    }
                }}
            }
            let hist:Vec<i32>=match_slopes.iter().map(|&s|ms_walsh(base,s).abs()).collect();
            println!("q={q:#x} c={c} category={cat} events={counts:?} selected={selected} walsh={hist:?}");
        }
    }
    assert_eq!(cells,324000);
    println!("matching slope local cells={cells}");
}
fn ms_actual(det:u128,v:u32,b:u32,j:usize,cat:usize,event:usize)->u64 {
    // First rerun inherited direct-vs-affine, pair and independent classifier checks.
    let groups=actual_pair(det,v,b,j,cat,event==0);
    let q=Q4[j];let z:Vec<u32>=Q4.into_iter().filter(|&x|x!=q).collect();
    let s=ms_unit_slope(rem(b,z[0]),reduce(det,z[0]),z[0])
        ^ms_unit_slope(rem(b,z[1]),reduce(det,z[1]),z[1]);
    let vr=rem(v,q);let vi=(1..16).find(|&x|fm(vr,x,q)==1).unwrap();
    let c=fm(reduce(det,q),fm(vi,vi,q),q);
    let base=ms_mask(c,0,q);
    assert_eq!(ms_event(base,s,q,cat),event);
    let vv=u128::from(v);let bb=u128::from(b);
    let e0=(0..(1u128<<16)).find(|&e|wr(det^wm(bb,e),vv)==0).unwrap();
    let(d0,r)=wdiv(det^wm(bb,e0),vv);assert_eq!(r,0);
    let mut checked=0u64;
    for rho in 0..16u32 {for jet in 0..2u32 {
        let h0=rho^mul(L,jet<<5);let dd=d0^wm(bb,h0.into());let ee=e0^wm(vv,h0.into());
        if ![2,3,7].iter().all(|&p|inert(b,reduce(vv,p),reduce(ee,p),reduce(det,p),p))
            || !infinity(b,narrow(dd),v,narrow(ee),21,25) {continue;}
        let br=fm(rem(b,q),vi,q);
        let offset=fm(br,br,q)^fm(reduce(ee,q),vi,q);
        let mask=ms_mask(c,offset,q);
        assert_eq!(ms_event(mask,s,q,cat),event);
        let zerobit=|d:u128,i:usize|zero_type(rem(b,z[i]),reduce(det,z[i]),reduce(d,z[i]),z[i]) as i32;
        let sign=zerobit(dd,0)^zerobit(dd,1);
        let mut n=0usize;
        for k in 0..32u32 {
            let h=h0^mul(L,k);let d=d0^wm(bb,h.into());let e=e0^wm(vv,h.into());
            let t=Q4.map(|p|projective::classify(rem(b,p) as u8,rem(v,p) as u8,
                    reduce(d,p) as u8,reduce(e,p) as u8,p as u8).unwrap());
            let predicted=mask&(1<<rem(k,q))!=0 && (ms_eval(s,k)^sign)==1;
            assert_eq!(profile(t),predicted);
            n+=predicted as usize;
        }
        match event {0=>assert_eq!(n,if cat==1{3}else{7}),
            1=>assert!(n<=if cat==1{4}else{8}),
            _=>assert!(n<=if cat==1{6}else{14})}
        println!("actual group P={det:#x} V={v:#x} B={b:#x} j={j} cat={cat} event={event} rho={rho} jet={jet} slope={s} sign={sign} offset={offset} joint={n}");
        checked+=1;
    }}
    assert_eq!(checked,groups);groups
}
fn ms_envelope(){
    let weights=[3u128,16,32];let mass=[1u128,64,1024,2880];let uc=[16u128,12,10,8];
    let mut old=0u128;let mut new=0u128;
    for a in 0..3 {for b in 0..3 {for c in 0..3 {
        let cats=[a,b,c];let w=weights[a]*weights[b]*weights[c];
        let cap0=u128::from(capacity(cats,0))*4;let cap1=u128::from(capacity(cats,1));
        let regular=14*(496*12u128.min(cap0)+71*16u128.min(cap0));
        let at=|cap:u128|(0..4).map(|i|mass[i]*uc[i].min(cap)).sum::<u128>();
        let mut sorted=cats;sorted.sort_unstable();
        let (o,n)=match sorted{
            [0,0,1]=>(112*at(3)+113*at(6),112*at(3)+72*at(4)+41*at(6)),
            [0,0,2]=>(112*at(7)+113*at(14),112*at(7)+54*at(8)+59*at(14)),
            _=>(225*at(cap1),225*at(cap1))};
        old+=w*(225*regular+o);new+=w*(225*regular+n);
    }}}
    let den=225*3*32*3969*51u128.pow(3);
    assert_eq!((old,den),(3961163247840,11372223290400));
    let decrement=old-new;
    // Cross multiply against the independent analytic formula
    // p_ZZC/150 + 77*p_ZZN/52920, where p_ZZC=432/51^3, p_ZZN=864/51^3.
    assert_eq!(decrement*51u128.pow(3)*150*52920,den*(432*52920+77*864*150));
    assert!(new*1000000>348287*den && new*1000000<348288*den);
    println!("old={old}/{den} new={new}/{den} decrement={decrement}/{den}");
}
#[test]
fn frozen_quartic_matching_slope_replay(){
    local_panels();ms_local();ms_envelope();
    let(mut cols,mut groups)=(0,0u64);
    for det in [0x20000000001bu128,0x200000000035u128]{
        assert!(wide_irred(det,true)&&wide_irred(det,false));
        for j in 0..3 {for cat in 1..=2 {
            let mut cats=[0;3];cats[j]=cat;
            let v=narrow(v_for(det,cats,1,false));assert_eq!(deg(v),16);
            let q=Q4[j];let z:Vec<u32>=Q4.into_iter().filter(|&x|x!=q).collect();
            let vi=(1..16).find(|&x|fm(rem(v,q),x,q)==1).unwrap();
            let mask=ms_mask(fm(reduce(det,q),fm(vi,vi,q),q),0,q);
            for event in 0..3 {
                let b=(1..65536u32).find(|&b|gcd(b,v)==1 &&
                    ms_event(mask,ms_unit_slope(rem(b,z[0]),reduce(det,z[0]),z[0])
                     ^ms_unit_slope(rem(b,z[1]),reduce(det,z[1]),z[1]),q,cat)==event);
                let Some(b)=b else{println!("CENSORED P={det:#x} V={v:#x} j={j} cat={cat} event={event}");panic!("missing frozen control");};
                groups+=ms_actual(det,v,b,j,cat,event);cols+=1;
            }
        }}
    }
    assert_eq!((cols,groups),(36,72));
    println!("actual columns={cols} groups={groups} matched censors=0");
}
