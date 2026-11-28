# CPU accounting amendment

The first complete panel was measured with a wrapper that stored
`cold_cpu_s = parent child CPU + worker-reported solver CPU`. On this host,
the parent child CPU already includes the solver descendant, so the stored
lift-arm CPU is double counted. The original `runs.jsonl` is retained
unchanged. For the six lift records, the corrected complete CPU is exactly
`cold_cpu_s - solver_cpu_s`. The six native records need no correction.

This amendment changes only derived CPU reporting. Wall times, solver
output, relation rows, conflict counts, statuses, and raw hashes are
unchanged. The runner source is corrected for future repetitions; it
does not overwrite existing records. The analyzer performs and labels the
subtraction explicitly.
