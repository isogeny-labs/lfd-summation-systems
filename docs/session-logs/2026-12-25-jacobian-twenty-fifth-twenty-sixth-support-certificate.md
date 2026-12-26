# LFD-ECC2K130-JACOBIAN — frozen supports 25 and 26

2026-12-25 local / 2026-12-26 UTC. Written conditional mathematical certificates; not solver verdicts.

## Custody
Main 0002a4a47eae4558e3044dd03a4c3c40015ce661, root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615, docs/AGENTS.md and docs/session-logs/AGENTS.md both 404. #165/#168/#173 closed, #719 merged as a7e6d3468d277fbf511e603ee81131d1e592aa64; latest canonical checkpoint blob b5955a0ad954aa779c1f8ed5f5e22b08d1887f40 and rows 23/24 proof read from main. No open same-lead PR in live search (only #720/#721 unrelated). Predecessor ACTIVE writer released; dedicated #722 tracking commits 5676e3313dfd401b319a18bf98853d50243c3b82 and 12f924b6f867b0f79a968f5700d0d0fdb7311569. Frozen CSV docs/session-logs/2026-12-22-jacobian-normalized-e7-supports.csv blob 4ce349341310fc08bf00005c9bec0467d08f6307 lines 20–32 checked. KB and crypto-autoresearcher exact lead code searches returned no matches; workspace routing source found, dedicated KB/atlas interface unavailable. V3.1 run 51725617007 job 159902420515 queued with zero artifacts on preflight. No duplicate dispatch. git ls-remote exit 128 could not resolve github.com, rustc and gh absent; connected branch used. Workspace #936 open at 6f0369060df3d13621d57a5d6a4e53a5cb1e79bd at preflight.

## Inherited conditional criterion
q=131,m=65,d=3,e=7. T=393/2, L=sum |b_l|, F=sum_r (X^r-X^(-r)), h=F^2 mod X^131-1, M=sum h_t^2. Prior written inequality L^2>=41203561/(2M) and exact real simplex max_C min_(l,sign)(a_l +/- b_l)=(T-L)/65. Strict positivity implies 0<N<=((T^2-L^2)/65^2)^65, with N integral in the inherited model. Fold into residues 1..65; P pair sums contribute +2, D differences -2, diagonal +1, h0=-14. Distinct roots, no opposite pairs. M=546+16(C_P+C_D-J)+8E where C counts unordered repeated pairs, J cross multiplicities, E signed diagonal incidences. This is not an obstruction for every ppav.

## Row 25 (12,117,61), R=(28,32,46,50,51,66,120)

| first root | folded sums | folded differences |
|---|---|---|
|28|60,57,53,52,37,17|4,18,22,23,38,39|
|32|53,49,48,33,21|14,18,19,34,43|
|46|35,34,19,35|4,5,20,57|
|50|30,15,39|1,16,61|
|51|14,40|15,62|
|66|55|54|

Diagonals 56,64,39,31,29,1,22. P repeats 53,35; D repeats 4,18; cross 57,39,34,19,15,14. E=-2 from 1,22 (39 cancels). M=546+16(2+2-6)-16=498. Frequency for h=4,2,1,0,-1,-2,-4: 2,11,5,34,2,9,2; 65 entries, sum 8+22+5-2-18-8=7; squared sum 32+44+5+2+36+32=151, M=196+302=498.
T+65/10=203 and 996*203^2=41044164<41203561. Thus L>203 and max-min<-1/10 for arbitrary real row-sum compatible completions; no integrality, parity or norm threshold required. Predict original norm1 classification.

## Row 26 (12,119,26), R=(13,37,71,83,85,110,125)

| first root | folded sums | folded differences |
|---|---|---|
|13|50,47,35,33,8,7|24,58,61,59,34,19|
|37|23,11,9,16,31|34,46,48,58,43|
|71|23,25,50,65|12,14,39,54|
|83|37,62,54|2,27,42|
|85|64,52|25,40|
|110|27|15|

Diagonals 26,57,11,35,39,42,12. P repeats 23,50; D repeats 34,58; cross 25,54,27. E=+1+1-1-1-1=-1. M=546+16(2+2-3)-8=554. Frequency for h=4,3,2,1,0,-1,-2,-4: 2,2,12,2,31,3,11,2; 65 entries; sum 8+6+24+2-3-22-8=7; squared sum 32+18+48+2+3+44+32=179, M=196+358=554.
41203561>145999*277=40441723, hence L^2>145999/4=T^2-65^2/2. If positive, N<2^(-65)<1 contradicts integrality alone. Predict original norm1; no real-only negativity asserted. Prior rows 23/24 are matched controls of these two certificate types (M=562,402).

## Validation, disposition and open threads
Hand pair/diagonal tables, collision identity, separate frequency regrouping and exact integer comparisons; no Rust execution, RNG, independent review, frozen changes or full branch closure. 26/317 written conditional supports (20 original norm1,6 inherited_norm),3380/41210 signed lifts conditional on dilation; 426/585 conditional branches,159 unresolved,94 histograms,0 solver-certified unchanged. Next terminal V3.1 strict cross-certificate, original frozen panel/overlays, independent review and pinned verifier. Compare these row predictions against actual output; no duplicate dispatch. General realization open. Official workspace regeneration and aggregate CI not run. GPT-6.2, exact build/effort/session/cap unavailable, one coordinator zero delegates, no effort/worker controls exposed; run hash not recomputed. Keep draft, release writer after checkpoint.
