// Append to the immutable actual_carry.rs source (see REPORT.md).
// Small-fixture reference only: no production integration, no frozen census.
#[cfg(test)]
mod forward_support_controls {
    use super::*;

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
        let mut bc = vec![vec![0u32;n];n];
        let mut bnc = bc.clone();
        for j in 0..n {
            for &(v,bw) in &incoming[j] {
                for &(w,cw) in &outgoing[j] {
                    meter.charge(1).unwrap();
                    bc[v][w] = (bc[v][w] + 2*bw*cw) & 7;
                }
                if bw & 1 == 1 {
                    for &h in &middle[j] {
                        meter.charge(1).unwrap();
                        for &(w,cw) in &outgoing[h] {
                            meter.charge(1).unwrap();
                            if cw & 1 == 1 { bnc[v][w] ^= 4; }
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
        assert_eq!(bc,ref_bc);
        assert_eq!(bnc,ref_bnc);
        let asymmetric = |m: &[Vec<u32>]| (0..n).any(|v| (0..n).any(|w| m[v][w] != m[w][v]));
        (asymmetric(&bc),asymmetric(&bnc),meter.used)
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
        assert!(bc+bnc>0,"nonvacuity: no asymmetric actual-carry contribution");
    }
}
