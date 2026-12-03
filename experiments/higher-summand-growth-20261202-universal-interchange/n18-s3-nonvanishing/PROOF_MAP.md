# N18 literal S3 nonvanishing: instance gate

Parent PR: #365. Source owner: `/root/interchange_review`.
The root coordinator will independently review this bounded proof; the
existing proof worker retains sole Lean/Lake execution ownership.
This gate is written before the N18 source edit or compilation.

## Exact endpoint

For a field K, parameters a,b, and coordinates x,y, assume

    (2 : K) ≠ 0,
    4*a^3 + 27*b^2 ≠ 0.

Then the actual `HigherSummandRecursion.s3Polynomial a b x y` is nonzero.
The object is the N12 literal coefficient polynomial, with no replacement
geometric predicate or assumed root/curve correspondence. Characteristic
three remains allowed; characteristic two is explicitly excluded.

## Six-field gate

1. **Structure above:** `Field K`, the existing `Polynomial K`, its
   coefficient function, N12 `s3Coeffs` and `s3Polynomial`, and the field's
   absence of zero divisors. No new resultant, curve, or source structure.
2. **Named laws reused as stated:** N12 `s3Polynomial_coeff`; the existing
   `quadraticCoeffs`; `Polynomial.coeff_zero`; `mul_eq_zero` and nonzero
   products; `sub_eq_zero`; ring normalization and linear combinations of
   polynomial equalities. No geometric Semaev vanishing law is used.
3. **Instance binding:** the extracted coefficients are exactly
   `(x-y)^2`, `-2*((x+y)*(x*y+a)+2*b)`, and
   `(x*y-a)^2-4*b*(x+y)`. A zero polynomial makes all three zero. Only the
   product 2*2 is cancelled; no division or cancellation by 3 occurs.
4. **Assembly probe:** compile a helper extracting the singular parameter
   relations from a zero literal S3 polynomial, the discriminant-contradiction
   endpoint, and one exact characteristic-two negative guard. Print all
   three declarations' axioms and bind the final source/log/dependency hashes
   in the execution receipt before qualification.
5. **Missing components only:** algebra from the three literal coefficients
   to x=y, a=-3*x², b=2*x³, followed by the discriminant contradiction.
   Reuse the bound coefficient formula; do not rebuild S3 or its tensor.
6. **Inheritance:** coefficient extraction is inherited from N12; square-zero
   elimination from the field's domain structure; cancellation of four from
   two_ne; all parameter and discriminant simplifications from ring laws.
   No nonsingularity class, elliptic-curve construction, point existence,
   leading-degree assumption, or projective argument is introduced.

## Independent algebra roadmap

If the polynomial is zero, its quadratic coefficient gives (x-y)²=0,
hence x=y. Its linear coefficient then gives

    -4*(x³+a*x+b)=0.

Because two_ne implies 2*2≠0, set E=x³+a*x+b=0. The constant coefficient
is C=(x²-a)²-8*b*x=0. The exact ring identity

    (3*x²+a)² = C + 8*x*E

gives 3*x²+a=0. Therefore a=-3*x², and E=0 yields b=2*x³. Substitution
then gives 4*a³+27*b²=-108*x⁶+108*x⁶=0, contradicting the hypothesis.
Every step remains valid in characteristic three.

The formal negative guard uses K=ZMod 2, a=0, b=1, x=y=0. The literal
S3 polynomial is zero, while 4*a³+27*b²=1≠0. This distinguishes the exact
endpoint from the false statement that silently omits two_ne.

## Intended declarations and fidelity boundary

- `HigherSummandRecursion.s3Polynomial_eq_zero_forces_singular`:
  under two_ne and a zero literal polynomial, x=y and the displayed
  singular parameter relations hold.
- `HigherSummandRecursion.s3Polynomial_ne_zero`:
  the requested nonzero-discriminant, two_ne endpoint for every x,y.
- `HigherSummandRecursion.characteristic_two_nonzero_disc_zero_s3`:
  exact counterexample to dropping two_ne.

All three must compile with only `propext`, `Classical.choice`, and
`Quot.sound` permitted. No placeholders, extra axioms, manifest changes,
or raised resource limits are allowed. Compiler remains Lean 4.19.0 and
Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

The theorem asserts nonzero as a coefficient polynomial, not nonzero at
every field value. It does not prove the higher-arity family nonzero,
root-grid nonvanishing, target existence, normalized-source equality, or
any analytic growth claim. Those require their own quantified statements.
