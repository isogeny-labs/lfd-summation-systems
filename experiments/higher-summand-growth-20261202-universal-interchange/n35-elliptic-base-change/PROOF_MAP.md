# N35: actual elliptic function-field base change

Status: six-field gate written before source edits. Source owner and author:
`/root/interchange_review`; parent PR #365. Root independently reviews the
result. `/root/interchange_proof` remains the sole Lean/Lake executor.
The new source is `formal/ICFallDegrees/GrowthEllipticBaseChange.lean`.
Earlier sources and frozen evidence remain unchanged.

## Exact endpoint and carriers

Let K and L be fields and f : K →+* L. For a,b in K use exactly the existing
short curves W=shortCurve a b and W'=shortCurve (f a) (f b), their standard
coordinate quotients, and their standard fraction fields F and F'. Construct
an injective ring hom Φ : F →+* F' by the existing `CoordinateRing.map` and
`IsFractionRing.lift`. Prove the exact images of x, y, constants, the secant
companion, and the N27 source-coordinate monomials.

The central compatibility is

```text
δ'(Φ z) = Φ(δ z),
```

where δ and δ' are the actual N28 unscaled tangent derivations on F and F'.
It holds without characteristic or discriminant assumptions. It implies
compatibility of every derivative iterate, matrix entry, and determinant.
A nonzero Wronskian already proved in F therefore remains nonzero in F'.
The final prime-field consumer takes original F^p-linear independence and
uses N34 before transporting the resulting nonzero determinant.

No independence claim is made over (F')^p. This changes the coefficient
field to L, not the function field to an algebraic closure. In particular,
L may later be an algebraic closure of K while F' remains L(W').

## Six-field gate

| Field | Concrete assembly |
| --- | --- |
| **1. Structure above** | Existing affine Weierstrass coordinate ring, actual `CoordinateRing.map`, actual standard fraction fields, injective ring homomorphisms, N28 coordinate and field derivations, N30 derivative matrix, finite determinants. |
| **2. Theorem used as stated** | `CoordinateRing.map_mk`, `map_smul`, `map_injective`; `IsFractionRing.lift` and `lift_algebraMap`, actual localization injectivity and fraction representation; N31 `coordinateDerivation_smul_basis`; `Polynomial.derivative_map`; N28 `extendToFractionField_algebraMap`; `Derivation.leibniz_div`; ring-hom division/power laws; `RingHom.map_det`; N34 `fieldDerivation_det_ne_zero` and exact monomial wrapper. |
| **3. Object/predicate/morphism** | The coefficient map f induces the existing quotient map. A definitional/propositional short-curve normalization adapter identifies `(shortCurve a b).map f` with `shortCurve (f a) (f b)`; it does not replace the quotient construction. Φ is its actual injective fraction-field extension. |
| **4. Assembly probe** | Qualify coordinate-map images and injectivity first, then field images and exact basis-formula naturality, then quotient-rule compatibility on all fractions, then iterates and map_det. All focused compilation goes through the sole executor and preserves diagnostics. |
| **5. Missing components only** | Short-curve coefficient-map adapters, exact unscaled differential compatibility, and a determinant transport wrapper. No new derivation, quotient relation, function-field carrier, independence criterion, norm, valuation, or height structure is introduced. |
| **6. Inheritance** | Injectivity is inherited from the existing coordinate-map theorem and the target coordinate embedding; the field map extends their composition. The derivative formula is inherited from the qualified N31 actual basis formula, transported using derivative_map. Fractions inherit compatibility from the quotient rule. Determinant nonvanishing is inherited from injectivity and the already qualified N34 original-field theorem. |

## Proof chain and exact fidelity

1. Normalize the mapped short-curve tuple using f(0)=0. If an equality
   transport helper is needed, prove its computation by equality elimination
   from the existing `CoordinateRing.map_mk`; keep the transport explicit.
2. The coordinate map sends the class of P(x,y) to the class obtained by
   mapping each coefficient with f. Its action on P(x)+Q(x)y is the existing
   scalar-map formula. It is injective because f is a field ring hom.
3. Compose with the actual target coordinate-to-fraction embedding and lift
   by `IsFractionRing.lift`. The extension agrees on every coordinate image.
   Its values at x,y and constants are then literal, without new models.
4. The companion image follows from its exact rational expression, using
   total ring-hom division. No nonzero target, ordinate, or discriminant
   premise is needed merely to map this expression. The N27 monomial image
   follows from its literal x/companion expression.
5. In N31's basis formula, the new constant coefficient is
   `2*cubic*Q' + (3*X²+a)*Q` and the new y coefficient is `2*P'`.
   Coefficient mapping commutes with both by `derivative_map` and polynomial
   ring-hom laws, so coordinate derivations commute with the map.
6. N28's fraction-extension computation gives this compatibility on all
   coordinate images. Actual fraction surjectivity and the quotient rule
   extend it to arbitrary field elements, including zero. This step is
   mathematical compatibility, not an inference from injectivity alone.
7. Induction transports iterates of the same unscaled derivation. The N30
   matrix is therefore mapped entry by entry. `RingHom.map_det` gives exact
   determinant transport, and injectivity preserves nonvanishing.
8. For p prime >2, obtain nonvanishing over the original standard field using
   N34 and its explicit independence over the proved original Frobenius
   subfield, then apply transport. The literal mapped monomial endpoint
   retains the original independence premise.

## Limits and verification

This source supplies no base-change preservation of independence over a
larger constant field, no correspondence of normalized valuations, no
finite-place regularity, no product formula, no common pole divisor or
height bound, and no circuit spread or FEI. Those remain separate tasks.
The normalized derivation is not needed for the planned height transport;
the unscaled δ is retained throughout.

Use pinned Lean 4.19.0 and Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`. Only actual exit-zero execution,
exact source/log/manifest/dependency bindings, selected declaration audits
restricted to propext/Classical.choice/Quot.sound, and root independent
review qualify the result. No placeholders, new axioms, native evaluation,
raised limits, additional Lean owner, or paid compute. Preserve failed
candidate diagnostics. This gate itself is not kernel qualification.
