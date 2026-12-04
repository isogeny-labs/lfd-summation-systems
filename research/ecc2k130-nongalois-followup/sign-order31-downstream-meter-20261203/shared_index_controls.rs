//! Standalone shared-layout correctness controls, not a production meter.
use std::collections::BTreeSet;

#[derive(Clone, Debug, PartialEq, Eq)]
struct Layout {
    rows: Vec<u32>,
    cols: Vec<u32>,
}

#[derive(Debug, PartialEq, Eq)]
enum Error { Alias, Layout, Size, Tail }

fn shape(l: &Layout) -> Result<(usize, usize, u64), Error> {
    if l.rows.iter().collect::<BTreeSet<_>>().len() != l.rows.len()
        || l.cols.iter().collect::<BTreeSet<_>>().len() != l.cols.len() {
        return Err(Error::Alias);
    }
    let w = l.cols.len().checked_add(63).ok_or(Error::Size)? / 64;
    let n = l.rows.len().checked_mul(w).ok_or(Error::Size)?;
    let rem = l.cols.len() % 64;
    let tail = if rem == 0 { u64::MAX } else { (1u64 << rem) - 1 };
    Ok((w, n, tail))
}

// All validation precedes mutation. Strict equality of ordered labels is
// intentional: no hidden permutation, label alias, or transposition.
fn combine(
    weighted: &Layout, parity: &Layout,
    low: &[u64], high: &mut [u64], p: &[u64],
) -> Result<(), Error> {
    let (w, n, tail) = shape(weighted)?;
    shape(parity)?;
    if weighted != parity { return Err(Error::Layout); }
    if low.len() != n || high.len() != n || p.len() != n {
        return Err(Error::Size);
    }
    if w != 0 {
        for row in 0..weighted.rows.len() {
            let last = row * w + w - 1;
            if (low[last] | high[last] | p[last]) & !tail != 0 {
                return Err(Error::Tail);
            }
        }
    }
    for (h, bit) in high.iter_mut().zip(p) { *h ^= *bit; }
    Ok(())
}

#[test]
fn exhaustive_two_by_two() {
    let l = Layout { rows: vec![9, 3], cols: vec![4, 8] };
    for v in 0u32..256 {
        for pm in 0u32..16 {
            let (mut low, mut high, mut p) = ([0u64;2], [0u64;2], [0u64;2]);
            for k in 0..4 {
                let a = (v >> (2*k)) & 3;
                low[k/2] |= u64::from(a & 1) << (k%2);
                high[k/2] |= u64::from(a >> 1) << (k%2);
                p[k/2] |= u64::from((pm >> k) & 1) << (k%2);
            }
            combine(&l, &l, &low, &mut high, &p).unwrap();
            for k in 0..4 {
                let expect = (2*((v >> (2*k)) & 3) + 4*((pm >> k)&1)) % 8;
                let got = 2*((low[k/2] >> (k%2))&1) + 4*((high[k/2] >> (k%2))&1);
                assert_eq!(got, u64::from(expect));
            }
        }
    }
}

#[test]
fn mismatches_and_alias_refuse_without_mutation() {
    let l = Layout { rows: vec![9, 3], cols: vec![4, 8] };
    let cases = [
        (Layout { rows: vec![3,9], cols: l.cols.clone() }, Error::Layout),
        (Layout { rows: l.rows.clone(), cols: vec![8,4] }, Error::Layout),
        (Layout { rows: l.cols.clone(), cols: l.rows.clone() }, Error::Layout),
        (Layout { rows: vec![9,9], cols: l.cols.clone() }, Error::Alias),
        (Layout { rows: l.rows.clone(), cols: vec![4,4] }, Error::Alias),
        (Layout { rows: l.rows.clone(), cols: vec![4,7] }, Error::Layout),
    ];
    for (bad, err) in cases {
        let mut high = [1,2];
        assert_eq!(combine(&l, &bad, &[0,0], &mut high, &[1,1]), Err(err));
        assert_eq!(high, [1,2]);
    }
    let bad = Layout { rows: vec![9,9], cols: l.cols.clone() };
    let mut high = [1,2];
    assert_eq!(combine(&bad, &bad, &[0,0], &mut high, &[1,1]), Err(Error::Alias));
    assert_eq!(high, [1,2]);
    assert_eq!(combine(&l, &l, &[0], &mut high, &[1,1]), Err(Error::Size));
    assert_eq!(high, [1,2]);
}

#[test]
fn tail_and_word_boundaries() {
    for cols in [0usize,1,63,64,65,129] {
        let l = Layout { rows: vec![10,20], cols: (0..cols as u32).collect() };
        let (w,n,tail) = shape(&l).unwrap();
        let mut low = vec![0;n];
        let mut high = vec![0;n];
        let mut p = vec![0;n];
        if cols != 0 {
            p[w-1] = 1 << ((cols-1)%64);
            p[2*w-1] = 1 << ((cols-1)%64);
        }
        combine(&l,&l,&low,&mut high,&p).unwrap();
        assert_eq!(high,p);
        if w != 0 && tail != u64::MAX {
            let bad = !tail & (!tail).wrapping_neg();
            let j = 2*w-1;
            let good = high.clone();
            low[j] = bad;
            assert_eq!(combine(&l,&l,&low,&mut high,&p), Err(Error::Tail));
            assert_eq!(high,good);
            low[j] = 0;
            p[j] |= bad;
            assert_eq!(combine(&l,&l,&low,&mut high,&p), Err(Error::Tail));
            assert_eq!(high,good);
            p[j] &= tail;
            high[j] |= bad;
            let before = high.clone();
            assert_eq!(combine(&l,&l,&low,&mut high,&p), Err(Error::Tail));
            assert_eq!(high,before);
        }
    }
    let empty = Layout { rows: vec![], cols: vec![1,2] };
    combine(&empty,&empty,&[],&mut [],&[]).unwrap();
}
