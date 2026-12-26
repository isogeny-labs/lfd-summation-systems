# Exact zero-cubic Walsh support sharpens the mixed common-lift ceiling

2026-12-15 UTC; LFD-ECC2K130-JACOBIAN only. Conditional written theorem for the widest (64,68) fixed-P marked-table model, not a Jacobian exclusion. 

## Inputs and ownership

Research #523 predecessor 72e1b412395619bec2ebb7e284b9388e350a944a, base c480975d7b83d30c0636dcdfb4b0f159aafed122; ACTIVE-only claim 7afb54d2ae2f8f18432e99910c4fdf1b9bb3c425. Workspace #432 predecessor ff0f688aa41a1827bd141a07f9eb5337cbaedcf5, ACTIVE claim ff07a735943c777c32e690444b9e30f62df1a1d2. Recovery #165/#168/#173 merged; live open search finds #523. Root research AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd, scoped docs/session-logs AGENTS 404. Workspace root AGENTS inspected. KB README 94edb76b4993a96d20c02509fd8db0a98644c832, knowledge README 4940005baa03a770032dbb82d131a17548a83831; attempted atlas paths in knowledge and workspace 404, dedicated KB/atlas unavailable. No comprehensive novelty claim. Both prior writers released, both claims acquired before new proof. Connected isolated branches; no local clone, no frozen treatment changes.

Inputs: [exact low-column count](2026-12-13-jacobian-fixed-determinant-aggregate.md) blob 27d09644445d6c0d28651dc0ffece8524a2ce455; [Walsh support certificate](2026-12-14-jacobian-degree-three-sign-replay.md) blob 5156f3d4863158a6ff50edd4ca2b90939781c9bb; [aggregate cubic](2026-12-15-jacobian-aggregate-cubic-column-bound.md) blob 9fff52faa827d6647634c9194375d55258923978; [mixed ceiling](2026-12-15-jacobian-mixed-quartic-capacity.md) blob ed0d1f44de69f585a08f0c4342b7ed2fb1530c74; [CRT custody](2026-12-15-jacobian-quartic-crt-custody.md) blob e5ebc90cd701543c86b8a103500c8c63412a972f. Select exact unused zero-residue support, rather than extrapolating the stratified 4.12% measurement.

## 1. Average the true deficient Walsh magnitude over B before the V residue law

For delta=1 the only passing stratum has deg V=59, deg B<=63 and gcd(B,V)=1. For fixed V the map B -> B mod V has exactly 2^5 preimages per residue; all unit residues occur with that multiplicity. Every such B has exactly 32*N(V) low-passing second columns (in groups of 32), independently of B by the inherited exact low theorem. Thus averaging a groupwise upper bound depending on B over uniform units mod V is exact, even when V is not squarefree.

Let q1,q2 be the two irreducible cubics; at each, lambda_i=1/(t^2+t+1) in its residue field. Write A_i for the absolute normalized Walsh magnitude. If V_i !=0, A_i=1/2 precisely on the four nonzero residues satisfying Tr(lambda_i P_i^3 V_i)=1, otherwise zero, by the inherited certificate. If V_i=0, the local quadratic sign is affine linear in h: its slope in the trace pairing is B_i^4/P_i^2, since E_i=P_i/B_i and D changes by B_i h. The extra Walsh character has slope lambda_i. Orthogonality gives A_i=1 exactly if B_i^4/P_i^2=lambda_i, otherwise zero. Fourth powering is a field automorphism, so exactly one of the seven allowed B_i in F8* matches.

For any subset of q1,q2 dividing V, the map (F2[t]/V)^* -> product F8* is surjective with equal fibers: use CRT on prime powers and the surjection of local units onto residue-field units. This remains true for repeated cubic factors. Therefore conditional on V the two zero-residue magnitude indicators are independent under the *exact unit B count*, not an assumption about actual fiber splitting or offsets. Nonzero V magnitudes are already deterministic. In particular, if both V_i vanish, the product magnitude is one for exactly 1/49 of the B's; otherwise it vanishes. If exactly one vanishes and the other is on trace support, the product is 1/2 for exactly 1/7. These averages are legitimate even though actual Walsh signs and quartic offsets depend on B: the bound is pointwise in them.

