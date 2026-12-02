# LFD-ECC2K130-JACOBIAN — exact F8 coefficient descent execution receipt
2026-12-02 UTC. Dimension-two frozen control only; general genus-130 Jacobian existence open.

## Recovered execution and validation
Original job 143358224170 cancelled before step 16, as recorded in #267; retain as censored, not a scientific failure. Retry [job 143394081210](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/46851776030/job/143394081210), step 16, completed success. Pinned rustc 1.85.1 (4eb161250 2025-03-15); rustc +1.85.1 --edition=2021 -C opt-level=2 -C overflow-checks=yes -D warnings; timeout 120s; f8_exit=0 and exact PASS marker. Python self-tests job success; Lean job 143394085108 cancelled at build step 5; aggregate check job 143398973715 failure. Do not report overall CI green. No fresh scientific compute, no timing claim, no additional rerun. No randomization.

All immutable inputs retrieved at main a310d5a251f17c1d032b161e92f25c247f3af49f. Git blob SHA and independently recomputed UTF-8 SHA256 (exact match to runner):
- docs/session-logs/2026-12-02-jacobian-f8-exhaustive.rs; blob 33ff2d133076f534e9058e59385e2011ffd877b4; SHA256 02a309733821975cec9e7ec8ad4bfb36a1b8011d215f0a8e55ed38916ada3ac4
- docs/session-logs/2026-12-02-jacobian-twist-execution-receipt.md; blob b1dc1bf6d38f9636f3965b907a1a87302d5fd88d; SHA256 648285ce230308daf9312b98ab67eca195611826f37cfeee60dd4c5546e621d1
- docs/session-logs/2026-12-02-jacobian-f8-descent.md; blob dc82aeb527b215537fe27accd6f820076250531d; SHA256 76c7b8e3a95a3ff40f4cd718f9b59960fa4f554e46e874f9ae4710b4f72d5186
Reconstructed 15 stdout lines, removing only runner timestamp prefixes, with trailing newline. Independently recomputed SHA256 a21a8069fbbb1a03f85fa621c43fb0004fca41371508ea822956832b07bd6471, exact match to runner. Hash implementation checked against SHA256("abc") standard vector; this is integrity checking, not independent mathematical review.

## Results and scope
Both orientations passed all 32,768 candidates each (65,536 total); 32 fixed vectors each, determinant one, ambient rank five, pivot columns 0,2,3,4,5 (zero based), exactly two common fixed vectors with packed IDs 0 and 513. Source assertions cover all 64 field products against separate reduction, seven inverses, normal-basis orbit, M^3=I, ambient injectivity, equality of predicted and enumerated sets, ambient Frobenius covariance, and both matched inverse-orientation controls. Full ambient coefficients below. This verifies the finite coefficient representation, not an independent geometric identification or fiber action. In particular the same rank and cardinality for both orientations cannot select the geometric convention. The #267 projective descent proof is conditional on the archived section identification and pullback convention; this run does not promote it to an unconditional geometric result. No target genus-130 inference.

