# LFD-ECC2K130-JACOBIAN — frozen supports 21 and 22

2026-12-25 UTC. Written conditional mathematical certificate, not a solver verdict.

## Custody
Default main 5da9c3c58e5375f0f1e9ca2e4a194d3d92a9ed3c; root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd. Scoped docs/AGENTS.md and docs/session-logs/AGENTS.md returned 404 on main. #165/#168/#173 merged; #719 open draft at 8c292c28724bc3c9860436a3802b38f50448b4cd with previous bounded writer released, ACTIVE-only claim 747130a0dc300f937f7c1d92d4956f2d77c36649; #717 and #700 held untouched. Prior proof aa86243bec6ec926d2c69a25ba197f91a91da820 and checkpoint c94eb791757afd318e97cb42ba44761ff6290c29 read. Frozen CSV docs/session-logs/2026-12-22-jacobian-normalized-e7-supports.csv blob 4ce349341310fc08bf00005c9bec0467d08f6307, lines 19–26 fetched. Workspace #936 open draft c698711c7689fbc5c956fc1e6e40106838932591. Workspace search located historical custody and lead notes; research-kb repo metadata accessible, combined exact lead search supplied workspace hits only; dedicated KB/atlas query interface not exposed. V3.1 run 51725617007, job 159902420515 queued, no artifacts at startup. Local git ls-remote failed DNS, rustc and gh not found; connected isolated branch used. No duplicate dispatch or frozen changes.

## Criterion

Use the inherited conditional q=131,m=65,d=3,e=7 Gram model, T=393/2, L=sum |b_l|. For signed roots R, F=sum_(r in R)(X^r-X^(-r)) in Z[X]/(X^131-1), h=F^2, M=sum h_t^2. Prior bound L^2>=41203561/(2M) and max_C min_(l,sign)(a_l +/- b_l)=(T-L)/65. Strict positivity gives N<=((T^2-L^2)/65^2)^65; inherited branch requires N>2^106. Pair sums contribute +2, differences -2, diagonals +1 at folded residue min(t mod 131,131-(t mod 131)); h0=-14. All roots distinct without opposite pairs. Collision identity M=546+16(C_P+C_D-J)+8E; C counts unordered repeated pair representatives, J cross multiplicity, E signed diagonal incidence. Scope does not cover all ppav.

## Row 21 (10,37,84): R=(40,44,46,65,75,124,130)

| first root | sum reps | difference reps |
|---|---|---|
|40|47,45,26,16,33,39|4,6,25,35,47,41|
|44|41,22,12,37,43|2,21,31,51,45|
|46|20,10,39,45|19,29,53,47|
|65|9,58,64|10,59,65|
|75|63,57|49,55|
|124|8|6|

Diagonals 51,43,39,1,19,14,2. Repeated P:45,39; repeated D:6,47; cross 47 (2),45 (2),41 (1),10 (1); diagonal incidence -1,+1,+2,0,-1,0,-1. C_P=2,C_D=2,J=6,E=0, M=514. Independent frequency regrouping: h=5,3,2,1,0,-1,-2,-4 with counts 1,1,14,2,31,3,12,1. Sum counts 65, signed sum 5+3+28+2-3-24-4=7, squares 25+9+56+2+3+48+16=159, M=196+318=514.

T+65/20=799/4; exact 41203561*16=659256976 > 1028*799^2=656276228. Therefore L>T+65/20, max-min<-1/20, independent of parity, integrality and inherited norm within this model. Predict original panel norm1.

## Row 22 (10,93,100): R=(5,24,67,70,117,119,122)

| first root | sum reps | difference reps |
|---|---|---|
|5|29,59,56,9,7,4|19,62,65,19,17,14|
|24|40,37,10,12,15|43,46,38,36,33|
|67|6,53,55,58|3,50,52,55|
|70|56,58,61|47,49,52|
|117|26,23|2,5|
|119|21|3|

Diagonals 10,48,3,9,28,24,18. Repeated P:56,58; repeated D:19,52,3; cross 55 once; diagonal incidence +1,0,-2,+1,0,0,0. C_P=2,C_D=3,J=1,E=0, M=610. Frequency h=4,3,2,1,0,-2,-3,-4 with counts 2,2,14,4,26,14,1,2. Sum counts 65, signed sum 8+6+28+4-28-3-8=7, squares 32+18+56+4+56+9+32=207, M=196+414=610.

Exact 82407122>120649*610=73595890; L^2>T^2-2*65^2=120649/4. Either positivity impossible or N<2^65, contradicting N>2^106. Predict original panel inherited_norm, not norm1 (M>598). No real-only negativity claimed for row 22.

## Validation and disposition
Hand folded pair/diagonal tables, collision identity and independently regrouped frequencies; exact integer comparisons; matched prior row 2 equal M=514 and row 19 M=602 inherited_norm, distinct frozen support keys. No new scientific computation program executed, no Rust compilation, RNG, independent agent review or frozen changes. Conditional coverage 22/317 normalized supports (16 original norm1,6 inherited_norm), 2860/41210 signed lifts under inherited dilation. No new full branch, histogram or measured panel closure: 426/585 conditional branches,159 unresolved,94 relaxed histograms,0 solver-certified. Next terminal V3.1 strict cross-certificate, original panel and overlays, separately reviewed rational verifier under unchanged resource caps, check row 21/22 classifications. General realization remains open. Official workspace regeneration and aggregate CI pending. GPT-6.2, exact served build/effort/session/concurrency cap unavailable; one coordinator, zero delegates; run hash rh1-d45a57b7e2894da2 from SHA256 of frozen gpt/6.2/unknown string. Keep draft; release writer after verified checkpoint.
