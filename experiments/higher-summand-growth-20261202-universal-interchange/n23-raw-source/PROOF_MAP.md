# N23: the actual multivariate source and its two-coordinate slice

Lead: LFD-HIGHER-SUMMAND-GROWTH, parent PR #365, 2026-12-02 Pacific. This gate precedes edits to `formal/ICFallDegrees/HigherSummandRaw.lean`. The author owns that file and this evidence directory. The proof worker retains sole Lean/Lake execution ownership. Earlier qualified sources and receipts stay frozen.

## Exact source object

At stage `j`, the number of summand variables is **m=j+2**. Define the actual polynomial by

```text
raw j a b t :=
  (summationPolynomial (C a) (C b)
    (sequenceOfFin (fun i : Fin (j+2) => X i)) j).eval (C t).
```

It is the N12 recursive polynomial evaluated at the pinned final target, over the coefficient ring `MvPolynomial (Fin (j+2)) K`. Its argument order is `X 0, X 1, ..., X (j+1), t`. There is no alternative polynomial family and no premise asserting that an unspecified polynomial equals the source.

## Six-field gate

| Field | Concrete assembly |
| --- | --- |
| **1. Structure above** | Commutative-ring naturality for the raw object; multivariate polynomial algebra maps; the existing chain ideal, graded-division normal form, binary lift, and growth ideal space over a field. |
| **2. Existing theorem used as stated** | N12 `map_summationPolynomial`, `summationPolynomial_congr_prefix`, and literal S3; N16 `sequenceOfFin`; N21 `pairSource_even`, `pairSource_odd_base`, and `s3_one_linear_square`; N13 quadratic linear-power evaluation; `normalForm_rawEmbed`; chain ideal uniqueness of reduced representatives; `s3_coordinate_degree`; `GrowthSlice.slice_lfd_gt`. |
| **3. Object/predicate/morphism** | `raw j a b t` above; its exact chain embedding and normal form; raw specialization `X0↦X0, X1↦X1, Xi↦1` for i≥2; chain specialization retaining the first two blocks and sending every other block to 1. The source system is precisely the chain inputs together with the normalized actual raw generator. |
| **4. Assembly probe** | First qualify raw evaluation and source-order binding, both parity formulas, and their surviving-coordinate degree bounds. Next qualify the chain homomorphism, ideal transport, and the equality retaining the outer target normal form. Finally recover the raw two-coordinate slice by its strict degree box and instantiate the actual-input slice hypothesis. All compiler windows are serialized through the proof worker. |
| **5. Missing components only** | Literal multivariate source/evaluation adapter; specialization maps; transport of the existing field identity into a multivariate coefficient ring for odd parity; chain-normal-form congruence; no-wrap expansion of the two-coordinate slice; actual-input growth adapter. No full-degree assumption, source-wide degree bound, new Semaev nonvanishing axiom, or finite-field evaluation-uniqueness argument is introduced. |
| **6. Inheritance** | Exact recursive coefficients and variable order come from N12/N16. Parity exponents and every scalar come from N21. Ideal congruence and uniqueness come from existing chain normal forms. Coordinate bounds come from the exact N21 specialization and the existing S3 degree theorem. Growth is inherited from `GrowthSlice`, retaining its prime ideal, FEI, coordinate exclusion, and unit premises. |

## 1. Raw evaluation and source order

For every prefix assignment `u : Fin (j+2) → K`, the intended exact equation is

```text
MvPolynomial.eval u (raw j a b t)
  = (summationPolynomial a b (sequenceOfFin u) j).eval t.
```

N22's target-existence endpoint uses exactly the right-hand expression. Thus its finite prefix-set nonvanishing can be applied to the actual raw object, then N15 supplies the unit ideal from a full root-grid prefix set. Neither nonvanishing nor existence is assumed inside the definition of `raw`.

For the raw specialization `ψ_j`, prove

```text
ψ_j(raw j a b t)
  = summationValue (C a) (C b)
      (pairSourceSequence (X 0) (X 1) (C t) j) j.
```

The finite coordinate sequence and the infinite pair sequence differ after the used prefix. N12 prefix locality, with the strict bound `i<j+2`, is the exact adapter. The final value is read separately at `j+2`. It is never silently moved into a different source argument position.

## 2. Exact parity forms

At even stage `j=2r`, so m=2r+2:

