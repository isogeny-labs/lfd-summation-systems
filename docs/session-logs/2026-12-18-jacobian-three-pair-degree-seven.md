# LFD-ECC2K130-JACOBIAN — bounded degree-seven three-pair closure

2026-12-17 local / 2026-12-18 UTC. Conditional on inherited full original-E Hom lattice, trace, ramification and polarization certificates. Exactly three nonzero conjugate Fourier pairs, d=7 ONLY. No full norm exclusion, actual vector or Jacobian verdict.

## Preflight and custody

#165/#168/#173 merged; #523 sole matching open draft, head 8b37bbb6494063c42d000b31e7f582a7535e3b47, reviews empty. Default and branch root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; default ACTIVE bc76d9b586a1a70357125021873c9ad777d7bc73, default canonical and goal_brief read; scoped docs/AGENTS and docs/session-logs/AGENTS absent (404). Branch ACTIVE 2d6442608a54d64e54d108b29cacf56a2907f495, canonical ca9830a941432a961ccae0a33f0e7567288aa2ed; prior receipt ebaee2b671a49278d286670500a457003324f2f2. Bounded writer claimed before work at 29af09fbdf04b4a4f4ed032d86bd2f0ee68db2af. Workspace #432 open draft e6c18bdea3048c7aed69beb1119464d819f1dc45; root AGENTS f424667ae419767404f759858daeb9c525eabc59, docs/results scoped instructions 404; bounded index claim ebee4ac7fde11d0d698a5cbbcdab9b84b337706e. Live default index bc0a15e2a12ce578c3a35cab7d457803b6be2cb0 and branch index c7945ac5e2a120ee0c7d7fc74ed362cf34d3b931 inspected: 464 unique records, all nonlead records equal by ID. Dedicated KB/atlas tools not exposed; exact lead search in research-kb, knowledge and lead-atlas returned empty, READMEs read except atlas 404; workspace search returned custody and stale Dec-12 records, not a superseding result. Public prior-art search for positive trigonometric polynomials (Encyclopedia of Mathematics, https://encyclopediaofmath.org/wiki/Fej%C3%A9r-Riesz_theorem) used for orientation only; continuous positivity is not substituted for discrete positivity. Local git ls-remote failed DNS, rustc/cargo/gh absent on PATH. Connected lead-specific branches used; no local worktree.

## Frozen contract and checks

Reuse the prior exact rows, row-sum, inert residue, ramified moments, certified interval arithmetic and disjoint least-shift partition. The only scientific treatment change is d=7; no earlier degree rerun, split-263 filter or shift pruning. 116 coefficient rows per shift, 7540 rows overall. Exact total pair bound 2080*116^2=27988480; largest eight-shift shard 484*116^2=6512704 below 8M cap. Same per-shard/global 100000-hit caps, 120s build and execution, 512 MiB execution address space, five-minute hosted job. Cap exceedance is a censor not a closure. Deterministic, no RNG or seed manifest. Matched four-shift direct-product, unsharded and sharded union control at d=7. Source 94cea3d90204acc339a804159a9d786aec28604d blob 9662bd3ee54888a8c797097f1c4d78ddc2bf7ba9; workflow 3c57a5a132e9e9fe5dd5563028e761b5ff8baa7f blob 2f0ed10559c40cc0855253e9b06dc4effba60c28. Source and inherited inputs verified by pinned workflow before compilation.

    rustc +1.85.1 --edition=2021 -O --test docs/session-logs/2026-12-18-jacobian-three-pair-degree-seven.rs -o /tmp/jacobian-three-pair-check
    (ulimit -v 524288; timeout 120s /tmp/jacobian-three-pair-check --test-threads=1 --nocapture seven_pair_)

## Executed receipt

Hosted run https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50217901161, job 154878070350, completed success. Rust 1.85.1 (4eb161250), 2 new tests passed, 8 inherited filtered; 1.75s test time (not isolated benchmark).

| first-shift block | pairs | necessary hits | real | even | negative | positive | uncertain |
|---|---:|---:|---:|---:|---:|---:|---:|
|1..8|6512704|9114|0|260|8854|0|0|
|9..16|5651520|81|0|2|79|0|0|
|17..24|4790336|0|0|0|0|0|0|
|25..32|3929152|0|0|0|0|0|0|
|33..40|3067968|0|0|0|0|0|0|
|41..48|2206784|0|0|0|0|0|0|
|49..56|1345600|0|0|0|0|0|0|
|57..64|484416|0|0|0|0|0|0|
|65|0|0|0|0|0|0|0|
|total|27988480|9195|0|262|8933|0|0|

Log postcheck: 9195 unique tuples; 8933 spectral records with lo<=hi<0, no violations, maximum upper endpoint -738987598908 (in inherited scaled integer units). Moment orders 1:8928, 2:262, 3:5. Least shift counts 1:287, 2:5425, 3:22, 4:2593, 6:729, 8:58, 10:81. Thus the degree-six observed least-shift bound of six does NOT carry to degree seven even for necessary tuples: 139 hits beyond six. These were all rejected, so this is not a counterexample for actual positive witnesses; no pruning justified. Zero censor or uncertainty; conditional exactly-three-pair d=7 closure. Higher supports remain open at all degrees; three pairs at d=8..11 remain open. Artifact 17191387823, 306881 bytes, SHA256 14f5549acd44120a84b4c587fd1dcd1e64d85a93cd132a04ff9ef0713fac84a6 matches log and service metadata; ZIP contents not independently inspected. No target H computation, actual ppav rejection, independent scientific review or aggregate CI.

## Open threads

- Next d=8 only with exact row count and adapt shard width to preserve 8M cap; preserve all shifts. If a positive candidate survives authenticate inert valuation and ideal allocation. Investigate a genuine uniform support restriction, not extrapolate degree-six concentration.
- General Jacobian realization remains open, standing unchanged. Keep draft, no merge requested.

## Run report

GPT-6.2; exact served build, effort, provider session and concurrency cap unknown, no exposed override or delegation; peak one coordinator and one hosted control job. Run hash not recomputed. No other lead changed.
