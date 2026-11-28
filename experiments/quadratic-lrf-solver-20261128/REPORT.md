# Quadratic LRF root-coordinate lift — 2026-11-28

## Decision

The exact quadratic root-coordinate presentation found the same signed
two-point relations as native LRF on the frozen degree-23 positive and
negative controls. Its complete cold query was slower in every matched
repetition: median wall 0.1245 versus 0.0795 seconds on the positive
target, and 0.0957 versus 0.0807 seconds on the negative target. It does
not pass this cell's total-cost gate. The input equations have Boolean
degree at most two; neither their actual algebraic solving degree nor a
higher-arity cost improvement was measured.

## Construction and soundness

The [frozen protocol](PROTOCOL.md) fixes the existing `(n,k)=(23,11)`
ordinary binary-curve cell, target indices 0 and 1 in the prior manifest,
and exact source hashes. For each target, the LRF linear system has a
nine-dimensional affine kernel. Its solution gives affine field elements
`e1(g)` and `e2(g)`. The new system introduces 11 root-coordinate bits
`z`, sets `x(z)=sum_i z_i 2^i`, and imposes 23 coordinate equations of

`x(z)^2 + e1(g)x(z) + e2(g) = 0`.

The squaring map and `e1,e2` are affine over `F_2`; the product is
bilinear, so the Boolean input degree is at most two. A root `x(z)` in the
fixed subspace has its partner `x(z)+e1(g)` there as well. The LRF line
formula recovers the two signed curve points; independent group addition
checks their sum is the target. Conversely, every nondegenerate native LRF
pair supplies a kernel coordinate and a root. Blocking `g` after each SAT
model removes the second root's duplicate pair. This is a different
presentation of the existing relation family, not a new summation law.

Before timing, [check.py](check.py) evaluated the field equation on every
`512 × 2,048 = 1,048,576` kernel/subspace combination **per target**.
It also compared gate clauses to the independent field equation on 1,028
positive and 1,024 negative assignments, including all positive roots.
The positive target had four roots representing two signed point pairs;
the negative target had none. Both exact pair sets matched native LRF and
each pair passed group-law verification. The `e1=0` repeated-root case is
included in the equation and point check; neither selected target has an
exceptional `x(R)=0` branch.

## Complete cold queries

Three fresh-process repetitions per target and arm were rotated on one
host. The native arm includes Python startup, field/curve and factor-base
setup, the full LRF query and point verification. The lift arm includes
the same setup, affine-system construction, CNF generation, all Kissat
4.0.4 calls, model extraction and point verification. Every solver arm
reached final UNSAT; there were no model or time caps.

| Target | Signed pairs | Native median wall / CPU | Lift median wall / corrected CPU | Lift input | Kissat calls / conflicts | Lift ÷ native wall |
|---|---:|---:|---:|---:|---:|---:|
| Positive `(3073458,1159937)` | 2 | 0.0795 / 0.0766 s | 0.1245 / 0.1207 s | 321 vars, 1,111 clauses, 14,234 bytes | 3 / 348 | 1.57× |
| Negative `(1077632,4461296)` | 0 | 0.0807 / 0.0772 s | 0.0957 / 0.0926 s | 305 vars, 1,047 clauses, 13,382 bytes | 1 / 229 | 1.19× |

The CPU values marked corrected use the [explicit amendment](AMENDMENT.md).
The first wrapper counted solver child CPU twice; the unmodified raw
[runs.jsonl](runs.jsonl) retains that value. The audit subtracts the
separately stored solver CPU for each lift run. Wall times, solver logs,
relations and statuses are unchanged. The corrected runner avoids that
double count on future repetitions.

The native in-worker query itself took about 0.003 seconds, versus about
0.018 seconds for the negative lift and 0.047–0.058 seconds for the
positive lift. Cold startup is charged equally in the table. The negative
wall margin is modest on a shared host, but each repetition and its CPU
measurement has the same ordering. The result is limited to this cell,
solver and implementation.

## Custody and next gate

The [analyzer](analyze.py) verifies all 12 records, the frozen input hashes,
the exact signed pair sets, solver SAT/UNSAT sequence, projected model
blocks, conflict totals, source hashes and raw output hashes. It writes
[analysis.json](analysis.json); individual solver logs are in `raw/`.

```sh
python3 experiments/quadratic-lrf-solver-20261128/check.py
python3 experiments/quadratic-lrf-solver-20261128/run.py
python3 experiments/quadratic-lrf-solver-20261128/analyze.py
```

The solver screen does not improve relation yield per linear system: it
rephrases the same predicate. It also does not show lower *solving degree*
from its quadratic input degree. A new lead needs either additional valid
relations at fixed base and target, or a measured complete-query cost below
native LRF, before relation collection, matrix rank and same-target rho
are considered.
