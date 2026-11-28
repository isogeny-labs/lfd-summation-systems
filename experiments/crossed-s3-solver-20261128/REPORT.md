# Matched crossed-S3 solver panel: status

The [protocol](PROTOCOL.md) and generator were committed before data. The
generator produced 27 inputs for 9 selected finite-target queries on six
binary curves (n=3,4,5; a=0,1). Every generated S3 ANF passed 258
deterministic arithmetic evaluations per field. Exhaustive field-level
projection checks established that each O-aware single tree and crossed tree
has the same ordered factor-base-abscissa relation set as direct four-point
addition on all nine queries. The exact Boolean eliminant was generated from
that independent group-addition predicate. The n=3 curves had no selected
zero-relation target; the manifest records all selected queries.

**Post-measurement interpretation correction (28 November 2026).** The
frozen protocol called the direct Boolean eliminant a small-field baseline.
In `generate.py`, that arm's truth table is filled from `expected`, the
complete target-specific relation set found by exhaustive point addition.
Consequently its polynomial input already contains the query's answer. It is
an exact algebraic **oracle control**, not a usable cold relation-finding
method or a fair speed comparator. The separate direct-enumeration timing
proposed in the protocol was not performed. This correction changes no input,
raw solver record, or tree-versus-crossed comparison: those two polynomial
systems use the target and factor base, but do not use `expected` to form
their equations.
An [independent Sage point replay](sage-replay.json), with source committed
before its result, matched the full ordered tuple set on all nine queries,
including the n=5 cells. It used Sage finite fields and elliptic-curve point
addition rather than the generator's point arithmetic.
The generated msolve syntax was also evaluated directly on 1,503 positive
tree/crossed/direct witness assignments. All 29,184 Boolean leaf assignments
for the direct eliminants matched the expected relation predicate; see
[`input-verification.json`](input-verification.json).

The original full-solve measurement is incomplete. [A1](AMENDMENT-A1.md) records an
unsupported macOS address-space cap before any msolve run. [A2](AMENDMENT-A2.md)
records two 20-second censored, CPU-contended rows and why the panel was
stopped. The remaining 79 scheduled full-solve rows have no measurement.

The repeated headers came from msolve's default genericity retries during
rational parametrization. [A3](AMENDMENT-A3.md) freezes a separate
`-g 2 -c 0` GB-stage replay, which completed a read-only n=3 diagnostic
without the loop. The approved remote box timed out on SSH. The local host
then had a clear window, and all **81 frozen GB-stage runs** completed (nine
queries, three arms, three fresh-process repetitions). The next unrelated
batch started after the last row. All raw hashes, input hashes and within-arm
F4 geometry were checked by [`analyze_gb.py`](analyze_gb.py); the derived
records are in [`analysis-gb.json`](analysis-gb.json).

## GB-stage results

Solver: msolve 0.11.0, one thread, seed 12345, grevlex, `-g 2 -c 0 -v 2`.
The table gives median process wall time over three runs, maximum logged F4
degree, and crossed/single ratios of cumulative F4 matrix cells. All arms
used identical targets and factor bases. `D` is the direct Boolean eliminant,
whose construction used the already enumerated target-specific answer. Its
column is an oracle-control diagnostic only.

| n, a, target x | Relations | Tree s | Crossed s | D s | F4 degree tree / crossed | Crossed/tree matrix cells |
|---|---:|---:|---:|---:|---:|---:|
| 3, 0, 0 | 7 | 0.008 | 0.013 | 0.007 | 4 / 4 | 4.93× |
| 3, 1, 0 | 16 | 0.011 | 0.036 | 0.008 | 4 / 4 | 10.12× |
| 4, 0, 0 | 107 | 0.019 | 0.078 | 0.013 | 6 / 5 | 10.36× |
| 4, 0, 8 | 0 | 0.013 | 0.036 | 0.007 | 4 / 4 | 4.78× |
| 4, 1, 0 | 107 | 0.019 | 0.078 | 0.013 | 6 / 5 | 10.36× |
| 4, 1, 8 | 0 | 0.013 | 0.036 | 0.008 | 4 / 4 | 4.78× |
| 5, 0, 0 | 263 | 0.528 | 15.554 | 0.116 | 5 / 5 | 8.36× |
| 5, 1, 0 | 0 | 0.014 | 0.045 | 0.007 | 4 / 4 | 4.29× |
| 5, 1, 8 | 1 | 0.016 | 0.047 | 0.007 | 4 / 4 | 5.08× |