## Complete stdout (exact bytes inside fence)
```text
ambient_pivots=[0, 2, 3, 4, 5]
matrix=[[6, 3, 7, 7, 7], [3, 5, 3, 3, 3], [0, 0, 6, 0, 3], [0, 0, 4, 1, 7], [0, 0, 3, 0, 5]] determinant=1 fixed_count=32 ambient_rank=5
ambient_column_0=[5, 5, 5, 6, 0, 6, 3, 5, 0, 3, 3, 6, 6, 3, 6, 3, 3, 6, 6, 5, 0, 6, 0, 0, 0, 0, 0, 0, 0, 0, 6, 0, 3, 3, 6, 6, 3, 0, 0, 0, 0, 0, 0, 0, 0]
ambient_column_1=[6, 6, 6, 3, 0, 3, 5, 6, 0, 5, 5, 3, 3, 5, 3, 5, 5, 3, 3, 6, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 5, 5, 3, 3, 5, 0, 0, 0, 0, 0, 0, 0, 0]
ambient_column_2=[3, 3, 7, 2, 1, 1, 6, 4, 7, 6, 1, 2, 5, 2, 4, 4, 7, 4, 3, 7, 5, 7, 1, 3, 6, 6, 5, 0, 6, 3, 7, 2, 0, 4, 4, 5, 2, 5, 0, 3, 3, 6, 6, 3, 6]
ambient_column_3=[5, 5, 4, 7, 1, 7, 3, 4, 1, 3, 2, 7, 6, 2, 7, 2, 2, 7, 6, 4, 0, 7, 1, 0, 0, 0, 0, 0, 0, 0, 7, 1, 3, 2, 7, 6, 2, 0, 0, 0, 0, 0, 0, 0, 0]
ambient_column_4=[6, 6, 1, 1, 1, 4, 5, 4, 2, 5, 7, 1, 3, 2, 2, 1, 4, 2, 0, 1, 6, 7, 1, 5, 3, 3, 6, 0, 3, 5, 7, 4, 6, 1, 2, 3, 2, 6, 0, 5, 5, 3, 3, 5, 3]
matrix=[[5, 3, 4, 4, 4], [3, 6, 3, 3, 3], [0, 0, 5, 0, 3], [0, 0, 7, 1, 4], [0, 0, 3, 0, 6]] determinant=1 fixed_count=32 ambient_rank=5
ambient_column_0=[6, 6, 6, 5, 0, 5, 3, 6, 0, 3, 3, 5, 5, 3, 5, 3, 3, 5, 5, 6, 0, 5, 0, 0, 0, 0, 0, 0, 0, 0, 5, 0, 3, 3, 5, 5, 3, 0, 0, 0, 0, 0, 0, 0, 0]
ambient_column_1=[5, 5, 5, 3, 0, 3, 6, 5, 0, 6, 6, 3, 3, 6, 3, 6, 6, 3, 3, 5, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 6, 6, 3, 3, 6, 0, 0, 0, 0, 0, 0, 0, 0]
ambient_column_2=[3, 3, 4, 2, 1, 1, 5, 7, 4, 5, 1, 2, 6, 2, 7, 7, 4, 7, 3, 4, 6, 4, 1, 3, 5, 5, 6, 0, 5, 3, 4, 2, 0, 7, 7, 6, 2, 6, 0, 3, 3, 5, 5, 3, 5]
ambient_column_3=[6, 6, 7, 4, 1, 4, 3, 7, 1, 3, 2, 4, 5, 2, 4, 2, 2, 4, 5, 7, 0, 4, 1, 0, 0, 0, 0, 0, 0, 0, 4, 1, 3, 2, 4, 5, 2, 0, 0, 0, 0, 0, 0, 0, 0]
ambient_column_4=[5, 5, 1, 1, 1, 7, 6, 7, 2, 6, 4, 1, 3, 2, 2, 1, 7, 2, 0, 1, 5, 4, 1, 6, 3, 3, 5, 0, 3, 6, 4, 7, 5, 1, 2, 3, 2, 5, 0, 6, 6, 3, 3, 6, 3]
enumerated_per_orientation=32768 common=[0, 513] inverse_controls=2
PASS: frozen F8 coefficient descent (not a geometric or Jacobian verdict)
```

## Run report and custody
Default main a310d5a251f17c1d032b161e92f25c247f3af49f; AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; canonical Weil-factor file and ACTIVE read; scoped docs/AGENTS and docs/session-logs/AGENTS returned 404. #165/#168/#173/#258/#267 merged; #267 PR body and report explicitly release writer; no exact-lead open draft before creation. Dedicated #270 tracking commit 91fa6d3aa6921a5d0eeb7a8774b1382a0c353c13; connector isolated branch, no local checkout. Workspace AGENTS 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0; docs/results/AGENTS 404; #265 head 0060d0e10a450c5514f5e6d49f8b75c31128e750; knowledge ACTIVE 2469b9719705453bce0166975726a6915b80882b; KB sources c35589d6b4295774af0b2ff3b7eae32c135da9c1; exact lead GitHub search found existing lfd reports, broad atlas search did not identify an additional applicable certificate; dedicated KB/atlas tools unavailable. No novelty claim. Model GPT-6.2; exact build, effort and cap unknown, no delegation/effort controls exposed, peak 1 coordinator, zero children; run hash rh1-ff81d94ea8f923bf carried with unchanged unknown fields, provider session ID unavailable. No independent review, paid compute, benchmark or new Rust computation. No merge requested.

## Open threads / workspace handoff
Measured-unverified frozen dimension-two coefficient descent passes. Update existing workspace #265 result open-thread pointer with immutable receipt and keep prior standing; no claim of independent review. Next exact step: independently derive the pullback/point Galois action from the archived ordered Weil embeddings and common-cover maps; verify global-section identification, then choose an intrinsic divisor evaluation with positive and negative controls. Do not rerun passed coefficient gate without changed evidence. General genus-130 Jacobian question remains open; all earlier scoped exclusions/retractions unchanged. Bounded writer released after remote evidence verification, task unticked.
