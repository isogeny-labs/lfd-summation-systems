# Matched S3 SAT cost screen

## Execution and validation

The [protocol](PROTOCOL.md) was committed before the run. The exact four
Koblitz factor-base fixtures are reused, but this component screen uses
only the two `m=2` cells and its own frozen 32 random plus eight planted
public targets per cell. All 160 SAT arm records completed with no timeout
or model cap. The single circuit builder generates both arms; only the
linear Frobenius square and exact numeric comparator change. Every model
set agrees with an independent signed-point pair index for that target
and arm, and every retained row is checked by point addition. The direct
pair query and cold BSGS controls verify the same public targets. Raw
per-target records, target scalars used only for validation, circuit sizes,
models, rows, conflicts, CPU, wall, and source hashes are in
[results.json](results.json). Sage 10.10.rc0, Kissat 4.0.4, macOS 27.2.0
arm64. The target and circuit generation run in the same Sage process;
the SAT timer includes per-target CNF construction, all Kissat calls,
blocking, model extraction, lifting and verification.

The [analysis script](analyze.py) reproduces [analysis.json](analysis.json)
with `python3 experiments/tau-horner-s3-cost-20261128/analyze.py --check`.
Its 95% intervals are a deterministic 10,000-draw paired target bootstrap,
conditional on this panel and host. A zero-row denominator draw is skipped
and counted in the JSON. They are descriptive uncertainty intervals, not
proof of a broad performance difference.

| Field, target stratum | Ordinary rows / CPU s | Horner rows / CPU s | Horner / ordinary CPU per row | Paired 95% interval |
| --- | ---: | ---: | ---: | ---: |
| `2^17`, random 32 | 5 / 4.572 | 16 / 8.718 | 0.596 | [0.199, 1.151] |
| `2^19`, random 32 | 7 / 18.994 | 17 / 40.890 | 0.886 | [0.367, 1.655] |
| `2^17`, planted 8 | 9 / 0.510 | 11 / 1.111 | 1.781 | [1.419, 2.343] |
| `2^19`, planted 8 | 11 / 1.898 | 13 / 3.559 | 1.587 | [1.224, 2.210] |

The random-target Horner ratios favor it numerically, but both intervals
include one and the ordinary arm has only five or seven rows. The planted
ratios go the other way. Thus this panel does not establish a stable
solver-structure advantage. The Horner CNFs have more variables and clauses
on average in both cells, though some `2^17` individual queries are smaller;
the raw records retain every size.

## Same-target cold controls

For the 32 random targets, total wall seconds are:

| Field | Ordinary SAT | Horner SAT | Cold ordinary direct pair | Cold Horner direct pair | Cold BSGS |
| --- | ---: | ---: | ---: | ---: | ---: |
| `2^17` | 4.602 | 8.738 | 0.099 | 0.218 | 0.087 |
| `2^19` | 19.238 | 40.907 | 0.213 | 0.498 | 0.119 |

The direct controls rebuild a point hash on each target; BSGS rebuilds
its baby table on each target. All use the same public curve and target.
Common curve/base validation setup is recorded separately, so the SAT
columns are already slower even before charging it. The shared direct
pair index used solely to audit complete SAT model sets is excluded from
the solver and direct-query timers, and its elapsed setup is recorded.
These are small-field Sage and Kissat implementations, not an optimized
generic-attack benchmark.

The screen measures SAT conflicts and cost, **not** polynomial solving
degree. It does not run relation collection to rank, linear algebra, or
target-log extraction through the relation route. Any claim of an
end-to-end gain would require those stages and stronger matched native
baselines. On these exact public targets, the SAT route does not beat the
implemented cold BSGS control.
