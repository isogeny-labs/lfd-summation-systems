# LFD-ECC2K130-JACOBIAN — actual local Abel coframe replay integration

2026-12-11 UTC. Draft #523, branch research/jacobian-signature-receipt-20261210. Preflight head 66c5d7c911e27e3cd4db3edbfe7b36de0ac8ee10, main c480975d7b83d30c0636dcdfb4b0f159aafed122, ACTIVE claim 08c9cc6f950d0c85e20df11341a6073eb3a5c17d. #165/#168/#173 merged, exact-lead PR search only #523 open; prior writer released. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; docs, session-logs, scripts scoped AGENTS return 404. Research-kb repository accessible, exact-lead code search empty; lead-atlas repository lookup 404 and dedicated interface not exposed. No exhaustive prior-art claim.

## Discriminating control

New Rust source [actual Abel coframe replay](2026-12-11-jacobian-actual-abel-coframe-replay.rs) commit 0e49168ee79c87aec94c06828dbfc3936a40e19c blob 73f9ab40b876d67c1655dd4ac0bce767d2fc6cda. It includes the byte-identical frozen GF(8) adapter, computes the actual first and second jets from the local equation f=w and inverse coframe derivative, then compares the full restricted matrices. It does not recover mixed coefficients by inverting expected B. The transverse case uses Q,R,S adjunction coframe columns and derivatives from the prior written section calculation (blob 9ceea3a4186d8d31c2e2a9792f32a243389fc709). The repeated-divisor case uses symmetric u,v, not ordered tangent coordinates. The bitangent case computes adjunction values and derivatives over F4 via F_z=1+x z^2, F_x=x^2+z^3, z'=F_x/F_z and (F_z)'=z^2. Only after asserting the binary output does it use the frozen F8 adapter. Expected full matrices and ranks 2,1,0,0; the product is a local-factor control. Two explicit gauge equivalences and all restricted-square diagonals checked by assertions. No random seeds needed: deterministic fixed points and fields, no timings.

## Replay contract

Append-only shell gate commit ed77afd84a61303e44ae317a39693ac4acc0bd81 blob 132914df88d3693b1e00417fe71bb4fd388f9e9b. Previous script is an exact byte prefix; old adapter blob unchanged. Compile: rustc +1.85.1 --edition=2021 -D warnings -C overflow-checks=yes -C opt-level=2 --test <actual source> -o <test binary>. Execute: (ulimit -v 524288; timeout 120s <test binary> --test-threads=1 actual_abel_coframe_replay). Preserve compile/run status, logs, input and output SHA256, require exactly one test pass and four filtered existing tests. No target dispatch or increase in caps. Existing gates remain intact.

## Validation and disposition

Same-coordinator written check of finite-field inverse exponent (2 for F4, 6 for F8), inverse-coframe derivative, implicit bitangent derivative, symmetric flex input, gauge differences, matrix comparison and scope. Remote exact source round-trip, source blob and unchanged adapter check, original shell gate exact-prefix check passed. Local rustc/cargo absent, local git ls-remote failed DNS. Connected GitHub used. Hosted run 48870147654 was queued on inspection; no new compilation or test success claimed. Initial gate update with unsupported ref parameter rejected; corrected with documented branch and blob SHA. Independent reviewer, aggregate CI, accepted target geometry and target evaluation remain pending. This is uncompiled/unexecuted implementation and deterministic replay specification, not a new measured result or a Jacobian verdict. Next inspect source-bound job/logs (preserve any failures), then pursue accepted geometric representative and independent polarization review. Standing unchanged.

## Run report

GPT-6.2; exact build, thinking level, provider session ID and worker cap not exposed; no delegation/effort override, peak one coordinator. Run hash not recomputed. No merge requested. Workspace index and remote verification tracked separately.
