# Matched five-sum support on a 14-bit Montgomery reduction

The [frozen protocol](PROTOCOL.md) compares a norm-one torus-coset
factor base with 16 random same-size bases on the Montgomery reduction
of the Curve25519 equation modulo `p=11549`. The checker independently
counts `11404=4*2851` curve points and projects all base points to the
prime-order subgroup of order `2851`. The selected torus coset has 15
distinct traces; eight lift and give eight distinct signed subgroup
columns after cofactor projection.

Every arm uses exactly the same 16 queries `aP+bQ` for `Q=[37]P`.
The [checker](check.py) enumerates every unordered five-term multiset
of signed columns, using a full subgroup logarithm table only to
index and verify the exact output support. Thus the results below
measure **existence of decompositions**, not the cost of finding them.

| Columns | Torus support / 2851 | Random control support min / median / max | Torus represented queries / 16 | Random control represented queries min / median / max |
|:--|--:|:--|--:|:--|
| 5 | 1113 | 766 / 975.5 / 1148 | 9 | 2 / 5 / 9 |
| 8 | 2795 | 2232 / 2783 / 2849 | 16 | 12 / 16 / 16 |

The five-column selected coset did better than the control median in
this instance. The coset parameters were selected during exploration,
so the 16 controls do not establish a general statistical advantage.
At eight columns, support nearly saturates the subgroup and query
incidence has little power to distinguish bases. The full [raw JSON](yield.json)
retains every base, query, support count, and zero-hit query.

This finite-field reduction tests a necessary relation-yield property.
It is not a Curve25519-scale result and does not measure a Gröbner
solving degree, five-summand target-test cost, independent row rank,
or total IC runtime. In particular, the offline logarithm table is a
verification device, not part of a proposed decomposition algorithm.

Replay: `PYTHONDONTWRITEBYTECODE=1 python3 experiments/curve25519-torus-yield-20261128/check.py`.

SHA-256: `PROTOCOL.md` `6d5ca00b647a431116eee446d42d5a1eb5d4c703f564c3d806d796846f9dcd4e`;
`check.py` `b3b54929e433c6ebfe1526f2e98835f41e7678d824a6c1bedcd5249855f743e3`;
`yield.json` `df6b3e65ddf776f7044e6b7cc3840b59a00a6a4a636b316db71238180a6cd4ed`.
