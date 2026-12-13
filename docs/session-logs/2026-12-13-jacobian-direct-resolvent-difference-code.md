# Direct sign resolvent: uniform degree-17 trace-code injectivity

Lead LFD-ECC2K130-JACOBIAN, 2026-12-13 UTC. Written conditional certificate for the exceptional ordinary quadratic sign resolvent with branch degrees (1,131). No class-wide Jacobian verdict.

## Custody and scope

Dedicated open draft #523, branch research/jacobian-signature-receipt-20261210. Live predecessor d37942b0d24855e8b845fcb1e7bd23dc77da0830, tracking claim e846fd1d6712fc584011ed86dbb758e0f8eee965. Previous trace-dual proof blob 72f5dec6d6cca17c08db77eef23cc93c649db0b9 and canonical blob dad6e6d72ee94dc8bd2edf9a5ffb5bf9e2b967c3. Main canonical 969c27251551f75bcf1c494cf0d72c4b5fc42a01, main ACTIVE 1e2f616d4f6df346c1d81f85dfeeb5409dd9860b, root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd. Scoped docs and session-logs AGENTS 404. Historical #165/#168/#173 merged; exact open PR search returned #523. Current lead and workspace #432 markers were released before this claim. Dedicated KB/lead-atlas tools not exposed; exact GitHub fallback search across knowledge, research-kb and crypto-autoresearcher returned no matches (not an absence certificate). No frozen changes, target dispatch or claim-standing change.

## 1. A degree-nine rank floor even though the full weighted Plotkin bound fails

Inherit the previous trace-dual theorem: for the marked model y^2+y=t+b+r/p with p monic irreducible degree 131, deg r<131, a nonzero relation on trace-bit linear parts has squarefree support product Q of even degree at least 264, with p dividing Q'. Through degree eight there are 71 bits of total weight 472; degree nine adds 56 bits of weight 9 each (total 127 bits, weight 976).

Restrict to all 71 earlier bits and any five of the degree-nine bits. This is a 76-bit map with total weight 517, not a claim about all 127 bits being independent. For M words in its binary dependency code, the pairwise weighted distance bound yields 264 M(M-1)/2 <= 517 M^2/4, hence M<=528/11=48. As M is a power of two, M<=32; dependency dimension <=5. Therefore the full map through degree nine has rank >=71. This improves the inherited rank floor of 68, without a generic-rank assumption or a new sieve survival fraction.

Control: taking six degree-nine bits instead gives total weight 526 and M<=264, permitting dimension eight and yielding only rank >=69; the bound on the full weight 976 is vacuous. This is shortening the dependency code, not puncturing it (which could destroy the minimum distance).

## 2. A uniform injective high-degree sign code

Fix p as above. For each finite monic irreducible q of exact degree 17, define
  L_q(b,r)=Tr_{F_(2^17)/F2}(b+r(t)/p(t) mod q).
This is the linear part of the sign vector; the known additive translation is Tr_q(t). The code is independent of the choice of root of each q. There are (2^17-2)/17=7710 coordinates. No q equals p. Claim: the linear map from the 132-dimensional binary space of (b,r) is injective for EVERY p, and its image has Hamming minimum distance at least 1087.

Proof. For r nonzero, the function b+r/p has a simple pole at each of the 131 geometric roots of p (since deg r<131 and p irreducible), no other poles, and value b at infinity. Its Artin-Schreier double cover D: z^2+z=b+r/p is geometrically connected: a function of the form h^2+h cannot have a simple pole. Each simple pole has different exponent 2; Riemann-Hurwitz gives 2g(D)-2=2(-2)+262=258, hence g(D)=130. This is a DIFFERENCE cover, not the genus-131 resolvent itself; the common t term cancels, so infinity is unramified.

