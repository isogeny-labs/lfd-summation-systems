# Curve25519 Edwards dihedral screen — 2026-11-28

**Decision.** The quarter-turn is a genuine rational symmetry of Curve25519,
but the proposed invariant `z=x²y²` is precisely a coordinate on the
four-isogenous quotient, viewed through its sign involution. It yields no new
independent relation column merely by collecting all points of a dihedral
orbit. This is an exact structural result for Curve25519. No native F4 degree,
relation-finding cost, or same-target rho crossover was measured here.

## Exact construction

Let `p=2^255-19`, `A=486662`, and use the Edwards model

`x²+y²=1+d x²y²`, `d=(A-2)/(A+2)=121665/121666` in `F_p`.

This is the Curve25519 model and birational map given by
[Bernstein and Lange](https://cr.yp.to/newelliptic/newelliptic-20070906.pdf):
`x=c u/v`, `y=(u-1)/(u+1)`, where `c²=A+2=486664` and
`v²=u³+A u²+u`. The [RFC 7748 public parameters](https://datatracker.ietf.org/doc/html/rfc7748#section-4.1)
fix the Montgomery base point and prime subgroup order used by the checker.

Adding `T=(1,0)` gives `R(x,y)=(y,-x)`, while group negation is
`N(x,y)=(-x,y)`. They satisfy `R⁴=N²=1` and `NRN=R⁻¹`; this is a
point-action copy of the order-eight dihedral group. It should not be
confused with the **dihedral Coxeter group on summand variables** used by
[Faugère, Gaudry, Huot and Renault](https://citeseerx.ist.psu.edu/document?doi=f9e44d0863407d01137386b10ef130caef6e4c74&repid=rep1&type=pdf).

The invariant has this exact Montgomery expression:

`z=x²y²=(A+2)u(u-1)² / ((u²+A u+1)(u+1)²)`.

The numerator has degree three, the denominator degree four. They are
coprime: the numerator's only roots are `u=0,1`, while the denominator
takes nonzero values `1,4(A+2)` there. Thus `F_p(u)/F_p(z)` has degree
four. Since `u:E→P¹` has degree two, `z:E→P¹` has degree eight. A generic
orbit `{±P+kT : 0≤k<4}` also has eight points, so these are exactly the
generic fibers. Equivalently, `z` factors through the degree-four isogeny
`E→E/<T>` and is a degree-two coordinate on the quotient curve. This is
the isogeny factorization described more generally in
[Faugère, Huot, Joux, Renault and Vitse](https://www.iacr.org/archive/eurocrypt2014/84410158/84410158.pdf).

## Public-point replay and relation labels

The pinned [protocol](PROTOCOL.md) was committed before the checker ran.
The checker used the RFC base point and its first eight nonzero multiples,
verified `[l]B=O`, and enumerated all eight sign/order-four translates of
each. On all 64 sampled rational points, Edwards addition by `T` agreed
with the quarter-turn, independent Montgomery chord addition by `(1,c)`
agreed with that result, and the two expressions for `z` agreed. All eight
orbits were distinct eight-point fibers; none hit an exceptional denominator.
The [raw record](curve25519-dihedral.json) preserves the values and script
hash.

There is a concrete ambiguity if a solver drops the orbit label:
`z(B)=z(B+T)`, while `B+B` and `(B+T)+B=2B+T` are different targets. The
cofactor projection `[8]` sends all four `T`-translates to the same
prime-order point and their negatives to its negative. Each checked
eight-point orbit therefore has only two signed projected points, or **one
independent factor-base column up to sign**. Counting the eight points as
eight independent relations would overstate yield. At identical point
membership, changing from `(x,y)` to `z` leaves the set of valid group-law
decompositions unchanged.

The isogeny kernel has order four, coprime to the prime subgroup order `l`.
Its restriction to that subgroup is injective; it maps the subgroup
isomorphically to the prime-order subgroup on the quotient curve. This
explains why the quotient coordinate alone supplies no new ECDLP reduction.
The local [prior-work position note](https://github.com/isogeny-labs/crypto/blob/d390e84ab2973372534120fc4207fb65e52d4f3f/research/notes/ecdlp-general/RESEARCH_PRIME_FIELD_LEADS_20261031.md)
had already identified the order-four Edwards action as a quotient
repackaging, and its generic-curve cost program reported a four-torsion
saturation wash. Those are prior claims, not measurements on Curve25519;
the exact public-parameter checks here independently establish the
structural part.

## Boundary of the result

This screen closes the proposed *symmetry-only* gain: the order-four action
adds a quotient frame and label recovery, not new prime-subgroup columns.
It does **not** compare different equal-size factor bases, native F4 solving
degrees, failed solver attempts, setup, linear algebra, or matched cold rho.
A distinct factor-base construction on the quotient curve might still have
different yield. Testing that would require a frozen base rule, identical
targets, independent checked rows and total cost; the present symmetry gives
no reason to predict a favorable result.

## Replay and custody

From the repository root run
`python3 experiments/curve25519-dihedral-20261128/check.py`.

- `PROTOCOL.md` SHA-256:
  `597e6e8f6dbc36aba1786c5baadca041b0ec954c3da72e2b217e9123d5f59cb1`.
- `check.py` SHA-256:
  `2a75add025bd99d10b8ba41909dc39a34f90927e6b2be4c6a22b52565a067b40`.
- `curve25519-dihedral.json` SHA-256:
  `05daf3e20b2e96afa45df4b177005a5367216c63d5e22a6f33c70136617955b1`.
