# Mixed quartic V2 execution receipt

2026-12-15 UTC, LFD-ECC2K130-JACOBIAN only. [V1 failure and V2 protocol](2026-12-15-jacobian-mixed-quartic-capacity-replay.md) commit 6c6de5c8886ed4c7c5fa6bcc9b27a5df4a0d566d preserved. V2 source blob 3eb3fe56ea7b2e1322607c89840b0674d36a0a17, included unchanged V3 blob 5f95c3d0af27691b5701492fb5a14dcf315ca64c; [run 49508877954](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49508877954) job 152418089171, source-bound workflow head 888b09b5e4c460ddde49011ee3e4bc27f0c2fcc7. Job and scientific step successful; both blob gates, pinned Rust 1.85.1 build and post-run source checks passed. Three tests passed, none failed, 7.07s hosted uncontrolled runtime, not a performance benchmark.

| P | Marked tables | Low | Cubic pair | Joint cubic-quartic |
|---|---:|---:|---:|---:|
| 0x80219 | 4718592 | 52992 | 13504 | 2592 |
| 0x8003f | 4718592 | 66304 | 16864 | 2336 |
| Total | 9437184 | 119296 | 30368 | 4928 |

Actual low-conditioned joint survival 4.130901% over these two fixed degree-19 boxes, not a target-degree probability or proof of the target bound. All per-column direct versus affine counts, determinant, local capacities and joint min bounds passed. Actual group category coverage (order ZZZ, ZZC, ZZN, ZCC, ZCN, ZNN, CCC, CCN, CNN, NNN):
delta=0 [0,0,0,0,3840,960,0,1792,896,2048];
delta=1 [0,0,0,0,0,0,0,896,448,0].
4256 accepted and 6624 rejected actual groups. These counts are groups, not marked tables. Only five of ten categories realized in delta=0, two in delta=1. The degree cap of V precludes two quartic zeros; do not extrapolate missing categories to impossibility at degree 131.

Separate local/synthetic test: 2880 local capacity controls, all ten cap labels in both strata, 221184 synthetic common-lift boxes, 172152 accepted and 49032 rejected. Synthetic cases are not independent samples of global fixed-P columns. Included original V3 cubic test also passed (1022 low-degree irreducibility controls, four high-degree pairs, equal 3456, unequal 6080, deficient 1344, zero V 4032, repeated V 5632, groups 10880). The 9437184 population is revisited, not 18874368 distinct tables. Shared local root classifier remains a limitation; independent enumeration arms are not independent human review.

Artifact [16863072701](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49508877954/artifacts/16863072701) 2129 bytes, API and upload SHA256 agree 85bc1403ea854e79c84129f96619306485524baeb3decca862a02fd871ae251c; actual ZIP bytes and raw source/binary digests not independently recomputed here. V1 compile failure retained. No aggregate CI or independent scientific reviewer; no target tuple, full Weil match, new bound or standing upgrade. Next verify actual ZIP/source custody for both versions, then seek larger-degree discriminating controls covering missing quartic categories (or an exact correlated count instead of marginal caps), without changing frozen V3 inputs or dispatching target search. General genus-130 Jacobian realization remains open.
