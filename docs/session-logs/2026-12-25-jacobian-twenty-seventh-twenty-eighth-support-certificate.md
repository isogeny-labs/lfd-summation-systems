# LFD-ECC2K130-JACOBIAN — frozen supports 27 and 28

2026-12-25 local / 2026-12-26 UTC. Written conditional certificates, not solver verdicts.

## Custody and scope

Live main base 0002a4a47eae4558e3044dd03a4c3c40015ce661, AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief.py blob 3a3e94b050f1960a7ea721aea729f582f8885dfd read; docs/AGENTS.md and docs/session-logs/AGENTS.md 404. #165/#168/#173/#719 merged; #722 sole open matching Jacobian draft, prior head 3dcff655a97ae7f51cdedef11a2fc429013792bd, ACTIVE writer released then acquired at c909e3dde59885d1fb49cae33e92bc6bf25ea5d7. Prior proof blob 5dc143e13d9c8ab37ae599a7f46ca358cc80e726 and canonical ce1fd2dad88e119470f249f2d8077975dd5c11a8 read. Frozen CSV docs/session-logs/2026-12-22-jacobian-normalized-e7-supports.csv blob 4ce349341310fc08bf00005c9bec0467d08f6307, lines 1–36 read at prior head. Exact lead searches in research-kb and crypto-autoresearcher returned no hits; dedicated KB/atlas interface not exposed, no novelty inference. V3.1 run 51725617007 job 159902420515 queued, zero artifacts at startup. Local git ls-remote workspace exit 128 (could not resolve github.com), rustc and gh not found; existing connected dedicated branch used, no duplicate dispatch.

## Conditional criterion

Same q=131, m=65, d=3, e=7 Gram model as rows 25/26: T=393/2, L=sum |b_l|, F=sum_r(X^r-X^(-r)), h=F^2 mod X^131-1, M=sum h_t^2. Inherited L^2>=41203561/(2M), max_C min_(l,sign)(a_l +/- b_l)=(T-L)/65. If positive, 0<N<=((T^2-L^2)/65^2)^65, with positive integer N. Fold residues into 1..65; distinct roots, no opposite pairs, pair sums P contribute +2, differences D -2, diagonals +1, h0=-14. M=546+16(C_P+C_D-J)+8E where C counts unordered repeated pairs, J cross multiplicities, E signed diagonal incidences. Conditional on inherited Gram model/dilation; not all ppav.

## Row 27 (13,21,125), R=(2,32,76,90,101,105,118)

| first root | folded sums | folded differences |
|---|---|---|
|2|34,53,39,28,24,11|30,57,43,32,28,15|
|32|23,9,2,6,19|44,58,62,58,45|
|76|35,46,50,63|14,25,29,42|
|90|60,64,54|11,15,28|
|101|56,43|4,17|
|105|39|13|

Diagonals 4,64,21,49,59,52,26. P repeat 39; D repeats 58,15,28. Cross 43,11 and 28 twice. E=+1-1=0. M=546+16(1+3-4)=546. Coefficient frequencies for h=4,3,2,1,0,-1,-2,-4: 1,1,15,5,27,1,13,2. Count 65, sum 4+3+30+5-1-26-8=7; squared sum 16+9+60+5+1+52+32=175, M=196+350=546. Since 145999*273=39857727<41203561, L^2>145999/4=T^2-65^2/2. If positive N<2^(-65), contradicting positive integrality. No real-only negativity asserted. Predict original norm1.

## Row 28 (13,89,9), R=(7,18,43,61,67,90,107)

| first root | folded sums | folded differences |
|---|---|---|
|7|25,50,63,57,34,17|11,36,54,60,48,31|
|18|61,52,46,23,6|25,43,49,59,42|
|43|27,21,2,19|18,24,47,64|
|61|3,20,37|6,29,46|
|67|26,43|23,40|
|90|65|17|

Diagonals 14,36,45,9,3,49,48. P,D each distinct; cross 25,43,6,46,23,17. E=+1-3=-2. M=546-96-16=434. Coefficient frequencies for h=3,2,1,0,-1,-2: 1,14,3,32,3,12. Count 65, sum 3+28+3-3-24=7; squared sum 9+56+3+3+48=119, M=196+238=434. T+65*(3/10)=216 and 868*216^2=40497408<41203561. Thus L>216 and max-min<-3/10 for arbitrary real completions; no parity, integrality or determinant premise for this margin. Predict original norm1. Matched existing controls rows 26 (M=554, integral) and 24 (M=402, real).

## Validation, disposition and open threads

Hand pair/diagonal tables, collision identity, coefficient-frequency regrouping and exact integer comparisons; not Rust execution or independent review. No RNG, frozen changes, new dispatch or full branch closure. 28/317 written conditional supports (22 original norm1,6 inherited_norm),3640/41210 signed lifts conditional on dilation; 426/585 conditional branches,159 unresolved,94 relaxed histograms,0 solver-certified unchanged. Next: check terminal V3.1 strict cross-certificate and original frozen panel/overlays, compare all 28 predictions and qualify independently reviewed pinned rational verifier. General realization, official workspace regeneration and aggregate CI open. Runtime GPT-6.2, exact build/effort/session/cap unavailable; one coordinator zero delegated workers, no controls exposed; run hash not recomputed. Keep draft, release bounded writer after checkpoint.