```text
ψ_j(raw j a (-1-a) t)
  = C ((((a+3)^2)^(r*4^r))) * S3poly a (-1-a) t ^ (4^r).
```

At odd stage `j=2r+1`, so m=2r+3, with `t≠1`:

```text
ψ_j(raw j a (-1-a) t)
  = C ((((a+3)^4)^(r*4^r)) * (t-1)^(4^(r+1)))
      * S3poly a (-1-a) ((t+a+2)/(t-1)) ^ (2*4^r).
```

The odd N21 endpoint is field-only and cannot be instantiated at `MvPolynomial (Fin 2) K`. Instead map the polynomial identity `s3_one_linear_square a t` along `MvPolynomial.C`, use the arbitrary-commutative-ring N13 quadratic evaluation, and then use N21 `pairSource_odd_base`. This gives the identical scalar and rational translate without a false field instance or polynomial identity inferred from evaluations. Both formulas permit vanishing scalar factors; nonzero factors are not needed for ideal membership.

Each surviving coordinate has degree at most `2^(j+1)=2^(m-1)`: even gives `2*4^r`; odd gives `4*4^r`. For `j+2≤k`, both bounds are strictly below `2^k`. The proof applies to every monomial in the specialized polynomial, including the zero-polynomial case.

## 3. Chain specialization and the outer normal form

Let `φ_j,k` keep chain variables in rows 0 and 1 at their original depths, and send all variables in rows at least 2 to 1. Its variable images have total degree at most one. It maps each source chain equation to the matching target chain equation or to zero, hence maps the source chain ideal into the target chain ideal.

The exact embedding square is

```text
φ_j,k(rawEmbed_m f) = rawEmbed_2(ψ_j f).
```

Apply this to the actual raw polynomial. Ideal congruence and uniqueness of reduced representatives give

```text
NF_2(φ_j,k(NF_m(rawEmbed_m(raw j a b t))))
  = NF_2(rawEmbed_2(ψ_j(raw j a b t))).
```

The left side retains **both** normal forms. No assertion that `φ_j,k(NF_m(...))` itself equals its target normal form is made or needed by `GrowthSlice`. The congruence needs no coordinate-degree bounds and no no-wrap condition. Those assumptions enter only in the next step.

## 4. Recovering only the surviving raw slice

For a two-coordinate raw polynomial p whose support satisfies `e i<2^k`, `normalForm_rawEmbed` rewrites the reduced representative as the existing termwise binary lift. `expand_monomial`, `bitExp_digits`, and the strict bound recover each original exponent, proving

```text
expand K 2 k (NF_2(rawEmbed_2 p)) = p.
```

Apply this only to the exact even/odd slice, using its N21 bounds and `j+2≤k`. No bound on the other coordinates of the original m-variable polynomial is required. In particular, the source normalization may wrap exponents in eliminated rows; ideal transport remains valid before the final two-coordinate no-wrap recovery.

## 5. Growth consumer and remaining hypotheses

The source input set is exactly

```text
chainInputs K (j+2) k ∪
  { NF_m(rawEmbed_m(raw j a (-1-a) t)) }.
```

For even parity require `S3poly a (-1-a) t ∈ 𝔭`. For odd parity require `t≠1` and `S3poly a (-1-a) ((t+a+2)/(t-1)) ∈ 𝔭`. The scalar-times-positive-power identities then put the expanded slice in 𝔭. Target normal-form reducedness is automatic; its total degree is bounded by the original source-input degree using the affine specialization and normal-form degree theorem. Thus every source input meeting the degree-D cutoff satisfies the exact `GrowthSlice` slice premise.

The final growth adapter still has explicit inputs: a prime ideal 𝔭, both coordinate variables outside 𝔭, `FEI 𝔭 k (D-1)`, and the source unit ideal. They are not consequences of the raw/source adapter. N22 plus the full root-grid finite prefix set and N15 can discharge the unit premise separately. Native interpolation/producer correspondence remains conditional on its existing source contract, including distinct interpolation nodes (`d<p`); this file binds the canonical N12 family and its actual formal multivariate presentation.

## Qualification boundary

This gate records intended statements, not a proof claim. Qualification requires focused compilation against the pinned Lean 4.19.0 / Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b environment, exact source hashes, theorem axiom audits allowing only the existing standard axioms, and independent source review. Source edits and diagnostics are retained in this directory. No prior receipt qualifies a changed source.
