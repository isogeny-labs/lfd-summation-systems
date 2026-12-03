# Grid-unit adapter: recovery and instance gate

Lead: LFD-HIGHER-SUMMAND-GROWTH, parent PR #365, 2026-12-02 Pacific. This bounded component recovers the exact normalized-source unit bridge from the archived 2026-12-01 candidate. The source author owns `formal/ICFallDegrees/GrowthSliceGridUnit.lean` and this evidence directory. The proof worker retains sole Lean/Lake execution ownership. Compilation and axiom qualification are pending when this gate is written.

## 1. Reconciliation with current infrastructure

The archived candidate proposed six declarations and repeated a long proof that reduced chain representatives are determined by a full root grid. Current `ICFallDegrees.SelectorGrid` already has the required result and a stronger usable endpoint:

```text
grid_mem_closure (m k) (root : IsPrimitiveRoot ζ (2^k)) (q)
  (vanish : ∀ x, (∀ i, x i^(2^k)=1) → eval (pt x) q=0) :
  InClosure (chainInputs K m k) q.totalDegree q.
```

Its `.sound` consequence is exactly the ideal membership needed for the Fermat certificate. `SelectorGrid.eval_expand` identifies expanded evaluation with `eval (pt x)`, and `eval_of_mem_span` annihilates every chain-ideal element at a root-grid point. Therefore the new module reuses these laws and does **not** duplicate `reduced_eq_zero_of_grid` or the binary-exponent injection proof.

The current tree was searched for the archived declaration names, normal-form evaluation adapters, and generic root-grid unit endpoints. `GrowthRationalGridUnit` supplies a specific two-variable Frobenius inverse, while `GrowthCharZeroComplexUnit` and `UnitInstance.unit_of_primitiveRoot` bind particular S3 parameter families. These do not already supply the arbitrary-m, arbitrary-raw-polynomial normalized-source endpoint below. This is a scoped source reconciliation, not an exhaustive novelty claim outside the repository.

## 2. Six-field gate

| Field | Concrete assembly |
| --- | --- |
| **1. Structure above** | `Field K`, `MvPolynomial`, `AlgHom`, `Ideal.span`, the existing graded-division `normalForm`, and existing chain presentation `chainInputs K m k`. Prime-field endpoints use `ZMod p` with `[Fact p.Prime]`. |
| **2. Existing theorems used as stated** | `SelectorGrid.eval_expand`, `eval_of_mem_span`, `grid_mem_closure`; `ChainClosureBridge.sub_normalForm_mem`; `UnitInstance.exists_primitiveRoot_zmod`; `ZMod.pow_card_sub_one_eq_one`; `ChainQuotient.expand_X`; standard ideal and homomorphism laws. |
| **3. Object/predicate/morphism** | Actual source object is `chainInputs ∪ {normalForm chainInputs ... (rawEmbed k hk f)}`. `expand` and raw embedding are existing algebra homomorphisms. Root-grid nonvanishing is an explicit hypothesis about the actual raw `f`, never an inferred Semaev property. |
| **4. Assembly probe** | First elaborate preservation of root-grid evaluation under normal form and the application of `grid_mem_closure` to `g^(p-1)-1`. Then elaborate the raw homomorphism composition identity and final endpoint. The sole execution owner must supply a source-bound compiler/axiom receipt before qualification. |
| **5. Missing components only** | Five new laws: normal-form evaluation preservation; Fermat chain membership; unit membership from explicit grid nonvanishing; `expand ∘ rawEmbed = id` applied to a polynomial; unit membership for the actual normalized raw source. No new grid interpolation theorem, abstract source surrogate, or geometric nonvanishing proof. |
| **6. Inheritance** | Reduced-grid separation and ideal soundness are inherited from `SelectorGrid`; normal-form congruence from `sub_normalForm_mem`; full root grid from primitive-root existence; scalar Fermat from Mathlib; ideal unit certificate from ideal closure; raw identity from the algebra homomorphism variable equations. |

## 3. Exact statement chain and proof identities

Let `J = Ideal.span (chainInputs K m k)`, `Exp = ChainQuotient.expand K m k`, and `NF` be the existing normal form modulo the chain inputs.

### A. Normal form preserves root-grid evaluation

For an arbitrary field K, natural m,k, a root-grid tuple x satisfying `∀ i, x i^(2^k)=1`, and arbitrary chain polynomial q:

```text
eval x (Exp (NF q)) = eval x (Exp q).
```

The proof chain is `q-NF(q) ∈ J` by `sub_normalForm_mem`, then zero evaluation by `SelectorGrid.eval_of_mem_span`, then subtraction cancellation and `SelectorGrid.eval_expand`. It does not require q to be reduced, a degree bound, a primitive root, or a nonzero characteristic-2 scalar.

### B. Fermat certificate is in the chain ideal

For prime p, natural m,k, `2^k ∣ p-1`, and arbitrary `g : P (m*k) (ZMod p)`, assume explicitly

```text
∀ x : Fin m → ZMod p,
  (∀ i, x i^(2^k)=1) → eval x (Exp g) ≠ 0.
```

Conclude `g^(p-1)-1 ∈ J`. Obtain a primitive root from `UnitInstance.exists_primitiveRoot_zmod`, show the polynomial vanishes at every chain point by `ZMod.pow_card_sub_one_eq_one`, and apply `SelectorGrid.grid_mem_closure` followed by `.sound`.

The existing grid theorem happens to provide a derivation at the certificate's own degree. The new endpoint claims only ideal membership; it does not infer a useful uniform low-degree refutation or a growth bound.

### C. Unit membership

Under B's same assumptions, conclude

