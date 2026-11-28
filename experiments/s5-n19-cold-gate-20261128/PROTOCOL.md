# Frozen N19 four-summand cold-query screen

Frozen before the first solver run in this directory. The earlier unrecorded
instrument pilot used a positive point outside the selected prime subgroup;
it chose `n=19,k=4` only. It found about 0.8 s to construct the tree input,
3.7 s to construct the one-witness input, and 0.006 s for an in-process
direct pair table. None of those times enters the comparison below.

## Fixed cell and controls

- Binary Koblitz `y²+xy=x³+1` over `F_2^19`, modulus integer `524327`,
  subgroup order `r=130873` and cofactor `4`.
- One factor base: all rational point lifts of nonzero `x<16`, precisely
  `[1,3,5,6,7,8,11,13]`, with both signs. The base is held identical in
  the direct, O-aware tree, and one-witness arms.
- Planted positive subgroup point `R=(238313,23725)`, formed from the four
  distinct-abscissa lifts `x=(1,3,6,8)`; check `rR=O`.
- Negative subgroup point `R=(165165,232688)`, the cofactor-four projection
  of the first point from Python RNG seed `20261128`; direct pair-table
  enumeration found no four-summand representation at either point lift of
  its `x`. Check `rR=O` again during replay.
- The solver sees the target abscissa; the direct arm checks both target
  point lifts. All found abscissa tuples must agree with the group-law
  oracle. A SAT verdict is accepted only if a direct row exists; an UNSAT
  verdict only if none exists. A timeout is censored.

## Algorithms and measurements

The O-aware tree and one-witness Boolean inputs come from the existing
`norm-s5-screen-20261128/cold_generate.py` and
`crossed-s3-solver-20261128/generate.py`. SHA-256 values at freeze:

```
bac002f44c842042f0ba1176f03e0c90e9da18fb7e46402fd473332973d2e9c5 cold_generate.py
9d09a06f32207fa6ccf4d4ce9db972eb616ffac9db4683b58fe8ead44c4019f6 generate.py
0e5a650d3717ac029e3cbbc10c8e7f1525c11f46461d651187ce40d89c25afe1 csd/ic_dreg.py
```

The direct arm lifts every base abscissa, builds a signed ordered pair-sum
table once per cold query, joins complements for both target lifts, checks
each output by four-point addition, and serializes every distinct ordered
abscissa tuple. It includes base lifting and verification in its time.

Three fresh runs per target and arm. Alternate solver arm order by repeat.
For each solver run: build its input afresh, then run msolve 0.11.0 in a
fresh one-thread process with `-v 2 -g 2 -c 0 -t 1 --random-seed 12345`.
Cap the solver process at 30 seconds wall time. Preserve input hash/size,
generation wall and CPU, solver wall and CPU, peak memory if available,
exit/timeout state, output/log hashes, maximum logged F4 degree, and raw
output/logs. Count failed/timeout attempts at the cap; never turn a timeout
into a completed UNSAT result. Record direct wall and CPU for each repeat.
The primary complete-query comparison is cold generation + solver +
extraction + point verification against complete direct, but a solver output
that lacks enumerable rows is only a component measurement. If extraction
is not implemented or a solver is censored, report that gate as unresolved.

The positive and negative targets are separate strata; do not pool them.
The host may have other processes, so CPU is primary for stage ratios and
wall is reported with load. A ratio is not promoted if CPU contention or
output semantics are unresolved.

## Decision

One-witness can advance only if it returns the same checked rows on both
targets and its cold complete-query cost beats direct on both, with no
censoring. Otherwise preserve the stage behavior and mark the complete-cost
gate negative or unresolved, as appropriate. This small cell does not
establish a degree-131 cost law or an end-to-end ECDLP gain.
