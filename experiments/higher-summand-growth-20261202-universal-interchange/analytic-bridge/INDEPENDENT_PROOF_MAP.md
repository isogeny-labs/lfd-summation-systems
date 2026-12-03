# E0 finite-box spread: source and dependency map

Status: source inspection and a written proof roadmap, **not a kernel
qualification of the missing analytic laws**. Author:
`/root/interchange_review`; parent PR #365. No Lean execution or new
scientific control was performed. The source-inspection receipt pins the
files supporting this map. N26/N27 are qualified and independently
reviewed; N28/N29 and the newly assigned N30 are work in progress at
this snapshot.

## 1. Exact endpoint and carrier

Let K=ZMod p, with p prime and p>5. N25 supplies the original point
R=(t,Y) on E0: Y^2=t^3-1, with Y!=0 and t outside {0,1,-2}. Work in the
actual standard field

    F = (GrowthNonTorsionInfinitySecant.shortCurve 0 (-1)).FunctionField,
    xi = HigherSummandFunctionField.coordinates 0 (-1) t Y.

Thus xi=(x,z), where z is the existing secant companion. For the odd
slice, N26/N27 supply the same data with

    t'=(t+2)/(t-1),  Y'=-3*Y/(t-1)^2.

No isomorphism to the separate RatFunc/AdjoinRoot model is needed.
The coefficient field for circuits should be the actual intermediate
field

    F0 = (FiniteField.frobeniusAlgHom (ZMod p) F).fieldRange.

Its elements are exactly pth powers, and the finite-base algebra map
already supplies K -> F0 -> F. Do not assume that Frobenius on F is
surjective: this function field is not perfect.

The needed analytic endpoint is
`GrowthBoxSpread.BoxSpreadBound F0 xi p k`: for every circuit J over F0
of monomials xi^e with both exponents below N=2^k, and e,e' in J,

    exists z0 z1 : Int,
      |2*(e0-e0')-p*z0| + |2*(e1-e1')-p*z1|
        <= 6*(|J|-1)*(|J|-2).

It suffices to prove this endpoint for the two actual parity targets.
A stronger unrestricted `SpreadBound` would imply it, but constructing
a replacement `CurveModel` with spread as a premise would not discharge
the obligation.

## 2. What already exists, and its exact reuse boundary

| Source / named interface | Already supplied | Boundary |
| --- | --- | --- |
| N25 `HigherSummandUnit.exists_prime_root_grid_unit` | Arbitrarily large admissible primes, full-grid target, exact normalized source unit; p>2N | No bound on the unit certificate and no FEI |
| N26 `e0_target_transport_zmod` | Correct odd target equation, nonzero ordinate and abscissa | Algebraic point identity; no group-law assertion |
| N27 `coordinates_*`, `sourceKernel_*`, `X_not_mem_sourceKernel`, `S3poly_mem_sourceKernel` | Actual standard-field coordinates and actual prime evaluation kernel, excluding both X variables and containing the literal S3 polynomial | No analytic field is assumed or produced |
| N27 `infinityValue_mono_ratio`, `targetValue_mono_ratio` | Actual multiplicative valuation values of monomial ratios | They give two local orders, not a global height or support bound |
| `GrowthCircuitErasedBasis.erase_reindex_linearIndependent` and `GrowthCircuitReplacementFin.exists_replacement_fin` | Independent erased circuit and a replacement with all coefficients nonzero, for an arbitrary field/module carrier | Apply with coefficient field F0 and carrier F; no RatFunc restriction |
| `GrowthPoleArithmetic.spread_from_genus_one_height` | Converts two ordinary-order formulas and their joint absolute-value bound into the exact spread inequality | Its `hheight` premise is the missing estimate, not its conclusion |
| `GrowthBoxSpread.fei_of_box_spread` | Finite-box spread gives FEI for the literal evaluation kernel | Needs p=0 or 2N+1<=p and the counting/depth bounds |
| N23 `inputs_even_lfd_gt`, `inputs_odd_lfd_gt` | Exact original normalized source and parity slice give LFD exclusion from FEI, prime ideal data and the source unit | Slice depth k>=j+2 remains explicit |

