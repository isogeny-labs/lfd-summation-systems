# Compact one-witness S5 gate circuit — 2026-11-28

## Decision

Functional AND/XOR gates remove the expanded Boolean input bottleneck for this
degree-19 four-summand relation query. They do not make the complete query
cheaper on the frozen factor base: the fresh circuit solver query costs about
294 times the fresh direct pair table for the positive target and 98 times
for the negative target. This is an encoding result, not a new summation
polynomial or a measured reduction in LFD or Gröbner solving degree.

## Exact relation and checks

The [precommitted protocol](PROTOCOL.md) fixes the curve `y²+xy=x³+1` over
`F_(2^19)` with modulus `524327`, eight factor-base abscissas
`[1,3,5,6,7,8,11,13]`, and two prime-subgroup targets. The finite branch
uses `S3(x1,x2,u)=0` and the exact quadratic resultant of
`S3(x3,x4,v)` and `S3(u,v,t)`. The O branch requires `x1=x2` and
`S3(x3,x4,t)=0`. Equivalence clauses define every gate. The circuit thus
encodes the same O-aware one-witness S5 predicate as the
[earlier screen](../norm-s5-screen-20261128/REPORT.md), including its
exceptional branch.

The independent field evaluator and gate clauses agreed on all 4,096
assignments for each of two bounded degree-3 targets, and on 64
deterministic degree-19 assignments per target. At degree 3 the existential
predicate over the witness and O flag also agreed with direct four-point
addition for every allowed leaf tuple. Every SAT output in the measured
panel was independently checked by point addition. The 24 positive rows
match the direct row set on each repeat; the negative target has zero rows
in both methods. Final UNSAT calls make both enumerations complete.

## Cold matched measurements

Each arm was run three times per target. The direct arm starts a fresh
Python process, lifts the same factor base, builds its pair table, and
checks every row. The gate arm rebuilds and serializes CNF from scratch,
then starts a fresh Kissat 4.0.4 process for each model, blocking its leaf
tuple until UNSAT. Wall and CPU below are medians across three repeats.
The complete gate time includes construction, serialization, all solver
processes, extraction, and independent relation verification.

| Target | Rows | Direct wall / CPU | Gate wall / CPU | Gate build wall | Initial CNF | Solver calls / conflicts | Gate ÷ direct wall |
|---|---:|---:|---:|---:|---:|---:|---:|
| Positive `(238313,23725)` | 24 | 0.0836 / 0.0805 s | 24.5379 / 24.4918 s | 0.0135 s | 4,407 vars, 16,357 clauses, 271,287 bytes | 25 / 525,811 | 293.7× |
| Negative `(165165,232688)` | 0 | 0.0853 / 0.0821 s | 8.3195 / 8.2250 s | 0.0130 s | 4,249 vars, 15,725 clauses, 260,623 bytes | 1 / 141,549 | 97.6× |

The previous expanded one-witness ANF took 3.3378 and 3.6433 seconds to
build its respective positive and negative inputs, at about 7.9 and
7.8 MB. Its msolve calls were censored at 30 seconds. The compact CNF
improves input construction and size, but the solver comparisons use
different engines and encodings; they do not establish a solver-stage
speedup against msolve. No solver degree is measured by SAT conflicts.

All 12 measured records and every solver stdout/stderr file pass the
[audit](analyze.py), including source, input, row, status, and raw-file
hashes. There were no 30-second caps or model caps in this panel. The
positive arm incurred 24 SAT calls plus a final UNSAT call; the negative
arm incurred one UNSAT call. The chosen fresh-process enumeration is
reproducible but may be improved by a persistent incremental solver, so
this result is specific to the measured implementation and cell.

## Replay

```sh
python3 experiments/s5-gate-circuit-20261128/check.py
python3 experiments/s5-gate-circuit-20261128/run.py
python3 experiments/s5-gate-circuit-20261128/analyze.py
```

The run command resumes missing repetitions and preserves earlier raw
records. [checks.json](checks.json) records semantic checks;
[runs.jsonl](runs.jsonl) stores per-run times, rows, input hashes and solver
states; [analysis.json](analysis.json) summarizes the audited medians and
hashes. Individual solver logs are under `raw/`.

## Next research gate

A candidate should lower the *complete* relation-query cost on the same
target and factor base before advancing to larger base, relation-matrix
rank, and same-target rho comparison. The compact gate encoding is a
useful input generator, but its current cold SAT path does not pass that
gate.
