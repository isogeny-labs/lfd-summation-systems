# Prospective S5 norm GB-stage screen

This protocol is frozen before the first S5 solver timing. The algebraic
screen and generated inputs already exist; their reproducible source is
`screen.py` and the pre-solver output is `result.json`.

## Question and fixed comparisons

Can the fully eliminated four-summand S5 resultant reduce measured GB work
relative to the complete O-aware one-tree S3 system on the **same** binary
curve, finite target, and ordered factor base? This is a stage screen, not a
complete relation query or end-to-end ECDLP comparison.

The four fixed queries, drawn without changing target/base from the earlier
frozen manifest, are `(n,a,b,t) = (3,0,1,0), (4,0,1,0), (4,0,1,8),
(5,0,1,0)`. The n=4 target 8 has zero relations; the other three have
positive relations. The S5 and tree input for a query use identical leaf
bits and membership constraints. S5 eliminates the pair coordinates; the
tree retains O-aware pair witnesses.

S5 input construction evaluates the symbolic resultant on every leaf-bit
assignment and uses a Boolean Möbius transform to form coordinate ANFs.
This costs exponential setup and must be charged in a future complete-cost
comparison. It uses no precomputed relation set. The independent point
addition sets in `screen.py` are used only to validate the inputs.

## Measurement

On one local host, run each arm in a fresh msolve 0.11.0 process, three
repetitions per query, alternating arm order by repetition. Command:
`msolve -f INPUT -o OUTPUT -v 2 -g 2 -c 0 -t 1 --random-seed 12345`.
The driver invocation is `python3 measure.py --candidate norm`.
Cap each process at 20 seconds; retain timeouts and errors. Record monotonic
wall time, child CPU, exit state, input/output/log SHA-256, and raw logs.
Do not start under material competing CPU load. Report per-query medians
only for completed runs, censored rows separately, maximum logged F4 degree,
and cumulative F4 matrix cells. Do not replace a timeout with zero or a
missing metric.

If S5 loses this stage or times out on the positive cells, record the
negative and do not promote it as a faster relation finder. If it wins, the
next gate is a cold setup-charged full-query replay with actual solution
extraction, point verification, failures, and matched rho. The GB command
alone cannot establish total cost or an ECDLP advantage.
