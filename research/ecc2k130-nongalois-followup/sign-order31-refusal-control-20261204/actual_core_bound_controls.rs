// Append to the immutable actual_carry.rs source (see REPORT.md).
// Matched derivative of scc_index_controls.rs (blob 06d50693803d68b981740245db9a75f7dfd3368e).
// Small-fixture reference only: no production integration, no frozen census.
#[cfg(test)]
mod actual_core_bound_controls {
    use super::*;


    const SHIFT: u32 = 18;
    const MASK: u64 = (1 << SHIFT) - 1;
    fn pack(i: u64, j: u64) -> Option<u64> {
        if i >= 200_000 || j >= 32_767 { return None; }
        Some(i | (j << SHIFT))
    }
    fn assign(ids: &mut [u64], sizes: &mut [i32], core: &[usize], cap: u64) -> Option<u64> {
        // Small-control modeled charge, not the production meter.
        let units = 9u64.checked_mul(u64::try_from(core.len()).ok()?)?;
        if units > cap || core.len() > 32_767 { return None; }
        // Preflight is deliberately separate and unpriced: only for qualification.
        if core.windows(2).any(|w| w[0] >= w[1]) ||
            sizes.iter().any(|&x| x <= 0) ||
            core.iter().any(|&u| ids.get(u).map_or(true, |&i| i >= 200_000 || i >= sizes.len() as u64)) {
            return None;
        }
        for &u in core {
            let i = ids[u] as usize;
            let j = if sizes[i] > 0 { 0 } else { -sizes[i] };
            ids[u] = pack(i as u64, j as u64).unwrap();
            sizes[i] = -(j+1);
        }
        Some(units)
    }
    // Test-only atomic admission: all modeled charges preflighted before mutation.
    // Preflight scans, fixture allocation and reference checking are not production-priced.
    fn assign_bound(ids: &mut [u64], sizes: &mut [i32], core: &[usize],
                    max_units: u64, cap: u64) -> Option<(u64, usize)> {
        if !(1..=2).contains(&max_units) { return None; }
        let c = u64::try_from(core.len()).ok()?;
        let units = (9u64 + max_units).checked_mul(c)?.checked_add(2)?;
        if units > cap || core.len() > 32_767 { return None; }
        if core.windows(2).any(|w| w[0] >= w[1]) ||
            sizes.iter().any(|&x| x <= 0) ||
            core.iter().any(|&u| ids.get(u).map_or(true, |&i| i >= 200_000 || i >= sizes.len() as u64)) {
            return None;
        }
        let mut k = 0usize;
        for &u in core {
            let i = ids[u] as usize;
            let j = if sizes[i] > 0 { 0 } else { -sizes[i] };
            ids[u] = pack(i as u64, j as u64).unwrap();
            sizes[i] = -(j+1);
            k = k.max((j+1) as usize);
        }
        Some((units,k))
    }
    fn decode(v: usize, ids: &[u64], core: &[usize]) -> Option<(usize,usize)> {
        if core.binary_search(&v).is_err() { return None; }
        Some(((ids[v] & MASK) as usize,(ids[v] >> SHIFT) as usize))
    }

    #[test]
    fn packing_membership_and_budget() {
        let original = vec![2,0,2,1,0,2];
        let counts = vec![2,1,3];
        let mut ids = original.clone();
        let mut sizes = counts.clone();
        let core = [0,1,4,5];
        assert_eq!(assign(&mut ids,&mut sizes,&core,35),None);
        assert_eq!(ids,original);
        assert_eq!(sizes,counts);
        assert_eq!(assign(&mut ids,&mut sizes,&core,36),Some(36));
        assert_eq!(sizes,[-2,1,-2]);
        assert_eq!(decode(0,&ids,&core),Some((2,0)));
        assert_eq!(decode(2,&ids,&core),None);
        assert_eq!(decode(5,&ids,&core),Some((2,1)));
        assert_eq!(pack(199999,32766).map(|x|(x&MASK,x>>SHIFT)),Some((199999,32766)));
        assert_eq!(pack(200000,0),None);
        assert_eq!(pack(0,32767),None);
        assert_eq!(assign(&mut [],&mut [],&[],0),Some(0));
        for m in [1u64,2] {
            assert_eq!(assign_bound(&mut [],&mut [],&[],m,1),None);
            assert_eq!(assign_bound(&mut [],&mut [],&[],m,2),Some((2,0)));
            let mut a = original.clone();
            let mut b = counts.clone();
            assert_eq!(assign_bound(&mut a,&mut b,&core,m,(9+m)*4+1),None);
            assert_eq!((&a,&b),(&original,&counts));
            assert_eq!(assign_bound(&mut a,&mut b,&core,m,(9+m)*4+2),Some(((9+m)*4+2,2)));
            assert_eq!(a,ids);
            assert_eq!(b,[-2,1,-2]);
        }
        let mut ids = vec![0,0];
        let mut sizes = vec![2];
        assert_eq!(assign(&mut ids,&mut sizes,&[0,0],18),None);
        assert_eq!(ids,[0,0]);
        assert_eq!(sizes,[2]);
        assert_eq!(assign(&mut ids,&mut sizes,&[0,1],18),Some(18));
        assert_eq!(decode(1,&ids,&[0,1]),Some((0,1)));
    }

