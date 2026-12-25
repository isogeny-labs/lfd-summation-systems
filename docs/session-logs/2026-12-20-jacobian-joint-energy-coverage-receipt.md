# LFD-ECC2K130-JACOBIAN — executed joint energy coverage receipt

2026-12-20 UTC. Conditional original-E minimum relaxation only. **Negative branch-level result:** 159 previously unresolved branches checked, all remain unresolved. 426/585 conditional cuts, 159 unresolved, zero solver-certified. This closes the bounded joint-energy sweep, not the mathematical lead. No repeat of the identical sweep.

## Source and execution binding

[Proof and specification](2026-12-20-jacobian-joint-energy-coverage.md), blob 53d281133bb8c74d96f46f19a7ecba53ea97fa3b. Source [Rust](2026-12-20-jacobian-joint-energy-coverage.rs) 9f69ecc1559d4d167b7fd10017fe1504e23db2cf, workflow .github/workflows/jacobian-joint-energy-coverage-receipt.yml blob 02c233c5bfd18508beb6cccae9ac3341a41df28b, both at #523 execution commit 5d052bc4546635e99f19b0e9f46a47882ec06461; frozen manifest 8cc993ce2c351463618fc3d8b29c4f59a0851bdd; previous Newton source 5e6a66972ce972d1a6e7d9202920cc6b6b8b25d8. [Run 50645132057](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50645132057), job 156273912779, source-bound push, terminal success, every listed step success. Rust 1.85.1 (4eb161250 2025-03-15), 2/2 new tests passed, 2 inherited tests filtered, 8.31s reported test time (not isolated benchmark). Source/manifest sha256sum checks passed, workflow Git blob assertions passed. 512 MiB and 90s compile/execute limits unchanged. No RNG or target dispatch. [Artifact 17374056223](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50645132057/artifacts/17374056223), 2907 bytes, digest d57795a855c2b698b3dc104dc693a92c0426e5f6603efb77f83946a9ade0dd29 agrees with upload log; ZIP contents not independently downloaded/inspected in this run.

## Outcomes and scope

| Quantity | Count |
|---|---:|
| Frozen manifest rows | 585 |
| Prior exclusions skipped | 426 |
| Remaining branches checked | 159 |
| Finite individual energy cases | 56800 |
| First rejection by joint occupancy/integral D gate | 23261 |
| First rejection by additional individual lambda variance | 0 |
| First rejection by new paired ratio/variance bound | 0 |
| First rejection by previous capped packing | 24 |
| Individual energy cases surviving all tested relaxations | 33515 |
| Cases covered by monotone tails (includes triggering case) | 40098 |
| Rows with lambda variance tail | 15 |
| Rows with previous uncapped packing tail | 79 |
| Rows exhausted finite range without tail | 65 |
| Entire finite parity/coordinate-box domain | 96898 |
| Additional conditional branches excluded | 0 |

First-rejection counts depend on test order and do NOT measure disjoint incremental gains over all prior relaxations. The 23261 occupancy rejections are not asserted to be previously surviving candidates. The new paired ratio bound was validly implemented but made zero first-rejections after the other gates; retain this negative result. The 33515 survivors are energy values in a coarse relaxation, not integral vectors or feasible roots. Row sum only modulo 8, not exact; actual ramified moments, collision, full positivity, ideal allocation and other inherited minimum cuts not evaluated. No new ppav or general Jacobian conclusion.

Same-coordinator structural audit of terminal logs: 159 unique rows matched the frozen manifest in order after excluding the 426 already-cut rows; no discrepancy in statuses, finite coverage counts or tail accounting. For each row starting e0=k+parity correction, cap=65 floor(4d/7)^2, number of possible e values = max(0,floor((cap-e0)/2)+1). With tail=0 the sum of five counters equals this domain; with tail=1 or 2 the remainder is positive and covered by the specified monotone relaxation. The sum of these remainders is 40098. This is a structural check of execution, not independent scientific reproduction or audit of every comparison. Target geometry, independent scientific review, aggregate CI, ICU/exact-reader/authenticated roots/VIPR remain pending.

## Complete row receipt

Columns: d k D_min occupancy_cut variance_cut pair_cut packing_cut survivors tail disposition. Tail 0 = no monotone cut; 1 = joint lambda variance at D_min; 2 = prior uncapped packing. No timeouts/censored rows in this job.

