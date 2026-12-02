# LFD-ECC2K130-JACOBIAN — degree-two tangent cones and residue-field splitting

2026-12-02 UTC. Conditional written geometry certificate on the frozen dimension-two control only. The genus-130 Torelli question is not resolved.

## Frozen inputs and scope

Use the affine first-jet certificate (blob c3f396d50684440ddc99419056ada35286cf2eb1), independent replay report (blob c0aedbe627bc079819b1d55d0d9d0adce27d0589, merged PR #326), and cusp-integrality proof (blob b5fb3d53ba2a038ee9263ce1a1ee12a3838e3b98). The replay verifies arithmetic, not the global section identification, descent, integrality or other inherited geometric hypotheses. Retain every such premise. No change to the frozen experiment or its controls.

## Proposition 1: all six non-origin geometric singular points are ordinary nodes

For the three preferred sections A, B, C=A+B, at their singular orbit representatives x=2,7,4 respectively, use the local parameters u=x-x0 and v=w-w0 on the affine common cover. Write the section as
F=P(w)+Q(w)+(z(x)+s(w))R(w)+xL(w),
where z=(y(X)+1)/x, s=(y(Y)+1)/w. Both coordinates are finite and nonzero, and the archived cover T is etale. The elliptic equation gives z^2+z=x+1/x; thus z'=1+x^-2. The mixed coefficient of uv in the quadratic initial form at a zero first jet is exactly
b=(1+x0^-2)R'(w0)+L'(w0).
This is a Hasse coefficient of bidegree (1,1); no division by 2 or ordinary second derivative is used. In particular, pure square terms do not affect this coefficient.

All values below are in the frozen F8 representation t^3+t^2+1=0. Nonzero powers of t, in order, are 1,2,4,5,7,3,6.

| x | w | section | z' | R' | L' | product | b |
|---|---|---|---|---|---|---|---|
| 2 | 7 | A | 2 | 5 | 4 | 7 | 3 |
| 4 | 2 | C | 4 | 6 | 7 | 2 | 5 |
| 7 | 4 | B | 7 | 3 | 2 | 4 | 6 |

Products can be checked by adding exponents modulo 7: 1+3=4, 2+6=1, 4+5=2. Addition is XOR. The derivative inputs are the three zero-jet rows of the affine certificate. As a separate algebraic check, R'=r1+r3*w^2+r5*w^4 and L'=l1+l3*w^2+l5*w^4 in this characteristic. For A at w=7: R'=3*2+5*4=6 XOR 3=5; L'=3+5*2=3 XOR 7=4. For C at w=2: R'=5*4+6*7=3 XOR 5=6; L'=5+6*4=5 XOR 2=7. For B at w=4: R'=6*7+3*2=5 XOR 6=3; L'=6+3*7=6 XOR 4=2. In C the first product is 5*4=3 and the second 6*7=5. In B the first product is 6*7=5 and the second 3*2=6.

Each b is nonzero. A binary quadratic a*u^2+b*u*v+c*v^2 over an algebraically closed field of characteristic 2 has two distinct projective roots iff b is nonzero: if a or c vanishes this follows by factoring; otherwise the corresponding polynomial has nonzero constant derivative. Since the full first jets vanish, the initial form is precisely degree two. Two distinct tangent lines give an ordinary node (two smooth transverse branches). Etale pullback preserves the completed geometric local ring; hence the singularity on B is a node. Frobenius gives the same type at the other point of each orbit. A zero mixed coefficient would instead leave a double tangent (or vanishing quadratic), and would not certify a node. The six affine nonzero first jets and fifteen boundary nonzero jets from #326 remain matched exclusion controls. No new computational measurements are asserted.

## Proposition 2: these nodes split over their degree-two residue fields

This follows independently of any choice of descent frame for the tangent slopes, once the global geometric premises and the replayed point/value table are accepted.

Let N be the smooth normalization of any one of the three integral divisors D. Its genus is 3 by the established delta budget: one rational cusp of delta 1 and two geometric nodes of delta 1. The cusp has one geometric preimage, hence a rational point of N. B(F2) consists only of the origin, so #N(F2)=1.

The map N -> B induces a nonzero F2-homomorphism Jac(N) -> B (otherwise the original map would be constant by the Abel-Jacobi universal property). B is F2-simple; hence the homomorphism is surjective. Poincare reducibility gives Jac(N) ~ B x E' over F2 for an elliptic curve E'. The Frobenius polynomial of B is X^4-X^3-X^2-2X+4. Its first three power traces are 1,3,10 by Newton identities. From #N(F2)=1 the total trace is 2, forcing the elliptic trace to be 1. Its polynomial is X^2-X+2, with power traces 1,-3,-5. Therefore:
#N(F4)=5-(3-3)=5,
#N(F8)=9-(10-5)=4.

The complete affine value table of #326 says D(F4) consists of the origin and its two degree-two singular points: the other two degree-two orbits have nonzero section value. The origin contributes one F4 point on N. At a degree-two closed node the two geometric branches are either individually defined over F4 (two points above each geometric node), or exchanged (no F4 points); Frobenius conjugation gives the same splitting behavior at both geometric nodes. Thus the only possible normalization counts from the fibers are 1 and 5. The independently forced value 5 proves both geometric nodes split over F4. This counts rational points on N, not on the common cover. No assumption that a lift's split tangent slopes descend is needed.

The F8 count gives a consistency control: the archived boundary table has exactly one zero-value degree-three orbit P,O, smooth by its nonzero derivative. Together with the origin it contributes four points, matching the forced count. These are implications of the inherited premises, not independent proof of them. In particular a failed future geometric identification cannot be repaired by these point-count checks.

The resulting conditional normalization Frobenius polynomial is
(X^4-X^3-X^2-2X+4)(X^2-X+2).
This is a genus-three control with an extra elliptic factor, NOT a principally polarized genus-130 realization.

## Run report / open threads

Main base c7e87376a59a3164b125960f12537d521fbc7c6e at tracking PR #330. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; tools/goal_brief.py blob 3a3e94b050f1960a7ea721aea729f582f8885dfd; scoped docs/AGENTS.md and docs/session-logs/AGENTS.md both 404. Canonical Weil-factor note read; predecessors #165, #168, #173, #322, #326 merged; workspace #268 merged with its parallel writer completed. Open exact Jacobian PR search was empty before tracking. Tracking commit b89f7c61f1b198d04509f5e5d4c7df6fcc8c0c87. Isolated connector branch only; local git ls-remote failed DNS (exit 128), rustc/cargo absent on PATH. Workspace AGENTS read; org code search found live reports and workspace references, no direct research-KB/lead-atlas interface exposed; no novelty claim. Model GPT-6.2, exact build/effort/cap unknown; no delegation or effort controls exposed, peak one coordinator, zero delegates; provider session ID not exposed.

Checks actually performed: read immutable input tables, formal mixed coefficient derivation, hand F8 product and XOR checks, Newton trace identities, normalization fiber count and elliptic quotient argument; review of zero-mixed and nonzero-jet controls. No new Rust execution, no full CI or independent review. No random seeds, timing or paid compute. Keep evidence standing unchanged. Writer released upon publication. Next independently prove the global line-bundle identification and descent from the archived common cover; separately port #326's frozen Python replay to Rust without silently changing its contract. Once geometry is certified, consider explicit normalization equations as a dimension-two control only. General genus-130 question remains open; no merge requested.
