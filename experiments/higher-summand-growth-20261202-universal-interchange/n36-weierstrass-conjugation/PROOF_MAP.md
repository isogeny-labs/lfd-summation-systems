# N36 standard Weierstrass conjugation and norm: instance gate

Parent: Higher Summand Growth Proof, PR #365. Author: root. Sole
Lean/Lake executor: proof worker. This gate precedes the source.

## Structure and exact consumer

The geometric norm-fiber route needs the actual involution of the
standard Weierstrass coordinate ring and function field that fixes x
and sends y to -y-a1*x-a3. This is the existing negation polynomial
`WeierstrassCurve.Affine.negPolynomial`, not a new curve presentation.
For each coordinate-ring element u, its product with its conjugate is
the embedded existing `Algebra.norm K[X] u`. Evaluation at P after
conjugation equals evaluation at -P.

The norm identity is already proved for the standard two-element basis
by `CoordinateRing.coe_norm_smul_basis`. This module must use that law
as stated and only supply the conjugation morphism and its adapters.
It must not rederive a norm determinant or substitute a quadratic model.
The first consumers are the finite-point norm-fiber valuation identity
and the global product formula after actual constant-field extension.
Neither a valuation identity nor a product formula is assumed here.

## Six fields

1. **Structure above:** Mathlib WeierstrassCurve.Affine, its existing
   CoordinateRing and FunctionField, polynomial composition, AdjoinRoot
   universal maps, RingHom, and the existing Algebra.norm.
2. **Theorems used as stated:** `AdjoinRoot.liftHom`, `aeval_comp`,
   `AdjoinRoot.aeval_eq`, `mk_surjective`, `IsFractionRing.lift`,
   `lift_algebraMap`, `div_surjective`, and
   `CoordinateRing.coe_norm_smul_basis`. The missing components are
   explicit polynomial substitution stability/involution and the induced
   morphism adapters.
3. **Object as instance:** for every affine Weierstrass curve W over a
   field, map its adjoined Y to mk(W.negPolynomial). The map fixes the
   existing coefficient polynomial ring K[X]. Extend that injective
   ring endomorphism to the same existing fraction field. No field
   equivalence is asserted without an actual inverse proof.
4. **Assembly probe:** focused pinned compiler execution of the new
   source, exact axiom audit, and independent review. Until those pass,
   the declarations are candidates. Later norm-fiber arguments must
   supply their additional local valuation laws separately.
5. **Missing components only:** stability of the relation under the
   negation polynomial, double substitution = X, the induced coordinate
   map and involution, basis/norm/evaluation adapters, and extension to
   the function field with exact coordinate images.
6. **Inheritance:** the table below supplies every operation.

## Assembly and dependency table

| Component | Kind | Existing owner / law | New assembly |
| --- | --- | --- | --- |
| Negation polynomial | Existing object | Affine.negPolynomial | No new definition |
| Relation preserved, substitution involutive | Instance laws | Polynomial comp laws, ring normalization | Two polynomial equalities |
| Coordinate conjugation | Composition | AdjoinRoot.liftHom | Substitute the existing negation polynomial |
| Image of a representative | Adapter | liftHom_mk, aeval_comp, aeval_eq | Rewrite as composition before mk |
| Involution / injectivity | Endpoint | mk_surjective, comp_assoc, involution.injective | Apply double-substitution law |
| Basis formula | Adapter | AlgHom.map_smul, map_add | Same existing basis {1,Y} |
| Product with conjugate | Endpoint | coe_norm_smul_basis | Identify the two mapped factors |
| Point evaluation | Adapter | pointEval, evalEval_negPolynomial | Substitute the opposite point |
| Field conjugation | Composition | IsFractionRing.lift | Extend the injective coordinate map |
| Field involution and coordinate images | Endpoints | div_surjective, map_div, lift_algebraMap | Use coordinate identities |

## Proof chains

For the root obligation, evaluate W.polynomial at mk(W.negPolynomial),
rewrite by aeval_comp as mk(W.polynomial.comp W.negPolynomial), replace
the composition by W.polynomial, and use mk_self=0. For involution,
write u=mk(P); two applications give mk((P.comp neg).comp neg),
associate composition, replace neg.comp neg by X, then use P.comp X=P.

For the norm, express u using CoordinateRing.exists_smul_basis_eq.
Conjugation fixes both coefficient polynomials and maps Y to mk(neg).
Combine the two factors by mk.map_mul. The result is precisely the
right-hand side of coe_norm_smul_basis, so the norm theorem applies
without a new determinant computation.

For field identities, write f=map(u)/map(v) by the actual fraction-field
surjectivity theorem. Ring-hom division and the coordinate involution
give double conjugation=f. The norm statement remains a statement about
the existing coordinate-ring norm; no new field norm is defined.

## Fidelity and verification

All affine Weierstrass coefficients are retained. No short-curve,
characteristic, nonsingularity, or nonbranch-point restriction is needed
for these algebra laws. Point equations remain explicit and negation
preserves them by the existing equation_neg theorem. Zero ring elements
and zero field elements are included; no division cancellation is used
without its library hypothesis.

Pin: Lean4.19.0 / Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b.
Require actual exit-zero qualification, source/log/dependency hashes,
all printed axiom answers restricted to propext/Classical.choice/Quot.sound,
and independent review. No native evaluation, placeholders in qualified
source, raised limits, project axioms, or paid computation.
