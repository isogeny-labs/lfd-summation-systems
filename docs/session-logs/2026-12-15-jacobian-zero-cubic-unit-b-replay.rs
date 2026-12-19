// Separate deterministic qualification of the zero-cubic Walsh unit-B average.
// No RNG, no target determinant, no timing claim. Rust 1.85.1.
include!("2026-12-15-jacobian-quartic-crt-replay.rs");

fn unit_residue_panels(v:u32, det:u128) -> Vec<(u32,[u32;2])> {
    let zero=QS.map(|q| rem(v,q)==0);
    let mut units=0u64;
    let mut hist=[[0u64;8];8];
    let mut first=[[None;8];8];
    let mut matched=[0u64;3];
    for b in 0..(1u32<<deg(v)) {
        if gcd(b,v)!=1 {continue;}
        let bs=std::array::from_fn(|i| if zero[i] {rem(b,QS[i])} else {0});
        let [a,c]=bs;
        assert!(!zero[0]||a!=0); assert!(!zero[1]||c!=0);
        hist[a as usize][c as usize]+=1;
        first[a as usize][c as usize].get_or_insert(b);
        let mut matches=0;
        for i in 0..2 {
            if !zero[i] {continue;}
            let q=QS[i]; let pp=reduce(det,q);
            let slope=fm(power(bs[i],4,q),inv(power(pp,2,q),q),q);
            if slope==inv(7,q) {matches+=1;}
        }
        matched[matches]+=1;units+=1;
    }
    let count=zero.iter().filter(|&&z|z).count();
    let boxes=7u64.pow(count as u32);
    assert!(units>0&&units%boxes==0);
    let mut representatives=Vec::new();
    for a in 0..8 {for c in 0..8 {
        let valid=(if zero[0] {a!=0}else{a==0})&&(if zero[1]{c!=0}else{c==0});
        assert_eq!(hist[a][c],if valid{units/boxes}else{0});
        if valid {representatives.push((first[a][c].unwrap(),[a as u32,c as u32]));}
    }}
    let expected=match count {0=>[units,0,0],1=>[6*units/7,units/7,0],
        2=>[36*units/49,12*units/49,units/49],_=>unreachable!()};
    assert_eq!(matched,expected);
    println!("V={v:#x} P={det:#x} units={units} zero={zero:?} matches={matched:?}");
    representatives
}

fn actual_groups(det:u128,v:u32,b:u32)->u64 {
    // Degree-45 deficient box: (n,m,r,s)=(21,25,17,29), deg V=16.
    assert_eq!(deg(v),16);assert!(deg(b)<=20&&gcd(b,v)==1&&gcd(v,L)==1);
    let vv=u128::from(v);let bb=u128::from(b);
    // Independent direct E-residue search, no modular inverse implementation.
    let e0=(0..(1u128<<16)).find(|&e|wr(det^wm(bb,e),vv)==0).unwrap();
    let (d0,rr)=wdiv(det^wm(bb,e0),vv);assert_eq!(rr,0);
    assert!(wd(d0)<=29&&wd(e0)<16);
    let low45=|d:u128,e:u128| {
        [2,3,7].iter().all(|&q|inert(b,reduce(vv,q),reduce(e,q),reduce(det,q),q))
            &&infinity(b,narrow(d),v,narrow(e),21,25)
    };
    let local=|i:usize,h:u32|->i32{
        let q=QS[i]; let dd=d0^wm(bb,h.into());let ee=e0^wm(vv,h.into());
        direct_sign(reduce(bb,q),reduce(vv,q),reduce(dd,q),reduce(ee,q),reduce(det,q),q) as i32
    };
    let mut w=[0i32;2];
    for i in 0..2 {
        let q=QS[i];let l=inv(7,q);let pp=reduce(det,q);let vr=rem(v,q);
        w[i]=(0..8).map(|h|chi(local(i,h) as u32^trace(fm(l,h,q),q))).sum();
        assert_eq!((0..8).map(|h|local(i,h)).sum::<i32>(),4);
        let predicted=if vr==0{
            if fm(power(rem(b,q),4,q),inv(power(pp,2,q),q),q)==l{8}else{0}
        }else if trace(fm(l,fm(power(pp,3,q),vr,q),q),q)==1{4}else{0};
        assert_eq!(w[i].abs(),predicted);
    }
    let mut affine=Vec::new();let mut groups=0u64;
    for rho in 0..16u32 {for jet in 0..2u32{
        let h0=rho^mul(L,jet<<5);
        if !low45(d0^wm(bb,h0.into()),e0^wm(vv,h0.into())){continue;}
        groups+=1;let mut j=0i32;let mut joint=0u32;
        let mut tau=0;
        for i in 0..2{let q=QS[i];tau^=trace(fm(inv(7,q),rem(h0,q),q),q);}
        let cats=Q4.map(|q|qcategory(reduce(det,q),rem(v,q),q));
        for k in 0..32u32{
            let h=h0^mul(L,k);let d=d0^wm(bb,h.into());let e=e0^wm(vv,h.into());
            assert!(low45(d,e));assert_eq!(wm(bb,e)^wm(vv,d),det);
            let a=local(0,h);let z=local(1,h);j+=(a==1&&z==1) as i32;
            let types=Q4.map(|q|{
                let (br,vr,dr,er,pr)=(rem(b,q),rem(v,q),reduce(d,q),reduce(e,q),reduce(det,q));
                let t=projective::classify(br as u8,vr as u8,dr as u8,er as u8,q as u8).unwrap();
                assert_eq!(t,qfiber(br,vr,dr,er,pr,q));t
            });
            joint+=(a==1&&z==1&&profile(types)) as u32;
            affine.push((d,e));
        }
        assert_eq!(8*j,64+chi(tau)*w[0]*w[1]);
        assert!(joint<=capacity(cats,1).min(j as u32));
        if w.contains(&0){assert_eq!(j,8);}
    }}
    let mut direct=Vec::new();
    for hi in 0..1024u128{
        // E=e0+V*h, with h recovered independently from the high part of E.
        let eh=hi<<16;
        // monic triangular division determines the correction to the low part
        let (h,_)=wdiv(eh,vv);
        let e=e0^wm(vv,h);assert_eq!(e>>16,hi);
        let (d,rr)=wdiv(det^wm(bb,e),vv);assert_eq!(rr,0);
        assert!(wd(d)<=29&&wd(e)<=25);
        if low45(d,e){direct.push((d,e));}
    }
    direct.sort_unstable();affine.sort_unstable();assert_eq!(direct,affine);
    let sigma=if fm(rem(v,7),rem(v,7),7)==reduce(det,7){3}else{1};
    assert_eq!(groups,sigma);assert_eq!(direct.len() as u64,32*groups);
    groups
}

