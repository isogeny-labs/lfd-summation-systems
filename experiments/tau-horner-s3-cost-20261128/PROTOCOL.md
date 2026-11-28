# Matched S3 SAT cost screen

Frozen before the scientific run. This is a separate m=2 component screen,
not the frozen `EXP-FROB-5e15ed` 200-target experiment and not a complete
index-calculus solve. It tests whether the relation-supply gain from
tau-Horner survives an ordinary solver that breaks permutation symmetry.

## Frozen cells and targets

Use K17-m2 `(n,ell,q,h)=(17,8,65587,2)` and K19-m2
`(19,9,130873,4)` from the SHA-256-pinned source in the
`tau-horner-yield-20261128` protocol. Build the full rational point base
at `x in V={deg(x)<ell}`, including both point signs. For each cell take
32 independent uniform nonzero subgroup scalars from Python
`random.Random(20261128+n).randrange(1,q)`, with replacement, applied to
the subgroup generator `h*G` where `G` is Sage's full-order curve generator.
Record the scalar list and public target points; do not pass scalars to
the solver. These are the primary random-target panel. Add eight planted
targets by taking the first eight distinct nonzero subgroup sums of
canonical ordinary base-point pairs in ascending `(x1,x2)` order; report
this stratum separately. A target can occur in both strata and is charged
on each independent run.

## Matched solver arms

Use one bit-level binary-field S3 circuit builder and Kissat 4.0.4. Both
arms restrict `x1,x2` to rational base abscissas and solve the same
`S3(a,b,x(R))=0` equation. The ordinary arm sets `a=x1,b=x2` and adds
the exact numeric comparator `x1<=x2`; the Horner arm sets `a=x1^2,b=x2`
and has no comparator. Both use the same Tseitin gate rules, target order,
solver options, host, and per-target timeout of 10 seconds. Enumerate all
`x1,x2` models with blocking clauses on those input bits only, up to 32
models per target. Mark timeouts and caps censored. Lift every model to
rational signed points and retain only point relations summing to the
public target. Verify the full group identity independently of S3. Count
distinct subgroup coefficient rows, including zero rows, using the
canonicalization of the all-subgroup screen.

Charge circuit generation, all solver invocations, failed targets,
model extraction, lifting, row verification, and blocking clauses. Record
wall and CPU, SAT conflicts where exposed, CNF sizes, model counts,
verified row counts, and censored status per target and arm. The primary
component statistic is total charged CPU and wall per distinct verified
row in the random stratum, with planted results separate. Also report
per-target work and the combined aggregate; no reuse discount across
targets. A direct pair-table oracle and cold BSGS on the same public
targets are controls; charge their setup per target for cold comparison.

## Validity and claim limits

For each target, an independent direct pair check must reproduce the full
set of `x`-models in both arms, including cases with zero models. Any
model without a verified group relation, missing model in a complete SAT
run, or unequal ordinary/Horner target identity invalidates that record.
If the component ratio favors Horner, it remains a component result: the
complete relation collection, rank, linear algebra and target extraction
must be measured against native LRF, direct methods and a generic solver
before an end-to-end claim. A SAT conflict difference is not a polynomial
solving-degree result.
