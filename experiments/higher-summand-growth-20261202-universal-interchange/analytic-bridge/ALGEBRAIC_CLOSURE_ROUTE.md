# Algebraically closed constants: revised height route

**Recommendation: use the actual standard function field after extending
the constants, and prove the finite product formula directly from its
quadratic norm.** This avoids identifying the coordinate ring over the
finite base as a Dedekind domain. It still requires new branch-point,
conjugation/local-order and norm-fiber laws; those are explicit below.

This is a source-only assessment by `/root/interchange_review`, parent
PR #365. It supplements the frozen `INDEPENDENT_PROOF_MAP.md`; it does
not alter that earlier snapshot or qualify a new height theorem. N28,
N29, N30 and N34 have since passed exact-source independent review.

## 1. Determinant transport removes the independence obstruction

Let K=ZMod p, p>5, and let L be an algebraic closure of K. Keep

    F  = (shortCurve a b).FunctionField,
    F' = (shortCurve (image a) (image b)).FunctionField over L.

First use N29/N30/N34 to prove the needed erased Wronskians nonzero in
F over its actual pth-power coefficient field. If the actual embedding
iota:F->F' satisfies `delta'(iota f)=iota(delta f)`, induction on the
derivative order and `RingHom.map_det` give

    W_delta'(iota f_j) = iota(W_delta(f_j)) != 0.

This argument preserves the already-proved nonzero determinant; it does
not assert that a circuit remains minimal or independent over the
larger pth-power field. The explicit vanishing relation, nonzero terms
and coefficients, and normalized-cofactor identities also transport.
Images of original pth-power coefficients are still pth powers, hence
are killed by delta' and contribute multiples of p to ordinary orders.

F' must be the curve function field over algebraically closed
**constants**, not an algebraic closure of F. An algebraically closed
field in characteristic p is perfect and admits no nonzero derivation
on itself; the latter replacement would destroy this construction.

## 2. Existing base-change APIs and the missing adapters

Pinned `AlgebraicGeometry/EllipticCurve/Group.lean` already supplies:

- `CoordinateRing.map W f`, for a coefficient ring homomorphism f;
- `CoordinateRing.map_mk` and `CoordinateRing.map_smul`;
- `CoordinateRing.map_injective`, from injectivity of f.

Pinned `RingTheory/Localization/FractionRing.lean` supplies
`IsFractionRing.lift`, `lift_algebraMap`, `lift_mk'`, and
`IsFractionRing.map`. Composing the existing injective coordinate map
with the target fraction embedding and applying `lift` constructs the
required field map. Thus no new quotient universal property or assumed
standard-versus-AdjoinRoot field isomorphism is needed.

N35 should supply the remaining small adapters: mapped shortCurve
parameters, actual x/y/constants/secant images, compatibility with the
unscaled N28 derivation, compatibility of iterates and the determinant
transport above. Polynomial `derivative_map` is available for the
coordinate computation. The fraction step uses the quotient rule or
fraction representation; it must not infer differential compatibility
from ring-homomorphism injectivity alone.

The base-change map need not preserve every valuation to complete the
argument. After transport, compute the distinguished infinity and
target monomial orders directly in F' by the existing laws over L.
Their integer exponent formulas are unchanged and already give the
needed congruences. This removes another unnecessary valuation-base-
change identification obligation.

## 3. Complete finite point valuations, including branch points

Over L every fiber of x has rational coordinates. For a point (r,s)
with s!=0, the existing `GrowthNonTorsionTargetLocal.pointLocal_dvr`
and `GrowthNonTorsionTargetValuation.targetValuation` apply: x-r is a
uniformizer with ordinary order one. The supporting point evaluation,
kernel ideal, maximality, noetherian localization and fraction-field
tower are already defined for all points.

At a branch point (r,0), use the literal identity

    y^2 = (x-r)*q(x),
    q(x)=x^2+r*x+r^2+a,
    q(r)=3*r^2+a != 0.

The final inequality follows from nonsingularity; for E0 it follows
directly from r^3=1 and 3!=0. The existing localization unit criterion
makes q(x) a unit. The maximal point ideal (x-r,y) therefore becomes
(y). Nonzero y and the existing noetherian local DVR TFAE give an actual
DVR. Its normalized valuation has ord(y)=1 and ord(x-r)=2. These are
the missing branch facts; using the old non-two-torsion API without its
ordinate guard would be invalid.

The alternative invertible-ideal route is available as a general
fallback. `CoordinateRing.XYIdeal'` is invertible for every nonsingular
point, including a branch point.
`FractionalIdeal.isPrincipal.of_finite_maximals_of_inv` in
`DedekindDomain/PID.lean` has only the ambient `[CommRing R]`, plus its
explicit localization, finite-maximal-set and inverse premises; it
does not inherit a Dedekind-domain hypothesis. One could localize the
invertible point ideal and obtain a principal maximal ideal. However,
that route adds fractional-ideal base-ring/coercion bookkeeping and
still needs the ramification factor two. The explicit y-generator is
the smaller short-curve instance.

