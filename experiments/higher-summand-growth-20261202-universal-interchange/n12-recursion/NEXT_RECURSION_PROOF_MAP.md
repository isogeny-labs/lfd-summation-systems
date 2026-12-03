# Next proof map: canonical summation recursion and source binding

Lead: **LFD-HIGHER-SUMMAND-GROWTH**, 2026-12-02 Pacific. This is a source-inspection plan for the next work after N11. Its proposed declarations have **not** been proved or type-checked by the author of this map. The N12 implementer owns all Lean/Lake execution. N11's qualification and the independent interchange controls belong to their separate frozen receipts.

The immediate kernel target is `formal/N12SummationRecursion.lean`: the exact S3 coefficient tensor, a right-recursive polynomial family, coefficient-map naturality, finite-prefix dependence, the last-variable degree bound, and the literal source-form recurrence. Grouping, all-argument symmetry, native interpolation correctness, and the full source binding are subsequent obligations. No conclusion about a higher-summand slope follows from this plan.

The source/API inspection uses Lean 4.19.0 and Mathlib commit `c44e0c8ee63ca166450922a373c7409c5d26b00b`. All formula identities below are intended over **every commutative ring**, including the zero ring and rings of characteristics 2 and 3. Field, distinct-node, curve, and nonvanishing hypotheses enter only at their named later endpoints.

## 1. Six-field implementation gate

| Gate field | Concrete decision and evidence |
| --- | --- |
| **1. Structure above the object** | Use existing `CommRing`, `Polynomial`, `RingHom`, `Matrix`, `MvPolynomial`, and finite permutation structures. The recursive value lives in `R[X]`; scalar evaluation and coefficient specialization are ring homomorphisms. There is no need for a new summation-polynomial class, a new resultant abstraction, or a bespoke naturality structure. |
| **2. Existing theorem, used as stated** | N11 `map_interchangeLeftInner` and `interchange_canonical`; N10 `interchangeLeftInner_degree`, `eval_paddedResultant`, `paddedPolynomial_reconstruct_of_natDegree`, and `paddedResultant_swap_even_right`; N8 `quadraticCoeffs`, `matrix_two_two`, and `coeff_paddedPolynomial`; `HigherSummandS4Probe.det_quadratic_padded`, `swap_first`, `swap_middle`, and `swap_last`. Exact signatures and their restrictions are recorded below. |
| **3. Object and its morphisms** | The new object is an ordinary recursively defined `R[X]`, parameterized by `a b : R`, `j : ℕ`, and a sequence `u : ℕ → R`. Its morphism is `Polynomial.map f` for `f : R →+* S`. Prove a finite-prefix dependence predicate so use of sequences does not introduce dependence on an unspecified infinite tail. |
| **4. Assembly probe before integration** | First check one polynomial identity identifying the finite S3 tensor with the literal quadratic in the eliminated variable. Then check the successor's map law and degree bound by direct applications of the existing interchange-inner laws. Only after these probes elaborate should the recursion and its induction lemmas be registered. This map is not an assembly receipt. |
| **5. Missing components only** | New: exact S3 tensor adapter, canonical recursion, locality, its map/evaluation adapters, S4 identification, N11 grouping specialization, and symmetry induction. Reuse the existing determinant degree theorem, universal interchange, even swap sign, and adjacent-permutation generation. Native arithmetic/interpolation/DFT correctness is a separate source contract. |
| **6. Inheritance table** | See Section 8. Each endpoint inherits either a named existing law or a newly identified finite adapter. No split-root, nonzero-leading-coefficient, domain, nonsingularity, or characteristic premise may leak into the canonical family laws. |

The implementation should not alter the manifest, compiler pin, acceptance gate, heartbeat budget, or already-qualified N8–N11 statements. The generic laws already established here are used directly; any eventual upstream library promotion is a separate review decision.

## 2. Exact object and indexing

Write the scalar base polynomial as

\[
s_3(a,b;x,y,z)
=(x-y)^2z^2-2\big((x+y)(xy+a)+2b\big)z
 +(xy-a)^2-4b(x+y).
\]

