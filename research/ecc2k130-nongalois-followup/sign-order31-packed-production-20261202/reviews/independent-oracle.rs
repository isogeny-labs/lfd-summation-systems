// Append to the exact production source and compile as a Rust 1.90.0 test.
// Independent review instrument: no production decoding, destination function,
// residue-class enumeration, SCC algorithm, deficit function or packed lanes
// are used by the reference computations below.
#[cfg(test)]
mod independent_projection {
    use super::*;

    #[derive(Default)]
    struct Totals {
        cases: u64,
        empty: u64,
        raw_edges: u64,
        retained_edges: u64,
        deleted_edges: u64,
        w1: u64,
        w2: u64,
        exact_caps: u64,
        refused_caps: u64,
    }

    fn order(mut a: u32) -> u32 {
        assert!(a > 0);
        let mut v = 0;
        while a % 2 == 0 {
            a /= 2;
            v += 1;
        }
        v
    }

    fn reference_deficit(c: Exp, k: u32) -> u8 {
        for j in 0..k - 1 {
            let divisor = 1u16 << (j + 1);
            if c.iter().any(|x| x % divisor != 0) {
                return (k - 1 - j) as u8;
            }
        }
        0
    }

    fn coordinates(b: &Box4) -> Vec<Exp> {
        let mut out = Vec::new();
        for x3 in b.lo[3]..=b.hi[3] {
            for x2 in b.lo[2]..=b.hi[2] {
                for x1 in b.lo[1]..=b.hi[1] {
                    for x0 in b.lo[0]..=b.hi[0] {
                        out.push([x0, x1, x2, x3]);
                    }
                }
            }
        }
        out
    }

    fn matrix_from_coordinates(p: &Poly, cs: &[Exp]) -> Vec<Vec<u32>> {
        let n = cs.len();
        let mut m = vec![vec![0; n]; n];
        for (v, c) in cs.iter().enumerate() {
            for (w, d) in cs.iter().enumerate() {
                let signed =
                    std::array::from_fn::<i32, 4, _>(|j| 2 * i32::from(d[j]) - i32::from(c[j]));
                if signed.iter().any(|&x| !(0..=65535).contains(&x)) {
                    continue;
                }
                let e = signed.map(|x| x as u16);
                m[v][w] = p.get(&e).copied().unwrap_or(0);
            }
        }
        m
    }

    fn reachability(m: &[Vec<u32>]) -> Vec<Vec<bool>> {
        let n = m.len();
        let mut r: Vec<Vec<bool>> = m
            .iter()
            .map(|row| row.iter().map(|&x| x != 0).collect())
            .collect();
        for (i, row) in r.iter_mut().enumerate() {
            row[i] = true;
        }
        for via in 0..n {
            for a in 0..n {
                for b in 0..n {
                    if r[a][via] && r[via][b] {
                        r[a][b] = true;
                    }
                }
            }
        }
        r
    }

