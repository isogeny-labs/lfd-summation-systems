# S5 infinity branches and useful coefficient rank — 2026-11-28

## Decision

The 24 ordered four-summand rows in the earlier positive degree-19 screen
are **one** relation after quotienting permutations and global target sign.
One of its four factor-base points has order four and maps to `O` under
the cofactor projection, so the relation has only three nonzero prime-
subgroup factor-base columns. It remains a valid positive relation
control, but it is not evidence of 24 independent rows or a primitive
four-column relation.

An intermediate pair summing to `O` cannot add coefficient rank over
the available two-summand relations. Its two points cancel, leaving the
other pair equal to the target. This is a general group-law identity,
independent of Semaev coordinates or a solver. The frozen base-pair
target confirms it exactly: 80 ordered four-summand abscissa rows, yet
zero added rank over the two-summand row.

## Mathematical reduction

For any abelian group and factor base, suppose
`P1+P2=O` and `P1+P2+P3+P4=R`. Then `P2=-P1` and
`P3+P4=R`. In the logarithm equation, the `P1,P2` coefficients cancel.
Thus an intermediate-`O` S5 branch reproduces an m=2 equation on the
same residual points. This statement also holds when `R=O`; it does
**not** assert that all four-point sums to `O` contain a canceling pair.
Those cases must be checked separately.

For the measured Koblitz curve, the group has prime-order component
`r=130873` and cofactor four. We project each fixed base lift by `[4]`,
drop a column only when its projection is `O`, and merge exactly equal
or inverse projected points. Of the eight abscissas, `x=1` has lift
`(1,0)` of order four and disappears; the other seven give distinct
nonzero projected columns. For finite `R`, an equation from a tuple
summing to `-R` is multiplied by `-1`, then the target coefficient
`-1` is appended. For `R=O` the appended coefficient is zero. Modular
rank is computed over `F_130873`; every coefficient row is independently
reconstructed as a point sum and checked to equal `O`.

## Exact four-stratum audit

The [protocol](PROTOCOL.md) fixed two previously measured subgroup
targets, a deterministic subgroup target formed by a signed base pair,
and `O`. [audit.py](audit.py) independently enumerates every signed
four-tuple from the 16 signed base lifts, verifies the group sum, and
checks that the projected abscissa row set equals the frozen direct
pair-table output. For the two old targets it also checks the prior
three-repeat row hashes.

| Target | Ordered abscissa rows | Signed multisets, raw / after global sign | Classes with inverse pair | Fixed-pairing O-compatible abscissa rows | m=2 rank | m=4 rank | New rank over m=2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Prior positive `(238313,23725)` | 24 | 2 / 1 | 0 | 0 | 0 | 1 | 1 |
| Prior negative `(165165,232688)` | 0 | 0 / 0 | 0 | 0 | 0 | 0 | 0 |
| Base-pair `(304832,456097)` | 80 | 18 / 9 | 16 | 16 | 1 | 1 | 0 |
| Identity `O` | 176 | 38 / 38 | 36 | 64 | 0 | 0 | 0 |

The base-pair target has two raw noncanceling signed classes. They are
`3(1,0)+(3,170827)` and its global negative. Since `[4](1,0)=O`,
both project to the same coefficient row as the two-summand relation.
The identity target likewise has two noncanceling signed classes,
`4(1,0)` and `4(1,1)`. Both are order-four torsion identities and
project to a zero row. Thus this **particular** base has no useful
four-point homogeneous relation at `O`. That is a finite-cell result,
not a theorem forbidding useful `R=O` relations on other bases.

The raw [results.json](results.json) retains every signed multiset,
projected base column, coefficient vector, target row hash, and rank.
It distinguishes ordered abscissa rows from signed point classes and
formal coefficient rows. The reported rank is rank of the coefficient
matrix for these exact relations; it is not a complete index-calculus
matrix-rank or target-resolution measurement.

## Research consequence

The prior 24-row positive cell is adequate for checking exact predicate
parity and solver overhead, but it is a weak test of useful four-summand
relation production. A stronger next cell should freeze a prime-subgroup
target with a signed four-point decomposition using four nonzero
projected base columns, no inverse pair, and no two- or three-summand
decomposition on the same base. The full cold solver, relation rank,
setup, failures and same-target generic control must then be measured.
Intermediate infinity alone cannot supply the missing rank.
