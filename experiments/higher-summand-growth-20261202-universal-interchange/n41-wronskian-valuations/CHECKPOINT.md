# N41 checkpoint: normalized-Wronskian valuation bounds qualified

Status: **local kernel qualification passed** for the exact source below.
The final focused compile exited zero without warnings, all 15 selected
declaration audits contain only the permitted standard foundational axioms,
and an importable olean was written. This component belongs to parent PR
#365 and supplies local determinant estimates for the later cofactor-height
argument.

## Exact source and receipt

| Item | Frozen value |
| --- | --- |
| Source | `formal/ICFallDegrees/DifferentialWronskianValuation.lean` |
| Namespace | `DifferentialWronskianValuation` |
| Source SHA256 | `0432bd9d3b68ccaa79cf9a7367b3edc9afe82e23cccd1b56adf625b56491019b` |
| Source git blob | `b519ee9a04eed099a1ba8f3800f9b6c403fe1c94` |
| Lean | 4.19.0, commit `6caaee842e94` |
| Mathlib | `c44e0c8ee63ca166450922a373c7409c5d26b00b` |
| Manifest SHA256 | `98e57d45224a5d6b50996badf5fa6485cb52820f41e815f7c05d49f21eca4547` |
| Compile log SHA256 | `ca47a75bdf416ffa2496014dc10c56540569f2ae1783e3f9b54c2f171b0951cf` |
| Final exit / elapsed | 0 / 12.251 seconds |
| Selected exact audits | 15, with no duplicates or disallowed axioms |

The final command, executed by `interchange_proof` from `formal/`, was:

```text
lake env lean -o .lake/build/lib/lean/ICFallDegrees/DifferentialWronskianValuation.olean ICFallDegrees/DifferentialWronskianValuation.lean
```

`summary.json` binds the exact source, command, four direct project
dependencies, manifest, log, and audit map. Every audit is a subset of
`{propext, Classical.choice, Quot.sound}`. The final six-field gate
`PROOF_MAP.md` has SHA256
`82667a583b647486dececfd124d53a95ce0e4dc4bef8644f33f0322764f81f71`;
its initial plan predates source edits, and its constant-column supplement
predates the corresponding source addition. `checkpoint-receipt.json`
records read-only integrity checks without another compiler execution.

### Frozen direct project prerequisites

| Source under `formal/ICFallDegrees/` | SHA256 |
| --- | --- |
| `DifferentialWronskianCofactors.lean` (N32) | `7fcadac80fdc800595f3e1225ceb25209755b09dfd8aa21d4f663d04857ee613` |
| `DifferentialValuation.lean` (N33) | `cc8a36e4dc8669dbf972790df7a7d9814ed39dcec522d431223dd4e358ccfdfb` |
| `GrowthEllipticDerivationInfinity.lean` (N31) | `9e8cd7c7c960c1ed32929f57431c91b3274811b25c592079448b41860e560e63` |
| `GrowthEllipticDerivationLocal.lean` (N38) | `869acbefc1edb1305baa184221a6ef3a792a2fcc80c598a9b6920fd7ba8408a4` |

## Generic determinant estimate

For any commutative ring R, existing valuation v into a linearly ordered
commutative group with zero, finite index type I, matrix M:I×I→R, and
row-bound function b:I→Γ, the source proves

```text
(∀ i j, v(M i j) ≤ b i) → v(M.det) ≤ ∏ i, b i.
```

The existing `Matrix.det_apply` expansion writes the determinant as a sum
of signed permutation products. Integer-unit signs are either 1 or -1;
the existing valuation negation law proves that each sign leaves the value
unchanged. Multiplicativity gives the product of entry values. The row
bound then gives `∏ i, b(σ i)`, and `Equiv.prod_comp` reindexes it to the
same product `∏ i, b i` for every permutation. The ultrametric finite-sum
bound completes the proof.

This gives the exact row-product bound without a factorial factor. It
includes empty matrices, zero columns, zero row bounds, and arbitrary
commutative coefficient rings. It does not require matrix invertibility,
nonzero entries, or determinant nonvanishing.

The pinned search found no applicable determinant statement among Mathlib
files using `Valuation`. The existing `Matrix.det_le` is an absolute-value
bound with an ordered-ring codomain and a factorial term. N41 assembles
the existing determinant and valuation laws needed for the ultrametric
statement.

## Exact normalized-Wronskian budget

N41 uses N32's existing definition unchanged:

```text
normalizedMatrix D f i j = ((D : F→F)^[i.val]) (f j) / f j.
```

For a family f:Fin n→F, write the exact integer row sum as

```text
B_n = ∑ i : Fin n, (i.val : ℤ).
```

The theorem `normalized_det_le_exp_sum` proves the determinant bound
exp(B_n) from the corresponding entry bound exp(i.val). The product-to-sum
identity is an application of `WithZero.coeMonoidHom.map_prod` and the
pinned root-namespace theorem `ofAdd_sum`.

`normalized_det_le` obtains these entry bounds directly from N33 for an
arbitrary actual derivation D and valuation v satisfying the explicit
generic premises

```text
hregular : ∀ x, v x≤1 → v(D x)≤1
π : F
hπ : v π = exp(-1).
```

If every f_j has value one, `normalized_det_le_one` applies N33's stronger
unit-family entry bound and proves the determinant has value at most one.
This version works in an arbitrary linearly ordered value group with zero
and does not require a discrete uniformizer.

