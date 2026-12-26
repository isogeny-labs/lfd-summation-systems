# LFD-ECC2K130-JACOBIAN — support-independent shortest-orbit Voronoi filter

2026-12-18 UTC. Conditional deductive certificate for the authenticated original-E geometric Hom lattice, not a full short-norm exclusion or Jacobian verdict. This iteration changes the necessary conditions for a *minimum-degree* witness; it does not reopen the closed sparse strata.

## Source custody and admission

Main c480975d7b83d30c0636dcdfb4b0f159aafed122, canonical main blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01; branch canonical faba1908c3b0703e3195a618fc61c594934c59a4. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 read on main and branch; docs and session-logs scoped AGENTS absent (404); goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read, not executed. PRs #165/#168/#173 merged; exact lead search found #523 alone open draft, no review submissions; head 27dfea7cb54337e0def8adaf258f1b1fdd1b0812, released writer claimed by ACTIVE-only commit 2add757fe5f2209af2a4d4b4027a9d1464172210. Read the exact latest B exclusion receipt cac30cd276715a08e21d570d0f8ba258561bebcb, preceding resultant f739f90336a483e5ffb42fc2cde93fefdec287e1, full-Hom certificate 5b8ad2ad254407ace737a6a734fc74794e21a9f5 and source-bound Fourier proof 6d87ab791846b320f05b1ab99f65230dd1ff28c5. No unpublished prior artifact recovered; no repetition of B factorization or sparse strata. Inherited H archive digest binding not independently replayed in this run.

Workspace #432 open draft, prior head bfe3d998256b6a463fce6f4107494c8c680e506a, claim d612f04af5469142152bed889a04f54a16407e21; workspace AGENTS and ROUTER read, results scoped AGENTS 404. Branch index 33f1328cc0001f6cb5747d1d477c21e63e243a20, main index bc0a15e2a12ce578c3a35cab7d457803b6be2cb0, 464 IDs each with no missing live-main IDs. Exact lead searches in research-kb, knowledge and crypto-autoresearcher returned no hits; KB README daa1524ccf5958b5f8a8ce2207079d747ce96e74 and knowledge README 4940005baa03a770032dbb82d131a17548a83831 read. Atlas README 404; tools/lead_atlas.py UTF-8 fetch 400; live dedicated KB/atlas services unavailable. Public search performed on cyclotomic short-vector/Fourier trace bounds; no literature novelty claim. Connector-isolated lead branches; no local checkout or scientific computation, no paid compute or target dispatch.

## 1. Reduce existence to the true minimum, not an arbitrary degree-d vector

Use the archived notation R=Z[alpha], alpha^2+alpha+2=0, beta=bar(alpha), K=Q(alpha,z), z=zeta_131, O=R[z], T=P^(-1)=Hom(E,B), and h(v,w)=Tr_(K/F)(b*bar(v)*w)/131. Positivity, integrality, O-stability of the full T and the Hermitian degree interpretation are inherited premises. If any nonzero element of T has degree <=11, choose one of minimal positive degree d. The prior norm-one/two results restrict 3<=d<=11 under their premises. This reduction is legitimate only for an existence/minimum question in this SAME T, not a claim that every arbitrary degree-d witness obeys the following inequalities. In particular a failing tuple for an actual vector may imply a shorter vector, not nonexistence of that vector.

For every nonzero p in O, vp is nonzero in T, so h(vp,vp)>=d. For j!=0 mod 131 define g_j=h(v,z^j*v)=A_j+B_j*alpha; put x_j=2A_j-B_j, y_j=B_j. Then x_j,y_j are integers of the same parity. The original strict Cauchy bound is x_j^2+7y_j^2<4d^2. The new inequalities follow without knowing the support or factoring any resultant.

## 2. Exact two-term polygon

Test p=1+/-z^j: its degree is 2d +/- x_j, hence |x_j|<=d. Test p=1+/-alpha*z^j and p=1+/-beta*z^j: their degrees are 3d +/- 2Re(alpha*g_j) and 3d +/- 2Re(beta*g_j). Since alpha=(-1+i sqrt(7))/2, these imply |x_j+7y_j|<=4d and |x_j-7y_j|<=4d. Equivalently:

    |x_j| <= d,   |x_j|+7|y_j| <= 4d.                 (V)

All six multiplier tests are nonzero because z^j is not in F=Q(alpha). This is a closed polygon, including equality; equality may give another minimum. It is strictly stronger than the prior Cauchy disk: its vertices after scaling by d are (0,+/-4/7) and (+/-1,+/-3/7). Convexity of x^2+7y^2 gives Norm(g_j)<=4d^2/7, not merely <d^2.

(V) in fact certifies ALL two-term O-multiplier tests p=a+c*z^j with a,c in R, not both zero. Write U=Norm(a), V=Norm(c). For either zero term the nonzero term's degree is at least d. If one is a unit and the other has norm 1 or 2, the six tests already cover it (the norm-one elements are +/-1, the norm-two elements +/-alpha,+/-beta, directly from the quadratic form). If the other norm is >=3, Cauchy on the coefficient g bounded by 2d/sqrt(7) gives cross term <=4d*sqrt(V/7)<=V*d. If U=V=2, bar(a)*c is up to sign 2, alpha^2 or beta^2. For 2 the cross term is bounded by 2d; for alpha^2,beta^2 it is bounded by (3|x|+7|y|)/2<=3d, using (V). Hence the degree is >=d. Finally if U,V>=2 with at least one >=3, put s=sqrt(UV)>=sqrt(6). The degree divided by d is >= U+V-(4/sqrt(7))*s >= (2-4/sqrt(7))*s >1, since sqrt(7)>21/8 and sqrt(6)>21/10. This exhausts every two-term multiplier. The equivalence is with these multiplier tests only, not with global minimum or spectral positivity.

