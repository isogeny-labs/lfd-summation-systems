# LFD-ECC2K130-JACOBIAN — ninth and tenth normalized support collision certificates

2026-12-25 UTC (Dec 24 Pacific). Written arithmetic, not an executed Rust experiment or independent review.

## Custody and scope
Default head b071f987cd338c90c9c701252dc6d975cdb9532a; AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; docs and session-logs scoped AGENTS returned 404. #165/#168/#173 merged; #700 open non-draft held; #709 open draft at 0e78b4de4e3f2ab02508774b28f8df310c01b762 before ACTIVE-only writer claim 48b0906da2666f3ee569faf8b21220c668b51ef5. Frozen CSV docs/session-logs/2026-12-22-jacobian-normalized-e7-supports.csv blob 4ce349341310fc08bf00005c9bec0467d08f6307; previous certificate eab36738058130cd064b78f156ed92d9358c6f7e. V3 job 159407061196 queued, run 51576308242, zero artifacts. No duplicate dispatch. Dedicated KB/atlas interface unavailable, exact knowledge/research-kb connector search empty; historical workspace atlas survey search returned adjacent entries only, public search adjacent lab material. Local Git ls-remote DNS failed; Rust and gh absent. Connected isolated lead branch, no local worktree. All conditions on the Gram, norm and normalization/lift arguments are inherited, not independently established here.

## Collision identity
For F=sum_r(X^r-X^-r) in Z[C_131], h=F^2, h0=-14. On sign-pair representatives t=1..65 let P_t and D_t count unordered sums and differences, and A_t count diagonal residues 2r. Here the seven diagonals are distinct, all support sign-pairs distinct, and no zero residue contributes except h0. Then h_t=2(P_t-D_t)+A_t, and sum h_t=7. Let C_P=sum binom(P_t,2), C_D=sum binom(D_t,2), J=sum P_t D_t, E=sum A_t(P_t-D_t). Expanding squares gives

M=[X^0]F^4=196+2 sum h_t^2=546+16(C_P+C_D-J)+8E.

Thus the inherited integrality-only cutoff M<=594 is equivalent to 2(C_P+C_D-J)+E<=6. The older inherited-norm cutoff M<=794 is equivalent to the same integer <=31. This exact collision-count form is a compact audit of the moment, not a new geometric implication. It does not require Fourier evaluation. It assumes the stated seven distinct diagonals; otherwise the diagonal square term must be retained.

## Row 9 (6,19,5): R=(20,46,50,77,89,116,126)
Representatives min(t,131-t) modulo 131.

|r|sums|differences|
|---|---|---|
|20|65,61,34,22,5,15|26,30,57,62,35,25|
|46|35,8,4,31,41|4,31,43,61,51|
|50|4,8,35,45|27,39,65,55|
|77|35,62,59|12,39,49|
|89|57,47|27,37|
|116|20|10|

Diagonals 40,39,31,23,47,30,10. C_P=5 (35 triple; 4 and 8 double), C_D=2 (27 and 39 double). J=10: 65,61,35 (multiplicity 3),4 (multiplicity 2),31,62,57. E=-3 from 39(-2),31(0),47(+1),30(-1),10(-1). Thus sum h_t^2=175+40+16-80-12=139; M=474. Independent written regrouping of the same table: h=4,3,2,1,0,-1,-2,-3,-4 counts 2,1,9,3,38,2,8,1,1; total 65, weighted sum 7, squared sum 139. Exact comparison 164814244>130396452 (=2*474*137549). Under inherited positive integral norm conditions N<1, contradiction; no collision/valuation lower bound needed.

## Row 10 (6,38,6): R=(5,13,44,112,113,117,120)

|r|sums|differences|
|---|---|---|
|5|18,49,14,13,9,6|8,39,24,23,19,16|
|13|57,6,5,1,2|31,32,31,27,24|
|44|25,26,30,33|63,62,58,55|
|112|37,33,30|1,5,8|
|113|32,29|4,7|
|117|25|3|

Diagonals 10,26,43,38,36,28,22. C_P=4 (6,25,30,33 double); C_D=3 (8,24,31 double); J=3 (1,5,32); E=1 (26). Sum h_t^2=175+32+24-24+4=211; M=618. Frequency regrouping: h=4,3,2,1,0,-2,-4 counts 4,1,9,6,30,12,3; total 65, weighted sum 7, squared sum 211. Both moments 2 mod 8. Here integrality-only comparison fails (2*618*137549=170010564>164814244). Under T=393/2 and L^2>=41203561/1236, either L>=T gives direct contradiction or paired AM-GM gives B=(T^2-L^2)/4225<2 since 30162.25*1236=37280541<41203561. Consequently N<2^65, contradicting inherited N>2^106. This second cut requires collision/valuation premise. Boundary controls: M=594 accepted by integrality test, M=602 not; row 10 not mislabeled norm1. Equal-M rows 7/8 remain distinct.

## Open threads / Run report
Ten/317 written conditional normalized support cuts (eight integrality-only, two inherited norm), 1300/41210 signed lifts under inherited dilation theorem. No measured full-panel count, new histogram/branch cut, or solver certification. 426/585 conditional,159 unresolved,94 relaxed histograms,0 solver-certified unchanged. Predict row 9 norm1, row 10 inherited_norm in original panel and existing baseline in overlays. Same-coordinator written pair/diagonal tables, collision and frequency identities and exact inequalities only; no new Rust execution, independent review, random experiment, dispatch or frozen source change. Next obtain terminal V3 cross-certificate, then original panel and separately reviewed overlays under unchanged Rust 1.85.1/512 MiB/90s/one-thread gates. General realization, labeled-lift/ICU/exact-reader/root/VIPR gates, independent review, official workspace index regeneration and aggregate CI open. GPT-6.2, served build/effort/session/cap unknown, peak one coordinator zero delegates/new jobs, run hash not recomputed. Draft, no merge.
