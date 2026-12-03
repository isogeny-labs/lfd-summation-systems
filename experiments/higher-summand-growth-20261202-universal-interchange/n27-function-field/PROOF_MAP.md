# N27 actual standard function-field data: instance gate

Parent PR #365. The proof worker owns
`formal/ICFallDegrees/HigherSummandFunctionField.lean`, this evidence
directory and sole Lean/Lake execution. This gate precedes source edits.
The existing NonTorsion modules and N26 remain frozen.

## Exact object and endpoints

For arbitrary field K and a,b,t,Y in K, use the existing standard field

    F = (GrowthNonTorsionInfinitySecant.shortCurve a b).FunctionField.

Define the two coordinates ξ as that field's `fieldX` and the existing
`companionX a b t Y`. Under t≠0 both coordinates are nonzero. Under
`Y²=t³+a*t+b`, `GrowthSpread.S3at a b t ξ=0`. The actual evaluation
kernel `ker(aeval ξ)` is prime, excludes both coordinate variables and
contains the exact `GrowthReduction.S3poly a b t`.

Bridge `GrowthSpread.mono ξ e` to the already-defined monomial on this
same standard field, then inherit its infinity and target valuation-ratio
identities. The target valuation additionally uses `(2:K)≠0`, Y≠0 and
the target equation. No global nonsingularity or genus claim is inserted.

Specialize the kernel obligations to E0 at the original target and, using
N26, at the exact odd target `(t+2)/(t−1)` with ordinate
`−3Y/(t−1)^2`. These are the two concrete prime ideals needed by N23's
parity slice endpoints. FEI or SpreadBound on either ideal remains open.

## Six-field gate

1. **Structure above:** Mathlib's existing affine Weierstrass coordinate
   ring/fraction field, its already-constructed valuations, finite
   coordinate vectors, MvPolynomial evaluation and prime kernel ideals.
2. **Named laws reused:** `shortCurve_s3`, `companion_ne_zero`,
   `fieldX_ne_constant`; `infinityValuation_monomial_ratio` and
   `targetValuation_monomial_ratio`; the standard scalar-tower algebra-map
   law; `GrowthMain.X_not_mem_ker`, `S3poly_mem_ker`, `ker_isPrime`;
   N26 `e0_target_transport_zmod`.
3. **Instance:** `coordinates a b t Y` is literally fieldX/companionX in
   the standard function field. The older `constants` RingHom equals its
   existing K-algebra map through the scalar tower. The kernel is an
   actual definition, not an existential model or an assumed prime ideal.
4. **Assembly:** build only the missing focused NonTorsion prerequisite;
   qualify scalar-map reconciliation, coordinate/kernel obligations,
   monomial/valuation adapters and both parity kernel instances. Print
   all named declarations/instance; freeze exact source, dependency,
   compiler and axiom receipts before independent review.
5. **Missing obligations only:** coefficient-map reconciliation and the
   small Fin2 vector/monomial adapters. Standard function field,
   coordinate nonzero/on-curve laws, prime-kernel facts and both valuations
   are reused. No field isomorphism, secant identity, local DVR, valuation,
   Wronskian or height theorem is reproved.
6. **Inheritance:** the concrete coordinates and exact S3 equation come
   from the existing standard-field algebra. Prime ideals are inherited
   as evaluation kernels into that field. Exact ratio values are direct
   instances of the existing two valuations. N26 supplies the odd target
   equation and nonzero coordinates. No structure supplies spread/FEI
   implicitly; the analytic obligation is unchanged and explicit.

## Fidelity and boundaries

| Obligation | Exact object/hypotheses | Initial status |
| --- | --- | --- |
| Constants adapter | same existing standard field and scalar tower | kernel checked |
| Nonzero coordinate vector | t≠0 | kernel checked |
| Exact S3at equation | original target equation | kernel checked |
| Prime ideal and coordinate exclusion | actual aeval kernel | kernel checked |
| S3poly membership | exact same kernel | kernel checked |
| Infinity mono-ratio value | t≠0; existing infinity valuation | kernel checked |
| Target mono-ratio value | target equation, 2≠0, Y≠0, t≠0 | kernel checked |
| E0 parity kernels | N25/N26 exact target expressions | kernel checked |
| Circuit spread, FEI, completed CurveModel | no new claim | open |

The algebraic results may apply even on singular members where the local
hypotheses suffice. They are not a genus-one or global height theorem.
No last-fall-degree conclusion is asserted without the remaining FEI
premise of the already-proved N23 adapter.
