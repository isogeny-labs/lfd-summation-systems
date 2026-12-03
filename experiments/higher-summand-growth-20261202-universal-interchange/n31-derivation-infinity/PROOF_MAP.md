# N31: actual elliptic derivation at infinity

Status: six-field gate and pinned API plan, written before source edits.
Parent PR #365; source owner `/root/runtime_restore`; all Lean/Lake execution
remains with `/root/interchange_proof`. The proposed source is
`formal/ICFallDegrees/GrowthEllipticDerivationInfinity.lean`. N28 and all
preceding modules remain frozen.

## Exact endpoint and carrier

For any field K and a,b in K, use exactly

```text
W = GrowthNonTorsionInfinitySecant.shortCurve a b
A = W.CoordinateRing
F = W.FunctionField
δ = GrowthEllipticDerivation.fieldDerivation a b
V∞ = GrowthNonTorsionInfinity.infinityValuation W.
```

The target is the actual-field inequality, including f=0,

```text
V∞ (δ f) ≤ (↑(Multiplicative.ofAdd (1:ℤ)) : ℤₘ₀) * V∞ f.
```

The convention is the existing multiplicative infinity valuation:
`V∞ x = ofAdd 2` and `V∞ y = ofAdd 3`. Thus the inequality says that the
pole degree can increase by at most one, or the ordinary infinity order
can decrease by at most one. It concerns the **unscaled** derivation δ,
not automatically the normalized D=δ/(2y).

No assumption on characteristic, 2, 3, discriminant, nonsingularity,
constant field, p-basis, height, or a new curve model is required for this
explicit infinity estimate. The theorem makes no claim about other places.

## Six-field gate

| Field | Concrete assembly |
| --- | --- |
| **1. Structure above** | The actual K-derivation on the standard coordinate quotient and its standard fraction field; the existing two-element K[X]-basis; the existing norm degree and infinity valuation. |
| **2. Existing theorem used as stated** | N28 `coordinateDerivation_mk`, `coefficientPartial_C`, `coordinateDerivation_X/Y`, and `extendToFractionField_algebraMap`; `CoordinateRing.exists_smul_basis_eq`, `smul`, `smul_basis_mul_Y`, and `degree_norm_smul_basis`; `Polynomial.degree_derivative_lt`, degree addition/multiplication/constant bounds; `Algebra.norm_ne_zero_iff_of_basis`; `infinityValuation_map`; `IsFractionRing.div_surjective`; `Derivation.leibniz_div`; valuation multiplicativity and the ultrametric subtraction bound. |
| **3. Object/predicate/morphism** | The same `shortCurve a b`, coordinate ring, fraction field, algebra maps, unscaled δ, and infinity valuation already qualified. A coordinate element is written in the actual basis as P(x)+Q(x)y; this is a representation theorem, not a new carrier or a freely assumed norm. |
| **4. Assembly probe** | First qualify the exact coordinate formula and the weighted-degree inequality, preserving degree drops and zero. Then convert the norm-degree bound to the existing coordinate value and extend through the quotient rule to every actual field fraction. Queue focused compiles through the sole execution owner. |
| **5. Missing components only** | A characteristic-free derivative degree successor bound; the explicit coefficient formula for δ in the existing basis; a norm-degree bound by one; its value/valuation transport; a small generic valuation quotient estimate if needed. |
| **6. Inheritance** | The derivative and quotient are the concrete N28 constructions. The weighted norm formula and field valuation are inherited unchanged from pinned Mathlib and the existing infinity module. Every fraction is covered by the localization representation theorem, and cancellation uses the denominator's actual nonzero valuation. |

## Exact statement chain

### 1. Coordinate formula in the actual basis

Define the literal inner cubic and the two coefficient polynomials

```text
cubicPoly a b = X^3 + C a*X + C b
Aδ(a,b,Q) = C 2*cubicPoly a b*Q.derivative + (C 3*X^2+C a)*Q
Bδ(P) = C 2*P.derivative.
```

From N28's coefficient partial and the zero outer derivative of `C P`,
compute the derivation on the actual class of `C P`. Leibniz and the
existing `CoordinateRing.smul_basis_mul_Y` relation then give exactly

```text
coordinateDerivation a b
  (P • (1:A) + Q • CoordinateRing.mk W Polynomial.X)
  = Aδ(a,b,Q) • (1:A)
    + Bδ(P) • CoordinateRing.mk W Polynomial.X.
```

