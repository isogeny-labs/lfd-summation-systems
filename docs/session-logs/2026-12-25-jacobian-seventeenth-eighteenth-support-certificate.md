# LFD-ECC2K130-JACOBIAN — frozen support 17 and 18 real-only spectral obstructions

2026-12-25 UTC. Written conditional certificate, same-coordinator hand verification only.

## Custody and scope

Main 5da9c3c58e5375f0f1e9ca2e4a194d3d92a9ed3c; main canonical eb9dc69373dc9c0d993269b2e540d38d338fe99a; #719 draft predecessor f4704b9fa64f38bc995628782bd72102f14ab730, canonical 3cd7e84e7f0c9fcebd9075cbad3b3fef4e1eabb2. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read; scoped docs/session-logs AGENTS 404. #165/#168/#173 merged; #717 open non-draft source only; #719 previous writer released, tracking claim 21ba94aa8dcafc2ba5221935ffa1f19f5019f5c8. Main and branch checkpoint and same-lead PR search inspected. Historical workspace atlas f333372088d5594863730105a074b84431d4ebb9 and custody note 7a79fe33ca29674af5a3462223e3b2acd8cc269f read; stale relative to live proof logs. Research-kb repo metadata accessible; exact lead code search yielded workspace historical files, no KB hit; dedicated KB query unavailable. Workspace #936 open draft 84007725717d29c9e6f43f39419229d2a5e65bef, record 353962820cd4330522150b20e8809b0abb510076. V3.1 job 159902420515 queued, zero artifacts at startup. No duplicate dispatch, no frozen changes. Frozen CSV docs/session-logs/2026-12-22-jacobian-normalized-e7-supports.csv blob 4ce349341310fc08bf00005c9bec0467d08f6307, rows 17 and 18 fetched explicitly. Prior exact simplex and support 16 notes read. This is a target-specific written certificate while executable qualification remains pending, not an experiment or solver verdict.

## Exact fixed-support criteria

For e=7 and d=3 in the inherited Gram formulation, q=131, m=65, T=393/2, L=sum_l |b_l|. For signed roots R let F=sum_(r in R)(X^r-X^(-r)) in Z[X]/(X^131-1), h=F^2, M=sum h_t^2. As established in the prior fixed-support fourth moment note, L^2 >= 41203561/(2M). The exact real simplex proof gives max_C min_(l,sign)(a_l +/- b_l)=(T-L)/65 even if all real completions with row sum -3 are permitted. Thus L>T+65 delta certifies strict negative margin below -delta, without using parity, integral norm or determinant valuation. This is conditional on the Gram setup and fixed support, not a global Jacobian exclusion.

Use representative min(t,131-t) after reduction. Each diagonal contributes +1, each pair sum +2 and pair difference -2; h_0=-14 and h_t=h_-t. Cross-check M=546+16(C_P+C_D-J)+8E, where C_P,C_D count within-type pair collisions, J counts mixed collisions with multiplicities and E sums signed pair incidences at diagonal representatives.

## Row 17 (8,103,7): R=(11,55,67,84,87,101,119)

| r | sum reps | difference reps |
|---|---|---|
|11|65,53,36,33,19,1|44,56,58,55,41,23|
|55|9,8,11,25,43|12,29,32,46,64|
|67|20,23,37,55|17,20,34,52|
|84|40,54,59|3,17,35|
|87|57,56|14,32|
|101|42|18|

Diagonals 22,21,3,37,43,60,24. No opposite pair. C_P=0; C_D=2 (17 and 32 repeated); J=4 (20,23,55,56); E=1 (-1 at 3, +1 at 37 and 43). Thus M=546+16(2-4)+8=522. Frequency regrouping for h=+3,+2,+1,0,-1,-2,-4 gives 2,15,4,29,1,12,2 respectively. Count 65, signed sum 7, square sum 18+60+4+1+48+32=163, hence M=196+326=522 independently by frequency. Same moment as row 15 but distinct normalized support. The row 15 strict comparison therefore applies unchanged: L^2 >= 41203561/1044 > (6353/32)^2 = (T+65/32)^2. Thus every row-sum-compatible real completion has a paired spectral value strictly below -1/32. No integrality or inherited norm premise is needed for this margin. Original frozen panel prediction: norm1.

## Row 18 (9,30,4): R=(15,26,29,38,70,94,121)

| r | sum reps | difference reps |
|---|---|---|
|15|41,44,53,46,22,5|11,14,23,55,52,25|
|26|55,64,35,11,16|3,12,44,63,36|
|29|64,32,8,19|9,41,65,39|
|38|23,1,28|32,56,48|
|70|33,60|24,51|
|94|47|27|

Diagonals 30,52,58,55,9,57,20. No opposite pair. C_P=1 (64 repeated); C_D=0; J=6 (11,23,32,41,44,55); E=-2 (-1 at 52 and 9, net zero at 55). Thus M=546+16(1-6)-16=450. Frequency regrouping h=+4,+2,+1,0,-1,-2: 1,13,5,31,2,13; count 65, signed sum 4+26+5-2-26=7, square sum 16+52+5+2+52=127, so M=196+254=450. Exact strict comparison: T+65/4=851/4; 41203561*16=659256976 > 900*851^2=651780900. Hence L>T+65/4 and every row-sum-compatible real completion has a paired spectral value strictly below -1/4. Original panel prediction: norm1. Equal M to rows 7 and 8 is not duplicate coverage (distinct normalized row identity).

## Controls, standing and next obligation

The complete pair tables, diagonal lists, collision regroupings and signed/second moment checks were done in writing. Both new M values are below the original norm1 threshold 598; the stronger strict negative margins imply this class independently of integral norm assumptions. Previous genuine B=0,d=2 positive control remains untouched; the e=7 bound does not apply to it. Prior row 15 equal M=522 and rows 7/8 equal M=450 are matched same-moment controls, not independent review. The simultaneous dilation argument covers 130 signed lifts per distinct normalized row in the inherited frozen panel, so 18/317 written conditional supports (14 original norm1, 4 inherited_norm), 2340/41210 signed lifts. No new full branch, histogram or solver-certified exclusion; 426/585 conditional branches,159 unresolved,94 relaxed histograms,0 solver-certified unchanged.

No Rust compilation/execution, RNG, timings, new workflow dispatch, independent review or frozen changes. Next terminal V3.1 receipt/strict cross-certificate and original frozen panel/overlays, then independently reviewed rational verifier under unchanged limits; row 17/18 predictions must be checked in that original panel, not silently promoted to measured counts. General realization, aggregate CI, official workspace regeneration and inherited labeled-lift/ICU/exact-reader/root/VIPR gates open. GPT-6.2, served build/effort/provider session/cap not exposed, one coordinator zero delegates; no runtime overrides. Keep draft, release bounded writer.
