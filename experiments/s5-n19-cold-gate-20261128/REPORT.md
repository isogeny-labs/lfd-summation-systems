# Degree-19 four-summand cold-query gate — 2026-11-28

## Decision

The previously correct O-aware (S_5) one-witness presentation does not
improve complete relation-query cost in this matched degree-19 cell. Its
**input generation alone** takes 41–44 times the complete fresh-process
direct pair-table query. All tree and one-witness msolve runs reached the
pre-registered 30-second cap without an output, so solver degree and
relation extraction are censored. The candidate cannot pass this cell's
cold-cost gate even if its solver stage were made free, because its measured
setup already exceeds the complete direct query.

This result applies to the specific direct Boolean generator and factor
base. It is not a lower bound on every encoding of (S_5), nor an
extrapolation to degree 131.

## Frozen comparison

The [protocol](PROTOCOL.md) fixes `y²+xy=x³+1` over `F_(2^19)`, the same
eight nonzero factor-base abscissas in every arm, one planted four-summand
prime-subgroup target and one subgroup target with zero direct rows.
Both target points passed `rR=O` with `r=130873`; all base abscissas were
lifted by the independent group-law oracle. The direct pair table checks
every output by four-point addition and deduplicates ordered abscissa
tuples. It found 24 rows for the positive target and zero for the negative
target, with identical row hashes across all three repeats.

The tree and one-witness inputs come from the source-hash-frozen generators
already checked in the [O-aware S5 screen](../norm-s5-screen-20261128/REPORT.md).
Each input was regenerated in every repeat. The solver used msolve 0.11.0,
one thread, the fixed flags and seed in the protocol; each process had a
30-second wall cap. The host had 14 logical CPUs and load averages near
8–11 before measurement, so wall differences close to parity would not be
interpretable. The gap here is much larger, and CPU agrees.

| Target | Direct rows | Complete direct median fresh-process wall | Tree input median build wall / bytes | One-witness input median build wall / bytes | Solver status, each arm |
|---|---:|---:|---:|---:|---|
| Positive | 24 | 0.0813 s | 0.7063 s / 208,700 | 3.3378 s / 7,892,356 | 3/3 capped at 30 s |
| Negative | 0 | 0.0829 s | 0.7220 s / 233,100 | 3.6433 s / 7,796,835 | 3/3 capped at 30 s |

The direct fresh-process median includes Python startup, source checks,
field/curve setup, base lifting, pair table, output enumeration and point
verification. Its in-process diagnostic time was approximately 0.004 s;
that narrower figure is **not** the primary baseline. The algebraic build
times exclude the fresh solver process startup, which only makes their
lower-bound comparison more favorable to the algebraic arms. The
one-witness build CPU medians are 3.3245 s (positive) and 3.6339 s
(negative), versus direct fresh-process CPU medians 0.0780 and 0.0791 s.

The partial msolve logs reached at most logged F4 degree 4 for the tree
and 7 for one witness before the cap. These are **partial trajectory
observations**, not exact solving degrees. No solver output was accepted as
SAT or UNSAT, and no algebraic relation rows were extracted. Failed and
censored attempts remain in the raw record; the positive direct row set
serves as the independent existence control.

## Replay and custody

```sh
python3 experiments/s5-n19-cold-gate-20261128/run.py
python3 experiments/s5-n19-cold-gate-20261128/measure_direct.py
python3 experiments/s5-n19-cold-gate-20261128/analyze.py
```

The first command resumes missing (target, arm, repeat) records. The second
refuses to overwrite prior fresh-process records. The [analyzer](analyze.py)
checks all 18 primary records, six fresh direct records, source and raw-file
hashes, row counts, target strata and repeated input hashes. It writes
[analysis.json](analysis.json). Per-run timings and direct witnesses are in
[runs.jsonl](runs.jsonl); fresh direct timings are in
[fresh-direct-runs.jsonl](fresh-direct-runs.jsonl); solver stdout, stderr,
and output files are in `raw/`. Input files are regenerated deterministically
and their hashes and sizes are recorded in every run.

## Next gate

A four-summand formulation must avoid this expensive Boolean expansion or
show a solver advantage large enough to pay for it on a base where direct
pair tables are themselves costly. The current one-witness presentation
does neither at degree 19. Any future candidate should freeze an
intermediate-size cell and charge setup, solver work, extraction, failures,
verification, relation-matrix rank and a same-target rho control before an
end-to-end claim.
