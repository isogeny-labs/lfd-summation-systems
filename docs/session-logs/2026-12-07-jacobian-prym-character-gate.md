# LFD-ECC2K130-JACOBIAN — class-field character uniqueness and finite trace gate

2026-12-07 local / 2026-12-08 UTC. Conditional written proof, independent scientific review pending.

## Preflight and Run report

Main b5998f6974a6a607d0b27fd266d9698688bd8670; root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; canonical blob ee4610d0532ba0bd8e9e4fe02fad96ee3f96ef3b; #495 report blob 057f106bd198ea2a14e765c6ef42ad4c92c02c11 read. Scoped AGENTS files in docs and docs/session-logs returned 404. #165/#168/#173/#495 merged; #436/#474 stale active lines reconciled against merged PRs, no open same-lead PR at preflight. #495 writer released; #496 tracking-only externally merged before substantive write (head c3aad8703002302ed0ba592b451532253cf53ea0), recovered through dedicated draft #497 tracking 4e25c9500ac6a5466b9f7100e1aeb52c01b6c448. GitHub research-kb repository search found repository; direct code search for lead and lead-atlas yielded no hits, not evidence of absence. crypto-autoresearcher search for lead also empty; dedicated MCP research-KB/atlas not exposed. Workspace #432 and live index inspected. GPT-6.2; exact build, thinking, provider session and exposed concurrency cap unknown; peak one coordinator, zero delegates, no override exposed. No target execution, random experiments or new scientific computation. Written exact checks only.

## Proposition (conditional on #494)

For any fixed smooth geometrically connected base Q/F2 with the required complement mod-2 Frobenius and genus, the candidate quadratic covers are determined up to constant quadratic twist by the following data:

* Ramified case (g_Q=130, one rational branch P of different exponent 2): for each rational P there is exactly one nonconstant quadratic ray character up to constant twist with that conductor.
* Etale case (g_Q=131): there is exactly one nonconstant unramified quadratic character up to constant twist.
* Since prescribed delta_1=N_C(1)-N_Q(1)=-1, at most one of the two twists for each such choice can match A. Thus for a fixed Q at most N_Q(1) ramified candidates, or at most one etale candidate, need testing. This does NOT bound the number of Q.
* For either branch, the signed closed-place character sums through extension degrees n=1,...,130 give a necessary AND sufficient test for the anti-invariant abelian factor to be F2-isogenous to A. It is not sufficient for the chosen polarization, nor for a theta-dual cycle.

## Proof of character uniqueness

Let G=Pic^0(Q)(F2)=J(Q)(F2). In the ordinary ramified case #494 gives characteristic polynomial of etale 2-torsion Phi_131 mod 2, hence Frob-1 invertible and G has odd order. In the etale case (x+1)Phi_131 has exactly one simple x+1 factor (Phi_131(1)=1 mod 2), so G[2] has exactly two elements and G/2G is C2. This is about rational torsion, not a claim that v2(|G|)=1 for arbitrary Q.