Work over k=F_(2^17). No branch root of p lies in k since gcd(17,131)=1. Every base rational place has two rational points above it iff the trace is zero, none otherwise. Because 17 is prime, the finite base points partition into the two F2 points and the degree-17 orbits. Include infinity as a third rational base point. If W is the Hamming weight among the 7710 degree-17 sign bits, and e is the number of negative signs at the three rational places, 0<=e<=3 (their traces agree with those over F2 since 17 is odd), then exactly
  #D(k)=2(131073-17W-e).
Hasse-Weil gives |#D(k)-131073|<=floor(260 sqrt(131072))=94130. The floor is certified by 94130^2=8860456900 < 67600*131072=8860467200 < 94131^2=8860645161. Consequently 17W+e >= ceil((131073-94130)/2)=18472 and 17W>=18469, yielding W>=1087. Applying the same argument to the constant twist b+1 (all degree-17 signs complement because 17 is odd) gives W<=7710-1087=6623 whenever r is nonzero.

For r=0,b=1, all 7710 bits are one; for r=0,b=0, all bits are zero. These constant cases are checked directly, not by Hasse-Weil on a possibly disconnected curve. Thus the kernel is zero and the binary linear image is a [7710,132,d>=1087] code; distances between distinct marked sign vectors obey the same bound, since t cancels. No claim of exact minimum distance.

## 3. Exact reconstruction and error/erasure certificate

For fixed p the complete degree-17 sign vector determines at most one (b,r). Moreover any 6624 of those labeled coordinates suffice for uniqueness (at most 1086 erasures), and if at most 543 coordinates of a full vector are wrong there is at most one marked model within that radius. More generally 2 errors + erasures <1087 is a sufficient uniqueness condition, not a decoder runtime claim. These are deterministic consequences of the proven distance, not probabilistic estimates.

A concrete reconstruction certificate: choose the columns corresponding to b and r=t^i, 0<=i<131. For each supplied q, reduce p modulo q, invert it, compute the field traces of its products with t^i, and subtract the known trace of t from the supplied bit. Binary elimination gives the unique candidate if consistent; independently verify all supplied rows and r!=0 for the required branch profile. Full rank guarantees a 132-row pivot subset exists for every p, but no universal specific pivot subset is asserted. A vector outside the affine code is rejected. The target's Weil and cubic-character tests remain separate.

Crucial limitation: a point count determines a weighted number of signs, not the labeled vector. The code bound does not alone give a count of models with that weight, eliminate the exceptional branch profile, or solve the degree-nine sign sieve. It gives an exact high-degree identity-binding and rejection interface if a concrete p and labeled sign evaluations are available.

## 4. Matched controls and next obligation

Hand arithmetic controls: W=1086 even with e=3 gives 17W+e=18465, forcing #D(k)=225216>225203, impossible. W=1087,e=0 gives #D(k)=225188, within the upper bound (not asserted realizable). Complement gives the corresponding upper boundary. Constant b=1 gives all ones at odd degree 17, but all zeros at even degree 16; hence an even-only code cannot reconstruct b. At degree 15 the elementary Hasse-Weil bound does not force a positive distance by this argument; at degree 16 it also fails for nonzero r (260*256=66560>65536). No extrapolation to full rank at degree nine or earlier.

Validation: same-coordinator written weighted-code, Artin-Schreier ramification, point-count, Hasse-Weil and distance/erasure proofs with hand arithmetic and matched positive/negative boundary controls. No new executable scientific computation, random trials, concrete p/B, cubic character, target geometry, independent scientific review, aggregate CI or target dispatch. Model GPT-6.2; exact version, thinking effort, provider session ID and worker cap not exposed; no effort override or delegate interface, peak one coordinator. No run hash execution here. No changes to frozen contracts or standing.

Next: use the exact degree-17 trace matrix on a specified branch p with a pinned Rust reconstruction/verification certificate if authorized, or derive a uniform weight-enumerator obstruction from the low-degree conditioned affine fibers and the high-degree code; do not treat count-only signs as labeled data or assume uniform weight residues. Coprime incidence <131, actual identity-bound geometry/full local module, independent review and general realization remain open. Keep draft; no merge requested.
