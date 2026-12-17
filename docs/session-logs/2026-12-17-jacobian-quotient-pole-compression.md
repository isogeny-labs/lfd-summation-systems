# LFD-ECC2K130-JACOBIAN — quotient-pole compression and kernel derivative certificate

2026-12-17 UTC. Conditional written mathematics; no target evaluation or change in standing.

## Custody and scope

Live #165/#168/#173 merged; exact same-lead open PR search found #523, draft at ef131af9399510610e4043529bcbcebb32c40645 before claim 46d3426824dae21a11f369054d9bf89f289e4175. Old ACTIVE claims #474/#436/#461 checked against live merged PRs; not concurrent writers. Main AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, main ACTIVE c9544f1fa13b3016585108696c47d14326fdc8fa, main canonical 969c27251551f75bcf1c494cf0d72c4b5fc42a01 and branch canonical 0cab24dd7bc72886aabad3f6cf6f558da5072886 read; docs and session-log AGENTS 404, goal_brief read. Previous orbit restriction proof 5788c758b348e8f3f6538bd175f4b96e47565dfc read. Workspace #432 draft 2493ce991c74bbfe9df4061e3f18bd49876e096f before claim 097a583e0e797181c882dad2f103293dfd0dc977, index 97e96af9701d5a76b40960f8bbd8e7fa928aecda read. Research-KB and knowledge README read, exact lead search across those repos and crypto-autoresearcher returned no matches; dedicated KB/atlas services not exposed, workspace router identifies atlas location but no actual lead record recovered. Public prior art: square-root Velu documentation https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/hom_velusqrt.html (kernel-generator-dependent fast elliptic polynomials; no target authentication or characteristic-two implementation implied). No novelty claim.

## 1. Concentrate the actual quotient pole divisor

Retain the preceding authenticated geometric primary orbit setup: E:y²+xy=x³+1, G of odd prime order p, pi:E->E'=E/G, orbit restriction pi^*M_x with degree D=p*n>0, actual equivariant descent and its character fixed. Work over an algebraic closure as needed. For n>=2 there is a nonzero A' with [n]A'=C', where C' is the Pic^0 class of M_x after subtracting n[O']. Surjectivity of [n] gives a solution; if C'=0, choose a nonzero geometric n-torsion point, which exists since E' is ordinary (including pure powers of 2). Thus B'=n[A'] is an effective representative of the ACTUAL descended class and avoids O'. For n=1 use A'=C' if nonzero. The degree-one zero-class exception remains outside this concentrated effective-divisor construction and retains the previous signed-divisor bound. This is an existence certificate, not a cheap way of computing A' or identifying C'.