## 4. Norm fibers give the product formula directly

For a nonzero coordinate-ring element u=P(x)+Q(x)y, let

    sigma(u)=P(x)-Q(x)y,
    N(u)=P^2-(X^3+a*X+b)*Q^2.

The existing `CoordinateRing.norm_smul_basis` is exactly this norm in
the short-curve specialization. `coe_norm_smul_basis` already expresses
its embedded value as u*sigma(u). The norm is nonzero by the existing
two-element basis and `Algebra.norm_ne_zero_iff_of_basis`.

The remaining conjugation adapter should construct the actual ring
involution fixing x and sending y to -y, using `AdjoinRoot.lift` and
the literal quadratic relation. It must carry the local ring at
(r,s) to the local ring at (r,-s). A normalized local valuation is
preserved under this isomorphism: x-r is fixed in a nonbranch fiber;
y changes by the unit -1 at a branch point. The existing DVR
`eq_unit_mul_pow_irreducible` gives a direct proof of this transport
law if no suitable normalized-valuation equivalence theorem is used.

For every nonzero polynomial H, its root factorization gives

    ord_(r,s)(H(x)) = e_(r,s) * rootMultiplicity(r,H),

where e=1 at nonbranch points and e=2 at branch points. The pinned
`pow_mul_divByMonic_rootMultiplicity_eq` and
`eval_divByMonic_pow_rootMultiplicity_ne_zero` isolate the unit factor;
the existing point-unit theorem then computes its order.

Apply this to N(u) and use u*sigma(u):

| Fiber | Exact contribution |
| --- | --- |
| s!=0, two distinct points (r,s),(r,-s) | ord_(r,s)(u)+ord_(r,-s)(u)=rootMultiplicity(r,N(u)) |
| s=0, one branch point | 2*ord_(r,0)(u)=2*rootMultiplicity(r,N(u)), hence ord_(r,0)(u)=rootMultiplicity(r,N(u)) |

The branch point is counted once. Treating the two equal roots as two
distinct places would double its contribution incorrectly.

Every finite point with nonzero order of u lies over a root of N(u).
Its support is therefore finite, with fibers of size at most two.
Summing the displayed fiber formulas and using `IsAlgClosed.splits`,
`Polynomial.natDegree_eq_card_roots`, and `Polynomial.count_roots`
gives

    sum over finite affine points ord_P(u) = natDegree(N(u)).

The already-constructed infinity valuation is exactly the negative
norm degree in ordinary-order convention. Adding its order gives zero.
For a nonzero fraction u/v, subtraction gives the same product formula;
its finite support is contained in the union of the two norm-root
fiber sets. This proof needs a finite-support/order interface but not a
classification of all abstract valuations or all maximal ideals.

## 5. Local derivative bounds and support six

N31 is handling the actual unscaled derivation's infinity estimate.
At every finite point, the coordinate derivation and its quotient rule
preserve the localization: denominator images are units, so their
inverse derivatives remain in the local ring. N33's generic local
valuation laws can then give order loss at most one and integral
iterates on units. The local-preservation instance still needs proof;
neither the point DVR nor the field derivation definition supplies it
automatically.

With the product formula, each coordinate's sole double pole gives a
zero divisor of degree two. The possible pole of the companion at -R
is removed by the existing secant numerator/conjugate factorization
and the nonzero numerator 4Y^2 there. Its only pole is R, and x's only
pole is infinity. Hence the union of coordinate zero/pole supports has
at most six rational points. Coincident zeros reduce that count.

The common normalized-cofactor pole divisor and height argument in the
earlier map then applies verbatim over L. It produces the exact
6(m-1)(m-2) bound and the integer congruences needed by the original
finite-base circuit. No independence transfer or valuation descent is
required at that final step.

## Decision and remaining risks

This route is preferable for the present source because the injective
coordinate map, standard fraction lift, nonbranch point DVRs and norm
degree at infinity already exist. The main new work is bounded to
branch DVRs, conjugation/local-order transport, polynomial multiplicity
orders, finite-support summation and the explicit norm product formula.
It avoids a general geometric genus/divisor framework and the finite-
base coordinate-ring/integral-closure identification.

The proof still must preserve: the exact target-field carrier; the
positive characteristic when extending constants; differential
compatibility; the sign of ordinary versus multiplicative orders;
zero exclusion before integer-order extraction; single counting at
branch fibers; and one common effective pole bound for all cofactors.
These are concrete missing laws and type/normalization obligations,
not claims that the height theorem has already been proved.
