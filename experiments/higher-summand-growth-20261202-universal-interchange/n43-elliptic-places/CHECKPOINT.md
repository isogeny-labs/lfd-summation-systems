# N43 qualified checkpoint: actual coordinate product formula

## Qualified endpoint

For an algebraically closed field K, the actual short curve W with
`W.Δ≠0` and `(2:K)≠0`, and a nonzero u in W.CoordinateRing, N43 constructs
an explicit finite subset S(u) of the existing type W.Point and proves

```text
P not in S(u)  ->  V_P(image u)=1,
product over P in S(u) of V_P(image u) = 1.
```

Here V at the existing zero point is the previously constructed infinity
valuation; V at Point.some is N39's actual finite-point valuation. The
finite support enclosure is infinity plus the fibers over the distinct
roots of the actual norm polynomial `Algebra.norm K[X] u`. Both the family
and the finite product are concrete; no product law is assumed.

Source: `formal/ICFallDegrees/GrowthEllipticPlaces.lean`.
SHA256: `c754474102d9e6449a88443b2f398f072dfa0b070adb7523e5e8019d4335b893`.
Git blob: `debc321113061fe40a5bcbe3930adcd50d7aebf4`.

The sole executor `/root/interchange_proof` ran, in `formal/`,

```text
lake env lean -o .lake/build/lib/lean/ICFallDegrees/GrowthEllipticPlaces.olean ICFallDegrees/GrowthEllipticPlaces.lean
```

The final command exited zero in 11.96 seconds. All twenty-one
selected declarations printed exactly the permitted foundational axioms
propext, Classical.choice and Quot.sound, with no warnings or errors.
Lean is 4.19.0 at 6caaee842e94; Mathlib is
c44e0c8ee63ca166450922a373c7409c5d26b00b. The author verified the exact
source/blob/log/manifest/import/audit bindings and importable artifact
without another Lean run. Root owns the independent semantic review.

## Actual point and fiber construction

The source retains Mathlib's existing Point carrier. A square root ordinate
Y with `Y²=t³+a*t+b` supplies the actual equation; the existing
`equation_iff_nonsingular_of_Δ_ne_zero` theorem supplies nonsingularity.
The point is the existing Point.some constructor. There is no auxiliary
curve or point carrier assumed to represent the original one.

For each t, the finite fiber is formed exactly by

```text
(X²-C(cubic a b t)).roots.toFinset -> attach -> image Point.some.
```

The quadratic is nonzero, so its root membership is exactly the displayed
square equation. The fiber excludes infinity and a given finite point
belongs to it exactly when its actual abscissa is t. Consequently every
finite point belongs to a fiber, and distinct fibers are disjoint. These
membership and disjointness statements do not need algebraic closure.

If cubic(t)=0, its only root ordinate is zero and the fiber is a singleton.
For any chosen square root Y, the fiber is the set of Y and -Y points. When
Y is nonzero and 2≠0, those points are distinct. Algebraic closure supplies
a square root for every t, so every fiber is nonempty. The branch point is
always counted once; the ordinate quadratic's repeated root is never
mistaken for two distinct points.

## From local norm fibers to the finite product

N42 supplies the exact local product over the two nonbranch points and the
single branch value. Both have exponent minus the norm polynomial's root
multiplicity at t. N43 splits the branch case explicitly, applies the
singleton or distinct-pair finite product law, and obtains that common
fiber product. N42 was pending when the gate was written; its final
qualified source is now the exact direct project dependency in summary.json,
SHA256 a9ce4107d42f06de61b7c1c55c50b7b42a98350f4ea4ae6cde45f707c9e92904.
Its independent review is frozen separately.

For nonzero u, the actual norm is nonzero by the existing basis norm
criterion. An abscissa outside its roots has nonzero norm evaluation, so
N42 gives value one at every actual point above it. Adding infinity to the
finite enclosure therefore covers every nonunit value. The enclosure need
not be minimal; its extra value-one points do not affect the product.

Pairwise disjointness permits Finset.prod_biUnion. The finite fiber product
becomes a product over the norm's distinct roots, with each actual root
multiplicity still present in its exponent. `Polynomial.count_roots` and
`Multiset.toFinset_sum_count_eq` recover the full repeated-root count.
Algebraic-closure splitting and `natDegree_eq_card_roots` identify that count
with the norm degree. Thus the finite product is exactly
`ofAdd(-natDegree(norm u))`.

The existing infinity valuation on the same coordinate image is exactly
`ofAdd(natDegree(norm u))` for nonzero u. Infinity is not in the finite
fiber union, so inserting it multiplies the two factors and gives one.
For a nonzero constant the finite union is empty and the same argument
works. The zero coordinate element is excluded from finite support and
product-formula assertions.

## Diagnostics, custody, and scope

The gate and its source-inspection receipt predate the new source. The
first exact candidate, its failure log and its source/log receipt are
preserved. `candidate-repairs.diff` records the complete first-to-final
diff. The only repairs replace a rewrite that affected both occurrences
of Y by an explicit one-occurrence congrArg calculation and use the actual
root names of three existing exponential lemmas. No statement, guard,
carrier, degree, or multiplicity changed. No limit was raised, prior source
modified, or extra Lean process started.

This checkpoint proves the coordinate-function product formula and finite
support on the actual rational point family over algebraically closed
constants. It does not assert an abstract classification of closed places
or assume a Dedekind structure for the affine coordinate ring. General
function-field fractions, additive orders, global heights, cofactor pole
bounds, circuit spread and FEI remain subsequent consumers. The source is
continuation work beyond the frozen N12–N40 publication snapshot; this
local qualification does not assert a new hosted or whole-project replay.
