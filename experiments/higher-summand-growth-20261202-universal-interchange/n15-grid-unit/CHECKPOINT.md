# N15: exact normalized-source grid-unit bridge

Lead: **LFD-HIGHER-SUMMAND-GROWTH**, parent PR #365, 2026-12-02 Pacific.

**Status: five declarations locally kernel-qualified at the pinned compiler and Mathlib revision.** The module recovers the archived unit adapter while reusing the stronger grid infrastructure already present in the current tree. Independent semantic review has reported acceptance; its source-bound written review is recorded separately in this directory. Root owns integration and publication, and the proof worker remains the sole Lean/Lake execution owner.

## Result and exact scope

For a prime p, positive depth k, arbitrary number of blocks m, and `2^k ∣ p-1`, let f be any raw polynomial in `MvPolynomial (Fin m) (ZMod p)`. If

\[
\forall x\in\mu_{2^k}(\mathbf F_p)^m,\quad f(x)\ne0,
\]

then the **actual source presentation**

\[
\operatorname{chainInputs}(\mathbf F_p,m,k)
\;\cup\;
\left\{\operatorname{normalForm}
 \bigl(\operatorname{rawEmbed}(f)\bigr)\right\}
\]

generates the unit ideal. The conclusion is stated as membership of 1 in its `Ideal.span`, with the existing chain inputs, graded-division normal form, and raw embedding used directly.

The raw nonvanishing premise is explicit and quantified over the full root grid. The theorem does not establish that premise for higher Semaev polynomials or for a chosen target. It does not establish FEI, the source slice, the native interpolation/DFT producer correspondence, or a higher-summand growth slope. There is no degree or no-wrap hypothesis on f.

## Five qualified declarations

All names are in `ICFallDegrees.GrowthSliceGridUnit`.

| Declaration | Qualified behavior |
| --- | --- |
| `eval_expand_normalForm` | Existing normal-form reduction preserves expanded evaluation at every root-grid tuple. |
| `fermat_power_mem_chain` | Explicit grid nonvanishing of g over `ZMod p` gives `g^(p-1)-1 ∈ span(chainInputs)`. |
| `unit_of_grid_nonzero` | Chain equations together with that g generate 1. |
| `expand_rawEmbed_eq` | Expansion after depth-zero raw embedding equals the raw polynomial exactly, for every exponent. |
| `unit_of_raw_grid_nonzero` | Applies the unit certificate to the exact normal form of the raw embedding, using only the explicit raw-grid premise. |

The first declaration works over an arbitrary field and needs only the given point's root equations. The next two allow `k=0`, including `p=2`, subject to their actual premises. The raw embedding identity requires `k>0` and remains valid in characteristic 2. The final prime-field endpoint also requires positive k; together with divisibility, that excludes p=2. All five allow m=0 under their quantified premises.

## Reuse and mathematical chain

The archived candidate included a new reduced-grid separation proof. Current `SelectorGrid.reduced_eq_zero_of_grid` and `grid_mem_closure` already supply that argument. The new source imports and uses them through the stronger `grid_mem_closure` endpoint; it does not reproduce binary-exponent injection or finite-grid interpolation.

The proof chain is:

1. `sub_normalForm_mem` says `q-NF(q)` lies in the chain ideal. `SelectorGrid.eval_of_mem_span` and `eval_expand` show that q and its normal form have identical root-grid evaluations.
2. If g never vanishes on the root grid, Fermat makes `g^(p-1)-1` vanish there. Primitive-root existence follows from `2^k ∣ p-1`. `SelectorGrid.grid_mem_closure` supplies chain membership; `.sound` gives the ideal certificate.
3. The enlarged ideal contains both `g^(p-1)` and `g^(p-1)-1`; their difference is 1. Primality supplies `p≥2`, justifying the natural-exponent arithmetic.
4. `expand ∘ rawEmbed = id` follows by algebra-homomorphism extensionality on each raw variable. This identity is exact before normalization.
5. Combining the first and fourth laws transports the explicit raw-grid nonvanishing to the actual normalized source generator, then the third law gives its unit ideal.

The ordinary polynomial identity `expand(NF(rawEmbed f))=f` is not asserted: exponents may be reduced by the chain equations. Only its exact root-grid evaluation consequence is needed. The Fermat certificate also carries no useful uniform low-degree claim in this module.

## Qualification receipt

The sole execution owner ran, from `formal/`:

```text
lake env lean -o .lake/build/lib/lean/ICFallDegrees/GrowthSliceGridUnit.olean ICFallDegrees/GrowthSliceGridUnit.lean
```

The command exited **0** in **7.005 seconds**. This is a local elaboration receipt, not a benchmark. `summary.json` records exactly five distinct audited declaration names; every printed axiom list contains only `propext`, `Classical.choice`, and `Quot.sound`. The source has no placeholder, new axiom, or resource-limit override.

| Binding | Value |
| --- | --- |
| Source | `formal/ICFallDegrees/GrowthSliceGridUnit.lean` |
| Source git blob | `0edb89146ac536e67eb155a3bc32abdfe0bb2e8c` |
| Source SHA256 | `0e8764ab1695900e581f5b1f9b379545684ea0cb99532cc3bacbe6b9f128ddb4` |
| Compiler | Lean 4.19.0, commit `6caaee842e94` |
| Mathlib revision | `c44e0c8ee63ca166450922a373c7409c5d26b00b` |
| Manifest SHA256 | `98e57d45224a5d6b50996badf5fa6485cb52820f41e815f7c05d49f21eca4547` |
| Compile log SHA256 | `e2808dc2de18b083903f72ec0f1b02a9eea2d5867816b4909c05133f34cdb92e` |
| `SummandGrowthTransfer.lean` SHA256 | `5fcbe02db2f9388009b3713a5d31b964547fae36a717b6ccf77f3353606d5635` |
| `SelectorGrid.lean` SHA256 | `3104bbc2455b0bfc4c61397b61a4652e9dd4974f2ab5dd2e6b888332b52847ff` |
| `UnitInstance.lean` SHA256 | `7f3f799aa01a3fd1fe3c1f9cbdd1b873403692efc2f9eaeeed470d8f04bd067b` |

The author re-read the final compiler log and summary and recomputed the final source/log hashes. Initial `attempt-1.log` records one failed local simplification: an internal `let I` was not unfolded when `simp` normalized the target set to an insertion. The repair was only `simpa only [I, sub_sub_cancel] using h`; all statements and premises were preserved. `attempt-2.log` and the final `compile.log` contain the five permitted axiom lists. The failed diagnostic is retained as history and is not a qualification receipt.

## Handoff

`PROOF_MAP.md` contains the six-field gate, exact endpoint, source-fidelity table, and archived/current source reconciliation. `summary.json` and `compile.log` are owned by the execution worker; `INDEPENDENT_REVIEW.md` and its review receipt are owned by the independent reviewer. The module's source is frozen to the hash above for this qualification.

The new endpoint can discharge the `unit` input of `GrowthSlice.slice_lfd_gt` once the selected raw polynomial's nonvanishing and exact source identity are established. That theorem's other hypotheses remain unchanged. Root may now register this bounded component with the next grouped proof commit; no heavy generated prime-certificate build was needed locally.
