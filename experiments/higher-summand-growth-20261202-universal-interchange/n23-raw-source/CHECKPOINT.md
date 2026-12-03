# N23: actual raw source, exact parity slices, and growth transport

Lead: **LFD-HIGHER-SUMMAND-GROWTH**, parent PR #365, 2026-12-02 Pacific.

**Status: the complete source locally kernel-qualifies, with all thirteen requested endpoint audits permitted.** `formal/ICFallDegrees/HigherSummandRaw.lean` is frozen to SHA256 `275a2174bb3458b4b84effb0fa804a2ef1001235902f133f4dd1e31bc9787ae4`. The source author re-read the final compiler log and JSON receipt and independently recomputed both source and log hashes. Full exact-source independent review and grouped publication are tracked separately.

## 1. The actual source, without a replacement-polynomial premise

The namespace is `ICFallDegrees.HigherSummandRaw`. At stage j the summand count is exactly **m=j+2**. The source definition is

```lean
def raw (j : ℕ) (a b t : K) : MvPolynomial (Fin (j+2)) K :=
  (summationPolynomial (C a) (C b)
    (sequenceOfFin (fun i : Fin (j+2) => X i)) j).eval (C t)
```

Thus the input order is `X0,X1,...,X(j+1),t`, and the object represents the existing N12 S_(j+3), equivalently S_(m+1). The recursive resultant, coefficients, and chosen target are inherited directly from the canonical family. The finite sequence has an arbitrary zero tail outside the consumed prefix; N12 locality proves that this tail does not affect the result.

The exact scalar evaluation endpoint is

```text
eval u (raw j a b t)
  = (summationPolynomial a b (sequenceOfFin u) j).eval t
```

for every `u : Fin (j+2) → K`. It already holds over a commutative ring. This is the expression used in N22's finite-prefix target theorem, so that theorem applies to the literal multivariate source rather than an unidentified polynomial with a presumed correspondence.

The normalized generator and source set are also actual definitions:

```text
normalized j k hk a b t
  = NF(chainInputs K (j+2) k, rawEmbed k hk (raw j a b t))

inputs j k hk a b t
  = chainInputs K (j+2) k ∪ {normalized j k hk a b t}.
```

Here `hk:0<k` is precisely the premise needed for the depth-zero raw embedding. No degree box or nonvanishing assumption is built into either definition.

## 2. Exact even and odd specializations

The algebra homomorphism `slice j` sends the first two coordinates to their corresponding variables and every coordinate with index at least two to 1. The source-order theorem `slice_raw` identifies its value with N21's `pairSourceSequence X0 X1 (C t) j`. This proof uses coefficient naturality and strict prefix locality, not evaluation uniqueness over a field.

The qualified parity equations are

\[
\psi_{2r}(\operatorname{raw}_{2r}(a,-1-a,t))
=\operatorname C\!\left(((a+3)^2)^{r4^r}\right)
  S_3(a,-1-a;X_0,X_1,t)^{4^r},
\]

and, when `t≠1`,

\[
\psi_{2r+1}(\operatorname{raw}_{2r+1}(a,-1-a,t))
=\operatorname C\!\left(((a+3)^4)^{r4^r}(t-1)^{4^{r+1}}\right)
  S_3\!\left(a,-1-a;X_0,X_1,\frac{t+a+2}{t-1}\right)^{2\cdot4^r}.
\]

Both the scalar and the rationally translated target remain exact. No nonzero-scalar assumption is required for these equalities or their ideal-membership consequences. The case r=0 is included: the even identity is the literal S3 base; the odd identity is the literal S4 specialization with exponent two and scalar `(t-1)^4`.

N21's final odd theorem is field-only. The N23 proof does not apply it to a multivariate polynomial ring. Instead, `s3_one_linear_square_map` maps the already-proved K[Z] identity along an arbitrary ring homomorphism from K, and `s4_order_two_translate_map` uses the ring-valid N13 padded quadratic evaluation. The target coefficient ring is allowed to be any commutative ring; its variables need no division operation. N21 `pairSource_odd_base` then supplies the exact iteration exponent.

