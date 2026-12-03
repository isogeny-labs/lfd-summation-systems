# N34: concrete standard-field Wronskians

Parent PR #365. The proof worker owns
`formal/ICFallDegrees/GrowthEllipticWronskian.lean` and this evidence lane.
This gate precedes source edits. Numeric order is not dependency order:
N34 imports the qualified N28/N29/N30 chain while N31/N32/N33 proceed.

## Exact target and six-field gate

For prime p>2, arbitrary a,b in ZMod p, and actual standard field
F=(shortCurve a b).FunctionField with actual subfield Fp defined in N29,
any Fp-linearly independent family f:Fin n->F has nonzero Wronskian under
any nonzero ZMod p derivation D. Apply this separately to N28's unscaled
fieldDerivation delta and normalizedDerivation D. The unscaled derivation
is retained because the local/global height route uses it.

1. **Structure above:** existing standard function field, IntermediateField,
   Derivation, Matrix, LinearIndependent, and N27's exact coordinate vector.
2. **Named theorem:** `DifferentialWronskian.det_ne_zero_of_linearIndependent`
   is applied as stated, with no reproof of the differential-algebra law.
   N29 `standard_derivation_eq_zero_iff_mem` supplies its constant-image
   premise on this exact field and base.
3. **Instance:** every derivative-zero z belongs to Fp by N29; the subtype
   element (z,hz):Fp maps to z by the canonical inclusion. No field
   isomorphism or assumed constants model occurs.
4. **Assembly:** one generic actual-field application, then the unscaled
   and normalized concrete derivations, then the actual source-coordinate
   monomial family as a direct specialization. A focused compile and
   complete source-bound receipt qualify the chain.
5. **Only missing adapters:** converting proven Fp membership to its
   algebra-map preimage; proving unscaled delta nonzero from the already
   proved nonzero normalized scalar multiple; and direct specialization.
6. **Inheritance:** N28 proves normalized D is nonzero with sole2!=0;
   p>2 discharges it in ZMod p. If delta were zero, its normalized scalar
   multiple would be zero. N29 proves kernel equality for every nonzero
   D, N30 proves the Wronskian criterion, and N27 binds coordinates.

## Fidelity and declaration map

| Planned statement | Reused block | Exact scope |
| --- | --- | --- |
| actual-field nonzero-D Wronskian | N29 constants + N30 | p>2, arbitrary a,b and n, D!=0 |
| unscaled delta nonzero | N28 normalized nonzero | arbitrary Field K,2!=0 |
| unscaled delta Wronskian | generic actual endpoint | p>2, all independent families |
| normalized D Wronskian | generic actual endpoint | p>2, all independent families |
| actual coordinate monomial Wronskian | N27 coordinates + GrowthSpread.mono | exact family, explicit independence |

The empty family remains included. No discriminant, curve-point, or
nonzero-monomial premise is added when the generic theorem does not need
it. Linear independence remains the genuine input; this component does
not assert arbitrary monomial families are independent. No valuation,
height, circuit-spread or FEI assertion follows from this component alone.

## Verification contract

Use pinned Lean4.19.0/Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b.
Print all selected theorem axioms and accept only propext,Classical.choice,
Quot.sound. No placeholders, added axioms, native_decide or limit overrides.
Preserve failed diagnostics, source/dependency/log hashes and the final
importable artifact; request independent exact-source review.
