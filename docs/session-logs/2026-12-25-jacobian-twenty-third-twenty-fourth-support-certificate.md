# LFD-ECC2K130-JACOBIAN — frozen supports 23 and 24

2026-12-25 UTC. Written conditional mathematical certificates, not solver verdicts.

## Custody and scope
Live main 5da9c3c58e5375f0f1e9ca2e4a194d3d92a9ed3c; root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; scoped docs/AGENTS.md and docs/session-logs/AGENTS.md returned 404. #165/#168/#173 merged, #717/#700 open non-draft untouched. #719 open draft at 22a36ac13fb10c52312512546b97a1aee00665f6, previous writer released; ACTIVE-only claim b21d8434ecadcc7e67923c8658664c8db24ed5f7. Previous proof blob a6575ddbe90ad88a32fe570aa32a4b4c721fb8ee and canonical blob 0fccc79d68e81d2772db21bc0d29c2cf2a5ebec5 read. Frozen source docs/session-logs/2026-12-22-jacobian-normalized-e7-supports.csv blob 4ce349341310fc08bf00005c9bec0467d08f6307, lines 1–32 checked (no header; rows 23/24 are next). Workspace #936 open draft at 18dd0062b028cb7684ec3f27ca898dc6b3565930. KB repository accessible; exact lead searches in research-kb and crypto-autoresearcher returned no results; workspace search returned historical ownership notes; dedicated KB/atlas interface unavailable. V3.1 run 51725617007 job 159902420515 queued at both checks, zero artifacts. Local git ls-remote workspace exit 128 DNS failure, rustc/gh absent. Connected isolated branch used. No duplicate dispatch.

## Criterion
Inherit q=131,m=65,d=3,e=7 Gram model: T=393/2, L=sum |b_l|. For signed roots R, F=sum_(r in R)(X^r-X^(-r)) in Z[X]/(X^131-1), h=F^2, M=sum h_t^2. Prior conditional L^2>=41203561/(2M), exact max_C min_(l,sign)(a_l +/- b_l)=(T-L)/65. Strict positivity implies 0<N<=((T^2-L^2)/65^2)^65, with N integral in the inherited model. Fold residues into 1..65; each pair sum contributes +2, difference -2, diagonal +1, h0=-14. All roots distinct without opposite pairs. Collision formula M=546+16(C_P+C_D-J)+8E, with unordered repeat counts C_P,C_D, cross multiplicity J, signed diagonal incidence E. This is not an obstruction to all ppav.

## Row 23 (10,106,126): R=(12,68,104,110,117,121,123)

| first root | sum reps | difference reps |
|---|---|---|
|12|51,15,9,2,2,4|56,39,33,26,22,20|
|68|41,47,54,58,60|36,42,49,53,55|
|104|48,41,37,35|6,13,17,19|
|110|35,31,29|7,11,13|
|117|24,22|4,6|
|121|18|2|

Diagonals 24,5,54,42,28,20,16. Repeated P: 2,41,35; repeated D: 6,13; cross 2 (2),4 (1),22 (1); diagonal incidence +1,0,+1,-1,0,-1,0. C_P=3,C_D=2,J=4,E=0 => M=562. Frequency regrouping h=4,3,2,1,0,-1,-2,-4 has counts 2,2,12,3,30,2,12,2. Sum counts 65; signed sum 8+6+24+3-2-24-8=7; squares 32+18+48+3+2+48+32=183, M=196+366=562.
Exact 41203561>145999*281=41025719. Thus L^2>145999/4=T^2-65^2/2. If positive, N<(1/2)^65<1, contradicting positive integrality without using the stronger inherited norm floor. Predict original norm1 class; no real-only negativity asserted.

## Row 24 (12,55,3): R=(35,54,76,85,89,92,93)

| first root | sum reps | difference reps |
|---|---|---|
|35|42,20,11,7,4,3|19,41,50,54,57,58|
|54|1,8,12,15,16|22,31,35,38,39|
|76|30,34,37,38|9,13,16,17|
|85|43,46,47|4,7,8|
|89|50,51|3,4|
|92|54|1|

Diagonals 61,23,21,39,47,53,55. All P distinct; D repeat 4; cross 54,50,38,16,4 (2),7,8,3,1; diagonal incidence 0,0,0,-1,+1,0,0. C_P=0,C_D=1,J=10,E=0 => M=402. Frequency h=3,2,1,0,-1,-2 has counts 1,11,5,36,1,11. Sum counts 65; signed sum 3+22+5-1-22=7; squares 9+44+5+1+44=103, M=196+206=402.
T+65*(9/20)=903/4. Exact 4*41203561=164814244 >201*903^2=163897209. Thus L>T+65*(9/20), max-min<-9/20 for all real row-sum-compatible completions; no parity, integrality or norm assumption needed for this margin in the inherited Gram model. Predict original norm1 class.

## Validation and disposition
Complete written pair/diagonal tables, collision identity, separate coefficient-frequency regrouping, exact integer cross-products, prior row 21/22 controls preserved (one real-negative and one inherited-norm); no Rust computation executed, RNG, independent review or frozen changes. Conditional coverage 24/317 normalized supports (18 original norm1,6 inherited_norm),3120/41210 signed lifts under inherited dilation. No measured count, full branch or histogram closure; 426/585 conditional branches,159 unresolved,94 relaxed histograms,0 solver-certified unchanged. Next terminal V3.1 strict cross-certificate, original panel/overlays and independent review then pinned rational verifier; compare row 23/24 predictions against actual output, do not promote hand checks as solver verdicts. General realization open. Official workspace regeneration/aggregate CI outstanding. GPT-6.2, exact served build/effort/session/concurrency cap unavailable; one coordinator, zero delegates, no runtime effort controls exposed; run hash not recomputed. Keep draft; release writer after verified checkpoint.
