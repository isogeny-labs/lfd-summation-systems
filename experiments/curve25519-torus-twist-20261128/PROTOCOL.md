# Curve25519 torus and twist factor-base screen

Frozen before the checker. Set `p=2^255-19`, `l` from RFC 7748, and
`t=p+1-8*l`. The norm-one torus has order `p+1`; the quadratic twist of
Curve25519 has order `p+1+t`. Trial-divide both orders by every prime at
most 100,000, and use PARI/GP `isprime` on the remaining twist cofactor.
Compute the exact integer floors of `p^(3/20)` and `p^(1/5)` as lower and
upper five-summand factor-base scales under the prior exponent ledger.
Report only subgroup-size and support constraints; no relation solver or
timed algorithm is run by this screen.
