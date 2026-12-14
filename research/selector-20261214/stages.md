# Exact shift count for the late doubling stages

Use [column propagation](columns.md) from the first anchor h₀ where
h₀≥L and χ^h₀=1. Assume h₀<N and at least one nonconstant site.
Work in A=K[Z]/p with ordinary representatives of degree below d.
Write T_h for the residue of Z^h. Extend the column notation by linearity.

    V_h(v) = λ (X^h v(Z) − representative(T_h v)),    Z=χX.

The first v on the right is evaluated using its ordinary representative.
At h=N use X^N=1. These rows vanish off the nonconstant sites.

[The threshold scan](scan.md) finds the exact minimum and least
minimizing divisor directly from p, without a factorization.

## The precise model

Start with every V_h₀(v) available. At h<N the state is a subspace of
rows V_h(v) and must include V_h(1). The only paid operation in that
stage shifts an **incoming** row by X^h. Free combinations of incoming
rows and their paid shifts must produce the next state consisting
of V_(2h) rows. At the last step only V_N(1) is required. Saved
target rows cannot feed later stages. Initialization, the separate
constant fibres and final target assembly are outside this count.

For a monic divisor f of p let ρ_h(f) be the dimension of the span
of the powers of Z^h modulo f, zero for f=1. The first j powers
starting from 1 have rank min(j,ρ_h(f)) by the minimal polynomial.
Let g range over products of distinct irreducible factors occurring
**once** in p and dividing Z^N−1, including the empty product 1.

**The exact minimum in this model** is the minimum over g of

    [p/g ≠ 1] + Σ_{h₀<h<N} (min(m,ρ_h(g)) + min(2m,ρ_h(p/g))),
    m = N/(2h),    h running over the doubling anchors.

For a unit pivot, gcd(p,Z^N−1)=1, only g=1 is allowed. Even in
this case retaining all d columns throughout can be wasteful.
For example the final shift needs only one source.

## Proof

Linearity and ordinary remainders give the transition

    V_(2h)(v) = X^h V_h(v) + V_h(T_h v).

All sources remain eligible because they are linear combinations of
the columns from the scaled construction. Conversely, write the
right side with possibly different labels a in the shifted row and
b in the unshifted row. When 2h<N, comparing X exponents in
2h+[0,d) forces a=v and comparing h+[0,d) forces b=T_h v.
Indeed these windows and [0,d) are disjoint. At one nonconstant
site λ and χ are nonzero, so equality determines each low label.
Consequently producing a next label space of dimension j requires
at least j shifts. Shifting a basis suffices if both required
label spaces are present.

At wrap the middle window still forces b=T_h a, but now the low
window for the target 1 requires only

    (1−T_N)(a−1)=0 in A.

Choose a representative u for this shifted label. A nonzero output
requires one shift. For zero output choose u=0 at no cost. Going
backwards, the smallest sufficient incoming space at h has labels

    span{T_h^j : 0≤j<m} + u span{T_h^j : 0≤j<2m}.

At h=N/2 these labels are 1,u,T_h u. At earlier anchors take
the next space, its product by T_h and the required label 1.
Even and odd powers give exactly the displayed spans. The initial
space is already available and costs no incoming shifts.

The wrap equation makes u congruent to 1 modulo p/gcd(p,Z^N−1).
Since Z^N−1 is squarefree, g=gcd(p,u) can contain only the allowed
factors. The second span has dimension min(2m,ρ_h(p/g)) because
multiplication by u has kernel the multiples of p/g. Reduction
modulo g kills that span and the first span maps onto a space of
dimension min(m,ρ_h(g)), giving the stated lower bound.

For every allowed g choose u by the Chinese remainder theorem, zero
modulo g and one modulo p/g. The factors are coprime. This meets the
wrap condition, with u=0 if g=p. For every first-span vector v,
the component uv is already in the second span. The remaining
(1−u)v contributes exactly its rank modulo g. This attains the
two ranks simultaneously at every anchor. Optimizing one common
divisor across the stages proves the formula.

## Replays and a strict example

Run `python3 -B check_columns.py` and `python3 -B check_stages.py`.
The first compares complete certificates using all columns and the
ordinary u=1 schedule. Across 131 scripts the column shifts fall
from 3,148 to 1,554. Total paid products fall from 15,154 to 13,560
with unchanged initialization and final assembly. These are schedule
comparisons, with no claim of optimality for unrestricted derivations.

The second checker enumerates 4,015 admissible terminal representatives
over 275 monic pivots in F3 and F5 and checks the minimum within
each of 545 divisor classes. For an F17 example take N=64, L=h₀=8,
one base bit, χ=1 and

    p = Z (Z−1)(Z²−3)(Z⁴−3).

The last three factors divide Z^64−1. At h=16 the four distinct
power values are 0,1,−1,13. At h=32 they are 0,1,−1.
Full columns cost 24 shifts. The lift 1 costs 4+2+1=7. Dropping
all three grid factors leaves the factor Z and costs 3+2+1=6.
For minimality, observe that at h=16 the first span alone has dimension two,
and dimension two overall would force u and its first three
translates to lie there. A nonzero u in that span is linear in
T_16 and cannot vanish on more than one of the four values, so its
translates already have rank at least three. At h=32 a single
dimension would require a nonzero constant u and constant T_32,
which is impossible. The terminal row is nonzero.

[Directed cut optimization](cut.md) computes the minimum and a
witness from the optional factors in polynomial time.