Define its ascending eliminated-variable coefficient sequence using existing `quadraticCoeffs`:

\[
c(a,b;x,y)=\operatorname{quadraticCoeffs}
\left((x-y)^2,\;-2((x+y)(xy+a)+2b),\;(xy-a)^2-4b(x+y)\right).
\]

The arguments of `quadraticCoeffs A B C` are **descending** `(A,B,C)`, but its output sequence is **ascending**: coefficient 0 is C, coefficient 1 is B, coefficient 2 is A, and every later coefficient is zero. Python and Rust both store `[C,B,A]`; their Sylvester construction reverses the arrays in the matrix rows.

For a new prefix coordinate `u`, let `Q(a,b,u) i j` be the coefficient of `Z^i T^j` in `s₃(a,b;u,T,Z)`. Its exact ascending tensor is:

| `i \\ j` | 0 | 1 | 2 |
| --- | --- | --- | --- |
| 0 | `a^2 - 4*b*u` | `-2*a*u - 4*b` | `u^2` |
| 1 | `-2*a*u - 4*b` | `-2*(u^2+a)` | `-2*u` |
| 2 | `u^2` | `-2*u` | `1` |

Set the tensor to zero when either index exceeds 2. Its symmetry in `i,j` is an exact polynomial fact corresponding to exchanging `T` and `Z`. This tensor is not a sample table or an interpolation output.

An economical implementation defines its three rows by `quadraticCoeffs` and uses a finite case split on the first index. The successor then reuses `interchangeLeftInner`; a duplicate determinant or an additional general-purpose `rightStep` wrapper is unnecessary.

With the implementer's selected sequence representation, define:

\[
\begin{aligned}
P_0^{R}(a,b,u)&=\operatorname{paddedPolynomial}\,2\big(c(a,b;u(0),u(1))\big),\\
P_{j+1}^{R}(a,b,u)&=
 \operatorname{interchangeLeftInner}\,(2^{j+1})
       \big(P_j^{R}(a,b,u).\mathrm{coeff}\big)
       \big(Q(a,b,u(j+2))\big),\\
V_j^{R}(a,b,u)&=P_j^{R}(a,b,u).\mathrm{eval}\big(u(j+2)\big).
\end{aligned}
\]

Thus `V_j` represents **S_(j+3)**. `P_j` has `j+2` prefix arguments and a final polynomial variable. In the successor `d = 2^(j+1)` is the previous prescribed degree; the new degree bound is `2*d = 2^(j+2)`. The previous polynomial is encoded by its coefficients with exactly this prescribed degree. The degree theorem below certifies that no coefficient is lost by that encoding.

Required locality statements are:

```text
(∀ i, i < j+2 → u i = v i) → P_j(a,b,u) = P_j(a,b,v)
(∀ i, i < j+3 → u i = v i) → V_j(a,b,u) = V_j(a,b,v).
```

A `Fin (j+2)` or `Fin (j+3)` tuple can later be extended by zero to a sequence. These locality lemmas make the extension outside its finite range irrelevant. If a finite-tuple representation is preferred later, pinned Mathlib has `Fin.init`, `Fin.last`, `Fin.snoc`, `Fin.comp_init`, and `Fin.comp_snoc`; that adapter should not change the family definition or indexing.

| Stage | Prefix length | Scalar arity | Last-variable bound |
| --- | --- | --- | --- |
| `j=0` | 2 | S3 | 2 |
| `j=1` | 3 | S4 | 4 |
| `j=3` | 5 | S6 | 16 |
| Raw `m`-variable generator | `m` | S_(m+1) with final value `t` | `j=m-2`, bound `2^(m-1)` |

This family begins at S3. Python's additional S2 convention `S₂(x,z)=x-z` is not silently included. Any later theorem whose induction reaches S2 needs its own explicit endpoint and sign check.

## 3. Smallest next kernel-checkable component

The first new lemma should identify the tensor with the **literal polynomial** coefficients of S3, before a recursive theorem is attempted. In Lean-style notation, with proposed names and no claim that this text has elaborated:

```text
interchangeQw (s3Bicoeff a b u) i =
  quadraticCoeffs
    ((Polynomial.C u - Polynomial.X)^2)
    (-2 * ((Polynomial.C u + Polynomial.X) *
      (Polynomial.C u * Polynomial.X + Polynomial.C a) +
      2 * Polynomial.C b))
    ((Polynomial.C u * Polynomial.X - Polynomial.C a)^2 -
      4 * Polynomial.C b * (Polynomial.C u + Polynomial.X)) i.
```

This is an equality in `R[X]` for **every** natural index `i`. A bounded case split for `i=0,1,2`, plus the zero-tail case, reduces it to three small ring identities. The finite sum in `paddedPolynomial 2` can be expanded locally. It needs neither splitting nor interpolation nor a large resultant expansion.

The immediate consequences needed by the recursion are:

1. **Coefficient specialization:** `(interchangeQw Q i).eval t = c(a,b;u,t) i`.
2. **Tensor naturality:** `f (Q(a,b,u) i j) = Q(f a,f b,f u) i j` for any ring homomorphism.
3. **Base coefficients:** `(P₀(a,b,u)).coeff = c(a,b;u 0,u 1)`, including coefficients above 2.
4. **Literal base value:** `V₀(a,b,u) = s₃(a,b;u 0,u 1,u 2)`.

The polynomial identity is the source-orientation gate: a coefficient table can satisfy map and degree laws while still encode the wrong S3. This is why those two inherited laws alone are insufficient qualification for N12.

### Minimal N12 statement chain

| Kind | Proposed statement | Proof assembly and endpoint |
| --- | --- | --- |
| Instance obligation | Tensor-to-S3 polynomial identity above | Finite coefficient cases and `ring`; explicitly fixes which index is the eliminated variable. |
| Law | `map_P`: `(P_j^R(a,b,u)).map f = P_j^S(f a,f b,f ∘ u)` | Induction on `j`; base `map_paddedPolynomial` plus coefficient naturality; successor `map_interchangeLeftInner`, `Polynomial.coeff_map_eq_comp`, tensor naturality, induction hypothesis. |
| Law | `P_congr_prefix` and `V_congr_prefix` | Induction on `j` and the explicit last coordinate `u(j+2)`; no sequence-tail premise. |
| Law | `(P_j(a,b,u)).natDegree ≤ 2^(j+1)` | Base `paddedPolynomial_natDegree_bound`; successor **directly** `interchangeLeftInner_degree`, with `pow_succ` and multiplication order normalization. |
| Adapter | `paddedPolynomial (2^(j+1)) (P_j.coeff) = P_j` | `paddedPolynomial_reconstruct_of_natDegree` and the preceding bound. This records why the prescribed array is faithful. |
| Endpoint | `V_(j+1)(a,b,u) = paddedResultant (2^(j+1)) 2 (P_j.coeff) (c(a,b;u(j+2),u(j+3)))` | Unfold one successor, use unrestricted `eval_paddedResultant`, constant evaluation, and the tensor coefficient specialization. This is the exact right-pair source recurrence. |
| Law | `f(V_j^R(a,b,u)) = V_j^S(f a,f b,f ∘ u)` | `map_P`, `Polynomial.eval_map`, and `Polynomial.eval₂_at_apply`. |
| Adapter | Recover `P_j` by evaluating the same family over `R[X]` at `X` | Map all prefix entries and parameters by `Polynomial.C`; use `map_P`, `Polynomial.eval_map`, and `Polynomial.eval₂_C_X`. Tail locality permits the final sequence entry to be `X`. |

`interchangeLeftInner_eval` is **not** the unrestricted evaluation API: its current statement assumes a split Newton factorization. Use `eval_paddedResultant` for the source-form recursion. No `hF` should appear in the new family statements.

The degree theorem is an upper bound, not an assertion of exact degree. At singular parameters, coincident coordinates, or small characteristics the leading term can vanish. A prescribed determinant remains the same determinant after such specialization.

