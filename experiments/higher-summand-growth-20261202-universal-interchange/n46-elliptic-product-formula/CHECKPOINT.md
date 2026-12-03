# N46 checkpoint: actual fraction product formula and integer exponents

**Status: exact-source local kernel qualification passed; independent review is assigned to root.** This is the source author's checkpoint, not an independent mathematical review. Source owner `/root/interchange_review`; sole compiler owner `/root/interchange_proof`. The six-field gate predates formal edits.

## Frozen qualification

| Item | Exact binding |
| --- | --- |
| Source | `formal/ICFallDegrees/GrowthEllipticProductFormula.lean` |
| Source SHA256 | `19a08decab99391255c7f6fb963f5dcfa1e4c8e2e8bca3d50605ff5796066240` |
| Source Git blob | `9367ec383397f6f0981f0a03da10fbb31e194ed2` |
| Gate SHA256 | `158917e3ba6430924948903062a403a66676f69179af6d3a4443ec0be5ac7968` |
| Compiler command | `lake env lean -o .lake/build/lib/lean/ICFallDegrees/GrowthEllipticProductFormula.olean ICFallDegrees/GrowthEllipticProductFormula.lean` |
| Result | Exit 0, 24.678 seconds, 28 exact distinct audited declarations, no diagnostics |
| Compile-log SHA256 | `3eff3deddd5c0f1fd4de3d206840efa9b1ecf5c0a5a0dcdd1c9bf0c06ba1496b` |
| Summary SHA256 | `bbfcac8910e8a58d9a0a70f27ecc9e4ec65f9b6a0ec49a6bd2a3e5ffad12f2f1` |
| Lean | 4.19.0, commit `6caaee842e94` |
| Mathlib | `c44e0c8ee63ca166450922a373c7409c5d26b00b` |
| Manifest SHA256 | `98e57d45224a5d6b50996badf5fa6485cb52820f41e815f7c05d49f21eca4547` |

The direct project imports are exactly N43 `GrowthEllipticPlaces` (SHA256 `c754474102d9e6449a88443b2f398f072dfa0b070adb7523e5e8019d4335b893`) and N44 `FiniteCofactorHeight` (SHA256 `f5ab12e77897ab11ca8acf4fc889c45a129c88f47feacf1575d6aba74233e2f9`). The author recomputed the source/blob/log/manifest/dependency hashes, checked the exact import set and 28 source/log/summary audit names, and verified that all final axiom lists use only `propext`, `Classical.choice`, and `Quot.sound`. No placeholder, new axiom, native evaluation or resource-limit override occurs. The importable artifact hash is pinned in the accompanying receipt.

## Exact mathematical assembly

N46 retains the standard short curve, its actual coordinate quotient and fraction field, the existing `W.Point` carrier, and N43's actual infinity/finite valuations. The global discriminant guard and 2≠0 stay explicit. The support and exponent constructions do not require algebraically closed constants. The finite product and zero-sum endpoints do require `IsAlgClosed K`, inherited from N43's proved coordinate product formula.

For every nonzero actual function, `IsFractionRing.div_surjective` supplies a coordinate numerator and denominator. The denominator's non-zero-divisor witness yields v≠0; f≠0 forces u≠0. The union of their actual N43 coordinate supports gives a finite enclosure with value one outside. No divisor theorem or global product assumption is introduced.

For each nonzero coordinate factor, its product over that union remains one because all added factors have actual value one. Valuation multiplicativity and `Finset.prod_div_distrib` therefore prove product one for the actual quotient on the union. The exact function support is obtained by filtering a proved finite enclosure by `V_P(f)≠1`. Its membership theorem is an iff, so cancellation points in a coarse norm-root enclosure are removed. Any actual nonunit value is retained regardless of which fraction representation was chosen. The actual product restricts to this exact support, and extends to any finite superset by adding only unit factors.

The generic exponent construction uses the existing homomorphisms `Units.map` and `WithZero.unitsWithZeroEquiv`. Thus a nonzero function's exponent is the underlying integer of its actual valuation unit. Positive integers denote poles; no new normalization or abstract order model is selected. The exact exponential identity and injectivity give uniqueness, comparison, multiplication, division, and natural-power laws. N44's already qualified exp/product conversion gives the finite zero-sum, both on exact support and on arbitrary finite enclosures.

## Stable downstream interface

All declarations below are in `ICFallDegrees.GrowthEllipticProductFormula`.

| Declaration | Exact role |
| --- | --- |
| `valueExponent a b h2 P f` | Total integer exponent; assigned zero at f=0. |
| `pointValuation_eq_exp a b h2 P f hf` | Actual V_P(f)=exp(exponent), with hf:f≠0. |
| `valueExponent_eq_iff a b h2 P f hf n` | Exponent=n iff actual value=exp(n). |
| `valueExponent_le_iff a b h2 P f hf n` | Exponent≤n iff actual value≤exp(n). |
| `valueExponent_eq_zero_iff a b h2 P f hf` | Exponent=0 iff actual value=1. |
| `valueExponent_mul a b h2 P f g hf hg` | Additive exponent law for a nonzero product. |
| `valueExponent_div a b h2 P f g hf hg` | Subtractive exponent law for a nonzero quotient. |
| `valueExponent_pow a b h2 P f hf n` | Natural-power exponent is n times the exponent. |
| `functionSupport a b hΔ h2 f` | Exact finite set of nonunit point values when f≠0. |
| `mem_functionSupport a b hΔ h2 f hf P` | Membership iff actual V_P(f)≠1. |
| `function_product_formula a b hΔ h2 f hf` | Actual product one on exact support. |
| `function_product_of_support_subset ... f hf T hT` | Actual product one on any finite enclosure T. |
| `sum_valueExponent_functionSupport ... f hf` | Exact-support integer exponent sum is zero. |
| `sum_valueExponent_of_support_subset ... f hf T hT` | Exponent sum on an arbitrary finite enclosure is zero. |

N45's author independently read the candidate and confirmed exact argument/iff fidelity with its support-cardinality consumer. N47's cofactor consumer uses the larger finite-enclosure zero-sum and the exact exponential identity. N48 can use the natural-power and multiplication laws without a separate exponent definition.

## Degenerate cases and limits

The total conventions at f=0 are explicitly zero exponent and empty support. Every theorem interpreting the exponent as an actual nonzero valuation, interpreting exact-support membership, or giving the global product/zero-sum retains f≠0. Thus the zero convention makes no incorrect logarithmic or support assertion about the zero function. The function 1 has zero exponent and empty support. Natural power n=0 is covered by the existing field convention; multiplication and division retain both nonzero premises. Duplicate numerator/denominator support points are handled by finite union, and cancellation is handled by the exact filter.

This component establishes the actual finite support, product formula and exponent laws. The unique-double-pole cardinality deduction, coordinate union bound, cofactor height estimate, circuit spread, FEI and final Higher Summand Growth theorem remain downstream. There is no inference of those conclusions in this checkpoint.

## Diagnostics and custody

The first complete candidate and its three root diagnostics are preserved in `attempt-1-source.lean`, `attempt-1.log`, and the source receipt. The complete successor diff and repair receipt show only three proof changes: ordinary simplification for two dependent-if zero cases, and exposing the reducible fraction enclosure before product rewrites. No definition, statement, guard, import or selected audit changed. `attempt-2.log` contains the first clean elaboration. Final qualification is separately recorded in `compile.log` and `summary.json` and produced the importable artifact on the frozen source.
