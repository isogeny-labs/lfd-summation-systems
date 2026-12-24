// LFD-ECC2K130-JACOBIAN: exact fixed-support fourth-moment receipt.
// Rust 1.85.1, std only, deterministic; uncompiled/unexecuted at publication.
// First frozen support only; no V3 changes, no geometry or full branch inference.
const Q:usize=131;
const CSV:&str=include_str!("2026-12-22-jacobian-normalized-e7-supports.csv");
const ROOTS:[usize;7]=[53,82,94,95,97,116,118];
fn convolution(roots:&[usize])->[i64;Q] {
    let mut f=[0i64;Q];
    for &r in roots {
        assert!(r>0&&r<Q&&f[r]==0&&f[Q-r]==0);
        f[r]=1; f[Q-r]=-1;
    }
    let mut h=[0i64;Q];
    for i in 0..Q {for j in 0..Q {h[(i+j)%Q]+=f[i]*f[j];}}
    h
}
fn paired(roots:&[usize])->[i64;Q] {
    let mut h=[0i64;Q]; h[0]=-2*(roots.len() as i64);
    for (i,&r) in roots.iter().enumerate() {
        let t=2*r%Q; assert!(t!=0); h[t]+=1; h[Q-t]+=1;
        for &s in &roots[i+1..] {
            let t=(r+s)%Q; let u=(r+Q-s)%Q;
            assert!(t!=0&&u!=0); h[t]+=2; h[Q-t]+=2; h[u]-=2; h[Q-u]-=2;
        }
    }
    h
}
fn energy(h:&[i64;Q])->i128 {
    for i in 1..Q {assert_eq!(h[i],h[Q-i]);}
    h.iter().map(|&v|(v as i128)*(v as i128)).sum()
}
fn cuts(m:i128)->(bool,bool) {
    assert!(m>0&&m%2==0);
    let num=41_203_561i128; assert_eq!(num,131i128.pow(2)*7*7i128.pow(3));
    (4*num>2*m*137_549,4*num>2*m*103_749)
}
#[test]
fn first_support_exact() {
    let row=CSV.lines().next().unwrap();
    assert_eq!(row,"support,0,43,69,53:82:94:95:97:116:118");
    let f:Vec<_>=row.split(',').collect();
    let roots:Vec<usize>=f[4].split(':').map(|s|s.parse().unwrap()).collect();
    assert_eq!(roots.as_slice(),&ROOTS);
    for &k in &[1u32,3,5,7] {
        let s=roots.iter().map(|&r|(0..k).fold(1usize,|x,_|x*r%Q)).sum::<usize>()%Q;
        assert_eq!(s,if k==7 {124}else{0});
    }
    let h=convolution(&roots);
    assert_eq!(h,paired(&roots)); assert_eq!(h[0],-14);
    assert_eq!(h[1..=65].iter().map(|x|x*x).sum::<i64>(),187);
    assert_eq!(energy(&h),570); assert_eq!(cuts(570),(true,true));
    for scale in 1..Q {
        let rs:Vec<_>=roots.iter().map(|&r|r*scale%Q).collect();
        let g=convolution(&rs);
        assert_eq!(g,paired(&rs)); assert_eq!(energy(&g),570);
        for j in 0..Q {assert_eq!(g[j*scale%Q],h[j]);}
    }
    println!("terminal,fourth_moment,normalized=1,signed_lifts=130,M=570,norm1_cut=true,norm3_cut=true,censors=0");
}
#[test]
fn matched_controls() {
    let h=convolution(&[1]);assert_eq!(h,paired(&[1]));assert_eq!(energy(&h),6);
    let h=convolution(&[1,2,3,4,5,6,7]);assert_eq!(h,paired(&[1,2,3,4,5,6,7]));
    assert_eq!([h[1],h[2],h[3],h[7],h[8]],[-12,-9,-6,6,7]);
    assert!(energy(&h)>=888);assert_eq!(cuts(energy(&h)),(false,false));
    assert_eq!(cuts(598),(true,true));assert_eq!(cuts(600),(false,true));
    assert_eq!(cuts(794),(false,true));assert_eq!(cuts(796),(false,false));
}
