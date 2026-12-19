// Frozen deterministic synthetic qualification of two-zero-quartic kernel pairing.
// Rust 1.85.1, no RNG, no target determinant. Inherited CRT sources unchanged.
// Local: all 3 choices of nonzero place, 15 nonzero P residues and 15 unit B
// residues at each zero place, all 16 D offsets; repeated factor unit ring.
// Global: both fixed degree-45 determinants, all 6 ordered ZZC/ZZN categories,
// first lexicographic unit B for each equal/opposite derivative event. No
// adaptive replacement; missing controls fail. Direct row set vs affine lifts.
include!("2026-12-15-jacobian-quartic-crt-replay.rs");

fn bit_trace(mut a:u8,q:u8)->u8 {
    let mut t=a;
    for _ in 0..3 {a=projective::product(a,a,q);t^=a;}
    assert!(t<=1);t
}
fn bit_formula(b:u32,p:u32,q:u32,j:u32)->u8 {
    let q8=q as u8;
    let m=|a,b|projective::product(a,b,q8);
    let b2=m(b as u8,b as u8);let p2=m(p as u8,p as u8);
    let ip2=(1..16u8).find(|&x|m(p2,x)==1).unwrap();
    bit_trace(m(m(m(b2,b2),ip2),rem(mul(L,j),q) as u8),q8)
}
fn zero_type(b:u32,p:u32,d:u32,q:u32)->usize {
    let q8=q as u8;
    let m=|a,b|projective::product(a,b,q8);
    let e=(1..16u8).find(|&x|m(b as u8,x)==p as u8).unwrap();
    let n=(0..16u8).filter(|&y|m(m(b as u8,y),y)^m(e,y)^d as u8==0).count();
    let t=match n {2=>0,0=>1,_=>panic!("unexpected root count")};
    assert_eq!(projective::classify(b as u8,0,d as u8,e,q8),Some(t));t
}
fn local_panels() {
    let mut comparisons=0u64;let mut joint=0u64;
    for j in 0..3 {
        let zeros:Vec<u32>=Q4.into_iter().filter(|&q|q!=Q4[j]).collect();
        let mut hist=[[[0u32;2];16];2];
        for (i,&q) in zeros.iter().enumerate() {
            for p in 1..16u32 {for b in 1..16u32 {
                let bit=bit_formula(b,p,q,Q4[j]);
                let shift=fm(b,rem(mul(L,Q4[j]),q),q);
                for d in 0..16 {
                    assert_eq!(zero_type(b,p,d,q)^zero_type(b,p,d^shift,q),bit as usize);
                    comparisons+=1;
                }
                hist[i][p as usize][bit as usize]+=1;
            }
            assert_eq!(hist[i][p as usize],[7,8]);}
        }
        for p in 1..16 {for s in 1..16 {
            let a=hist[0][p];let b=hist[1][s];
            assert_eq!(a[0]*b[1]+a[1]*b[0],112);
            assert_eq!(a[0]*b[0]+a[1]*b[1],113);
            joint+=225;
        }}
        for (ra,rb) in [(1,1),(2,1),(1,2),(2,2)] {
            let mut v=1;
            for _ in 0..ra {v=mul(v,zeros[0]);}
            for _ in 0..rb {v=mul(v,zeros[1]);}
            let mut cells=[[0u32;16];16];
            for b in 0..(1u32<<deg(v)) {
                if gcd(b,v)==1 {cells[rem(b,zeros[0]) as usize][rem(b,zeros[1]) as usize]+=1;}
            }
            let multiplicity=16u32.pow(ra+rb-2);
            for a in 0..16 {for b in 0..16 {
                assert_eq!(cells[a][b],if a>0&&b>0 {multiplicity}else{0});
            }}
            println!("repeat panel j={j} exponents={ra},{rb} units={}",225*multiplicity);
        }
    }
    assert_eq!(comparisons,21600);assert_eq!(joint,151875);
    println!("local derivative comparisons={comparisons} joint unit-pair visits={joint}");
}
fn actual_pair(det:u128,v:u32,b:u32,j:usize,c:usize,event:bool)->u64 {
    let vv=u128::from(v);let bb=u128::from(b);
    let e0=(0..(1u128<<16)).find(|&e|wr(det^wm(bb,e),vv)==0).unwrap();
    let(d0,r)=wdiv(det^wm(bb,e0),vv);assert_eq!(r,0);
    let low=|d:u128,e:u128| [2,3,7].iter().all(|&q|inert(b,reduce(vv,q),reduce(e,q),reduce(det,q),q))
        && infinity(b,narrow(d),v,narrow(e),21,25);
    let types=|d:u128,e:u128| Q4.map(|q|{
        let (br,vr,dr,er,pr)=(rem(b,q),rem(v,q),reduce(d,q),reduce(e,q),reduce(det,q));
        let t=projective::classify(br as u8,vr as u8,dr as u8,er as u8,q as u8).unwrap();
        assert_eq!(t,qfiber(br,vr,dr,er,pr,q));t
    });
    let zs:Vec<usize>=(0..3).filter(|&i|i!=j).collect();
    let bits:Vec<u8>=zs.iter().map(|&i|bit_formula(rem(b,Q4[i]),reduce(det,Q4[i]),Q4[i],Q4[j])).collect();
    assert_eq!(bits[0]!=bits[1],event);
    let mut affine=Vec::new();let mut groups=0;
    for rho in 0..16u32 {for jet in 0..2u32 {
        let h0=rho^mul(L,jet<<5);
        if !low(d0^wm(bb,h0.into()),e0^wm(vv,h0.into())){continue;}
        groups+=1;
        let mut joint=0;let mut inert_count=0;
        for k in 0..16u32 {
            let mut pair=[[0usize;3];2];
            for (n,kk) in [k,k^Q4[j]].into_iter().enumerate() {
                let h=h0^mul(L,kk);let d=d0^wm(bb,h.into());let e=e0^wm(vv,h.into());
                assert!(low(d,e));assert_eq!(wm(bb,e)^wm(vv,d),det);
                pair[n]=types(d,e);affine.push((d,e));
            }
            assert_eq!(pair[0][j],pair[1][j]);
            for (n,&i) in zs.iter().enumerate(){assert_eq!(pair[0][i]^pair[1][i],bits[n] as usize);}
            let count=pair.into_iter().filter(|&t|profile(t)).count();
            if pair[0][j]==2 {
                inert_count+=1;
                if event {assert_eq!(count,1);}else{assert!(count==0||count==2);}
            }else{assert_eq!(count,0);}
            joint+=count;
        }
        let cap=if c==1{3}else{7};
        assert_eq!(inert_count,cap);
        if event{assert_eq!(joint,cap);}else{assert!(joint<=2*cap);}
    }}
    let mut direct=Vec::new();
    for hi in 0..1024u128 {
        let(h,_)=wdiv(hi<<16,vv);let e=e0^wm(vv,h);assert_eq!(e>>16,hi);
        let(d,r)=wdiv(det^wm(bb,e),vv);assert_eq!(r,0);
        assert!(wd(d)<=29&&wd(e)<=25);
        if low(d,e){direct.push((d,e));}
    }
    affine.sort_unstable();direct.sort_unstable();assert_eq!(affine,direct);
    let expected=if fm(rem(v,7),rem(v,7),7)==reduce(det,7){3}else{1};
    assert_eq!(groups,expected);assert_eq!(direct.len() as u64,32*groups);
    groups
}
fn paired_envelope() {
    let weights=[3u128,16,32];let mass=[1u128,64,1024,2880];let uc=[16u128,12,10,8];
    let mut old=0u128;let mut new=0u128;let mut dec=0u128;
    for a in 0..3 {for b in 0..3 {for c in 0..3 {
        let cats=[a,b,c];let w=weights[a]*weights[b]*weights[c];
        let cap0=u128::from(capacity(cats,0))*4;let cap1=u128::from(capacity(cats,1));
        let regular=14*(496*12u128.min(cap0)+71*16u128.min(cap0));
        let o=regular+(0..4).map(|i|mass[i]*uc[i].min(cap1)).sum::<u128>();
        let mut s=cats;s.sort_unstable();
        let d=match s {[0,0,1]=>3*3969,[0,0,2]=>3969+2310,_=>0};
        if d!=0 {
            assert_eq!(d,(0..4).map(|i|mass[i]*(uc[i].min(cap1)-uc[i].min(cap1/2))).sum::<u128>());
        }
        old+=w*o;dec+=w*d;new+=w*(225*o-112*d);
    }}}
    let den=3*32*3969*51u128.pow(3);
    assert_eq!(old,17610430944);assert_eq!(den,50543214624);
    assert_eq!(old*225-new,112*dec);assert!(dec>0);
    assert!(new*1000000>348319*den*225 && new*1000000<348320*den*225);
    println!("old={old}/{den} paired={new}/{} decrement={}/{}",225*den,112*dec,225*den);
}
#[test]
fn frozen_quartic_kernel_pair_replay() {
    local_panels();paired_envelope();
    let(mut columns,mut groups)=(0,0);
    for det in [0x20000000001bu128,0x200000000035u128] {
        assert!(wide_irred(det,true)&&wide_irred(det,false));
        for j in 0..3 {for c in 1..=2 {
            let mut cats=[0;3];cats[j]=c;
            let v=narrow(v_for(det,cats,1,false));assert_eq!(deg(v),16);
            for event in [false,true] {
                let z:Vec<u32>=Q4.into_iter().filter(|&q|q!=Q4[j]).collect();
                let b=(1..65536u32).find(|&b|gcd(b,v)==1 &&
                    ((bit_formula(rem(b,z[0]),reduce(det,z[0]),z[0],Q4[j])!=
                      bit_formula(rem(b,z[1]),reduce(det,z[1]),z[1],Q4[j]))==event)).unwrap();
                let g=actual_pair(det,v,b,j,c,event);columns+=1;groups+=g;
                println!("P={det:#x} V={v:#x} B={b:#x} j={j} c={c} opposing={event} groups={g}");
            }
        }}
    }
    assert_eq!((columns,groups),(24,48));
    println!("actual columns={columns} groups={groups} matched censors=0");
}