## 2. Exact revised main-law envelope

Let C be the deficient quartic capacity /32 from the inherited ten-category table. For every group the joint fraction is at most min(C,(1+A1*A2)/4). Average this nonlinear minimum over B using the exact conditional distribution above; do not insert the mean magnitude inside the minimum. C depends only on the three quartic V residues, not B or jets. This produces a bounded function g(V mod M) in [0,1], M=L*q1*q2*Q1*Q2*Q3 of degree 22, so the earlier controlled totient-weighted residue law applies unchanged.

In that law each cubic V_i has mass 1/9 at zero and 8/63 per nonzero residue. After the exact B average, A_i has probabilities 1/63 at 1, 32/63 at 1/2, 30/63 at 0 (the previous conservative masses were 7/63,32/63,24/63). Consequently the product A1*A2 has masses 1/3969 at 1, 64/3969 at 1/2, 1024/3969 at 1/4, remaining mass at 0. The old product masses at these three nonzero values were 49/3969,448/3969,1024/3969. Only the two higher masses decrease; their sum 432/3969 shifts to zero. The CRT main law factors between cubic and quartic residue variables, and the exact unit-B average for cubic zeros needs no quartic B restriction in the pointwise cap.

Write z=1/17, c=16/51, n=32/51 and p_X for the multinomial mass of unordered category X. Relative to the inherited mixed ceiling U-D, the additional decrement is

    D_B = [57*(p_ZZN+p_CNN) + 54*p_ZCC + 27*p_CCN
           + 60*(p_ZCN+p_ZNN+p_NNN)] / 11907.

Proof: for each C the loss of the deficient envelope is
    [48*(min(C,1/2)-min(C,1/4))
     +384*(min(C,3/8)-min(C,1/4))]/3969.
The deficient stratum has main weight 1/3. For caps C=0 or 3/16 the numerator is zero. At C=7/16 it is 48*3/16+384*1/8=57; at 3/8 it is 54; at 5/16 it is 27; at C>=1/2 it is 60. This covers all ten inherited categories. Nondeficient bound unchanged.

Therefore, with the same absolute error control for bounded degree-22 functions, and the same low denominator estimate,

    T34/T_low < U-D-D_B+2^-28.

D_B is strictly positive (e.g. p_NNN=n^3>0). It is a genuine uniform conditional tightening for every irreducible degree-131 P, not a statement about the distribution of actual splitting events. No change to the degree-22 error budget is needed: per-degree error <=30,146,560, same 63 weighted terms and denominator as inherited. The exact expression is authoritative. For a simple strict decrement independent of the other categories, D_B >= 60*n^3/11907. The full decrement is about 0.00425 in absolute fraction (roughly 0.425 percentage points); this yields an approximately 34.85% ceiling, versus 35.27% before. Decimals are hand approximations only.

## 3. Checks, limits, next action

Written controls: no zero cubic residue -> magnitude distribution unchanged conditional on V; one zero and one nonzero unsupported -> J_cubic/32=1/4 exactly, regardless of B; two zeros with B both matched -> upper 1/2 (sign may lower it), with any mismatch -> exactly 1/4. Repeated cubic factors retain uniform reduction on units. Revised masses sum 63/63; old/new product probability difference 48+384=432, unchanged quarter mass. For ZZZ/ZZC/CCC the cap lies below 1/4 so this refinement cannot improve the prior bound. For CCN the cap equals 5/16 and both higher masses have the same capped loss 1/16. These are same-coordinator algebraic checks, not executed scientific computation or independent review. No new Rust execution or random treatment. No target tuple, full Weil match, aggregate CI, general realization or standing change. Next separately freeze and implement a Rust 1.85.1 exhaustive unit-B lift control including repeated cubic factors, verify the revised rational expression and test the bound against actual degree-19/45 groups with zero cubic V; the existing CRT B=1 panel is not a uniform B control. Then investigate quartic correlations beyond capacity. Model GPT-6.2; exact served version, effort, provider session ID and agent cap not exposed; no delegate or effort override; peak one coordinator. Keep draft.
