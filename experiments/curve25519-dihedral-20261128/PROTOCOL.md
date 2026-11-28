# Curve25519 Edwards quarter-turn: algebraic screen

Frozen before running the checker, 2026-11-28. This is a mathematical
compatibility screen for the public Curve25519 curve, not a timed solver or
relation-collection benchmark.

Use RFC 7748's prime `p=2^255-19`, Montgomery coefficient `A=486662`,
base point with `u=9` and its specified `v`, and prime subgroup order `l`.
Use the Bernstein--Lange Edwards frame
`x²+y²=1+d x²y²`, `d=(A-2)/(A+2)`, with `c²=A+2`,
`x=c u/v`, and `y=(u-1)/(u+1)`. Choose a deterministic square root `c`.

Check the following identities on the public base point, its first eight
nonzero multiples, and their eight sign/order-four translates:

1. Edwards addition by `T=(1,0)` equals `R(x,y)=(y,-x)`;
   `R⁴=1`, `R²(x,y)=(-x,-y)`, and `N(x,y)=(-x,y)` satisfies
   `NRN=R⁻¹`.
2. `z=x²y²` is constant on each eight-point `D4` orbit and equals
   `(A+2)u(u-1)²/((u²+A u+1)(u+1)²)` where the Montgomery expression
   is defined. Record all excluded exceptional denominators.
3. The generic rational function in `u` has degree four and is coprime
   with its denominator; together with the degree-two Montgomery
   `u` map this gives degree eight. Compare that with the orbit size,
   and identify the quotient through `E/<T>`.
4. Check the point-relation ambiguity explicitly: `z(B)=z(B+T)` but
   `B+B` differs from `(B+T)+B` by `T`. The torsion label is required
   to recover a valid relation from an invariant-coordinate candidate.

Save the exact public parameters, identities, boundary exclusions and
source citations in a JSON record and a report. The screen is falsified by
any failed group-law, field, orbit or relation identity. If all pass, it
establishes the quotient interpretation and rules out a *new symmetry-only*
relation-yield mechanism at identical factor-base membership. It does not
establish a native F4 solving-degree change, a favorable total cost, or a
Curve25519 ECDLP speedup. Any different-membership factor base or solver
presentation would require its own frozen matched benchmark.
