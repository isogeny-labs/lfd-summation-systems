# LFD-ECC2K130-JACOBIAN — rational Gauss-fiber ceiling, including bad fibers

2026-12-10 UTC. Written necessary condition; no actual target point count, no Jacobian verdict.

## Preflight

Current default main c480975d7b83d30c0636dcdfb4b0f159aafed122; #165/#168/#173/#372 merged; #523 open draft at 18a61b17662e47c44db656180e2c8e70cffe2cdc with bounded writer released. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; docs/AGENTS and docs/session-logs/AGENTS both 404. Claim commit 1a30010260a75c103850bc810bdd6a8601bd279e on same isolated draft branch; no target dispatch. Read live main canonical blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01, draft canonical d30ef66c0df7daa5d80a62e2c40d9967d3c22157, preceding pointed Gauss proof f9e0d1124dd8fe610fb1b3555e61c6db9d72d4f2 and #499 twist exclusion in canonical record. Search latest same-lead PRs: #523 sole matching open successor in returned recent results; exact-lead search in workspace/knowledge returned custody recovery note only. Dedicated KB/atlas tool not exposed; no claim of exhaustive novelty. Workspace #432 at 36ad49f4f6965ecc2bb9bde20dfba0114b68fce1, index cc3fd16043cf40b95e7eae1f2493688ab7c6ca35.

## Theorem: unconditional in the normal, conditional on Jacobian realization

