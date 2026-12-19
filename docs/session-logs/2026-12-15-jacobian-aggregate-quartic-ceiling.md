# Uniform aggregate cubic-plus-quartic ceiling from mandatory split and inert places

LFD-ECC2K130-JACOBIAN, 2026-12-15 UTC. Conditional written theorem for the widest (64,68) marked-table fixed-determinant model only. No full Weil match, curve construction, or class-wide obstruction.

## Custody and choices

Research draft #523 at predecessor 0efe51dc184f04edef76142257fc35b7dbf9d059, tracking claim cfa02644c870ffe43bb36e2d817028e702292b26, live main base c480975d7b83d30c0636dcdfb4b0f159aafed122. #165/#168/#173 verified merged; exact-lead search returned #523 as sole open successor; stale #474/#436/#461 verified merged. Research root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 on main and branch; docs and docs/session-logs scoped AGENTS returned 404. Previous branch ACTIVE bd2d904dfb0b7434880ba9e1d992e675f486b890, bounded writer released before claim. Workspace #432 at 49fba757d2980fecbe19b2deb6e7fadcda63b89f, claim 8e543f2abb48a577d05713bb870cebf7bb7ee1ae, base 1c1166fd3a1bad5e3e086aca791dfe57375112e3; branch AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57, results scoped AGENTS 404. Router 60de984b7fbd18fef83409ebda94f9564abc01e4, knowledge README 4940005baa03a770032dbb82d131a17548a83831 and research-kb README 94edb76b4993a96d20c02509fd8db0a98644c832 read; exact-lead search across those repositories and crypto-autoresearcher returned no hits. Dedicated KB/atlas retrieval not exposed, not a comprehensive novelty search. Local git ls-remote failed DNS (exit 128); rustc/cargo/gh not on PATH. Connected isolated branch publication. Chose an additional written aggregate ceiling instead of claiming the previous cubic aggregate executable qualification had happened; that qualification remains open. No frozen experiment edits, randomized experiment, or target dispatch.

Inputs at predecessor: exact low aggregate 27d09644445d6c0d28651dc0ffece8524a2ce455, cubic aggregate 9fff52faa827d6647634c9194375d55258923978, quartic profile 34f88dac7e83131b05477ce17900866f13f8f8f5 and executed local quartic receipt 232b6f3cbf22e1ba783199cc075b028be0f99471. All are inherited premises; no independence between actual fiber types is used.

## 1. Weighted five-place residue law

Extend the preceding squarefree modulus from L*q1*q2 (degree 10, L=t^4+t and q1,q2 the two irreducible cubics) to M=L*q1*q2*r1*r2*r3 (degree 22, r_i all three irreducible quartics). The same totient-weighted residue lemma applies with per-residue error at most 23, including repeated V and all short degrees. For any g of the five residues with 0<=g<=1, the sum W_j(g) over monic V of degree j coprime to L, with weights f(V)N(V), is (8/27)*2^j E[g]+epsilon, |epsilon|<=23*5*8^2*16^3=30,146,560. Indeed the CRT product weights and each factor (1-2^(-2d)) in the Euler constant normalize exactly as before. The three unit L residues have total N weight 5. The cubic factors retain the mass 1/9 at zero and 8/63 at each nonzero residue. At a quartic, raw weight at zero is 15/16 and at each nonzero residue is 1, total 255/16, so zero mass is 1/17 and each nonzero mass 16/255. This product law is an approximation only to the weighted residue sums, with the stated absolute error; it is NOT a law of actual conditioned splitting events.

For any fixed determinant P (nonzero at all these primes), the quartic constant c=P/V^2 is a cube for exactly five of the 15 nonzero V residues, since squaring and division by P are permutations of F16*. Thus the main-law masses of the three categories (V=0, c cube, c noncube) are (1/17,16/51,32/51), uniform in P. Let A be the event all three quartic residues have nonzero V and cube c; let Z be the event all three V residues are zero. Their main-law probabilities are a=(16/51)^3 and z=(1/17)^3 respectively. They are disjoint and independent of the cubic-residue variables under the *main law*, not under the actual marked-table distribution.

## 2. Pointwise joint upper envelopes

