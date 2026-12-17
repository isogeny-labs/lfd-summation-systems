# Matching bounds for arbitrary targets from 1

In the [coordinate product model](products.md) take q=1. Put L=2^r,
M=2^B, H=k−r+1 and n=HML, where 1≤r<k. A target is any one row on
all base columns times S_L. With strict source budget B+r+1, the
worst over targets of the minimum number of coordinate products is

    Θ(H + √n).

This holds over finite and infinite fields. The upper bound stays in
the mask. The lower bound even permits intermediate rows of arbitrary
support and degree. Coefficient computation and linear combinations
are free. This concerns varying targets. Deriving 1 from 1 costs zero.

## Construction

There are B+r freely selectable bits (base bits and the low r bits of
X), and H choices for the remaining part (no bit or one of the k−r
high X bits). Split the free bits into sets with S and R subset
monomials respectively, so SR=ML and S is any power of two dividing ML.

First produce the H choices from 1. For each bit in the first set,
duplicate all available monomials with that bit appended. This costs
HS−1 products. Group the target coefficients by the R remaining
monomials, forming R linear combinations of those HS rows. Fold the
groups in pairs using A+vB for each remaining bit v, costing R−1
products. Every multiplication appends a previously unused bit, so
each source has weight at most B+r and every product stays in the mask.

If H≤ML choose S the largest power of two at most √(ML/H). Then
HS+R−2 < 3√n. Otherwise S=1 gives cost below 2H.

## A shift bound independent of the mask

Choose a target containing every singleton coordinate, possible in
this mask. In a block of depth d every exponent seen in a script
starting from 1 is a subset sum of the paid shifts in that block
modulo 2^d. This follows inductively since addition cannot introduce
a fresh monomial and multiplication appends a single shift.

Let m_i count shifts by 2^i. For each j<d, realizing 2^j modulo
2^(j+1) requires the sum of all shifts of size at most 2^j to be at
least 2^j. Set b_j=floor(Σ_{i≤j} 2^i m_i / 2^j). Then b_j≥1,
b₀=m₀ and b_j=m_j+floor(b_(j−1)/2) for j>0. Hence

    Σ_i m_i = b_(d−1) + Σ_{j<d−1} ceil(b_j/2) ≥ d.

Summing over nonempty blocks gives at least B+k products. The
argument allows carries, repeated shifts, cancellation and grid wrap.

## Counting the outputs

Let t be the worst minimum and D=B+k. Over an infinite field the
[projective parameter count](products.md) gives t(t+1)/2 ≥ n−1.
Over a field of size Q, pad shorter scripts to t with zero products.
There are at most D^t coordinate lists. At step i there are at most
Q^i possible linear combinations of the input and prior products,
then at most Q^(t+1) choices for the final combination. Covering Q^n
targets requires

    n ≤ (t+1)(t+2)/2 + t log_Q D ≤ 4t²,

using t≥D≥2. The dimension and shift bounds together give the claim.
They need not be witnessed by the same target.

## A fixed-target consequence

For the generic characteristic-zero unit q in [products.md](products.md),
a script deriving 1 requires at least B+k products as well. Divide
every row by q and allow unlimited support. Every singleton coefficient
of the output q⁻¹ is generically nonzero. For a base bit v specialize
q to 1−zv, whose inverse has coefficient z/(1−z^ord(v)) at v.
For X bits take q=1−zX, whose inverse has coefficient
z^(2^j)/(1−z^(2^k)) at X^(2^j). These specializations show that the
finitely many rational functions are simultaneously nonzero on a
nonempty open set. Apply the shift bound. A matching general upper
bound for this fixed-target problem remains open here.

Run `python3 -B check_targets.py`. It replays all splits for five
examples over F17 including k=32, and enumerates all shift multisets
of size at most d for each d=1,…,8. The checks cover 22 scripts,
1,480 products and 17,576 multisets.
