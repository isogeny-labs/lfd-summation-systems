// Deterministic qualification of mixed quartic capacity; Rust 1.85.1.
// Includes the unchanged V3 cubic controls. No random or target-degree inputs.
include!("2026-12-15-jacobian-fixed-p-cubic-check-v3.rs");

const Q4:[u32;3]=[0x13,0x19,0x1f];
// Categories Z,C,N and fiber types S,T,I respectively.
const CAP:[[[u32;3];3];2]=[
    [[8,8,0],[1,8,3],[3,4,7]],
    [[16,16,0],[2,24,6],[6,12,14]]
];
const BOXES:[([usize;3],[u32;2]);10]=[
    ([0,0,0],[0,0]),([0,0,1],[3,6]),([0,0,2],[7,14]),
    ([0,1,1],[6,12]),([0,1,2],[8,20]),([0,2,2],[8,28]),
    ([1,1,1],[3,6]),([1,1,2],[5,10]),([1,2,2],[7,14]),([2,2,2],[8,18])
];
fn qtype(n:usize)->usize {match n{3=>0,1=>1,0=>2,_=>panic!("bad root count {n}")}}
fn trace4(a:u32,q:u32)->u32 {let t=a^power(a,2,q)^power(a,4,q)^power(a,8,q);assert!(t<=1);t}
fn qcategory(p:u32,v:u32,q:u32)->usize {
    let v=rem(v,q);
    if v==0{0}else{
        let c=fm(rem(p,q),power(v,13,q),q); // v^(-2) = v^13 in F16*
        if power(c,5,q)==1{1}else{2}
    }
}
fn qfiber(b:u32,v:u32,d:u32,e:u32,p:u32,q:u32)->usize {
    let(b,v,d,e,p)=(rem(b,q),rem(v,q),rem(d,q),rem(e,q),rem(p,q));
    assert_ne!(p,0);
    if v==0{
        assert_ne!(b,0);assert_ne!(e,0);
        return qtype(1+(0..16).filter(|&x|power(x,2,q)^fm(e,x,q)^fm(d,b,q)==0).count());
    }
    let a=fm(b,b,q)^fm(v,e,q);let c=fm(v,p,q);
    qtype((0..16).filter(|&x|power(x,3,q)^fm(a,x,q)^c==0).count())
}
fn mask_counts(m:[u32;3])->[u32;3]{m.map(|x|x.count_ones())}
fn capacity(c:[usize;3],delta:usize)->u32{
    let mut sum=[0u32;3];
    for x in c {for j in 0..3 {sum[j]+=CAP[delta][x][j];}}
    *sum.iter().chain([if delta==0{8}else{32}].iter()).min().unwrap()
}
fn local_masks(q:u32,delta:usize,cat:usize,param:u32,off:u32)->[u32;3]{
    let mut mask=[0u32;3];
    for k in 0..(1u32<<(3+2*delta)){
        let h=off^fm(rem(L,q),rem(k,q),q);
        let t=if cat==0 {trace4(fm(param,h,q),q) as usize}
        else {qtype((0..16).filter(|&x|power(x,3,q)^fm(h,x,q)^param==0).count())};
        mask[t]|=1u32<<k;
    }
    mask
}
fn joint_mask(a:[u32;3],b:[u32;3],c:[u32;3])->u32 {
    let mut z=0; for i in 0..3 {for j in 0..3 {if i!=j{z|=a[i]&b[j]&c[3-i-j];}}} z
}
#[test]
fn all_category_capacities_and_shared_lift_controls(){
    let(mut local,mut boxes,mut accepted,mut rejected)=(0u64,0u64,0u64,0u64);
    for delta in 0..2{
        let mut masks=[[[[0u32;3];16];3];3];
        for(i,&q)in Q4.iter().enumerate(){for cat in 0..3{
            let mut chosen=false;
            for param in 1..16 {
                if cat!=0 && (power(param,5,q)==1)!=(cat==1){continue;}
                for off in 0..16 {
                    let m=local_masks(q,delta,cat,param,off);
                    let counts=mask_counts(m);
                    assert_eq!(counts.iter().sum::<u32>(),if delta==0{8}else{32});
                    for j in 0..3{assert!(counts[j]<=CAP[delta][cat][j]);if delta==1{assert_eq!(counts[j],CAP[delta][cat][j]);}}
                    if !chosen {masks[i][cat][off as usize]=m;}
                    local+=1;
                }
                chosen=true;
            }
            assert!(chosen);
        }}
        for &(c,expected) in &BOXES{
            assert_eq!(capacity(c,delta),expected[delta]);
        }
        // All ordered category labels and all three offsets, a shared k.
        // First nonzero slope/constant per category; synthetic, not CRT columns.
        for a in 0..3{for b in 0..3{for c in 0..3{
            let cap=capacity([a,b,c],delta);
            for x in 0..16{for y in 0..16{for z in 0..16{
                let m=[masks[0][a][x],masks[1][b][y],masks[2][c][z]];
                let n=joint_mask(m[0],m[1],m[2]).count_ones();
                let mut direct=0;
                for k in 0..(1u32<<(3+2*delta)){
                    let mut seen=0;for v in m {for j in 0..3 {if v[j]&(1<<k)!=0{seen|=1<<j;}}}
                    direct+=(seen==7) as u32;
                }
                assert_eq!(n,direct);assert!(n<=cap);
                if n==0{rejected+=1;}else{accepted+=1;} boxes+=1;
            }}}
        }}}
        // Envelope labels scaled to integer counts of common lifts.
        for eq in 0..2{
            let u=3+eq;
            for &(c,_) in &BOXES{let cap=capacity(c,0);let cut=u-u.min(cap);
                assert_eq!(cut,if c==[0,0,0]{u}else if c==[0,0,1]||c==[1,1,1]{eq}else{0});}
        }
        for a in [0,1,2]{for b in [0,1,2]{
            let u:u32=8+2*a*b; // a,b are twice the normalized Walsh magnitudes
            for &(c,_) in &BOXES{
                let cap=capacity(c,1);
                let expected=match c{
                    [0,0,0]=>u,[0,0,1]|[1,1,1]=>u-6,
                    [0,0,2]|[1,2,2]=>if a*b==4{2}else{0},
                    [0,1,1]=>if a*b==4{4}else{0},
                    [1,1,2]=>u.saturating_sub(10),_=>0};
                assert_eq!(u-u.min(cap),expected);
            }
        }}
    }
    assert_eq!(boxes,221184);assert!(accepted>0&&rejected>0);
    println!("local_capacity_controls={local} synthetic_shared_boxes={boxes} accepted={accepted} rejected={rejected}");
}
fn quartic_gate(b:u32,v:u32,d:u32,e:u32,p:u32)->bool{
    let mut counts=[0u8;3];for q in Q4{counts[qfiber(b,v,d,e,p,q)]+=1;}counts==[1,1,1]
}
fn cubic_upper(p:u32,b:u32,v:u32,d0:u32,e0:u32,delta:i32)->u32{
    if delta==0{return 3+(label(p,v,QS[0])==label(p,v,QS[1])) as u32;}
    let mut w=[0i32;2];
    for(i,&q)in QS.iter().enumerate(){
        let l=inv(7,q);
        w[i]=(0..8).map(|h|chi(sign_bit(b,v,d0,e0,p,h,q)^trace(fm(l,h,q),q))).sum();
        assert!([0,4,8].contains(&w[i].abs()));
    }
    (8+(w[0]*w[1]).abs()/8) as u32
}
#[test]
fn actual_fixed_p_joint_quartic(){
    let mut coverage=[[0u64;10];2];let mut rejected=0u64;let mut accepted=0u64;
    for (p,expected_low,expected_cubic) in [(0x80219,52992,13504),(0x8003f,66304,16864)]{
        assert!(irreducible(p)&&trial_irreducible(p));
        let(mut total,mut low_total,mut cubic_total,mut joint_total)=(0u64,0u64,0u64,0u64);
        for b in 1..(1<<(N+1)){for v in 1..(1<<(R+1)){
            let delta=(N as i32-deg(b)).min(R as i32-deg(v));
            if delta>1||gcd(b,v)!=1{continue;}
            let(mut cnt,mut lo,mut cu,mut jo)=(0u64,0u64,0u64,0u64);
            // Direct E enumeration; no affine parameterization.
            for e in 0..(1<<(M+1)){
                let(d,rr)=divrem(p^mul(b,e),v);
                if rr!=0||deg(d)>S as i32{continue;}
                cnt+=1;
                if low(b,v,d,e,p){lo+=1;
                    if QS.iter().all(|&q|direct_sign(b,v,d,e,p,q)){cu+=1;if quartic_gate(b,v,d,e,p){jo+=1;}}
                }
            }
            assert_eq!(cnt,1u64<<(9+delta as u32));
            let(d0,e0)=particular(p,b,v);
            let tail=if delta==0{3}else{5};let size=1u32<<tail;
            let mut c=Q4.map(|q|qcategory(p,v,q));c.sort_unstable();
            let box_id=BOXES.iter().position(|&(x,_)|x==c).unwrap();
            let cap=capacity(c,delta as usize);
            let upper=cubic_upper(p,b,v,d0,e0,delta);
            let(mut al,mut ac,mut aj)=(0u64,0u64,0u64);
            for low_res in 0..16u32{for jet in 0..(if delta==0{4}else{2}){
                let h0=low_res^mul(L,jet<<tail);
                if !low(b,v,d0^mul(b,h0),e0^mul(v,h0),p){continue;}
                coverage[delta as usize][box_id]+=1;
                let(mut gc,mut gj)=(0u32,0u32);
                let mut counts=[[0u32;3];3];
                for k in 0..size{
                    let h=h0^mul(L,k);let d=d0^mul(b,h);let e=e0^mul(v,h);
                    assert!(low(b,v,d,e,p));assert_eq!(mul(b,e)^mul(v,d),p);
                    let cubic=QS.iter().all(|&q|direct_sign(b,v,d,e,p,q));
                    let mut fiber=[0u32;3];
                    for(i,&q)in Q4.iter().enumerate(){let t=qfiber(b,v,d,e,p,q);counts[i][t]+=1;fiber[t]+=1;}
                    gc+=cubic as u32;gj+=(cubic&&fiber==[1,1,1]) as u32;
                }
                for(i,&q)in Q4.iter().enumerate(){for j in 0..3{assert!(counts[i][j]<=CAP[delta as usize][qcategory(p,v,q)][j]);}}
                assert!(gc<=upper);assert!(gj<=gc.min(cap).min(upper));
                if gj==0{rejected+=1;}else{accepted+=1;}
                al+=size as u64;ac+=gc as u64;aj+=gj as u64;
            }}
            assert_eq!((lo,cu,jo),(al,ac,aj),"P={p:#x} B={b:#x} V={v:#x}");
            total+=cnt;low_total+=lo;cubic_total+=cu;joint_total+=jo;
        }}
        assert_eq!(total,9*(1<<19));assert_eq!((low_total,cubic_total),(expected_low,expected_cubic));
        assert!(joint_total>0&&joint_total<cubic_total);
        println!("quartic P={p:#x} total={total} low={low_total} cubic={cubic_total} joint={joint_total}");
    }
    assert!(accepted>0&&rejected>0);
    println!("actual category groups={coverage:?} accepted={accepted} rejected={rejected}");
}
