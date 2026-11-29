# Curve25519 multiplicative factor-base screen

## Distinct symmetry candidate

[Petit, Kosters and Messeng](https://people.maths.ox.ac.uk/petit/files/16PKC_primeECDLP.pdf)
construct prime-field index-calculus factor bases from a multiplicative
subgroup of `F_p^*`. Its roots can be described by a composition of
small-degree power maps. This acts on **field coordinates**, not by
translation on Curve25519; it is a different symmetry mechanism from the
order-eight point action in the [previous screen](../curve25519-order8-exponent-20261128/REPORT.md).
The paper's five-summand constant-coverage construction needs a subgroup
of size on the order of `p^(1/5)` whose order factors into small degrees.
It also leaves the polynomial-system solving cost as a separate gate.

## Exact Curve25519 result

For the RFC prime `p=2^255-19`, the checker verified with PARI/GP that

`p-1 = 2^2 * 3 * 65147 * 74058212732561358302231226437062788676166966415465897661863160754340907`,

and both odd factors are prime. Thus the largest divisor of `p-1` all
of whose prime factors are at most 100,000 is exactly `781764` (20 bits).
The floor of `p^(1/5)` is `2251799813685247` (51 bits). Even allowing
every one of these `781764` coordinate roots to produce a distinct
independent Curve25519 column, the number of signed five-sums is at most
`binomial(2*781764+4,5)`. For a uniform prime-subgroup target, their
support gives a hit-probability upper bound below `2^-156`. Actual
curve membership and sum collisions can only reduce that count.

This rules out the **direct smooth multiplicative-subgroup instance**
of that construction at the factor-base scale required by the
five-summand `p^(2/5)` ledger. It does not rule out a large-degree
factor-base equation with a new fast solver, and it does not rule out
the paper's auxiliary-curve variant. That variant takes coordinates
from a smooth subgroup on a separate elliptic curve over the same
field. It requires construction and setup-cost accounting, then a
decomposition solver meeting the ledger's per-target budget. The
paper gives a partial cost analysis and small-field Gröbner
experiments, not that full bound for Curve25519.

## Reproduction

The [protocol](PROTOCOL.md) was frozen before the check. Run
`PYTHONDONTWRITEBYTECODE=1 python3 experiments/curve25519-field-subgroup-20261128/check.py`
with PARI/GP installed. The [script](check.py) writes the
[raw result](field-subgroup.json), including exact factors, the fifth
root, support count, and source hashes. Curve parameters are from
[RFC 7748](https://datatracker.ietf.org/doc/html/rfc7748#section-4.1).

SHA-256: `PROTOCOL.md` `378e66401982b5e940eb4dd13d409f5117dc7bd1decec0bba0bf59792a259126`;
`check.py` `f9d394143f71d5e7373aa442de3157617009af712dbd866f9f5cd61540c9b24d`;
`field-subgroup.json` `4539fa43741c5122a1073bd0b2504d48dc69a22c7f54858d48a55159bcc6391b`.
