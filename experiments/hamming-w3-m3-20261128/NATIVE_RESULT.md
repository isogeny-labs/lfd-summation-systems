# Native direct pair-table cost on the frozen weight-three bases

**Result:** a compiled direct counting oracle checks all 24 frozen targets
and reproduces every saved two- and three-summand relation count. The median
fresh-process wall time for the 12-target panel is **0.154 s** at degree 17
and **0.598 s** at degree 19. This substantially lowers the direct cost
floor that a Hamming-ideal `S4` solver must challenge. The native oracle
counts relations and checks one witness per positive target; it does not
materialize and verify every relation row or solve a logarithm.

The [protocol](NATIVE_PROTOCOL.md) and deterministic [input](native_input.txt)
were committed at `6173b50` before the native code was timed. The input
is generated from the frozen [Python census](results.json), SHA-256
`6c65473e39e1ddcb7dc0165f0b9b070ff88ae5e53eae56058ba44ef851fd6ccc`.
It retains the exact 12 targets at each degree, including all two-summand
failures, and the expected ordered and unordered counts. The native
program reconstructs the base independently from the modulus and normal
element, builds its own field arithmetic and curve law, then compares
all four counts for every target. Every positive target supplies a checked
three-point witness. Both compiled configurations passed: optimized
`-O3 -DNDEBUG`, and a debug build that verifies every computed inverse.

## Timing and exact output

Three fresh processes per degree were run in alternating order on the same
Mac. Each process parsed the input, rebuilt the base and pair table, and
queried all 12 targets. Raw stdout, stderr, exit states, source/input/binary
hashes and timings are in [native_runs.json](native_runs.json).

| Degree | Signed base points | Pair attempts / distinct sums | Ordered / unordered three-sum counts over 12 targets | Median outer wall | Median in-process wall / CPU | Median pair-table wall | Median 12-query wall |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 17 | 783 | 613,089 / 111,895 | 39,849 / 6,659 | 0.159 s | 0.154 / 0.153 s | 0.143 s | 0.0093 s |
| 19 | 1,331 | 1,771,561 / 391,477 | 46,911 / 7,836 | 0.609 s | 0.598 / 0.596 s | 0.573 s | 0.0194 s |

The first degree-17 repetition took 0.476 wall / 0.216 CPU seconds inside
the process; its wall time exceeded CPU under host activity. All three
records remain in the raw file. Medians are descriptive for this host and
implementation, not scaling estimates.

For a cold single-target *counting* query, charging process startup, base
and pair table, and the slowest of the twelve observed target scans gives
a derived median upper estimate of **0.150 s** at degree 17 and **0.592 s**
at degree 19. The subtraction of the other eleven scans is a derivation
from panel runs, not a separately timed one-target process. Full row
materialization and verification would add work. A 12-target amortized
comparison may charge the table once, but that is a different workload.

The direct table implements the same signed point relation as the saved
census: `P+Q+S=R` iff the stored pair sum `Q+S` equals `R-P`. The earlier
[Sage replay](verify_sage.py) checked the curve orders, bases, targets and
one relation witness per positive target independently. The native program
also checks its count against the frozen manifest for every target, not
just the aggregate totals.

## Next solver gate

The algebraic candidate needs a complete `S4` system with exact
weight-three membership, an infinity-aware relation lift, and a solver
that emits verified useful rows. Benchmark it on **these same 24 targets
and bases**, including input construction, every failed call, extraction,
verification, and the full row set. The native timings are a counting
floor; a full-output direct collector is the matched baseline for an
all-relations solver. The algebraic candidate must also measure solving
degree and independent relation rank. None of those quantities follows
from the coverage counts or this native speed measurement.

## Reproduction

```sh
python3 experiments/hamming-w3-m3-20261128/make_native_input.py
python3 experiments/hamming-w3-m3-20261128/run_native.py
c++ -std=c++20 -O2 experiments/hamming-w3-m3-20261128/native_direct.cpp -o /tmp/hamming-w3-native-direct-checked
/tmp/hamming-w3-native-direct-checked experiments/hamming-w3-m3-20261128/native_input.txt 17
/tmp/hamming-w3-native-direct-checked experiments/hamming-w3-m3-20261128/native_input.txt 19
```

The first generator is byte stable against the committed input. The
runner overwrites `native_runs.json`, so use a separate checkout or save
the original file before repeating the timing experiment.
