# Frozen compact one-witness S5 circuit screen

Frozen before coding the circuit and before any solver run in this directory.
An in-memory design probe on the positive target found approximately 4,407
variables, 16,357 clauses, 271 KB, and 16 ms to build/format a gate CNF.
That probe selected the encoding mechanism; it is excluded from measured
statistics. No SAT call was made.

## Question and scope

Can a functional AND/XOR gate presentation of the already proved O-aware
one-witness four-summand relation remove the expanded Boolean input cost
and yield a cheaper *complete* verified relation query than the matched
direct pair table? It is a new encoding of the same relation predicate,
not a new mathematical summation polynomial.

Use exactly the degree-19 `a=0,b=1`, modulus `524327`, factor-base
abscissas `[1,3,5,6,7,8,11,13]`, positive prime-subgroup target
`(238313,23725)` and negative prime-subgroup target `(165165,232688)`
from [the frozen predecessor](../s5-n19-cold-gate-20261128/PROTOCOL.md).
Its independent direct oracle found 24 ordered abscissa rows for positive
and zero for negative. Use the same lifts/signs and verify each SAT row by
point addition. The solver sees only the target abscissa.

## Exact gate equations

For leaves `x1..x4`, finite pair witness `u`, target abscissa `t`, and
Boolean flag `o`:

- `o=0`: impose `S3(x1,x2,u)=0` and
  `Res_v(S3(x3,x4,v), S3(u,v,t))=0`.
- `o=1`: impose `x1=x2`, zero the unused `u` bits, and
  `S3(x3,x4,t)=0`.

The inner resultant is the division-free quadratic formula in the
[existing S5 screen](../norm-s5-screen-20261128/REPORT.md). Encode every
field addition as XOR gates, multiplication as AND gates plus XOR
reduction, and squaring as a linear map. Every gate receives equivalence
clauses, not a one-way implication. Force each leaf nibble into the fixed
factor base. This is the same one-witness predicate whose O branch and
point relation were checked in the earlier screen.

Reuse the repository's `Circuit` gate implementation, frozen SHA-256
`e30a00a48bc961ea98f5900dec3964e1c9c17a01c9a9ae07885c1a7faff3b7b0`.
The predecessor direct runner and its analysis are frozen at SHA-256
`3f5a2a8709f9a84fad145f0d9ce56e2c40be0dc0842d21ad698565144454306f`
and `95cab515db111384594d969e736e5778cae51c910918ecb2be2d5c6dbc09dece`.

## Checks before measurement

1. Independent field-arithmetic evaluator must agree with the circuit's
   gate-clause truth value on every bounded `n=3,k=2` input and at least
   64 deterministic degree-19 assignments, including a planted relation.
2. For the bounded cell, existential circuit predicates over pair witness
   and O flag must equal direct four-point abscissa relations on every
   allowed leaf tuple and target abscissa.
3. The frozen degree-19 direct rows and target subgroup checks must replay.
   Any failure stops the solver run and is recorded as a construction error.

## Measurement

Three cold repetitions per target. Build and serialize CNF from scratch;
record wall/CPU, bytes, variables, clauses, and SHA-256. In a fresh
Kissat 4.0.4 process per model, run `kissat -s --seed=0 INPUT` and block
the returned **leaf tuple only**. Continue until UNSAT proves enumeration
complete, a 256-model cap is reached, or a 30-second total query wall cap
expires. Retain every model, solver exit state, conflicts, and raw output
hashes. Independently verify every model's leaf tuple against point
addition. A solver SAT model without a valid relation invalidates the arm;
incomplete enumeration is censored, not assigned zero rows.

Run the predecessor's direct algorithm in a fresh process three more
times on each target, charging startup and verification. Compare complete
cold circuit query to complete cold direct query per stratum. The positive
and negative controls are separate. Also report the prior expanded-ANF
generation and msolve cap as context, without treating different solvers
as a matched solver-stage comparison.

The host is shared; preserve wall and CPU, and treat close timings as
inconclusive. No exact LFD or Gröbner solving degree is inferred from SAT
conflicts. A candidate stage gain is not an end-to-end ECDLP gain.
