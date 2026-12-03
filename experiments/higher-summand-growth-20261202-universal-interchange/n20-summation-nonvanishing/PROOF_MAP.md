# N20: polynomial nonvanishing of every canonical summation stage

Lead: LFD-HIGHER-SUMMAND-GROWTH, parent PR #365, 2026-12-02 Pacific. This six-field gate precedes implementation of `formal/N20SummationNonvanishing.lean`. The source author owns that module and this directory. The proof worker retains sole Lean/Lake execution ownership. Preceding modules remain frozen.

## Exact target

For every field K, parameters `a b : K`, sequence `u : ℕ → K`, and stage j:

```text
(2 : K) ≠ 0 → 4*a^3 + 27*b^2 ≠ 0 →
  HigherSummandRecursion.summationPolynomial a b u j ≠ 0.
```

This is nonvanishing as a polynomial in the remaining final coordinate. It does not assert nonzero evaluation at every value of that coordinate or on every grid point. No generic-position, pairwise-distinct, exact-full-degree, or geometric nonvanishing assumption is present. Characteristic three remains allowed; characteristic two is explicitly excluded, as the N18 negative control requires.

## Six-field gate

| Field | Concrete assembly |
| --- | --- |
| **1. Structure above** | `Field K`, `Polynomial`, `Polynomial.map`, algebraic closure, and the existing padded resultant/Newton product API. The successor lives in K[T]. Its eliminated-variable polynomial lives in `(K[T])[Z]`. |
| **2. Existing theorem used as stated** | N17 `paddedResultant_coeff_padding_two`; N11 `exists_newtonPrefix_factorization_of_splits`; N9 `paddedResultant_split_root_product`; N18 `s3Polynomial_ne_zero`; N12 `interchangeQw_s3Tensor`, `s3Polynomial_eval`, `s3_swap_last`, `map_s3Polynomial`, `summationPolynomial_degree`, and `map_summationPolynomial`. Mathlib supplies coefficient-map laws, leading-coefficient nonvanishing, nonzero products, and algebraic-closure splitting. |
| **3. Object/predicate/morphism** | The source object is the actual N12 `summationPolynomial`. The predicate is polynomial inequality to zero. The maps are K→K[T] by `Polynomial.C` and K→AlgebraicClosure K by `algebraMap`. No replacement summation family or assumed root-evaluation predicate is introduced. |
| **4. Assembly probe** | First elaborate the map law for the existing Newton prefix and the exact tensor-root factor identity. Next compile the generic one-step nonvanishing statement for a nonzero polynomial P that splits at its actual degree. Then induct over an algebraically closed field and descend the entire family via N12 naturality. A source-bound receipt is required before qualification. |
| **5. Missing components only** | Newton-prefix map adapter; tensor-root factor identification; split-polynomial successor nonvanishing; algebraically closed-field family induction; arbitrary-field descent. Existing factorization, root multiplicities, padded degree reduction, literal S3 nonvanishing, and recursive degree bounds are reused. |
| **6. Inheritance** | The padding factor is inherited from N17, multiplicities and empty roots from N11/N9, nonzero S3 factors from N18, nonzero leading amplitude from polynomial field theory, and base change from N12. The final field and discriminant hypotheses suffice; all splitting conditions are confined to intermediate results. |

## 1. Exact factor identity before nonvanishing

Let `Q = s3Tensor a b x`. The polynomial

```text
(paddedPolynomial 2 (interchangeQw Q)).eval (Polynomial.C alpha)
```

has coefficients in K[T] and initially represents `s₃(a,b;x,T,alpha)`. The required exact equality is

```text
(paddedPolynomial 2 (interchangeQw (s3Tensor a b x))).eval (C alpha)
  = s3Polynomial a b x alpha.
```

It holds already over any commutative ring. Rewrite `interchangeQw_s3Tensor`, use `s3Polynomial_eval` over K[T], swap the final two S3 arguments by `s3_swap_last`, and recover the univariate polynomial with `map_s3Polynomial C`, `Polynomial.eval_map`, and `Polynomial.eval₂_C_X`.

This is a polynomial identity in T. Agreement at finitely many field values is neither assumed nor used. It binds the root-product factor to the exact N18 polynomial, including its coordinate orientation.

The auxiliary Newton-prefix map law is likewise an equality of existing polynomials:

```text
(newtonPrefix alpha n).map f = newtonPrefix (fun i => f (alpha i)) n.
```

Induction uses only the existing Newton recursion and polynomial coefficient-map laws. Current padded modules were searched for this adapter; no existing declaration was found under either map-prefix naming order.

## 2. Generic split-polynomial successor

Work over a field K with `2≠0` and nonzero `4a³+27b²`. Let P be any nonzero polynomial in K[Z], with `P.natDegree≤d` and `P.Splits (RingHom.id K)`. The intended statement is

```text
interchangeLeftInner d P.coeff (s3Tensor a b x) ≠ 0.
```

Set `r=P.natDegree`. N11 supplies an indexed factorization retaining multiplicity:

\[
P=\operatorname{C}(\operatorname{lc}P)
  \prod_{i<r}(Z-\operatorname{C}(\alpha_i)).
\]