With the same normalized coefficient g on E as in the preceding proof, its poles are bounded by n*pi^*[A'], and it is regular along G. Set R(x(P))=g(P)+g(-P), so R is a proper rational function and R(infinity)=0. Let a=x'(A') and h=x'∘pi, viewed as a rational function of x. Inversion on both curves makes h rational in x. Normalize the codomain Weierstrass coordinate to a1'=1; this is possible for an ordinary curve. For the monic unsquared x-kernel f, m=deg f=(p-1)/2, write h=U/f². Indeed h has pole order two at each nonidentity kernel point on E, corresponding to order two in x since x is unramified there, and a pole of order one at infinity on the x-line. Thus U has degree p, coprime to f; its leading coefficient need not be assumed one unless the differential is normalized.

The only poles of R lie over x'(A')=a under h. Pulling back to E, multiplication by (h-a)^n cancels both sign-translated polar bounds: when A' != -A' the two divisors are disjoint; when A'=-A', their sum as a bound would be excessive, since the pole of a sum is bounded by the maximum local order and h-a vanishes to order two at A'. Consequently
    R(X)=C(X)/(U(X)-a f(X)^2)^n,
    C in k[X], deg C <= p*n-1.
Proof: the displayed denominator clears every finite pole; it is nonzero at roots of f, and R vanishes at infinity. The degree bound follows since deg(U-a f²)=p. C is allowed to share factors with the denominator. If R=0 take C=0. No dense minimal denominator is required to describe this factor shape. At every finite kernel x-coordinate, R=C/U^n, independent of the explicit a in the denominator, though C itself depends on the actual g and chosen divisor. Two actual representatives of the same R with the same n therefore have congruent C modulo f. Mere agreement of C residues cannot authenticate the geometric action.

## 2. Exact derivative binding of the quotient numerator on the kernel

Let omega=dx/x on E and omega'=dx'/x' on E' in the normalized ordinary Weierstrass models (a3=a3'=0, obtainable by coordinate change). Let pi^*omega'=c*omega, c nonzero since pi is separable. For Q nonzero in G, x_Q != 0 since the unique nonidentity geometric 2-torsion has x=0 and p is odd. At Q, take local parameter t equal to the translated standard parameter at O. Then dx/dt at Q is x_Q because omega has unit leading coefficient in t. The standard target parameter t' at O' has leading coefficient c*t under pi. Since x'=t'^(-2)+lower pole order, h has principal coefficient c^(-2)*x_Q² in the local x-coordinate x-x_Q. On the other hand U/f² has principal coefficient U(x_Q)/f'(x_Q)². Therefore the following exact identity holds in the squarefree kernel algebra:
    U = c^(-2)*(X f')² mod f.
It does not require h or U to be dense, and it also provides an independent numerator-residue consistency check for any actual quotient representation. At O the normalized h has leading coefficient c^(-2) in X; use that as an independent differential-scale check. If c=1 the identity simplifies; silently normalizing c=1 for an arbitrary stored map is not justified.

For the trace of the sign-paired coefficient we now have
    Tr_f(R) = c^(2n) * Tr_f( C / (X f')^(2n) ).
For monic squarefree f of degree m, the interpolation identity
    sum_{f(r)=0} W(r)/f'(r) = [X^(m-1)] (W mod f)
follows from the Lagrange interpolation basis f(X)/((X-r)f'(r)). Combining gives
    Tr_f(R) = c^(2n) [X^(m-1)] ( C / ( X^(2n) f'^(2n-1) ) mod f ).
All inversions are units by squarefreeness and f(0)!=0. This is an exact conditional coefficient-extraction certificate requiring only f, C modulo f, n and the differential scale; no separate U evaluation or root splitting is required once those are authenticated. It does NOT lower the kernel rank m in general, does not bound the cost of producing C, and cannot use f² instead of f. In particular the concentrated divisor is a structured denominator certificate, not an asymptotic speedup or a Jacobian obstruction. The previously tested denominator-side dual-resultant formula still applies independently when a smaller denominator is actually available.

## 3. Matched deductive controls

* Frozen det-three control E:y²+xy=x³+1, G=<T> with x(T)=alpha (byte 13 in the existing F256 representation). f=X+alpha. For the normalized Velu quotient, x'=x+x(P+T)+x(P-T) in characteristic two. The two slopes differ by alpha/(x+alpha), so
      h=X+alpha/(X+alpha)+alpha²/(X+alpha)²,
      U=X³+(alpha²+alpha)X.
  U(alpha)=alpha²=(alpha f'(alpha))², and leading coefficient 1 implies c=1. This checks the derivative binding on actual kernel geometry, without requiring any new numerical point computation. For a synthetic proper sign-invariant rational control R=1/(U-a f²), n=1, direct trace is alpha^(-2) (the rank-one kernel algebra), and the coefficient formula gives the same. The numerator-zero control C=0 gives zero; using C=f gives zero at the kernel despite a nonzero rational function. The latter is a negative control for inferring global section equality from finite kernel values. These rational controls are not asserted to be actual descended theta coefficients.
* In the actual orbit control H=[[2,1],[1,2]], v=(1,1), D=6 and n=2, so concentration is admissible including C'=0 (choose nonzero ordinary 2-torsion). The degree bound is <=5 for C and denominator power has degree 6. This is not an executed construction of the actual C.
* For n=1 and M_x=O(O'), concentration away from O' is impossible, as before; do not claim the formula for the actual coefficient in that case unless a different valid reference is established.
* Differential-scale consistency: for any map between the specified normalized models, the leading coefficient of h at infinity and the normalized finite-kernel double-pole coefficients must have the same scale c^(-2) after division by x_Q² at Q. An arbitrary rescaling of x' that changes a1' is outside this normalization and must first be converted back. This is an algebraic consistency check, not an executed nonunit-scale example.

## Open threads

For the target inert p=146505763881528721, D=p*n and m=73252881940764360. The compressed denominator shape and exact f' residue binding remove one independent isogeny-numerator input, not the dense rank or the unknown actual numerator. Next qualify on the actual frozen determinant-three orbit: construct its actual quotient class, effective reference and normalized multiplier, then compare C residues and direct geometric paired coefficients, including a wrong-character negative. Alternatively recover the calibrated target line and actual C mod f with exact custody; no arbitrary descent substitution. General realization, independent scientific review, actual target kernel/section/chart and authorized containment/replay remain open. No target dispatch.

## Run report

GPT-6.2, exact build, effort, session and concurrency cap unknown/not exposed; no override/delegation control, peak one coordinator, zero delegates/hosted jobs. Connected lead-specific branches, no local worktree. Same-coordinator written proof and hand controls only, no new Rust execution, RNG, benchmark, independent referee or aggregate CI. Deterministic analysis needs no seed manifest. Existing gates unchanged; no merge requested.
