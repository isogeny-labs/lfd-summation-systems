# Direct sign resolvent: joint trace-weight sieve averaged over branch polynomials

Lead LFD-ECC2K130-JACOBIAN. Conditional written result for the exceptional ordinary quadratic resolvent branch profile (1,131). Not a per-polynomial universal exclusion or general Jacobian verdict.

## Custody and question

Draft #523, branch research/jacobian-signature-receipt-20261210, predecessor b0e9a1fcfa0dc2a30d3bcaa8b28633d879c9e545, ACTIVE-only claim b4435498e43f17a4d840be418e1e4b18d104846e. Live main c480975d7b83d30c0636dcdfb4b0f159aafed122, canonical main blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01. AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; goal brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; docs/scoped AGENTS lookup 404. Historical #165/#168/#173 merged; exact open-lead query returns #523. Prior proof blobs: unique torsor 87d4b9059ca83d675a3d16308908b20c49d86fb7, trace dual 72f5dec6d6cca17c08db77eef23cc93c649db0b9, conditioned weights 5178c37499cc3d6023fd5707bac6ab7d12899757. Workspace #432 predecessor cf75eb2081f870b7a80359d862dfea25dc05892f, tracking 4a762208e75788df216e2ecd7041e17f2f621e27, index 816bff2caa4622e71a017e4b84c2cf28304d7518; workspace AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57. Org-wide live search returns default-branch LFD source records; dedicated research-KB/atlas interface not exposed, no absence claim. No frozen changes or target dispatch.

Question: can the two necessary sign filters be combined without assuming independence or asserting a uniform bound for each fixed branch polynomial? Answer: a deterministic aggregate bound over all branch polynomials, plus a quantified exceptional set. Inherit the reduced marked model y^2+y=t+b+r/p, p monic irreducible of prime degree 131, deg r<131, b in F2. Prior constraints force r nonzero. The degree <=7 trace coordinates (41 bits, weighted length 232) are independent for every p and the exact number of low-degree survivors is C7=10773*87381*2^91, independent of p. Required split weights at degrees 8 and 9 are subsets of residues 2 and 0 modulo 3 respectively; weight 2 at degree 8 is forbidden.

## 1. Count the branch polynomials admitting a given relation

Let P be the set of all monic irreducibles of degree 131; its size M=(2^131-2)/131 > 2^123. Fix a nonempty binary support on distinct finite places of degree <=9, and let Q be their squarefree product. The inherited residue-dual criterion says this is a relation on the linear (b,r) trace map exactly if deg Q is even and p divides Q'. Since Q is nonconstant squarefree in characteristic two, Q' is nonzero and is a square, say W^2. Thus p must divide W. The total weighted length through degree 9 is 976, so deg W <=487 and at most floor(487/131)=3 distinct p in P can admit any one such support. This bound is independent of the sign translation t and of the chosen conditioning values. For supports through degree 8 only, weighted length 472 gives deg W<=235, hence at most one p. Because exactly half the 71-bit subsets have even total degree (there are odd-degree coordinates), at most 2^70 distinct p can have a nonzero relation through degree 8, giving exceptional fraction <2^-53. Outside this set the degree-8 conditional signs are fully independent, an exact assertion about rank, not about individual point-count feasibility.

## 2. Joint cube-root moment bounds with arbitrary conditioning

Fix any p and any labeled degree <=7 sign vector u. Uniform parameter pairs in this fiber induce a uniform affine space in the next coordinates. For a nonempty active block J among degree 8 only, degree 9 only, and both, let n=30,56,86 respectively, and H_p,J be the binary dual of its conditional affine direction space. A word h in H_p,J lifts to a linear dependence supported on the 41 base coordinates and h. This follows by annihilating the kernel of the base map; the lift is unique because the base map is surjective. In particular h=0 has only the zero lift.

For split-bit weights X8,X9 and primitive cube root omega, consider F_jk=E[omega^(j X8+k X9)] on this fiber, (j,k) nonzero in {0,1,2}^2; J is its active block set. Each active coordinate has Fourier magnitudes |1+omega^j|=1 and |1-omega^j|=sqrt(3) (also for exponent 2). Binary Fourier expansion of the affine fiber therefore gives

|F_jk| <= 2^-n + A_p,J,
A_p,J = 2^-n sum_{h in H_p,J, h nonzero} (sqrt(3))^wt(h).

This bound does not depend on u; split versus inert bits is just a translation. For each nonzero h there are at most 2^41 base supports, and each combined support occurs for at most three p by section 1. Summing over all p and all h first (finite sums, no probability independence premise) yields

(1/M) sum_p A_p,J <= (3*2^41/M) * 2^-n * ((1+sqrt(3))^n-1)
 < (3*2^41/M)*(11/8)^n < 2^-40,

