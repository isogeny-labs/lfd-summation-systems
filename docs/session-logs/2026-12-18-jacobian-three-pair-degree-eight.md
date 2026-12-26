# LFD-ECC2K130-JACOBIAN — bounded degree-eight three-pair closure

2026-12-17 local / 2026-12-18 UTC. Conditional on inherited full original-E Hom lattice, trace, ramification and polarization certificates. Exactly three nonzero conjugate Fourier pairs, d=8 ONLY. No full norm exclusion, actual vector or Jacobian verdict.

## Preflight and custody

#165/#168/#173 merged; #523 sole matching open draft, predecessor head 581ffae05c6ec1577e3a1c7cd86bfcf4cce9d439. Default main repo and canonical, goal_brief, root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615, default ACTIVE bc76d9b586a1a70357125021873c9ad777d7bc73 read; same branch root AGENTS; scoped docs, docs/session-logs, .github and .github/workflows AGENTS 404. Branch ACTIVE 2e849f6161dfa02deba4f857e0ddaa643274ff8f, canonical 474168c1a3d88e96b01a7e38c5ad3989c9278767, prior receipt 26481ca4ce7d6bf4c68f8e1f300e82ecad3ee4ba read. Bounded writer claimed before implementation d2f2e5c62eb3ec9b3d769501e6f6ff8a17241846. Workspace #432 open draft bcadd7f02bdf4950ab601aa288be74a2b23db82b; root AGENTS f424667ae419767404f759858daeb9c525eabc59; docs and docs/results scoped AGENTS 404; branch index f254fa1624bdc27bb30d0bfa39c09f5475685730, default index bc0a15e2a12ce578c3a35cab7d457803b6be2cb0 read; workspace claim a3c70ed17136d770e92bd70f33bb535d598ccdf9. Dedicated KB and atlas tools not exposed; research-kb README read, exact query ECC2K130 Jacobian returned empty, lead_atlas.py UTF-8 retrieval failed (400), fallback lead_atlas search found adjacent audit files not a new same-lead result. Public web search for finite-field Jacobian/Hermitian positivity and exact lab project found related crypto repository background, not a superseding certificate; no novelty claim. Local git ls-remote failed DNS (exit 128), rustc/cargo/gh not on PATH; isolated connected lead branch used.

## Frozen contract and verification

Unchanged coefficient, row-sum, inert residue, ramified moments, certified interval and exact coverage machinery from degree seven. Only d=8 and six-shift shard width (formerly eight) change. For B=0 the number of nonzero A is 14; for positive B=1..6 counts are 16,15,14,11,8,1, mirrored under (A,B)->(-A,-B); B>=7 impossible. Thus 144 coefficients per shift, 9360 rows, 2080*144^2=43130880 streamed pairs, largest shard (64+63+62+61+60+59)*144^2=7651584 under 8M cap. All shifts retained. Same per-shard and global 100000 hit cap, 120s build and execution, 512 MiB address space, 5-minute hosted job. Cap exceedance is censor not closure. Deterministic, no seeds. Matched four-shift brute/unsharded/sharded join test, degree-eight exhaustive test. Source commit 8e347b7b7b44612cf406e13b6ea17cafc8676d89 blob 691a13130effcf81d18c7316dd8642ff7bdc3e8e; workflow commit 434dcfbbf072843343fd1d2d2c04b8ccb7f379fa blob 79070dbfe0a8f176b1ce2c54bb9d5cae6c43af59, inherited inputs verified by workflow before compile.

    rustc +1.85.1 --edition=2021 -O --test docs/session-logs/2026-12-18-jacobian-three-pair-degree-eight.rs -o /tmp/jacobian-three-pair-check
    (ulimit -v 524288; timeout 120s /tmp/jacobian-three-pair-check --test-threads=1 --nocapture eight_pair_)

## Executed receipt

Hosted [run 50225847607](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50225847607), job 154904046669, completed success. Rust 1.85.1 (4eb161250), two new tests passed, eight inherited filtered, 1.73s test time (not an isolated benchmark).

| least shifts | pairs | hits | real | even | negative | positive | uncertain |
|---|---:|---:|---:|---:|---:|---:|---:|
|1..6|7651584|13457|15|189|13253|0|0|
|7..12|6905088|458|0|4|454|0|0|
|13..18|6158592|0|0|0|0|0|0|
|19..24|5412096|0|0|0|0|0|0|
|25..30|4665600|0|0|0|0|0|0|
|31..36|3919104|0|0|0|0|0|0|
|37..42|3172608|0|0|0|0|0|0|
|43..48|2426112|0|0|0|0|0|0|
|49..54|1679616|0|0|0|0|0|0|
|55..60|933120|0|0|0|0|0|0|
|61..65|207360|0|0|0|0|0|0|
|total|43130880|13915|15|193|13707|0|0|

Connector log read 4724507 characters; 13915 unique tuple lines, 13707 spectral lines, all have lo<=hi<0, maximum upper endpoint -109769702460 in inherited scaled integer units; zero violations. Moment orders 1:13695, 2:193, 3:12, all real:15. Least shifts 1:519, 2:7782, 3:115, 4:3888, 6:1153, 8:458. No pruning from prior concentration. Artifact 17194634569 (464078 bytes), SHA256 c51b0a3ec92fbea8efa000b0096b991ef82ae53897a7d66ad0ed7c707a424e58 matches log/service, ZIP not independently inspected. No censor or uncertainty. Conditional exactly-three-pair d=8 closure only. No full minimum, actual vector, target H computation, ppav verdict, independent reviewer or aggregate CI.

## Open threads

Next d=9, independently derive coefficient count and largest allowed least-shift shard under 8M pair cap; preserve all shifts, matched controls and censors. Retain the general higher-support problem and do not treat a closed sparse stratum as a Jacobian obstruction. If bounded enumeration becomes nondiscriminating, seek a uniform restriction or return to target geometry under existing gates. General realization remains open; keep draft and no merge requested.

## Run report

GPT-6.2; exact served build, thinking effort, provider session and concurrency cap not exposed, no delegation or override interface found, peak one coordinator and one hosted control job. Run hash not recomputed without exact runtime values. No other lead changed.
