# Lowering the last fall degree bound by three on eight five-summand examples

**Latest result for review.** The [fourth descent](square.md) proposes LFD = 21 at depth five on these eight inputs. Read [the third descent](three.md) and [the projection screen](screen.md) for the intermediate results. The sections below give the original argument for the first two descents.

For review, December 14, 2026. Follow-up to [#623](https://github.com/isogeny-labs/lfd-summation-systems/pull/623). This branch is independent of the code in that PR.

**Proposed result.** Take the eight distinct direct five-summand inputs in the [depth-four sweep](../../experiments/ic-bounds-msum/results.jsonl), keeping the field, curve and target fixed. At every depth k ≥ 5 with 2^k dividing p−1 the following bounds hold, subject to the argument below.

| Depth | Cases | Earlier upper | Upper in #623 | Proposed interval |
|---|---:|---:|---:|---:|
| 5 | 8 | 26 | 25 | 21–23 |
| 6 | 5 | 31 | 30 | 21–28 |
| k ≥ 5 | 36 parameter-depth pairs total | 5k+1 | 5k | 21 to 5k−2 |

[Bounds](bounds.csv) reuse the same eight parameter sets. These are analytic bounds for direct normalized generators. They give neither exact LFD at depth five nor a solver runtime or an asymptotic improvement in the growth order of the upper bound.

## Proof status and replay

[TopStep.lean](../../formal/ICFallDegrees/TopStep.lean) proves two abstract closure implications in Lean 4.19.0. Its parameters are operations and explicit hypotheses. The chain instantiation, degree argument, and link construction here are written mathematics. The finite coefficients and ranks are checked by two programs outside Lean. The full numerical conclusion has not been formalized.

From the repository root, with Lean 4.19.0 and Python 3.10+ and assertions enabled, run

```sh
lean formal/ICFallDegrees/TopStep.lean
cd research/closure-20261214
python3 check.py
python3 crosscheck.py
git diff --exit-code -- coefficients.csv bounds.csv
```

The first Python program uses the standard library. The second needs NumPy and the existing quadratic-norm evaluator. The Lean file uses no Mathlib imports. Its final lines print the axiom dependencies. The local standalone check succeeded. A full local Lake build was unavailable because the pinned Mathlib cache returned HTTP 403.

## 1. A direct proof at budget n

Let n = mk ≥ 2 and assume the square-chain quotient and normal form of [ChainClosureBridge](../../formal/ICFallDegrees/ChainClosureBridge.lean). We use its assumptions on the field, including 2 ≠ 0. Let W_D be the reduced degree-D closure. It includes the normalized inputs and permits multiplication by a variable on rows of degree strictly below D. Write Xᵢ for the reduced multiplication operator. These commute and Xᵢ² is another coordinate operator or the identity. Reduction never increases degree. The basis consists of squarefree monomials.

Suppose all additional inputs are reduced and have degree < n. **W_n is invariant under every Xᵢ.** Induct on the derivation of a row. Inputs can be multiplied, and the linear steps are immediate. For a row Xⱼy obtained from y of degree < n, consider XᵢXⱼy. If Xᵢy has degree < n, commute. Otherwise its coefficient of the unique degree-n monomial is nonzero. Choose c cancelling that coefficient in Xⱼy + c Xᵢy. Multiply this lower-degree row by Xᵢ and subtract c Xᵢ²y. The square relation makes the subtracted row available. This proves the claim.

This is the specialization of `TopStep.collapse`. Its pivot hypothesis is cancellation of the unique top coefficient. Its restore law uses −c. Invariance gives the whole reduced ideal since variables generate the quotient. Monotonicity above n and the chain bridge give LFD ≤ n. Splitting the grid, assuming a unit, and restricting to a single input are unnecessary for this step.

## 2. A criterion to descend one budget

Fix D = n−s with s ≥ 1. All additional inputs have degree ≤ D. Call a variable absent from a squarefree monomial a *hole*. A row with hole set S has as its only highest-degree term the monomial missing S, with coefficient one. Its other terms can be arbitrary lower-degree terms.

Assume W_D contains such rows y_T of degree D−1 for a family of (s+1)-sets T satisfying both conditions.

1. Every s-set S is contained in some T.
2. For every (s−1)-set R, the graph on indices outside R with edge ij when R ∪ {i,j} is available is connected.

Then W_D equals W_(D+1) intersected with degree ≤ D. To see this, choose for each S a row b_S = Xⱼ y_(S∪{j}) from condition 1. All choices agree modulo W_D of degree < D, since they have the same top monomial. These b_S span W_D modulo its degree < D part.

For i outside S the row Xᵢ b_S belongs to W_D. When i = j use the square rule. Otherwise i already occurs in the leading monomial of y_T. The repeated factor reduces the degree of Xᵢ y_T to at most D−1, so one may commute and multiply by Xⱼ. Lower-degree corrections to b_S also multiply legally.

For i in S put R = S minus i. The possible products Xᵢ b_(R∪{i}) agree modulo W_D along every edge ij. Indeed both can be computed formally from the common y_(R∪{i,j}) in opposite orders, up to legal products of lower-degree differences. Condition 2 identifies all products for a fixed R. Select one representative z_R for each R.

Set U = W_D + span of the z_R. Their distinct leading monomials of degree D+1 imply U intersects degree ≤ D in exactly W_D. Every coordinate product of a W_D row is in U by the preceding cases. Induction through a budget D+1 derivation therefore keeps every row in U, since a multiplier can only act on rows of degree ≤ D. This proves the intersection claim. If the LFD bound at D+1 holds, the claim and the bridge give the bound at D as well.

In `TopStep.lower_step`, low means degree < D, inside means degree ≤ D, and basis is the family b_S. Linear.sub_add removes an additive correction. For products with i outside S, Link.root uses the repeated-variable argument. For each R, the chosen z_R gives the other root, and the edges give Adj with both corrections in the lower part of W_D. This explains how the hypotheses of the abstract theorem are used.

## 3. Constructing the required rows

Take m = 5. Let g be the reduced S₆ specialized at the recorded target. In every summand variable its exponents are at most 16. In the low five bits of each block, any exponent from 0 to 30 has weight at most four. Shifting any subset of the five exponents independently by 0 through 14 can be done by multiplying by their binary digits. Every intermediate exponent remains ≤ 30. Each intermediate row has degree ≤ 20 and is therefore available even at D = 23. There is no wraparound.

First work on the low 25 bits. Use the coefficients c_j of the terms with j exponents equal to 16 and the other 5−j equal to 15, in any fixed order. All six are nonzero in all eight cases. In particular c₀ ≠ 0 gives degree 20 and the lower bound 21 by [CarryAllM.lfd_ge_onset](../../formal/ICFallDegrees/CarryAllM.lean).

**One hole per block.** For one block the possible weight-four exponents are 15, 23, 27, 29, 30. Choose shifts 0, 7, 11, 13, 14 respectively. The chosen exponent is the largest attainable weight-four exponent under that shift. On the fivefold product the top projection is triangular under lexicographic order. Its diagonal entries are c_j where j counts positive shifts. Thus every leading pattern with one hole in each block can be isolated. Filling chosen holes by coordinate multiplication gives every smaller set of holes in distinct blocks, up to the working budget.

**Two holes in the same block.** Choose that block and a second one. In the remaining three blocks take coefficient 15 in each. For the chosen pair project the 225 shifts onto exponent pairs with combined weight at least seven. The 125 columns comprise 25 of weight eight and 100 of weight seven. The rank is 125 in every case. Hence choose a combination killing weight eight and leaving precisely the requested weight-seven pattern with two holes in the first block and one in the second.

Before taking the projection, the same combination has degree ≤ 19. Indeed the only weight-four exponent possible in any unshifted block is 15, so the projection saw the whole degree-20 part. Multiply by bit four (value 16) in each of the three other blocks. The desired degree-19 term becomes degree 22. Any other degree-19 term not seen in the projection must have weight four in both shifted blocks and a one-unit weight deficit in exactly one of the three unshifted blocks. If it reaches degree 22 after the products, its three holes are in distinct blocks. Remove these terms by the previous construction. All lower-degree terms remain below degree 22. This proves availability of every triple except possibly triples wholly within one block. Filling one hole also gives all pairs at the next budget.

**Extra bits.** For k > 5, first construct the low-bit rows and then fill every required higher bit. If some prescribed holes are higher bits, only zero, one or two low holes remain. Obtain these low patterns by filling holes of an available triple. The intermediate degree never exceeds the final n−3, since n ≥ 30. The construction for pairs works the same way with final degree n−2. A repeated bit cannot retain the highest degree because the square relation strictly lowers it.

Thus at s = 1 all pairs are available. At s = 2 every pair extends to an available triple by choosing another block. For a fixed R of size one, the graph is complete except possibly for missing edges among the other low bits of its own block. Every vertex can reach a vertex of a different block. The two descents from n give the claimed n−2.

## 4. Finite checks and the next obstruction

[Coefficients and ranks](coefficients.csv) come from balanced Sylvester determinants and interpolation on nodes 0 through 16. The first program averages over permutations using 20 ordered choices for the projected pair. It checks the old depth-four top coefficient, since exponent 15 cannot alias another exponent up to 16 modulo 16. It checks both combinatorial conditions for every listed depth. The second program computes all 17⁵ ordered values by the quadratic-norm recurrence, inverts all five Vandermonde transforms, checks permutation symmetry, and recomputes ranks by elimination on the transpose.

For a further descent, a hole triple inside one block would need an extension. We tested a restricted approach. Retain weights six through eight in the two-block projection and ask for support confined to weight two in the first block and weight four in the second. The matrix and the matrix with these 50 columns removed both have rank 225 in all eight cases. The kernel of restriction on the row space therefore has dimension zero. A single fixed pair of shifted blocks cannot isolate even a nonzero combination on that support. This is a necessary-projection obstruction for this construction only.

**Next goal.** Test three-block shifts with explicit constraints for terms outside the projection. A positive certificate must produce the missing degree-(n−4) rows and verify the link conditions for s = 3. If elimination fails, report the dimension of the remaining projected image and a separating functional. No negative rank result here rules out a lower LFD.
