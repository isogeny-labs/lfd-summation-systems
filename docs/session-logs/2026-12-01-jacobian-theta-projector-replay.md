# LFD-ECC2K130-JACOBIAN — frozen split projector replay candidate
2026-12-01. Implementation only, **uncompiled and unexecuted**. No new computed matrix, rank or Jacobian verdict.

## What was done
Companion source 2026-12-01-jacobian-theta-projector-replay.rs (blob 38c2d06e047de14904818d33f51ac3171ffcc218, commit a101cfeec38f190ee8e619593208de971e8bc5b1) implements the missing split-projector gate on the frozen E, H, T, basis, normalized multipliers and F256 tower from #175/#185/#190/#196. Deterministic enumeration, fixed training and disjoint held-out rows, all nine factor matrix pairs and 81 group identities, Frobenius covariance, full 4x16 product-grid equality, binary projector, rank/idempotence, partial-average negative, unnormalized/unweighted translation negatives and coefficient mutation. Emits exact torsion, exclusions, training/held-out points and matrices in pinned byte order. No gates removed. A failed control must be retained and investigated.

## Source reconciliation and ownership
Default main at preflight 605b14e96aa1a184cb04b5b504e1c306f31e6b1d; AGENTS.md 16dce767a08cc83c1157f1f9f2465051ba118615; CLAUDE.md 1f4bf62001e214f4724c2d87df2058e98f4c2685; tools/goal_brief.py 3a3e94b050f1960a7ea721aea729f582f8885dfd. Scoped docs/AGENTS.md and docs/session-logs/AGENTS.md returned 404. Canonical blob acaeb99e68f2c4e87ebbbd6eecaba857206a4a72; explicit ppav 16616e3bf70a845d61181a3d767974508a556741. Latest #196 report 3ad266b67cad27f61e5b5bccffff5982ac2e5889 read from main. #165/#168/#173 merged tracking/recovery; #175 substantive custody; #185/#190/#196 merged written analyses. ACTIVE 1040a70f1890ff17be824f9787c4d8b8e8995026 recorded writer released. No open same-lead PR before tracking-first #199, externally merged before evidence push (head 20e47283ca79eb1478b122c73a8100c6688f9fc4, merge 27d9ffe6e4f1461728aed19c05069f942e750a59). Rechecked no open same-lead PR; #202 tracking at dbdfc65ac0fdf08f97405d0798a4242af55d444f, base 598d06a273267c9ae87a0f6ae5c156392ca4ebc1, same bounded writer. Root PR/ACTIVE ownership, no foreign Conductor gate. Connector branch isolated. Atomic tree route blocked by normalized fetch_commit response lacking tree SHA; contents API succeeded. Remote source path and blob verified at evidence commit.

Workspace AGENTS 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0 and results index 418a8fe17f13640d3d12c931894d37ce306b51b5 read; exact lead search in workspace/knowledge empty. Older carrier protocol a4e4ab0a41d4287a8c3be146b7c869d877065b44 concerns point-count controls, not this replay. crypto-autoresearcher tools/lead_atlas.py returned UnicodeDecodeError, exact carrier search empty, live KB query not exposed. No novelty claim. Central index not upgraded: instrument preparation rather than a landed scientific result.

## Exact factorized check
Let Q=I+C+C², W0=im Q; choose normalized nonzero e in im(I+A+A²), eta first row of inverse frame [e,Be,B²e]. Extend L to W by precomposing Q: L_amb(w)=sum B^j e tensor D^j Qw. R_amb=(eta tensor Q)(I+H+H²). The existing proof yields L_amb R_amb=Pi and R_amb L_amb=Q, not I_15. The latter restricts to identity on W0. Compare to separately assembled nine-term projector, preserving LR/RL gate. Rank Q=5 and rank of the one-generator average=15. Ambient-coordinate implementation, not compressed storage benchmark.

## Checks actually executed and errors
Local command -v rustc cargo git gh (git only); standard Rust locations absent. git ls-remote failed exit 128, Could not resolve host github.com; connector reads/branch writes used instead. Author source inspection: field tower b²=b+a, point addition, basis/denominator formula, matrix column orientation, row-reduction consistency, ambient factorization dimensions. No compiler, Rust test execution, matrix result, native scientific computation, timing or independent review. Deterministic, no seed or paid compute. Proposed pinned Rust toolchain 1.85.1 (availability not verified). Commands:
```sh
rustc +1.85.1 --version --verbose
rustc +1.85.1 --edition=2021 -C opt-level=2 docs/session-logs/2026-12-01-jacobian-theta-projector-replay.rs -o /tmp/jacobian-theta-replay
/tmp/jacobian-theta-replay > /tmp/jacobian-theta-replay.log 2>&1
sha256sum docs/session-logs/2026-12-01-jacobian-theta-projector-replay.rs /tmp/jacobian-theta-replay.log
```
Record exit status, failures and exact toolchain. No claim the code builds. Source inspection is not independent verification.

## Open threads
Compile and execute exact candidate; preserve all checks and failures, verify multiplier arithmetic independently. Only once certified, select binary invariant basis, recover actual twist matrix by #196 six-pair method and deterministic global identity check, check #190 conjugacy class and #185 semilinear descent. Later stages not implemented. No genus-130 extrapolation. General Jacobian realization open; preserve scoped obstructions, rarity heuristic and kernel-field retraction.
Run fields: GPT-6.2; exact effort/build and worker cap not exposed, no delegation interface found, peak one coordinator. Scientific standing implementation-unexecuted, independent review outstanding. Workspace handoff: LFD-ECC2K130-JACOBIAN, instrument companion source, verification pending, publication #202, central results index pending actual result. Bounded writer released after publication. Task unchecked; keep draft, no merge requested.
