# Frozen primitive four-column S5 positive-control screen

Frozen before implementation or solver measurement. The earlier N19
positive target has one order-four torsion factor that vanishes under
prime-subgroup projection. This screen uses a target whose four distinct
factor-base abscissas all project to nonzero prime-subgroup columns.

## Identity and deterministic selection

Use `y²+xy=x³+1` over `F_(2^19)`, modulus `524327`, prime-subgroup order
`r=130873`, cofactor four, and the same abscissa base
`[1,3,5,6,7,8,11,13]`. In increasing four-abscissa combinations excluding
the torsion `x=1`, then lexicographic sign order `(lift_x, -lift_x)` for
each abscissa, select the first sum `R` that is nonidentity in the prime
subgroup and is not an m=1,2,3 signed-base sum up to global sign.
The read-only selection found:

`(3,170824)+(5,503251)+(6,410866)+(8,441746)=(409929,315566)`.

The target is in the prime subgroup, all four columns have nonzero and
distinct `[4]` projections, and there is no shorter signed-base
decomposition. The independent direct query found 24 ordered abscissa
rows, one unordered four-column set. The selection scan is not a yield
sample; it chooses a stringent positive control.

Source SHA-256: frozen direct runner
`3f5a2a8709f9a84fad145f0d9ce56e2c40be0dc0842d21ad698565144454306f`,
O-aware gate builder
`b85441ab0ad9dbc19ec9edd4cd6bbef4e5025154f483ec5a20a63200e455cdd7`,
and independent point predicate
`9841ef5d06dc1ba2e527f04391db4ec3ba26797900d622164a07177ca0bf5924`.

## Checks and measurement

Recompute target selection, group order, lack of shorter decomposition,
four nonzero projected columns, complete direct row set, and formal
cofactor-projected rank before any SAT timing. For the gate circuit,
check the planted point tuple with its exact finite intermediate
witness, and check at least 64 deterministic input assignments against
independent field evaluation. Every SAT model must verify by direct
four-point addition and belong to the frozen direct row set. Continue
with leaf-tuple blocks until UNSAT, a 256-model cap, or a 30-second
cold-query cap. Incomplete enumeration is censored.

Three cold repetitions each of the fresh direct pair-table query and
the compact gate circuit with Kissat 4.0.4 `-s --seed=0`, same host,
same target and base. Charge process startup, source checks, field and
base setup, CNF build/serialization, all solver calls, extraction and
verification. Preserve raw stdout/stderr, source and input hashes,
conflicts, models and statuses. Compare wall and CPU separately.

This is a positive-control correction to the existing cost screen. It
does not alone show lower algebraic solving degree, higher relation
yield, a complete relation matrix, or a same-target ECDLP improvement.
