# Curve25519 norm-one torus and twist subgroup screen

## Construction and exact result

The norm-one torus `T_2={z in F_(p^2)^*: z^(p+1)=1}` is a field-level
symmetry source of order `p+1`; its trace coordinate `z+z^-1` lies in
`F_p`. A smooth subgroup or coset can define a structured coordinate
factor base for Curve25519. Separately, the quadratic twist of
Curve25519 is a candidate auxiliary curve for the
[Petit–Kosters–Messeng](https://people.maths.ox.ac.uk/petit/files/16PKC_primeECDLP.pdf)
isogeny-fiber construction. These are distinct from the target curve's
small torsion action.

For the [RFC 7748](https://datatracker.ietf.org/doc/html/rfc7748#section-4.1)
prime and curve order, the checker trial-divided every prime up to
100,000 and found:

| Structure | Order | Largest divisor with prime factors <=100,000 |
|:--|:--|--:|
| Norm-one torus | `p+1` | `2*5^2*79 = 3950` |
| Curve25519 quadratic twist | `p+1+t`, where `t=p+1-8*l` | `4` |

PARI/GP `isprime` also verifies that the remaining twist cofactor is
prime. The torus's remaining cofactor was only trial-divided to the
stated bound; no complete factorization is claimed for it.

Under the [five-summand exponent ledger](../curve25519-order8-exponent-20261128/REPORT.md),
the smallest viable factor-base size with constant-time target tests is
about `p^(3/20)`, whose exact integer floor is `326886762694`.
At the constant-coverage endpoint, `floor(p^(1/5))` is
`2251799813685247`. Both smooth parts above are far below the lower
scale. Even assigning every torus element an independent Curve25519
column, its signed five-sum support gives a uniform-target hit
probability below `2^-194`. The trace map and target-curve lifting
usually reduce the actual number of columns further.

Thus a **chain restricted to subgroup factors with prime divisors at
most 100,000** does not meet the five-summand relation-volume gate on
Curve25519. This is a bounded smoothness screen. It does not rule out
using the larger torus factors with a low-degree arithmetic circuit:
the [large torus-coset follow-up](../curve25519-torus-coset-20261128/REPORT.md)
constructs such a candidate. Its circuit has many variables, and no
qualifying five-summand solver-cost bound follows from its low equation
degree. Larger-degree maps, a different auxiliary curve over `F_p`,
and a different decomposition algorithm remain open. None of those
alternatives has a verified `O(p^(2/5))` total cost here. The earlier
[prime-field auxiliary-fiber panel](https://github.com/isogeny-labs/crypto/blob/main/research/pplus1_aux_twist_relations_20261125/REPORT.md)
tested matched two-column bases at `p=127`; its result does not supply
a Curve25519 solver-cost estimate.

## Reproduction

The [protocol](PROTOCOL.md) was frozen before the run. The
[checker](check.py) writes [raw JSON](torus-twist.json) with the exact
counts and source hashes. Replay with
`PYTHONDONTWRITEBYTECODE=1 python3 experiments/curve25519-torus-twist-20261128/check.py`
on a host with PARI/GP.

SHA-256: `PROTOCOL.md` `46ccec3133f2ed4cd10f3de3072fdd4dafce278f74ad8f1276ff9d2c9ea893ba`;
`check.py` `90edd275e3f8fc34a4daac8181059aa1a776bf3c3718fb2a040628e44b85e2c9`;
`torus-twist.json` `c62396f91ea862992deabc630aacf7a9a9d24ae81b7c2f91d16d20d127bcbd9b`.
