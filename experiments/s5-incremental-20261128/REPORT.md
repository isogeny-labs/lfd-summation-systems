# Incremental S5 gate enumeration — 2026-11-28

## Decision

Keeping one CryptoMiniSat solver alive across leaf-tuple exclusions did not
make the compact one-witness S5 query competitive on the frozen degree-19
cell. All three positive repetitions reached the precommitted 30-second cap
after 15 of the 24 independently known rows. One negative repetition
completed UNSAT in 29.42 seconds; two reached the external cap with no
terminal solver status. These are censored or completed outcomes as stated,
not zero-result substitutions. The complete fresh direct query took less
than 0.15 seconds in every repetition.

## Matched identity and exact relation

The [protocol](PROTOCOL.md) froze the same `y²+xy=x³+1` curve over
`F_(2^19)`, same eight factor-base abscissas, and same two prime-subgroup
target points as [PR #118](../s5-gate-circuit-20261128/REPORT.md). The
CNF input hashes, sizes, clause counts and variable counts exactly match
that predecessor for each target. The finite and O branches encode its
already checked one-witness S5 predicate. The only new variable in this
screen is solver session lifetime: one CryptoMiniSat 5.14.7 process keeps
learned state while adding a blocking clause for each 16-bit leaf tuple.
All 45 positive SAT tuples across three repeats were distinct within their
respective run, belonged to the direct row set, and passed independent
point-addition verification. The negative complete run ended in UNSAT.

## Cold measurements

Each arm ran three cold repetitions on the same host. The direct arm starts
fresh Python and performs factor-base lifting, pair lookup, enumeration and
verification. The incremental arm rebuilds and serializes the input,
starts a fresh native solver process per repetition, loads every clause,
solves repeatedly with one blocking clause per returned tuple, and verifies
the outputs. Its 30-second budget applies to the complete query. Wall and
CPU are recorded per repetition in [runs.jsonl](runs.jsonl).

| Target | Direct rows | Direct median wall / CPU | Incremental wall seconds | Incremental state and model counts |
|---|---:|---:|---|---|
| Positive `(238313,23725)` | 24 | 0.0873 / 0.083 s | 30.13, 30.02, 30.04 | capped: 15, 15, 15 rows |
| Negative `(165165,232688)` | 0 | 0.1388 / 0.105 s | 31.01, 31.01, 29.42 | capped, capped, complete UNSAT; 0 models each |

The positive censored queries were already at least 340 times the complete
direct median wall time before finding all rows. The negative complete
query was more than 200 times the direct median. These ratios describe
the measured cell and implementation; the positive *complete* solver cost
is not known. The two negative external timeouts were given one second of
process-cleanup slack, explaining their approximately 31-second wall
records. They produced no final conflict count; the zero stored in their
`conflicts` field is a missing-statistics placeholder, not a measured zero.

The [previous gate run](../s5-gate-circuit-20261128/REPORT.md) used fresh
Kissat processes per model and completed both cells. Comparing its wall
times to this incremental screen is descriptive because the solvers differ;
it does not isolate the effect of keeping a solver alive. Nor do SAT
conflicts measure exact LFD or F4 solving degree.

## Audit and replay

The [audit](analyze.py) checks all 12 records, exact input identity with
PR #118, direct row sets, model subset and distinctness, completion status,
source hashes, and raw solver stdout/stderr hashes. It writes
[analysis.json](analysis.json). The native [runner](incremental.cpp) is
compiled by [run.py](run.py) against the installed CryptoMiniSat library;
the executable is an ephemeral build artifact.

```sh
python3 experiments/s5-incremental-20261128/run.py
python3 experiments/s5-incremental-20261128/analyze.py
```

The measurement script resumes existing records. To repeat it from scratch,
use a fresh copy of this directory or archive the existing records and raw
outputs first. The predecessor's semantic checks and this run's independent
point checks jointly establish the returned relations' correctness.

## Next gate

Further solver changes should first show a credible path to a complete
same-base query below the direct pair-table cost. The present data give no
such path at degree 19. A mathematically different relation family needs
an exact equivalence or soundness proof, a yield model, and a frozen
same-target cost comparison before any larger campaign.
