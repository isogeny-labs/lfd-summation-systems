// Deterministic standalone small-control instrument; not the frozen graph.
// rustc 1.90.0 --test -O -C overflow-checks=yes -D warnings weighted_bc_controls.rs
// timeout 90s ./weighted_bc_controls --test-threads=1
#[derive(Clone, Copy, Default, Debug, PartialEq, Eq)]
struct Word { lo: u64, hi: u64 }

// Exact bitwise-operation schedule. XOR updates count as one unit each.
// No claim that this prices packing, visits, storage or the entire graph.
fn add_scaled(dst: &mut Word, src: Word, b: u8) -> u64 {
    match b {
        0 => 0,
        2 => { dst.hi ^= src.lo; 1 }
        1 | 3 => {
            let carry = dst.lo & src.lo;
            dst.hi ^= carry;
            dst.hi ^= src.hi;
            if b == 3 { dst.hi ^= src.lo; }
            dst.lo ^= src.lo;
            if b == 1 { 4 } else { 5 }
        }
        _ => panic!("non-mod4 input"),
    }
}
fn pack(row: &[u8]) -> Vec<Word> {
    let mut out = vec![Word::default(); row.len().div_ceil(64)];
    for (i, &v) in row.iter().enumerate() {
        assert!(v < 4);
        let bit = 1u64 << (i % 64);
        if v & 1 != 0 { out[i / 64].lo |= bit; }
        if v & 2 != 0 { out[i / 64].hi |= bit; }
    }
    out
}
fn unpack(row: &[Word], n: usize) -> Vec<u8> {
    (0..n).map(|i| (((row[i / 64].lo >> (i % 64)) & 1)
        | (((row[i / 64].hi >> (i % 64)) & 1) << 1)) as u8).collect()
}
fn packed(b: &[Vec<u8>], c: &[Vec<u8>], r: usize, cap: u64)
    -> Option<(Vec<Vec<u8>>, u64)> {
    let l = r.div_ceil(64);
    assert!(c.iter().all(|row| row.len() == r));
    let c: Vec<_> = c.iter().map(|row| pack(row)).collect();
    let mut work = 0u64;
    let mut output = Vec::new();
    for row in b {
        assert_eq!(row.len(), c.len());
        let mut dst = vec![Word::default(); l];
        for (&weight, src) in row.iter().zip(&c) {
            assert!(weight < 4);
            let units = [0u64, 4, 1, 5][weight as usize];
            // Charge only the declared word kernel, not dense test setup.
            work = work.checked_add(units.checked_mul(l as u64)?)?;
            if work > cap { return None; }
            for (d, &s) in dst.iter_mut().zip(src) {
                assert_eq!(add_scaled(d, s, weight), units);
            }
        }
        output.push(unpack(&dst, r));
    }
    Some((output, work))
}
fn scalar(b: &[Vec<u8>], c: &[Vec<u8>], r: usize) -> Vec<Vec<u8>> {
    b.iter().map(|row| (0..r).map(|j|
        row.iter().zip(c).fold(0u8, |acc, (&x, y)| (acc + x * y[j]) & 3)
    ).collect()).collect()
}
#[test]
fn exhaustive_two_by_two() {
    for v in 0u32..65536 {
        let digits: Vec<u8> = (0..8).map(|i| ((v >> (2*i)) & 3) as u8).collect();
        let b = vec![digits[0..2].to_vec(), digits[2..4].to_vec()];
        let c = vec![digits[4..6].to_vec(), digits[6..8].to_vec()];
        let (out, units) = packed(&b, &c, 2, u64::MAX).unwrap();
        assert_eq!(out, scalar(&b, &c, 2));
        let expected: u64 = b.iter().flatten().map(|&x| [0,4,1,5][x as usize]).sum();
        assert_eq!(units, expected);
        assert_eq!(packed(&b, &c, 2, units).unwrap().0, out);
        if units != 0 { assert!(packed(&b, &c, 2, units - 1).is_none()); }
    }
}
#[test]
fn boundaries_and_zero_dimensions() {
    let b = vec![vec![1,2,3], vec![3,1,0]];
    for r in [0,1,63,64,65,129] {
        let c: Vec<Vec<u8>> = (0..3).map(|j| (0..r).map(|i| ((i+j)%4) as u8).collect()).collect();
        let (out, units) = packed(&b,&c,r,u64::MAX).unwrap();
        assert_eq!(out,scalar(&b,&c,r));
        assert_eq!(units,14*r.div_ceil(64) as u64 + 5*r.div_ceil(64) as u64);
    }
    assert_eq!(packed(&[vec![]],&[],65,0).unwrap().0,vec![vec![0;65]]);
}
#[test]
fn normalized_arm_identity() {
    for s in 1..=2u32 {
        for b in 0..8u8 {
            for c in 0..8u8 {
                if c % (1 << s) != 0 { continue; }
                let bh = (b << (s-1)) & 3;
                let ch = c >> s;
                assert_eq!((b*c)&7, (2*bh*ch)&7);
            }
        }
    }
}
