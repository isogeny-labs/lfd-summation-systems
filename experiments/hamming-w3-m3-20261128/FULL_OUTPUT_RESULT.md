# Complete direct relation collection on the weight-three bases

The native collector emitted and verified **every distinct unordered signed
three-point relation** on the 24 frozen Koblitz targets. An independent
Python implementation generated identical canonical row files byte for
byte. The median fresh-process wall time for base construction, pair-table
construction, all twelve target queries, row serialization and row
verification was **0.079 s** at degree 17 and **0.242 s** at degree 19.
These are complete relation-row costs for this fixed panel; relation-matrix
rank, logarithm solving and a Hamming-ideal `S4` solver remain unmeasured.

The [protocol](FULL_OUTPUT_PROTOCOL.md) was committed at `fb4c894`
before the run. It binds the same `native_input.txt` used by the earlier
[counting screen](NATIVE_RESULT.md), including all target identities,
failed two-summand cases and expected three-summand row counts.

## Exact rows and independent replay

The collector builds only pairs `(j,k)` with `j<=k`, sorted by group sum.
For each target `R`, it looks up `R-P_i` and emits only pairs with `i<=j`.
This yields one row per signed point multiset `(i,j,k)`. It verifies
`P_i+P_j+P_k=R` by a fresh curve addition for **every emitted row**.
Rows are sorted by target index and point indices and include the target
index, so target failures contribute an empty interval rather than being
discarded.

| Degree | Signed base points | Unordered pair attempts | Distinct pair sums | Complete rows over 12 targets | Canonical row-file SHA-256 |
|---:|---:|---:|---:|---:|---|
| 17 | 783 | 306,936 | 111,895 | 6,659 | `8d30f04d5b7e7c29ddc398494da6a096abca0fd5777314278996e114b8cdddf8` |
| 19 | 1,331 | 886,446 | 391,477 | 7,836 | `a2bb60943ca9a783b927868c716086c33932b50221d2830616946bd5cbfcdd5b` |

The complete files are [degree 17](full_rows_n17.txt) and
[degree 19](full_rows_n19.txt). `verify_full_rows.py` reconstructs each
field, normal basis and signed base with the repository's separate Python
field and point law. It independently enumerates unordered pairs, derives
every target's rows, checks every point identity and matches the native
files byte for byte. The files have 91,128 and 114,607 bytes respectively.

## Charged cost

Three fresh processes per degree were run in alternating order on the same
Mac. Each process parsed the frozen input, built its base and pair table,
and wrote and verified all twelve target row intervals. Raw per-run wall,
CPU, per-target times, stdout/stderr, statuses, source and binary hashes
are in [full_output_runs.json](full_output_runs.json).

| Degree | Median outer wall | Median in-process wall / CPU | Median pair-table wall | Median twelve-query output wall | Derived median cold one-target upper estimate |
|---:|---:|---:|---:|---:|---:|
| 17 | 0.083 s | 0.079 / 0.079 s | 0.070 s | 0.0071 s | 0.077 s |
| 19 | 0.246 s | 0.242 / 0.242 s | 0.223 s | 0.0136 s | 0.234 s |

The cold one-target figure is derived from each panel run as outer wall
minus the twelve-query wall plus that run's slowest single target. It
charges the full base and table, input parsing and process startup, but
it is **not** a separately timed one-target process. The full twelve-target
times are directly observed. The first degree-17 outer wall was 0.222 s
versus 0.080 s inside the process; all six runs remain in the record.
Compilation is outside the query timing and its exact command is saved.

This collector is faster than the previous native *counting* implementation
despite writing rows: it builds only the 306,936 or 886,446 unordered pairs,
whereas the counting implementation built all 613,089 or 1,771,561 ordered
pairs. The comparison is between two direct implementations with different
table constructions, not an algebraic solver comparison. The measured
wall and CPU values are host-specific and do not imply a scaling law.

## Next gate

A Hamming-ideal `S4` formulation must preserve these exact row sets,
including repeated-point and infinity intermediate branches. It must
then be timed on the same 24 targets with input generation, all failed
calls, complete extraction and point verification charged. Its exact
solving degree and the rank of these relation rows after subgroup
projection are still needed. A component improvement is not yet a
same-target end-to-end crossover.

## Replay

```sh
python3 experiments/hamming-w3-m3-20261128/check_full_output_runs.py
python3 experiments/hamming-w3-m3-20261128/verify_full_rows.py
```

`check_full_output_runs.py` checks all six receipt records, source hashes,
target coverage and row-file hashes. To repeat timings, run
`python3 experiments/hamming-w3-m3-20261128/run_full_output.py` in a
separate checkout or save the original run file first.