## 4. Exact grouping chain from qualified N11

The current N11 endpoint is, for arbitrary `R`, `d`, coefficient sequences `F,L`, and tensor `Q`:

```text
paddedResultant (2*d) 2 (interchangeLeftInner d F Q).coeff L
  = paddedResultant d 4 F
      (paddedResultant 2 2 (interchangeQz Q)
        (fun j => Polynomial.C (L j))).coeff.
```

To specialize it, take a finite prefix `U` of length `j+2`, followed by `r,s,t`. Set

\[
d=2^{j+1},\qquad F=P_j(a,b,U).\mathrm{coeff},\qquad
Q=Q(a,b,r),\qquad L=c(a,b;s,t).
\]

Then the exact desired identity is

\[
S_{j+5}(U,r,s,t)
=\operatorname{Res}^{\mathrm{pad}}_{d,4,Z}
\left(P_j(a,b,U;Z),\ s_4(a,b;Z,r,s,t)\right).
\]

Here the second input is the coefficient sequence of the polynomial
`HigherSummandS4Probe.s4 (C a) (C b) X (C r) (C s) (C t)` in `R[X]`. Its prescribed degree is 4, whether or not its actual degree falls.

The proof is a chain of explicit rewrites:

1. Apply the N12 scalar successor equation to `S_(j+5)`; its first coefficient array is that of `P_(j+1)(U,r)` and its second array is `L`.
2. Unfold that one polynomial successor. It is literally `interchangeLeftInner d F Q`. Rewrite `2^(j+2)` to `2*d`.
3. Apply N11 `interchange_canonical d F L Q` as stated. There are no extra degree, domain, or top-coefficient obligations.
4. Identify `interchangeQz Q` with the S3 coefficients of `s₃(a,b;Z,r,W)`, using the tensor polynomial identity, its index symmetry, and elementary S3 symmetry. Map `L` by `C` for the second S3 input.
5. Rewrite `paddedResultant 2 2` by `matrix_two_two` and `HigherSummandS4Probe.det_quadratic_padded`. This gives the displayed S4 polynomial, rather than merely a scalar polynomial with matching samples.

The S4 base adapter itself is equally explicit:

```text
paddedResultant 2 2 (c(a,b;x,y)) (c(a,b;z,w))
  = HigherSummandS4Probe.s4 a b x y z w.
```

Unfold `paddedResultant`, apply `matrix_two_two`, then `det_quadratic_padded`. Together with N12's first scalar successor this binds the newly defined S4 to the already-qualified S4 formula. No additional 4×4 determinant proof is needed.

## 5. S4 symmetry to all-argument symmetry

The induction must prove symmetry over **all commutative coefficient rings**, so it can be instantiated over a polynomial ring to obtain equalities of coefficient arrays.

* **S3 base:** its adjacent swaps are finite ring identities in the displayed scalar formula.
* **S4 base:** use the new S4 identification and existing `HigherSummandS4Probe.swap_first`, `swap_middle`, and `swap_last`.
* **Prefix swaps for S_n, n≥5:** right recursion is `Res(S_(n-1)(prefix,Z), S₃(last pair,Z))`. The induction hypothesis for S_(n-1), applied over `R[Z]`, fixes `Z` and permutes the first `n-2` entries. Naturality and evaluation at `X` recover equality of its actual coefficient polynomials.
* **Last-triple swaps:** grouping expresses S_n using `s₄(Z,r,s,t)`. Existing `swap_middle` and `swap_last`, instantiated in `R[Z]`, permute the last triple while fixing `Z`; hence its coefficient sequence and the outer padded resultant are unchanged.

With zero-based positions, the prefix swaps cover adjacent positions `0,...,n-4`; the last triple adds positions `n-3,n-2`. This covers every adjacent transposition, with no gap at the prefix boundary.

The pinned generation API is:

```lean
Equiv.Perm.mclosure_swap_castSucc_succ (n : ℕ) :
  Submonoid.closure
    (Set.range fun i : Fin n => Equiv.swap i.castSucc i.succ) = ⊤
```

