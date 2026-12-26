//! `msum_sym_repro`: a small reproduction driver for the isotypic closure
//! engines (`hky_fp_tower_sym3`, `hky_fp_tower_symm`) on the refreshed hky3
//! extract.
//!
//! Added 2026-12-25 with the port of the symmetry modules onto the refreshed
//! engine. The production driver `src/bin/msum_direct_opt.rs` carries the
//! `--engine sym3` flag but was under repair in another worktree at the time,
//! and `src/main.rs` is frozen byte-for-byte by the custody record of
//! `experiments/higher-summand-growth-20261202-universal-interchange/`
//! `n12-recursion`; neither could be touched, so this standalone binary
//! reproduces the recorded cells instead.
//!
//! The instance construction (curve, `S_{m+1}` by Semaev's resultant
//! recursion, inverse DFT over `(Z/2^k)^m`, chain ring) is copied verbatim
//! from `src/main.rs` so the generator is bit-identical to the production
//! driver's.
//!
//! Usage:
//!   msum_sym_repro --m M --k K --p P --seed I --D d
//!                  --engine fast2|sym3|sym3naive|symm|symmnaive [--verify on|off]
//!                  [--threads N] [--batch N]   (`symm` only; 0 = ambient pool)
//!                  [--store hybrid|dense|sparse]  (`dense` = the pre-2026-12-26 store)
//!                  [--skip on|off] [--skip-order desc|asc|1|0] [--skip-witness 0|1]
//!                  [--skip-fault 0|6|7|8] [--parreduce on|off]
//!
//! The `symm` knobs apply to `--engine symm` only; the other engines ignore
//! them. `--skip-order` takes main's `desc`/`asc` spelling (PR #720) as well
//! as this branch's `1`/`0`; `desc` is `1`. `--skip-order-desc` is gone: it
//! was main's boolean form of the same knob.

use std::collections::BTreeMap;
use std::time::{Duration, Instant};

use crypto_lib::cryptanalysis::f4_fp_tower::SquareRule;
use crypto_lib::cryptanalysis::hky_fp_tower::{HkyLimits, HkyRing, NfPoly};
use crypto_lib::cryptanalysis::hky_fp_tower_fast::swap_first_two_blocks;
use crypto_lib::cryptanalysis::hky_fp_tower_fast2::{closure_fast2, Fast2Options};
use crypto_lib::cryptanalysis::hky_fp_tower_sym3::{closure_sym3, Sym3Mode, Sym3Options};
use crypto_lib::cryptanalysis::hky_fp_tower_symm::{
    RowStore, closure_symm, symm_space_census, SymmMode, SymmOptions,
};
use rand::rngs::StdRng;
use rand::{Rng, SeedableRng};
use sha2::{Digest, Sha256};

// ── arithmetic mod p ─────────────────────────────────────────────────────
fn mulm(a: u64, b: u64, p: u64) -> u64 {
    ((a as u128 * b as u128) % p as u128) as u64
}
fn addm(a: u64, b: u64, p: u64) -> u64 {
    let s = a + b;
    if s >= p {
        s - p
    } else {
        s
    }
}
fn subm(a: u64, b: u64, p: u64) -> u64 {
    if a >= b {
        a - b
    } else {
        a + p - b
    }
}
fn powm(mut a: u64, mut e: u64, p: u64) -> u64 {
    let mut r = 1 % p;
    a %= p;
    while e > 0 {
        if e & 1 == 1 {
            r = mulm(r, a, p);
        }
        a = mulm(a, a, p);
        e >>= 1;
    }
    r
}
fn inv(a: u64, p: u64) -> u64 {
    assert!(a % p != 0, "inverse of 0");
    powm(a, p - 2, p)
}
fn is_prime(n: u64) -> bool {
    if n < 2 {
        return false;
    }
    for q in [2u64, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37] {
        if n % q == 0 {
            return n == q;
        }
    }
    let (mut d, mut s) = (n - 1, 0);
    while d % 2 == 0 {
        d /= 2;
        s += 1;
    }
    'w: for a in [2u64, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37] {
        let mut x = powm(a, d, n);
        if x == 1 || x == n - 1 {
            continue;
        }
        for _ in 1..s {
            x = mulm(x, x, n);
            if x == n - 1 {
                continue 'w;
            }
        }
        return false;
    }
    true
}
fn sqrt_mod(a: u64, p: u64) -> Option<u64> {
    let a = a % p;
    if a == 0 {
        return Some(0);
    }
    if powm(a, (p - 1) / 2, p) != 1 {
        return None;
    }
    // Tonelli–Shanks
    let (mut q, mut s) = (p - 1, 0u32);
    while q % 2 == 0 {
        q /= 2;
        s += 1;
    }
    let mut z = 2;
    while powm(z, (p - 1) / 2, p) != p - 1 {
        z += 1;
    }
    let (mut m, mut c, mut t, mut r) = (s, powm(z, q, p), powm(a, q, p), powm(a, (q + 1) / 2, p));
    while t != 1 {
        let mut i = 0;
        let mut tt = t;
        while tt != 1 {
            tt = mulm(tt, tt, p);
            i += 1;
        }
        let b = powm(c, 1 << (m - i - 1), p);
        m = i;
        c = mulm(b, b, p);
        t = mulm(t, c, p);
        r = mulm(r, b, p);
    }
    Some(r)
}

