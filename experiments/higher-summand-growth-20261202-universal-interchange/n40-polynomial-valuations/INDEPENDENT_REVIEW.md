# Independent review: N40 polynomial multiplicity at actual point valuations

## Verdict and exact source

**Pass for the generic root-factorization adapter and both actual local instances.** I read the complete final source and gate and verified the qualification evidence without rerunning Lean. The source is `formal/ICFallDegrees/PolynomialValuationMultiplicity.lean`, SHA256 `b3d7d03e8ad6fa34a328117f579ab929f58bf28cfde4125d862a2a0952a4ba86`, Git blob `3539ccb80e89e733020be2e068fbb181573e1238`. The final command exited zero in 5.852 seconds with exactly four permitted axiom lists. All source, log, dependency/import, manifest, command, name, and axiom-map bindings match.

## Generic statement and edge cases

For a nonzero polynomial P, the proof applies the existing exact factorization

```text
P=(X-C(t))^m * Q,  m=P.rootMultiplicity(t),  (X-C(t)) does not divide Q.
```

The standard root/divisibility equivalence makes Q(t) nonzero. The explicit residue-unit premise then gives v(φQ)=1. Ring-hom and valuation multiplicativity yield exactly `v(φP)=v(φ(X-C(t)))^m`. This is the existing root multiplicity, including repetitions; it is not the cardinality of a distinct-root set.

The generic law does not assume φ is injective or that v is discrete. It is valid in an arbitrary linearly ordered commutative value group with zero under the stated residue-unit condition. If the image of X-C(t) is zero, a positive multiplicity gives value zero on both sides; a zero multiplicity gives the residual unit value. The zero-polynomial exclusion is necessary and present: the total convention for rootMultiplicity at zero would otherwise give an incorrect value-one conclusion. Nonzero constant polynomials and roots of multiplicity zero are covered.

## Actual curve instances

The polynomial point-evaluation adapter uses the existing AdjoinRoot coefficient evaluation map. Its source is the actual K[X]→CoordinateRing inclusion, and its output is ordinary P.eval(t). The valuation instances compose that inclusion with the actual coordinate-to-standard-function-field embedding; there is no substitute polynomial coordinate.

For the existing nonbranch target valuation, the original point equation, nonsingularity, and point-not-opposite premises remain explicit. The source image of X-C(t) is exactly fieldX minus constants(t), whose existing value is `ofAdd(-1)`. Thus the polynomial value is `ofAdd(-m)`, with no missing scalar or altered normalization. This theorem retains the full affine Weierstrass carrier and is not restricted to short curves.

For the short-curve branch valuation, N37's root and nonzero derivative guards are retained. The same polynomial generator has value `ofAdd(-2)`, so the result is `ofAdd(-2*m)`. The factor two is preserved all the way through the integer cast and multiplicative-power conversion. No extra characteristic-two exclusion is added to the guarded branch calculation. In each case the residual Q becomes a unit because its actual point evaluation is nonzero.

## Scope

No algebraic closure, splitting hypothesis, point enumeration, or global discriminant is needed for these local calculations. The source does not sum multiplicities, identify norm fibers, prove finite support, construct a divisor, or assert a product formula or height bound. Those later steps must use the actual norm polynomial and account for a branch fiber once. The final source's last repair only normalizes the integer product in the branch exponent; the mathematical statement and guards are unchanged.

This review accepts the exact local formulas and source-bound kernel qualification, without a new control run, whole-project build, or hosted CI claim.
