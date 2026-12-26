# LFD-ECC2K130-JACOBIAN — frozen supports 19 and 20

2026-12-25 UTC. Written conditional certificate, same-coordinator hand verification, not a solver verdict.

## Custody and scope

Main 5da9c3c58e5375f0f1e9ca2e4a194d3d92a9ed3c, canonical blob eb9dc69373dc9c0d993269b2e540d38d338fe99a; compatible draft #719 head be294d64b2e00d2dfcf2640d7be0b1b25efd7dd8, canonical c0804ab43f6e0a62e2db0f3a2bc85e3a402be222. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read, docs and session-logs scoped AGENTS 404 on main. #165/#168/#173 merged; same-lead PR search #719, #717, #700; latter two not edited. Previous #719 writer released; ACTIVE-only claim 79e59bf8d37defdcfede47cb6a1c95b90496028d. Prior source rows 17/18 proof 49818f612a0bccdb153e9d3722667730e4d8ad04 and row 16 simplex/parity proof 2b15b6b607d1544202211bed01b28d8dec915094 read. Frozen CSV docs/session-logs/2026-12-22-jacobian-normalized-e7-supports.csv blob 4ce349341310fc08bf00005c9bec0467d08f6307, lines 19–20 checked explicitly. Workspace #936 draft f2e59165d64af7e0fb4b18b9bda6828da2ffd847, record 18220959a67c713bc2eed52c7adf1df0436f80e2, 340 existing checkpoints. Research-kb exact lead search returned no hits; workspace search returned historical custody and session notes (not current proof coverage); dedicated KB/atlas interface unavailable. Local git ls-remote exit 128 DNS failure, rustc and gh absent. Connected isolated branch used; no local checkout. V3.1 run 51725617007 job 159902420515 queued with zero artifacts at startup. No duplicate dispatch or frozen changes.

## Criterion

Inherited q=131,m=65,d=3,e=7 Gram model, T=393/2, L=sum |b_l|. For signed roots R, F=sum_(r in R)(X^r-X^(-r)) in Z[X]/(X^131-1), h=F^2, M=sum h_t^2. Prior fourth-moment certificate gives L^2>=41203561/(2M). Real-completion simplex implies max_C min_(l,sign)(a_l +/- b_l)=(T-L)/65 with row sum -3. If all pairs positive, AM-GM implies N<=((T^2-L^2)/65^2)^65; inherited branch norm N>2^106. No assumption that every ppav is represented by this conditional model. Pair sum contributes +2, difference -2, diagonal +1 at representative min(t mod 131,131-(t mod 131)); h0=-14. Collision check M=546+16(C_P+C_D-J)+8E, with pair multiplicities and signed diagonal incidences as in previous note.

## Row 19 (9,81,80): R=(3,43,62,76,104,117,119)

| first root | sum reps | difference reps |
|---|---|---|
|3|46,65,52,24,11,9|40,59,58,30,17,15|
|43|26,12,16,29,31|19,33,61,57,55|
|62|7,35,48,50|14,42,55,57|
|76|49,62,64|28,41,43|
|104|41,39|13,15|
|117|26|2|

Diagonals 6,45,7,21,54,28,24. No opposite pair. Repeated P:26; repeated D:55,57,15; mixed intersection 41 once; diagonal incidence +1 at 7 and 24, -1 at 28. C_P=1,C_D=3,J=1,E=1, M=546+48+8=602. Frequency h=4,3,2,1,0,-1,-2,-4: 1,2,16,4,25,1,13,3. Count 65; signed sum 4+6+32+4-1-26-12=7; squared sum 16+18+64+4+1+52+48=203; M=196+406=602.

This is beyond the original norm1 cutoff 598. Exact 41203561*2=82407122 > 120649*602=72630698, so L^2>T^2-2*65^2=120649/4. Either positivity is already impossible or N<2^65, contradicting the inherited N>2^106. Predict original panel inherited_norm. This is not a real-only negativity certificate or a norm1 classification.

## Row 20 (9,89,123): R=(30,37,67,76,93,110,111)

| first root | sum reps | difference reps |
|---|---|---|
|30|64,34,25,8,9,10|7,37,46,63,51,50|
|37|27,18,1,16,17|30,39,56,58,57|
|67|12,29,46,47|9,26,43,44|
|76|38,55,56|17,34,35|
|93|59,58|17,18|
|110|41|1|

Diagonals 60,57,3,21,55,42,40. No opposite pair. P unique; D repeat 17. Mixed reps 34,9,18,1,17 (twice),46,56,58; J=9. Diagonal incidence +1 at 55,-1 at 57, E=0. M=546+16(1-9)=418. Frequency h=3,2,1,0,-1,-2: 1,12,5,34,1,12. Count 65; signed sum 3+24+5-1-24=7; squared sum 9+48+5+1+48=111; M=196+222=418.

T+65/3=1309/6. Exact 41203561*36=1483328196 > 836*1309^2=1432470116. Hence L>T+65/3, and every real completion has a paired spectral value strictly below -1/3. No parity, integrality, or norm premise is needed for the margin. Predict original panel norm1.

## Controls and disposition

Hand pair tables and independently regrouped frequency totals check the collision formula; no computation program was run. Distinct frozen rows and exact comparisons checked against prior row 16 inherited_norm (M=666) and row 18 norm1 (M=450) controls. Prior B=0 positive control not subject to e=7 bound. Conditional coverage 20/317 normalized supports (15 original norm1,5 inherited_norm), 2600/41210 signed lifts via inherited dilation; no new full branch or histogram closure; 426/585 conditional branches,159 unresolved,94 relaxed histograms,0 solver-certified. No new measured panel counts. No Rust compilation/execution, RNG, independent review, dispatch or frozen changes. Next terminal V3.1 strict cross-certificate, original panel and overlays, then independently reviewed rational verifier under unchanged resource limits; verify rows 19/20 class predictions. General realization, official workspace regeneration, aggregate CI and inherited gates open. GPT-6.2, exact served build/effort/session/concurrency cap unknown, one coordinator zero delegates; no overrides exposed, run hash not recomputed. Keep draft, release bounded writer.