```text
(1 : P (m*k) (ZMod p)) ∈ Ideal.span (chainInputs (ZMod p) m k ∪ {g}).
```

The ideal contains g, hence contains `g^(p-1)` because `p≥2`. It contains `g^(p-1)-1` by B and monotonicity. Subtracting gives 1. The natural-subtraction identity `p-1=(p-2)+1` is justified by primality; it must not be used for arbitrary p.

### D. Exact raw embedding identity

For arbitrary field K, m, `k>0`, and `f : MvPolynomial (Fin m) K`:

```text
expand K m k (SummandGrowthTransfer.rawEmbed k hk f) = f.
```

Prove equality of the composed algebra homomorphism with `AlgHom.id` by checking each variable. `rawEmbed` sends `X i` to depth-zero variable `X (var m k i 0)`; expansion sends that to `X i^(2^0)=X i`. This is an ordinary polynomial identity for every exponent of f. It is not the generally false claim `Exp(NF(rawEmbed f))=f` as polynomials.

### E. Exact normalized raw source endpoint

For prime p, m, `k>0`, `2^k ∣ p-1`, and arbitrary raw f, retain the explicit assumption

```text
∀ x : Fin m → ZMod p,
  (∀ i, x i^(2^k)=1) → eval x f ≠ 0.
```

Then conclude

```text
1 ∈ Ideal.span
  (chainInputs (ZMod p) m k ∪
    {normalForm (chainInputs (ZMod p) m k) (chainInputs_nonzero m k)
      (SummandGrowthTransfer.rawEmbed k hk f)}).
```

Apply C to this exact normalized generator. At each root-grid point, rewrite its evaluation with A and D to the stated evaluation of f. There is no separate assumed normalized nonvanishing premise, no support/no-wrap premise, and no surrogate generator.

## 4. Source fidelity and theorem boundary

| Intended claim | Exact premises and conclusion | Boundary |
| --- | --- | --- |
| Chain evaluation preservation | Root equations for the actual x; existing NF and Exp | Does not assert ordinary polynomial equality after normal form. |
| Full root-grid unit certificate | Prime p, `2^k ∣ p-1`, all-grid nonvanishing of g | A nonempty subset or sampled points does not suffice. |
| Raw-to-normalized unit bridge | Positive k, arbitrary raw f, explicit raw-grid nonvanishing | No degree restriction on f and no no-wrap assumption. |
| Application to higher-summand raw polynomial | Substitute the exact canonical/source-bound f into E | Its geometric nonvanishing is still an obligation. |
| Application to `GrowthSlice.slice_lfd_gt` | E supplies exactly its `unit` hypothesis for this F | FEI, the prime ideal, degree-controlled slice map, input membership, and required characteristic premises remain explicit. |
| Native producer equality | The actual generated coefficients equal this normalized f | Still needs the separate interpolation/DFT/source refinement. |

The first three laws permit `m=0` and `k=0` with their actual quantified premises. In particular `p=2,k=0` is not excluded. The raw embedding laws require `0<k` to name a depth-zero chain variable; m is still unrestricted. The raw embedding identity itself remains valid in characteristic 2. At the prime-field raw unit endpoint, positive k together with `2^k ∣ p-1` already rules out `p=2`; no extra characteristic premise is silently used. No arbitrary-commutative-ring claim is made here because the inherited normal-form/grid infrastructure uses fields.

The intended geometric source nonvanishing, target exclusion including projective exceptional cases, FEI/CurveModel premises, and higher-summand slopes are not discharged by these five generic laws. The formal endpoint must keep its `nonzero` hypothesis visible.

## 5. Source snapshot and implementation ownership

| Inspected file | Git blob |
| --- | --- |
| Archived `grid-unit/GrowthSliceGridUnit.lean` | `f0323b5637f2c517dad2ec8746223814f853f025` |
| Archived `grid-unit/CHECKPOINT.md` | `430657b743062291cd9ce5e20652f9a98c1eae8a` |
| `formal/ICFallDegrees/SelectorGrid.lean` | `5d17a44e0eb4f05a709c58f03bcfef6da997793f` |
| `formal/ICFallDegrees/UnitInstance.lean` | `632176edc79ab4b48404b6490315fd45eac423d4` |
| `formal/ICFallDegrees/ChainQuotient.lean` | `d9d9653b2bd5b0b250bfe0b5d56c74fcf67e6c8f` |
| `formal/ICFallDegrees/ChainClosureBridge.lean` | `49203fa6af38184ea1fa239d6d19ad1ef60c8599` |
| `formal/ICFallDegrees/SummandGrowthTransfer.lean` | `f64e443cb120ae98a86e426d575b949a99dde2de` |
| `formal/ICFallDegrees/GrowthSlice.lean` | `f94bd14b09ed0ba46db331a836e36d279b28e452` |

Compiler pin remains Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Source-only inspection confirmed the three direct project prerequisite `.olean` files already exist. This does not substitute for the focused qualification command.

The proposed audited names are exactly:

1. `ICFallDegrees.GrowthSliceGridUnit.eval_expand_normalForm`
2. `ICFallDegrees.GrowthSliceGridUnit.fermat_power_mem_chain`
3. `ICFallDegrees.GrowthSliceGridUnit.unit_of_grid_nonzero`
4. `ICFallDegrees.GrowthSliceGridUnit.expand_rawEmbed_eq`
5. `ICFallDegrees.GrowthSliceGridUnit.unit_of_raw_grid_nonzero`

The execution owner should compile this module directly, record the actual source and dependency hashes, and require only `propext`, `Classical.choice`, and `Quot.sound`. Root handles any root-library/Audit registration and publication. No full generated prime-certificate build, source algorithm change, manifest change, or paid compute is part of this component.
