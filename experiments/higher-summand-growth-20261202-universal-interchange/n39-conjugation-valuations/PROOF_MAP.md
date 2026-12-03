# N39: actual conjugation and normalized finite valuations

Parent PR#365. The proof worker owns
`formal/ICFallDegrees/GrowthEllipticConjugationValuation.lean` and this
lane. This six-field gate precedes source edits. Other authored proof
modules enter the same serialized compiler queue.

## Exact target

Over any field K with2!=0, let W=shortCurve a b. For each nonsingular
point(t,Y), define finitePointValuation from the actual PointLocalRing
maximal height-one place, using N37's allPointLocal_dvr. It is definitionally
or propositionally the same normalized adic valuation already constructed
for the branch/nonbranch cases. For every f in the actual standard field,
prove

    v_(t,Y)(fieldConjugation W f) = v_(t,-Y)(f).

No nonzero-f restriction or geometric zero-correspondence premise occurs.
Nonsingularity and2!=0 are retained exactly. This pairs the actual finite
point valuations; it is not yet a global product/height formula.

## Six-field gate

1. **Structure above:** existing coordinate-ring/fraction-field conjugation,
   actual point localizations, adic valuations, valuation Integers, and
   normalized integer-valued Valuation.IsEquiv.
2. **Named laws reused:** N36 pointEval_coordinateConjugation,
   coordinateConjugation/fieldConjugation involutivity and map formulas;
   N38 localization_mk'_image/local_adicValuation_integers;
   localization-at-prime denominator and unit criteria;
   pinned Valuation.isEquiv_iff_val_le_one and IsEquiv.eq_one_iff_eq_one;
   N33 exists_unit_mul_zpow; existing map_mul/map_zpow laws;
   N37 branchValuation_Y and existing targetValuation_parameter.
3. **Actual instances:** define the unified finite-place family only by
   the maximal ideal of the existing PointLocalRing. Prove equality to
   its branch/nonbranch predecessors. A point-local fraction u/s maps
   under conjugation to conjugate(u)/conjugate(s); the named pointEval
   swap proves the denominator remains outside the opposite point ideal.
4. **Assembly:** qualify the generic normalized-valuation uniqueness
   adapter, actual localization-image transport and unified valuation
   bindings, then local-ring equivalence via involutivity, then compare
   the common uniformizer. At nonbranch points x-t is fixed. At branch
   points y maps to-y and has unchanged valuation. This proves equality
   for all f, including0.
5. **Missing components only:** pinned discrete valuation sources supply
   IsEquiv/ring equivalence and normalized discreteness but no exact
   same-uniformizer uniqueness law was found. Prove that small generic
   adapter using N33's proved unit-times-integer-power factorization and
   IsEquiv.eq_one_iff_eq_one; do not reprove valuation-ring equivalence.
   The remaining new source-specific law is conjugation of actual
   localization fractions and the minimal unified valuation definition.
6. **Inheritance:** no local ring isomorphism or substitute valuation is
   assumed. The valuation integer ring is N38's proved image of the
   actual localization. Its image transport is an explicit quotient
   witness. Uniformizer values are already proved at the exact points.
   All value normalization and involution laws remain source-bound.

## Fidelity table

| Component | Input retained | Output / inherited law |
| --- | --- | --- |
| exact valuation uniqueness | IsEquiv,shared normalized uniformizer | equality, including zero |
| localization image transport | actual curve point equation | explicit opposite-point local fraction |
| unified finite valuation | same PointLocalRing,nonsingular,2!=0 | agrees with existing branch/nonbranch values |
| local-ring equivalence | N38 integers + conjugation involution | pinned IsEquiv premise discharged |
| nonbranch normalization | Y!=0 | x-t fixed,value-1 |
| branch normalization | Y=0,nonsingular | y negated,value-1 |
| final transport | original f on standard field | opposite-point valuation equality |

The unscaled differential regularity component is separate; no derivation
is required for this transport law. No norm product formula, finite
support, divisor degree, global height, circuit spread or FEI is claimed.

## Verification contract

Pinned Lean4.19.0 and Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b.
All selected declarations receive exact axiom audit; only propext,
Classical.choice,Quot.sound permitted. No placeholders,new axioms,
native_decide or resource-limit overrides. Preserve failure-source/log
receipts, final importable -o compilation and independent exact-source
semantic review.
