# Serial five-summand Gröbner-stage gate

Freeze before the first solver process. Inputs come from commit
`e4440fe685424d8d7260b551cbd7d018b044cdbd`, manifest SHA-256
`7c09bc9243e6c5f36bb53ec17c9b16a227bb0caca1858a24c9b3e2574d89d92c`.
Verify every input against its manifest SHA before running. Use
`msolve 0.11.0`, one thread, `-g 2 -c 0 -v 2`, fresh process per input.
Run all four cofactor branches for each of `torus_direct`,
`torus_circuit`, and `random_direct`, in that order, serially. Cap
each process at 30 seconds and record timeouts as censored. Keep
stdout, stderr, output, input hash, command, return code, wall and
child-CPU timing, and per-file SHA-256. Never replace a censored or
negative row with a later successful row.

Before any solver starts, record host load and refuse the run if idle
CPU is below 65%, or if a competing `msolve`, `cargo`, `rustc`, or
Picard collection or solver process is active. Recheck before each input; if
the host becomes busy, stop with remaining rows unrun. This gate is
for matched GB work and exact logged F4 degree, not a complete
relation-collection cost or an asymptotic runtime claim. Its input
systems have one fixed nonzero target; they do not represent a
distribution over targets. The published witness checks establish
that one branch per base has a solution, not that every branch does.