It is in `Mathlib/GroupTheory/Perm/Sign.lean`. For a tuple-valued function, define the submonoid of permutations preserving the scalar value for every tuple. Identity and multiplication follow from function composition; adjacent-swap preservation places the generating set in that submonoid. `Submonoid.closure_le` and the displayed theorem yield full invariance. The assembly, including composition order and finite tuple transport, remains to be type-checked; the generator theorem itself does not need to be reproved.

Desired endpoint for every `σ : Equiv.Perm (Fin n)` is
`S_n(a,b,x ∘ σ) = S_n(a,b,x)` for `n≥3`, with finite tuple semantics justified by locality. It must not be replaced by a hypothesis assuming symmetry of the recursively defined family.

## 6. Universal polynomial and coordinate-degree bridge

Define the universal S_n by evaluating this ring-parametric family in `MvPolynomial (Fin n) R`, with parameters `C a,C b` and tuple entries `X i`. Define the raw generator, for `m≥2`, by the same construction with `m` variable entries and final entry `C t`:

\[
\operatorname{raw}_m(a,b,t)
=P_{m-2}^{\operatorname{MvPolynomial}(\operatorname{Fin}m)R}
  (C a,C b,(X_i)_{i<m}).\mathrm{eval}(C t).
\]

State `m≥2` explicitly whenever using `m-2`; otherwise natural subtraction would also assign a stage to invalid arities. An implementation can initially use `m=j+2` to avoid that subtraction entirely.

Naturality gives specialization, parameter pinning, and passage to finite fields. It is a polynomial identity under a ring homomorphism; no claim is inferred from agreement at all points of a finite field.

### Recommended short route after symmetry

Full symmetry lets every chosen coordinate be transported to the final coordinate. Combine it with the N12 final-variable degree bound to obtain

\[
\deg_{X_i}S_n\le2^{n-2},\qquad
\deg_{X_i}\operatorname{raw}_m\le2^{m-1}.
\]

The exact pinned APIs are:

```text
MvPolynomial.finSuccEquiv R n :
  MvPolynomial (Fin (n+1)) R ≃ₐ[R]
    Polynomial (MvPolynomial (Fin n) R)

MvPolynomial.natDegree_finSuccEquiv (f) :
  (finSuccEquiv R n f).natDegree = degreeOf 0 f

MvPolynomial.degreeOf_coeff_finSuccEquiv (p) (j : Fin n) (i : ℕ) :
  degreeOf j ((finSuccEquiv R n p).coeff i) ≤ degreeOf j.succ p

MvPolynomial.degreeOf_rename_of_injective (h : Function.Injective f) (i) :
  degreeOf (f i) (rename f p) = degreeOf i p
```

**`finSuccEquiv` isolates coordinate 0, not the last coordinate.** An explicit permutation and its `rename` adapter are necessary when matching it to the N12 last-variable polynomial. `finSuccEquiv_X_zero` and `finSuccEquiv_X_succ` identify its variable conventions. Equality of the transformed family with N12 is obtained by evaluation/naturality, not guessed from matching types.

`MvPolynomial.monomial_le_degreeOf` then yields the needed support box:

```text
e ∈ raw_m.support → ∀ i, e i ≤ 2^(m-1).
```

An independent route is available if the coordinate box is needed before symmetry: isolate each coordinate as a univariate polynomial, use the previous stage's coefficient bounds, and apply `natDegree_paddedResultant_le` with row weights. Old prefix coordinates occur only in the first two rows, giving `2*d`; the new prefix coordinate occurs only in the `d` S3 rows, each of degree at most 2, again giving `2*d`. The polynomial-variable coordinate is the N12 bound. This route needs the explicit `finSuccEquiv`/coefficient adapters above; a bare appeal to total degree would give the wrong invariant. Do one route as the required gate, rather than duplicating both proofs without a remaining need.

For the raw `m`-variable polynomial, **`k≥m`** implies
`2^(m-1) < 2^k`. The weaker `k=m-1` only yields equality and does not establish no-wrap. This hypothesis is for the intended no-wrap route; the existing `normalForm_rawEmbed` theorem separately performs modular exponent reduction.

