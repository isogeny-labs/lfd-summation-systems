# Aggregate exact low-place and infinity count in the widest fixed-determinant scroll box

LFD-ECC2K130-JACOBIAN, 2026-12-13 UTC. Written conditional counting theorem, not a count of curves, target construction, or general nonexistence result.

## Custody and scope
Live sole exact-lead draft #523, branch research/jacobian-signature-receipt-20261210, previous head c15e8e28e2bd0032cac779f902024f751c35d2d1, base c480975d7b83d30c0636dcdfb4b0f159aafed122; #165/#168/#173 merged. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, scoped docs/session-logs AGENTS absent (404); goal_brief and main ACTIVE read, prior bounded writer released. ACTIVE-only claim 434cc3f7aed95f0644be200ac76efd1206da2712. Workspace #432 prior head 80efd84de24533665a5ce2dd31ebfe8db329b796, claim e10fbf24cf3cfdf295459c8b238257a27a277f6d; root AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57, docs and results scoped AGENTS 404. Previous fixed-det fiber proof blob c09f8724cbfe184786fac21ca7ef3411dce2bb7f, joint infinity proof blob 8926467562cf4d9e5d1554536f59cbdc18dbb1cc, canonical blob df482847693d6e20f0d045b465ad7247980ef072. Read live knowledge and research-kb READMEs (4940005baa03a770032dbb82d131a17548a83831 and 5fe9157330e77dd0cecf18aa7a2b2d8e761f); exact-lead code searches returned no hits in those repositories. Dedicated KB/atlas tools not exposed, workspace atlas path 404; this is not exhaustive prior-art coverage. Local git ls-remote failed DNS resolution, rustc absent. Connected isolated branches used; frozen controls unchanged.

## 1. Exact aggregate reduction to polynomial totients
Use the preceding fixed-P and joint-infinity theorems, within the (n,m)=(64,68) scroll box only. Write r=2n-m=60, k=2(m-n)=8, L=t(t+1)q, q=t^2+t+1. P is any fixed irreducible degree-131 binary polynomial. The conditional finite inert count requires V a unit mod L. Define a_* in F4* uniquely by a_*^2=P mod q. Set N(V)=3 if V mod q=a_*, and 1 otherwise, for V coprime to L. Let f(V)=phi(V)/2^deg V, where phi(V) counts units mod V and f(1)=1. Define
    W_j = sum_{V monic, deg V=j, gcd(V,L)=1} f(V) N(V).

For each fixed V of degree j and bound i>=j, there are 2^(i+1) f(V) polynomials B of degree <=i coprime to V (uniform reduction modulo V). If V=1 this includes zero; this exception never occurs in the two exact-degree V strata below. There are 2^i f(V) monic B of exact degree i when i>=j, including V=1. Indeed the lower i coefficients range uniformly over residue classes. Use first-column deficiency delta and its primitive leading lower coordinate v as in the preceding proof.

- delta=0,v=0: deg B=n, deg V<=r-1. The exact number of passing second columns for this first column is N(V) 2^(k-4) by the independent infinity fraction 1/2 and finite fraction N(V)/16.
- delta=0,v=1: deg V=r, deg B<=n. Passing second columns N(V) 2^(k-5) from the infinity fraction 1/4.
- delta=1,v=1: deg V=r-1, deg B<=n-1. Passing second columns N(V) 2^(k-3), using the H=k+1 family and infinity fraction 1/2.
- delta=1,v=0: none pass.

These cases are disjoint and exhaustive for the required simple infinity determinant. Summing gives exactly
    T(P) = 2^(n+k-4) [sum_{j=0}^r W_j + 2 W_(r-1)]
         = 2^68 [sum_{j=0}^60 W_j + 2 W_59].
This is the number of marked tables with determinant P, inert at the two rational finite places and the degree-two place, and smooth wild infinity. It does not require smoothness at the finite branch or any higher profile, cohomology, full Weil polynomial, or quotient by coordinate changes. The denominator is the previously proven 9*2^131 marked tables. This exact result cannot be inferred by averaging the local independence fraction.