/// Order-2^k generator, the rule of `paper.rs` / `csd/ic_dreg.subgroup_2power`.
fn subgroup_generator(p: u64, k: usize) -> u64 {
    let n = 1u64 << k;
    assert!((p - 1) % n == 0, "2^{k} does not divide p - 1");
    for h in 2..p {
        let g = powm(h, (p - 1) / n, p);
        if powm(g, n / 2, p) != 1 {
            return g;
        }
    }
    unreachable!()
}

// ── summation polynomials by numbers ─────────────────────────────────────
#[derive(Clone, Copy)]
struct Curve {
    p: u64,
    a: u64,
    b: u64,
}

/// S_3(x1, x2, X) as [C, B, A] (coefficients of X^0, X^1, X^2).
fn s3_in_x(c: Curve, x1: u64, x2: u64) -> [u64; 3] {
    let p = c.p;
    let d = subm(x1, x2, p);
    let a2 = mulm(d, d, p);
    let s = addm(x1, x2, p);
    let pr = mulm(x1, x2, p);
    let b1 = addm(mulm(s, addm(pr, c.a, p), p), mulm(2, c.b, p), p);
    let b1 = subm(0, mulm(2, b1, p), p);
    let e = subm(pr, c.a, p);
    let c0 = subm(mulm(e, e, p), mulm(mulm(4, c.b, p), s, p), p);
    [c0, b1, a2]
}

fn det_mod(mut m: Vec<Vec<u64>>, p: u64) -> u64 {
    let n = m.len();
    let mut det = 1u64;
    for col in 0..n {
        let Some(piv) = (col..n).find(|&r| m[r][col] != 0) else {
            return 0;
        };
        if piv != col {
            m.swap(piv, col);
            det = subm(0, det, p);
        }
        det = mulm(det, m[col][col], p);
        let iv = inv(m[col][col], p);
        for r in col + 1..n {
            if m[r][col] != 0 {
                let f = mulm(m[r][col], iv, p);
                for c2 in col..n {
                    let v = mulm(f, m[col][c2], p);
                    m[r][c2] = subm(m[r][c2], v, p);
                }
            }
        }
    }
    det
}

/// Sylvester resultant of f (formal degree len-1) and g (formal degree len-1),
/// coefficients low to high.
fn resultant(f: &[u64], g: &[u64], p: u64) -> u64 {
    let (df, dg) = (f.len() - 1, g.len() - 1);
    let n = df + dg;
    let mut m = vec![vec![0u64; n]; n];
    for r in 0..dg {
        for i in 0..=df {
            m[r][r + i] = f[df - i];
        }
    }
    for r in 0..df {
        for i in 0..=dg {
            m[dg + r][r + i] = g[dg - i];
        }
    }
    det_mod(m, p)
}

