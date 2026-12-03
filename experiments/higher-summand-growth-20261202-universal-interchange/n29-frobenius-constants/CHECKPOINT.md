# N29: actual Frobenius degree and derivation constants

## Qualified endpoint

For every prime p>2 and arbitrary a,b : ZMod p, let

- F = (shortCurve a b).FunctionField, the existing standard function field;
- Fp = (FiniteField.frobeniusAlgHom (ZMod p) F).fieldRange.

The source now proves `Module.finrank Fp F = p`. For every nonzero
`D : Derivation (ZMod p) F F` and z : F it also proves

    D z = 0 ↔ z ∈ Fp ↔ ∃ w : F, w^p = z.

The degree premise is discharged for this actual F. The final kernel
endpoint retains D≠0, since the zero derivation has kernel all of F.
There is no discriminant hypothesis, supplied kernel field, assumed
standard-field isomorphism, or source-model structure in the endpoint.

The coefficient field is explicitly ZMod p. Pinned Mathlib's finite-field
Frobenius algebra homomorphism uses the cardinality of the base field;
`ZMod.card` makes that exponent exactly p here. Replacing ZMod p by an
arbitrary finite extension without changing this definition would give a
different power map and is not claimed.

## Source and kernel receipt

- Source: `formal/ICFallDegrees/GrowthEllipticFrobenius.lean`.
- SHA256: `7a3a4e8e77d1744f34f3743ee57fd0086d1150cfd899d1ba1158e72d3ec2e19a`.
- Git blob: `a77ea6245236e8a56d11b7d5f7381647129cbfbc`.
- Lean: 4.19.0, commit 6caaee842e94.
- Mathlib: `c44e0c8ee63ca166450922a373c7409c5d26b00b`.
- Final focused command: `lake env lean -o .lake/build/lib/lean/ICFallDegrees/GrowthEllipticFrobenius.olean ICFallDegrees/GrowthEllipticFrobenius.lean`.
- Exit 0; 14.483 seconds; 13 exact audited declarations; no warnings.
- Every audit uses only `propext`, `Classical.choice`, `Quot.sound`.
- No placeholder, extra axiom, native evaluation shortcut, or resource-limit override.
- Importable artifact produced. `summary.json` binds the source, direct
  project imports, manifest, compile log, command and exact axiom lists.

## Proof chain

1. Frobenius-field membership is proved equivalent to being a p-th power.
   The Leibniz power law and characteristic p show every base derivation
   kills that field.
2. `adjoin_standard_coordinates_eq_top` proves F=K(x,y) from the standard
   coordinate-ring basis f(x)+g(x)y and the fraction-field ratio theorem.
   This uses the actual coordinate functions and fraction field.
3. For odd p=2n+1, y=0 is handled separately. Otherwise
   y = y^p/(y²)^n; the cubic curve equation therefore puts y into Fp(x).
   Thus `adjoin_frobenius_X_eq_top` proves F=Fp(x).
4. N28's concrete normalized derivation has Dx=1 when 2≠0. Hence x∉Fp.
   A p-th root of x^p in Fp would equal x by Frobenius injectivity, so it
   cannot exist. The named Mathlib theorem
   `X_pow_sub_C_irreducible_of_prime` proves X^p-C(x^p) irreducible.
   The minimal-polynomial and simple-adjoin finrank laws then give p.
5. The derivative-zero set is explicitly constructed as an intermediate
   field over Fp using additivity, Leibniz, and inverse differentiation.
   Its degree divides the proved prime p. Degree p would make the kernel
   all of F and contradict D≠0; degree 1 makes it the bottom field Fp.

Generic degree- and kernel-dependent lemmas are intermediate adapters.
The final `standard_frobenius_finrank` and
`standard_derivation_eq_zero_iff_mem`/`_pow` discharge the degree and
non-Frobenius-generator obligations for the standard field.

## Audited declarations

All are in `ICFallDegrees.GrowthEllipticFrobenius`:

1. `mem_frobeniusField_iff`
2. `pow_mem_frobeniusField`
3. `derivation_pow_char`
4. `derivation_eq_zero_of_mem`
5. `not_mem_of_derivation_ne_zero`
6. `finrank_frobenius_of_adjoin`
7. `derivationConstants_eq_bot_of_finrank`
8. `derivation_eq_zero_iff_mem_of_finrank`
9. `adjoin_standard_coordinates_eq_top`
10. `adjoin_frobenius_X_eq_top`
11. `standard_frobenius_finrank`
12. `standard_derivation_eq_zero_iff_mem`
13. `standard_derivation_eq_zero_iff_pow`

## Failed-probe history

`attempt-1.log` and `attempt-1.json` preserve the first helper probe:
natural powers needed the generic submonoid `pow_mem` law rather than
IntermediateField's integer-power method, and the odd exponent equality
had to rewrite only the exponent instead of the dependent ZMod p type.
`attempt-2.log` passed the seven helper audits; its source/log receipt is
preserved before extension to the full endpoint.

`attempt-3.log` and its source receipt preserve four full-assembly API
issues: explicit AlgHom/RingHom coercion for Frobenius injectivity, the
root namespace of the prime-binomial theorem, an explicit subtraction
simplification, and an explicit finrank-positivity rewrite. No theorem
statement changed in those repairs. `attempt-4.log` then passed all 13
audits, followed by the final importable qualification above.

## Remaining boundary

This closes the p-th-power constant-field obligation for the actual
standard field and any nonzero base derivation on it. It does not prove
a global divisor/height formula, derivative valuation bound, Wronskian
pole bound, circuit spread bound or FEI. The existing source/slice
adapters still retain their analytic premises until those separate
statements are proved. Independent review is recorded separately in this
directory and must bind this exact source and final receipt.