using sqrt(3)<7/4, n<=86, M>2^123, (11/8)^86<2^40. No cancellation or random-code model is invoked.

The joint root-of-unity filter for (X8,X9) congruent to (2,0) mod 3 is

Pr = (1/9) sum_{j,k=0}^2 omega^(-2j) F_jk.

The nontrivial terms split as two degree-8, two degree-9 and four mixed. Thus for each p and arbitrary u the absolute difference from 1/9 is bounded by

B0 + R_p,
B0=(2*2^-30+2*2^-56+4*2^-86)/9,
R_p=(2*A_p,8+2*A_p,9+4*A_p,89)/9.

The average R_p is <2^-40, and B0+2^-40<2^-31. This is a two-sided aggregate bound on the residue-only filter, not on the more restrictive exact allowed-weight event. It holds even if a different u is selected for every p, since the bound is independent of u. It also holds after averaging over all admissible u within each p. In particular the number of marked parameter triples (p,b,r) passing all necessary sign-only tests through degree 9 is strictly less than

M * C7 * (1/9 + 2^-31).

Compared with the exact degree-six count M*10773*2^109, this is more than a 27-fold aggregate reduction, using 87381=(2^18-1)/3 and the exact inequality checked below. This counts marked models over the fixed base coordinate, not unmarked curves, actual cubic characters or Jacobian realizations. It is not a runtime measurement. Prior uniform per-p degree-8 bound <26/75 remains valid; we have not multiplied the previous differently conditioned bounds.

## 3. Quantified exceptional p and controls

Define the exceptional set E={p:R_p>=2^-20}. By the deterministic sum bound, |E|/M<2^-20. For every p outside E and every low-degree sign fiber, the joint residue probability differs from 1/9 by <2^-20+B0 <2^-20+2^-31. In particular this is an almost-all-p bound, not a statement about every p or the p of a hypothetical target. A target could lie in E or survive outside E. The full rank result through degree 8 does not imply full rank through degree 9. This work does not determine the weight distribution for a specified exceptional p, the required mod-3 Weil polynomial, or existence of an appropriate cubic quotient.

Matched written controls: the zero support must be excluded from the finite p-divisor count because Q'=0 for Q=1; its contribution is exactly the independent-binomial term. For nonempty squarefree Q, Q'=0 is impossible (otherwise Q is a square). A parity-even support alone need not be a relation (Q=t(t+1) has Q'=1). The degree-8 support of weight 2 passes the residue test but violates exact cubic fiber nonnegativity, so the upper bound is not an equality for the real filter. The inactive block coordinates have zero Fourier support; including their arbitrary supports in the mixed-moment sum would overcount the character formula. For a full-rank active fiber H={0}, all A vanish and the formula reduces to independent binomial moments. For a deficient fiber the absolute-value sum remains valid even with affine phases aligned. Reusing the old separate conditional bounds as a product remains invalid.

Executed exact integer arithmetic assertions (connector JavaScript BigInt, not a finite-field experiment; no scientific computation performed):
```js
const P=((1n<<131n)-2n)/131n;
const checks=[
 ((1n<<131n)-2n)%131n===0n,
 P>(1n<<123n),
 11n**86n < (1n<<40n)*8n**86n,
 [30n,56n,86n].every(n=>3n*(1n<<41n)*11n**n*(1n<<40n)<P*8n**n),
 2n*(1n<<56n)+2n*(1n<<30n)+4n+8n*(1n<<46n)<9n*(1n<<55n),
 27n*87381n*((1n<<31n)+9n)<9n*(1n<<49n),
 (1n<<70n)*(1n<<53n)<P
];
if(!checks.every(Boolean)) throw Error("arithmetic control failed");
```
All seven checks passed; M=20780602560057310745854937858428593066. Written proof checked by same coordinator only. No Rust/cargo/gh on local PATH; no executable finite-field science, randomized experiment, concrete p/B, independent reviewer, aggregate CI or target dispatch. Model GPT-6.2, exact build/reasoning effort/provider session ID/worker cap unknown; no delegation or effort override exposed, peak one coordinator. Run hash rh1-ff81d94ea8f923bf recomputed via printf/sha256sum over run-hash/v1, model=gpt-6.2, version=unknown, thinking=unknown. Standing and all frozen contracts unchanged.

Next: seek a uniform per-p joint bound by controlling the exceptional derivative-factor family, or extend the aggregate argument to additional degree blocks until its support-count bound becomes vacuous. Prefer a specified p/B and exact mod-3 polynomial plus unique cubic character when available. The coprime incidence <131, actual identity-bound geometry/full local module, independent review and general realization remain open. Keep draft; no merge requested.