/// Coefficients (low to high) of the polynomial of degree ≤ d through
/// (X, vals[X]) for X = 0..=d.
fn interpolate(vals: &[u64], p: u64) -> Vec<u64> {
    let n = vals.len();
    let mut m: Vec<Vec<u64>> = (0..n)
        .map(|x| {
            let mut row: Vec<u64> = (0..n).map(|j| powm(x as u64, j as u64, p)).collect();
            row.push(vals[x]);
            row
        })
        .collect();
    for col in 0..n {
        let piv = (col..n).find(|&r| m[r][col] != 0).unwrap();
        m.swap(piv, col);
        let iv = inv(m[col][col], p);
        for c2 in col..=n {
            m[col][c2] = mulm(m[col][c2], iv, p);
        }
        for r in 0..n {
            if r != col && m[r][col] != 0 {
                let f = m[r][col];
                for c2 in col..=n {
                    let v = mulm(f, m[col][c2], p);
                    m[r][c2] = subm(m[r][c2], v, p);
                }
            }
        }
    }
    (0..n).map(|r| m[r][n]).collect()
}

/// S_n(xs) for n = xs.len() >= 3, by
/// S_n(x1..xn) = Res_X(S_3(x1, x2, X), S_{n-1}(x3..xn, X)).
fn s_val(c: Curve, xs: &[u64]) -> u64 {
    let p = c.p;
    let n = xs.len();
    assert!(n >= 3);
    if n == 3 {
        let [c0, c1, c2] = s3_in_x(c, xs[0], xs[1]);
        let x = xs[2];
        return addm(addm(c0, mulm(c1, x, p), p), mulm(c2, mulm(x, x, p), p), p);
    }
    let f = s3_in_x(c, xs[0], xs[1]);
    let d = 1usize << (n - 3); // degree of S_{n-1} in its last variable
    let mut args: Vec<u64> = xs[2..].to_vec();
    args.push(0);
    let vals: Vec<u64> = (0..=d)
        .map(|x| {
            *args.last_mut().unwrap() = x as u64;
            s_val(c, &args)
        })
        .collect();
    let g = if n == 4 {
        // S_3(x3, x4, X) directly (degree 2 in X)
        s3_in_x(c, xs[2], xs[3]).to_vec()
    } else {
        interpolate(&vals, p)
    };
    let _ = vals;
    resultant(&f, &g, p)
}

// ── curve points (affine), for the generator check ───────────────────────
#[allow(dead_code)] // kept so the copied instance block matches `src/main.rs`
fn ec_add(c: Curve, p1: Option<(u64, u64)>, p2: Option<(u64, u64)>) -> Option<(u64, u64)> {
    let p = c.p;
    let (Some((x1, y1)), Some((x2, y2))) = (p1, p2) else {
        return p1.or(p2);
    };
    let l = if x1 == x2 {
        if addm(y1, y2, p) == 0 {
            return None;
        }
        mulm(
            addm(mulm(3, mulm(x1, x1, p), p), c.a, p),
            inv(mulm(2, y1, p), p),
            p,
        )
    } else {
        mulm(subm(y2, y1, p), inv(subm(x2, x1, p), p), p)
    };
    let x3 = subm(subm(mulm(l, l, p), x1, p), x2, p);
    let y3 = subm(mulm(l, subm(x1, x3, p), p), y1, p);
    Some((x3, y3))
}
fn random_point(c: Curve, rng: &mut StdRng) -> (u64, u64) {
    loop {
        let x = rng.gen_range(0..c.p);
        let r = addm(addm(mulm(mulm(x, x, c.p), x, c.p), mulm(c.a, x, c.p), c.p), c.b, c.p);
        if let Some(y) = sqrt_mod(r, c.p) {
            if rng.gen_bool(0.5) {
                return (x, y);
            }
            return (x, subm(0, y, c.p));
        }
    }
}

fn seed_rng(s: &str) -> StdRng {
    let h = Sha256::digest(s.as_bytes());
    StdRng::seed_from_u64(u64::from_le_bytes(h[..8].try_into().unwrap()))
}