## 2. Closed rational generating functions
For a multiplicative character chi of (F2[t]/L)^* = F4*, put chi(V)=0 for nonunits. Let
    Z_chi(z) = sum_{V monic} chi(V) z^deg V,
    F_chi(z) = sum_{V monic} chi(V) f(V) z^deg V.
Unique factorization and f(p^a)=1-2^(-deg p) for a>=1 give the formal power-series identity F_chi(z)=Z_chi(z)/Z_chi(z/2): the Euler factor at p not dividing L is (1-chi(p)(z/2)^deg p)/(1-chi(p)z^deg p). For the trivial character,
    Z_1(z)=(1-z)^2(1-z^2)/(1-2z),
    A(z):=F_1(z)=(1-z)^3(1-z^2)/[(1-2z)(1-z/2)^2(1-z^2/4)].
For either nontrivial character, first work modulo q only. In degree >=2 monic polynomials are uniformly distributed modulo q, so their character sum is zero. In degree one t and t+1 are the two nonidentity elements of F4*, whose character values sum to -1. Thus Z_chi,q=1-z. Removing the Euler factors at t and t+1 multiplies by (1-omega z)(1-omega^2 z)=1+z+z^2. Hence
    Z_chi(z)=1-z^3,
    C(z):=F_chi(z)=(1-z^3)/(1-z^3/8).
The nontrivial character series is identical for both conjugate characters, without an assumption of equidistribution. Orthogonality of the three characters yields
    W(z)=sum W_j z^j = (5 A(z)+2 e C(z))/3,
    e=2 if a_*=1, e=-1 otherwise.
Indeed N(V)=1+2*1_{V mod q=a_*}, and the two nontrivial inverse-character values at a_* sum to e.

The exact aggregate count is therefore the coefficient formula
    T(P)=2^68 [z^60] ((1/(1-z)+2z) (5 A(z)+2 e C(z))/3).
This expression involves only rational functions of small fixed degrees, and does not enumerate first columns. It applies to every fixed irreducible P of degree 131; its dependence on P is only through whether P mod q=1. In particular the two possible counts differ by exactly 512: their W(z) difference is 2 C(z), and [z^60] C(z)/(1-z)=8^(-20) by telescoping while [z^59] C(z)=0. Multiplication by 2^68 gives 2^(68+1-60)=512. This difference concerns marked tables, not curves or computational speed.

The dominant pole of A at z=1/2 has coefficient lim (1-2z)A(z)=8/45. Thus in the formal large-degree analogue of this expression W_j has leading term (8/27)2^j, and the corresponding leading-term fraction for r=60 is 1/81 of the full fiber. This is a leading-pole approximation, NOT an asserted exact fraction or numerical error bound. The coefficient formula above, rather than the approximation, is the exact result.

## 3. Matched hand controls and limitations
For j=0, V=1 only, W_0=3 when a_*=1 and 1 otherwise; A_0=C_0=1 yields the same. For j=1,2 no monic V is coprime to L (all degree-one and degree-two irreducibles divide L); A and C have zero coefficients there. For j=3 exactly the two irreducibles t^3+t+1 and t^3+t^2+1 are units mod L, with respective q-residues t and t+1 and f=7/8 each. Thus W_3=7/4 for a_*=1, 7/2 otherwise. The generating-function coefficients A_3=7/4 and C_3=-7/8 give exactly these values. These are direct small-degree analytical controls, not a Rust execution. The exact aggregate theorem inherits the archived conditional geometry and CRT premises; no independent scientific reviewer was obtained. In particular the middle delta=0,H=4 coupled case and balanced H<=1 are not covered, and no higher-place independence is inferred.

## Open threads
Next qualify this generating-series identity and the previous local/infinity theorem in a pinned Rust small-box exhaustive control; then resolve the correlated middle and balanced boxes or impose higher-degree profiles using an explicitly joint residue count. No concrete genus-130 target tuple, new scientific execution, independent reviewer, target dispatch, aggregate CI, or standing change. No randomized treatment. Model GPT-6.2, exact build, effort, provider session ID and agent cap unknown/not exposed; peak one coordinator, no delegates. Run hash rh1-ff81d94ea8f923bf recomputed from frozen schema with sha256sum. General Jacobian realization remains open. Keep draft.
