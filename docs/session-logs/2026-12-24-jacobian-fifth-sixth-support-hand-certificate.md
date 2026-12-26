# LFD-ECC2K130-JACOBIAN — fifth and sixth frozen supports, written integrality certificates

2026-12-24 UTC. Two actual frozen normalized rows excluded by the prior integrality-only bound, without the stronger collision/valuation norm premise. Written finite arithmetic proof only, not a panel execution or independent review.

## Custody and scope

Live main b071f987cd338c90c9c701252dc6d975cdb9532a (PR base and default-branch search), AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; docs and session-logs scoped AGENTS 404. #165/#168/#173 merged, #700 open non-draft (held), #709 compatible draft fe10f0fd81fc270bec6f29a0656f80a288f113dc, ACTIVE-only claim 4fd32cff3bb7f54272203313d5c373cbc0702ccd. Workspace #876 draft 53690051d5b3147d585dc3702fa6a922109495f1. Dedicated research-KB/atlas exact search returned no hits; historical workspace lead-stack survey found (not authoritative current standing). Public search found adjacent lab material only. Local git ls-remote DNS failure; rustc/cargo/gh not on PATH. Connected lead-specific branch, no local worktree. V3 job 159407061196 queued, run 51576308242, zero artifacts; no new dispatch or frozen changes.

Frozen CSV docs/session-logs/2026-12-22-jacobian-normalized-e7-supports.csv blob 4ce349341310fc08bf00005c9bec0467d08f6307; lines 1–12 fetched at claim. Prior four support cuts and threshold in canonical checkpoint at fe10f0f. Original panel source blob d3a96d9501a912e03956893d4886054c53c12729 and gap overlay 07259038d81d3621d82a2d40f44cf173a47e7e71 read. Use inherited normalized-support custody and lift theorem; no independent normalization/lift review or fresh computational qualification.

## Written pair tables

For F=sum(X^r-X^-r) in Z[C_131], h=F^2 has h0=-14. For each unordered pair r<s add +2 at both signs of r+s, -2 at both signs of r-s; diagonal +1 at both signs of 2r. Representatives min(t,131-t) modulo 131. Seven distinct nonzero diagonal representatives and no opposite roots in both rows. M=[X^0]F^4=196+2 sum_{t=1}^{65} h_t^2.

Row 5: coefficients (3,33,117), R=(10,15,23,42,83,94,126).

|r|sum reps|difference reps|
|---|---|---|
|10|25,33,52,38,27,5|5,13,32,58,47,15|
|15|38,57,33,22,10|8,27,63,52,20|
|23|65,25,14,18|19,60,60,28|
|42|6,5,37|41,52,47|
|83|46,53|11,43|
|94|42|32|

Diagonals 20,30,46,47,35,57,10. Starting square total 175=7+42*4. Four repeated sums (25,33,38,5) and four repeated differences (32,47,52,60) add 32+32. Mixed intersections 5,27,52 subtract 16+8+16. Diagonal interactions at 20,46,47,57,10 add -4+4-8+4+4=0. Thus sum squares=199, M=594. Alternative reduction of same table: h=4,3,2,1,0,-1,-2,-3,-4 frequencies 3,3,9,2,33,1,11,1,2. Counts sum 65, weighted sum 7, weighted square sum 199.

Row 6: coefficients (4,24,101), R=(1,34,41,62,65,78,112).

|r|sum reps|difference reps|
|---|---|---|
|1|35,42,63,65,52,18|33,40,61,64,54,20|
|34|56,35,32,19,15|7,28,31,44,53|
|41|28,25,12,22|21,24,37,60|
|62|4,9,43|3,16,50|
|65|12,46|13,47|
|78|59|34|

Diagonals 2,63,49,7,1,25,38. Repeated sums 35,12 add 16; no repeated differences; mixed intersection 28 subtracts 8; diagonals 63,7,25 add 4-4+4=4. Sum squares=175+16-8+4=187, M=570. Alternative frequency reduction h=4,3,2,1,0,-1,-2 frequencies 2,2,14,4,23,1,19. Counts sum 65, weighted sum 7, weighted square sum 187.

## Exact norm contradiction

Under inherited integral positive Gram hypotheses T=393/2, L^2>=41203561/(2M), N<=((T^2-L^2)/4225)^65. If L>=T, positivity already fails. Otherwise B<1 whenever 4*41203561>2*M*137549. Left=164814244, right=163408212 at M=594 and 156805860 at M=570. Therefore 0<N<1, impossible for the nonzero integral absolute norm. No inherited ell*131^7 norm condition is needed. Boundary control M=602 gives right=165608996, so this sufficient test alone does not reject it. Both moments are 2 mod 8; h0+2 sum h_t=0; seven odd coefficients in each table. Dilation invariance follows from the cyclic group-ring permutation, covering 130 signed lifts per normalized row conditional on the existing lift certificate.

## Open threads / Run report

Six of 317 normalized supports (five integrality-only, one inherited-norm), 780 of 41,210 signed lifts, now have explicit written conditional cuts. No measured panel count, whole histogram or branch exclusion, or solver-certified change. 426/585 conditional branches, 159 unresolved, 94 relaxed histograms, zero solver-certified unchanged. Original frozen panel rows 5 and 6 must classify norm1, with overlays existing baseline (not incremental); row 5 is an exact admissible threshold boundary control. A differing result is a discrepancy to investigate. Same-coordinator hand table and frequency reductions, parity and exact rational cross-products only; no Rust execution or independent review. V3 queued, preserve frozen source and execution contract; next terminal V3 cross-check, then unchanged original 317-row panel and overlays under authorized Rust 1.85.1 / 512 MiB / 90s / one-thread limits. No additional dispatch. General realization, independent review, labeled-lift/ICU/exact-reader/root/VIPR gates, official index regeneration and aggregate CI open. GPT-6.2; served build, effort, provider session ID and concurrency cap unknown; peak one coordinator, zero delegates/new jobs; run hash not recomputed. Draft, release bounded writer, no merge.