    fn qualify(p: &Poly) -> (bool, bool, u64) {
        let b = Box4::new(p).unwrap();
        let n = b.size() as usize;
        assert!(n <= 128, "small-fixture state guard");
        let r = Residues::new(&b, 4);
        let mut meter = Budget::new();
        let d = quotient_distances(p, &b, &r, 3, &mut meter).unwrap();
        let cls = classes(p, &b, &r, 3, &d, &mut meter).unwrap();
        let (g, _) = graph_from_classes(&b, &r, &cls, &mut meter).unwrap();
        let s: Vec<_> = (0..n).map(|v| deficit(b.decode(v), 3)).collect();
        // Exact small-graph reachability oracle, not a production SCC algorithm.
        let mut reach = vec![vec![false; n]; n];
        for v in 0..n {
            reach[v][v] = true;
            for &w in g.neighbors(v) { reach[v][w as usize] = true; }
        }
        for h in 0..n {
            for v in 0..n {
                meter.charge(n as u64).unwrap();
                if reach[v][h] {
                    for w in 0..n {
                        let bit = reach[h][w];
                        reach[v][w] |= bit;
                    }
                }
            }
        }
        let same = |v: usize, w: usize| reach[v][w] && reach[w][v];
        let mut incoming = vec![Vec::<(usize, u32)>::new(); n];
        let mut outgoing = vec![Vec::<(usize, u32)>::new(); n];
        let mut middle = vec![Vec::<usize>::new(); n];
        // Candidate extraction: forward source, destination and aligned coefficient.
        for v in 0..n {
            meter.charge(1).unwrap();
            for i in g.offset[v]..g.offset[v+1] {
                meter.charge(1).unwrap();
                let w = g.edge[i] as usize;
                let x = u32::from(g.coefficient[i]);
                if !same(v,w) { continue; }
                assert!((1..8).contains(&x));
                let slack = x.trailing_zeros() as i32 + s[w] - s[v] - i32::from(s[w]>0);
                assert!(slack >= 0);
                match (s[v] == 0, s[w] == 0) {
                    (true,false) if slack < 2 => incoming[w].push((v,(x << (s[w]-1)) & 3)),
                    (false,true) if slack < 2 => {
                        assert_eq!(x % (1u32 << s[v]),0);
                        outgoing[v].push((w,(x >> s[v]) & 3));
                    },
                    (false,false) if slack == 0 => middle[v].push(w),
                    _ => (),
                }
            }
        }
        // The small oracle supplies raw SCC IDs. No production SCC pass is changed.
        let mut ids = vec![0u64;n];
        let mut sizes = vec![0i32;n];
        for v in 0..n {
            let representative = (0..n).find(|&w| same(v,w)).unwrap();
            ids[v] = representative as u64;
            sizes[representative] += 1;
        }
        // Compact only nonempty SCC IDs (test oracle, not charged production work).
        let mut remap = vec![usize::MAX;n];
        let mut compact = Vec::new();
        for (i,&size) in sizes.iter().enumerate() {
            if size > 0 { remap[i] = compact.len(); compact.push(size); }
        }
        for i in &mut ids { *i = remap[*i as usize] as u64; }
        let raw = ids.clone();
        let core: Vec<_> = (0..n).filter(|&v| s[v]==0).collect();
        let charge = 9 * core.len() as u64;
        let mut refused_ids = ids.clone();
        let mut refused_sizes = compact.clone();
        if charge > 0 {
            assert_eq!(assign(&mut refused_ids,&mut refused_sizes,&core,charge-1),None);
            assert_eq!(refused_ids,ids);
            assert_eq!(refused_sizes,compact);
        }
        let raw_sizes = compact.clone();
        assert_eq!(assign(&mut ids,&mut compact,&core,charge),Some(charge));
        // Independent histogram by raw-label scan, not the signed prefix state.
        let expected_counts: Vec<usize> = (0..raw_sizes.len())
            .map(|i| (0..n).filter(|&v| s[v]==0 && raw[v]==i as u64).count())
            .collect();
        let expected_k = expected_counts.iter().copied().max().unwrap_or(0);
        for (i,&count) in expected_counts.iter().enumerate() {
            assert_eq!(compact[i],if count==0 { raw_sizes[i] } else { -(count as i32) });
        }
        for m in [1u64,2] {
            let total = charge + m * core.len() as u64 + 2;
            let mut a = raw.clone();
            let mut b = raw_sizes.clone();
            assert_eq!(assign_bound(&mut a,&mut b,&core,m,total-1),None);
            assert_eq!((&a,&b),(&raw,&raw_sizes));
            assert_eq!(assign_bound(&mut a,&mut b,&core,m,total),Some((total,expected_k)));
            assert_eq!((&a,&b),(&ids,&compact));
            for v in 0..n {
                if s[v]!=0 { assert_eq!(a[v],raw[v]); }
            }
        }
        println!("certified_test_k={expected_k} core_count={} modeled_base={charge}",core.len());
        for v in 0..n {
            let expected = if s[v]==0 {
                Some((raw[v] as usize,(0..v).filter(|&w| s[w]==0 && raw[w]==raw[v]).count()))
            } else { None };
            assert_eq!(decode(v,&ids,&core),expected);
        }
        let mut bc: Vec<Vec<Vec<u32>>> = compact.iter().map(|&c| {
            let k = if c < 0 { (-c) as usize } else { 0 };
            vec![vec![0;k];k]
        }).collect();
        let mut bnc = bc.clone();
        for j in 0..n {
            for &(v,bw) in &incoming[j] {
                for &(w,cw) in &outgoing[j] {
                    meter.charge(1).unwrap();
                    let (i,r) = decode(v,&ids,&core).unwrap();
                    let (h,c) = decode(w,&ids,&core).unwrap();
                    assert_eq!(i,h);
                    bc[i][r][c] = (bc[i][r][c] + 2*bw*cw) & 7;
                }
                if bw & 1 == 1 {
                    for &h in &middle[j] {
                        meter.charge(1).unwrap();
                        for &(w,cw) in &outgoing[h] {
                            meter.charge(1).unwrap();
                            if cw & 1 == 1 {
                                let (i,r) = decode(v,&ids,&core).unwrap();
                                let (h,c) = decode(w,&ids,&core).unwrap();
                                assert_eq!(i,h);
                                bnc[i][r][c] ^= 4;
                            }
                        }
                    }
                }
            }
        }
        // Independent scalar path reference: original CSR coefficients, no slack
        // filter, no normalization and no extracted supports.
        let mut ref_bc = vec![vec![0u32;n];n];
        let mut ref_bnc = ref_bc.clone();
        for v in 0..n {
            if s[v] != 0 { continue; }
            for i in g.offset[v]..g.offset[v+1] {
                meter.charge(1).unwrap();
                let j = g.edge[i] as usize;
                if s[j] == 0 || !same(v,j) { continue; }
                let x = u32::from(g.coefficient[i]);
                for t in g.offset[j]..g.offset[j+1] {
                    meter.charge(1).unwrap();
                    let h = g.edge[t] as usize;
                    if !same(j,h) { continue; }
                    let y = u32::from(g.coefficient[t]);
                    if s[h] == 0 {
                        ref_bc[v][h] = (ref_bc[v][h] + x*y) & 7;
                    } else {
                        for z in g.offset[h]..g.offset[h+1] {
                            meter.charge(1).unwrap();
                            let w = g.edge[z] as usize;
                            if s[w] == 0 && same(h,w) {
                                ref_bnc[v][w] = (ref_bnc[v][w] + x*y*u32::from(g.coefficient[z])) & 7;
                            }
                        }
                    }
                }
            }
        }
        for v in 0..n {
            for w in 0..n {
                let actual = match (decode(v,&ids,&core),decode(w,&ids,&core)) {
                    (Some((i,r)),Some((h,c))) if i==h => (bc[i][r][c],bnc[i][r][c]),
                    _ => (0,0)
                };
                assert_eq!(actual,(ref_bc[v][w],ref_bnc[v][w]));
            }
        }
        let asymmetric = |m: &[Vec<u32>]| (0..n).any(|v| (0..n).any(|w| m[v][w] != m[w][v]));
        (asymmetric(&ref_bc),asymmetric(&ref_bnc),meter.used)
    }

    #[test]
    fn actual_forward_paths_and_orientation() {
        let mut supports = Vec::new();
        for mask in 1u32..64 {
            supports.push((0u16..6).filter(|&i| mask & (1u32 << i) != 0)
                .map(|i| [i,0,0,0]).collect::<Vec<_>>());
        }
        supports.push(vec![[3,2,0,0],[4,3,0,0],[5,2,0,0]]);
        let (mut bc,mut bnc) = (0usize,0usize);
        for (id,support) in supports.iter().enumerate() {
            let (a,b,used) = qualify(&power(poly(support),3).unwrap());
            bc += usize::from(a);
            bnc += usize::from(b);
            println!("fixture={id} asymmetric_bc={a} asymmetric_bnc={b} oracle_visits={used}");
        }
        println!("asymmetric_bc_rows={bc} asymmetric_bnc_rows={bnc}");
        assert_eq!((bc,bnc),(35,31),"source-bound predecessor orientation counts");
    }
}