    fn verify_case(p: &Poly, k: u32, totals: &mut Totals) {
        totals.cases += 1;
        if p.is_empty() {
            totals.empty += 1;
            return;
        }
        let b = Box4::new(p).unwrap();
        let cs = coordinates(&b);
        let n = cs.len();
        assert!(n <= 81, "dense oracle has a separate small-state ceiling");
        let s: Vec<_> = cs.iter().map(|&c| reference_deficit(c, k)).collect();
        for v in 0..n {
            assert_eq!(b.decode(v), cs[v]);
            assert_eq!(deficit(b.decode(v), k) as u8, s[v]);
        }
        let original = matrix_from_coordinates(p, &cs);
        let mut budget = Budget::new();
        let residues = Residues::new(&b, 1 << (k - 1));
        let distances = quotient_distances(p, &b, &residues, k, &mut budget).unwrap();
        let cls = classes(p, &b, &residues, k, &distances, &mut budget).unwrap();
        let (g, reverse) = graph_from_classes(&b, &residues, &cls, &mut budget).unwrap();
        let mut kept = vec![vec![0u32; n]; n];
        for (v, row) in kept.iter_mut().enumerate() {
            for i in g.offset[v]..g.offset[v + 1] {
                let w = g.edge[i] as usize;
                assert!(w < n);
                assert_eq!(row[w], 0, "duplicate aggregate edge at {v},{w}");
                row[w] = u32::from(g.coefficient[i]);
                assert_eq!(row[w], original[v][w], "coordinate/coefficient mismatch");
            }
        }
        assert_eq!(g.edge.len() as u64, cls.edges);
        assert_eq!(g.coefficient.len(), g.edge.len());
        assert_eq!(reverse.edge.len(), g.edge.len());

        // A removed raw edge may not lie on an individually surviving closed
        // walk. Check using full real-graph shortest return costs, independent
        // of the residue relaxation used by production.
        let mut costs = vec![vec![k; n]; n];
        for a in 0..n {
            costs[a][a] = 0;
            for d in 0..n {
                if original[a][d] != 0 {
                    costs[a][d] = costs[a][d].min(order(original[a][d]));
                }
            }
        }
        for via in 0..n {
            for a in 0..n {
                for d in 0..n {
                    costs[a][d] = costs[a][d].min((costs[a][via] + costs[via][d]).min(k));
                }
            }
        }
        for a in 0..n {
            for d in 0..n {
                if original[a][d] != 0 {
                    totals.raw_edges += 1;
                    if kept[a][d] == 0 {
                        totals.deleted_edges += 1;
                        assert!(order(original[a][d]) + costs[d][a] >= k);
                    }
                }
            }
        }
        totals.retained_edges += g.edge.len() as u64;
        let reach = reachability(&kept);
        let mut internal = vec![Vec::<(usize, u32)>::new(); n];
        let mut cyclic_edges = 0u64;
        let mut eligible_arms = 0u64;
        let mut projected_edges = 0u64;
        let mut arm_endpoints = std::collections::BTreeSet::new();
        for a in 0..n {
            for d in 0..n {
                let x = kept[a][d];
                if x == 0 || !reach[d][a] {
                    continue;
                }
                internal[a].push((d, x));
                cyclic_edges += 1;
                let slack =
                    order(x) as i32 + i32::from(s[d]) - i32::from(s[a]) - i32::from(s[d] != 0);
                assert!(slack >= 0);
                if (s[a] == 0) != (s[d] == 0) && slack < (k - 1) as i32 {
                    eligible_arms += 1;
                    arm_endpoints.insert(if s[a] == 0 { d } else { a });
                } else if k == 3 && s[a] != 0 && s[d] != 0 && slack == 0 {
                    projected_edges += 1;
                }
            }
        }
        let cyclic_vertices = internal.iter().filter(|row| !row.is_empty()).count() as u64;
        let mut w1 = 0u64;
        let mut w2 = 0u64;
        let modulus = 1 << k;
        // Enumerate each path and multiply actual coefficients modulo 2^k.
        // No valuation/slack/histogram shortcut is used by the count oracle.
        for a in 0..n {
            if s[a] != 0 {
                continue;
            }
            for &(i, x) in &internal[a] {
                if s[i] == 0 {
                    continue;
                }
                for &(j, y) in &internal[i] {
                    if s[j] == 0 {
                        if x * y % modulus != 0 {
                            w1 += 1;
                        }
                    } else {
                        for &(d, z) in &internal[j] {
                            if s[d] == 0 && x * y * z % modulus != 0 {
                                w2 += 1;
                            }
                        }
                    }
                }
            }
        }
        let core_states = s.iter().filter(|&&x| x == 0).count() as u64;
        let words = arm_endpoints.len() as u64;
        let extra = 4 * n as u64
            + 1
            + eligible_arms
            + 3 * projected_edges
            + if k == 3 { 3 } else { 1 } * words;
        let before = budget.used;
        let exact_total = before + 3 * (n + g.edge.len()) as u64 + extra;
        let clone_reverse = || Reverse {
            offset: reverse.offset.clone(),
            edge: reverse.edge.clone(),
        };
        let out = cyclic_project(&g, clone_reverse(), &b, k, &mut budget).unwrap();
        assert_eq!((out.w1, out.w2), (w1, w2));
        assert_eq!(
            (out.cyclic_vertices, out.cyclic_edges),
            (cyclic_vertices, cyclic_edges)
        );
        assert_eq!((out.p, out.q), (eligible_arms, projected_edges));
        assert_eq!(out.nonzero_words, words);
        assert_eq!(out.core_states, core_states);
        assert_eq!(out.extra_units, extra);
        assert_eq!(out.baseline_scan_units, (n + g.edge.len()) as u64);
        assert_eq!(out.baseline_scc_units, 3 * (n + g.edge.len()) as u64);
        assert!(out.packed_capacity >= n && out.packed_capacity as u64 <= STATE_CAP);
        assert!(out.deficit_capacity >= n && out.deficit_capacity as u64 <= STATE_CAP);
        assert_eq!(out.forward_offset_capacity, g.offset.capacity());
        assert_eq!(out.forward_edge_capacity, g.edge.capacity());
        assert_eq!(out.coefficient_capacity, g.coefficient.capacity());
        assert_eq!(
            out.reverse_offset_capacity,
            reverse.offset.clone().capacity()
        );
        assert_eq!(out.reverse_edge_capacity, reverse.edge.clone().capacity());
        assert_eq!(out.packed_payload_bytes, 8 * out.packed_capacity);
        assert_eq!(
            out.added_payload_bytes,
            out.packed_payload_bytes + out.deficit_capacity
        );
        assert_eq!(budget.used, exact_total);
        totals.w1 += w1;
        totals.w2 += w2;
        let mut exact = Budget {
            used: before,
            limit: exact_total,
        };
        let replay = cyclic_project(&g, clone_reverse(), &b, k, &mut exact).unwrap();
        assert_eq!((replay.w1, replay.w2), (w1, w2));
        assert_eq!(exact.used, exact_total);
        totals.exact_caps += 1;
        let mut short = Budget {
            used: before,
            limit: exact_total - 1,
        };
        assert!(matches!(
            cyclic_project(&g, clone_reverse(), &b, k, &mut short),
            Err(ProjectionStop::Cap { cap: Cap::Work, .. })
        ));
        assert!(short.used <= short.limit);
        totals.refused_caps += 1;
    }