Crossed trees were slower in **9/9** matched GB queries. The median
crossed/single wall ratio was **3.12×**, median child-CPU ratio **3.35×**,
and median cumulative-matrix-cell ratio **5.08×**. In the two cells where
crossing lowered maximum logged F4 degree from 6 to 5, it increased matrix
cells by **10.36×** and wall time by about **4.2×**. The n=5 positive cell
was especially costly: crossed/single median wall ratio **29.48×**.

This is a concrete negative for the crossed presentation's GB stage on this
frozen range. The direct eliminant's fast GB stage cannot be promoted into a
solver result: constructing its input required the complete answer first.
Maximum logged F4 degree is an observed solver metric, not a proof of degree
of regularity. The GB-only command did not extract point relations. Input
construction, exceptional-branch recovery, solution extraction, verification,
relation failures across queries, linear algebra, and an identical-target
rho comparison remain outside this measurement. A total-cost advantage is
therefore unestablished; the crossed candidate has a strong negative stage
result and should not be promoted without a materially different encoding.

## A4 cold-cost floor against complete direct relation finding

The [A4 protocol](AMENDMENT-A4.md) was committed before the new timings.
Its cold generator reproduced **all 18 frozen tree/crossed inputs byte for
byte** without the target-specific answer set. The direct arm produced the
same ordered relation tuples as the earlier independent Sage point replay
on all nine queries in an untimed preflight. The direct algorithm builds a
signed pair table from rational point lifts, finds target complements,
verifies each signed witness, and serializes the complete relation set.

The [A4 analyzer](analyze_cold.py) checked **270/270** fresh-process cold
runs: exit state, output hash, frozen input hash for both polynomial arms,
and independent Sage tuple SHA-256 for the complete direct arm. All three
arms had ten repetitions per query, including the zero-relation cells.
Raw files are in `raw-cold/` and [`runs-cold.json`](runs-cold.json); derived
records are in [`analysis-cold.json`](analysis-cold.json). The original
81-run GB panel was re-audited from its raw records.

| n, a, target | Relations | Complete direct median wall s | Crossed input setup median s | Derived crossed setup+GB s | Derived/direct wall | Derived/direct CPU |
|---|---:|---:|---:|---:|---:|---:|
| 3, 0, 0 | 7 | 0.0312 | 0.0318 | 0.0446 | 1.43 | 1.41 |
| 3, 1, 0 | 16 | 0.0310 | 0.0320 | 0.0683 | 2.20 | 2.24 |
| 4, 0, 0 | 107 | 0.0319 | 0.0332 | 0.1112 | 3.48 | 3.59 |
| 4, 0, 8 | 0 | 0.0319 | 0.0351 | 0.0713 | 2.24 | 2.27 |
| 4, 1, 0 | 107 | 0.0334 | 0.0352 | 0.1132 | 3.39 | 3.51 |
| 4, 1, 8 | 0 | 0.0320 | 0.0348 | 0.0710 | 2.22 | 2.26 |
| 5, 0, 0 | 263 | 0.0382 | 0.0375 | 15.5915 | 408.14 | 420.83 |
| 5, 1, 0 | 0 | 0.0313 | 0.0357 | 0.0803 | 2.57 | 2.65 |
| 5, 1, 8 | 1 | 0.0309 | 0.0357 | 0.0832 | 2.69 | 2.74 |

The algebraic totals are **derived sums of separate cold-generation and
GB medians** from different host windows, not measured complete algebraic
queries. They omit witness extraction and point verification. The direct
arm's single-process time already includes both. On the closest cell
`n=3,a=0,target=0`, even the fastest observed crossed setup plus the
fastest crossed GB run exceeds the slowest observed complete direct run
(0.0440 s versus 0.0323 s). The n=3 cells are process-startup dominated;
an integrated implementation could alter that overhead, so this bound is
specific to the measured two-process pipeline.

**Conclusion for the frozen grid:** crossed S3 adds no relations, loses to
one tree on GB work in 9/9 queries, and its setup-plus-GB component floor
already loses to complete direct pair-table relation finding in 9/9. A
full extraction replay of this exact encoding cannot reverse that cost
comparison. This is a negative for this encoding and range, not a theorem
about every summation-polynomial presentation or larger curve. No matched
attack-level linear-algebra/rho comparison was undertaken because the
relation-query candidate did not pass this cost gate.
