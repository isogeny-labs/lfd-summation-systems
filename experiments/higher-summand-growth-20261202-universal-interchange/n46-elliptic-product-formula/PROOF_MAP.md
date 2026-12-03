# N46: actual function-field product formula and integer exponents

Status: six-field gate written before formal edits. Source owner `/root/interchange_review`; sole Lean/Lake execution owner `/root/interchange_proof`; independent reviewer `/root`. Source: `formal/ICFallDegrees/GrowthEllipticProductFormula.lean`. All earlier sources and evidence remain frozen.

## Exact object and scope

For a field K, a short curve W=shortCurve a b with W.Δ≠0 and 2≠0, use N43's existing actual `W.Point` and `pointValuation a b h2 P`. No replacement curve, point, valuation, divisor or global model is introduced. Global finite product and zero-sum statements require `IsAlgClosed K`; construction of a finite support enclosure follows already over an arbitrary field from the proved coordinate enclosure and actual fraction representation.

Extend the proved N43 coordinate product formula to every nonzero actual f∈W.FunctionField. Represent f=ιu/ιv by `IsFractionRing.div_surjective`, retain v≠0 and deduce u≠0 from f≠0. The finite union of N43's coordinate supports for u and v contains every nonunit point value of f. Over algebraically closed K, enlarge each proved coordinate product to that union by inserting only value-one factors; take the quotient of the two finite products. This proves the actual fraction product is one, with no assumed global product law.

Define an exact finite `functionSupport a b hΔ h2 f`, empty at f=0 and otherwise equal to the set of actual P with V_P(f)≠1, by filtering a proved finite fraction enclosure. Prove this membership iff and value one outside. Product and zero-sum endpoints use f≠0 explicitly. The total convention at f=0 is bookkeeping only and makes no false nonzero-value or product assertion about zero.

Define a generic unit-value homomorphism using existing `Units.map` and `WithZero.unitsWithZeroEquiv`; its codomain is Multiplicative ℤ. The total integer exponent of a nonzero f is the additive integer underlying this actual unit value, and is assigned 0 for f=0. Specialize this as `valueExponent a b h2 P f`. Positive exponent means a pole; a finite uniformizer has exponent −1 and x at infinity has exponent 2. Derive the exp identity, uniqueness, multiplicative/division/natural-power laws, and comparison with integer bounds from actual valuation laws and order-preserving coercions. No new valuation normalization is chosen.

The stable consumer API is `pointValuation_eq_exp a b h2 P f hf`, `valueExponent_div a b h2 P f g hf hg`, `valueExponent_eq_zero_iff a b h2 P f hf`, `valueExponent_le_iff a b h2 P f hf n`, `mem_functionSupport a b hΔ h2 f hf P`, `sum_valueExponent_functionSupport a b hΔ h2 f hf`, and `sum_valueExponent_of_support_subset a b hΔ h2 f hf T hsub`. N45 owns the integer-cardinality consequence of a unique double pole and the coordinate support union; N47 owns the actual cofactor height consumer.

## Six-field gate

| Field | Concrete assembly |
| --- | --- |
| 1. Structure above | Actual standard Weierstrass fraction field, existing point valuations, finite subsets/products, existing unit homomorphisms and Multiplicative ℤ. |
| 2. Existing theorem used as stated | `IsFractionRing.div_surjective`, `IsFractionRing.injective`, `mem_nonZeroDivisors_iff_ne_zero`; N43 coordinate support/unit law and coordinate product formula; `Finset.prod_subset`, `Finset.prod_filter_ne_one`, `Finset.prod_div_distrib`; `Units.map`, `WithZero.unitsWithZeroEquiv`, valuation map_mul/map_div/map_pow; N44 `sum_eq_zero_of_valuation_product`. |
| 3. Object/predicate/morphism | The actual fraction ιu/ιv and exact set of P with actual V_P(f)≠1. Integer exponent is recovered from the existing value, not postulated as an abstract order function. |
| 4. Assembly probe | Qualify the unit/exponent adapters, then finite fraction enclosure and product, then exact support and finite zero-sum. All compiler windows are queued through the sole executor; final source/log/dependency/audit receipt and independent review are required. |
| 5. Missing components only | A fraction extension of N43's proved coordinate product; finite exact-support bookkeeping; integer exponent consumers of the existing nonzero value. N44 already owns generic exp/product-to-zero-sum and common-budget inequalities, so those will be reused. |
| 6. Inheritance | All local places and normalization are N43/N39/N37/N31's existing actual objects; finite coordinate product is N43's norm-fiber proof. Fraction identities inherit actual field and valuation morphisms. The additive product conversion inherits N44 without adding a product assumption to the final actual endpoint. |

## Degeneracy and verification obligations

The denominator nonzero witness from fraction representation must be retained. The numerator is nonzero only after the f≠0 premise. Products over larger finite enclosures must add only actual unit values, including cancellation points. Exact support must filter these cancellation points, so a coarse norm-root enclosure cannot be used as the support cardinality bound. Nonzero constants have empty exact support over the actual global product law; f=1 and natural power exponent 0 must be included. Any laws for exponent(fg), exponent(f/g) and exp(exponent f) state required nonzero premises; the total value 0 at f=0 does not make logarithmic laws unconditional.

The finite zero-sum must be obtained from the actual finite product, not assumed through a model. An arbitrary finite superset version is required for two functions and selected places in a common height computation. No global height, cofactor nonvanishing, support-cardinality bound, spread or FEI theorem is asserted in this component.

## Source and runtime discipline

Pinned Lean 4.19.0 and Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b. No placeholders, new axioms, native evaluation, resource-limit override, alternate compiler owner, dependency changes or scientific control reruns. A final checkpoint will bind exact source, gate, dependencies, manifest, command, log, selected permitted-axiom audits and failed-probe repairs. Root will independently review the author’s source and receipt.
