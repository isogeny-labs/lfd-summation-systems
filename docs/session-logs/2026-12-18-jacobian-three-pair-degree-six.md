# LFD-ECC2K130-JACOBIAN — bounded degree-six three-pair closure

2026-12-17 local / 2026-12-18 UTC. Conditional on inherited full original-E Hom lattice, ramification, trace and polarization certificates. Exactly three nonzero conjugate Fourier pairs, d=6 ONLY. No full minimum, actual short vector or Jacobian verdict.

## Preflight and source custody

#165/#168/#173 merged; #523 sole matching open draft, head 31b080d5e8466592665ca401e17e4e446a76efc2, reviews empty. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; default ACTIVE bc76d9b586a1a70357125021873c9ad777d7bc73, default canonical read; goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; scoped docs/AGENTS and docs/session-logs/AGENTS returned 404. Branch canonical 58a1329af8b3a25d31467269d317fc58cf07652b; predecessor receipt a62e5ab0560709a7c7fe2a6c0136477101c1edc1; prior Rust source 64acc96db59e94a7e31885e4575b453b72723e73. Bounded writer claimed by 1d576f21b7d730ebf63d096d3384a04de3e50c2f before new work. Workspace #432 open draft f7ca4e9555a27d8f82d005e2572baad114a40815; root AGENTS f424667ae419767404f759858daeb9c525eabc59, docs/results scoped instructions 404, bounded index claim 82b9c1a0f6c571f1553ad2bf486a3edc05cad695. Live default index bc0a15e2a12ce578c3a35cab7d457803b6be2cb0 and branch index 83646ec9976d08e7c71241ff2001147e59b2b4ce inspected. Exact lead repository search returned no KB/knowledge/atlas results; KB and knowledge READMEs read; lead-atlas README 404; dedicated service not exposed. Workspace search recovered custody and stale Dec-12 stack records, no superseding result. Public prior-art search on cyclotomic circulants performed; no new imported theorem. Local git ls-remote failed Could not resolve host: github.com; rustc/cargo/gh not on PATH. Connected lead-specific branches used, no local worktree.

## Frozen partition and proof of completeness

Keep the inherited coefficient bounds, strict norm, row sum, inert-prime collision, ramified moment and rigorous spectral interval tests unchanged. No invalid split-263 condition. Every admissible ordered triple has a unique least shift j in 1..65. Partition j into contiguous blocks [1,8], [9,16], ... [57,64], [65,65]. In each block stream ordered first two rows, index all possible third rows by exact (trace,residue), require j<k<l. This partitions the predecessor join exactly, with no omission/duplication across shards. The coefficient list has n rows per shift. Hence block pair count is n^2 sum_(j=lo..hi)(65-j), global count 2080*n^2, including pairs without any third shift. Assert these identities, sorted unique rows, unique shard hits, and exact row/residue equations. Matched control splits a four-shift d=6 prefix in two and compares the complete union to both the unsharded predecessor and direct triple product. No RNG. Each shard capped at 8,000,000 pairs and 100,000 hits, with a global 100,000-hit cap; exceedance panics as censor, never closure. Same 120s build, 120s execute, 512 MiB address-space, one five-minute hosted job. No target H computation or target dispatch. d=3..5 not rerun; d=7..11 not tested here.

Source commit 6c3423e5d5825fa279c8cbc8d07b74d8908eae57, blob 79c775a4e90ee60fc18c91f7baf9d5d7e46701c9. Workflow commit fa32ecec445aa64eea1669449163f61d2c6032fd, blob 6b820cfc0bbfa30adfff5c328f94e244088eb953. Workflow verifies source and all inherited input blob pins before compilation; Rust 1.85.1, same pinned checkout/upload actions.

    rustc +1.85.1 --edition=2021 -O --test docs/session-logs/2026-12-18-jacobian-three-pair-degree-six.rs -o /tmp/jacobian-three-pair-check
    (ulimit -v 524288; timeout 120s /tmp/jacobian-three-pair-check --test-threads=1 --nocapture six_pair_)

## Executed receipt

Hosted run https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50210652562, job 154854033230, success. Rust 1.85.1 (4eb161250), two new tests passed, eight inherited tests filtered out; 0.64s test time (not isolated benchmark). 82 coefficient rows per shift, 5330 total.

| first-shift block | pairs | necessary hits | real | even | spectral negative | positive | uncertain |
|---|---:|---:|---:|---:|---:|---:|---:|
|1..8|3254416|7405|5|85|7315|0|0|
|9..16|2824080|0|0|0|0|0|0|
|17..24|2393744|0|0|0|0|0|0|
|25..32|1963408|0|0|0|0|0|0|
|33..40|1533072|0|0|0|0|0|0|
|41..48|1102736|0|0|0|0|0|0|
|49..56|672400|0|0|0|0|0|0|
|57..64|242064|0|0|0|0|0|0|
|65|0|0|0|0|0|0|0|
|total|13985920|7405|5|85|7315|0|0|

All 7405 log tuples unique; 7315 matching spectral interval records checked for lo<=hi<0, zero mismatches, largest reported upper endpoint -54974303679 (in inherited scaled integer units). Nonreal moment orders 1:7309, 2:85, 3:6. All necessary hits occurred in least shifts 1..6 with counts 283,3439,63,2016,18,1586; this concentration is a measurement only, not grounds to skip future shifts. All shards completed, zero resource censor or unresolved interval. Conditional exactly-three-pair d=6 closure. Combined with earlier d=3..5 closure, exactly three pairs excluded at d=3..6, but higher supports remain open at all degrees and exactly three pairs at d=7..11 remain open.

Artifact 17188028115, 244515 bytes, SHA256 ccfc8ca0d40e0211a38180b2d788a22440dca6cd289e40b13cf5f83a7726130a matches log and service metadata; ZIP contents not independently inspected. No actual ppav eliminated, no independent scientific review, aggregate CI or target calculation.

## Next and run report

Extend the frozen least-shift partition to d=7 next, recomputing exact row and per-shard pair counts before execution; reduce shard width if needed for the 8M cap. Retain all censors and all shifts regardless of the d=6 concentration; if a positive candidate survives, authenticate inert valuation and ideal allocation rather than claim a witness. GPT-6.2, exact served build/effort/provider session/concurrency cap unknown, no exposed override or delegation, peak one coordinator and one hosted control job. Run hash not recomputed. General realization open, standing unchanged; keep draft, no merge requested.