Assume the target F2-ppav is a polarized Jacobian of a smooth nonhyperelliptic genus-130 curve C over F2 (geometric realization implies rational realization under the inherited #499 twist argument). The target Weil polynomial is the nontrivial 131st Weil restriction factor of E with trace -1. For either rational point Q of C, on Z=Q+W_128 in Pic^129 take the single theta normal map on Z intersect theta_smooth, as in the preceding proof. For EVERY rational normal in its image, including normals with nonreduced canonical divisors and special subsets, the number of distinct F2-points of this smooth-theta fiber is strictly less than 2^48. The same holds for K-P-W_128, by theta inversion and using P. For a good normal in the precise earlier sense, the sharper upper bound is binom(44,22). These are necessary conditions, not estimates of the target's fiber cardinality.

### 1. Place caps from the target zeta function

For 1<=d<=8, since 131 does not divide d, the sum of the A Frobenius eigenvalues to power d is minus s_d, where s_0=2, s_1=-1, s_d=-s_(d-1)-2s_(d-2). Thus N_d=2^d+1+s_d and N_d=sum_(e|d) e b_e for closed-place counts b_e. Hand recurrence and inversion:

| d | s_d | N_d | b_d |
|---:|---:|---:|---:|
| 1 | -1 | 2 | 2 |
| 2 | -3 | 2 | 0 |
| 3 | 5 | 14 | 4 |
| 4 | 1 | 18 | 4 |
| 5 | -11 | 22 | 4 |
| 6 | 9 | 74 | 10 |
| 7 | 13 | 142 | 20 |
| 8 | -31 | 226 | 26 |

In particular N_6=2+12+60 and N_8=2+16+208. These are virtual counts of the target, interpreted as actual curve counts only under the hypothesis.

### 2. No good-open assumption needed

A rational normal [s] corresponds to a rational canonical differential up to scale. Put R=div(s)-Q, an effective divisor of degree 257, possibly nonreduced and possibly containing Q again. For a smooth theta point L in the indicated component there is a unique effective divisor D in L by the Riemann singularity theorem; rational L makes D rational. The Gauss normal is the unique section of K-D, so D=Q+S with S<=R and deg S=128. Distinct L give distinct S. No converse asserted at special divisors. In particular, writing R=sum_v m_v v with d_v=deg v,

    #fiber(F2) <= [T^128] product_v (1+T^d_v+...+T^(m_v d_v)).

This holds even if an affine Gauss presentation is not proper, as a bound on distinct points in the smooth-theta domain. Coefficients of degree 128 and 129 coincide by complement S -> R-S; the two sets are disjoint. Consequently the count is at most half of product_v(m_v+1). A certified lower bound on distinct rational smooth-domain points already suffices to reject a candidate if it violates the ceiling: missing boundary cannot lower a lower bound. Counting arbitrary singular-theta points or scheme lengths instead is invalid. Failure to violate this condition says nothing about realization.

### 3. Uniform product bound, exact rational comparison

For a=2^(1/8) and each d>=1, put c_d=max_(m>=0) (m+1)/a^(dm). The consecutive ratio (m+2)/(m+1) strictly decreases, so adjacent comparisons locate the maximum. For d>=8, m+1<=2^m<=a^(dm), hence c_d=1; d=2 absent. For d=1,3,4,5,6,7 the maximizing m are respectively 11,3,2,1,1,1. Exact checks: 12^8>2*11^8 and 13^8<2*12^8; 4^8>8*3^8 and 5^8<8*4^8; 3^8>16*2^8 and 4^8<16*3^8; for d=5,6,7, 2^8>2^d and 3^8<2^d*2^8. These prove the maxima without floating-point approximations.

Using the full place caps b_1,b_3,...,b_7 (unused places contribute 1<=c_d),

    product_v(m_v+1) <= a^257 * product_d c_d^b_d
                       = 2^((257-310)/8) * 12^2 * 4^4 * 3^4 * 2^34
                       = 2^(46-53/8) * 3^6.

The exponent 310 is 22+36+32+20+60+140, and the exponent 34 is 4+10+20. Divide by two to get 2^(307/8)*3^6 < 2^48: 3^48<2^77 follows from 3^5<2^8 and 3^3<2^5. The bound includes both rational places in the nonreduced case. No optimizer, random model, or floating calculation is invoked.

### 4. Good-fiber refinement and recognition

If R is reduced and avoids Q, it has at most one degree-one place, none of degree two, and the other caps above. To minimize the degree of 45 distinct places, use one of degree one, four each of degrees 3,4,5, ten of degree 6, twenty of degree 7, then two of degree >=8. Minimum degree 265 exceeds 257. Thus at most 44 orbits, with 44 possible only at the unique minimum-degree profile (1,4,4,4,10,20,1) on degrees (1,3,4,5,6,7,8). The stable 128-subsets form an antichain in the Boolean lattice on these orbits (weights positive); the elementary permutation-chain counting inequality sum_{S} 1/binom(k,|S|)<=1 follows by counting the chains containing each S, which are disjoint across an antichain. Therefore their number is at most binom(44,22). At 44 orbits the exact necessary coefficient is [T^128](1+T)(1+T^3)^4(1+T^4)^4(1+T^5)^4(1+T^6)^10(1+T^7)^20(1+T^8); no claim this profile occurs.

One can recognize the good-open property under the Jacobian hypothesis by full geometric cardinality: if the distinct geometric smooth-domain fiber cardinality attains binom(257,128), the residual divisor must have 257 distinct points. Indeed two labels at the same point give distinct 128-subsets with identical divisor (choose 127 other labels), strictly lowering the count. Likewise if the residual contains Q with multiplicity one (a double canonical zero at Q), this alone need NOT lower the residual subset count, so full cardinality does not certify avoidance of Q. For this latter boundary, at most TWO rational places may occur in the reduced residual, rather than one. Consequently do NOT infer the 44-orbit refinement just from degree equality: certify avoidance of Q separately. Reduced residual with two rational places has minimum degree for 45 orbits 258 (2+12+16+20+60+140+8), still >257; the bound binom(44,22) remains valid even in this boundary, but the unique-profile formula does not. A full cardinality fiber has every residual subset nonspecial by the same injection, and no extension F_(2^e), 1<=e<=8, can split all its geometric points: the action on k-subsets is faithful (for two distinct labels there exists a k-subset containing one not the other), and N_e<=226<257. This statement is about complete distinct geometric cardinality, not counting points in a chart.

## Matched written controls and limits

- Complement control: R of degree 5 with orbit weights 1,4 has no degree-2 or degree-3 subdivisor; weights 1,1,3 give exactly one degree-2 and one degree-3 subdivisor. Both satisfy the half-product ceiling.
- Multiplicity control: three repeated rational labels represent four choices of multiplicity, not eight labeled subsets. With residual weights 1 (m=3) and 2 (m=1), the enumerator is (1+T+T^2+T^3)(1+T^2); degree 2 and 3 coefficients both 2, total 8. Replacing the repeated point by three distinct points changes the degree-2 coefficient to 4. This checks why the good-orbit formula cannot be applied to arbitrary bad fibers.
- At the 44-orbit formal good profile the sum of degrees is exactly 257; adding one further orbit of degree 8 reaches 265. These are synthetic arithmetic profiles, not actual residual divisors on C.
- No new Rust computation, randomized experiment, target evaluation, aggregate CI, independent scientific review, or replay/containment admission. All numerical comparisons are hand integer checks, all geometry is a written conditional argument by one coordinator. No claim that the ceiling is tight, that any rational normal is good, or that a violating fiber exists. Prior ordinary quotient/theta representation and authorized containment/replay requirements unchanged.

## Open threads / Run report

Next: on the actual quotient model, certify distinct smooth-domain rational fiber points or an exact lower bound on them, using the correct single normal rather than the conormal plane. A lower bound >=2^48 rejects even a bad rational normal under the Jacobian hypothesis; full geometric degree and complete boundary still needed for a generic degree verdict. Alternatively tighten the product relaxation with exact multiplicity/degree resource constraints if it yields a feasible discriminator, and seek independent review of the inherited theta and descent premises. General realization, cases I/III, global cycle and authorized containment/replay open; standing unchanged.

Model GPT-6.2, exact build, effort and provider session ID unknown; run hash not recomputed; concurrency cap not exposed, peak one coordinator, zero delegates, no override/delegation interface. Isolated existing draft through connected API, no target dispatch. Keep draft, no merge requested.
