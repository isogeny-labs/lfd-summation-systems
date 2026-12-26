# LFD-ECC2K130-JACOBIAN — seventh and eighth normalized support certificates

2026-12-25 UTC (Dec 24 Pacific). Written finite arithmetic extension, not panel execution or independent review.

## Custody
Main b071f987cd338c90c9c701252dc6d975cdb9532a; AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; docs and session-logs scoped AGENTS 404. #165/#168/#173 merged, #700 open non-draft held; compatible #709 open draft at b87fef7290e6016377e0be54e7f58c1e7e351bd4, ACTIVE-only claim 49f5c43c67701735a353e3d96a10f4e0afaf33e9. Workspace #876 draft 0ea8426c393c5492ee50c6a2d65c7357abb665f6. Dedicated knowledge/research-kb exact lead search empty; organization search found canonical lfd logs and unrelated atlas hits, not an authoritative dedicated atlas record. Public search returned adjacent lab material. git ls-remote exited 128 (Could not resolve host: github.com); rustc/cargo/gh absent on PATH. Connected lead-specific branch; no local worktree. V3 job 159407061196 queued, run 51576308242, zero artifacts; no duplicate dispatch.

Frozen CSV docs/session-logs/2026-12-22-jacobian-normalized-e7-supports.csv blob 4ce349341310fc08bf00005c9bec0467d08f6307, first 15 rows retrieved. Previous certificate blob 80784e5bf9e15e9cfccc784563bdcee4d920a482. Use inherited support custody/lift and Gram hypotheses; do not claim independent validation of them.

## Written pair tables

For F=sum(X^r-X^-r) in Z[C_131], h=F^2 has h0=-14. Each unordered pair adds +2 at both signs of r+s and -2 at both signs of r-s. Each diagonal adds +1 at both signs of 2r. All entries below are representatives min(t,131-t) modulo 131. Both supports have seven distinct nonzero diagonals and no opposite pairs. M=[X^0]F^4=196+2 sum_{t=1}^{65} h_t^2.

Row 7: coefficients (5,9,46), R=(3,29,56,71,76,78,80).

|r|sum reps|difference reps|
|---|---|---|
|3|32,59,57,52,50,48|26,53,63,58,56,54|
|29|46,31,26,24,22|27,42,47,49,51|
|56|4,1,3,5|15,20,22,24|
|71|16,18,20|5,7,9|
|76|23,25|2,4|
|78|27|2|

Diagonals 6,58,19,11,21,25,29. Start sum squares 175=7+42*4. No repeated sums; repeated difference 2 adds 8; seven mixed intersections (26,27,20,22,24,5,4) subtract 56. Diagonal intersections at 58 and 25 add -4+4. Sum squares 127, M=450. Frequency cross-check: h=3,2,1,0,-1,-2,-4 frequencies 1,13,5,33,1,11,1; sum counts 65, weighted sum 7, weighted squares 127.

Row 8: coefficients (6,15,79), R=(13,61,73,82,90,95,110).

|r|sum reps|difference reps|
|---|---|---|
|13|57,45,36,28,23,8|48,60,62,54,49,34|
|61|3,12,20,25,40|12,21,29,34,49|
|73|24,32,37,52|9,17,22,37|
|82|41,46,61|8,13,28|
|90|54,62|5,20|
|95|57|15|

Diagonals 26,9,15,33,49,59,42. Repeated sum 57 adds 8; repeated differences 34,49 add 16; seven mixed intersections (12,20,37,8,28,54,62) subtract 56. Diagonal intersections at 9,15,49 add -4-4-8. Sum squares 175+8+16-56-16=127, M=450. Frequency cross-check: h=4,2,1,0,-1,-2,-3,-4 frequencies 1,12,4,36,2,8,1,1; sum counts 65, weighted sum 7, weighted squares 127. The equal fourth moments do not identify the support or imply identical sixth moments.

## Exact implication

Under inherited positive integral Gram hypotheses T=393/2 and L^2>=41203561/(2M), N<=((T^2-L^2)/4225)^65. If L>=T, positivity fails directly. Otherwise 4*41203561=164814244 > 2*450*137549=123794100; the norm bound has base <1, contradicting positive integral N. No collision or valuation lower bound required. Boundary control M=602 gives right 165608996, so the test alone does not reject that case. Both rows M=2 mod8 and h0+2 sum h_t=0; seven odd coefficients each. Conditional dilation invariance covers 130 signed lifts each by group-ring permutation and inherited lift theorem.

## Open threads / Run report

Eight/317 written conditional support exclusions (seven integrality-only, one inherited-norm), 1040/41210 signed lifts conditional. No measured panel, histogram, whole branch or solver-certified change. 426/585 conditional branches,159 unresolved,94 relaxed histograms,0 solver-certified unchanged. Rows 7 and 8 must classify norm1 in original panel and existing baseline in overlays; these equal-M distinct rows are useful multiplicity controls. Same-coordinator written pair tables, frequency reductions, parity and integer inequality only; no new scientific Rust computation, independent review, or frozen source change. Next terminal V3 cross-check, then unchanged original 317-row panel and overlays under Rust 1.85.1/512 MiB/90s/one-thread gates. Do not duplicate dispatch. General realization, labeled-lift/ICU/exact-reader/root/VIPR gates, independent review, official index regeneration and aggregate CI open. Model GPT-6.2; exact served build, effort, provider session ID and concurrency cap unknown; peak one coordinator, zero delegates/new jobs; run hash not recomputed. Draft, no merge.
