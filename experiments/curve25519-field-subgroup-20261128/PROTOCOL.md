# Curve25519 field-subgroup factor-base screen

Frozen before the exact check. Use RFC 7748's `p=2^255-19` and prime subgroup
order `l`. Verify the proposed factorization of `p-1`, primality of the two odd
factors with PARI/GP `isprime`, and the largest divisor whose prime factors
are at most 100,000. Compute the integer fifth-root threshold and a generous
upper bound on the number of five-summand outputs from that divisor. Report
the bound as a support count, not as a measured success probability. Interpret
it against the multiplicative-subgroup construction in Petit et al., PKC 2016.
Keep the auxiliary-curve variant separate; no auxiliary curve is constructed
or timed in this screen.
