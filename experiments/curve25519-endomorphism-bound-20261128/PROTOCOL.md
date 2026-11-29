# Curve25519 endomorphism degree gate

Frozen before the checker. Use RFC 7748 `p` and subgroup order `l`; set
`t=p+1-8*l`, `Delta=t*t-4*p`, and `n=-Delta/16`. Verify `n` is the product
of the three listed prime factors using PARI/GP `isprime`, and `n mod 4 = 1`.
Deduce the fundamental discriminant of `Q(sqrt(-n))` and the norm lower
bound for every non-integer element of its maximal order. This bounds
degrees of non-scalar endomorphisms on the ordinary Curve25519 curve.
State explicitly that algebraic degree is not an evaluation-time bound.
