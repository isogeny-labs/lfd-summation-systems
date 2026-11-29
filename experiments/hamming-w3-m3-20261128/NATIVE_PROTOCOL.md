# Native direct baseline protocol

Frozen before native timing. Input is the immutable `results.json` from
the [weight-three census](REPORT.md), SHA-256
`6c65473e39e1ddcb7dc0165f0b9b070ff88ae5e53eae56058ba44ef851fd6ccc`.
The native input file contains both field parameters and all 24 targets,
with exact expected ordered and unordered two- and three-summand counts.
It is generated deterministically from that JSON, not selected after runs.

Build the C++20 binary with Apple clang `-O3 -DNDEBUG`. Each repetition
starts a fresh process. For each degree, parse the input, reconstruct the
same normal-basis weight-three point base, build the full signed pair-sum
table, and answer every target. Check all four counts on all 12 targets
and a group-law witness for every positive target. Report wall and CPU
for base setup, pair table, 12-query scan, and the entire process. Do three
repetitions in alternating degree order; retain each record and any error.

Primary single-target cold estimate: fresh-process base setup plus full
pair-table build plus one target query; report its median across three
repetitions. Also report the 12-target reuse cost separately. Compilation
is excluded from a warmed executable query but its command and toolchain
are retained. Compare the native direct cost with Python only as an
implementation comparison; a future S4 solver must use these exact
targets and base and include its own input generation and verification.
