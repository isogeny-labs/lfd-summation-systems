# N34: concrete standard-field Wronskian qualification

## Qualified result

For every prime p>2, arbitrary a,b:ZMod p, and the actual standard
function field F=(shortCurve a b).FunctionField, every finite family
linearly independent over the actual p-th-power field from N29 has a
nonzero Wronskian for every nonzero base derivation.

Named applications cover both N28's unscaled tangent derivation delta
and normalized derivation D. The unscaled endpoint also specializes to
`GrowthSpread.mono (HigherSummandFunctionField.coordinates a b t Y)`
on any independent finite exponent family. All n, including zero, are
included. No discriminant or curve-point hypotheses are needed for this
pure independence implication.

The generic actual-field theorem is one application of N30. The constant
preimage is the Fp subtype element supplied by N29's proved kernel
membership. Unscaled delta is nonzero because the already-proved
nonzero normalized derivation is its scalar multiple. No differential
algebra, field-generation or constants law is reproved.

## Exact-source receipt

- Source `formal/ICFallDegrees/GrowthEllipticWronskian.lean`.
- SHA256 `337e143cfbc1508671426cec5fb639cf9870e5583aad2e1cccbb78ff002a8ced`.
- Git blob `8074f307980403f706004af8aea516d426e7dda1`.
- Lean4.19.0; Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b.
- Final focused -o compile: exit0,8.397s,5exact audits,no warnings.
- All audits use only propext,Classical.choice,Quot.sound.
- `summary.json` binds direct project imports, source, manifest and log.
- Importable olean produced; no placeholders, added axioms, native
  evaluation or resource-limit changes.

The five audited declarations in ICFallDegrees.GrowthEllipticWronskian:

1. fieldDerivation_ne_zero
2. det_ne_zero_of_linearIndependent
3. fieldDerivation_det_ne_zero
4. normalizedDerivation_det_ne_zero
5. monomial_det_ne_zero

`attempt-1.log` and its source receipt preserve a section-variable
elaboration issue: hp was used only in proofs and needed an explicit
`include hp`. The intended p>2 premise is now explicitly retained by
Lean. `attempt-2.log` and final compile both pass all audits.

## Boundary

Linear independence is an explicit input. Arbitrary monomial families
are not claimed independent. The actual kernel and actual derivation
hypotheses are discharged, but local derivative-valuation estimates,
global product/height formulas, circuit spread and FEI remain separate
obligations. No such conclusion is hidden in this module's structures or
premises. Independent review must bind the exact source above.
