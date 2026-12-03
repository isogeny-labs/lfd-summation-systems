# Independent review: N31 actual derivation at infinity

## Verdict and exact source

**Pass for the stated local infinity estimate.** I independently read the entire qualified source and checked the source-bound compiler evidence. This review does not run Lean again. The theorem uses the actual N28 unscaled derivation on the standard short-curve coordinate quotient and fraction field, and the existing norm-degree infinity valuation.

The source is `formal/ICFallDegrees/GrowthEllipticDerivationInfinity.lean`, SHA256 `9e8cd7c7c960c1ed32929f57431c91b3274811b25c592079448b41860e560e63`, Git blob `9fb20f7334f130a45b496a2de4a22efda3c24e52`. The exact final command recorded in `summary.json` exited zero in 9.779 seconds and printed exactly ten permitted axiom lists. The source, log, manifest, direct dependency, printed declaration names, axiom maps, and final command were independently matched.

## Semantic checks

The polynomial degree argument uses `WithBot ℕ`, with zero degree equal to bottom. The derivative-successor inequality is proved by splitting the derivative-zero case and otherwise converting the existing strict degree inequality. Thus constants, characteristic-dependent leading-coefficient cancellation, pth powers, and the zero polynomial remain covered. No equality of derivative degrees is assumed.

In the actual coordinate basis, the formula is

```text
δ(P(x)+Q(x)y) = [2(x³+a x+b)Q′(x)+(3x²+a)Q(x)] + 2P′(x)y.
```

This follows from the qualified N28 derivation values and the actual quotient relation. The constant and linear coefficient positions are correct: the derivative of P contributes to the y coefficient, and differentiation of Qy contributes to the constant coefficient. The existing exact norm-degree formula is then applied to this representation. Its two weights give bounds `2 deg Q+4` and `2 deg P+1`, each at most the input norm degree plus one. The proof preserves the zero and singular-member cases and uses no characteristic assumption.

The transition from `degree` to `natDegree` occurs only after the input and derivative are separately known nonzero, using nonvanishing of their actual algebra norms. The coordinate-value zero branches are explicit. The value convention is the existing one: x has value `ofAdd 2` and y has value `ofAdd 3`. Consequently

```text
V∞(δf) ≤ ofAdd 1 * V∞(f)
```

means ordinary infinity order can decrease by at most one. The sign has not been reversed.

The generic division lemma uses the quotient rule with numerator `g*Df-f*Dg`. Both summands have value at most `c*V(f)*V(g)`; division by `V(g)²` cancels one denominator factor. This gives a factor c, not c². Its explicit g=0 branch is valid for total field division. The nonzero branch derives `V(g) ≠ 0` from the field valuation, so cancellation is justified. The final field theorem uses actual fraction-field surjectivity; it is not restricted to coordinate-ring images. The iterate theorem uses the same unscaled derivation and adds the exponent once per derivative, including n=0 and f=0.

## Scope and inheritance

The theorem is valid over every field for all a,b. No assertion of nonsingularity, a global curve divisor theory, finite-place regularity, a product formula, common pole bounds, circuit spread, or FEI is added. It is specifically an estimate for δ; the normalized derivation δ/(2y) can have finite poles and is not substituted. N28 remains frozen. Its actual coordinate-basis identity is also suitable for the planned coefficient-field base-change compatibility proof.

This review accepts the exact local mathematical statement and the recorded qualification, not a new whole-project replay or hosted CI result.