The older non-two-torsion implementation is a family of files, not a
file named `GrowthNonTwoTorsionPoles.lean`. Its standard-field pieces are
`GrowthNonTorsionInfinity`, `GrowthNonTorsionInfinitySecant`,
`GrowthNonTorsionTargetLocal`, `GrowthNonTorsionTargetValuation` and
`GrowthNonTorsionTargetSecant`; its audit is `N8NonTwoTorsionPolesAudit`.
The field and both valuations are already constructed. N27 correctly
adapts them to the GrowthSpread consumer.

`GrowthNonTorsionBridge` proves algebraic recovery of y from the S3
coordinates and the secant identities. Those results are useful source
fidelity evidence but are not a Wronskian or global-divisor theorem.

### Rational results that cannot be instantiated unchanged

`GrowthActualCircuitSpread.actual_spread_bound` uses the rational
two-torsion family in RatFunc K, in characteristic zero. Its coordinate
vector is `(X,(X+a+2)/(X-1))`, with target 1. That target is different
from N25's E0 point and its odd translate.

`GrowthGeneralRationalWronskian.rational_wronskian_ne_zero_of_linearIndependent`
also has carrier RatFunc K and assumes CharZero K.
`GrowthPrimeBoundedRationalWronskian.rational_wronskian_ne_zero_of_bounded_polynomial_representatives`
allows large positive characteristic, but requires actual ordinary
polynomial representatives of rational functions after a common
denominator, with degrees below the characteristic. It is not a theorem
about P(x)+Q(x)y in the quadratic curve field.

The existing normalized-Wronskian and cofactor wrappers are likewise
typed for the actual RatFunc derivative, even where their determinant
proofs are algebraically general. Reuse their proof pattern and the
underlying generic Matrix determinant laws; do not claim that the
wrappers already accept F. In particular, independence over K alone is
not the required positive-characteristic independence over F^p.

## 3. Smallest remaining differential algebra obligations

### Instance: derivation and its exact constants

N28 is constructing the tangent derivation on the same standard field:

    delta(x)=2*y,  delta(y)=3*x^2+a,
    D=(2*y)^(-1)*delta,  D(x)=1.

It must descend through the actual K[X][Y] quotient and extend to its
fraction field. `Derivation.liftOfSurjective` is available for the
quotient. The AdjoinRoot/finite-extension construction in pinned
`FieldTheory/Differential/Basic.lean` is under CharZero and cannot be
silently used for this prime-field endpoint. N28's chosen quotient and
localization route keeps characteristic assumptions explicit.

For N29, there is a direct short-curve route to ker D=F^p that avoids a
new general p-basis theory:

1. D kills every pth power. Since D(x)=1, x is not in F0.
2. The standard coordinate-ring basis `CoordinateRing.exists_smul_basis_eq`
   writes every ring element as P(x)+Q(x)y; fraction-field induction then
   shows F is generated by x and y over K.
3. For odd p, y!=0 and the curve equation give
   `y = y^p/(x^3+a*x+b)^((p-1)/2)`. Since y^p is in F0, this proves
   F=F0(x). This is an equality/generation lemma about the actual field,
   not a substitute carrier.
4. x^p belongs to F0. If an element of F0 had pth power x^p, injectivity
   of Frobenius in F would make it x, contradicting step 1. The pinned
   `Polynomial.X_pow_sub_C_irreducible_of_prime` applies to
   `T^p-C(x^p)` over F0. `IntermediateField.adjoin.powerBasis` and
   `adjoin.finrank` then give degree p and the powers 1,x,...,x^(p-1).
5. Differentiate a unique expansion in this basis. The coefficients lie
   in F0 and are killed by D; all integers 1,...,p-1 are nonzero in F.
   Therefore D(f)=0 forces every positive-power coefficient to vanish,
   so f belongs to F0. Multiplication by nonzero 2y gives the same
   constant field for delta.

