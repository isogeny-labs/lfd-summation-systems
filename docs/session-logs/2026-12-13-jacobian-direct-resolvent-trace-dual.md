# Direct sign resolvent: trace-dual rank past the CRT range

Lead LFD-ECC2K130-JACOBIAN, 2026-12-13 UTC. Conditional written result for the exceptional ordinary quadratic resolvent with branch degrees (1,131). No general realization verdict.

## Custody and scope

Dedicated draft #523, branch research/jacobian-signature-receipt-20261210, predecessor 9711e31c4fa4cc078b050841a8e431ae623be432, tracking-only commit 5216b1f53331725f478f67f3be09642090d2be87. Prior proof blob 87d4b9059ca83d675a3d16308908b20c49d86fb7, canonical blob edf9ca5e14d53683eebc55bab57d51e1e7bd445d; current default base c480975d7b83d30c0636dcdfb4b0f159aafed122 and canonical main blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; docs and session-logs scoped AGENTS returned 404. PRs #165/#168/#173 merged; live open lead search identified #523; historical active markers #474/#436 are merged, current bounded writer previously released. Workspace #432 predecessor 5dd198d98a6db3fa90441d691ea2f57f90d822d0, tracking 9a150cf6bde077ee8663c0f6e43b4ca9736db935; index cfec92acb4423dda492263a2407234f89068c724; workspace AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57. Dedicated KB/atlas interface not exposed; exact fallback search across knowledge, research-kb and crypto-autoresearcher returned zero, not an absence proof. No frozen changes or target dispatch.

## 1. Exact trace dependency criterion

Inherit the marked model y^2+y=t+b+r/p over F2, p monic irreducible of degree 131, deg r<131 and b in F2. For a finite unramified monic irreducible q, the sign bit is Tr_q(t+b+r/p). Let S be any finite collection of such q not equal to p. Its trace-bit linear part in (b,r) is Tr_q(b+r/p). A proposed binary relation has nonempty support I subset S and Q=product(q in I), squarefree, D=deg Q.

**Claim.** The relation annihilates the linear part for every (b,r) if and only if D is even and p divides Q'. For the affine sign vector the right side of the resulting parity check is the explicit constant sum_{q in I} Tr_q(t mod q).