fn status_kb(field: &str) -> Option<u64> {
    let s = std::fs::read_to_string("/proc/self/status").ok()?;
    s.lines()
        .find(|l| l.starts_with(field))
        .and_then(|l| l.split_whitespace().nth(1))
        .and_then(|x| x.parse().ok())
}

fn main() {
    let argv: Vec<String> = std::env::args().collect();
    let (mut m, mut k, mut p, mut seed, mut d) = (3usize, 0usize, 0u64, 0u64, 0u32);
    let (mut engine, mut verify) = ("sym3".to_string(), false);
    // `symm` only: workers for its parallel product/projection pass, and the
    // queue items taken at once. Neither changes the schedule or the answers.
    let (mut threads, mut batch) = (0usize, 64usize);
    // `symm` only: the row store (main's PR #720)
    let mut store = "hybrid".to_string();
    // `symm` only: the lead-cover skip (default off, as in the engine)
    let (mut skip, mut skip_order, mut skip_fault) = (false, 1u8, 0u8);
    let mut skip_witness = 1u8;
    // `symm` only: parallelise the reduction inside a block (round scheme)
    let mut par_reduce = true;
    // `symm` only: print the cell's column structure and stop, running no
    // closure. For cells whose closure cannot be run at all.
    let mut space_only = false;
    let mut i = 1;
    while i < argv.len() {
        let v = argv.get(i + 1).cloned().unwrap_or_default();
        match argv[i].as_str() {
            "--m" => m = v.parse().unwrap(),
            "--k" => k = v.parse().unwrap(),
            "--p" => p = v.parse().unwrap(),
            "--seed" => seed = v.parse().unwrap(),
            "--D" => d = v.parse().unwrap(),
            "--engine" => engine = v,
            "--verify" => verify = v == "on",
            "--threads" => threads = v.parse().unwrap(),
            "--batch" => batch = v.parse().unwrap(),
            "--store" => store = v,
            "--skip" => skip = v == "on",
            // main's `desc`/`asc` spelling and this branch's `1`/`0`
            "--skip-order" => {
                skip_order = match v.as_str() {
                    "desc" => 1,
                    "asc" => 0,
                    o => o.parse().expect("--skip-order: desc|asc|1|0"),
                }
            }
            "--skip-fault" => skip_fault = v.parse().unwrap(),
            "--skip-witness" => skip_witness = v.parse().unwrap(),
            "--parreduce" => par_reduce = v == "on",
            "--space-only" => space_only = v == "on",
            o => panic!("unknown flag {o}"),
        }
        i += 2;
    }
    assert!(m >= 2 && k >= 1 && p > 0 && d > 0, "need --m --k --p --D");
    let started = Instant::now();
    let n = 1usize << k;
    assert!(is_prime(p) && p < 1 << 31, "p must be a prime below 2^31");
    assert!((p - 1) % n as u64 == 0 && p > 2 * n as u64, "need 2^k | p-1 and p > 2^(k+1)");

    // ── instance: exactly `src/main.rs`'s `--seed` path
    let label = format!("msum-{p}-{seed}");
    let mut rng = seed_rng(&label);
    let (a, b, t) = loop {
        let a = rng.gen_range(0..p);
        let b = rng.gen_range(0..p);
        let disc = addm(mulm(4, powm(a, 3, p), p), mulm(27, mulm(b, b, p), p), p);
        if disc == 0 {
            continue;
        }
        let c = Curve { p, a, b };
        let (t, _y) = random_point(c, &mut rng);
        let carry = addm(addm(mulm(5, powm(t, 3, p), p), mulm(3, mulm(a, t, p), p), p), mulm(6, b, p), p);
        if carry == 0 {
            continue;
        }
        break (a, b, t);
    };
    let curve = Curve { p, a, b };

    // ── values on H^m, inverse DFT (verbatim from `src/main.rs`)
    let zeta = subgroup_generator(p, k);
    let hpow: Vec<u64> = (0..n).map(|e| powm(zeta, e as u64, p)).collect();
    let total = n.pow(m as u32);
    use rayon::prelude::*;
    let vals: Vec<u64> = (0..total)
        .into_par_iter()
        .map(|idx| {
            let mut xs = Vec::with_capacity(m + 1);
            let mut r = idx;
            for _ in 0..m {
                xs.push(hpow[r % n]);
                r /= n;
            }
            xs.push(t);
            s_val(curve, &xs)
        })
        .collect();
    let winv: Vec<u64> = (0..n).map(|e| powm(inv(zeta, p), e as u64, p)).collect();
    let mut coef = vals.clone();
    for axis in 0..m {
        let stride = n.pow(axis as u32);
        let lines: Vec<usize> = (0..total).filter(|&i| (i / stride) % n == 0).collect();
        let newv: Vec<(usize, Vec<u64>)> = lines
            .par_iter()
            .map(|&base| {
                let inl: Vec<u64> = (0..n).map(|j| coef[base + j * stride]).collect();
                let out: Vec<u64> = (0..n)
                    .map(|e| {
                        let mut acc: u128 = 0;
                        for (j, &v) in inl.iter().enumerate() {
                            acc += v as u128 * winv[(e * j) % n] as u128;
                        }
                        (acc % p as u128) as u64
                    })
                    .collect();
                (base, out)
            })
            .collect();
        for (base, out) in newv {
            for (e, v) in out.into_iter().enumerate() {
                coef[base + e * stride] = v;
            }
        }
    }
    let ninv = inv(powm(n as u64, m as u64, p), p);
    for v in coef.iter_mut() {
        *v = mulm(*v, ninv, p);
    }

    // ── the ring and the generator (verbatim from `src/main.rs`)
    let nt = m * k;
    let mut rules = Vec::with_capacity(nt);
    for i in 0..m {
        for j in 0..k {
            let top = j == k - 1;
            rules.push(SquareRule {
                next: if top { None } else { Some((i * k + j + 1) as u8) },
                a: 0,
                b: if top { 0 } else { 1 },
                c: 0,
                d: if top { 1 } else { 0 },
            });
        }
    }
    let ring = HkyRing::new(p, rules, 0);
    let mut raw: Vec<(Vec<u32>, u64)> = Vec::new();
    let mut masks: BTreeMap<u64, u64> = BTreeMap::new();
    for (idx, &c) in coef.iter().enumerate() {
        if c == 0 {
            continue;
        }
        let mut e = vec![0u32; nt];
        let mut r = idx;
        let mut mask = 0u64;
        for i in 0..m {
            let ei = r % n;
            r /= n;
            for j in 0..k {
                if (ei >> j) & 1 == 1 {
                    e[i * k + j] = 1;
                    mask |= 1 << (i * k + j);
                }
            }
        }
        raw.push((e, c));
        masks.insert(mask, c);
    }
    let g: NfPoly = ring.from_raw(&raw);
    assert_eq!(g.len(), masks.len(), "normal form merged distinct masks");
    eprintln!(
        "instance m={m} k={k} p={p} a={a} b={b} t={t}: deg g={}, terms={}",
        HkyRing::degree(&g),
        g.len()
    );

    let tc = Instant::now();
    match engine.as_str() {
        "fast2" => {
            let limits = HkyLimits {
                max_cols: u128::MAX,
                max_entries: 1_200_000_000,
                budget: Duration::from_secs(7200),
                ..HkyLimits::default()
            };
            let opts = Fast2Options {
                symmetry: swap_first_two_blocks(k, m),
                verify_closed: verify,
                ..Fast2Options::default()
            };
            let (cl, st) = closure_fast2(&ring, &[g], d, &limits, &opts);
            println!(
                "fast2 m={m} k={k} D={d}: profile={:?} rank={:?} one={} part_cols={:?} {:.1}s",
                cl.dims,
                cl.dims.last().copied(),
                cl.contains_one,
                st.part_cols,
                tc.elapsed().as_secs_f64()
            );
        }
        "sym3" | "sym3naive" => {
            assert_eq!(m, 3, "the S_3 prototype engine needs m = 3");
            let mode = if engine == "sym3naive" { Sym3Mode::NaiveTrivial } else { Sym3Mode::Full };
            let s3 = closure_sym3(&ring, &[g], d, k, &Sym3Options { mode, verify });
            println!(
                "{engine} m={m} k={k} D={d}: profile={:?} rank={:?} one={} block_cols={:?} \
                 block_rank={:?} verify_nonzero={} {:.1}s",
                s3.dims,
                s3.dims.last().copied(),
                s3.contains_one,
                s3.block_cols,
                s3.block_rank,
                s3.verify_nonzero,
                tc.elapsed().as_secs_f64()
            );
        }
        "symm" | "symmnaive" => {
            if space_only {
                let cen = symm_space_census(&ring, d, k, m);
                let total_rows: u64 = cen.block_cols.iter().sum();
                println!(
                    "census m={m} k={k} D={d}: cols={} names={:?} dims={:?} block_cols={:?} \
                     sum_block_cols={} cols_by_deg={:?} {:.1}s",
                    cen.cols,
                    cen.block_name,
                    cen.block_dim,
                    cen.block_cols,
                    total_rows,
                    cen.cols_by_deg,
                    started.elapsed().as_secs_f64()
                );
                eprintln!(
                    "wall {:.1}s maxrss {:?} MB",
                    started.elapsed().as_secs_f64(),
                    status_kb("VmHWM:").map(|kb| kb / 1024)
                );
                return;
            }
            let mode = if engine == "symmnaive" { SymmMode::NaiveTrivial } else { SymmMode::Full };
            let sm = closure_symm(
                &ring,
                &[g],
                d,
                k,
                m,
                &SymmOptions {
                    mode,
                    verify,
                    store: match store.as_str() {
                        "hybrid" => RowStore::Hybrid,
                        "dense" => RowStore::Dense,
                        "sparse" => RowStore::Sparse,
                        o => panic!("unknown --store {o}"),
                    },
                    threads,
                    batch,
                    skip,
                    skip_order,
                    skip_witness,
                    skip_fault,
                    par_reduce,
                },
            );
            // `served` is `queued_items - skipped_items`: main's
            // `served_items` counter went in the reconciliation.
            println!(
                "{engine} m={m} k={k} D={d}: profile={:?} rank={:?} one={} names={:?} dims={:?} \
                 block_cols={:?} block_rank={:?} row_words={} row_nnz={} row_bytes={} sparse_rows={} dense_rows={} \
                 products={} inserted={} muladds={} skipped={} served={} covers={} falls={} verify_nonzero={} \
                 threads={} batches={} skip={} queued_items={} skipped_items={} covered_cols={} witness_products={} witness_ms={:.0} \
                 par_reduce={} rounds={} requeued={} requeue_muladds={} \
                 copies_bytes_peak={} formed_bytes_peak={} pending_bytes_peak={} {:.1}s",
                sm.dims,
                sm.dims.last().copied(),
                sm.contains_one,
                sm.block_name,
                sm.block_dim,
                sm.block_cols,
                sm.block_rank,
                sm.row_words,
                sm.row_nnz,
                sm.row_bytes,
                sm.sparse_rows,
                sm.dense_rows,
                sm.products,
                sm.inserted,
                sm.muladds,
                sm.skipped_items,
                sm.queued_items - sm.skipped_items,
                sm.covers_set,
                sm.cover_falls,
                sm.verify_nonzero,
                sm.threads,
                sm.batches,
                sm.skip_on,
                sm.queued_items,
                sm.skipped_items,
                sm.covered_cols,
                sm.witness_products,
                sm.witness_ms,
                par_reduce,
                sm.rounds,
                sm.requeued,
                sm.requeue_muladds,
                sm.copies_bytes_peak,
                sm.formed_bytes_peak,
                sm.pending_bytes_peak,
                tc.elapsed().as_secs_f64()
            );
        }
        o => panic!("unknown engine {o}"),
    }
    eprintln!(
        "wall {:.1}s maxrss {:?} MB",
        started.elapsed().as_secs_f64(),
        status_kb("VmHWM:").map(|kb| kb / 1024)
    );
}
