# LFD-ECC2K130-JACOBIAN — rows 11/12 and real-only trace separation

2026-12-25 UTC (December 24 Pacific). Written conditional obstruction, no executed Rust or independent scientific review.

## Custody

Live main base b071f987cd338c90c9c701252dc6d975cdb9532a; AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read, scoped docs/session-logs AGENTS 404. #165/#168/#173 merged; #700 open non-draft and untouched. #709 open draft at 6fbd90fb2bad871638b05d8a22ae21f2499f80bc, same exact writer released before ACTIVE-only claim df15d4f4b06c6153229c01aa8cafdcfee218ae61. Other historical active lines not this branch. Frozen CSV blob 4ce349341310fc08bf00005c9bec0467d08f6307, original panel d3a96d9501a912e03956893d4886054c53c12729, fourth-moment proof 611e90cf838f697cf917d8360922ddce54adf450, previous collision proof f7cdd10bbfdef964d2e67a0e8a38977eecc19799. V3.1 source c63250bdb9fbd72b88b2965a3ce0901c246edcba and workflow 76783ef04a847315575f8f609247f49faac8f7fb inspected; run 51725617007 job 159902420515 still queued, zero artifacts at two checks; no duplicate dispatch or frozen changes. Local git ls-remote exit128 DNS, rustc/gh absent from PATH; isolated connected branch used. Connected knowledge/research-kb exact lead search empty (not absence proof); research-kb repository reachable; historical atlas f333372088d5594863730105a074b84431d4ebb9 read, stale. No dedicated atlas interface exposed. Workspace #876 open draft d4cf435beeadef3bbb8d8388f393755ace4ede5d; index follow-up separately.

## Exact stronger real-only criterion

Inherit d=3, e=7 and the exact fixed-support fourth-moment identities, but allow arbitrary real C_j with sum C_j=-3. Write T=sum_l a_l=393/2 and L=sum_l |b_l|. Holder gives L^2>=41203561/(2M). If all 130 conjugate-form real numbers a_l +/- b_l are >= -delta, then every a_l-|b_l|>=-delta and therefore L<=T+65*delta. Thus the strict integer/rational comparison

    41203561 > 2*M*(393/2+65*delta)^2

forces at least one spectral value < -delta, even without integrality, parity, norm nonvanishing or collision/valuation bounds on the real completion. This is simply a trace inequality; it does not apply when the fixed imaginary coefficients or real row sum change. With delta=0 and M=530 (largest admissible moment 2 mod 8 below 533.55), the inequality is strict; M=538 is not accepted by this sufficient test. For a real-only control, if a_l=|b_l|+epsilon with epsilon>0, positivity forces T>L; if row sum is unconstrained such choices exist and the exclusion does not follow. Do not infer a geometric result or alter original panel classes.

## Row 11 (6,78,13): R=(19,49,58,60,85,124,129)

Representatives min(t,131-t) modulo 131. All seven diagonal sign-pair representatives distinct; no opposite roots.

|r|sums|differences|
|---|---|---|
|19|63,54,52,27,12,17|30,39,41,65,26,21|
|49|24,22,3,42,47|9,11,36,56,51|
|58|13,12,51,56|2,27,65,60|
|60|14,53,58|25,64,62|
|85|53,48|39,44|
|124|9|5|

Diagonals: 38,33,15,11,39,14,4. C_P=2 (12,53), C_D=2 (39,65), J=4 (27,51,56,9), E=-2 (11:-1,39:-2,14:+1). Hence M=546+16(2+2-4)-16=530. Independent regrouping of the same hand table: h=4,3,2,1,0,-1,-2,-3,-4 counts 2,1,12,4,31,1,12,1,1. Sum counts 65, weighted sum 7, squared sum 167; M=196+2*167=530.

For delta=1/100, T+65/100=3943/20. Exact cross product:

    400*41203561 - 1060*3943^2
    = 16481424400 - 16480083940
    = 1340460 > 0.

Thus every row-sum-compatible real completion has a spectral value strictly below -1/100, without any algebraic-integer norm premise. Dilation permutes opposite Fourier pairs, so the statement holds for the simultaneous signed scale orbit under the inherited normalization theorem. This is also an integrality-only cut in the unchanged original panel (norm1), not a new panel category. The prior interval width bound was for a specific balanced real coefficient budget; do not extend it to arbitrary real completions.

## Row 12 (6,90,88): R=(68,80,83,92,102,107,123)

|r|sums|differences|
|---|---|---|
|68|17,20,29,39,44,60|12,15,24,34,39,55|
|80|32,41,51,56,59|3,12,22,27,43|
|83|44,54,59,56|9,19,24,40|
|92|63,63,47|10,15,31|
|102|53,37|5,21|
|107|32|16|

Diagonals: 5,29,35,53,58,48,16. C_P=5 (44,32,56,59,63), C_D=3 (12,15,24), J=1 (39), E=0 (5:-1,29:+1,53:+1,16:-1). M=546+16*7=658. Frequency check h=4,3,2,1,0,-1,-2,-3,-4 counts 5,2,8,3,30,2,12,0,3; total 65, weighted sum 7, squares 231, M=658. Under positive spectra and inherited collision/valuation premise N>2^106, the paired AM-GM bound gives N<2^65: 41203561>1316*(T^2-2*4225)=39693521. The weaker integrality-only sufficient inequality fails (2*658*137549=181014484>164814244). Original panel must classify inherited_norm. No nonintegral-real exclusion claimed for row 12.

## Open threads / Run report

Twelve/317 written conditional normalized support cuts (nine integrality-only by original panel rule, three inherited norm), 1560/41210 signed lifts; no measured full panel counts, new histogram/branch cut or solver certification. 426/585 conditional branches,159 unresolved,94 relaxed histograms,0 solver-certified unchanged. Same-coordinator written tables, frequency, parity, exact cross-products and trace/row-sum scope controls; no new Rust scientific execution, RNG, dispatch, independent review or frozen change. Next terminal V3.1 artifact/cross-certificate then original panel and separately reviewed overlays under unchanged Rust 1.85.1/512 MiB/90s/one-thread limits. General realization, labeled-lift/ICU/exact-reader/root/VIPR, independent review, aggregate CI and official index regeneration open. GPT-6.2, served build/effort/session/concurrency cap unknown; peak one coordinator zero delegates/new jobs, no exposed overrides; run hash not recomputed. Keep draft, release writer, no merge.
