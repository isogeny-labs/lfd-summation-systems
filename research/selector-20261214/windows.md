# Products for general inputs, including zero fibres

Use the [single-certificate cost model](products.md). A coordinate
product costs one, with free linear combinations. Computing coefficients
and storing rows are excluded. Work over a field of characteristic
different from two. Let

    N=2^k,  L=2^r,  1≤r<k,  M=2^B,  H=k−r+1,  D=ML.

The allowed X exponents are [0,L) and h+[0,L) for h=L,2L,…,N/2.
All base monomials are allowed. The source budget is strict at B+r+1.

**Claim.** From one reduced q of X degree at most L, any specified
row f in (q) on these columns can be derived in O(H√D) products.
There is no requirement that q be nonzero on every base fibre. This
removes the additive O(HL) cost of generating windows one column at
a time in [the earlier construction](products.md).

If at least a fixed positive fraction of the M fibres are active,
the worst target for this same q requires Ω(H+√(HD)) products. Hence
the order is sharp for bounded H with arbitrary relative sizes of M
and L, including nonconstant inputs generating proper ideals.

[Restricted multipliers](reduced.md) give matching bounds with unbounded H
for several families, including full-degree inputs.

## Multiplication by a low polynomial

A source v may have X exponents below L and at one additional power
h in {L,2L,…,N/2}. For m such rows with possibly different anchors
one can form a sum of m products A_i v_i with arbitrary deg_X A_i<L
in

    C(m,S) = m(S−1) + D/S−1

coordinate steps. Choose any power of two S<D. Take log₂ S bits from
the B base and r low X bits, leaving the bit for X itself until last.
Generate all S translates of each source on the chosen bits. Form
D/S arbitrary linear combinations, one for each remaining subset.
Successively pair them as C+vD' across each remaining bit v, ending
with X, as in [the target construction](targets.md).

In every source before a multiplication the appended X exponent j
is at most L−2, since the last bit is absent. Low terms then have
exponent at most 2L−3 and weight at most r. The term h+j also has
weight at most r. This remains true for dense base coefficients.
The final product may reach h+L−1 of weight r+1. All products fit
the mask. Reserving a base bit instead can fail. For example with
B=1, L=2, h=2 the row YX² can be multiplied by X, but YX³ then
has weight three and cannot be multiplied by Y at budget three.

## Fold a complete window in one batch

Split the base. Let E be the indicator of points α where q_α is
nonzero. Let R_h be the ordinary remainder of X^h modulo q_α there,
and zero elsewhere. Define W_h=ρ(E X^h−R_h), with cyclic reduction
ρ only after ordinary division. Never divide on an inactive fibre.

At initialization on nonconstant fibres the quotient of X^L−R_L
by q_α has degree below L. On constant nonzero fibres use X^L/q_α.
Thus W_L=Aq+X^L(Cq) with A low and C base-only, both zero on inactive
fibres. The row Cq is constant in X, so the shift is legal.

For each anchor h use

    W_(2h) = X^h W_h + R_h W_h + J_h q,
    J_h = (R_h²−R_(2h))/q.

Set J_h to zero on inactive fibres. The numerator is divisible by q
on each active fibre by ordinary remainder arithmetic. For a pivot
of degree d>0, J_h has degree at most d−2, counting zero as degree
minus infinity. On constant fibres it is zero. The X^h step uses
a source of weight ≤B+r and the identity includes the wrap at N.
The other two products use the low multiplication construction.

Write f=F₀+Σ_h F_h X^h in the disjoint windows with low F's. Every
coefficient vanishes on inactive fibres by uniqueness of the reduced
representative. Thus

    f = Σ_h F_h W_h + G,       G=F₀+Σ_h F_h R_h.

On each nonconstant fibre, U=W_N=1−R_N. Solve VU ≡ G modulo q,
using the unique V reduced modulo q/gcd(q,U). The gcd equals
gcd(q,X^N−1) up to normalization and divides G by ideal membership.
Set J=(G−VU)/q. Since deg G≤L+d−2 and deg(VU)≤2d−2, J is low.
On constants take V=0 and J=F₀/q. On inactive fibres take both zero.
One final batch on the H−1 saved rows, U and q now gives f.

The total for a common S is

    2H C(1,S) + H + C(H+1,S).

Take S the largest power of two ≤√D. The bound follows. The
interpolated coefficients descend to the ground field since all
choices commute with Galois conjugation on the base splitting field.

## Lower bounds for each fixed input

At each active fibre the ordinary remainder map modulo
gcd(q_α,X^N−1) is onto from the mask because it contains all powers
below L. Its kernel is exactly the ideal slice. Inactive fibres
contribute zero dimensions. Thus with A active fibres the target
dimension n satisfies A(H−1)L ≤ n ≤ AHL, also over the ground field
by scalar extension. For A≥cM this is Θ(HD), with constants depending
on c>0. The projective count in [targets.md](targets.md) applies to
any fixed source and gives Ω(√n) over infinite fields. Over a field
of size Q, the same script count yields

    n ≤ (t+1)(t+2)/2 + t log_Q(B+k)

for worst cost t. Since B+k=B+r+H−1≤D+H and log₂(D+H)=O(√n),
this also forces t=Ω(√n).

For any active input choose the sum of all W_h before the wrap.
This is in (q), with each anchor coefficient E nonzero. Each X label
must be an initial label ≤L plus a subset sum of paid shifts modulo
N. Give the script the r+1 virtual shifts 1,2,…,2^r (powers of two)
for free to simulate every possible starting label. The resulting
list can represent every singleton bit, so the shift argument of
[targets.md](targets.md) forces at least k−r−1=H−2 paid X steps.
For bounded H the dimension estimate suffices. Neither lower bound
needs the intermediate mask restriction. Without active density the
dimension argument weakens, and q=0 has only the zero target.

## Replay

Run `python3 -B check_windows.py`. The F17 checker solves terminal
congruences by elimination, separately interpolates the free scalar
data, and reconstructs the target from q with every raw product
checked. Its 120 scripts cover every permitted split on six parameter
triples, including depth 32 and mixed inactive, constant and
nonconstant fibres. They charge 18,390 coordinate products.