## 7. Exact source binding and remaining hypotheses

### 7.1 Python right recursion

`experiments/higher-summand-identities/check_identities.py` uses `poly_last(prefix,...)` and evaluates a right-pair resultant. At a recursion producing a polynomial of total arity `n`, it interpolates at `D+1` nodes with `D=2^(n-2)`. Its `sylvester_res` preserves array lengths and reverses them in descending Sylvester rows. The N12 source-form recurrence matches its symbolic intended recursion.

Binding the executable additionally requires its interpolation function to return that polynomial, including zero trailing coefficients. Python's Lagrange arithmetic can be matched to `Lagrange.interpolate`, but that equality is a new source-level correctness obligation. For nodes `0,...,D` in a prime field, require `D<p`. Finite regression samples do not establish either recursive polynomial equality or the algorithmic correspondence.

### 7.2 Rust left recursion

`experiments/msum-growth/rust/src/main.rs`, function `s_val`, uses

\[
S_n(x_1,\ldots,x_n)
=\operatorname{Res}^{\mathrm{pad}}_{2,d}
 \left(s_3(x_1,x_2,Z),S_{n-1}(x_3,\ldots,x_n,Z)\right),
\quad d=2^{n-3}.
\]

This peels the **first pair**, whereas Python and N12 peel the last pair. Swapping resultant inputs does not change an argument partition. The equality of the two families requires the all-n symmetry theorem above.

After that theorem, the mathematical bridge is:

1. Use symmetry of the right family to move the first two arguments to the final pair.
2. Its right recursion is `Res_(d,2)(S_(n-1)(remaining,Z),S₃(first pair,Z))`.
3. Use the symmetric direction of `paddedResultant_swap_even_right d 1` to turn this into `Res_(2,d)(S₃(first pair,Z),S_(n-1)(remaining,Z))`.
4. Apply the smaller-arity induction hypothesis for the native-oriented family.

Prove this at the polynomial-family level before identifying finite-field scalar outputs. In particular, specializing a leading coefficient to zero must preserve the prescribed lengths `3` and `d+1`.

The current Rust numerical guards require a prime `p<2^31`, `m≥3`, `k≥1`, `2^k | p-1`, and `p>2^(k+1)`. They **do not assert `k≥m` or `d<p`**. For example, `m=5,k=1,p=7` passes these numerical guards, while its top interpolation degree is `d=8` and nodes repeat modulo 7. This is a source-contract limitation, not a request to modify the existing executable in N12.

At raw arity `n=m+1`, Rust's maximum interpolation degree is **`2^(m-2)`**, whereas the raw coordinate bound is **`2^(m-1)`**. Python's direct `poly_last` of that arity uses the latter bound. Under the intended `k≥m` and `p>2^(k+1)`, both relevant node-distinctness inequalities follow; the Rust CLI alone does not supply the first premise. The `n=4` Rust branch constructs the S3 array directly, although it still computes the unused recursive sample vector.

The algorithmic source contract must separately establish:

| Executable component | Mathematical object | Remaining correctness premise or adapter |
| --- | --- | --- |
| `s3_in_x` | Exact `[C,B,A]` above | Modular arithmetic representation under the actual word-size/range assumptions. |
| `resultant` | `paddedResultant df dg` | Coefficient order, dimensions, guarded matrix indices, and preservation of trailing zeros. |
| `det_mod` | `Matrix.det` over `ZMod p` | Gaussian elimination invariant, pivot swaps, inverse correctness, and the singular branch. |
| `interpolate` | Unique polynomial of degree at most `d` on nodes `0,...,d` | Distinct nodes, Vandermonde/Gauss–Jordan correctness, and safe pivot existence. |
| `s_val` | Native left-oriented canonical family | Arity induction, previous three adapters, and all-n left/right equality. |
| inverse DFT and bit masks | Reduced grid representative and chain polynomial | Primitive-root order, invertible transform normalization, coordinate order, coefficient indexing, and exact polynomial/normal-form adapter. |

