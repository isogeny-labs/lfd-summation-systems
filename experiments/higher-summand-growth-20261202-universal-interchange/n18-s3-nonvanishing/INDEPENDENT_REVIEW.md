# Independent review: literal S3 polynomial nonvanishing

Reviewer: root, independent of the source author. **Accept the exact
field-valued component**, including its explicit characteristic-two boundary.
`root-review-receipt.json` binds the reviewed final source, successful compiler
output, three exact declaration names, permitted axiom sets, pinned manifest,
and N12 dependency. No additional Lean execution was performed in this review.

The object is the literal `s3Polynomial` from N12. The theorem states that it
is nonzero as a polynomial for every x,y under `(2:K) != 0` and
`4*a^3+27*b^2 != 0`. It neither assumes that x,y lie on a curve nor claims
that its value is nonzero at every third coordinate.

If the polynomial were zero, its coefficient of degree two gives
`(x-y)^2=0`. The field has no zero divisors, so x=y. At equal coordinates,
the linear coefficient is `-4*(x^3+a*x+b)`. The proof cancels only the
nonzero product 2*2 and obtains `E=x^3+a*x+b=0`.

Write the constant coefficient as `C=(x*x-a)^2-4*b*(x+x)`. The exact identity

    (3*x^2+a)^2 = C + (8*x)*E

then gives a square equal to zero, hence `a=-3*x^2`. Substitution into E
gives `b=2*x^3`. These relations make `4*a^3+27*b^2` zero by ring algebra,
contradicting the stated premise. This argument never cancels 3 and remains
valid in characteristic three. It does require a field/domain for eliminating
square-zero elements; no arbitrary-ring nonvanishing claim is made.

The formal negative guard correctly uses `ZMod 2`, a=0, b=1, x=y=0. Its
literal S3 polynomial is zero while the discriminant expression is 1. The
two closed modular facts use ordinary kernel `decide`, not native evaluation.
The guard therefore demonstrates why the `two_ne` premise cannot be silently
removed. The preceding failed compiler attempt concerned only the explicit
closed modular reductions, and is not presented as qualification evidence.

All three successful axiom lists contain only `propext`, `Classical.choice`,
and `Quot.sound`. No project axiom, placeholder, or resource-limit override
occurs. Higher-arity polynomial nonvanishing still needs the degree-drop and
root-product induction. Nonvanishing on a whole grid at one common target,
target existence, and the full growth theorem remain separate conclusions.
