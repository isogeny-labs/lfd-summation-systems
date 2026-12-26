# Jacobian lead: exact theta multiplicity census and small-modulus rejection certificate

2026-12-16 UTC. Written necessary geometric recognition condition, not an executed target experiment, not a nonexistence claim for the isogeny class. No target dispatch or frozen contract changes.

## Preflight

Lead LFD-ECC2K130-JACOBIAN only. Main d29dade6c03edf9af84c130b61cd902e5444adee, main canonical blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01; root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief inspected. Scoped docs/AGENTS.md and docs/session-logs/AGENTS.md returned 404. #165/#168/#173 merged, #523 open draft at 4212041593af49f44c529fbc1a76c7a2f12bfaba, canonical blob 15b157eada3ed9cb347c6d4c3579ec2b1830d460; same-lead open search and released writer marker checked. Bounded claims b4e028dd9f22b135e02d701c9299b51286b0937a (research) and d4b8dabc6f313e2915d2d01421743882ea092833 (workspace #432). Read latest class-number receipt, geometric rigidity, Serre twist, rational symmetric theta and universal torsion correction checkpoints. Workspace result index blob bcaa2bfc68ff138549bb1503411e79fb48df00c0. Knowledge README and research-kb sources.toml retrieved; dedicated KB/atlas tools not exposed, attempted ledger/lead-atlas.json returned 404. No claim of exhaustive novelty. Work uses isolated existing draft branch via connected API, no checkout.

## Exact necessary condition

Let B/F2 be a ppav in the specified ordinary Weil class, with a rational theta divisor Theta representing its principal polarization. For q=2^m, define M_j(q) = number of F_q points at which the local multiplicity of Theta is >= j (zero off Theta), so M_1 is its point count and M_2 is the singular-locus point count for a reduced divisor. These are point counts, not scheme lengths. Any rational theta translate gives identical counts. The canonical symmetric choice is needed below for the inversion argument.

If B is the polarized Jacobian of a smooth geometrically connected genus-130 curve C/F2, then

    sum_{j>=1} q^(j-1) M_j(q) = [t^129] Z_C/F_q(t).                 (1)

Indeed, identify Pic^129(C) with J(C) by a rational divisor class (C has two F2 points); any rational principal theta representative differs from the image of effective divisors by a rational translation, since the polarization is an isomorphism. For every rational line-bundle class L the Abel map Sym^129 C -> Pic^129 C has fiber P(H^0(C,L)), with (q^h-1)/(q-1) rational points when h=h^0(L), zero if h=0. There is no rational Brauer obstruction over a finite field. Riemann-Kempf gives multiplicity h at the associated theta point, including characteristic two. Summing and reversing the finite sums gives (1). The zeta Euler product counts effective rational divisors (including nonsplit closed points). Reference: Kempf, On the geometry of a theorem of Riemann, Ann. Math. 98 (1973), corollary p.184; Ciurca, Prym Varieties and Cubic Threefolds over Z (2025), Prop. 2.2.16 p.17 explicitly confirms characteristic independence, page image checked at https://purehost.bath.ac.uk/ws/portalfiles/portal/373426370/Prym_varieties_and_cubic_threefolds_over_Z.pdf#page=22.

If testing a geometric rather than F2 Jacobian, use the inherited strong Torelli/Serre sign descent: the only other twist would have virtual point counts 4 over F2 and 2 over F4, impossible by inclusion. Thus this condition covers geometric realization of an F2 ppav as well, conditional on that already documented descent (2026-12-07 degree260 orbit descent). It does not classify Jacobians over extension fields lacking an F2 model.

## Target specialization, all extensions

Let alpha,beta have sum -1, product 2, and let zeta be a primitive 131st root. The target Frobenius eigenvalues are alpha*zeta^i,beta*zeta^i, i=1..130. Set s_m=alpha^m+beta^m, q=2^m. For 131 not dividing m, multiplication by m permutes the nonzero residue classes, hence

    Z_C/F_q(t) = (1-s_(131m)t^131+q^131 t^262) /
                   ((1-t)(1-qt)(1-s_m t+q t^2)).

The coefficient of t^129 ignores the high-degree numerator. For 131 dividing m instead the numerator of Z is (1-s_m t+q t^2)^130 with the usual (1-t)(1-qt) denominator; do not use the preceding reciprocal formula in that case.

For m=1 the exact right side of (1) is

    a_129 = [t^129] 1/((1-t)(1-2t)(1+t+2t^2))
          = 2^129 + (w_129-1)/4,
    w_0=1, w_1=1, w_n=-w_(n-1)-2w_(n-2).