```text
3 1 1 0 0 0 0 26 1 unresolved
3 3 2 0 0 0 0 22 1 unresolved
3 5 2 0 0 0 5 12 2 unresolved
3 7 2 0 0 0 9 4 1 unresolved
4 1 1 77 0 0 0 53 0 unresolved
4 3 2 78 0 0 0 51 0 unresolved
4 5 2 78 0 0 0 50 0 unresolved
4 7 2 0 0 0 0 47 1 unresolved
4 9 2 0 0 0 0 40 2 unresolved
4 11 3 0 0 0 0 34 1 unresolved
4 13 3 0 0 0 0 27 1 unresolved
4 15 3 0 0 0 0 20 2 unresolved
4 17 4 0 0 0 0 14 1 unresolved
4 19 4 0 0 0 7 1 1 unresolved
5 1 1 37 0 0 0 93 0 unresolved
5 3 2 37 0 0 0 92 0 unresolved
5 5 2 37 0 0 0 91 0 unresolved
5 7 2 37 0 0 0 90 0 unresolved
5 9 2 37 0 0 0 89 0 unresolved
5 11 3 0 0 0 0 82 2 unresolved
5 13 3 0 0 0 0 73 1 unresolved
5 15 3 0 0 0 0 63 2 unresolved
5 17 4 0 0 0 0 53 2 unresolved
5 19 4 0 0 0 0 43 2 unresolved
5 21 5 0 0 0 0 33 2 unresolved
5 23 6 0 0 0 0 24 1 unresolved
5 25 6 0 0 0 0 14 2 unresolved
5 27 7 0 0 0 3 3 1 unresolved
6 1 1 141 0 0 0 151 0 unresolved
6 3 2 141 0 0 0 150 0 unresolved
6 5 2 141 0 0 0 149 0 unresolved
6 7 2 141 0 0 0 148 0 unresolved
6 9 2 141 0 0 0 147 0 unresolved
6 11 3 141 0 0 0 146 0 unresolved
6 13 3 0 0 0 0 136 2 unresolved
6 15 3 0 0 0 0 123 2 unresolved
6 17 4 0 0 0 0 110 2 unresolved
6 19 4 0 0 0 0 97 2 unresolved
6 21 5 0 0 0 0 83 2 unresolved
6 23 6 0 0 0 0 69 2 unresolved
6 25 6 0 0 0 0 55 2 unresolved
6 27 7 0 0 0 0 42 2 unresolved
6 29 9 0 0 0 0 29 1 unresolved
6 31 10 0 0 0 0 16 2 unresolved
6 33 11 0 0 0 0 5 1 unresolved
7 1 1 287 0 0 0 233 0 unresolved
7 3 2 288 0 0 0 231 0 unresolved
7 5 2 288 0 0 0 230 0 unresolved
7 7 2 288 0 0 0 229 0 unresolved
7 9 2 288 0 0 0 228 0 unresolved
7 11 3 288 0 0 0 227 0 unresolved
7 13 3 0 0 0 0 220 1 unresolved
7 15 3 0 0 0 0 204 2 unresolved
7 17 4 0 0 0 0 187 2 unresolved
7 19 4 0 0 0 0 170 2 unresolved
7 21 5 0 0 0 0 153 2 unresolved
7 23 6 0 0 0 0 135 2 unresolved
7 25 6 0 0 0 0 116 2 unresolved
7 27 7 0 0 0 0 98 2 unresolved
7 29 9 0 0 0 0 79 2 unresolved
7 31 10 0 0 0 0 61 2 unresolved
7 33 11 0 0 0 0 44 2 unresolved
7 35 13 0 0 0 0 27 2 unresolved
7 37 15 0 0 0 0 12 1 unresolved
8 1 1 268 0 0 0 252 0 unresolved
8 3 2 269 0 0 0 250 0 unresolved
8 5 2 269 0 0 0 249 0 unresolved
8 7 2 269 0 0 0 248 0 unresolved
8 9 2 269 0 0 0 247 0 unresolved
8 11 3 269 0 0 0 246 0 unresolved
8 13 3 269 0 0 0 245 0 unresolved
8 15 3 269 0 0 0 244 0 unresolved
8 17 4 269 0 0 0 243 0 unresolved
8 19 4 269 0 0 0 242 0 unresolved
8 21 5 0 0 0 0 240 2 unresolved
8 23 6 0 0 0 0 218 2 unresolved
8 25 6 0 0 0 0 195 2 unresolved
8 27 7 0 0 0 0 172 2 unresolved
8 29 9 0 0 0 0 148 2 unresolved
8 31 10 0 0 0 0 124 2 unresolved
8 33 11 0 0 0 0 101 2 unresolved
8 35 13 0 0 0 0 77 2 unresolved
8 37 15 0 0 0 0 55 2 unresolved
8 39 17 0 0 0 0 34 2 unresolved
8 41 20 0 0 0 0 14 2 unresolved
9 1 1 452 0 0 0 361 0 unresolved
9 3 2 452 0 0 0 360 0 unresolved
9 5 2 452 0 0 0 359 0 unresolved
9 7 2 452 0 0 0 358 0 unresolved
9 9 2 452 0 0 0 357 0 unresolved
9 11 3 452 0 0 0 356 0 unresolved
9 13 3 452 0 0 0 355 0 unresolved
9 15 3 452 0 0 0 354 0 unresolved
9 17 4 453 0 0 0 352 0 unresolved
9 19 4 453 0 0 0 351 0 unresolved
9 21 5 0 0 0 0 347 2 unresolved
9 23 6 0 0 0 0 321 2 unresolved
9 25 6 0 0 0 0 293 2 unresolved
9 27 7 0 0 0 0 265 2 unresolved
9 29 9 0 0 0 0 236 2 unresolved
9 31 10 0 0 0 0 207 2 unresolved
9 33 11 0 0 0 0 177 2 unresolved
9 35 13 0 0 0 0 147 2 unresolved
9 37 15 0 0 0 0 118 2 unresolved
9 39 17 0 0 0 0 89 2 unresolved
9 41 20 0 0 0 0 62 2 unresolved
9 43 23 0 0 0 0 36 2 unresolved
9 45 27 0 0 0 0 13 2 unresolved
10 1 1 335 0 0 0 477 0 unresolved
10 3 2 335 0 0 0 476 0 unresolved
10 5 2 335 0 0 0 475 0 unresolved
10 7 2 335 0 0 0 474 0 unresolved
10 9 2 335 0 0 0 473 0 unresolved
10 11 3 336 0 0 0 471 0 unresolved
10 13 3 336 0 0 0 470 0 unresolved
10 15 3 336 0 0 0 469 0 unresolved
10 17 4 337 0 0 0 467 0 unresolved
10 19 4 337 0 0 0 466 0 unresolved
10 21 5 337 0 0 0 465 0 unresolved
10 23 6 0 0 0 0 441 2 unresolved
10 25 6 0 0 0 0 410 2 unresolved
10 27 7 0 0 0 0 377 2 unresolved
10 29 9 0 0 0 0 343 2 unresolved
10 31 10 0 0 0 0 308 2 unresolved
10 33 11 0 0 0 0 272 2 unresolved
10 35 13 0 0 0 0 236 2 unresolved
10 37 15 0 0 0 0 199 2 unresolved
10 39 17 0 0 0 0 162 2 unresolved
10 41 20 0 0 0 0 127 2 unresolved
10 43 23 0 0 0 0 92 2 unresolved
10 45 27 0 0 0 0 60 2 unresolved
10 47 31 0 0 0 0 30 2 unresolved
10 49 36 0 0 0 0 5 2 unresolved
11 1 1 668 0 0 0 502 0 unresolved
11 3 2 669 0 0 0 500 0 unresolved
11 5 2 669 0 0 0 499 0 unresolved
11 7 2 669 0 0 0 498 0 unresolved
11 9 2 669 0 0 0 497 0 unresolved
11 11 3 669 0 0 0 496 0 unresolved
11 13 3 669 0 0 0 495 0 unresolved
11 15 3 669 0 0 0 494 0 unresolved
11 17 4 669 0 0 0 493 0 unresolved
11 19 4 669 0 0 0 492 0 unresolved
11 21 5 669 0 0 0 491 0 unresolved
11 23 6 669 0 0 0 490 0 unresolved
11 25 6 669 0 0 0 489 0 unresolved
11 27 7 669 0 0 0 488 0 unresolved
11 29 9 0 0 0 0 469 2 unresolved
11 31 10 0 0 0 0 428 2 unresolved
11 33 11 0 0 0 0 386 2 unresolved
11 35 13 0 0 0 0 344 2 unresolved
11 37 15 0 0 0 0 300 2 unresolved
11 39 17 0 0 0 0 256 2 unresolved
11 41 20 0 0 0 0 212 2 unresolved
11 43 23 0 0 0 0 168 2 unresolved
11 45 27 0 0 0 0 126 2 unresolved
11 47 31 0 0 0 0 87 2 unresolved
11 49 36 0 0 0 0 50 2 unresolved
11 51 42 0 0 0 0 18 2 unresolved
```

## Open threads / Run report

Next do not repeat this same energy-only sweep. Start with (d,k)=(3,7), which has only four surviving energy values; emit their exact E_B and real-energy intervals in a separate focused Rust trace, then test the original exact row sum and preceding even/odd ramified moment constraints jointly. Preserve all inconclusive cases. If this bounded target cannot discriminate, return to independent verification of inherited polarization/minimum premises or accepted geometric discriminator rather than escalating resources silently. No additional branch cuts; general realization open.

Model GPT-6.2, exact served build, effort, session ID and runtime concurrency cap unknown/unexposed; no override/delegation tool, peak one coordinator and one hosted job, zero delegated workers. Prior run-hash rh1-ff81d94ea8f923bf for unknown runtime fields, not a verified served-build identifier. Connected GitHub isolated draft branches, local Git DNS failure and absent local Rust. Both PRs stay drafts, no merge requested.