The bounds include n=0, where B_n=0 and the empty determinant and bound
are both one. They also include zero functions, since N33 and the exact
normalized matrix use total division. Wronskian or cofactor nonvanishing
is a separate input from the earlier independence modules when later
arguments form ratios.

## Differential-constant coefficients cancel exactly

The generic identity `normalizedMatrix_const_mul` proves

```text
normalizedMatrix D (fun j => c j*f j) = normalizedMatrix D f
```

under precisely `D(c j)=0` and `c j≠0` for every j. N32's
`iterate_const_mul` moves c_j through each genuine derivative iterate;
the existing `mul_div_mul_left` law cancels it from that normalized
entry. No nonzero assumption on f_j is needed.

Consequently `normalized_const_mul_det_le_one` transfers the unit-family
determinant bound to the coefficient-scaled family. It assumes v(f_j)=1,
while placing **no valuation or support restriction on c_j**. This is
necessary for the circuit application: differential constants such as
pth powers can have poles of their own. Their factors cancel in the
normalized matrix before the monomial-support estimate is used.

The exponent bound already holds for every family under the generic
discrete hypotheses. The new exact identity specifically protects the
stronger value-at-most-one conclusion outside the monomial support.

## Concrete elliptic infinity estimate

Use the existing standard short curve W, its existing function field,
N28's actual unscaled `fieldDerivation a b`, and the existing
`infinityValuation W`. N31 already proves

```text
V∞(δ^[i] f) ≤ exp(i)*V∞f.
```

For f≠0, its valuation is positive, so division gives
`V∞(δ^[i]f/f)≤exp(i)`. The f=0 case is proved directly. The resulting
`infinity_normalized_iterate_le` feeds the generic normalized-matrix
estimate, yielding `infinity_normalized_det_le` with exponent B_n.

There is no infinity regularity or chosen-uniformizer premise in this
actual application. It uses the explicit N31 iterate estimate. The
normalized derivation δ/(2y) is not substituted for the unscaled δ.

## Concrete finite-point estimates

For the existing nonbranch target valuation, the source retains its exact
equation, nonsingularity, and point-not-opposite hypotheses. N38's actual
`targetValuation_regular` discharges hregular, and the existing
`targetValuation_parameter` supplies the actual x−t uniformizer. The
source proves both the exp(B_n) determinant bound and the value-at-most-one
bound for a valuation-unit family.

For N37's actual branch valuation, the source retains
`cubic a b t=0` and `3*t^2+a≠0`. N38's `branchValuation_regular` and N37's
`branchValuation_Y` supply the corresponding premises with the actual
y-uniformizer. Both determinant bounds follow by the same generic laws.
No additional characteristic-two exclusion is imposed on the branch
wrapper, and no characteristic-zero hypothesis appears.

These are concrete instances of the same unscaled derivation on the same
standard function field. The current module does not import the later
unified finite-place/conjugation module; its branch and nonbranch
interfaces are already exact and separately qualified.

## Exact selected audits

All names are in `DifferentialWronskianValuation`.

| Declaration | Qualified role |
| --- | --- |
| `valuation_int_unit_smul` | Signed determinant terms have unchanged valuation |
| `valuation_det_le_row_prod` | Generic ultrametric row-product determinant bound |
| `prod_exp_eq_exp_sum` | Exact product of exponentials equals exponential of row sum |
| `normalizedMatrix_const_mul` | Exact cancellation of nonzero differential-constant column factors |
| `normalized_det_le_of_row_bounds` | Existing normalized matrix inherits arbitrary row bounds |
| `normalized_det_le_one` | Regular-place valuation-unit family bound |
| `normalized_const_mul_det_le_one` | Same bound for coefficient-scaled columns without coefficient-support assumptions |
| `normalized_det_le_exp_sum` | Exact normalized determinant exponent B_n |
| `normalized_det_le` | Generic N33 discrete regular-place application |
| `infinity_normalized_iterate_le` | Actual infinity normalized-entry bound from N31 |
| `infinity_normalized_det_le` | Actual infinity determinant budget |
| `target_normalized_det_le` | Actual nonbranch determinant budget |
| `target_normalized_det_le_one` | Actual nonbranch unit-family bound |
| `branch_normalized_det_le` | Actual branch determinant budget |
| `branch_normalized_det_le_one` | Actual branch unit-family bound |

## Diagnostics and custody

The first candidate already qualified the generic determinant law, unit
family laws, and actual infinity normalized-entry estimate. Its two root
elaboration issues were the namespace of the pinned `ofAdd_sum` theorem
and missing explicit `Fin n` annotations in one entry-bound hypothesis.
The retained `attempt-1.log` and source receipt bind that failed candidate;
its dependent `sorryAx` outputs are rejected as qualification evidence.

The repaired candidate also added the separately gated constant-column
cancellation identity and its unit-bound transfer. It passed all 15 audits
without warnings in `attempt-2.log`. The same source then passed the final
`-o` qualification command and remains immutable.

The author edited only N41 source and assigned evidence. All Lean/Lake
execution remained with `interchange_proof`. No predecessor, pinned
dependency, manifest, project registration, or resource limit was changed.

## Remaining global boundary

The local budget B_n is uniform across n-function normalized cofactors
and the unit-family result controls points outside their monomial support.
A complete support set, its degree-six bound, a product formula, a global
common pole divisor, and the resulting height estimate still require
separate concrete proofs. N41 alone does not establish circuit spread,
FEI, or the final higher-summand growth theorem.