The surviving coordinate bounds are

```text
degreeOf i (slice j (raw j a (-1-a) t)) ≤ 2^(j+1),  i : Fin 2,
```

in each parity (with `t≠1` for odd parity). They follow from `degreeOf(S3poly,i)≤2`, powers, and multiplication by a constant. The even bound is `2·4^r`; the odd bound is `4·4^r`. Vanishing constants and the zero polynomial satisfy the same upper bounds. These are bounds on the specialized polynomial, not assertions of maximal actual degree.

## 3. Chain transport retains the outer normal form

`chainSlice j k` keeps every variable in rows 0 and 1 at its original squaring depth and sends variables in later rows to 1. Its images have total degree at most one. The literal chain-generator theorem gives the matching target chain equation for retained rows and zero for a pinned row. The terminal relation is respected because a pinned chain evaluates to `1²−1=0`.

Consequently the source chain ideal maps into the target chain ideal. The exact embedding square is

```text
chainSlice j k (rawEmbed_m p) = rawEmbed_2 (slice j p).
```

For the actual normalized generator, the qualified endpoint is

```text
NF_2(chainSlice j k (normalized j k hk a b t))
  = NF_2(rawEmbed_2(slice j(raw j a b t))).
```

This statement expressly retains the outer target normal form. Its proof maps the source difference `rawEmbed p−NF_m(rawEmbed p)` into the target chain ideal. Subtracting that congruence from the target difference `rawEmbed_2(slice p)−NF_2(rawEmbed_2(slice p))` gives the correctly oriented difference between the mapped source normal form and the target normal form. The latter is reduced, so existing uniqueness supplies the equality.

There is no no-wrap premise in this congruence and no global coordinate bound on the m-variable raw source. No direct equality between `chainSlice(NF_m(...))` and its target normal form is asserted or used.

## 4. No-wrap appears only when recovering the two-coordinate raw slice

The general helper `expand_normalForm_rawEmbed` assumes the explicit support box of the polynomial being recovered:

```text
∀ e∈p.support, ∀ i, e i<2^k.
```

It rewrites the existing normal form to `binaryLift k p`, expands each monomial, and uses the established binary-digit identity and the strict exponent bounds to recover the original exponent. No new interpolation or finite-grid uniqueness argument is introduced.

Applied after the preceding outer-normal-form equality, this gives

```text
expand K 2 k (NF_2(chainSlice j k (normalized j k hk a b t)))
  = slice j (raw j a b t).
```

For the exact even/odd family, the support box follows from the qualified degree bound and `j+2≤k`: every exponent is at most `2^(j+1)`, strictly less than `2^k`. Thus no-wrap is required only for the two coordinates surviving the specialization. Reduction in a row subsequently pinned to 1 may wrap exponents; ideal transport has already accounted for it and does not require those original exponents to be small.

## 5. Actual-input growth endpoints and remaining premises

For even parity, membership of `S3poly a (-1-a) t` in an ideal implies membership of the exact raw slice. For odd parity the required member is `S3poly a (-1-a) ((t+a+2)/(t-1))`, with `t≠1`. Each exponent is positive, and multiplication by the exact scalar preserves ideal membership.

`normalized_slice_mem_idealSpace` then supplies all three defining conditions of the existing ideal space:

1. target normal-form reducedness;
2. total degree at most the original input degree, through the linear specialization and existing normal-form bound;
3. expansion in the selected ideal, using the exact no-wrap slice.

`inputs_slice` handles the actual input set. Every chain input maps into the target chain ideal and has zero normal form. The unique normalized raw generator uses the preceding membership theorem when its own degree lies below the chosen cutoff. No arbitrary replacement-source premise occurs in the final endpoints.

The qualified `inputs_even_lfd_gt` and `inputs_odd_lfd_gt` conclude

```text
¬ HasLFDBound (inputs j k hk a (-1-a) t) D
```

