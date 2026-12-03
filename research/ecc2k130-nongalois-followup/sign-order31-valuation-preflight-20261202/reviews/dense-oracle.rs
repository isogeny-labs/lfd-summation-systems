#[cfg(test)]
mod independent_dense_review {
    use super::*;
    fn original_matrix(p: &Poly, b: &Box4) -> Vec<Vec<u32>> {
        let n = b.size() as usize;
        let mut a = vec![vec![0; n]; n];
        for i in 0..n {
            for j in 0..n {
                let c = b.decode(i);
                let d = b.decode(j);
                let e: [i32; 4] = std::array::from_fn(|v| 2 * i32::from(d[v]) - i32::from(c[v]));
                if e.iter().all(|&v| (0..=65535).contains(&v)) {
                    a[i][j] = p.get(&e.map(|v| v as u16)).copied().unwrap_or(0);
                }
            }
        }
        a
    }
    fn candidate_matrix(p: &Poly, b: &Box4, k: u32) -> (Vec<Vec<u32>>, u64) {
        let mut budget = Budget::new();
        let r = Residues::new(b, 1 << (k - 1));
        let dist = quotient_distances(p, b, &r, k, &mut budget).unwrap();
        let cl = classes(p, b, &r, k, &dist, &mut budget).unwrap();
        let (g, _) = graph_from_classes(b, &r, &cl, &mut budget).unwrap();
        let n = b.size() as usize;
        let mut a = vec![vec![0; n]; n];
        for i in 0..n {
            for t in g.offset[i]..g.offset[i + 1] {
                let j = g.edge[t] as usize;
                assert_eq!(a[i][j], 0, "duplicate emitted edge");
                a[i][j] = u32::from(g.coefficient[t]);
            }
        }
        (a, cl.edges)
    }
    fn power_traces(a: &[Vec<u32>], k: u32) -> Vec<u32> {
        let n = a.len();
        let modulus = 1 << k;
        let mut cur = vec![vec![0; n]; n];
        for i in 0..n {
            cur[i][i] = 1;
        }
        let mut answer = Vec::new();
        for _ in 1..=8 {
            let mut next = vec![vec![0; n]; n];
            for i in 0..n {
                for j in 0..n {
                    next[i][j] = (0..n).map(|t| cur[i][t] * a[t][j]).sum::<u32>() % modulus;
                }
            }
            answer.push((0..n).map(|i| next[i][i]).sum::<u32>() % modulus);
            cur = next;
        }
        answer
    }
    fn verify(p: &Poly, k: u32) -> (u64, u64) {
        assert!(coefficient_lattice(p, k));
        if p.is_empty() {
            assert!(Box4::new(p).is_none());
            return (0, 0);
        }
        let b = Box4::new(p).unwrap();
        let a = original_matrix(p, &b);
        let (kept, reported_edges) = candidate_matrix(p, &b, k);
        let n = a.len();
        let mut d = vec![vec![k; n]; n];
        let mut original_edges = 0;
        let mut retained_edges = 0;
        for i in 0..n {
            d[i][i] = 0;
            for j in 0..n {
                if a[i][j] != 0 {
                    original_edges += 1;
                    d[i][j] = d[i][j].min(a[i][j].trailing_zeros());
                }
            }
        }
        for t in 0..n {
            for i in 0..n {
                for j in 0..n {
                    d[i][j] = d[i][j].min((d[i][t] + d[t][j]).min(k));
                }
            }
        }
        for i in 0..n {
            for j in 0..n {
                if kept[i][j] != 0 {
                    retained_edges += 1;
                    assert_eq!(kept[i][j], a[i][j], "altered coefficient");
                } else if a[i][j] != 0 {
                    assert!(
                        a[i][j].trailing_zeros() + d[j][i] >= k,
                        "removed affordable closed walk"
                    );
                }
            }
        }
        assert_eq!(reported_edges, retained_edges);
        assert_eq!(
            power_traces(&a, k),
            power_traces(&kept, k),
            "trace mismatch"
        );
        (original_edges, retained_edges)
    }
    #[test]
    fn exhaustive_lattice_coefficients_and_shifted_boxes() {
        let mut cases = 0u64;
        let mut original = 0u64;
        let mut kept = 0u64;
        for k in [2u32, 3] {
            let q = 1u16 << (k - 1);
            let choices: Vec<Vec<u32>> = (0..5u16)
                .map(|e| {
                    (0..(1u32 << k))
                        .filter(|&a| {
                            a == 0 || e % (1u16 << (k - 1).saturating_sub(a.trailing_zeros())) == 0
                        })
                        .collect()
                })
                .collect();
            let total = choices.iter().map(|x| x.len()).product::<usize>();
            for id in 0..total {
                for shifted in [false, true] {
                    let mut code = id;
                    let mut p = Poly::new();
                    for e in 0..5 {
                        let a = choices[e][code % choices[e].len()];
                        code /= choices[e].len();
                        if a != 0 {
                            let exponent = if shifted {
                                [e as u16 + 2 * q, q, 3 * q, 0]
                            } else {
                                [e as u16, 0, 0, 0]
                            };
                            p.insert(exponent, a);
                        }
                    }
                    let (a, b) = verify(&p, k);
                    original += a;
                    kept += b;
                    cases += 1;
                }
            }
        }
        println!(
            "independent_exhaustive_cases={cases},original_edges={original},retained_edges={kept}"
        );
    }
    #[test]
    fn two_dimensional_powered_input_panel() {
        let points = [
            [0, 0, 0, 0],
            [1, 0, 0, 0],
            [0, 1, 0, 0],
            [1, 1, 0, 0],
            [2, 0, 0, 0],
        ];
        let mut cases = 0;
        let mut original = 0;
        let mut kept = 0;
        for k in [2, 3] {
            for pattern in 1u32..32 {
                let es: Vec<_> = points
                    .iter()
                    .enumerate()
                    .filter(|(i, _)| pattern & (1 << i) != 0)
                    .map(|(_, e)| *e)
                    .collect();
                let p = power(poly(&es), k).unwrap();
                let (a, b) = verify(&p, k);
                original += a;
                kept += b;
                cases += 1;
            }
        }
        println!("independent_2d_cases={cases},original_edges={original},retained_edges={kept}");
    }
    #[test]
    fn four_axes_and_nonzero_fixed_residues() {
        let mut cases = 0;
        let mut original = 0;
        let mut kept = 0;
        for support in [
            vec![
                [0, 0, 0, 0],
                [1, 0, 0, 0],
                [0, 1, 0, 0],
                [0, 0, 1, 0],
                [0, 0, 0, 1],
            ],
            vec![[0, 0, 0, 0], [1, 1, 1, 1]],
        ] {
            let p = power(poly(&support), 2).unwrap();
            let (a, b) = verify(&p, 2);
            original += a;
            kept += b;
            cases += 1;
        }
        let mut p = Poly::new();
        for bits in 0..16u16 {
            p.insert(
                std::array::from_fn(|i| (i + 1) as u16 + ((bits >> i) & 1)),
                4,
            );
        }
        let (a, b) = verify(&p, 3);
        original += a;
        kept += b;
        cases += 1;
        let p = BTreeMap::from([([2, 1, 3, 2], 4), ([3, 1, 3, 2], 4), ([4, 1, 3, 2], 4)]);
        let (a, b) = verify(&p, 3);
        original += a;
        kept += b;
        cases += 1;
        println!(
            "independent_four_axes_cases={cases},original_edges={original},retained_edges={kept}"
        );
    }
}
