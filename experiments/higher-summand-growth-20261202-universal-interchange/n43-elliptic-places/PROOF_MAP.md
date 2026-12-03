# N43: actual points, finite fibers, and the coordinate product formula

Status: six-field gate written before source edits. Source author and owner:
`/root/interchange_review`; independent reviewer: root. The sole Lean/Lake
executor remains `/root/interchange_proof`. This is continuation work after
the frozen N12–N40 grouped snapshot prepared under PR #370; root owns the
tracking and publication records. Proposed source:
`formal/ICFallDegrees/GrowthEllipticPlaces.lean`. No earlier source or frozen
evidence may be modified. No additional source split is planned.

## Exact carrier and target

Let K be a field, W=`shortCurve a b`, assume `(2:K)≠0` and `W.Δ≠0`, and for
the global degree sum assume `IsAlgClosed K`. Use exactly `W.Point`, whose
constructors are its existing point at infinity and nonsingular affine
points. Define the valuation of a point by those constructors: the existing
infinity valuation at zero, and N39's actual unified finite valuation at a
`Point.some` constructor. No new point/curve model or abstract valuation
family is assumed.

For each t, form the actual finite ordinate set

```text
(X²-C(cubic a b t)).roots.toFinset.
```

Attach its membership proofs and map each ordinate to the existing
`Point.some`, using its root equation and the existing nonzero-discriminant
nonsingularity theorem. This is the finite fiber over t. It excludes infinity,
contains exactly the finite points with abscissa t, and distinct fibers are
disjoint. If cubic(t)=0 the fiber is the branch singleton. Otherwise, over an
algebraically closed field choose Y²=cubic(t); the fiber is the distinct pair
(t,Y),(t,-Y). Distinctness uses 2≠0 and Y≠0.

For a nonzero actual coordinate-ring element u, let N be its existing norm
`Algebra.norm K[X] u`. Define the finite support enclosure as infinity plus
the union of these fibers over `N.roots.toFinset`. The target coordinate
product formula is

```text
P outside support(u)  ->  V_P(image u)=1,
product over P in support(u) of V_P(image u) = 1.
```

The finite product before adding infinity is exactly `ofAdd(-natDegree N)`;
the existing infinity value is `ofAdd(natDegree N)`. Nonzero u is explicit;
the zero function has no finite valuation support and is not covered by that
claim. A nonzero constant has an empty finite norm-root union and is covered.

## Six-field gate

| Field | Concrete assembly |
| --- | --- |
| **1. Structure above** | Actual `WeierstrassCurve.Affine.Point`, existing standard coordinate/function fields and valuations, polynomial roots and rootMultiplicity, Finset attachment/image/biUnion, finite products, existing norm degree. |
| **2. Theorems used as stated** | `equation_iff_nonsingular_of_Δ_ne_zero`, actual point constructors and `Point.some_ne_zero`; `Polynomial.X_pow_sub_C_ne_zero`, `mem_roots`, polynomial evaluation, `IsAlgClosed.exists_pow_nat_eq`, square-equality factorization; N39's actual finite valuations; N42's agreed exact norm-fiber and norm-evaluation-unit laws; `Finset.prod_biUnion`, `Polynomial.count_roots`, `Multiset.toFinset_sum_count_eq`, `Polynomial.natDegree_eq_card_roots (IsAlgClosed.splits N)`, `Finset.prod_pow_eq_pow_sum`; existing `infinityValuation_map` and `coordinateValue`. |
| **3. Object/predicate/morphism** | The finite fiber is composition of the existing quadratic-root finset, attachment, and existing Point.some. Each proof-dependent point constructor is identified using coordinate equality and proof irrelevance. The norm is the existing algebra norm, not a defined surrogate. Every V_P is the actual previously constructed valuation on W.FunctionField. |
| **4. Assembly probe** | First qualify root membership, actual fiber membership/coverage/disjointness, and branch/pair forms. After N42's exact source is importable, derive the product over one fiber, then support outside norm roots, then product over the finite union and infinity cancellation. Queue all focused compiles through the sole executor and preserve diagnostics. |
| **5. Missing components only** | Point/fiber adapters, a finite support enclosure from norm roots, and assembly of the existing local fiber products into the coordinate product formula. No point DVR, conjugation, root multiplicity, norm, or local product formula is reproved. |
| **6. Inheritance** | Global Δ≠0 supplies nonsingularity of every actual quadratic root. N42 supplies both the nonbranch pair product and the single branch value with the same exponent −rootMultiplicity(N,t). Disjointness permits the finite union product. Algebraic closure makes the sum of all root multiplicities equal the norm degree. The actual infinity valuation cancels that finite degree exactly. |