Proof: the coefficient of b is D mod 2. Over the algebraic closure apply the residue theorem on P1 to (r/p)(Q'/Q) dt. Each q-root contributes r(a)/p(a); each p-root contributes r(a)Q'(a)/(p'(a)Q(a)). All roots simple, and the two root sets disjoint. At infinity r/p=O(t^-1), Q'/Q=O(t^-1), so no residue. In characteristic two the sum over q equals the trace at p of r Q'/(p'Q). Since r mod p ranges over F_(2^131) and the field trace pairing is nondegenerate, the linear functional vanishes identically in r exactly when Q' mod p=0. This proves both directions without any CRT independence assumption. Q' is a nonzero square polynomial in F2[t]: differentiation retains only odd exponents and squarefreeness rules out Q'=0. Thus p divides Q' iff p^2 divides Q'. Nonempty linear dependency requires D>=263 from deg Q'<=D-1, and D even improves this to D>=264. The criterion applies to any degree cutoff, with the stated exclusion of p.

## 2. Exact independence through degree seven

There are 2,1,2,3,6,9,18 finite places of degrees 1..7; total 41 bits and total degree 232. Every nonzero relation would have D>=264, impossible. Hence the 41 affine bits are jointly uniform for every fixed p, each sign vector having exactly 2^(132-41)=2^91 preimages. This is strictly beyond the preceding CRT argument (232>131), not a general assertion that all trace bits are independent.

The target recurrence gives s_7=13 and N_C(7)=142. The rational branch contributes 2, and the two finite rational irreducible cubic fibers contribute zero. Degree-seven fibers therefore satisfy x+y+z=18 and 3x+y=20. The possibilities are x=1..6, y=20-3x, z=2x-2. The allowed numbers of split sign places are x+z in {1,4,7,10,13,16}. Their binomial sum is 18+3060+31824+43758+8568+153=87381=(2^18-1)/3. Combined with the previous exact degree-six count, the exact number of marked equations passing all necessary sign-only tests through degree seven is

10773 * 87381 * 2^91.

The two rational splits exclude r=0 as before. This reduces the prior sieve by exactly 2^18/87381, slightly more than three. It does not count cubic covers or curves satisfying P_A.

## 3. Uniform rank bound through degree eight

Adding the 30 degree-eight places gives 71 trace bits and total weight W=472, using weight deg q for coordinate q. Let K be the binary linear dependency code for the linear part on (b,r). Every nonzero word has weighted Hamming weight at least 264 by section 1, and every pair of distinct codewords differs by such a word. If M=|K|, summing weighted distances over unordered pairs gives

264 M(M-1)/2 <= W M^2/4.

Indeed coordinate q with a ones and M-a zeros contributes deg(q)*a*(M-a)<=deg(q)*M^2/4. Hence M <= 528/(528-472)=528/56<10. Since M is a power of two, M<=8, dim K<=3 and the 71-bit linear map has rank at least 68. This is a uniform weighted Plotkin argument, not an assumption of generic rank. Conditioned on any of the first 41 sign bits, the remaining 30 sign bits are uniform on an affine binary space of dimension at least 27 (rank difference), with codimension at most three; each nonempty fiber has equal cardinality. This remains true for the affine shift t. No assertion of rank 71 for every p.

The target s_8=-31 gives N_C(8)=226. Contributions from degrees 1,2,4 are respectively 2 (including the branch), 0 and 24, using the inherited degree-four profile (1,1,1). The 30 degree-eight fibers satisfy x+y+z=30, 3x+y=25. Hence x=0..8 and the split count x+z=5+3x is in {5,8,11,14,17,20,23,26,29}. In particular its weight is 2 mod 3. Counting admissible affine points only by their number and a maximum fiber size would lose the improvement if dim K=3; instead use the following uniform Fourier bound.

## 4. Uniform degree-eight pruning in every conditional affine fiber

For any affine subspace A=a+V of F2^30 of codimension c<=3, let X be uniform on A and omega a primitive complex cube root of unity. The binary character expansion of its indicator gives

E[omega^wt(X)] = 2^-30 sum_{h in V^perp} (-1)^(h dot a) (1+omega)^(30-wt(h)) (1-omega)^wt(h).

Here |1+omega|=1 and |1-omega|=sqrt(3). The h=0 summand has absolute value 1, and each of the at most seven remaining summands has absolute value <=3^15. Consequently

|E[omega^wt(X)]| <= (1+7*3^15)/2^30 < 1/10,

where 10*(1+7*14348907)=1004423500<1073741824. The cube-root filter yields Pr(wt(X)=2 mod 3) <= 1/3+(2/3)|E[omega^wt(X)]| < 2/5. The true allowed weights are a subset of this residue class (weight 2 is excluded). Thus fewer than two-fifths of the degree-seven survivors can pass the degree-eight sign test for ANY fixed p, even at worst permitted rank deficiency. In total the marked sign-only survivors through degree eight satisfy the strict uniform bound

count < (2/5) * 10773 * 87381 * 2^91.

Together with section 2 this is a further reduction factor greater than 7.5 versus the previous degree-six sieve, not a runtime speedup or a nonexistence bound. It includes no cubic-character or mod-3 polynomial evaluation. The 30-bit full-space profile has (2^30-1)/3-binomial(30,2) allowed vectors, but that exact count cannot be assumed in a deficient affine fiber.

## 5. Controls, scope and next iteration

Written controls: Q=t(t+1) has even D but Q'=1, so parity of total degree alone does not give a dependence. Conversely the toy p=t^2+t+1 and Q=t^6+t^5+t^3+t^2+t+1 give Q'=p^2 and Q mod p=t^2, so Q squarefree and coprime to p; D=6 even and the criterion produces a genuine dependency for its irreducible-factor support. This checks necessity and sufficiency, not target p rank. D=232 cannot contain a nonzero dependency while W=472 does not prove independence; the weighted bound excludes 16 codewords but not eight. With c=0 the Fourier formula reduces to the usual independent binomial filter; c=3 has at most seven nontrivial terms, no independence assumption. Matched degree-seven profiles x=1,y=17,z=0 and x=6,y=2,z=10 pass; x=0,y=18,z=0 fails. At degree eight x=0,y=25,z=5 and x=8,y=1,z=21 pass; a split count 2 satisfies the residue class but fails the exact nonnegativity condition. Degree-nine total weight becomes 976, so the weighted Plotkin denominator is nonpositive and this bound cannot simply be extended.

Validation: same-coordinator written residue/trace duality, square derivative, weighted Plotkin, point-count and complex character-filter proofs and hand arithmetic controls. No new executable scientific computation, randomized trials, actual p/B, independent reviewer, aggregate CI or target dispatch. GPT-6.2; exact build, effort, provider session ID and worker cap not exposed; no delegate or effort override interface, peak one coordinator. Run hash not recomputed. No changes to frozen contracts, containment/replay or standing. The general genus-130 realization, trigonal corank ceiling 31, coprime incidence bound and exceptional single-root orbit remain open.

Next: exploit the exact relation criterion on degree-nine or higher trace supports (where this weighted Plotkin bound ceases to apply), or bind a specified B and its unique normalized cubic character to the required mod-3 polynomial. Do not extrapolate uniform rank or independence. Obtain actual identity-bound geometry/full local module and independent review before any class-wide verdict. Keep draft; no merge requested.
