# Hamming S4 solver gate

Frozen before the algebraic input and solver measurements. Reuse exactly the
two field cells, 24 targets, normal bases, signed factor bases, and target
order of `results.json`. The complete group-law-checked relation files
`full_rows_n17.txt` and `full_rows_n19.txt` are correctness oracles, not
inputs to an algebraic solver. Retain planted and saved-scalar subgroup
targets as separate strata, with every failure and timeout in the record.

## Systems and soundness

Work on `K_0: y²+xy=x³+1`. For each target `R`, construct Boolean Weil
descent of `S4(x1,x2,x3,x(R))` in three normal-basis coordinate blocks,
each with Hamming weight at most three. Compare a direct resultant system
with the two-link split `S3(x1,x2,u)=S3(u,x3,x(R))=0`, including its
intermediate point-at-infinity branch. The direct and split equations are
algebraic abscissa filters; a zero is only a relation after each abscissa
is rationally lifted, signs are selected, and the three points are checked
to add to the exact target. Count false algebraic candidates. Check every
input equation on saved positive witnesses and compare extracted point
triples to the frozen complete output, using canonical indices.

Encode `weight <= 3` with the archived C-, FC-, or QFC-Hamming generators
on each 17- or 19-bit block; the monomial degree-four ideal is the
control. Verify each encoding against all `2^n` assignments for a single
block at each field size before solver use. Save variable count, generator
count, term count, and maximum **input** degree separately from any
observed solver degree. Do not infer solving degree from generator degree.

## Pre-solver amendment: binary adder-tree arm

After measuring only the bare split-S3 input, add a binary adder-tree
encoding as a separately labeled experimental arm. This amendment precedes
any Hamming-constraint or solver measurement. Each internal node of a
balanced tree adds the binary counts of its children with quadratic
full-adder equations. Set every root count bit above bit 1 to zero.
For fixed input bits, every auxiliary count and carry bit must be unique;
verify that property constructively and exhaustively test all input
assignments for each frozen field degree. Its low input degree does not
predict Groebner solving degree or total cost. Keep the C/FC/QFC and
monomial arms as controls.

## Matched cost and stop rule

On the same host as the native direct collector, time fresh-process cold
input construction, solving, recovery, point verification, and linear
algebra for each target. Include failed attempts and full solver timeouts.
Compare each target to the native full-output direct collector in
`full_output_runs.json`; use fresh-process wall and CPU, and retain host,
binary/source digest, commands, and raw outputs. Never pool target rows to
estimate one-target cost. If input construction alone exceeds the matched
complete direct cost, record the loss and stop that arm's timed solver run;
this is a cost gate, not a claim about the mathematical system. For a
solver-stage run, cap each target at 60 seconds wall and record timeout as
censored. A faster stage still needs the complete cold comparison and
ranked verified rows.

The decision criterion is lower complete median cold cost per same-target
verified independent row, with no target silently dropped, plus a measured
solver-degree reduction under a stated solver and monomial order. A cheaper
input or lower input degree alone does not meet the criterion. If all
arms fail the cheap cost gate, preserve that negative result and pursue a
different formulation rather than extrapolating an improvement.