Steps 2--5 remain instance proofs at this snapshot. The named generic
laws were read in the pinned Mathlib source. Targeted p-basis and
finrank/Frobenius searches did not reveal a ready-made theorem that
already completes this instance. The alternative finite-extension
degree-cancellation route is possible mathematically, but it requires
more tower and transported-scalar bookkeeping.

### Generic law: Wronskian detects independence over the constants

Root's N30 now owns the generic statement for an arbitrary field with
a derivation and an embedded field C containing every D-constant: a
finite C-linearly independent family has nonzero ordinary Wronskian
`det(D^i(f_j))`. The one-direction condition `D(f)=0 implies f is in C`
is sufficient for this theorem; killing every element of C is needed
later for coefficient normalization, not for this implication. N29's
exact constants theorem will supply both directions in the application.
No characteristic-zero or factorial hypothesis belongs in N30.

The induction in `docs/proofs/N8-growth.md`, section 3.1(a), supplies a
short proof roadmap. If the full Wronskian vanishes, use the invertible
smaller Wronskian to write the first column as a combination of the
others. Differentiate the first r-1 row equations and subtract the next
row equations. Invertibility forces all combination coefficients to
have derivative zero, contradicting C-independence. In characteristic
p, an independent family automatically has size at most [F:F0]=p;
there is no need to replace the correct coefficient field by K or to
assume every ordinary derivative family is independent.

Only the generic determinant normalization and replacement laws then
need adaptation from the existing rational implementations. The finite
circuit enumeration and nonzero coefficient extraction already apply
as stated.

## 4. The main remaining gap: a common pole divisor and height

The following is a proposed proof, with its missing geometric premises
listed explicitly. It is not a consequence of N27's two valuations.

Use delta, not automatically the normalized D, for local estimates.
D=delta/(2y) has poles at y=0 and cannot silently satisfy an order-loss
bound of one at every place. Prove that delta preserves each finite
local ring and has order loss at most one at infinity. On a nonsingular
short Weierstrass curve delta is the regular invariant vector field;
for this explicit carrier one can avoid a general differential-form
framework:

The instance must first establish global nonsingularity of E0. Its
short-cubic discriminant term is 27, and its Weierstrass discriminant
is -432; both are nonzero for p>5. The pinned
`WeierstrassCurve.IsElliptic` constructor and
`Affine.equation_iff_nonsingular` provide the existing global-to-point
interface. N27's local target nonsingularity alone is weaker.

- At finite places, derive preservation from the actual coordinate
  derivation and localization at the smooth curve's height-one primes.
- At infinity, use the existing norm/weighted-degree description.
  For f=P(x)+Q(x)y, the identity
  `delta f = 2*(x^3+a*x+b)*Q' + (3*x^2+a)*Q + 2*P'*y`
  increases weighted degree `max(2 deg P,2 deg Q+3)` by at most one.
  Extend the resulting order inequality to fractions by the quotient
  rule. This is an explicit next lemma, not yet a proved source fact.

One still needs a complete set of finite places plus infinity, finite
support, positive residue degrees, and the weighted principal-divisor
product formula. Over ZMod p, closed points need not be rational: use
weighted closed places, or explicitly justify a scalar-extension
argument. Passing to algebraic-closure constants does not automatically
preserve a circuit's F^p-independence.

The pinned Mathlib provides the standard curve coordinate ring and
fraction field, its two-element basis, norm-degree laws, valuations
extended to localizations, and Dedekind-domain adic valuations. The
integral-closure construction in `NumberTheory/FunctionField.lean` gives
a Dedekind domain for a finite separable extension of RatFunc K. It does
not identify that ring with this standard coordinate ring, or supply
the entire required divisor/product-formula/height package. Those
identifications or an equivalent explicit norm-based proof must be
proved, not supplied as an assumed model. The targeted source search
did not find a generic elliptic Wronskian-height theorem to instantiate.

