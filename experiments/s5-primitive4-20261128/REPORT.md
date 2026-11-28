# Primitive four-column S5 positive control — 2026-11-28

## Decision

The compact O-aware one-witness S5 gate circuit remains much more
expensive than the matched direct pair table on a **primitive**
degree-19 four-column positive target. Both arms found the identical
24 ordered abscissa rows in all three cold repetitions. The gate arm
completed SAT enumeration and final UNSAT in median 27.257 seconds;
direct lookup completed in median 0.08437 seconds. The gate/direct
wall ratio is 323.07 on this fixed cell. This closes the weakness of
the earlier positive control, which used an order-four torsion factor.

## Stronger target and exact relation

The [precommitted protocol](PROTOCOL.md) selects the first signed sum
of four distinct, non-torsion base abscissas in lexicographic order
whose target is a nonidentity prime-subgroup point and has no signed
base decomposition of arity at most three (up to global sign):

`(3,170824)+(5,503251)+(6,410866)+(8,441746)=(409929,315566)`.

The same eight abscissas `[1,3,5,6,7,8,11,13]` and the same curve
`y²+xy=x³+1` over `F_(2^19)` were used in both arms. All four selected
points have distinct nonzero images under the cofactor-four projection
to the order-130873 subgroup. The direct query found 24 ordered
permutations of this one four-column relation. The selection screen
found 120 qualifying signed four-tuples in its specified scan; that
number is a discovery-set count, not an estimate of relation yield.

The circuit uses the exact finite and intermediate-identity branches
already checked in [the predecessor](../s5-gate-circuit-20261128/REPORT.md).
The [control check](check.py) independently replayed target selection,
subgroup order, absence of shorter signed-base sums, all direct rows,
four projected columns, the planted finite witness, and 64 deterministic
field/circuit assignments. Every solver model was verified by direct
point addition and matched the frozen direct abscissa set.

## Complete cold comparison

Three fresh-process repetitions per arm were rotated on the same host.
Both include Python startup, source and curve checks, and base setup.
The gate arm additionally includes CNF build, every fresh Kissat 4.0.4
process, model blocking, extraction, final UNSAT and verification.
No run hit the 30-second or 256-model cap.

| Arm | Median wall | Median CPU | Rows | Solver work |
|---|---:|---:|---:|---|
| Direct pair table | 0.08437 s | 0.07994 s | 24 ordered; one four-column class | Complete enumeration |
| Compact gate CNF | 27.25731 s | 27.20444 s | Same 24; complete | 25 calls, 589,215 conflicts per repetition |

The initial gate input has 4,261 variables, 15,773 clauses and 261,399
bytes. Its hash was identical in all repetitions. The earlier positive
control's gate query took median 24.538 seconds on a target containing
one torsion factor. The new 27.257-second median is descriptive across
different target points; the matched claim here is the direct/gate
comparison on the **same** primitive target. The direct gap is large
and CPU agrees, despite possible shared-host wall variation.

The [auditor](analyze.py) checks six parent records, source and input
hashes, exact row sets, all 75 solver statuses and conflict totals,
worker-output reconstruction and raw stdout/stderr hashes. Its summary
is [analysis.json](analysis.json); per-run receipts are in
[runs.jsonl](runs.jsonl) and raw logs in `raw/`.

```sh
python3 experiments/s5-primitive4-20261128/check.py
python3 experiments/s5-primitive4-20261128/run.py
python3 experiments/s5-primitive4-20261128/analyze.py
```

This is a fixed-cell complete-query result. It does not measure an
algebraic F4 solving degree, relation collection across targets,
matrix rank beyond the one positive class, or a same-target ECDLP
total. An alternative S5 solver would need to cut the complete query by
more than 300-fold before it could challenge the
direct control here. A new relation family still needs a mathematical
soundness proof and a full cost gate.