Map coefficients by `C : K →+* K[T]`. Write `P_C=P.map C`, and let
`G i = interchangeQw (s3Tensor a b x) i`. Then `P_C.coeff i=C(P.coeff i)`, and `P_C.natDegree≤r` by `Polynomial.natDegree_map_le`. Reconstruct it at prescribed degree r and transport the existing factorization by the Newton-prefix map adapter.

N17 gives the exact identity

\[
\operatorname{Res}^{\mathrm{pad}}_{d,2}(P_C,G)
=G_2^{d-r}\operatorname{Res}^{\mathrm{pad}}_{r,2}(P_C,G).
\]

The literal S3 coefficients give `G₂=(C x-T)²`. This is a nonzero polynomial because `Polynomial.X_ne_C x` shows `T≠C x`; its powers are nonzero in the polynomial domain K[T]. The argument concerns the polynomial T, not a chosen scalar value equal or unequal to x.

N9 then gives

\[
\operatorname{Res}^{\mathrm{pad}}_{r,2}(P_C,G)
=\operatorname{C}(\operatorname{lc}P)^2
  \prod_{i<r}s_3(a,b;x,\alpha_i,T).
\]

The amplitude is nonzero by `Polynomial.leadingCoeff_ne_zero` and `Polynomial.C_ne_zero`. Each factor is nonzero by N18 `s3Polynomial_ne_zero`, using the original characteristic and discriminant assumptions. A finite product of nonzero polynomials in K[T] is nonzero. No root is required to be distinct.

If `r=0`, the root product is empty and equal to 1; a nonzero constant P still has nonzero leading amplitude. The full result is then `G₂^d * C(P.coeff 0)^2`. No positive-degree premise or special witness root is introduced. If `r=d`, the padding factor has exponent zero. These boundary cases stay inside the same proof.

## 3. Family induction and descent

First prove the family statement over a field K with `[IsAlgClosed K]`:

* Stage zero is exactly N18 `s3Polynomial_ne_zero a b (u 0) (u 1)`.
* For stage `j+1`, use the induction hypothesis for P=`summationPolynomial a b u j`, N12's upper bound `P.natDegree≤2^(j+1)`, and `IsAlgClosed.splits P`. Apply the preceding one-step theorem with x=`u(j+2)` and d=`2^(j+1)`.

The induction proves P is nonzero but does not assert its degree is the maximal bound. N17 accounts for every possible degree drop.

For an arbitrary field K, let L=`AlgebraicClosure K` and f=`algebraMap K L`. Injectivity of f transports `2≠0` and `4a³+27b²≠0`. Apply the algebraically closed-field result to parameters f(a), f(b), and prefix `fun i => f(u i)`.

N12 naturality identifies that polynomial with `(summationPolynomial a b u j).map f`. If the original polynomial were zero, its map would be zero, contradicting the lifted result. All scalar fields, stages, and prefix sequences remain quantified; splitting is absent from the final theorem.

## 4. Source fidelity and limits

| Claim | Actual obligation | Boundary |
| --- | --- | --- |
| Every prefix gives a nonzero final-coordinate polynomial | N12 family, every `u : ℕ → K` and j, field plus `2≠0` and nonzero discriminant | Includes coincident prefix coordinates and degree drops. |
| Root-product factors are nonzero | Exact polynomial tensor-root identity, then N18 | Does not claim the same polynomials are nonzero at every T-value. |
| Padding preserves nonvanishing in this successor | N17 factor plus nonzero polynomial `(C x-T)²` | Does not assert padding preserves nonvanishing for arbitrary scalar-specialized G₂=0. |
| Arbitrary-field result | Algebraic-closure map and N12 naturality | Does not rely on finite-field evaluation uniqueness. |
| Raw grid nonvanishing / target exclusion | Requires a separate chosen-target and root-grid argument | N15's explicit all-grid nonvanishing premise is not discharged by this theorem alone. |
| Native source correctness | Requires existing interpolation and producer binding obligations | N20 concerns the canonical family defined in N12. |

## 5. Inspected source and qualification plan

| Source | Git blob |
| --- | --- |
| N9 root product | `9ab5d30baa5d85e1d709e1dcfa9dd1af376a2619` |
| N11 split adapter / descent | `b48a5cf9f60fdb837d7d29294538fb89ac8e6ef4` |
| N12 canonical recursion | `c4c56b6116cb429d63bc70ed12d0f35d3a7cac1c` |
| N17 degree reduction | `34738fdae4c438a2fbe0d8a8241b39e56b9dffde` |
| N18 S3 nonvanishing | `8c5ad8b794862ccf8675bf50e4691eef84f01041` |

N18's qualified source SHA256 was rechecked as `76f9fa63a69e874ff06f5943440a8009e4454e9a830a63fdf7d9f4f9ad792ef3`. Compiler and dependency pins remain Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

The planned five audits are `HigherSummandPaddedProbe.map_newtonPrefix`, followed by `HigherSummandRecursion.s3Tensor_root_factor`, `interchangeLeftInner_s3_ne_zero_of_splits`, `summationPolynomial_ne_zero_of_isAlgClosed`, and `summationPolynomial_ne_zero`.

The sole execution owner will compile the focused module, record source/dependency hashes and exact audit names, and require only `propext`, `Classical.choice`, and `Quot.sound`. There are no placeholders, new axioms, raised resource budgets, or changes to predecessor source statements in this plan.
