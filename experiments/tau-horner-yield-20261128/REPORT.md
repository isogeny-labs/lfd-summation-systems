# Exact subgroup-target relation supply on four Koblitz bases

## Scope and replay

This is the separate exhaustive screen frozen in [PROTOCOL.md](PROTOCOL.md).
It uses the four curves and polynomial-basis factor bases of the frozen
`EXP-FROB-5e15ed` specification, but pools over **every** target in the
order-`q` subgroup. It is not a replay of that specification's 200 sampled
targets and does not execute its W4, ordinary-curve, or budget stages.

Run `sage -python experiments/tau-horner-yield-20261128/count.py --check`
from the repository root. Sage 10.10.rc0 was used for the committed
[results.json](results.json). The output stores the exact source SHA-256.
The script recomputes the curve and subgroup orders, verifies a full-order
generator and every base-point log, recovers the Frobenius multiplier,
checks its action on every base point, and checks each tuple's subgroup
membership by both integer group coordinate and quotient class. Each
coefficient vector is checked to identify a unique subgroup target. A
separate unordered-multiset pass reproduces the plain row set.

| Field, arity, base dimension | Signed base points | Ordered tuples landing in subgroup, each arm | Plain distinct rows | Horner distinct rows | Ratio |
| --- | ---: | ---: | ---: | ---: | ---: |
| `2^17`, 2, 8 | 241 | 29,221 | 14,611 | 29,221 | 1.999932 |
| `2^17`, 3, 6 | 63 | 126,122 | 21,052 | 126,084 | 5.989170 |
| `2^19`, 2, 9 | 527 | 70,623 | 35,169 | 70,621 | 2.008047 |
| `2^19`, 3, 6 | 65 | 66,714 | 11,365 | 66,461 | 5.847866 |

Counts include repeated summands and the zero row. The JSON also records
nonzero row counts; removing the zero row changes at most one row per arm.
The Horner row deficit relative to its ordered subgroup tuples is 0, 38,
2, and 253, respectively. Thus the ordered-to-distinct map is nearly
injective on these four bases, while the plain arm folds many tuple
permutations into the same coefficient row. This exact all-subgroup result
supports the relation-supply mechanism on these cells. It does not prove
the frozen 200-target prediction, which uses a different target selection.

## Cost boundary

The extra rows are obtained by using the ordered Horner formulation; an
ordinary formulation with exact symmetry breaking also avoids searching
all permutations of one row. The relevant unresolved statistic is solver
work **per verified independent row** for Horner versus ordinary with
symmetry breaking on identical targets and bases. Charge both CNF or
polynomial construction and failed searches. A full target solve must
also charge factor-base logs, rank, linear algebra, and answer verification,
and compare with native LRF, direct methods, and generic square-root
solvers. The present relation-count ratio alone gives no end-to-end
speedup or lower solving-degree claim.

### Exact complete-scan probe gate

A complete ordinary scan can inspect each unordered multiset of `m` signed
base points once: `C(B+m-1,m)` candidates. A complete Horner scan inspects
all `B^m` ordered tuples. Divide each exact candidate count by its exact
distinct subgroup row count above. The resulting Horner-to-ordinary ratio
of **candidate inspections per distinct row** is:

| Field, arity | Ordinary canonical probes | Horner ordered probes | Horner / ordinary probes per distinct row |
| --- | ---: | ---: | ---: |
| `2^17`, 2 | 29,161 | 58,081 | 0.995902 |
| `2^17`, 3 | 43,680 | 250,047 | 0.955812 |
| `2^19`, 2 | 139,128 | 277,729 | 0.994106 |
| `2^19`, 3 | 47,905 | 274,625 | 0.980306 |

The exact rational ratios and input-results hash are in
[scan_cost.json](scan_cost.json). Recompute them with
`python3 experiments/tau-horner-yield-20261128/scan_cost.py --check`.
This is a *derived probe-count gate*, not measured elapsed time or a
universal lower bound. It shows that the near-`m!` increase in distinct
Horner rows is nearly canceled by the near-`m!` increase in tuples to
inspect when ordinary summation breaks permutation symmetry exactly.
Horner must still price its transformed-point setup, verification and
solver work. A solver that skips most candidates or has different
constraint propagation could change this comparison; that is the
remaining matched experiment.