    #[test]
    fn real_carry_graphs_against_independent_coordinates_and_paths() {
        let mut t = Totals::default();
        // Exhaust every lattice-compatible coefficient on exponents 0..6.
        // This expands the former 0..4 controls and exercises up to seven
        // actual carry states through the integrated production pipeline.
        for k in [2u32, 3] {
            let modulus = 1u32 << k;
            let steps: Vec<_> = (0..=6u16)
                .map(|e| {
                    if e == 0 {
                        1
                    } else {
                        1u32 << ((k - 1).saturating_sub(order(u32::from(e))))
                    }
                })
                .collect();
            let radices: Vec<_> = steps.iter().map(|&d| modulus / d).collect();
            let count: u32 = radices.iter().product();
            assert_eq!(count, if k == 2 { 2048 } else { 8192 });
            for code in 0..count {
                let mut digits = code;
                let mut p = Poly::new();
                for e in 0..=6usize {
                    let a = (digits % radices[e]) * steps[e];
                    digits /= radices[e];
                    if a != 0 {
                        p.insert([e as u16, 0, 0, 0], a);
                    }
                }
                verify_case(&p, k, &mut t);
                if code % 257 == 17 {
                    let q = 1u16 << (k - 1);
                    let shifted = p
                        .iter()
                        .map(|(&e, &a)| ([e[0] + 2 * q, q, 0, 0], a))
                        .collect();
                    verify_case(&shifted, k, &mut t);
                }
            }
        }
        // Several active axes, and boxes fixed at nonzero residues with no
        // core states. These are not captured by the three-vertex masks.
        for k in [2u32, 3] {
            let q = 1u32 << (k - 1);
            for mask in 1..16 {
                let mut p = Poly::from([([0; 4], 1)]);
                for axis in 0..4 {
                    if mask & (1 << axis) != 0 {
                        let mut e = [0; 4];
                        e[axis] = 1;
                        p.insert(e, q);
                    }
                }
                verify_case(&p, k, &mut t);
                let fixed = p
                    .iter()
                    .map(|(&e, _)| {
                        let mut f = e;
                        f[3] += 1;
                        (f, q)
                    })
                    .collect();
                verify_case(&fixed, k, &mut t);
            }
            // Genuine two-dimensional powered coefficients with mixed odd
            // parts, using all nonempty subsets of the square vertices.
            for mask in 1..16 {
                let mut f = Poly::new();
                for j in 0..4 {
                    if mask & (1 << j) != 0 {
                        f.insert(
                            [(j % 2) as u16, (j / 2) as u16, 0, 0],
                            if j % 2 == 0 { 1 } else { 3 },
                        );
                    }
                }
                verify_case(&power(f, k).unwrap(), k, &mut t);
            }
        }
        assert_eq!(t.cases, 10_370);
        assert_eq!(t.empty, 2);
        assert_eq!(t.exact_caps, t.cases - t.empty);
        assert_eq!(t.refused_caps, t.cases - t.empty);
        assert_eq!(t.raw_edges, t.retained_edges + t.deleted_edges);
        println!("INDEPENDENT_PRODUCTION_ORACLE cases={} empty={} raw_edges={} retained_edges={} deleted_edges={} surviving_two_edge_paths={} surviving_three_edge_paths={} exact_cap_passes={} one_below_refusals={}",
            t.cases,t.empty,t.raw_edges,t.retained_edges,t.deleted_edges,t.w1,t.w2,t.exact_caps,t.refused_caps);
    }