### Exact support and the constant six

Prove that x has only its double pole at infinity O and that z has only
its double pole at R. N27 already gives their exact orders at O and R.
For the additional claim about z, its denominator is `(x-t)^2`; away
from x=t it is regular. At -R the conjugate secant numerator is a unit
of value 4Y^2, and the existing `GrowthSecant.companion_discriminant`
identity gives

    numerator_plus * numerator_minus
      = (x-t)^2 * companionConstant(a,b,x,t).

Thus cancellation proves z is regular at -R; one must actually make
that local argument. At infinity it is already a unit since t!=0.
The product formula then gives each coordinate a zero divisor of
degree two. Consequently the union S of their zero and pole supports
has weighted degree at most `(2+1)+(2+1)=6`, even if zeros coincide or
are nonrational. This obtains the required support bound directly from
the source's secant expression, without assuming a translation
automorphism or an unproved group-law correspondence.

### Normalized cofactors give the exact height budget

For a circuit of m>=2 monomials f_i, take nonzero c_i in F0 with
`sum u_i=0`, where u_i=c_i*f_i. Put r=m-1 and B=r(r-1)/2. Every erased
family is independent, so its Wronskian W_i is nonzero. Multilinearity
gives W_i=+/-W_j. Define

    A_i = W_i / product_{j != i} u_j.

Since delta kills c_j, A_i is the determinant with entries
`delta^h(f_j)/f_j`. The regularity/order-loss laws imply

    ord_v(A_i) >= -B at v in S,
    ord_v(A_i) >= 0  at v outside S.

Thus every A_i has the **same** effective pole bound
`D0=B*sum_{v in S}[v]`, of degree at most 6B. Moreover
`A_i/A_j=+/-u_i/u_j`. For two nonzero functions with common pole divisor
D0, the product formula bounds the pole degree of their ratio by
deg D0. The sum of absolute orders at the two distinct rational places
O and R is at most twice that height. Therefore

    |ord_O(u_i/u_j)| + |ord_R(u_i/u_j)|
      <= 2*6*B = 6*(m-1)*(m-2).

This shared pole divisor is needed for the constant: adding unrelated
individual pole bounds would lose a factor. The m=2 case has B=0 and
must retain the zero bound; singleton circuits are impossible because
the coordinates and their monomials are nonzero.

Finally c_i/c_j is a pth power. Its ordinary orders at both places are
multiples of p. N27's multiplicative valuation exponents have the
opposite sign from ordinary orders, so the two formulas are

    ord_O(u_i/u_j) = -2*(e0-e0') + p*z0,
    ord_R(u_i/u_j) = -2*(e1-e1') + p*z1.

`GrowthPoleArithmetic.spread_from_genus_one_height` now gives the exact
desired inequality. This roadmap would even prove unrestricted spread
for these coordinates; restriction to the finite box is immediate.

## 5. Final composition once the missing height proof is qualified

For a requested D>=1, use w=D-1, lam=Lam(w), and

    k >= max(j+2, D+Lam(D-1)).

The existing counting bound also allows the sufficient choice
`k>=max(j+2,14*D+10)`. N25 permits arbitrary positive k and produces a
prime with p>2N, hence 2N+1<=p, as well as its stronger target-existence
threshold and the literal source unit.

The proved box spread at the original or N26-translated point then
feeds `fei_of_box_spread`. Its kernel is definitionally N27's
`sourceKernel`. The prime instance, variable exclusions, and S3
membership are already N27; N23 supplies the parity slice and exact
source normalization. This would remove the remaining FEI premise from
the corresponding N23 LFD endpoint. Until the Wronskian and global
height obligations above are qualified, the lower-growth composition
remains conditional.

The source target and unit are allowed to depend on p,j,k. None of this
identifies the native interpolation/DFT producer with the formal source;
that implementation-refinement obligation remains under its separate
contract.