Pinned Mathlib `Lagrange.eq_interpolate` and `eq_interpolate_of_eval_eq` provide uniqueness once `Set.InjOn v s` and `f.degree < #s` are proved. `Lagrange.eval_interpolate_at_node` and `degree_interpolate_lt` characterize the library interpolant. None of these theorems, by itself, proves the Rust Gauss–Jordan implementation correct.

### 7.3 Existing growth-transfer endpoint

`ICFallDegrees.SummandGrowthTransfer` already supplies:

```text
normalForm_rawEmbed (two_ne : (2:L) ≠ 0) (k) (hk : 0<k) (p) :
  normalForm (chainInputs L m k) ... (rawEmbed k hk p) = binaryLift k p

binaryLift_degree (k j) (p)
  (box : ∀ e ∈ p.support, ∀ i, e i ≤ 2^(j+1)) :
  (binaryLift k p).totalDegree ≤ m*(j+1).
```

These statements are in a field section. They do not require a new normal-form reduction theorem. For the new raw family, supply the actual raw polynomial and its proved support box, then use them as stated. In particular, plugging `j=m-2` into `binaryLift_degree` gives a general bound `m*(m-1)`; it does not certify a desired sharper growth slope.

At `m=2`, first prove exact equality of the new raw S3 with `GrowthReduction.S3poly a b t`. Then existing `rawEmbed_s3`, `raw_normalized_congr`, `actual_s3_power_degree`, and `prime_input_power_derived` remain available with their stated hypotheses. The already-proved scalar recurrence `pairIterate_closed` is not a proof that the new all-n family satisfies the intended order-two specialization. That specialization must be derived from the bound family and grouping before using the closed form.

The inverse DFT source generator still needs to be identified with this mathematical normal form. Grid agreement and the source's sampled grid checks cannot be silently substituted for a polynomial identity. Target existence, nonvanishing, the source ideal/unit condition, and any FEI/CurveModel analytic premise remain distinct downstream obligations.

## 8. Inheritance and source fidelity tables

| Needed behavior | Existing source/API | New work actually required |
| --- | --- | --- |
| Fixed matrix semantics and specialization | N8 `paddedMatrix`, `paddedResultant`, `map_paddedResultant` | Exact source array/matrix adapter at the executable boundary. |
| Scalar S3 orientation | N8 `quadraticCoeffs`; Python `s3_coeffs_in_x3`; Rust `s3_in_x` | Tensor identity and base-value equation. |
| Map of a finite coefficient polynomial | N11 `map_paddedPolynomial` | Ring-expression naturality of the S3 table. |
| Map of a recursive successor | N11 `map_interchangeLeftInner` | Induction hypothesis plus `Polynomial.coeff_map_eq_comp`. |
| Successor degree | N10 `interchangeLeftInner_degree` | Only stage exponent arithmetic; no leading-term theorem. |
| Lossless prescribed encoding | N10 `paddedPolynomial_reconstruct_of_natDegree` | Instantiate at the newly proved bound. |
| Generic evaluation of determinant | N10 `eval_paddedResultant` | S3 tensor evaluation adapter; no split factorization. |
| S4 interpretation | N8 `matrix_two_two`; S4 `det_quadratic_padded` | One rewrite chain to the actual new family. |
| Grouping | N11 `interchange_canonical` | Correct `F,L,Q` specialization and S4 polynomial identification. |
| S4 adjacent swaps | S4 `swap_first`, `swap_middle`, `swap_last` | Transfer through the S4 identification, also over `R[X]`. |
| All finite permutations | Mathlib `mclosure_swap_castSucc_succ` | Adjacent preservation and the function-invariance submonoid. |
| Coordinate/support bound | `natDegree_finSuccEquiv`, `degreeOf_rename_of_injective`, `monomial_le_degreeOf` | Explicit variable permutation and universal-family adapter. |
| Native orientation | N10 `paddedResultant_swap_even_right` | All-n symmetry first, followed by source recursion induction. |
| Interpolation | Mathlib `Lagrange` characterization/uniqueness | Native algorithm refinement and distinct-node hypothesis. |
| Chain normal form | `normalForm_rawEmbed`, `binaryLift_degree` | Feed the exact raw family; separately bind the DFT producer. |