Equivalently, δ(P+Qy)=2*cubic*Q′+(3x²+a)Q+2P′y. This is an equality in the
actual standard coordinate quotient. It is not an assumed transformation
rule for a different pair representation.

### 2. Degree bound with all zero and degree-drop cases

Use `Polynomial.degree : WithBot ℕ`, so the zero polynomial has degree
bottom. Prove

```text
P.derivative.degree + 1 ≤ P.degree.
```

The nonzero derivative case follows from the existing strict derivative
degree inequality; the zero derivative case is immediate. In particular,
constants and pth powers in positive characteristic remain covered.

Polynomial degree bounds give

```text
degree Aδ(a,b,Q) ≤ degree Q + 2
degree Bδ(P) + 1 ≤ degree P.
```

Then the exact pinned formula

```text
degree Norm(P+Qy) = max(2 • degree P, 2 • degree Q + 3)
```

yields, without assuming either coefficient or derivative nonzero,

```text
degree Norm(coordinateDerivation a b u) ≤ degree Norm(u) + 1.
```

The two weighted branches are explicit:

```text
2 • degree Aδ ≤ 2 • degree Q + 4
2 • degree Bδ + 3 ≤ 2 • degree P + 1.
```

No exact derivative degree is claimed. This is essential in positive
characteristic and when the leading terms cancel.

### 3. Coordinate value and actual field fractions

The existing `coordinateValue` is zero at zero and otherwise the exponential
of the natural degree of the norm. Split only the input-zero and
derivative-zero cases, then use the basis norm nonvanishing theorem and the
degree inequality to prove

```text
coordinateValue W (coordinateDerivation a b u)
  ≤ ofAdd 1 * coordinateValue W u.
```

N28's exact fraction-extension computation and `infinityValuation_map`
transport this estimate to every image of a coordinate-ring element.

For f=u/v in the actual fraction field, `IsFractionRing.div_surjective`
supplies u,v in the coordinate ring and a non-zero-divisor denominator.
The existing quotient rule reads

```text
δ(u/v) = v^(-2) * (v*δu-u*δv).
```

The two coordinate estimates, valuation multiplicativity, and the
ultrametric subtraction bound make the numerator's value at most
`ofAdd 1 * V∞u * V∞v`. The nonzero denominator valuation cancels one of
the two denominator factors, giving the exact field endpoint. A generic
valuation quotient lemma may isolate this purely algebraic step.

## Pinned source/API findings

* `GrowthNonTorsionInfinity.lean` already defines `coordinateValue`,
  `coordinateValuation`, `infinityValuation`, and `infinityValuation_map`.
  It proves the norm-degree addition inequality and the exact X/Y values.
* In pinned `AlgebraicGeometry/EllipticCurve/Group.lean`,
  `CoordinateRing.exists_smul_basis_eq` returns the actual representation;
  `smul_basis_mul_Y` supplies the curve equation in that representation;
  `degree_norm_smul_basis` supplies the exact weighted maximum.
* `Derivation.map_aeval` is available, but N28's literal bivariate
  computation can derive the needed `C P` identity without a separate
  polynomial-evaluation homomorphism comparison.
* `Polynomial.degree_derivative_lt` is characteristic-free. There is no
  need to use an equality requiring nonvanishing of the leading degree or
  characteristic zero. The targeted source search found no existing
  successor-form derivative bound to reuse directly.
* `IsFractionRing.div_surjective` supplies the denominator membership in
  `nonZeroDivisors A`. `Valuation.ne_zero_iff` and the existing localization
  injectivity/nonzero map API justify the needed cancellation.

The source pins are Lean 4.19.0 and Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`. N28's qualified source SHA256 is
`6a76bddf9c0423f62b7a8249cb1d6dd5b7c90fbef913625c483ada37702fb479`.

## Consumer and qualification boundaries

The analytic map at `../analytic-bridge/INDEPENDENT_PROOF_MAP.md` calls for
this local order-loss estimate as one ingredient of a future Wronskian
height argument. N31 alone does not provide finite-place preservation,
global nonsingularity, a complete place set, finite support, a product
formula, common pole divisors, support degree six, or circuit spread.

Qualification requires focused compilation, exact source/log/manifest and
dependency hashes, selected declaration audits restricted to the existing
foundational axioms, and independent exact-source review. This gate is a
plan and has no kernel qualification status by itself. No pinned source,
manifest, project registration, or resource-limit change is authorized.
