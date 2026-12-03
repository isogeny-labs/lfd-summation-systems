//! Small deterministic qualification of the proposed packed active-arm flags.
//! Not the frozen production instrument. The meter counts declared logical units,
//! not elapsed time or a qualified full production budget.
const FLAG: u64 = 0x8000;
const MASK: u64 = 0x7fff;
#[derive(Debug, PartialEq, Eq)]
enum Refusal { Guard, Budget }
fn count(w: u64, lane: usize) -> u64 { (w >> (16*lane)) & MASK }
fn charge(used: &mut u64, cap: u64, delta: u64) -> Result<(), Refusal> {
    if delta > cap - *used { return Err(Refusal::Budget); }
    *used += delta; Ok(())
}
// Inputs: validated unique CSR; all counts finalized; no flags yet; core guard
// bounds all four counts. On ANY refusal discard mutated buffers.
fn compact(off: &mut [usize], dst: &mut [usize], packed: &mut [u64],
           core: usize, cap: u64, used: &mut u64) -> Result<(usize,u64),Refusal> {
    if core > MASK as usize { return Err(Refusal::Guard); }
    let n = packed.len();
    assert_eq!(off.len(), n+1);
    assert_eq!(off[0],0);
    assert_eq!(off[n],dst.len());
    let mut w = 0;
    let mut paths = 0u64;
    for j in 0..n {
        let (lo,hi) = (off[j],off[j+1]);
        charge(used,cap,1)?;
        off[j]=w;
        for i in lo..hi {
            let h=dst[i];
            charge(used,cap,1)?;
            let (b,c)=(count(packed[j],0),count(packed[h],2));
            if b==0 || c==0 { continue; }
            charge(used,cap,4)?;
            assert!(w<=i);
            dst[w]=h; w+=1;
            packed[j] |= FLAG;
            packed[h] |= FLAG << 32;
            paths += b*c;
        }
    }
    charge(used,cap,1)?;
    off[n]=w;
    Ok((w,paths))
}
#[test]
fn exhaustive_three_vertex_projection() {
    for graph in 0..512usize {
        let mut offsets=vec![0usize];
        let mut dest=vec![];
        for j in 0..3 { for h in 0..3 {
            if graph & (1 << (3*j+h)) != 0 { dest.push(h); }
        } offsets.push(dest.len()); }
        for arms in 0..64usize {
            let orig: Vec<u64>=(0..3).map(|j| {
                let b=((arms>>j)&1) as u64;
                let c=((arms>>(3+j))&1) as u64;
                b | (c<<32) | (2<<16) | (3<<48)
            }).collect();
            // Independent out-of-place oracle, from original data only.
            let mut eo=vec![0usize]; let mut ed=vec![];
            let mut ef=orig.clone(); let mut wp=0;
            for j in 0..3 {
                for &h in &dest[offsets[j]..offsets[j+1]] {
                    if orig[j]&1!=0 && (orig[h]>>32)&1!=0 {
                        ed.push(h); ef[j]|=FLAG; ef[h]|=FLAG<<32; wp+=1;
                    }
                }
                eo.push(ed.len());
            }
            let expected=(4+dest.len()+4*ed.len()) as u64;
            let mut o=offsets.clone(); let mut d=dest.clone(); let mut f=orig.clone();
            let mut used=0;
            assert_eq!(compact(&mut o,&mut d,&mut f,3,expected,&mut used),Ok((ed.len(),wp)));
            assert_eq!(o,eo); assert_eq!(&d[..ed.len()],ed.as_slice());
            assert_eq!(f,ef); assert_eq!(used,expected);
            for j in 0..3 { for lane in 0..4 {
                assert_eq!(count(f[j],lane),count(orig[j],lane));
            }}
            let mut used=0;
            assert_eq!(compact(&mut offsets.clone(),&mut dest.clone(),&mut orig.clone(),3,expected-1,&mut used),Err(Refusal::Budget));
            assert!(used<=expected-1);
        }
    }
}
#[test]
fn guard_and_self_loop_maximum() {
    let orig=MASK|(MASK<<32)|(9<<16)|(11<<48);
    let mut o=[0,1]; let mut d=[0]; let mut f=[orig]; let mut used=0;
    assert_eq!(compact(&mut o,&mut d,&mut f,32768,7,&mut used),Err(Refusal::Guard));
    assert_eq!((o,d,f,used),([0,1],[0],[orig],0));
    assert_eq!(compact(&mut o,&mut d,&mut f,32767,7,&mut used),Ok((1,MASK*MASK)));
    assert_eq!(used,7);
    assert_eq!(f[0],orig|FLAG|(FLAG<<32));
    assert_eq!((count(f[0],0),count(f[0],2)),(MASK,MASK));
}
