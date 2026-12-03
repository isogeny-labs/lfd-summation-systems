# Small core-excursion oracle — uncompiled proposal

Lead LFD-ECC2K130-NONGALOIS-COVER only. #347 report blob edcbed41ab707937ba1fb0494b41dc48094dd3f8; #340 source SHA256 2ffb2314d437d36d5edbc7d8b8bc1c6d2264865240006dbaa8a74b8f755b80eb. #348 releases writer. #354 tracking-only merged externally as 3ea6ee27f437a5c758158a6d9a94dfbbdf82249d; #355 is focused successor. Base 3ea6ee27f437a5c758158a6d9a94dfbbdf82249d. Preserve #84/#159/#176 and #340 frozen inputs.

New dependency-free Rust proposal: full division-free Leibniz determinant vs truncated Schur times separate correction, correction vs det(I-tN), eight division-free determinant-derived traces vs dense powers, exact weighted candidate counts vs explicit BC/BNC enumeration and cap-one-below censorship. Nonzero product iff sum of valuations <k; each path counted once, regardless of cancellation. Cap is path-only, not total graph admission. Degree bound 3n+2 fits 3n+4 slots. Tiny n<=5 only.

Deterministic panel: 10 hand combinations, 64+1024 two-state blocks, 2560 padded one-dimensional carry controls (256+1024 coefficient tuples, each with two offsets). Support 0..4; shifted support and box by 2*2^(k-1), preserving matrix and deficiency. Total planned 3658 cases, 29264 trace comparisons, NOT executed results. No random seeds.

Checks actually executed: live PRs #84/#159/#162/#176/#178/#340/#347/#348; #347 contains REPORT.md only (separate checkpoint 404); #348 merged and ACTIVE writer released. No matching open same-lead PR at startup. Root AGENTS read; research/AGENTS.md, scoped research AGENTS and docs/AGENTS.md return 404. Read #340 manifest/checkpoint/session and independent oracle. Manual review of arithmetic/degree bounds only; no compiler or independent review. rustc/rustup absent from PATH, git ls-remote DNS failure. Connected GitHub used for isolated branch instead. Research-KB/atlas live MCP not exposed; no claim of absence. No paid compute, no CI claim.

Reproduce (not executed):
```sh
rustc +1.90.0 --edition=2021 --test -O -C overflow-checks=yes -D warnings research/ecc2k130-nongalois-followup/sign-order31-core-excursion-oracle-20261202/oracle.rs -o /tmp/ecc2k130-excursion-oracle
timeout 90 /tmp/ecc2k130-excursion-oracle --nocapture
```

Next: compile pinned Rust1.90.0 and independently review; retain failures; only then qualify weighted histograms on 256 frozen rows under cumulative 20M visits/2M slots, separate scans, compaction, correction and allocation. No high-degree frozen traces, independent signed numerator, full S131 lift, Weil match, target action, evaluatable map, yield or complete transfer cost. Precisions4..6 unscreened.

Run report: GPT-6.2 family; serving version and effort unknown, no exposed effort control or worker delegation; cap unknown, peak one coordinator. Bounded session 2026-12-02; exact runtime ID unavailable. No paid compute. Proposal standing, keep draft; bounded writer released after publication. Workspace index #260 draft.
