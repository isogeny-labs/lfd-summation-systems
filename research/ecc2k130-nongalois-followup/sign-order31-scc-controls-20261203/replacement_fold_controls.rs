//! Standalone matched old/new fold qualification; not a frozen carry run.
//! Precondition: validated unique CSR, finalized unflagged lanes <= core count.
//! The meter covers the fold only, not setup, masking, or downstream algebra.
const MASK: u64 = 0x7fff;
const FLAG: u64 = 0x8000;
#[derive(Debug, PartialEq, Eq)]
enum Stop { Guard, Cap, Overflow }
#[derive(Debug, PartialEq, Eq)]
struct Fold { w1: u64, w2: u64, h: u64, q: usize, active: usize }
fn lane(w: u64, i: usize) -> u64 { (w >> (16*i)) & MASK }
fn old_lane(w: u64, i: usize) -> u64 { (w >> (16*i)) & 0xffff }
fn charge(used: &mut u64, cap: u64, cost: u64) -> Result<(), Stop> {
    let next = used.checked_add(cost).ok_or(Stop::Overflow)?;
    if next > cap { return Err(Stop::Cap); }
    *used = next; Ok(())
}
fn add_product(sum: &mut u64, a: u64, b: u64) -> Result<(), Stop> {
    *sum = sum.checked_add(a.checked_mul(b).ok_or(Stop::Overflow)?).ok_or(Stop::Overflow)?;
    Ok(())
}
// Direct count-only baseline: one visit and one W2 term per projected edge.
fn old(off: &[usize], dst: &[usize], arms: &[u64], k: u32,
       cap: u64, used: &mut u64) -> Result<Fold, Stop> {
    let mut out = Fold { w1:0, w2:0, h:0, q:dst.len(), active:0 };
    for (v, &word) in arms.iter().enumerate() {
        charge(used,cap,1)?;
        let [b0,b1,c0,c1] = [0,1,2,3].map(|i|old_lane(word,i));
        if word != 0 {
            out.h+=1;
            charge(used,cap,1)?;
            add_product(&mut out.w1,b0,c0)?;
            if k==3 {
                charge(used,cap,2)?;
                add_product(&mut out.w1,b1,c0)?;
                add_product(&mut out.w1,b0,c1)?;
            }
        }
        for &h in &dst[off[v]..off[v+1]] {
            charge(used,cap,1)?;
            charge(used,cap,1)?;
            let c=old_lane(arms[h],2);
            add_product(&mut out.w2,b0,c)?;
            if b0!=0 && c!=0 { out.active+=1; }
        }
    }
    Ok(out)
}
// No mutation on guard refusal. Any other refusal invalidates scratch buffers.
// The original q is retained separately. k=2 is not a replacement treatment.
fn replacement(off: &mut [usize], dst: &mut [usize], arms: &mut [u64],
               core: usize, cap: u64, used: &mut u64) -> Result<Fold, Stop> {
    if core > MASK as usize { return Err(Stop::Guard); }
    let n=arms.len();
    assert_eq!(off.len(),n+1);
    assert_eq!(off[0],0);
    assert_eq!(off[n],dst.len());
    let mut out=Fold { w1:0, w2:0, h:0, q:dst.len(), active:0 };
    for v in 0..n {
        charge(used,cap,1)?; // existing vertex fold
        let word=arms[v];
        let [b0,b1,c0,c1]=[0,1,2,3].map(|i|lane(word,i));
        // Flags can only mark already nonzero words.
        if word!=0 {
            out.h+=1;
            charge(used,cap,1)?;
            add_product(&mut out.w1,b0,c0)?;
            charge(used,cap,2)?;
            add_product(&mut out.w1,b1,c0)?;
            add_product(&mut out.w1,b0,c1)?;
        }
        let (lo,hi)=(off[v],off[v+1]);
        charge(used,cap,1)?;
        off[v]=out.active;
        for i in lo..hi {
            charge(used,cap,1)?; // existing edge visit
            let h=dst[i];
            charge(used,cap,1)?; // new predicate
            let c=lane(arms[h],2);
            if b0==0 || c==0 { continue; }
            charge(used,cap,1)?; // W2 term only on active edges
            add_product(&mut out.w2,b0,c)?;
            charge(used,cap,4)?; // destination, count, two flags
            assert!(out.active<=i);
            dst[out.active]=h;
            out.active+=1;
            arms[v]|=FLAG;
            arms[h]|=FLAG<<32;
        }
    }
    charge(used,cap,1)?;
    off[n]=out.active;
    Ok(out)
}
fn fixture(off: &[usize], dst: &[usize], arms: &[u64], core: usize) {
    let n=arms.len() as u64;
    let q=dst.len() as u64;
    let prefix=17;
    let mut used=prefix;
    let base=old(off,dst,arms,3,20_000_000,&mut used).unwrap();
    let old_cost=n+3*base.h+2*q;
    assert_eq!(used,prefix+old_cost);
    let mut eo=vec![0]; let mut ed=vec![]; let mut ef=arms.to_vec();
    for v in 0..arms.len() {
        for &h in &dst[off[v]..off[v+1]] {
            if old_lane(arms[v],0)*old_lane(arms[h],2)!=0 {
                ed.push(h); ef[v]|=FLAG; ef[h]|=FLAG<<32;
            }
        }
        eo.push(ed.len());
    }
    let a=ed.len() as u64;
    assert_eq!(base.active,ed.len());
    let cost=old_cost+n+1+5*a;
    let cap=prefix+cost;
    let (mut o,mut d,mut f)=(off.to_vec(),dst.to_vec(),arms.to_vec());
    let mut used=prefix;
    assert_eq!(replacement(&mut o,&mut d,&mut f,core,cap,&mut used),Ok(base));
    assert_eq!(used,cap);
    assert_eq!(o,eo); assert_eq!(&d[..ed.len()],ed.as_slice()); assert_eq!(f,ef);
    for (w,x) in f.iter().zip(arms) {
        for i in 0..4 { assert_eq!(lane(*w,i),old_lane(*x,i)); }
    }
    let mut used=prefix;
    assert_eq!(replacement(&mut off.to_vec(),&mut dst.to_vec(),&mut arms.to_vec(),core,cap-1,&mut used),Err(Stop::Cap));
    assert!(used<=cap-1);
}
#[test]
fn exhaustive_two_vertex_ternary_lanes() {
    for graph in 0..16usize {
        let mut off=vec![0]; let mut dst=vec![];
        for v in 0..2 {
            for h in 0..2 { if graph&(1<<(2*v+h))!=0 { dst.push(h); } }
            off.push(dst.len());
        }
        for mut digits in 0..6561u64 {
            let mut arms=[0u64;2];
            for w in &mut arms { for i in 0..4 { *w|=(digits%3)<<(16*i); digits/=3; } }
            fixture(&off,&dst,&arms,2);
        }
    }
}
#[test]
fn maximum_lane_self_loop_and_prior_marks() {
    let full=MASK|(MASK<<16)|(MASK<<32)|(MASK<<48);
    fixture(&[0,2,4],&[0,1,0,1],&[full,full],32767);
    fixture(&[0,2,3,3],&[1,2,2],&[1,1|(2<<16)|(3<<32),4<<32],4);
    fixture(&[0],&[],&[],0);
    let (mut o,mut d,mut f)=([0,1],[0],[full]);
    let mut used=17;
    assert_eq!(replacement(&mut o,&mut d,&mut f,32768,100,&mut used),Err(Stop::Guard));
    assert_eq!((o,d,f,used),([0,1],[0],[full],17));
}
#[test]
fn checked_arithmetic_and_prefix_refusal() {
    let mut s=u64::MAX;
    assert_eq!(add_product(&mut s,1,1),Err(Stop::Overflow));
    assert_eq!(s,u64::MAX);
    assert_eq!(add_product(&mut s,u64::MAX,2),Err(Stop::Overflow));
    let mut used=u64::MAX;
    assert_eq!(charge(&mut used,u64::MAX,1),Err(Stop::Overflow));
    assert_eq!(used,u64::MAX);
    let mut used=18;
    assert_eq!(charge(&mut used,17,1),Err(Stop::Cap));
    assert_eq!(used,18);
}