| Claim to be made | Required exact statement | Qualification boundary |
| --- | --- | --- |
| Canonical all-ring family exists | Definitions plus explicit arity/locality and S3 adapter | N12 kernel receipt, not this map. |
| Family commutes with every coefficient map | `map_P` and scalar map law | Ring homomorphisms; includes finite characteristic and parameter specialization. |
| Degree at most `2^(j+1)` | Bound for `P_j` | Upper bound, including zero polynomial and degree drops. |
| New S4 has qualified S4 symmetry | Exact S4 identification followed by existing swaps | Avoid treating a same-named but unbound S4 as identical. |
| Every S_n is symmetric | Universal all-ring finite-permutation statement | Needs grouping and induction, not finite tests or a symmetry assumption. |
| Native output is the canonical family | Algorithm/source refinement under explicit premises | Requires node distinctness and modular arithmetic correctness. |
| Native output is the chain normal form | Exact DFT/raw/normal-form equation | A separate producer binding, not a sample comparison. |
| Higher-summand theorem or slope | Full original quantified theorem with source/target/analytic premises discharged | Not established by N11, N12, or this plan. |

## 9. Pin, inspection evidence, and validation handoff

The following git blob hashes identify the inspected study sources, rather than a claim that all of them share a new qualification receipt:

| Source | Inspected git blob |
| --- | --- |
| `experiments/higher-summand-growth-20261201/universal-recursion/CHECKPOINT.md` | `f6b725b51857b834a8dec043fbb61e67656a0247` |
| `formal/N8S4SymmetryProbe.lean` | `357cbbbe6ad6f8bd2e0f3f4a2548f02812f78e33` |
| `formal/ICFallDegrees/SummandGrowthTransfer.lean` | `f64e443cb120ae98a86e426d575b949a99dde2de` |
| `experiments/higher-summand-identities/check_identities.py` | `043b6680f63b8372b7dcc7121513845898bf7d6f` |
| `experiments/msum-growth/rust/src/main.rs` | `34ae4a181e053da7acc5c3c39ead507ae4fa1eb1` |
| `formal/N11PaddedInterchangeDescent.lean` | `b48a5cf9f60fdb837d7d29294538fb89ac8e6ef4` |

Additional inspected pinned Mathlib files are `Algebra/Polynomial/Eval/{Defs,Coeff,Degree}.lean`, `Algebra/MvPolynomial/{Equiv,Degrees,Eval}.lean`, `Data/Fin/Tuple/Basic.lean`, `GroupTheory/Perm/Sign.lean`, and `LinearAlgebra/Lagrange.lean`. Declaration signatures were read from source; the proposed assembly in this map was not executed.

The implementer should freeze a declaration list for each bounded module, compile the assembly before registering the module, and produce the usual exact `#print axioms` receipt with only `propext`, `Classical.choice`, and `Quot.sound` allowed. No new axioms, placeholders, or raised resource limits are part of this plan. Existing focused prerequisites suffice; the heavy generated prime certificate build is unrelated to this gate.

Independent checks should distinguish the indexing and orientation, for example `j=0→S3`, `j=1→S4`, and `j=3→S6`; zero leading coefficients under retained padding; a mutation of the tensor's off-diagonal coefficient; and maps to small characteristics. The reviewer owns those controls. Node collision (`p=5,d=5`) and the actual accepted-CLI boundary (`m=5,k=1,p=7`) should be recorded as failed applicability premises for interpolation, not as evidence against the all-ring determinant identities.

The next actionable kernel step is the tensor-to-literal-S3 polynomial lemma in Section 3. Once that passes, the bounded N12 map/locality/degree/source-form chain is ready for implementation; the later sections identify exactly what remains before the native source and growth theorem can be claimed.