with the parity-specific j and source-S3 member. The remaining hypotheses are explicit: `2≠0`, `j+2≤k`, the selected ideal is prime, both coordinate variables are outside that ideal, `FEI 𝔭 k (D-1)`, and `1∈Ideal.span(inputs ...)`. The odd endpoint additionally retains `t≠1` and the translated target. These results do not discharge FEI or construct the ideal.

N25 is separately assembling N22 on the full root-grid prefix set with N15's unit bridge, using these exact `raw`, `eval_raw`, `normalized`, and `inputs` definitions. Native interpolation/producer correctness is still a separate source contract; in particular its interpolation nodes need to be distinct (`d<p`). The N23 endpoints concern the actual formal canonical family and its graded-division presentation.

## 6. Exact qualification receipt

The sole execution owner ran from `formal/`:

```text
lake env lean -o .lake/build/lib/lean/ICFallDegrees/HigherSummandRaw.olean ICFallDegrees/HigherSummandRaw.lean
```

The command exited **0** in **14.385 seconds**. This is a focused compilation receipt. All thirteen requested distinct endpoint audits contain only `propext`, `Classical.choice`, and `Quot.sound`. The entire module compiled, and the resulting `ICFallDegrees.HigherSummandRaw` artifact is importable. The final log contains no errors or warnings. No placeholders, new axioms, resource-limit override, or predecessor-source edit was used.

| Binding | Value |
| --- | --- |
| Source git blob | `7683756fcdb41112241c9b5241d37cb0ea779488` |
| Source SHA256 | `275a2174bb3458b4b84effb0fa804a2ef1001235902f133f4dd1e31bc9787ae4` |
| Compiler | Lean 4.19.0, commit `6caaee842e94` |
| Mathlib | `c44e0c8ee63ca166450922a373c7409c5d26b00b` |
| Manifest SHA256 | `98e57d45224a5d6b50996badf5fa6485cb52820f41e815f7c05d49f21eca4547` |
| Compile log SHA256 | `ac27fc48b2e49da3612212b72dcd32ebb141d3d8dc16d36b0943d53db809e4f6` |
| Summary JSON SHA256 | `6a6a0dd16cbff48ddfd992dad915774a85f59c3ae63bc362c46852a245d706e7` |
| Pre-implementation gate SHA256 | `2a732d6d8cdef7578d757572f6a8c92503ef0ab64a44814e4b093aa9f38eec5f` |
| Direct N21 dependency SHA256 | `24354c7cedfaafe8e3b6f8a52ece42dac073b3835ee9e3de28d1ffd677a6fcf7` |
| Direct GrowthSlice dependency SHA256 | `4aa2d99ef9cf5e4d0cc651b87bba8ff8648e976ec3ddb59c8cc86516efe280d0` |
| Direct PresentationTransport dependency SHA256 | `bab249ea4a348f6ac824996f08eb71a8eda7ac58039f93f90014cd01e65fe9e5` |

## 7. Retained candidate diagnostics

`attempt-1.log` records missing focused prerequisite artifacts; the execution owner built only GrowthSlice and PresentationTransport prerequisites, with the build log retained. `attempt-2.log` records the initial raw/source subset's AlgHom-to-RingHom rewrite mismatch and a tactic lint. After adding the planned chain and growth assembly, `attempt-3.log` records a no-progress coercion simplification, finite-index equality normalization, and over-deep hom extensionality. `attempt-4.log` leaves only the source-order helper's untyped temporary polynomial variable and explicit hom coercion normalization.

The final repair typed the temporary expression at `MvPolynomial (Fin 2) K` and used the pinned `AlgHom.toRingHom_eq_coe` law. The chain proof converted finite-index zero conditions explicitly and limited extensionality to the algebra-hom variables. These were elaboration repairs; the source definitions, intended equations, scalar factors, target, and theorem hypotheses were preserved. Incomplete-attempt logs contain Lean's downstream `sorryAx` diagnostics from the reported errors; the frozen final receipt contains none.

The source and this author-owned checkpoint are frozen for exact-source review and root's grouped publication. The proof worker retains sole Lean/Lake ownership for N25 and subsequent assembly.
