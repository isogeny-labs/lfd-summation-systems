# N45 qualified checkpoint: actual coordinate support of at most six points

## Qualified endpoint

For an algebraically closed field K, the existing standard short curve
W=shortCurve(a,b) with W.Δ≠0 and 2≠0, and a target (t,Y) with
Y²=t³+a*t+b, Y≠0 and t≠0, the actual two coordinates

```text
x = GrowthNonTorsionInfinity.fieldX W
z = GrowthNonTorsionInfinitySecant.companionX W a b t Y
```

have a common finite support S on the existing W.Point carrier such that

```text
S.card <= 6,
0 in S,
R = pointOfSquare a b hDelta t Y hR in S,
P not in S -> for i:Fin 2,
  pointValuation a b h2 P (HigherSummandFunctionField.coordinates a b t Y i) = 1.
```

S is exactly the union of the two actual nonunit support finsets supplied
by N46, not a hypothetical support or a coarse norm-root enclosure. Each
individual support has cardinality at most three. The definition and unit
statements retain the original variable order x, then companion z.

Source: `formal/ICFallDegrees/GrowthEllipticCoordinateSupport.lean`.
SHA256: `dacd643bb14be89daee3313293bd5b010f4ddfde098e489dd0edd2a8c19d1d87`.
Git blob: `62c980de68900c939d08655f8f1a69e2571acce5`.

The sole executor `/root/interchange_proof` ran, in `formal/`,

```text
lake env lean -o .lake/build/lib/lean/ICFallDegrees/GrowthEllipticCoordinateSupport.olean ICFallDegrees/GrowthEllipticCoordinateSupport.lean
```

The final command exited zero in 23.845 seconds, wrote the importable
artifact, and printed all 26 exact selected declarations with only
propext, Classical.choice and Quot.sound. There are no final warnings or
errors. Lean is 4.19.0 at 6caaee842e94; Mathlib is
c44e0c8ee63ca166450922a373c7409c5d26b00b. The compile-log SHA256 is
`f77ba6f442d2acc5f1ae893907f989dc6dc0eb9e1acd63b1bc8d2305c28edaaf`.

## Exact local pole laws

The generic numerator product law is the existing literal discriminant
identity with the two actual curve equations substituted:

```text
N+ = companion(a,b,x,t) + 2*y*Y
N- = companion(a,b,x,t) - 2*y*Y
N+*N- = (x-t)^2 * companionConstant(a,b,x,t).
```

The existing actual field x is not a scalar constant, so x−t is nonzero
in the function field. Dividing there gives the exact identity

```text
z * image(coordinateNumerator a b t (-Y))
  = image(coordinateCompanionConstant a b t).
```

Both sides are bound by map lemmas to displayed elements of the existing
coordinate quotient and the exact secant expression. This calculation
does not invert x−t in any finite-point local ring.

Every coordinate-ring image is regular at every actual finite point by
the qualified N42 law, including branch points. Thus x has no finite
poles. At a finite point (s,U) with s≠t, the point evaluation of x−t is
nonzero, so its actual valuation is one. The displayed quotient for z is
regular there. The stronger value-one statement retains a nonzero
numerator residue explicitly.

At the opposite point (t,−Y), the denominator vanishes. The numerator N−
instead has residue 4Y², nonzero from precisely 2≠0 and Y≠0, and hence
valuation one. The cancellation identity then bounds V(z) by the value
of the coordinate-ring constant coefficient, at most one. Equality of
ordinate squares shows that every finite point above t is the target or
its opposite. Consequently this covers every finite point except R.

The already-qualified infinity and target calculations transfer to the
same N43 Point-indexed valuation family. With exp(n)=ofAdd(n), the exact
values and regularity are:

| Function | Unique pole | Pole value | Other distinguished point | Value there |
| --- | --- | --- | --- | --- |
| x | infinity 0 | exp(2) | target R | 1 if t≠0 |
| z | target R | exp(2) | infinity 0 | 1 if t≠0 |

At every point other than its stated pole, each function has value at
most one. These are regularity statements; z may have zeros away from R,
so value one is not asserted at every non-target point. The target and
infinity are distinct existing points by N43's pointOfSquare_ne_zero.
Local cancellation and regularity need no algebraic closure. The global
wrappers keep the explicit discriminant and target guards.

## From the actual product formula to cardinality