    #[test]
    fn actual_capacity_guards_and_full_core_lane_refusal() {
        let b = Box4::bounds([0; 4], [0; 4]);
        for arm in 0..4 {
            let mut g = Graph {
                offset: vec![0, 0],
                edge: vec![],
                coefficient: vec![],
            };
            let mut r = Reverse {
                offset: vec![0, 0],
                edge: vec![],
            };
            let expected;
            match arm {
                0 => {
                    g.edge.try_reserve_exact(EDGE_CAP as usize + 1).unwrap();
                    expected = Cap::Edge;
                }
                1 => {
                    r.edge.try_reserve_exact(EDGE_CAP as usize + 1).unwrap();
                    expected = Cap::Edge;
                }
                2 => {
                    g.coefficient
                        .try_reserve_exact(EDGE_CAP as usize + 1)
                        .unwrap();
                    expected = Cap::Edge;
                }
                _ => {
                    g.offset.try_reserve_exact(STATE_CAP as usize + 2).unwrap();
                    expected = Cap::State;
                }
            }
            let mut budget = Budget::new();
            assert!(matches!(
                cyclic_project(&g, r, &b, 3, &mut budget),
                Err(ProjectionStop::Cap { cap, stage: "input-capacity", extra_units: 0 }) if cap==expected
            ));
            assert_eq!(budget.used, 0);
        }
        // A synthetic empty graph checks the conservative lane guard before
        // DFS. There are (65534/2+1)*(2/2+1)=65536 core-box states.
        // This is an allocation/guard control, not a frozen scientific graph.
        let b = Box4::bounds([0; 4], [65534, 2, 0, 0]);
        let n = 65535 * 3;
        assert_eq!(b.size(), n as u64);
        assert!(b.size() <= STATE_CAP);
        let g = Graph {
            offset: vec![0; n + 1],
            edge: vec![],
            coefficient: vec![],
        };
        let r = Reverse {
            offset: vec![0; n + 1],
            edge: vec![],
        };
        let mut budget = Budget::new();
        assert_eq!(
            cyclic_project(&g, r, &b, 2, &mut budget),
            Err(ProjectionStop::Overflow("core-lane-bound"))
        );
        assert_eq!(budget.used, n as u64);
        println!("INDEPENDENT_CAPACITY_GUARDS overcapacity_refusals=4 core_lane_refusal=1 guard_states=196605 core_states=65536");
    }
}
