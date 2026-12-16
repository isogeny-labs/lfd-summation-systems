// Standalone deterministic local certificate; no target curve or random seeds.
// Frozen input: uniform-minima proof blob 889e2d07d00326cbf71575ef2bf0a54cc64c4718.
// rustc +1.85.1 --edition=2021 --test -O <this file> -o /tmp/uniform-minima
// /tmp/uniform-minima --exact uniform_minima_certificate --test-threads=1 --nocapture

fn mul(mut a: u8, mut b: u8) -> u8 {
    let mut out = 0;
    while b != 0 {
        if b & 1 != 0 { out ^= a; }
        a <<= 1;
        if a & 16 != 0 { a ^= 0x13; }
        b >>= 1;
    }
    out
}
fn dot(a: u8, b: u8) -> bool { (a & b).count_ones() % 2 != 0 }
fn inert(c: u8) -> Vec<u8> {
    (0u8..16).filter(|&a| !(0u8..16).any(|r| {
        mul(mul(r,r),r) ^ mul(a,r) ^ c == 0
    })).collect()
}
fn image(c: u8) -> Vec<u8> {
    let mut seen = [false;16];
    for r in 1u8..16 {
        let inv = (1u8..16).find(|&s| mul(r,s)==1).unwrap();
        seen[(mul(r,r)^mul(c,inv)) as usize] = true;
    }
    (0u8..16).filter(|&a| !seen[a as usize]).collect()
}
fn difference(i: &[u8], x: u8) -> usize {
    i.iter().filter(|&&y| i.contains(&(y^x))).count()
}
fn walsh(i: &[u8], s: u8) -> i32 {
    i.iter().map(|&y| if dot(s,y) {-1} else {1}).sum()
}
fn weights(xa: u8, xb: u8) -> [usize;16] {
    // Coordinates Qj=16, Qa=16+xa, Qb=16+xb. The high bit of the
    // dual slope is its derivative along Qj; matching iff it cancels.
    let mut w = [0;16];
    let mut opposing=0;
    for a in 1u8..32 {
        if dot(a,16|xa) {continue}
        for b in 1u8..32 {
            if dot(b,16|xb) {continue}
            let s=a^b;
            if s&16!=0 {opposing+=1;} else {w[s as usize]+=1;}
        }
    }
    assert_eq!(opposing,112);
    assert_eq!(w.iter().sum::<usize>(),113);
    for s in 0u8..16 {
        let formula=8usize-(!dot(s,xa)) as usize-(!dot(s,xb)) as usize+(s==0) as usize;
        assert_eq!(w[s as usize],formula);
    }
    w
}
fn gcd(mut a:u128,mut b:u128)->u128 {
    while b!=0 {let t=a%b; a=b; b=t;} a
}
fn reduce(a:u128,b:u128)->(u128,u128){let g=gcd(a,b);(a/g,b/g)}
fn sub((a,b):(u128,u128),(c,d):(u128,u128))->(u128,u128){
    reduce(a*d-c*b,b*d)
}
#[test]
fn uniform_minima_certificate() {
    // Field controls and independently root-enumerated cubic images.
    for a in 1u8..16 {
        assert_eq!((1u8..16).filter(|&b|mul(a,b)==1).count(),1);
    }
    assert_eq!(inert(2),vec![0,2,4,11,12,14,15]);
    let neg:Vec<u8>=(0..7).collect();
    assert_eq!(difference(&neg,8),0);
    let mut cube_panels=0usize;
    let mut noncube_panels=0usize;
    let mut offset_sign_checks=0usize;
    let mut minima=[usize::MAX;2];
    let mut maxima=[0usize;2];
    let mut hist=[[0usize;226];2];
    for c in 1u8..16 {
        let is_cube=(1u8..16).any(|r|mul(mul(r,r),r)==c);
        let base=inert(c);
        assert_eq!(base,image(c));
        let category=if is_cube {0} else {1};
        assert_eq!(base.len(),if is_cube {3} else {7});
        let ts:Vec<usize>=(0u8..16).map(|x|difference(&base,x)).collect();
        if !is_cube {
            assert_eq!(ts[0],7);
            assert_eq!(ts.iter().skip(1).filter(|&&t|t==2).count(),9);
            assert_eq!(ts.iter().skip(1).filter(|&&t|t==4).count(),6);
            assert_eq!(ts.iter().sum::<usize>(),49);
            let fs:Vec<i32>=(0u8..16).map(|s|walsh(&base,s)).collect();
            assert_eq!(fs.iter().map(|f|f.pow(2)).sum::<i32>(),112);
            assert_eq!(fs.iter().map(|f|f.pow(4)).sum::<i32>(),2896);
            assert_eq!(fs.iter().skip(1).filter(|f|f.abs()==1).count(),9);
            assert_eq!(fs.iter().skip(1).filter(|f|f.abs()==3).count(),6);
            for x in 1u8..16 {
                let h=(1u8..16).filter(|&s|!dot(s,x)&&fs[s as usize].abs()==3).count();
                assert_eq!(h,ts[x as usize]);
            }
        }
        // Distinct nonzero quotient directions; exhaustive abstract superset
        // of the actual monic quartic directions, not target sampling.
        for xa in 1u8..16 {
            for xb in 1u8..16 {
                if xa==xb {continue}
                let w=weights(xa,xb);
                let mut first_mass=None;
                for offset in 0u8..16 {
                    let set:Vec<u8>=base.iter().map(|&y|y^offset).collect();
                    let mut mass=0usize;
                    for s in 0u8..16 {
                        let f=walsh(&set,s);
                        assert_eq!(f.abs(),walsh(&base,s).abs());
                        if f.abs()!=1 {continue}
                        mass+=w[s as usize];
                        for sign in [false,true] {
                            let cap=(0u8..32).filter(|&v|set.contains(&(v&15))&&dot(s,v)==sign).count();
                            assert!(cap<=if is_cube {4} else {8});
                            offset_sign_checks+=1;
                        }
                    }
                    if is_cube {
                        let ka=(0u8..16).filter(|&s|walsh(&set,s).abs()==3&&!dot(s,xa)).count();
                        let kb=(0u8..16).filter(|&s|walsh(&set,s).abs()==3&&!dot(s,xb)).count();
                        assert_eq!(mass,80+ka+kb);
                        assert!(mass>=84);
                        cube_panels+=1;
                    } else {
                        assert_eq!(mass,58+ts[xa as usize]+ts[xb as usize]);
                        assert!(mass>=62);
                        noncube_panels+=1;
                    }
                    if let Some(m)=first_mass {assert_eq!(mass,m)} else {first_mass=Some(mass)}
                    minima[category]=minima[category].min(mass);
                    maxima[category]=maxima[category].max(mass);
                    hist[category][mass]+=1;
                }
            }
        }
    }
    assert_eq!((cube_panels,noncube_panels),(16800,33600));
    assert_eq!(minima,[84,62]);
    assert_eq!(maxima,[88,66]);
    let c=reduce(12*2,3*225*32);
    let n=reduce(8*1155,3*225*63504);
    assert_eq!(c,(1,900));
    // Both forms are equal; reduce the proof's noncanonical fraction too.
    assert_eq!(n,reduce(77,357210));
    assert_eq!(n,(11,51030));
    let bound=sub(sub((3960808568928,11372223290400),reduce(16,4913*900)),reduce(77*32,4913*357210));
    assert!(bound.0*11372223290400<3960808568928*bound.1);
    assert!(bound.0*1000000/bound.1==348282 || bound.0*1000000/bound.1==348283);
    println!("C panels={cube_panels} N panels={noncube_panels} selected sign checks={offset_sign_checks} minima={minima:?} maxima={maxima:?}");
    for (k,counts) in hist.iter().enumerate(){
        for (m,&count) in counts.iter().enumerate(){if count!=0{println!("category={k} mass={m} panels={count}");}}
    }
    println!("exact_main_bound={}/{}; inherited allowance=2^-28; zero censors",bound.0,bound.1);
}