Fix the first column and low-passing jets. By the earlier cubic aggregate proof, the cubic-pair fraction in delta=0 is at most u0=(3+e)/8, where e is the equal-polar indicator (including both zero). In delta=1 it is at most u1=(1+a1*a2)/4 with ai the nonnegative Walsh magnitude envelopes (ai=1 at zero, half on trace-one nonzero, zero otherwise). These bounds are pointwise, not only average. The mandatory quartic profile contains one split and one inert fiber.

On A, each quartic has only ONE unrestricted split residue among 16. In delta=0, the eight common lifts map injectively to each quartic (affine hyperplane), so at most one split lift per place. The number of lifts with *at least one* split is at most three, even when all three split events are correlated. Hence the passing fraction is <=3/8. In delta=1, the 32 common lifts map two-to-one onto each quartic, so at most two split lifts per place, yielding <=6/32=3/16. These are upper bounds and do not assert any of the union members pass the other gates.

On Z, there is no inert fiber at any of the three places; no common lift passes. Everywhere else the original cubic bound remains valid. Define v0=(1-1_Z)u0-1_A*e/8 and v1=(1-1_Z)u1-1_A*(u1-3/16). These are nonnegative, <=1, and are pointwise upper bounds for the joint cubic-and-quartic survival fractions; on A they equal 3/8 and 3/16 respectively. In particular these bounds do not multiply any measured or hypothesized splitting survival probabilities.

## 3. Aggregate theorem and explicit error

Let T34 count low/infinity passing marked tables which additionally satisfy both cubic transpositions and the exact quartic profile. Let F=9*2^131 and T_low as before. From the previous low aggregate derivation,
 T34 <= 2^68 [sum_(j=0..60) W_j(v0) + 2 W_59(v1)].
The main-law expectations U0=E[u0]=443/1134 and U1=E[u1]=2249/7938 are inherited. E[e]=71/567. Therefore
 E[v0]=(1-z) U0-a*(71/4536),
 E[v1]=(1-z) U1-a*(U1-3/16).
The combined leading envelope U=(2 E[v0]+E[v1])/3 is explicitly
 U=(1-1/17^3)*(313/882) - (16/51)^3 * [ 2*(71/4536) + 2249/7938 - 3/16 ]/3.
All subtracted terms are positive. This is strictly below the previous 313/882 ceiling, approximately 35.35%, with no new lower bound.

As in the preceding cubic proof, the aggregate absolute error inside the factor 2^68 is at most 63*30,146,560+1=1,899,233,281 (the extra unit covers replacing 2^61-1 with 2^61). Dividing by F gives an error <2^-35 since 1,899,233,281 <9*2^28. Thus T34/F < U/81+2^-35. The inherited |T_low/F-1/81|<2^-54 then gives
 0 <= T34/T_low < U + 2^-28.
For the ratio, U<1 and (2^-35+2^-54)/(1/81-2^-54)<2^-28; equivalently 81*(1+2^-19+2^-26)<128. This is a uniform ceiling on *marked tables* with fixed irreducible degree-131 P in the widest scroll, conditional on the earlier local/low aggregate theorems. It is not a lower bound, not an exact count of curves, and is not a general Jacobian nonexistence proof. The three other mixed-category possibilities and higher-degree/full integer Weil matching are not resolved by this estimate.

## 4. Matched written checks and limits

All-cube control: each local split set is of size at most 1 among eight, or exactly 2 among 32; the worst union contains at most 3 or 6, even if disjoint. Identical split sets only decrease the union. All-zero control: no inert place, so v0=v1=0. Mixed-column control: e=0 gives u0=3/8 and no all-cube decrement in delta=0; e=1 gives u0=1/2 and decrement 1/8. In delta=1 the smallest cubic bound 1/4 still exceeds 3/16. Probability checks: 1/17+16/51+32/51=1; A and Z are disjoint. A single place cannot have both cube and zero classification. Main-law factorization is used only to integrate the envelopes. These are same-coordinator written controls and arithmetic bounds, not fresh executable checks or independent review.

Next: qualify the previous cubic aggregate residue estimates with pinned Rust 1.85.1 small-degree direct enumeration (including repeated V and equal/unequal radical controls), then verify the extended degree-22 law and refine mixed-category joint bounds; full fixed-P direct enumeration and actual Weil matching remain separately open. No actual target tuple, aggregate CI, standing change, or independent scientific review. Model GPT-6.2, exact build/effort/provider session ID/concurrency cap not exposed; one coordinator, zero delegates. Run hash not recomputed. General realization open; keep draft.
