# Direct sign resolvent: adjacent-degree trace-code certificate

Lead LFD-ECC2K130-JACOBIAN. Conditional mathematical advance in the exceptional ordinary quadratic-resolvent branch profile (1,131), not a class-wide Jacobian exclusion. Written proof and same-coordinator checks.

## Custody

Dedicated draft #523, branch research/jacobian-signature-receipt-20261210. Predecessor ea204ff01f26679014e5f662bf9d223c0aff124a; ACTIVE-only tracking claim 678000e19eb209b183ca75b557b71cda3f9c6b9f. Prior difference-cover proof blob 7be4ab80c715e6458529fa82ef1fdf5db774b3aa; canonical predecessor 564ac5add778464187ddf832aecb840a0c946c75. Live main base c480975d7b83d30c0636dcdfb4b0f159aafed122, root AGENTS on main and branch 16dce767a08cc83c1157f1f9f2465051ba118615, goal brief 3a3e94b050f1960a7ea721aea729f582f8885dfd. Historical #165/#168/#173 merged, exact open lead search returned #523; current bounded writer released before claim. Workspace #432 predecessor 5bd4a6513cfc7acb5becd5ca0c8d7a5f2c1db92b and previous index dd5418a50e8cc256c3c430ab628224543e21d5c5. Workspace root AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57. Dedicated KB/atlas tools not exposed; exact GitHub fallback search in knowledge, research-kb and crypto-autoresearcher returned zero results, not evidence of absence. No new target dispatch or frozen changes.

## 1. New uniform labeled identity certificate

For each monic irreducible p of degree 131 over F2, let the binary parameters be b in F2 and deg r<131, as in y^2+y=t+b+r/p. For each finite monic irreducible q of exact degree 15 or 16, use the linear part L_q=Tr_q(b+r/p). There are 2182 degree-15 places: (32768-32-8+2)/15. There are 4080 degree-16 places: (65536-256)/16. Claim: the combined binary linear map is injective and its code is [6262,132,d_min>=443], for EVERY fixed p. This is not an exact minimum-distance evaluation.

For r nonzero, the difference cover D: z^2+z=b+r/p is geometrically connected and has genus 130 (131 simple poles with different 2; no infinity pole). It has no rational branch point over F_(2^m) for m=1,15,16, because 131 divides none of these degrees. Let z_i, i=1,...,260, be normalized complex Frobenius eigenvalues of D, all of modulus one by the Weil theorem, and write S_m=sum_i z_i^m=(2^m+1-#D(F_(2^m)))/2^(m/2). These sums are real; S_-1=S_1.

Denote exact-degree sign weights by x=W_15, y=W_16. The remaining rational base points over F_(2^15) belong to the union of F_(2^3) and F_(2^5), plus infinity, at most 39 points. Over F_(2^16) the remaining finite base points lie in F_(2^8), plus infinity, at most 257 points. The sign at a proper-degree base point can differ from its original sign after extension; we only bound its contribution, never assume equality. The exact count is 2*(2^m+1-m W_m-e_m), where e_m counts the negative signs on these remaining base points. Consequently

 S_15 <= (-32691+30x)/sqrt(32768),
 S_16 <= (-65023+32y)/256,
 S_1 <= 3/sqrt(2).

Unlike the separate Hasse-Weil bounds at degrees 15 and 16, a cross-degree constraint is informative. Since z_i^15+z_i^(-1)=z_i^(-1)(z_i^16+1), Cauchy-Schwarz gives

 |S_15+S_1|^2 <= 260 sum_i |z_i^16+1|^2 = 520*(260+S_16).

The upper bound on S_15+S_1 is (-32307+30x)/sqrt(32768). If x+y<=442 then x<=442, so this is negative. Squaring its negative lower bound on absolute value and substituting the bound for S_16 gives the necessary integer inequality

 (32307-30x)^2 <= 66560*(1537+32y).

But for y<=442-x the left minus right is at least

 32307^2 - 66560*(1537+32*442)
 + (66560*32-2*32307*30)*x + 900*x^2
 = 14889 + 191500*x + 900*x^2 > 0.

Contradiction. Hence x+y>=443. For the constant case r=0,b=1, degree 15 bits are all one and degree 16 bits all zero, weight 2182; r=0,b=0 is zero. Do not apply the genus-130 connected-cover argument to these constant cases. This proves the claimed minimum-distance lower bound and injectivity for all p.

## 2. Consequences and boundary

The affine sign vector (add the known Tr_q(t) translation) uniquely determines a marked model if consistent. Any 5820 labeled coordinates of the combined exact-degree 15 and 16 set suffice for uniqueness: 6262-5820=442 erasures. Unique recovery holds when 2e+s<443 for e errors and s erasures. The all-coordinate error radius is 221. Compared with the prior degree-17-only certificate [7710,132,d>=1087], this reduces the maximum extension degree by one, the full row count by 1448, and the guaranteed arbitrary labeled-coordinate requirement from 6624 to 5820 (804 fewer). It sacrifices the prior 543-error radius, and is not a measured speedup. Both certificates remain valid. The same exact trace-matrix elimination applies to the new set, with no specific universal 132-pivot subset asserted.

The inequality is also a constraint on the joint distance profile between any two distinct marked models with unequal r: whenever x<32307/30, their differences must satisfy the displayed quadratic inequality. The equality-of-r constant twist is an explicit separate case. Point counts of a single model give weights of its affine sign vector, not the difference weights between two models. This certificate alone cannot bound the survivor count from the target count-only modulo-three information or exclude the exceptional resolvent. In particular do not replace point-count weights by labeled evaluations.

## 3. Matched checks and limits

- Boundary integer checks executed with bash arithmetic: 32307^2=1043742249; 66560*(1537+32*441)=1041597440; at 442 it is 1043727360, leaving exactly 14889; linear coefficient 191500. At 443 and x=0 the necessary inequality is no longer contradicted (not an existence assertion).
- Separate Hasse-Weil bounds at degree 16 allow all-split (2^16+1+260*256=132097 >131074), so independent single-degree arguments do not imply injectivity here. The adjacent-degree Cauchy-Schwarz uses the same eigenvalues at all three extension degrees.
- The degree-even-only map cannot distinguish the constant twist b; degree 15 supplies that distinction. The prior degree-17 distance does not transfer unchanged to the shorter code.
- Written same-coordinator check of pole genus, proper-subfield counts, normalized trace signs, Cauchy-Schwarz identity and integer boundary. No new Rust or executable finite-field/geometry experiment, no specified p/B, no independent reviewer, no aggregate CI and no target dispatch. rustc/cargo/gh not on PATH; connected GitHub branch publication used. Model GPT-6.2; exact version, thinking level, provider session ID and concurrency cap not exposed; peak one coordinator, no delegation or effort override interface. Run hash rh1-ff81d94ea8f923bf recomputed with printf/sha256sum on frozen run-hash/v1 text. No randomized inputs or frozen changes; standing unchanged.

Next: derive a bound for the intersection of the conditioned trace-code coset with prescribed count-only weight classes (or specify actual p and obtain authorized pinned Rust matrix replay). The adjacent-degree inequality is a pairwise distance constraint, not a weight enumerator. Coprime incidence <131, actual identity-bound geometry/full local module, independent review, and general Jacobian realization remain open. Keep draft; no merge requested.