Partial fractions: -1/(4(1-t)) + 1/(1-2t) + (1+2t)/(4(1+t+2t^2)). This is an explicit integer expression requiring only a short recurrence, no class-group or target geometry computation. Hand modular certificate: mod 32 the roots of X^2+X+2 are 5 and -6, whose difference 11 is a unit; w_n=21*5^n+12*(-6)^n mod32 from the initial values. For n=129 the second term vanishes and 5^8=1 mod32, giving w_129=9 mod32. Therefore a_129=2 mod8. Direct denominator controls give a_0..a_4=1,2,3,8,17, matching the rational point counts 2 and absence of degree-two closed places for a_2=3. No numerical full-size recurrence executed.

## Cheap rejection certificates

The target etale 2-torsion Frobenius has characteristic polynomial Phi_131 mod2, with no eigenvalue 1 for m not divisible by 131 (reduce P_A mod2 or use its ordinary unit roots). Hence B(F_q)[2]=0 for those m. By the inherited universal ordinary torsion theta theorem the canonical symmetric Theta misses the origin; inversion pairs all of its rational points freely and preserves multiplicity. In particular every M_j(q) is even. This pairing alone is universal, not a Jacobian test.

Combining (1) with the pairing gives, for m not divisible by 131,

    M_1(q) = a_129(q) mod 2q,
    M_1(q)+q M_2(q) = a_129(q) mod 2q^2.

At F2 this specializes to the target-specific necessary congruences

    #Theta(F2) = 2 mod4,
    #Theta(F2) + 2 #Sing(Theta)(F2) = 2 mod8.                     (2)

Thus a symmetric theta with zero rational points or cardinality divisible by four is excluded, despite passing the previously retired torsion-only condition. Higher multiplicity strata supply the exact weighted identity and all truncations. With only M_1 measured, (2) is already a necessary check. The second congruence requires the full rational singular-locus count, not a sample or the scheme length. These conditions need not separate all non-Jacobians; whether they are automatic within this particular isogeny class is untested. No independence or random-model premise, and no assumption of trigonal or hyperelliptic geometry. The sum in (1) is finite by the finite rational point set. Existing corank ceiling can limit the number of strata if its hypotheses hold, but is not needed here.

## Written controls and scope

* Two smooth points give weighted count 2; a pair of multiplicity-two points gives 6 (M_1=2,M_2=2), so first congruence passes both, second rejects the latter if a_129=2 mod8. Four smooth points fail first. These are arithmetic test vectors, not realizable target geometries.
* In genus two a product E1 x E2 with product polarization has theta equal to two axes; multiplicity two at their single crossing. For any q its weighted sum is #E1+#E2+q-1, whereas the formal genus-two curve zeta coefficient of degree one from the product's Weil polynomial is #E1+#E2-(q+1). Difference 2q. This demonstrates that (1) is not an identity for arbitrary ppavs, but this decomposable control is outside the target isogeny class and does not establish discriminatory power there.
* At m divisible by 131, fixed 2-torsion points may lie on theta; applying free-inversion congruences there is invalid. The exact (1) still applies.
* Local multiplicity means order of a local section in the maximal ideal; smoothness corresponds to multiplicity one for reduced theta. Coordinate and unit changes preserve it. Use complete, hash-bound counts or certified counts modulo the stated moduli, no extrapolation from partial evaluations.
* Earlier canonical one-point torsion condition remains retired. No target tuple, count, independent reviewer, Rust execution, aggregate CI, or evaluation-cost claim. All arithmetic here is written small-modulus and algebraic verification, not a new scientific computation. No randomized input or seed manifest needed.

## Open threads / next discriminating step

Obtain independently reviewed, identity-bound rational theta point-count or point-count-mod-4 certificate for an admissible actual polarized candidate under the existing geometry/containment/replay gates. First test on archived genus-three Jacobian and non-Jacobian controls with their own degree coefficients, including complete local multiplicities, before target use; investigate whether congruences are universal in the fixed isogeny class (do not infer a violation exists). If only sampling or partial enumeration is available, record censor and do not reject. Independent classification and local unit/rigidity review, actual global minimal cycle, general genus-130 realization and existing execution gates remain open. Standing unchanged.

Runtime GPT-6.2, exact build/effort/provider session ID/concurrency cap not exposed; no worker delegation or effort override found, peak one coordinator, no hosted jobs. Run hash not recomputed. No independent review claimed. No merge requested.
