# Uniform bound on the middle-scroll signed character correction

LFD-ECC2K130-JACOBIAN. Written conditional theorem, no target computation or dispatch. The preceding complete middle count (deficient-V proof and archived replay) leaves a signed sum over monic V of degree 63 coprime to L=t^4+t. This iteration bounds the entire correction, including nonsquarefree V, without assuming signs cancel.

## Custody and scope

Research #523 prior 6a808878651e78aefddd1da6cee47e460ad1ea8f, base c480975d7b83d30c0636dcdfb4b0f159aafed122; ACTIVE claim a1d9499a204f2bc28b81d5b1ba6f525880666be2. Workspace #432 prior 44bfb1662a15b550bbdc5e3d628f270f61ce0bbd, claim a043929d72914be430612ec00094403fb163a95d. #165/#168/#173 and stale historical active #436/#474/#461 merged; live open PR search identifies #523 as the exact-lead draft. Root instructions main/head blob 16dce767a08cc83c1157f1f9f2465051ba118615; docs and session-log scoped instruction lookups 404 where returned. Main canonical blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01, branch canonical d511370563e18c3e93592058cae1ac3519cec4ae. Full-degree proof blob 3bfc0b6f52912f793744c94d91d55b0428af4628, deficient-V proof bfb5be010474997bff6b69feb4f10e59beaa719d, prior execution receipt adc8d6f66f63c1c69475d24aa163fe55a40f075c. Live knowledge/research-kb READMEs checked; dedicated KB/atlas retrieval not exposed. Local git ls-remote DNS failed; rustc/cargo/gh not on PATH. Connected branch writes. No frozen edits. Model GPT-6.2; exact build, thinking, session ID and worker cap unknown, no delegate/effort override, peak one coordinator. Run hash rh1-ff81d94ea8f923bf recomputed from run-hash/v1 unknown fields.

## 1. Local absolute bounds

Write Q=2^deg(p), and K_a for the character sum on units of F2[t]/p^a with primitive additive character chi induced by CRT, as established in the full-degree proof. P is a unit because deg(P)=131 and deg(V)=63. CRT gives K_V as a product of K_a.

For a=1, chi(x)=(-1)^Tr(c x) with c nonzero. Rescaling x gives the standard Kloosterman sum with parameter A=c^2 P !=0. Its absolute value is <=2 sqrt(Q) by Hasse: the projective elliptic cubic Y^2 Z+XYZ=X^3+A X Z^2 is smooth (affine x!=0 derivative in y is x; at x=y=0 derivative in x is A; at the unique infinity [0:1:0] derivative in Z is 1). Over each x!=0, y/x satisfies z^2+z=x+A/x, giving 1+(-1)^Tr(x+A/x) points. Including (0,0) and infinity yields #E=Q+1+K_1. This supplies the finite-field bound directly from the standard Hasse theorem, e.g. the equivalent classical Weil Kloosterman bound in Theorem 6.14 at https://file.cz123.top/5textbook/GRAPH/Brief_Introduction_to_Spectral_Graph_Theory.pdf#page=66 (web text checked; this proof does not depend on the secondary reference).

For a>=2 put k=floor(a/2), I=p^(a-k)/(p^a). I has Q^k elements and I^2=0. Sum over cosets b+I of units. Phase difference for shift y is chi(y(1+P/b^2)). Primitivity implies the annihilator of I for this pairing is p^k, so a coset contributes zero unless b^2=P mod p^k; otherwise its contribution has absolute value Q^k. Squaring in characteristic two is additive. If any solution exists modulo p^k, all solutions differ by the ideal p^ceil(k/2), so there are precisely Q^floor(k/2) of them (all units). Lifting these to modulo p^(a-k) multiplies their number by Q^(a-2k). Thus
    |K_a| <= Q^(a-k+floor(k/2)) = Q^(a-ceil(k/2)).
