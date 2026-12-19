# LFD-ECC2K130-JACOBIAN — bounded degree-ten three-pair closure

2026-12-18 UTC. Conditional on inherited original-E geometric Hom lattice, polarization trace, inert residue and ramified moment certificates. Exactly three nonzero conjugate Fourier pairs, d=10 ONLY. No full norm exclusion, actual vector, target H computation, ppav rejection or Jacobian verdict.

## Preflight and custody

Default branch main, base c480975d7b83d30c0636dcdfb4b0f159aafed122; prior #523 head 7b7c4a6c31e9ccb5eee76d4219ed7ea7cff0ac0b; #165/#168/#173 merged; sole matching open draft #523. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615 on main and continuation; scoped docs, session-logs, .github and workflows AGENTS returned 404 (main docs and session-logs also 404). Read main and branch canonical, ACTIVE, goal_brief, degree-nine receipt (blob 4bedd5304174735c89080ad3b70d2a96dff22c13), source and inherited moments, workflow. Prior bounded writer released. Research claim 3ff294584a93c50aa83d0a64f5da1a8d554d8886; workspace #432 open draft at prior head 570df3abb29ce4c1cb27c7cd901645ce7d36cf85, claim f33510fb69579d6dcf9a8aacb8af166dbe21f41d. Read workspace main/branch AGENTS, index, ACTIVE, recovery note. Prior index has 464 records and 237 checkpoints in canonical orbit-jet result. Old December 6 tracking entry on main is not a matching live PR; no second matching open PR found. KB and knowledge READMEs read; exact lead repository search returned adjacent workspace history, not actual atlas or knowledge lead. Dedicated research-KB/atlas service not exposed; workspace tools/lead_atlas.py 404. Public prior-art search on totally positive trace forms returned Smyth (1984), https://doi.org/10.5802/aif.975 and cyclotomic quadratic forms (2000); no novelty certification. Local Git ls-remote fails DNS; rustc, cargo, gh absent on PATH. Connected isolated branch used.

## Frozen contract

No changes to coefficient, exact row-sum, inert residue, moment, spectral or hit bounds. For B=0 there are 18 nonzero A. For B=1..7 the counts are 20,19,18,17,14,13,8 by (A-B/2)^2+7B^2/4<100; B>=8 impossible. Sign symmetry gives 236 coefficient rows per shift and 15340 total. Required coverage is 2080*236^2=115847680. Largest two-shift shard 127*236^2=7073392; three shifts would exceed 8M. All shifts retained. Existing caps: 8M pairs per shard, 100000 hits per shard and degree, 512 MiB execution address space, 120s compile and execution, five-minute hosted job. Deterministic, no RNG/seeds; no isolated timing claim. Four-shift brute/unsharded/sharded matched control and full degree-ten test. Source commit 199eddfd7ed74620b0d7b3a00efdbd81cc59db64 blob 410681912904d94df46ad69849169134fc90236a; workflow commit f366b692abdacf444dad60389be8e0c94ce01062 blob f9cf35541bf690fdadf77222c7350d3b35aa4278. Inherited source hashes checked by workflow.

    rustc +1.85.1 --edition=2021 -O --test docs/session-logs/2026-12-18-jacobian-three-pair-degree-ten.rs -o /tmp/jacobian-three-pair-check
    (ulimit -v 524288; timeout 120s /tmp/jacobian-three-pair-check --test-threads=1 --nocapture ten_pair_)

## Executed receipt

Hosted [run 50240294843](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50240294843), job 154951031252, all steps completed success. Rust 1.85.1 (4eb161250), 2 new tests passed, 8 inherited filtered, 5.75s test time (not isolated benchmark).

| least shifts | pairs | hits | real | even | negative |
|---|---:|---:|---:|---:|---:|
|1..2|7073392|22109|10|322|21777|
|3..4|6850608|11726|5|133|11588|
|5..6|6627824|5950|5|45|5900|
|7..8|6405040|4411|2|44|4365|
|9..65 (29 remaining shards)|88890816|0|0|0|0|
|total|115847680|44196|22|544|43630|

No positive, uncertain or resource-censored candidates. Read 14837943 log characters, 44196 unique tuple lines, 43630 interval records, every lo<=hi<0; maximum upper endpoint -124789971736 scaled integer units. Valuation order 1:43613, 2:544, 3:17; 22 real-only. Least-shift histogram: 1:1538, 2:20571, 3:447, 4:11279, 5:72, 6:5878, 7:22, 8:4389. No pruning justified (degree nine reached shift 12). Artifact 17202096311 (1507693 bytes) digest ed65923a209cf971fbf8cd3c12cd5b1d02fc349c6ef62f99668491810d4353f2 matches service and log; ZIP bytes not inspected. Conditional closure exactly-three-pair d=10 only, not general short norm absence. No independent referee or aggregate CI.

## Open threads

Next d=11 with independently derived coefficient count and shard bound; keep all shifts, unchanged caps and explicit censors. If total hit cap reached, record incomplete coverage, do not silently raise cap. After this stratum prefer uniform higher-support restriction or target-specific geometry rather than indefinite sparse enumeration. General realization open, standing unchanged; keep draft, no merge requested.

## Run report

Model GPT-6.2; served build, thinking level, provider session ID and worker cap unavailable. Run hash rh1-ff81d94ea8f923bf computed using explicitly unknown version/effort (not a fingerprint of hidden settings). No delegation or override interface exposed; peak one coordinator and one hosted qualification job. No other lead changed. Execution head f366b692abdacf444dad60389be8e0c94ce01062.