## Agreed N42 interface and qualification boundary

The sole proof worker owns `GrowthEllipticNormFiber.lean`. Its agreed
namespace is `ICFallDegrees.GrowthEllipticNormFiber`, with these endpoints:

* `norm_fiber_nonbranch (a b t Y) hns h2 hY u hu` gives
  `V(t,Y)(image u)*V(t,-Y)(image u)=ofAdd(-rootMultiplicity(N,t))`.
  The opposite nonsingularity proof is N39's `short_nonsingular_neg`.
* `norm_fiber_branch (a b t) hns h2 u hu` gives the single branch value
  `V(t,0)(image u)=ofAdd(-rootMultiplicity(N,t))`.
* `finitePointValuation_norm_eval_ne_zero` gives value one whenever
  `N.eval t≠0`; it needs no additional u≠0 premise.
* Coordinate integrality and existing norm nonvanishing are also available
  in its planned interface.

At this gate N42 is under authoring; none of its statements is called
qualified by this plan. N43 must wait for its exact successful importable
source receipt before qualification. Any semantic interface change must be
reported to root before adapting this gate's intended theorem.

## Proof chain and edge cases

The quadratic is nonzero of degree two, so roots membership is exactly its
zero evaluation, hence Y²=cubic(t). `Point.some` injectivity reduces equality
to its two coordinates. This gives fiber membership and disjointness without
an algebraic-closure hypothesis. The same calculation gives the branch
singleton (a square zero implies zero) and the pair description for any
chosen square root. The two ordinates are distinct exactly where the
nonbranch product needs them; a branch point is never counted twice.

Algebraic closure supplies a square root for every t. Split cubic(t)=0 before
forming the product over a fiber. The singleton product uses N42's branch
law. The distinct-pair product uses its nonbranch law. Both produce the same
norm multiplicity exponent, without choosing or comparing a new valuation.

For a nonzero u, its actual norm is nonzero by the existing basis norm
criterion. If a finite point is outside the norm-root fibers, its abscissa is
not a root of N, so N42 gives value one there. Infinity is explicitly included
in the support enclosure. This proves a finite bound on every nonunit value,
not merely a finite list of guessed zeros.

Disjoint fibers allow `prod_biUnion`. The repeated-root count is recovered
from `count_roots` and `toFinset_sum_count_eq`; the algebraically closed
splitting theorem identifies that count with natDegree N. Thus taking a
Finset of distinct abscissas does not discard norm multiplicities. Finite
exponent arithmetic then gives `ofAdd(-natDegree N)`. The existing infinity
formula at the coordinate image is `ofAdd(natDegree N)` for nonzero u, and
their product is one.

## Limits and verification

This is an explicit actual-point family and a proved coordinate-function
product formula. It does not presume a Dedekind structure on the affine
coordinate ring, an abstract classification of all closed places, a residue
degree theorem, an assumed divisor theory, or a global product law. General
field fractions, additive order packaging, global heights, common cofactor
pole bounds, circuit spread and FEI are subsequent consumers unless a small
immediate corollary is separately agreed with root.

Pin Lean 4.19.0 and Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b. Require
actual exit-zero compilation, exact source/log/manifest/dependency receipts,
selected axiom answers using only propext/Classical.choice/Quot.sound, and
root's independent exact-source review. No additional Lean owner, new axiom,
placeholder in qualified source, native evaluation, resource-limit override,
or paid compute. Preserve all failed candidate diagnostics.
