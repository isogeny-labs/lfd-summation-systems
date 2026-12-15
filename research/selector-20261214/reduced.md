# Matching bounds with unboundedly many windows

Use the definitions and assumptions of [windows.md](windows.md).
In particular there are H=k−r+1 windows of D=ML columns each.
We count coordinate products for a specified target, with linear
combinations and the computation of scalar coefficients free.

## Statement

Normalize each nonconstant specialization of q to be monic.
Let d≥1 be the largest such degree. In each base block retain a
suffix of its bits, meaning the **highest** bits, with b bits in
total. Require that nonconstant specializations with the same
retained coordinates have the same monic polynomial. The leading
scalars, inactive fibres and constant fibres may vary arbitrarily.
Keeping all B bits always works.

Among h=L,2L,…,N/2 let t count the anchors at which the ordinary
remainders of X^h on the nonconstant fibres are **not** all the
same scalar. Once a common scalar occurs, subsequent remainders
are its successive squares, so the counted anchors form a prefix.

**Theorem.** Every allowed target in (q) can be derived in

    O(H + √(HD) + t √(2^b d))

products. Whenever the active fraction is bounded below by a
positive constant and

    t² 2^b d = O(H² + HD),

the worst cost over targets for this fixed q is Θ(H+√(HD)), by
[the fixed-input lower bound](windows.md). The equality of orders
is uniform in H. In particular the following families qualify.

* For completely unrestricted base dependence, d=O(L/H) suffices.
* For full degree d=L, dropping enough bits that 2^(B−b)≥H
  suffices, regardless of the sequence of remainders.
* If all nonconstant specializations divide X^L−c for a single c,
  then t=0. For instance q=A(Y)(X^L−1) permits arbitrary depth,
  full degree, proper ideals and inactive fibres. Choose A=1+Y_top
  for exactly half the base active, with Y_top a coordinate of order
  two. More generally t=O(√H) suffices even with b=B and d=L.

These are sufficient conditions. The upper bound need not be tight
when they fail. If there are no nonconstant specializations, a
base multiple of q gives the active indicator, then one shift per
anchor and a single combined batch suffice for O(H+√(HD)).

[Scalar onset](onset.md) classifies the scalar shortcut and determines
its sharp worst-case delay for finite-field grid divisors.

## Proof

For n bits write C_n(m) for the minimum of

    m(S−1)+2^n/S−1

over powers of two 1≤S<2^n. As in the low multiplication lemma of
[windows.md](windows.md), reserve X for the last fold. With n≥1
this gives C_n(m)=O(m+√(m 2^n)). Use S=1 for m≥2^n and otherwise
round √(2^n/m) down to a power of two.

Let E₀ indicate the nonzero constant fibres, and let P agree with
the monic specialization on the nonconstant fibres and vanish
elsewhere. Obtain E₀ and P by two base multiples of q. Use the
initial low quotient from the general proof for a third multiple,
giving W_L on nonconstant fibres only and zero elsewhere. Charge
three C_(B+r)(1) batches.

Maintain this restricted row W_h during doubling. Save
W_h+X^h E₀ for the target batch. At the wrap save W_N+E₀.
Thus the saved rows agree with those of the general proof everywhere.
Each doubling uses one shift for X^h E₀ and one for X^h W_h.

If the common scalar is c_h, the correction is simply c_h W_h
because the quotient correction vanishes. Otherwise, on each
nonconstant fibre use

    R_h W_h + ((R_h²−R_(2h))/P) P,

where R_h is the ordinary remainder. Both multipliers depend only
on the retained base point there, since division uses the monic
polynomial. Extend them by zero on retained points with no such
fibre. These extensions work because W_h and P vanish everywhere
else. A highest-bit suffix is itself a chain of the retained depth,
so interpolation uses just its bit monomials. Merely selecting the
same number of arbitrary low bits does not give this property.

Put ℓ=max(1,ceil(log₂ d)). Both multipliers have X degree below 2^ℓ.
Use the b retained base bits and the ℓ low X bits, ending with X.
The same source proof holds since ℓ≤r. This costs C_(b+ℓ)(2) and
2^(b+ℓ)≤2·2^b d. The interpolation and zero extensions commute with
Galois conjugation, including on a nonsplit base.

Finish with one combined batch on the H−1 saved anchors, the wrap
and q, exactly as in [windows.md](windows.md). The resulting count is

    3 C_(B+r)(1) + 2(H−1) + t C_(b+ℓ)(2) + C_(B+r)(H+1).

## Exact checks and a boundary case

Run `python3 -B check_reduced.py` here. The 18 scripts charge 2,353
products, including 84 doubling steps with restricted multipliers
and 165 with scalar corrections. The following counts compare two
specific schedules on identical inputs and targets at B=2, k=64,
r=2, using cut 2 in [the reference](check_windows.py).

| Remainders | Non-scalar steps | Reference products | New products |
|---|---:|---:|---:|
| Common scalar from the start | 0 | 1,014 | 157 |
| Common scalar after one step | 1 | 1,014 | 166 |
| No common scalar | 62 | 1,014 | 715 |

The counts include batching changes. They are neither optimality
claims about these instances nor elapsed times.
For example, combining the two unrestricted doubling corrections
into one batch and choosing an independent terminal split gives
13 + 62·(1+9) + 15 = 648 products by the formula. That alternative
is cheaper than 715 when the scalar shortcut never applies.

The negative fixture has normalized pivots X²+X+1 and X²−X+1
on different base points over F17. At h=4 the first remainder is
X and the second is −X. Dropping the distinguishing bit would
force incompatible coefficients. The checker rejects this choice.