## 3. Smaller exact coefficient alphabet

For a fixed integer d the nonzero coefficient choices per independent shift are exactly the parity-compatible integer points of (V), excluding (0,0). For |y|<=floor(4d/7), write L_y=min(d,4d-7|y|); count the integers x=-L_y,...,L_y with x=y mod 2. The y=0 count is 2floor(d/2)+1; for y>0 the count is 2floor(L_y/2)+1 for even y and 2floor((L_y+1)/2) for odd y. Double the positive-y counts and subtract 1 for the origin.

Hand-evaluated finite counts (not an executed enumeration, no performance measurement):
    d     3   4   5   6   7   8   9   10  11
    n     10  18  26  40  54  68  88  106 128

For d=11 the y=0 count is 11 and positive-y counts are 12,11,12,11,10,3; thus 11+2*(59)-1=128, versus 284 nonzero rows per shift in the archived Cauchy-only degree-eleven enumeration. This reduces the alphabet by 156 of 284 without any support assumption. The old exactly-three-pair closure remains valid; no new exhaustive higher-support closure is asserted.

## 4. Additional support-independent linear constraints

For any nonzero step k mod 131 and 2<=m<=130, the geometric sum p=1+z^k+...+z^((m-1)k) is an O-unit: p=(1-z^(mk))/(1-z^k), with inverse given by the geometric sum of the inverse exponent m modulo 131. In particular it is nonzero. Expanding its norm yields

    h(vp,vp) = m*d + sum_(a=1)^(m-1) (m-a)*x_(ak mod 131)
    (m-1)*d + sum_(a=1)^(m-1) (m-a)*x_(ak mod 131) >= 0.   (I)

Here x_(131-j)=x_j. m=2 is the previous lower bound x_k>=-d; m=3 adds 2*x_k+x_(2k)>=-2d. The case m=130 is equality because p is minus the omitted monomial; the full m=131 sum is zero and must NOT be included. The proof uses O-stability, not any isometry property of these units. More generally, any nonzero polynomial p=sum c_i z^i gives a linear inequality in Gram coordinates at fixed d by expanding h(vp,vp)>=d. One must exclude the cyclotomic zero polynomial; for <=130 distinct monomials with coefficients in F, independence follows from the degree-130 minimal polynomial. These inequalities are sound for every support size and can be separated before expensive positivity/ideal-class tests. No assertion of sufficiency or feasible complete search.

## 5. Matched deductive controls

* d=11, g=4+8alpha has norm 112<121 and x=0,y=8, but violates (V). The multiplier 1+alpha*z^j has formal degree 33-28=5. Any actual vector with this coefficient would not be a minimum at 11. This coefficient-level control does not assert the existence of a full target tuple.
* d=11, g=6 has norm 36<121 but violates |x|<=11; multiplier 1-z^j gives degree 22-12=10. Equality control g=-d/2 for even d passes the lower boundary, with degree d for 1+z^j.
* Actual separate positive trace-form toy on the same O, with b=t=2-z-z^-1, T=O: v=1 gives d=2, g_1=g_130=-1, others zero. The form is the sum of norms of cyclic coefficient differences (use 131 coefficients modulo adding a constant); any nonconstant tuple has at least two nonzero differences, so minimum 2. Both (V) and (I) hold. Same-form v=1-z gives xi=t^2, d=6, g_1=-4 and g_2=1, violating (V); multiplication by 1+z gives degree 4, and v=1 has degree 2. Thus positivity does not imply the new minimum filter. These toys deliberately do not satisfy target b's odd ramified valuation and must not be counted as target witnesses.
* m=130 and m=131 controls distinguish an omitted monomial (norm d) from the zero polynomial (norm 0). This guards against spuriously rejecting every tuple with the full cyclic relation.

## Open threads / Run report

New result: conditional reduction of ANY existing short witness in the original-E T to one obeying the exact two-term polygon and interval-multiplier inequalities, independent of Fourier support. A smaller alphabet is not a support bound or global exclusion; no actual new vector or target ppav verdict. Existing spectral positivity, odd P_131/P_ell parity, fractional ideal-class allocation, direct H binding and independent review remain essential. Other elliptic source conductors and other ppavs not covered. Next freeze a bounded minimum-only feasibility/separation contract (exact row sum, parity and collision residues, (V), (I), matched exhaustive small controls, preserve all censors) or, if unable to discriminate under cap, return to the authenticated geometric theta/Abel discriminator. Do not repeat the closed <=3-pair search, do not claim full norm absence from a partial relaxation.

GPT-6.2; exact served build, effort, provider session ID and concurrency cap unknown, no exposed override/delegation; peak one coordinator, zero delegates/hosted jobs. Run hash not recomputed. Written algebraic checks only: six multiplier expansions, complete two-term case split, polygon vertex bound, integer count formula and hand counts, finite geometric-unit expansion and matched controls. Zero new Rust or CI tests, RNG/seed manifest not applicable, no timing claim, independent scientific review and aggregate CI pending. Keep both drafts; no merge requested. General realization remains open, standing unchanged.
