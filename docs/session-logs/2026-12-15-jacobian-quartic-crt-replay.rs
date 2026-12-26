// Frozen CRT coverage replay: synthetic degree 45, no RNG, Rust 1.85.1.
// Uses unchanged local classifiers. Global products must fit u128.
include!("2026-12-15-jacobian-quartic-projective-classifier.rs");
fn wd(a:u128)->i32 {127-a.leading_zeros() as i32}
fn wdiv(mut a:u128,b:u128)->(u128,u128) {
    assert_ne!(b,0); let mut q=0;
    while a!=0 && wd(a)>=wd(b) {let i=wd(a)-wd(b);q^=1u128<<i;a^=b<<i;}
    (q,a)
}
fn wr(a:u128,b:u128)->u128 {wdiv(a,b).1}
fn wm(mut a:u128,mut b:u128)->u128 {
    let mut c=0;while b!=0 {if b&1!=0 {c^=a;} b>>=1;if b!=0 {assert_eq!(a>>127,0);a<<=1;}}c
}
fn wg(mut a:u128,mut b:u128)->u128 {while b!=0 {let r=wr(a,b);a=b;b=r;}a}
fn wide_irred(p:u128,full:bool)->bool {
    if wd(p)!=45 {return false;} let mut x=2;
    for i in 1..=45 {x=wr(wm(x,x),p);
        if (if full {i<=22} else {i==9||i==15}) && wg(x^2,p)!=1 {return false;}
    } x==2
}
fn reduce(a:u128,q:u32)->u32 {u32::try_from(wr(a,q.into())).unwrap()}
fn narrow(a:u128)->u32 {u32::try_from(a).unwrap()}
fn select_p(residue:u32)->Option<u128>{
    (1u128..=65535).step_by(2).map(|u|(1u128<<45)|u)
        .find(|&p|reduce(p,7)==residue&&wide_irred(p,false))
}
fn v_for(p:u128,c:[usize;3],delta:usize,negative:bool)->u128{
    let mods=[u128::from(L),0x13,0x19,0x1f];
    let m=mods.iter().fold(1,|a,&b|wm(a,b));assert_eq!(wd(m),16);
    let mut residues=[if negative {8} else {1},0,0,0];
    for i in 0..3 {
        let q=Q4[i];let pp=reduce(p,q);
        residues[i+1]=if c[i]==0 {0} else {
            (1u32..16).find(|&v|qcategory(pp,v,q)==c[i]).unwrap().into()
        };
        assert_eq!(projective::category(pp as u8,residues[i+1] as u8,q as u8),c[i]);
    }
    let base=(0u128..65536).find(|&v|(0..4).all(|i|wr(v,mods[i])==residues[i])).unwrap();
    let v=base^(m<<(1-delta));assert_eq!(wd(v),17-delta as i32);
    for i in 0..4{assert_eq!(wr(v,mods[i]),residues[i]);}
    assert_eq!(wg(1,v),1);
    if negative {assert_eq!([reduce(v,2),reduce(v,3),reduce(v,7)],[0,1,1]);}
    v
}
fn finite(p:u128,v:u128,e:u128)->bool {
    [2,3,7].into_iter().all(|q|inert(1,reduce(v,q),reduce(e,q),reduce(p,q),q))
}
fn inf(v:u128,d:u128,e:u128)->bool {infinity(1,narrow(d),narrow(v),narrow(e),21,25)}
fn bounds(p:u128,v:u128,d:u128,e:u128) {
    assert!(wd(d)<=29&&wd(e)<=25);assert_eq!(e^wm(v,d),p);
}
fn direct_rows(p:u128,v:u128,delta:usize)->Vec<(u128,u128)>{
    let w=wd(v) as u32;let n=1u128<<(26-w);assert_eq!(n,1u128<<(9+delta));
    let mut rows=Vec::new();
    for j in 0..n{let hi=j<<w;let e=hi^wr(p^hi,v);let(d,r)=wdiv(p^e,v);assert_eq!(r,0);
        bounds(p,v,d,e);if finite(p,v,e)&&inf(v,d,e){rows.push((d,e));}
    }rows.sort_unstable();rows
}
fn cubic(p:u128,v:u128,d:u128,e:u128)->bool{
    QS.into_iter().all(|q|direct_sign(1,reduce(v,q),reduce(d,q),reduce(e,q),reduce(p,q),q))
}
fn qtypes(p:u128,v:u128,d:u128,e:u128,independent:bool)->[usize;3] {
    Q4.map(|q|{let (vv,dd,ee,pp)=(reduce(v,q),reduce(d,q),reduce(e,q),reduce(p,q));
        if independent {projective::classify(1,vv as u8,dd as u8,ee as u8,q as u8).unwrap()}
        else {qfiber(1,vv,dd,ee,pp,q)}
    })
}
fn profile(t:[usize;3])->bool {let mut a=t;a.sort_unstable();a==[0,1,2]}
#[test]
fn frozen_crt_common_lift_replay(){
    assert_eq!(wm(1u128<<44,1u128<<44),1u128<<88);
    assert!(!wide_irred(0,true)&&!wide_irred((1u128<<45)|1,true));
    let(mut panels,mut marked,mut low_rows,mut groups,mut joint,mut censors)=(0u64,0u64,0u64,0u64,0u64,0u64);
    for residue in [1,2] {
        let Some(p)=select_p(residue) else {println!("CENSORED selector residue={residue} cap=32768");censors+=1;continue;};
        assert!(wide_irred(p,true));assert_eq!(reduce(p,7),residue);
        let sigma=if residue==1 {3u64}else{1};
        println!("P={p:#x} residue={residue}");
        let mut ordered=[[0u64;27];2];let mut unordered=[[0u64;10];2];
        let(mut pt,mut pl,mut pg,mut pc,mut pj,mut zero,mut nonzero)=(0u64,0u64,0u64,0u64,0u64,0u64,0u64);
        for delta in 0..2 {for a in 0..3 {for b in 0..3 {for c in 0..3 {
            let cats=[a,b,c];let v=v_for(p,cats,delta,false);
            let mut sorted=cats;sorted.sort_unstable();let id=BOXES.iter().position(|&(x,_)|x==sorted).unwrap();
            let direct=direct_rows(p,v,delta);
            let vn=v_for(p,cats,delta,true);assert!(direct_rows(p,vn,delta).is_empty());
            let (d0,e0)=wdiv(p,v);let tail=3+2*delta;let size=1u128<<tail;
            let mut affine=Vec::new();let(mut ac,mut aj,mut ng)=(0u64,0u64,0u64);
            for rho in 0..16u128 {
                let h0=rho^wm(L.into(),1u128<<(4+delta));
                let dd=d0^h0;let ee=e0^wm(v,h0);
                if !finite(p,v,ee){continue;}
                assert!(inf(v,dd,ee));ng+=1;
                let(mut gc,mut gj)=(0u32,0u32);
                let mut hist=[[0u32;3];3];
                for k in 0..size {
                    let h=h0^wm(L.into(),k);let d=d0^h;let e=e0^wm(v,h);
                    bounds(p,v,d,e);assert!(finite(p,v,e)&&inf(v,d,e));
                    let ti=qtypes(p,v,d,e,false);assert_eq!(ti,qtypes(p,v,d,e,true));
                    for i in 0..3{hist[i][ti[i]]+=1;}
                    let cc=cubic(p,v,d,e);gc+=cc as u32;gj+=(cc&&profile(ti)) as u32;
                    affine.push((d,e));
                    // Matched infinity negatives preserve the finite residue.
                    for flip in [Some(4+delta),if delta==0 {Some(3)}else{None}].into_iter().flatten(){
                        let hn=h^wm(L.into(),1u128<<flip);let dn=d0^hn;let en=e0^wm(v,hn);
                        bounds(p,v,dn,en);assert!(finite(p,v,en));assert!(!inf(v,dn,en));
                    }
                }
                for i in 0..3{for j in 0..3{assert!(hist[i][j]<=CAP[delta][cats[i]][j]);}}
                assert!(gj<=gc.min(capacity(cats,delta)));if cats==[0,0,0]{assert_eq!(gj,0);}
                if gj==0{zero+=1;}else{nonzero+=1;}
                ac+=u64::from(gc);aj+=u64::from(gj);
            }
            affine.sort_unstable();assert_eq!(direct,affine);
            assert_eq!(ng,sigma);assert_eq!(direct.len() as u64,sigma*size as u64);
            let dc=direct.iter().filter(|&&(d,e)|cubic(p,v,d,e)).count() as u64;
            let dj=direct.iter().filter(|&&(d,e)|cubic(p,v,d,e)&&profile(qtypes(p,v,d,e,true))).count() as u64;
            assert_eq!((dc,dj),(ac,aj));
            ordered[delta][a*9+b*3+c]+=ng;unordered[delta][id]+=ng;
            panels+=1;pt+=1u64<<(9+delta);pl+=direct.len() as u64;pg+=ng;pc+=ac;pj+=aj;
        }}}}
        assert_eq!((pt,pl,pg),(41472,1080*sigma,54*sigma));
        assert!(ordered.iter().flatten().all(|&x|x==sigma));
        assert!(unordered.iter().flatten().all(|&x|x>0));
        println!("P={p:#x} marked={pt} low={pl} groups={pg} cubic={pc} joint={pj} zero_joint_groups={zero} nonzero_joint_groups={nonzero} ordered={ordered:?} unordered={unordered:?}");
        marked+=pt;low_rows+=pl;groups+=pg;joint+=pj;
    }
    if censors==0 {assert_eq!((panels,marked,low_rows,groups),(108,82944,4320,216));}
    println!("panels={panels} marked={marked} low={low_rows} groups={groups} joint={joint} censors={censors}");
}