This holds even when P' vanishes modulo p, and also when all cosets cancel. For a=2,3,4,5 the exponent is 1,2,3,4. For a>=5, ceil(k/2)>=(a-1)/4>=a/5; the smaller a satisfy the same inequality directly. Hence |K_a|<=Q^(4a/5) for every a>=2. No squarefree assumption or derivative exclusion needed.

## 2. Global aggregate bound

Every monic V has unique factorization V=U W where U is the product of the primes appearing to exponent exactly one, and W is squareful (every positive exponent >=2). Write m=deg U, s=deg W, m+s=n=63. U,W are coprime. Dropping coprimality, the L condition, and the squarefree condition on U only increases the positive majorant. The local bounds give |K_V|<=2^omega(U) 2^(m/2+4s/5).

For monic U degree m, sum 2^omega(U) <= sum d(U)=(m+1)2^m by counting ordered monic factor pairs in every degree split. Each squareful W is uniquely A_0^2 B_0^3 with B_0 squarefree: an even exponent is 2e and an odd exponent >=3 is 2e+3. For fixed j=deg B_0, counting all monic pairs rather than imposing squarefreeness bounds the number by 2^((s-3j)/2+j)=2^(s/2-j/2) whenever s-3j is nonnegative even. Therefore the number of squareful W degree s is strictly below 4*2^(s/2), since 2^(-1/2)<3/4. Includes W=1 and correctly overcounts missing degrees.

Summing over s and dropping exclusions gives
    sum_{deg V=n, (V,L)=1} |K_V|
    < 4 sum_{s=0}^n (n-s+1) 2^(3(n-s)/2 +13s/10)
    <= 4(n+1) 2^(3n/2) sum_{s=0}^n 2^(-s/5)
    < 32(n+1) 2^(3n/2).
Here 2^(-1/5)<7/8 follows from 2*7^5>8^5 (33614>32768). These are uniform finite upper bounds, not a statistical estimate.

Let M(P)=2^65(sum_{j=0}^{63} W_j+2W_62) denote the inherited product/main term of the complete middle-scroll count. Its exact correction is 4 sum sigma(V)K_V with |sigma|=1. The full marked determinant fiber has size 9*2^131. At n=63 the preceding inequality implies
    |T_middle(P)-M(P)|/(9*2^131)
    < (8192/9) 2^(-73/2) < 2^(-26).
Indeed 8192/9<1024 and 10-36.5=-26.5. The bound is independent of P, including exceptional repeated factors. It bounds the difference in marked-table survival fractions, not the difference relative to the surviving population and not the count of distinct curves. No new geometric obstruction follows.

## 3. Matched written controls and limitations

For the previously archived degree-three V=t^3+t+1, P mod V=1, K=3, and Q=8 gives 3<=2 sqrt(8). The archived exact counts 72 and 40 versus main terms 84 and 28 have corrections -12 and +12, both compatible with the absolute (not signed) bound. At a=2 the coset calculation has one root modulo p and one surviving coset, giving |K_2|=Q; at a=3 there are Q lifted cosets of Q elements, giving <=Q^2. At a=4 with P'=1 the previous stationary-phase criterion implies zero (negative control); with P=1 mod p^4 there are Q roots modulo p^2, consistent with the Q^3 bound, without asserting nonzero K. Squareful degree zero has only 1; degree one has none; degree two has the two squares of monic linears; degree three has the two cubes. The factor-pair count at m=0,1 is 1,4 respectively and agrees with the divisor count. These checks are written arithmetic and prior control reconciliation, not newly executed Rust or independent review.

## Open threads

Next: pinned deterministic Rust small-ring stationary-phase and squareful count controls, including a=2,3 and derivative-zero/nonzero cases, then balanced H=0,1 conditional count. Independent review of inherited geometry and this bound, aggregate CI, target tuple, finite branch/higher profile and integer Weil checks all remain open. No standing promotion or claim of genus-130 nonexistence; no target dispatch. Keep draft.
