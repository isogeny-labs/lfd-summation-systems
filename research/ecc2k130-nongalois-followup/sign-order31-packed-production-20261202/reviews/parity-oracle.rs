// Independent small algebra control for B*N*C modulo eight.
// No frozen graph, production source, bitset backend, or high-degree traces.
// Rust 1.90.0, edition 2021, dependency-free.
type Matrix = Vec<Vec<u8>>;

fn valuation(mut a: u8) -> i32 {
    assert!(a > 0 && a < 8);
    let mut v = 0;
    while a % 2 == 0 {
        v += 1;
        a /= 2;
    }
    v
}

fn validate(a: &Matrix, s: &[u8]) {
    assert_eq!(a.len(), s.len());
    assert!(s.iter().all(|&d| d < 3));
    for (i, row) in a.iter().enumerate() {
        assert_eq!(row.len(), s.len());
        for (j, &x) in row.iter().enumerate() {
            assert!(x < 8);
            if x != 0 {
                // Check the potential inequality directly. The weighted
                // reference below does not use its resulting slack values.
                assert!(valuation(x) + i32::from(s[j]) >= i32::from(s[i]) + i32::from(s[j] != 0));
            }
        }
    }
}

fn direct_weighted(a: &Matrix, s: &[u8]) -> (Matrix, Vec<Vec<u64>>) {
    let cores: Vec<_> = (0..s.len()).filter(|&i| s[i] == 0).collect();
    let noncores: Vec<_> = (0..s.len()).filter(|&i| s[i] != 0).collect();
    let mut out = vec![vec![0; cores.len()]; cores.len()];
    let mut terms = vec![vec![0; cores.len()]; cores.len()];
    for (u, &start) in cores.iter().enumerate() {
        for (v, &end) in cores.iter().enumerate() {
            for &i in &noncores {
                for &j in &noncores {
                    let product =
                        (u32::from(a[start][i]) * u32::from(a[i][j]) * u32::from(a[j][end])) % 8;
                    if product != 0 {
                        assert_eq!(
                            product, 4,
                            "every surviving E2 term must have valuation two"
                        );
                        terms[u][v] += 1;
                    }
                    out[u][v] = ((u32::from(out[u][v]) + product) % 8) as u8;
                }
            }
        }
    }
    (out, terms)
}

fn parity_composition(a: &Matrix, s: &[u8], filter_slack: bool) -> Matrix {
    let cores: Vec<_> = (0..s.len()).filter(|&i| s[i] == 0).collect();
    let noncores: Vec<_> = (0..s.len()).filter(|&i| s[i] != 0).collect();
    let selected = |i: usize, j: usize| -> bool {
        if a[i][j] == 0 {
            return false;
        }
        !filter_slack
            || valuation(a[i][j]) + i32::from(s[j]) == i32::from(s[i]) + i32::from(s[j] != 0)
    };
    // First multiply B0 by N0 over F2, then multiply by C0 over F2.
    // No product of three integer coefficients is used in this computation.
    let mut bn = vec![vec![false; noncores.len()]; cores.len()];
    for (u, &start) in cores.iter().enumerate() {
        for (j, &middle) in noncores.iter().enumerate() {
            for &i in &noncores {
                bn[u][j] ^= selected(start, i) && selected(i, middle);
            }
        }
    }
    let mut out = vec![vec![0u8; cores.len()]; cores.len()];
    for u in 0..cores.len() {
        for (v, &end) in cores.iter().enumerate() {
            let mut parity = false;
            for (j, &middle) in noncores.iter().enumerate() {
                parity ^= bn[u][j] && selected(middle, end);
            }
            out[u][v] = if parity { 4 } else { 0 };
        }
    }
    out
}

fn check(a: &Matrix, s: &[u8]) -> (u64, u64, u64) {
    validate(a, s);
    let (weighted, terms) = direct_weighted(a, s);
    let parity = parity_composition(a, s, true);
    assert_eq!(weighted, parity);
    let mut entries = 0;
    let mut candidates = 0;
    let mut cancellations = 0;
    for i in 0..weighted.len() {
        for j in 0..weighted.len() {
            assert_eq!(weighted[i][j], 4 * (terms[i][j] % 2) as u8);
            entries += 1;
            candidates += terms[i][j];
            if terms[i][j] > 0 && weighted[i][j] == 0 {
                cancellations += 1;
            }
        }
    }
    (entries, candidates, cancellations)
}

#[test]
fn deterministic_weighted_matrices_match_f2_composition() {
    let (mut cases, mut entries, mut candidates, mut cancellations) = (0u64, 0u64, 0u64, 0u64);
    for code in 0..27u32 {
        let s = [(code % 3) as u8, (code / 3 % 3) as u8, (code / 9) as u8];
        for mask in 0..512u32 {
            for delta in 0..3i32 {
                for phase in 0..4usize {
                    let mut a = vec![vec![0; 3]; 3];
                    for i in 0..3 {
                        for j in 0..3 {
                            if mask & (1 << (3 * i + j)) == 0 {
                                continue;
                            }
                            let v = (i32::from(s[i]) - i32::from(s[j]) + i32::from(s[j] != 0))
                                .max(0)
                                + delta;
                            if v >= 3 {
                                continue;
                            }
                            let odd = 1 + 2 * ((i + 2 * j + phase) % 4);
                            a[i][j] = ((odd << v) % 8) as u8;
                        }
                    }
                    let got = check(&a, &s);
                    cases += 1;
                    entries += got.0;
                    candidates += got.1;
                    cancellations += got.2;
                }
            }
        }
    }
    assert_eq!(cases, 165_888);
    println!("INDEPENDENT_E2_PARITY cases={cases} matrix_entry_comparisons={entries} surviving_candidate_products={candidates} cancelled_nonempty_entries={cancellations}");
}

#[test]
fn cancellation_deficiency_two_and_slack_negative_controls() {
    let s = [0, 1, 1, 0];
    let mut a = vec![vec![0; 4]; 4];
    a[0][1] = 3;
    a[1][2] = 6;
    a[2][3] = 2;
    check(&a, &s);
    assert_eq!(direct_weighted(&a, &s).0[0][1], 4);
    a[0][2] = 1;
    a[2][1] = 2;
    a[1][3] = 6;
    check(&a, &s);
    assert_eq!(direct_weighted(&a, &s).1[0][1], 2);
    assert_eq!(direct_weighted(&a, &s).0[0][1], 0);

    let s = [0, 1, 2];
    let a = vec![vec![0, 1, 0], vec![0, 0, 3], vec![4, 0, 0]];
    check(&a, &s);
    assert_eq!(direct_weighted(&a, &s).0[0][0], 4);

    // Every edge is nonzero, but the middle edge has positive slack.
    // Unfiltered Boolean support composition would produce a false four.
    let s = [0, 1, 1, 0];
    let mut a = vec![vec![0; 4]; 4];
    a[0][1] = 1;
    a[1][2] = 4;
    a[2][3] = 2;
    check(&a, &s);
    assert_eq!(direct_weighted(&a, &s).0[0][1], 0);
    assert_eq!(parity_composition(&a, &s, false)[0][1], 4);

    check(&vec![], &[]);
    check(&vec![vec![2, 2], vec![2, 2]], &[1, 1]);
    println!("INDEPENDENT_E2_PARITY_HAND cases=6 cancellation=1 deficiency_two=1 positive_slack_negative=1");
}
