# Explicit map verifier preparation: dimension-two control

2026-12-02 Pacific; LFD-ECC2K130-JACOBIAN. Successor to #353. **Uncompiled, unexecuted source, not a new independently verified certificate.** No genus-130 realization, timing or target claim.

## Frozen inputs and method
Main preflight 8d62ba66b228c7549ab954e474e24ba4e42629f5; #337 receipt b0895b0063dedc2a495202cc55640c93fe03a2bc; #346 map proof cef7362d1c45eb0834e1dde871d83021d2d3d6c4; #353 chart and label proof 3e011a318929a95f78d740a58cd8bf58fcd7efe2. Source: [explicit map replay](2026-12-02-jacobian-explicit-map-replay.rs), blob b2c928dd021f6f16da33397c39bec55160054306 at e2270885a1819e2b5f8b541fb13192babba04a39.

Write R=N/D, G=M/B, h=u^3+u+1 and H=(u+1)h+u. Instead of sampled rational values, the verifier checks the polynomial
`(N^2+D^2) B^2 h + (M^2+MB)NDh + HNDB^2 = 0`
coefficientwise in F8, in the archived t^3+t^2+1 representation. This is equivalent to the required rational identity because all denominator factors are nonzero polynomials. Synthetic division measures exact orders at each finite branch and degree differences at infinity; the differential check also uses exact polynomial multiplication. The code compares all three accepted maps and the three rejected infinity-double orientations, and tests all six infinity-simple double-double orientations against the simple residue condition. Three degree-two residue obstructions are included. The wrong-G constant and wrong-R scaling controls are matched to each accepted orientation. The constant mutation adds a, not 1: adding 1 would preserve the identity and represent inversion. Wrong embedding order is checked against the disjoint frozen slope set.

The code's intended observations are three zero residuals, six nonzero mutated residuals, 0/6 infinity-simple survivors, 3/6 infinity-double survivors, 3 degree-two rejections, four valuations and ramification indices per accepted map, three logarithmic derivative identities and three correct/three wrong slopes. These are **assertions, not observed outputs**. It does not independently establish the geometric projection-classification completeness (in particular the single-double case), the archived divisor descent, the identification of the local common-cover parameters, or the genus-130 Torelli assertion.

## Reproduction contract
From repository root, with pinned rustup toolchain already installed:
```sh
src=docs/session-logs/2026-12-02-jacobian-explicit-map-replay.rs
rustc +1.85.1 --version --verbose
git hash-object "$src"
sha256sum "$src"
rustc +1.85.1 --edition=2021 -D warnings -C overflow-checks=yes -C opt-level=2 "$src" -o /tmp/jac-map
timeout 120s /tmp/jac-map
```
Expected source Git blob as above. No randomness, no seeds, no benchmark or paid compute. Preserve stdout/stderr, exit status and compiler identity, including any compiler failures or timeouts. Do not count the PASS string in the source as execution evidence.

## Run report and disposition
Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; scoped docs and session-logs AGENTS 404. Main ACTIVE predecessor #353 marked writer released; #165/#168/#173/#337/#346/#353 merged; open Jacobian PR search empty before tracking. #359 tracking commit 7e60910a9267efc477c125f575b2f0414a91d9f8. Connector branch is isolated; local git ls-remote failed DNS resolution, no rustc/cargo/gh in PATH or rustc under /usr, /opt or /home/oai. Workspace instructions and docs/results/index.json (blob 9c5f69cad8b4ed21163f274331603a728788260e) read; index contains older orbit and twist entries. KB README and knowledge README read; direct KB and lead-atlas tools not exposed. No exhaustive prior-art claim. GPT-6.2, exact version/thinking level unknown, run hash rh1-ff81d94ea8f923bf (verified SHA256 of frozen metadata); one coordinator, no delegate facility or exposed concurrency cap. Session ID unavailable. Actual checks: remote source reads and source/commit custody, manual polynomial denominator derivation and review of negative-control choices; no compiler run or independent reviewer.

## Open threads
Release bounded writer after publishing this checkpoint. Next: run the pinned verifier under an authorized Rust runner, retain exact receipt, fix any assertion or compilation failure before promoting it. Review the single-double completeness argument separately and independently verify archive labeling (e.g. through a regular grid with proved zero bound). General genus-130 realization remains open. Do not mark ready or merge this uncompiled preparation on our behalf.
