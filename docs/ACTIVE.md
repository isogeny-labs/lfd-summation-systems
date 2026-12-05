# Active goal and items

Owner-pinned work queue. `tools/goal_brief.py` prints this file at the start
of every Claude and Codex session (SessionStart hooks) and for `/goal`
(AGENTS.md, "Goal: what to work on next"). When this file has no unchecked
item, sessions fall back to the newest "Open threads" in `docs/session-logs/`.

Keep it short: one goal, a few ordered items. Sessions add their task here as
the first step of the task (AGENTS.md, "First step of every task"), keep the
line current, and tick it when done; history belongs in the session log or the
PR, not in this file.

## Current goal

Obtain a measured improvement in relation yield per linear system for the linearized root-finding (LRF) decomposition on binary curves: (a) factor bases or summand counts that give more relations per linear system; (b) use the Koblitz/Frobenius structure at prime n (for example ECC2K-130, n = 131) through a cover or a descent. Pinned by the owner 2026-11-21.

## Active items

- [ ] LFD-ECC2K130-NONGALOIS-COVER: audit core-block size bound collection (GPT-6.2, started 2026-12-05, branch research/ecc2k130-core-block-bound-20261205; successor to merged #435; PR #437; bounded writer released; source-bound handoff 1/1 hosted test, 64 paired fixtures; conditional phase envelope: fresh exact-capacity list shares baseline projection payload peak; reuse peak penalty 927919..960687 B under archived-capacity/V=n scenario; fresh/refusal controls pending; complete capacity/operation ledger and independent review pending; no frozen execution)

- [ ] LFD-ECC2K130-JACOBIAN: archive verified target binding receipt (GPT-6.2, started 2026-12-05, branch research/jacobian-target-binding-receipt-20261205; successor to externally merged #434; PR #436; bounded writer active)

- [ ] LFD-ECC2K130-JACOBIAN: bind certified target inputs and integrate receipt driver (GPT-6.2, started 2026-12-05, branch research/jacobian-target-driver-20261205; successor to merged #432; PR #434; bounded writer superseded by binding-receipt continuation)
- [ ] LFD-ECC2K130-JACOBIAN: qualify target receipt recovery boundary (GPT-6.2, started 2026-12-05, branch research/jacobian-target-receipt-boundary-20261205; successor to merged #429; PR #432; bounded writer released; hosted 11/11 tests, byte-prefix and status controls, downloaded ZIP SHA256/7 CRCs verified; receipt 349e68003cf0bb11e92a9e5c527cbf5d89bd2ed7; next actual hash-bound producer/consumer driver, external kill qualification and phase meters; no target execution; independent review and realization open)

- [ ] LFD-ECC2K130-NONGALOIS-COVER: determinant boundary review and exact generic controls (GPT-6.2, started 2026-12-05, branch research/ecc2k130-determinant-boundary-review-20261205; successor to merged #431; PR #433; bounded writer released; written determinant-image rank/minimal-polynomial discrepancy gate; independent review, interface and ledger pending; no frozen execution)

- [ ] LFD-ECC2K130-JACOBIAN: stream exact frame column receipts and typed censor (GPT-6.2, started 2026-12-05, branch research/jacobian-frame-column-receipts-20261205; successor to merged #427; PR #429; hosted 8/8 tests, exact nonrational 343/49/49 and direct-lift 525/525/75, forced cap one committed row, ZIP SHA256 and 7 CRCs verified; receipt 9440558580506c2e6045b459f1d4b879a874963b; next source-bound target driver, prefix parser/phase meters then capped target arms; independent review and realization open; bounded writer released)
- [ ] LFD-ECC2K130-NONGALOIS-COVER: coefficient provenance and consumer boundary audit (GPT-6.2, started 2026-12-05, branch research/ecc2k130-coefficient-provenance-20261205; PR #428; successor to merged #426; bounded writer released; six-case local coefficient classification and opposite-parity relevance proof, conditional all-arm selection deficit 84797; independent review and full ledger pending; no frozen execution)

- [ ] LFD-ECC2K130-NONGALOIS-COVER: audit nonliteral weighted consumer prerequisites (GPT-6.2, started 2026-12-04, branch research/ecc2k130-nonliteral-consumer-audit-20261204; PR #426; bounded writer released; successor to merged #421; weighted lane-only payload ambiguity, 32-bit field width on archived row; written proof only; independent review and full ledger pending; no frozen execution)

- [ ] LFD-ECC2K130-JACOBIAN: recover pinned exact H determinant replay (GPT-6.2, started 2026-12-05, branch research/jacobian-hermitian-det-replay-recovery-20261205; successor to externally merged #424; PR #425; externally merged; hosted receipt successor; superseded)

- [ ] LFD-ECC2K130-JACOBIAN: verify exact H determinant receipt (GPT-6.2, started 2026-12-05, branch research/jacobian-hermitian-det-receipt-20261205; successor to merged #425; PR #427; hosted 2/2 tests and all five statuses zero; exact det H=38531015900842053623; 1669 inert primes and full CRT receipt 609f506aee7b4fb8b01e03f451190d745e44e655; downloaded ZIP and matrix digests verified; next per-column certificates, typed censor and nonrational fixture, then capped direct/PLU comparison; independent review and realization open; bounded writer released)

- [ ] LFD-ECC2K130-JACOBIAN: complete exact H determinant replay (GPT-6.2, started 2026-12-05, branch research/jacobian-hermitian-det-replay-20261205; successor to externally merged #423; PR #424; externally merged tracking-only; superseded; frozen source on main, hosted replay and receipt pending)

- [ ] LFD-ECC2K130-JACOBIAN: independent exact Hermitian determinant certificate (GPT-6.2, started 2026-12-05, branch research/jacobian-hermitian-det-certificate-20261205; successor to merged #422; bounded writer superseded by this continuation; PR #423 merged externally; hash-bound H and exact determinant certificate, no frame execution)

- [ ] LFD-ECC2K130-JACOBIAN: implement bounded quadratic-ring arithmetic (GPT-6.2, started 2026-12-05, branch research/jacobian-frame-ring-backend-20261205; successor to merged #420; PR #422; locked Rust 1.85.1 small controls 5/5 on push and PR, 2352 gcd/quotient pairs, three exact synthetic degree triples, downloaded ZIP verified; exact det T0 (205-digit odd norm) and det U=1 certified independently, hosted 3/3 determinant tests, 15/34 inert primes, downloaded ZIP verified, receipt 6bf97d10742482b8b6f7ed2675927e1fb12b0886; next hash-bound H input/determinant driver, full per-column/censor records, nonrational frame control and capped comparison; independent review and realization open; bounded writer released)

- [ ] LFD-ECC2K130-NONGALOIS-COVER: audit disjoint capture ledger (GPT-6.2, started 2026-12-04, branch research/ecc2k130-capture-ledger-20261204; bounded writer released; tracking-only #418 superseded by merged substantive #419; successor to merged #417; written analysis only)
- [ ] LFD-ECC2K130-NONGALOIS-COVER: audit source-recovery accounting and representation limits (GPT-6.2, started 2026-12-04, branch research/ecc2k130-source-recovery-audit-20261204; PR #421; bounded writer released; separate dense fill + four arm units exceeds cap by 75077, three arm units + literal BC visits by 7545, two arm units + dense fill + BC by 55535; written conditional exclusions, no frozen execution; conditional five-separate-charge direct rank schedule exceeds cap by 27087; independent review and complete ledger pending; no frozen execution)

- [ ] LFD-ECC2K130-NONGALOIS-COVER: audit cheaper capture representation (GPT-6.2, started 2026-12-04, branch research/ecc2k130-capture-representation-audit-20261204; PR #417; bounded writer released; conditional one-word capture plus disjoint delayed index exceeds cap by 4582; independent review and complete ledger pending; no frozen execution)

- [ ] LFD-ECC2K130-NONGALOIS-COVER: archive later diagnostic budget receipt (GPT-6.2, started 2026-12-04, branch research/ecc2k130-later-budget-receipt-20261204; PR #416; bounded writer released; two same-panel hosted passes, 64/58/64/51 witnesses; separate CI guard failed; complete meter and independent review pending; no frozen execution)

- [ ] LFD-ECC2K130-NONGALOIS-COVER: qualify later diagnostic budget stops (GPT-6.2, started 2026-12-04, branch research/ecc2k130-later-budget-controls-20261204; PR #411; bounded writer released; successor to merged #410; four later-budget stop categories prepared on 64 matched fixtures; source and workflow pinned, uncompiled/unexecuted; independent review and complete downstream accounting pending; no frozen execution)

- [ ] LFD-ECC2K130-NONGALOIS-COVER: audit diagnostic refusal budget boundary (GPT-6.2, started 2026-12-04, branch research/ecc2k130-refusal-budget-boundary-20261204; successor to merged #408; PR #410; bounded writer released; exact conditional enabled-guard/store charge exceeds cap by 85193 on capacity-fitting archived (3,0,7); later budget-stop controls and independent review pending; no frozen execution)

- [ ] LFD-ECC2K130-NONGALOIS-COVER: archive causal diagnostic refusal qualification (GPT-6.2, started 2026-12-04, branch research/ecc2k130-refusal-receipt-20261204; successor to merged #406; PR #408; bounded writer released; 1/1 hosted test, 64 fixtures, forced core/arm/project 64/51/50, 64 cap witnesses; separate CI guard failed; review and full meter pending; no frozen execution)

- [ ] LFD-ECC2K130-NONGALOIS-COVER: wire diagnostic refusal replay into bounded CI (GPT-6.2, started 2026-12-04, branch research/ecc2k130-refusal-ci-gate-20261204; successor to merged #404; PR #406; bounded writer released; CI replay wired; corrected forced-witness causal guard; unexecuted at checkpoint, independent review and complete meter pending; no frozen execution)
- [ ] LFD-ECC2K130-NONGALOIS-COVER: deterministic diagnostic refusal continuation controls (GPT-6.2, started 2026-12-04, branch research/ecc2k130-refusal-control-20261204; successor to merged #402; PR #404; bounded writer released; test-only actual shared-buffer matched refusal replay prepared, eight source anchors verified; uncompiled/unexecuted; independent review and complete meter pending; no frozen execution)

- [ ] LFD-ECC2K130-NONGALOIS-COVER: audit refusal continuation cost and scope (GPT-6.2, started 2026-12-04, branch research/ecc2k130-refusal-continuation-audit-20261204; successor to merged #400; PR #402; bounded writer released; written conditional count-only capacity-refusal continuation; seven negatives retained; review and executable qualification pending; no frozen execution)

- [ ] LFD-ECC2K130-NONGALOIS-COVER: qualify tail storage layout independently (GPT-6.2, started 2026-12-04, branch research/ecc2k130-tail-layout-control-20261204; successor to merged #398; PR #400; bounded writer released; 3 hosted tests passed, 49 fit/15 capacity refusals; archived k=3 panel: 7/106 arm-only and mixed capacity failures; scratch refusal not production rollback; seven mandatory regression keys recorded; whole-function retry conditionally exceeds cap by 878393 before second capture on largest row; complete meter and independent review pending; no frozen execution)

- [ ] LFD-ECC2K130-NONGALOIS-COVER: archive production-boundary receipt and audit metadata cost (GPT-6.2, started 2026-12-04, branch research/ecc2k130-production-boundary-receipt-20261204; successor to merged #396; PR #398; bounded writer released; 1/1 hosted test, 64 fixtures; written tail-layout guard; full cost and review pending; no frozen execution)

- [ ] LFD-ECC2K130-NONGALOIS-COVER: finish production-boundary replay publication (GPT-6.2, started 2026-12-04, branch research/ecc2k130-production-boundary-replay-20261204; successor to externally merged partial #395; PR #396; bounded writer released; scratch control prepared, execution and review pending; no frozen execution)

- [ ] LFD-ECC2K130-NONGALOIS-COVER: production-boundary delayed indexing controls (GPT-6.2, started 2026-12-04, branch research/ecc2k130-production-boundary-results-20261204; successor to frozen tracking-only #392; bounded writer released; superseded by #396; no frozen execution)

- [ ] LFD-ECC2K130-NONGALOIS-COVER: audit production-boundary delayed indexing (GPT-6.2, started 2026-12-04, branch research/ecc2k130-production-boundary-20261204; successor to merged #391; bounded writer released; superseded by #396; written qualification; no frozen execution)

- [ ] LFD-ECC2K130-NONGALOIS-COVER: archive delayed SCC index qualification and assess production metadata lifetime (GPT-6.2, started 2026-12-03, branch research/ecc2k130-scc-index-receipt-20261203; successor to merged #389; PR #391; bounded writer released; 2/2 hosted main-push tests passed, 64 fixtures, written metadata lifetime audit; production boundary/meter/review pending; no frozen execution)

- [ ] LFD-ECC2K130-NONGALOIS-COVER: audit SCC-local index schedule (GPT-6.2, started 2026-12-03, branch research/ecc2k130-scc-index-ledger-20261203; successor to merged #383; PR #385; bounded writer released; written core-only delayed index proof and conditional 9c subtotal; Rust matched qualification, complete meter/review pending; no frozen execution)

- [ ] LFD-ECC2K130-NONGALOIS-COVER: archive forward CSR orientation qualification and audit fused capture costs (GPT-6.2, started 2026-12-03, branch research/ecc2k130-forward-support-receipt-20261203; successor to merged #382; PR #383; bounded writer released; 1/1 hosted test passed, 64 actual fixtures, BC/BNC orientation nonvacuity 35/31; conditional regrouping cost exclusion; SCC-local indexing and full meter/review pending; no frozen execution)

- [ ] LFD-ECC2K130-NONGALOIS-COVER: forward CSR support provenance and orientation control (GPT-6.2, started 2026-12-03, branch research/ecc2k130-forward-support-20261203; PR #382; bounded writer released; successor to merged #381; full and same-SCC second scans excluded; 64 small fixtures prepared; hosted qualification and full fused meter/review pending; no frozen execution)
- [ ] LFD-ECC2K130-NONGALOIS-COVER: archive shared-index qualification and audit endpoint provenance (GPT-6.2, started 2026-12-03, branch research/ecc2k130-shared-index-receipt-20261203; PR #381; bounded writer released; successor to merged #379; shared-index hosted 3/3 passed; written provenance audit; full meter/review pending; no frozen execution)
- [ ] LFD-ECC2K130-NONGALOIS-COVER: audit downstream meter completeness after actual-carry qualification (GPT-6.2, started 2026-12-03, branch research/ecc2k130-downstream-meter-20261203; PR #379; bounded writer released; successor to merged #376; literal weighted BC continuation exceeds cumulative cap by at least 36024 under stated schedule; weighted mod4 two-plane alternative written, 3/3 Rust controls passed pinned hosted gate; repository-wide publication guard failed; sparse setup-inclusive Rust controls 3/3 passed hosted gate; strict shared-index Rust controls prepared (4096 panels; unexecuted), hosted gate pinned; complete meter and independent review pending; no frozen execution)

- [ ] LFD-ECC2K130-NONGALOIS-COVER: archive actual-carry qualification receipt and reconcile cancelled CI (GPT-6.2, started 2026-12-03, branch research/ecc2k130-actual-carry-receipt-20261203; PR #376; bounded writer released; successor to merged #374; 12/12 hosted tests, 64 fixtures, 44 mixed; broader publication guard failed; complete downstream meter and independent review pending; no frozen execution)
- [x] LFD-HIGHER-SUMMAND-GROWTH: universal padded interchange (ChatGPT, started 2026-12-02, branch research/higher-summand-interchange-20261202; PR #365; 13 N11 declarations, independent controls and review passed; source-bound full Lean audit adopted; identical PDF and publication guard 459/459; repair CI 47067651648 passed every job on 9656872caa99a2512d21f6204c0de3adafa8dfb0; canonical source and analytic growth continuation tracked separately, full theorem remains open)
- [ ] LFD-HIGHER-SUMMAND-GROWTH: canonical source, actual unit families and elliptic analytic bridge (ChatGPT, started 2026-12-03, branch research/higher-summand-source-analysis-20261203; PR #370, continuation of PR #365; N12–N49 locally kernel-checked and independently reviewed: 38 modules, 391 exact audits; actual E0 prime-field source unit and least-LFD window floor((k-10)/14)+1 through mk+1 proved for every m>=2 and k>=max(24,m), with arbitrarily large suitable primes; final hosted/default integration, manuscript refresh and publication consistency in progress)
- [x] Refresh saved Lean audit after Newton proof-library registration (ChatGPT, 2026-12-02, branch fix/newton-publication-artifacts-20261202; PR #349; source-bound hosted full audit passed; canonical offline paper rebuild and 66-page review passed; unchanged publication guard 457/457; independent provenance review; full higher-summand theorem remains open)
- [x] LFD-HIGHER-SUMMAND-GROWTH: corrected Newton factorization and split-root resultant (ChatGPT, 2026-12-02, branch research/higher-summand-newton-factorization-20261202; PR #331; nine new declarations kernel-checked; independent review passed; full growth specialization and target existence remain open)
- [ ] LFD-ECC2K130-JACOBIAN: compare original-lattice primitive frame degrees (GPT-6.2, started 2026-12-04, branch research/jacobian-original-lattice-content-20261204; successor to merged #414; PR #415; written saturation proof and actual-form n=2 control 525 to 75; H ZIP and matrix digests rechecked; next capped Rust three-outcome comparison; independent review and realization open; bounded writer released)
- [x] Replay the Jacobian control in Rust and identify its genus-three normalization (Codex, started 2026-12-02, branch research/jacobian-genus3-model-evidence-20261202; PR #337; 24/24 first jets, 12/12 branch lines, full upstream hashes, two agent reviews, unique model among 14)
- [x] LFD-ECC2K130-NONGALOIS-COVER: qualify valuation-aware order-31 carry preflight (Codex, 2026-12-02, branch research/ecc2k130-order31-valuation-evidence-20261202; PR #340; 256 rows, four censored cases recovered, 15 tests, independent reviews; bounded writer released)
- [x] LFD-ECC2K130-NONGALOIS-COVER: execute and independently qualify packed production projection (Codex, 2026-12-02, branch research/ecc2k130-packed-projection-execution-20261202; PR #366; 256 rows complete, 212 nonzero/44 zero; independent review and Rust controls passed; bounded count-only gate complete)
- [ ] LFD-ECC2K130-NONGALOIS-COVER: qualify parity-based BNC materialization and determinant correction under cumulative caps (Codex, 2026-12-02; successor to #366; largest literal continuation exceeds remaining budget; binary-support identity derived; frozen matrices and traces not admitted; bounded writer released after evidence publication)
- [ ] LFD-ECC2K130-NONGALOIS-COVER: qualify SCC-local parity and streaming determinant small controls (GPT-6.2, started 2026-12-03, branch research/ecc2k130-scc-small-controls-20261203; PR #371; eleven source-bound hosted tests passed across three runs; matched replacement-fold synthetic qualification passed; production integration boundary audit written; bounded writer released; no frozen execution)
- [x] Classify and verify quadratic sign-cover ramification profiles through different budget 260 (Codex, 2026-12-01, results PR #176 merged as 1198d7ab915c5248f9ebf48bc43af4df8a9fccfe; 11 Rust tests, 129 genus-family controls, two mathematical reviews; PR159 arithmetic replay compiled; remote CI tracked separately)
- [ ] LFD-SPLIT-DEGREE8: exact split m=5,k=3 seed=0 D8 at both original primes; D7-seeded lift and frontier witness audit (ChatGPT, started 2026-11-30, branch research/lfd-split-d8-frontier-audit-20261130; PR #161 frontier proof and verified input hashes, local compiler and raw D7 archive needed; PR #160 externally merged uncompiled checker source; predecessor #35; local-only; scientific obligation remains open)
- [ ] Depth-14 D6 input derivation certificates only (ChatGPT, 2026-12-02, branch research/depth14-offline-preflight-20261202; bounded writer active; offline qualification preflight, predecessor #240; local-only, no paid compute; 0/2 complete)
- [ ] LFD-HAMMING-S4-SOLVER: verify published recovery custody and retain open frozen solver-degree/cold-cost gate (ChatGPT, started 2026-12-01, branch research/hamming-s4-custody-verification-20261201; #151/#153/#155 scientific predecessors, #169/#172 merged recovery records; PR #180; custody replay complete, blocked on matched runner and toolchain; scientific gate open)
- [x] Measure projected useful rank of weight-three Koblitz rows (Codex, started 2026-11-28, branch research/hamming-w3-rank-20261128, PR #150)
- [x] Measure full-output direct collection on frozen weight-three Koblitz targets (Codex, started 2026-11-28, tracking PR #147 merged before evidence; completion PR #149, 14,495 independently checked rows)
- [x] Measure native direct pair-table floor on frozen weight-three Koblitz targets (Codex, started 2026-11-28, tracking PR #143 merged before timing evidence; completion PR #146, six checked native runs)
- [x] Screen weight-three three-summand Koblitz yield (Codex, started 2026-11-28, tracking PR #139 merged before evidence; completion PR #142, exact 24-target coverage and direct cost)
- [x] Audit short ECC2K-130 transfer target action (Codex, started 2026-11-28, branch research/ecc2k130-short-transfer-target-action-20261128, PR #136; separate full and zero-action bounds checked)
- [x] Verify full ECC2K-130 transfer lattice (Codex, started 2026-11-28, branch research/ecc2k130-full-transfer-lattice-20261128, PR #134; exact index and determinant, two completed reductions)
- [x] Remove misplaced APS–PKM note and verifier from LFD repository (Codex, started 2026-11-28, branch codex/revert-misplaced-aps-pkm-20261128, PR #132)
- [ ] LFD-ECC2K130-SHORT-TRANSFER: archived-plane saturation certificate preflight (GPT-6.2, started 2026-12-03, branch research/ecc2k130-short-transfer-saturation-preflight-20261203; PR #375; successor to merged #367; exact saturation index and conditional plane exclusion proof published; no numerical index; unchanged qualified ignored archive calculation pending applicable admission; bounded writer released)
- [x] Prove degree of two-conjugate ECC2K-130 transfer (Codex, started 2026-11-28, branch research/ecc2k130-two-conjugate-degree-20261128, PR #129; conditional degree formula and exact arithmetic)
- [x] Identify the ECC2K-130 trace-kernel Deligne lattice (Codex, 2026-11-28, branch research/ecc2k130-trace-kernel-lattice-20261128, PR #128; integral module proof and coefficient check)
- [x] Prove target-subgroup transfer for the explicit ECC2K-130 Jacobian candidate (Codex, 2026-11-28, branch research/ecc2k130-target-transfer-20261128, PR #127; conditional proof and arithmetic check)
- [x] Measure S5 gate on a primitive four-column N19 subgroup target (Codex, 2026-11-28, tracking PR #125, completion PR #126)
- [x] Audit S5 infinity branch and useful relation rank on frozen N19 base (Codex, 2026-11-28, tracking PR #123, completion PR #124)
- [x] Screen exact quadratic LRF root-coordinate lift against native relation query (Codex, 2026-11-28, PR #121)
- [x] Measure incremental S5 gate enumeration on the frozen N19 targets (Codex, 2026-11-28, tracking PR #119, completion PR #120)
- [x] Test compact one-witness S5 gate circuit on the frozen N19 targets (Codex, 2026-11-28, PR #118)
- [x] Measure N19 four-summand one-witness cold cost against direct pair lookup (Codex, started 2026-11-28, branch research/s5-n19-cold-gate-20261128, tracking PR #116, completion PR #117)
- [x] Derive exact ECC2K-130 weight-two Hamming relation-probability gate (Codex, started 2026-11-28, branch research/hamming-w2-n131-probability-gate-20261128, PR #115)
- [x] Screen linearized binary Edwards invariant query and total cost (Codex, started 2026-11-28, branch research/binary-edwards-linearized-query-20261128, PR #114)
- [x] Measure matched S3 SAT solver work for tau-Horner versus symmetry-broken ordinary relations (Codex, started 2026-11-28, branch research/tau-horner-s3-cost-20261128, PR #113)
- [x] Price complete tau-Horner versus symmetry-broken ordinary scans per distinct verified row (Codex, started 2026-11-28, branch research/tau-horner-scan-cost-20261128, PR #112)
- [x] Count exact subgroup-target tau-Horner and ordinary relation rows on the four frozen Koblitz bases (Codex, started 2026-11-28, branch research/tau-horner-exact-yield-20261128, tracking PR #110, completion PR #111)
- [x] Check whether the frozen tau-Horner Koblitz factor bases satisfy the Frobenius-stability hypothesis (Codex, started 2026-11-28, branch research/tau-horner-frozen-base-20261128, PR #109)
- [x] Prove tau-Horner relation equivalence on Frobenius-stable factor bases and state its solver-cost gate (Codex, started 2026-11-28, branch research/tau-horner-equivalence-20261128, PR #108)
- [x] Verify the four-summand complete-output cost gate on frozen binary factor bases (Codex, started 2026-11-28, branch research/m4-output-gate-20261128, tracking PR #105, completion PR #106)
- [x] Compute exact subgroup-target triple means for the frozen LRF cost cells (Codex, started 2026-11-28, branch research/exact-subgroup-yield-20261128, PR #104)
- [x] Prove an exact randomized-target yield bound for full-scan three-summand relation collection (Codex, started 2026-11-28, branch research/exact-randomized-yield-bound-20261128, PR #103)
- [x] Screen O-aware S5 norm relation circuit for soundness and cost (Codex, started 2026-11-28, branch research/norm-s5-screen-continuation-20261128, PR #93, #95, #97, #98, #99 and #100 merged during the screen; completion PR #101)
- [x] Correct direct eliminant's target-specific control status in the crossed S3 report (Codex, started 2026-11-28, branch codex/direct-eliminant-control-20261128, PR #92)
- [x] Compare crossed S3 solver cost on matched binary four-summand relations (Codex, started 2026-11-28, branch research/crossed-s3-cost-20261128, PR #89, #90 and #91 merged before completion; cold-cost completion PR #102)
- [x] Check binary-field O-aware crossed S3 witnesses against direct four-point addition (Codex, started 2026-11-28, branch research/binary-crossed-s3-20261128, PR #88)
- [x] Check an O-aware crossed S3 summation network against direct four-point relations and record its solver-cost test (Codex, started 2026-11-28, branch research/crossed-s3-witness-20261128, PR #87)
- [x] Repair the merged active index and calibrate the quadratic LRF status (Codex, started 2026-11-27, branch codex/repair-active-lrf-20261127, PR #86)
- [x] Reconcile the LRF good-set inference and screen a quadratic root lift on frozen high-delta systems (Codex, started 2026-11-27, branch research/lrf-quadratic-lift-gate-20261127, PR #85)
- [x] Test all geometric affine complements in the ECC2K-130 degree-131 cover route (Codex, started 2026-11-27, branch research/ecc2k130-affine-full-gate-20261127, PR #84)
- [x] Test the rational-fiber count for geometric dihedral covers of ECC2K-130 (Codex, started 2026-11-27, branch research/ecc2k130-dihedral-fiber-count-20261127, PR #82 and PR #83)
- [x] Test tame ramification in the degree-131 dihedral cover route for ECC2K-130 (Codex, started 2026-11-27, branch research/ecc2k130-affine-ramification-20261127, PR #81)
- [x] Test the genus-three quotient gate for degree-131 affine covers of ECC2K-130 (Codex, started 2026-11-27, branch research/ecc2k130-agl2-gate-20261127, PR #79 and PR #80)
- [x] Restore the merged S3 scaling panel's task record (Codex, started 2026-11-27, branch codex/restore-s3-panel-tracking-20261127, PR #78)
- [x] Freeze online quadratic S3 scaling panel at degrees 16, 20, and 24 (Codex, started 2026-11-27, branch research/subfield-s3-scaling-20261127, PR #77)
- [x] Measure exact subfield pair support and matched base cost on a non-descending binary curve (Codex, started 2026-11-27, branch research/subfield-pair-support-20261127, PR #76)
- [x] State the composite-degree subfield escape and its complete-cost gate (Codex, started 2026-11-27, branch research/excess-composite-gate-20261127, PR #75)
- [ ] ECC2K-130 open leads, parallel workflow round: Jacobian obstructions + heuristic count in the ppav locus; isogeny-evaluation barrier (kernel-field lower bound); red-team of lead 1 Theorem A; ell=29/37 prediction; cover-of-E review; extension-field automorphisms and A-as-factor routes; loose ends (p2 primality certificate, Lean, Pic(O)) (Claude, started 2026-11-27, branch claude/index-calculus-root-finding-e95kd6, PR #72)
- [x] ECC2K-130 isogeny gap, lead 1 (RESULT: no ppav in the class contains zeta; A itself is not principally polarizable; ppavs exist, all non-maximal at v0 | p2): does any A' isogenous to A with zeta_131 not in End(A') carry a principal polarization? (Deligne modules / Howe; full decision at ell=11,19 as controls) (Claude, started 2026-11-27, branch claude/index-calculus-root-finding-e95kd6, PR #72)
- [x] ECC2K-130 isogeny gap, lead 2 (PROVED: index |U_ell|^(ell-2), quotient (Z/|U_ell|)^(ell-2); verified ell<=113): prove [O_K : Z[pi,pi-bar]] = |U_ell|^(ell-2) and zeta in Z[pi,pi-bar] iff U_ell = +-1; verify at all primes ell <= 60 (Claude, started 2026-11-27, branch claude/index-calculus-root-finding-e95kd6, PR #72)
- [x] ECC2K-130 isogeny gap, lead 3 (RESULT: minimal degree 263 proved; End = Gorenstein order index p, Aut = +-1; with lead 1, every ppav candidate sits behind a p2-isogeny whose kernel is defined over F_2^((p2-1)/12)): construct the Deligne module of a model A' without zeta_131 explicitly (minimal-degree isogeny A -> A', its kernel, Aut(A')) (Claude, started 2026-11-27, branch claude/index-calculus-root-finding-e95kd6, PR #72)
- [x] ECC2K-130 isogeny residue: decide whether zeta_131 lies in Z[pi, pi-bar] (HNF over Z); if yes, every isogenous model carries the order-131 automorphism and the cover-trace evidence covers the whole isogeny class (Claude, started 2026-11-27, branch claude/index-calculus-root-finding-e95kd6, PR #72; result: NO -- index (263*146505763881528721)^129 = |U_131|^129, gap is real)
- [x] Prove the linearization-excess ceiling on frozen prime-degree LRF factor bases (Codex, started 2026-11-25, branch research/excess-ceiling-20261125, PR #71)
- [x] Measure quadratic root-lift solver cost on frozen LRF cells (Codex, started 2026-11-25, branch research/quad-root-cost-20261125, PR #69)
- [ ] Test exact subspace-remainder solving against native LRF on matched binary relation systems (Codex, started 2026-11-25, branch research/remainder-cost-20261125, PR #64)
- [x] Screen next summation-polynomial relation finder for a sound construction and matched full-cost advantage (Codex, started 2026-11-25, branch research/next-summation-20261125, PR #63)
- [x] Find the matched torsion-symmetrized relation-finding crossover or rule it out in the frozen tested range (Codex, started 2026-11-25, branch research/torsion-crossover-20261125, PR #61)
- [x] Matched torsion-symmetrized summation polynomial screen on frozen public fixtures (Codex, started 2026-11-25, branch research/torsion-symm-screen-20261125, PR #60)
- [x] ECC2K-130 window question, part 3: rigorously exclude the cyclic/abelian-cover construction for A via the sqrt(-7) vs Q(zeta_131) field obstruction (cover order must be divisible by 917, genus >=458 >> window); general Jacobian case stays open (Claude, started 2026-11-24, branch claude/index-calculus-root-finding-e95kd6)
- [x] ECC2K-130 window question, part 2: test the Weil factor A against the computable Jacobian necessary conditions (virtual point counts and Howe-Lauter closed-place counts from P_A); PARI/GP now available in-container (Claude, started 2026-11-24, branch claude/index-calculus-root-finding-e95kd6, PR #53)
- [x] Paper: add the owner-approved all-m growth clause to the abstract, resync eprint-abstract.txt and the abstract claims, rebuild the PDF for upload (Claude, started 2026-11-24, branch claude/kind-volta-2ddkid, PR #58)
- [x] ECC2K-130 window question: compute the exact Frobenius char polynomial of the 130-dim Weil-restriction factor A, test whether it splits, and establish its CM field / p-rank / simplicity directly (not by citation), as the first rigorous step toward the is-A-a-Jacobian question (Claude, started 2026-11-23, branch claude/index-calculus-root-finding-e95kd6, PR #51)
- [x] Paper round (LFD/FFD manuscript): growth for every number of summands through a two-summand slice (Corollary cor:growthm), independent checks, GrowthSlice.lean, cost-model null; PR #49 merged the experiments only, the manuscript, Lean and CI parts follow in the next PR (Claude, started 2026-11-23, branch claude/kind-volta-2ddkid, PR #49)
- [x] Survey transfer/cover routes (GHS Weil descent, covers, Jacobian transfers) that could change the group for ECC2K-130 (prime n=131) and pick one measurable next step, after PR #44 ruled out every LRF-internal lever (Claude, started 2026-11-23, branch claude/index-calculus-root-finding-e95kd6, PR #47)
- [x] Prepare the LFD paper for ePrint up to the submit button: author block, PDF build and checks, form-ready abstract, field-by-field EPRINT.md, proof-status consistency, and a draft outside-review request (Claude, started 2026-11-22, branch claude/eprint-prep-20261122, PR #46)
- [ ] LFD-HIGHER-SUMMAND-GROWTH: universal coefficient descent (GPT-6.2, started 2026-12-02, branch research/higher-summand-universal-descent-receipt-20261202; PR #361; successor to externally merged tracking-only #360; canonical N10 17/17 clean and exit 0 in source-bound CI 47042587601; written universal descent via MvPolynomial and splitting field published 1bcb1bb28a830ce32899a06ebd79ab2aceba8df6; independent review and formal generic descent pending; bounded writer released; full theorem open)
- [ ] Relation yield per linear system for LRF: baseline, factor-base / summand-count variants and a Frobenius-orbit (Koblitz) variant at prime n, each measured against the baseline on the same instances (Claude, started 2026-11-21, branch claude/index-calculus-root-finding-e95kd6, PR #44)
  - [x] 1. Baseline funnel + cost model (m=3/m=4, monomial V), 5 seeds, LRF cross-checked vs enumeration (0 mismatches)
  - [x] 2. Determinacy model delta=k+dimV2-n; optimal operating point is a square system (delta in {0,1}), m=3
  - [x] 3. m=4 strictly worse than m=3; found_per_cand intrinsic to (delta,n), independent of LRF-feasible basis (no exponent lever)
  - [x] 4. Koblitz NO-GO at prime n (measured): realizable orbit reduction -> 1 (monomial) vs dim V2 -> n (Frobenius-span); the dim-V2/Frobenius tension is the mechanism
  - [x] 5. Report, graph (yield_report.svg/png) and PDF (report.pdf); verdict: neither lever improves the n=131 relation stage (already at delta=0 optimum)
- [ ] ECDLP claim evidence: end-to-end yield/LA vs rho (ic-endtoend), fully charged cost model to 2^256 (ic-costmodel), m>=3 depth growth (msum-growth, m=3 k=7 pod D=8 running), validated all-m carry bound LFD >= m min(k,m-1)+1 with Lean core (Claude, started 2026-11-20, branch claude/lfd-ffd-paper-eprint-status-qq8fit, PR #41)
- [x] Paper: style pass on curve-lfd-bounds.tex (remove agent-output patterns, move run logistics to the appendix, cut repetition, narrative arc, "What the results mean" section; no mathematical, numeric or evidence-status change), with a style audit and invariant check (Claude, started 2026-11-20, branch claude/lfd-ffd-paper-eprint-status-qq8fit, PR #40)
- [x] Paper: replace the abstract with the owner-approved text, resync the ePrint abstract and sheet, list the kernel-checked bounds in proof-status.json, rebuild with Tectonic (Claude, started 2026-11-20, branch claude/lfd-ffd-paper-eprint-status-qq8fit, PR #39)
- [x] Improve the LFD manuscript for clarity and readability: expanded background on the FFD/LFD/solving-degree problem, three new conceptual figures (index calculus at a glance; the three degrees at a glance; the degree-fall timeline), an intuitive §2.1 opening and a decompressed introduction; extended 2026-11-20 at the owner's request: abstract rewritten for readability (LFD gloss and the first-fall-degree contrast, both already proved in the paper) with the submission sheet and abstract file resynced, roadmaps for Sections 4-6 and the depth-11-to-16 evidence, and sentence-level splits in the limitations, future directions and conclusion; no bound, label or citation change; build gate and 439 publication checks pass (Claude, started 2026-11-19, branch claude/lfd-paper-clarity-visuals, PR #38)
- [x] Consolidate the second-engine paper material from crypto PR #4735 here: run records, lift crate, standalone engine extract gated locally, paper cites lfd paths (Claude, started 2026-11-19, branch claude/lfd-ffd-paper-eprint-status-qq8fit, PR #37)
- [x] Merge the open PRs (#33, #35), fold the E6 proper-ideal theorem into the manuscript, rebuild and reverify the submission artifacts (opencode, started 2026-11-19, branch paper/finalize-submission-20261119, PR #36)
- [x] Paper: second engine at depth 14 on both unit instances (closures + lifts), V_6 at depth 15 and 16 against the frozen recursion (Claude, started 2026-11-19, branch claude/lfd-ffd-paper-eprint-status-qq8fit, PR #34)

- [ ] Complete depth-14 input certificate, split degree-8 computation and depth-18 breakpoint, local-only (Codex, started 2026-11-18, branch research/lfd-completion-20261118, PR #35; merged as a record 2026-11-19, the three obligations remain open, see Blocked/questions)
- [x] Prove E6 proper-ideal growth via polynomial first-derivative invariant (Codex, started 2026-11-18, branch formal/e6-proper-ideal-growth-20261118, PR #33)
- [x] Reconcile and merge the open submission PRs (#27, #28, #30, #31); rebuild and verify the manuscript (opencode, started 2026-11-18, branch paper/finalize-submission-20261118, PR #32)
- [x] Paper update: second-engine depth-14 closures, depth-15/16 values, k>=17 out-of-reach statement, cross-engine evidence (claude, started 2026-11-18, branch claude/lfd-ffd-paper-eprint-status-qq8fit, PR #30)
- [x] GPU path for split-presentation closures with m >= 4 summands: dense device engine built and gated on CPU; verdict: it does not beat the sparse CPU engine; no GPU run made (claude, started 2026-11-17, branch claude/lfd-ffd-paper-eprint-status-qq8fit, PR #30)
- [x] Execute five LFD follow-ups: derivation certificates, lift review, split closure, exceptional primes, depth-18 test (Codex, started 2026-11-17, branch research/lfd-followups-20261117, PR #31; local-only results merged, remaining obligations stay in the PR)

- [x] Finalize and locally validate both depth-14 replications and submission provenance; final CI and merge tracked in PR #24 (Codex, started 2026-11-16, branch paper/finalize-pr24-20261116, PR #24)
- [x] Build and benchmark a root-finding solver for index-calculus summation systems to replace F4/F5 (resultant/GCD elimination vs Groebner baseline, measured) (Claude, started 2026-11-17, branch claude/index-calculus-root-finding-e95kd6, PR #28)
- [x] Multi-word root-finding kernel in Rust (no Python in the execution path) and a measurement at n = 131 on the ECC2K-130 curve (Claude, started 2026-11-17, branch claude/index-calculus-root-finding-e95kd6, PR #28)
- [x] Update the LFD paper: independent review and fixes of the 16 Nov sections (rational prime-field growth, solving degree, function field and pole orders), a root-finding remark, and refreshed status/provenance (Claude, started 2026-11-18, branch claude/index-calculus-root-finding-e95kd6, PR #28)
- [x] Standardize the repository CI check contract (Codex, started 2026-11-17, branch codex/standard-ci-check, PR #29)

- [x] Manuscript cleanup before ePrint: full growth proof in an appendix, shorter abstract, AI-assistance disclosure, no revision-history wording (Claude, started 2026-11-17, branch claude/ecstatic-dirac-7f5qyt, PR #27)
- [x] Verify the theorem, definition, table and section numbers cited in the LFD paper against the primary sources, and fix any that are wrong (Claude, started 2026-11-20, branch claude/index-calculus-root-finding-e95kd6, PR #42)

<!-- One line per task, added as the task's first step with its draft PR:
- [ ] <task> (<runtime>, started YYYY-MM-DD, branch <branch>, PR #<n>) -->

## Blocked / questions for the owner

- LFD-ECC2K130-SHORT-TRANSFER #375: prior #367 qualification 18/18; generated-span numerical calculation pending applicable admission and independent review; saturation certificate is a written follow-up conditional on that result, not a numerical index; degree-58 full-lattice witness open.
- LFD-ECC2K130-NONGALOIS-COVER #371: eleven source-bound hosted Rust tests passed; actual-carry integration before cyclic_project returns, complete meter and independent review pending; #366 ready-for-review dependency; no frozen execution or standing upgrade.

- LFD-HIGHER-SUMMAND-GROWTH #234: pinned CI 46817103486 rejected two negative guards; exact rewrite repair published; new Lean qualification and independent review pending. No theorem promotion.

- LFD-HIGHER-SUMMAND-GROWTH, PR #171: recovered proof candidates and original manifests in `experiments/higher-summand-growth-20261201`; pinned Lean 4.19.0 and independent review still needed. #163 merged tracking only. Scientific completion remains open.

- PR #133 (after controls PR #131): cyclotomic-unit preconditioning found an exact target-preserving O_K vector of degree 1163; the original-basis reductions were censored. The degree-58 full-lattice bound, genus-130 Jacobian construction, evaluatable map, relation yield, and whole-method cost remain open. These are research gates, not owner decisions.

- PR #46: before submitting to ePrint, decide whether to port the sharper growth constants proved in Lean in ml-cryptanalysis PR #356 (LFD >= floor((k+1)/14)+1 from k = 27) into this paper, or leave them for a revision.

- PR #27: the author must confirm the wording of the "Use of AI tools" paragraph (it names Claude and Codex) before submission.
- PR #31 / PR #35: full depth-14 certificate, split D8, and depth-18 breakpoint remain open; local probes finished with explicit caps (RAM/scratch limits). PR #35 was merged on 2026-11-19 as a record of the capped searches; the merge does not claim any of the three obligations complete.
- PR #44 (relation yield for LRF): measured result is a cost model + optimal operating point
  (square system, m=3) + two mechanistic NO-GOs (m=4 worse; Frobenius unusable at prime n due to
  the dim-V2 vs Frobenius-structure tension). Neither pinned lever improves the n=131 relation
  stage. The good-candidate indicator has near-maximal projected ANF degree and low density on the
  measured high-delta cells, but this does not prove that kernel scanning is necessary. The exact
  quadratic root-coordinate lift in PR #85 preserves the relation set; its Sage/Singular solver lost
  to native LRF on the frozen n=23 residual-query pilot, with two positive cases censored at 30 seconds.
  Input degree, solver degree, relation yield, and complete ECDLP cost remain separate. The
  measured/analytic baseline cost-per-relation exponent is about 2^(n/3), not 2^(0.7 n).
- ECC2K-130 window question (PR #51, merged): exact invariants of the Weil factor A are done and
  verified (A simple+ordinary, #A(F2)=the ECDLP prime, CM field Q(zeta_131,sqrt-7) deg 260; see
  docs/ecc2k130-weil-factor-A.md). The easy splits are ruled out. Whether A is a Jacobian is UNRESOLVED;
  the next step is a CM-type / Jacobi-sum match against degree-131 cyclic covers, which needs Sage or Pari
  (not in this container). Owner to decide whether to stand up that environment and continue.