Use the global function-field Artin reciprocity theorem and ray divisor class group exact sequence (Magma Handbook, Ray Class Groups, https://docs.magma-maths.org/GlobalFields/ClassFieldTheoryForGlobalFunctionFields/class-groups.html; Cambridge, Function Fields with Many Rational Places, https://www.cambridge.org/core/books/abs/rational-points-on-curves-over-finite-fields/function-fields-with-many-rational-places/009D108B39171627DAEA43F6DFE5CB79). The conductor-discriminant formula gives modulus 2P in the ramified case (quadratic character conductor exponent equals local different exponent). Degree-zero ray group G_m fits into

0 -> (O_P/m_P^2)^*/F2^* -> G_m -> G -> 0.

Indeed the full ray class sequence respects degree; the local unit kernel has degree zero. P is rational, so its residue-unit group is C2 (1+t modulo t^2), and constants F2^* are trivial. G has odd order, hence the 2-primary part of G_m is precisely C2 and the unique nontrivial degree-zero quadratic character restricts nontrivially to local inertia. Its conductor is exactly 2P because modulus P has trivial residue-unit kernel. There exists a degree-one divisor away from P: #495 forces N_Q(1)>=2 for any candidate, so choose another rational point. The full ray divisor class group splits by the degree map using that point. The two extensions of the unique degree-zero character differ by (-1)^degree; both ramify at P and are geometrically connected.

For the unramified case replace G_m by G, and use any rational point, whose existence is forced by #495. The unique nontrivial character of G yields exactly two characters of the full divisor class group by choosing either sign on a degree-one class. They correspond to geometrically connected covers because the degree-zero character is nontrivial; the degree-only nontrivial character is the constant extension and is not an admissible geometric cover. In either case constant twisting reverses delta_n for odd n, preserves it for even n, and leaves ramified places unchanged. Delta_1=-1 therefore permits at most one twist. This establishes the claimed counts for bases passing the necessary rational point-count gate. Without that gate no candidate can match A.

## Exact finite test

At unramified degree-d place v let chi(v)=+1 for split, -1 for inert; at ramified places put chi(v)=0. Counting extensions yields

delta_n = sum_(d|n) d sum_(deg v=d) chi(v)^(n/d).

The degree-260 anti-invariant Weil polynomial is monic and reciprocal with weight 2 because it is the polynomial of the complementary abelian factor of dimension 130 (RH yields genus difference 130 in either case). Its power sums are -delta_n. Newton identities over Q determine its first 130 coefficients from n=1..130; reciprocity gives all remaining coefficients. For n<=130 the target delta_n=s_n (pinned elliptic trace recurrence s_0=2,s_1=-1,s_n=-s_(n-1)-2s_(n-2)); no multiple of 131 occurs in the tested range. Therefore equality for all 130 exact sums is equivalent to equality of the anti-invariant Weil polynomial, hence to F2-isogeny by Tate. No approximation, no enumeration of all base curves, no claim that checking a few places is sufficient. A first discrepancy is an exact candidate rejection certificate.

## Additional candidate-specific reduction

For the surviving hypothetical etale Q with J(Q) isogenous to A x E_(+1), choose P0 its unique rational point (#495), and an optimal elliptic quotient h:J(Q)->E' in the elliptic isogeny class (quotient by the connected smooth abelian complement). E'(F2) has order two by trace +1. Lang's theorem gives surjectivity of h on rational points; hence its pullback of the unique nontrivial character eta:E'(F2)->{+1,-1} equals the unique degree-zero character of Q. Define f=h composed with Abel-Jacobi based at P0. The target has delta_1=-1 and P0 must be inert. For every closed place v of degree d, its character is therefore exactly

chi(v)=(-1)^d eta(Tr_(F_(2^d)/F2) f(v)).

Here f(v) denotes the image of a geometric representative over F_(2^d), and trace is the group sum of Frobenius conjugates. Equivalently the only possible etale cover is the constant twist (chosen inert at P0) of the pullback of the separable Lang isogeny 1-Frob:E'->E' of degree two. The formula is independent of the representative of v. It requires a real Q and its quotient map, not merely a Weil polynomial. The existence of a compatible Q or f is not established.

## Exact hand controls and limitations

* Ramified P1 control: Pic^0=0 and degree-zero ray group at 2 infinity is C2. y^2+y=x and y^2+y=x+1 are the two ramified constant twists; translation x->x+1 relates their abstract source curves but they are different covers over fixed base. Both have delta_1=0, so neither matches the prescribed -1; uniqueness is at most one, not guaranteed existence of a matching twist.
* Etale elliptic control: ordinary elliptic trace +1, group E(F2)=C2. The degree-two Lang isogeny gives one degree-zero nontrivial character; its twist changes the sign at zero, and over F4 the constant sign is +1. Summing over all rational base points gives zero in both twists, consistent with equal genus-one zeta functions and no nontrivial anti-invariant factor in this control.
* Target virtual candidate from #495: q1=1, degree-two places 2, both inert. The formula forces trace f(v) nonzero for both degree-two places; d=3,4,5 require respectively (I,S)=(2,4),(2,1),(2,0), with zero trace corresponding to inert at odd degree and split at even degree. These are exact necessary constraints, not evaluated on a target Q. No class-field character independence from actual geometry is assumed.
* Finite trace criterion boundary: a reciprocal degree-2 weight-2 polynomial x^2-t x+2 is determined by its first trace, whereas without reciprocal constraint the constant coefficient is not determined. This illustrates why 130, not 260, is sufficient in the proven geometric setting.

## Open threads

Both Prym branches and general genus-130 realization remain open. Next: obtain a concrete base Q or a stronger obstruction on allowable integral Weil polynomials; for a candidate use the uniquely normalized character and n<=130 signed trace test, recording first mismatch. Independently review prior Hermitian/Torelli/cycle premises and this proof. Complete global rational cycle existence/degree and authorized containment/replay before paired target execution. No Rust, target geometry, independent reviewer or aggregate CI validation performed. No frozen contract change or scientific standing promotion. No merge requested.
