# Independent review: local normalized-Wronskian valuation bounds

Reviewer: `/root/interchange_review`, independent of the source author and sole Lean executor. **Disposition: pass for the exact bounded local statements.** No Lean or scientific control was run by this reviewer.

## Source and qualification

- Source: `formal/ICFallDegrees/DifferentialWronskianValuation.lean`.
- SHA256: `0432bd9d3b68ccaa79cf9a7367b3edc9afe82e23cccd1b56adf625b56491019b`.
- Git blob: `b519ee9a04eed099a1ba8f3800f9b6c403fe1c94`.
- Compile-log SHA256: `ca47a75bdf416ffa2496014dc10c56540569f2ae1783e3f9b54c2f171b0951cf`.
- Exact command: `lake env lean -o .lake/build/lib/lean/ICFallDegrees/DifferentialWronskianValuation.olean ICFallDegrees/DifferentialWronskianValuation.lean`.
- Receipt: exit 0 in 12.251 seconds; 15 distinct printed declarations; no errors or warnings.
- Lean 4.19.0, commit `6caaee842e94`; pinned Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

I read the complete final source, six-field gate and final log. I recomputed the source/blob/log/manifest hashes, checked the exact four direct project imports and their frozen hashes, reconstructed the command from the source path, and compared every source audit name and printed axiom list with the summary. Only `propext`, `Classical.choice`, and `Quot.sound`, or subsets, occur. No placeholder, new axiom, native evaluation, or resource-limit override occurs.

## Generic determinant and normalized-matrix laws

The determinant expansion is the existing `Matrix.det_apply`, whose term at permutation σ contains entries `M (σ i) i`. The hypothesis bounds each such entry by the corresponding row bound `b (σ i)`. `Equiv.prod_comp` removes the row permutation exactly; no missing column/row conversion or sign remains. Integer permutation signs are units ±1, and the valuation gives both the same value on the term. The ultrametric sum bound therefore yields the row product without a factorial factor. This proof includes empty matrices, zero entries and zero row bounds, and does not infer determinant nonvanishing.

The exponential-product adapter uses the actual `WithZero.coeMonoidHom` and `ofAdd_sum`. Its exponent is precisely the integer sum of derivative orders. The normalized determinant bounds use N32's literal matrix, with entry `D^[i.val](f j) / f j`. Thus the common bound is exp(Σ i:Fin n, i.val), including n=0. A separate regularity premise and actual normalized uniformizer value exp(−1) discharge the generic discrete bound through N33; neither is concealed in a new valuation structure.

The two differential-constant column laws are correctly scoped. `normalizedMatrix_const_mul` requires `D(c j)=0` and `c j≠0` for every column, then uses N32's iterate identity and exact cancellation. It imposes no valuation-unit or support condition on c. The identity remains true when an f column is zero, under field total division. Consequently `normalized_const_mul_det_le_one` only requires the underlying f columns to be valuation units. Poles of the differential constants cannot enlarge this normalized matrix's support. Omitting the nonzero c premise would be wrong: a zero coefficient would replace a nonzero column by the zero column; the source retains it.

## Actual elliptic applications

The infinity wrapper uses the actual unscaled tangent derivation and N31's iterate bound directly. For f≠0 it divides by the strictly positive actual valuation of f; for f=0 it treats the zero expression separately. It does not assume preservation of the infinity valuation ring and does not substitute the normalized derivation δ/(2y). The resulting matrix bound has the same exact row-sum exponent.

The nonbranch target wrappers retain the existing equation, nonsingularity and point-not-opposite hypotheses, and use N38 regularity with uniformizer x−t. The branch wrappers retain cubic(t)=0 and 3t²+a≠0, and use N38 regularity with N37's y uniformizer. No extra characteristic-zero premise or hidden global discriminant assumption appears. In particular the bounded branch statement keeps the inherited characteristic-two scope when its explicit local hypotheses hold.

The valuation-unit family results bound the determinant by one; the unrestricted results bound it by exp of the row sum. These are inequalities and need no nonzero determinant, nonzero family, or linear-independence hypothesis. Such hypotheses remain necessary in later ratio and height consumers and are not discharged by this file.

## Boundary

This component proves local determinant bounds and exact column cancellation only. It neither constructs global function support nor supplies a product formula, common global pole divisor, support cardinality, spread or FEI conclusion. Those remain explicit downstream obligations. The final source and all earlier dependencies were left unchanged.