fn exact_envelope() {
    // Integer numerator over common denominator 3*32*3969*51^3.
    let weights=[3u64,16,32];
    let old=[49u64,448,1024,2448];
    let new=[1u64,64,1024,2880];
    let uc=[16u64,12,10,8]; // 32 times deficient cubic envelope
    assert_eq!(old.iter().sum::<u64>(),3969);assert_eq!(new.iter().sum::<u64>(),3969);
    let (mut old_sum,mut new_sum,mut dec)= (0u64,0u64,0u64);
    for a in 0..3 {for b in 0..3 {for c in 0..3{
        let cats=[a,b,c];let mass=weights[a]*weights[b]*weights[c];
        let cap0=u64::from(capacity(cats,0))*4;let cap1=u64::from(capacity(cats,1));
        let regular=2*7*(496*12u64.min(cap0)+71*16u64.min(cap0));
        let o=regular+(0..4).map(|i|old[i]*uc[i].min(cap1)).sum::<u64>();
        let n=regular+(0..4).map(|i|new[i]*uc[i].min(cap1)).sum::<u64>();
        let mut sorted=cats;sorted.sort_unstable();
        let d=match sorted{[0,0,2]|[1,2,2]=>57,[0,1,1]=>54,[1,1,2]=>27,
            [0,1,2]|[0,2,2]|[2,2,2]=>60,_=>0};
        assert_eq!(o-n,32*d);
        old_sum+=mass*o;new_sum+=mass*n;dec+=mass*d;
    }}}
    let den=3*32*3969*51u64.pow(3);
    assert_eq!(old_sum-new_sum,32*dec);
    assert!(new_sum*10000<den*3486&&new_sum*10000>den*3480);
    println!("old={old_sum}/{den} revised={new_sum}/{den} decrement={dec}/{}",11907*51u64.pow(3));
}
#[test]
fn frozen_zero_cubic_unit_b_replay(){
    exact_envelope();
    let q1=QS[0];let q2=QS[1];
    let quintics:Vec<u32>=(32..64).filter(|&q|irreducible(q)).collect();
    assert!(quintics.len()>=2);
    let r=quintics[0];let s=quintics[1];
    let single1=mul(mul(q1,q1),mul(r,s));
    let single2=mul(mul(q2,q2),mul(r,s));
    let both=mul(mul(mul(q1,q1),mul(q2,q2)),0x13);
    let none=(65536..131072).find(|&q|irreducible(q)).unwrap();
    let small=[q1,q2,mul(q1,q2),mul(q1,q1),mul(q2,q2),mul(mul(q1,q1),q2),mul(q1,mul(q2,q2)),mul(mul(q1,q1),mul(q2,q2))];
    let large=[none,single1,single2,both];
    let mut reps=0u64;let mut groups=0u64;
    for det in [0x20000000001bu128,0x200000000035u128] {
        assert!(wide_irred(det,true)&&wide_irred(det,false));
        for v in small {unit_residue_panels(v,det);}
        for v in large {
            assert_eq!(deg(v),16);
            for (b,_) in unit_residue_panels(v,det){
                reps+=1;groups+=actual_groups(det,v,b);
            }
        }
    }
    assert_eq!(reps,128);
    assert!((128..=384).contains(&groups));
    println!("actual_first_columns={reps} actual_groups={groups} matched_censors=0");
}
