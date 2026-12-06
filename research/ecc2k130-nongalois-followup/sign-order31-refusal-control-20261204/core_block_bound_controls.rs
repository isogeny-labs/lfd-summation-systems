// Generic test-only control for the signed-counter invariant of PR437.
// Not a production patch; no target data, graph generation or timing.
// Rust 1.90.0, edition 2021; deterministic exhaustive small labels.
#[derive(Debug, PartialEq, Eq)]
struct Receipt {
    processed: usize,
    prefix_max: usize,
    certificate: Option<usize>,
    baseline_units: usize,
    supplement_units: usize,
}

// The small oracle supplies valid compact original SCC labels and an
// increasing unique core list. This models two DISJOINT event ledgers.
// It does not implement or change the production budget meter.
fn modeled(ids: &[usize], sizes: &[i32], core: &[usize],
           baseline_cap: usize, supplement_cap: usize, max_units: usize) -> Receipt {
    assert!(max_units == 1 || max_units == 2);
    assert!(sizes.iter().all(|&s| s > 0));
    assert!(ids.iter().all(|&i| i < sizes.len()));
    assert!(core.windows(2).all(|w| w[0] < w[1]));
    assert!(core.iter().all(|&v| v < ids.len()));
    let mut counts = sizes.to_vec(); // oracle setup, not charged production work
    let mut r = Receipt { processed: 0, prefix_max: 0, certificate: None,
                          baseline_units: 0, supplement_units: 0 };
    if supplement_cap == 0 { return r; }
    r.supplement_units = 1; // scalar initialization
    for &v in core {
        // Atomic step in this ABSTRACT model only; guard before mutation.
        if baseline_cap - r.baseline_units < 9 ||
            supplement_cap - r.supplement_units < max_units { return r; }
        let i = ids[v];
        let j = if counts[i] > 0 { 0 } else { -counts[i] };
        let next = j + 1;
        counts[i] = -next;
        r.prefix_max = r.prefix_max.max(next as usize);
        r.processed += 1;
        r.baseline_units += 9;
        r.supplement_units += max_units;
    }
    // All vertices processed is insufficient if publication itself is refused.
    if supplement_cap > r.supplement_units {
        r.supplement_units += 1;
        r.certificate = Some(r.prefix_max);
    }
    r
}

fn oracle(ids: &[usize], k: usize, core: &[usize]) -> usize {
    (0..k).map(|i| core.iter().filter(|&&v| ids[v] == i).count())
        .max().unwrap_or(0)
}

#[test]
fn exhaustive_small_labels_and_every_stop() {
    let mut fixtures = 0;
    for n in 0..=6 {
        for label_mask in 0usize..(1usize << n) {
            let ids: Vec<_> = (0..n).map(|v| (label_mask >> v) & 1).collect();
            let k = ids.iter().max().map_or(0, |i| i + 1);
            let sizes: Vec<i32> = (0..k)
                .map(|i| ids.iter().filter(|&&j| j == i).count() as i32).collect();
            if sizes.contains(&0) { continue; } // compact IDs only
            for mask in 0usize..(1usize << n) {
                let core: Vec<_> = (0..n).filter(|&v| mask & (1 << v) != 0).collect();
                let c = core.len();
                let expected = oracle(&ids,k,&core);
                for u in [1,2] {
                    let full = modeled(&ids,&sizes,&core,9*c,u*c+2,u);
                    assert_eq!(full.certificate,Some(expected));
                    assert_eq!((full.baseline_units,full.supplement_units),(9*c,u*c+2));
                    for cut in 0..c {
                        for (bc,sc) in [(9*cut, u*c+2),(9*c,1+u*cut)] {
                            let stop = modeled(&ids,&sizes,&core,bc,sc,u);
                            assert_eq!(stop.certificate,None);
                            assert_eq!(stop.processed,cut);
                            assert_eq!(stop.prefix_max,oracle(&ids,k,&core[..cut]));
                            assert_eq!((stop.baseline_units,stop.supplement_units),(9*cut,1+u*cut));
                        }
                    }
                    let no_output = modeled(&ids,&sizes,&core,9*c,1+u*c,u);
                    assert_eq!(no_output.certificate,None);
                    assert_eq!(no_output.processed,c);
                    assert_eq!(no_output.prefix_max,expected);
                    assert_eq!(modeled(&ids,&sizes,&core,9*c,0,u).certificate,None);
                }
                fixtures += 1;
            }
        }
    }
    // Sum_{n=0..6} 4^n minus the noncompact all-one labels for n>0.
    assert_eq!(fixtures,5335);
}

#[test]
fn interleaved_original_components_and_censored_lower_bound() {
    let ids = [2,0,2,1,0,2];
    let sizes = [2,1,3];
    let core = [0,1,4,5];
    let full = modeled(&ids,&sizes,&core,36,6,1);
    assert_eq!(full.certificate,Some(2));
    let stopped = modeled(&ids,&sizes,&core,18,6,1);
    assert_eq!(stopped.prefix_max,1);
    assert_eq!(stopped.certificate,None);
    assert_eq!(modeled(&ids,&sizes,&[],0,2,2).certificate,Some(0));
    assert_eq!(modeled(&ids,&sizes,&[0,1,2,3,4,5],54,14,2).certificate,Some(3));
}