N46 defines functionSupport by filtering a proved finite fraction
enclosure with the predicate that the actual value differs from one.
For f≠0, membership is exactly that predicate, and its valueExponent is
the integer recovered from the actual nonzero valuation. Positive
exponents denote poles. Under algebraic closure the proved actual
product formula yields the exponent sum zero on that exact support.

The small generic finite-integer lemma card_le_pole_order_add_one is
proved using Finset.sum_erase_add, Finset.sum_le_sum and
Finset.card_erase_add_one. If a finite support has sum zero, exponent d
at its sole pole, nonzero exponents at each support point, and
nonpositive exponents at every other point, removing the pole leaves a
sum of −d. Every remaining integer exponent is at most −1, so there are
at most d remaining points. The resulting cardinality bound is d+1.

The actual functionSupport_card_le_of_unique_double_pole theorem
instantiates this law with N46's actual support, exponent and product
formula and d=2. Its premises are an exact pole value and regularity
elsewhere on the actual point family; it has no assumed product-law or
height-model premise. Applying it to the exact x and z gives each
support cardinality at most three. Finset.card_union_le then bounds
their union by six. Repeated zeros are counted with their integer
multiplicity in the zero-sum proof; only the justified cardinality
inequality passes to distinct points. No disjointness of the two
supports or claim of exactly six points is needed.

Infinity belongs to the x support because exp(2)≠1, without any target
guard. The actual target belongs to the z support under the target
guards. Outside the union, exact support membership gives value one for
each literal coordinate; the companion's nonzero premise is supplied
by t≠0. The total zero convention in N46's support and exponent
definitions is never used to assert a false valuation identity for
zero.

## Stable downstream interface

The N47 common-pole consumer uses exactly these public declarations in
ICFallDegrees.GrowthEllipticCoordinateSupport:

```text
pairSupport a b hDelta h2 t Y
pairSupport_card_le_six a b hDelta h2 t Y hR hY ht
zero_mem_pairSupport a b hDelta h2 t Y
target_mem_pairSupport a b hDelta h2 t Y hR hY ht
coordinates_value_eq_one_of_not_mem a b hDelta h2 t Y ht P hP i
```

The final equality refers to HigherSummandFunctionField.coordinates,
not to a new coordinate vector. Algebraic closure is required only for
the product/count theorems. The support and unit interfaces apply over
an arbitrary field with their explicit nonzero and discriminant guards.
No differential-constant coefficient support is added to S. The later
Wronskian/height proof must use the established coefficient cancellation
or the literal unscaled monomial families as appropriate.

## Qualification history and custody

The original six-field gate and its receipt predate formal source. The
first candidate's only diagnostic was an explicit nonsingularity proof
argument omitted in a rewrite of the auxiliary residue-unit theorem.
The existing hns was supplied, changing no theorem statement. Attempt 2
then checked all eighteen pole/cancellation audits. Its source, log,
receipt and STAGED_POLES_CHECKPOINT remain preserved independently of
later edits.

SUPPORT_COUNT_PLAN was written before the finite-integer append and
records the agreed N46/N47 signatures before the actual support append.
Attempt 3 checked the nineteen-audit pole/arithmetic stage. After N46
was qualified and its exact consumer signatures inspected, attempt 4
checked the complete 26-audit source unchanged. Final -o qualification
used those same source bytes. The author verified final source/blob,
all direct import hashes, manifest, log, exact audit names and permitted
axioms without running another compiler. Independent semantic review
is a separate handoff.

The direct frozen project dependencies are:

| Source | SHA256 |
| --- | --- |
| GrowthEllipticPlaces.lean | c754474102d9e6449a88443b2f398f072dfa0b070adb7523e5e8019d4335b893 |
| HigherSummandFunctionField.lean | 5158565cfd3b2845dbfea9709c7aece4afa4b3a1bdcfafded255712321f874c5 |
| GrowthEllipticProductFormula.lean | 19a08decab99391255c7f6fb963f5dcfa1e4c8e2e8bca3d50605ff5796066240 |

The manifest SHA256 remains
`98e57d45224a5d6b50996badf5fa6485cb52820f41e815f7c05d49f21eca4547`.
No predecessor source, dependency source, manifest, toolchain, resource
limit or scientific control was changed. N41 retains its qualified
source bytes. This component proves actual local poles and the common
coordinate support bound. It does not itself assert the later global
differential height, circuit spread, FEI, final growth theorem, hosted
CI run, or paper replay.
