# Exact worst-case width and the shape of optimal masks

Consider a single unit input q of X degree at most L, with

    M=2^B ≥ N=2^k ≥ 8,     2 ≤ L ≤ N/2,
    1 ≤ r < k,              L ≤ 2^(r+1)−2,     T ≥ B+r+1.

Count all distinct reduced monomials allowed across a derivation of 1.
Use [whole coordinate products](width.md), with free linear combinations,
no truncation and a strict source budget. Every input term counts.

**Theorem.** Over characteristic zero the worst-case minimum width is

    M(L+1) + N−L−1.

For generic coefficients every optimal mask consists of the dense
columns 0 through L and precisely one monomial Y^a X^j at each j>L.
The same base label a must be used throughout, and k+wt(a)<T.
Conversely every such choice works. Here a indexes a base monomial,
possibly on several blocks. Generic means outside the zero set of a
nonzero polynomial in the dense coefficients. No genericity of any
particular family of summation polynomials is assumed or established.

The upper bound follows from [balanced.md](balanced.md). To see the
converse for any allowed a, run that recurrence on Y^a W_j. Its low
terms are dense, and every high leading term has weight ≤wt(a)+k<T.
Pivot corrections are multiplied by the corresponding nonzero scalar
on each base fibre. At the wrap these scalars can be divided out after
isolation. The choice a=0 always works.

## A generic independence property

Split the base, and put P=ML. On each base point α write

    q_α(X) = c_α ∏_{t=1}^L (X−A_(α,t))

with independent indeterminates for all the roots and scales. The
base Fourier transform is invertible. These polynomials have no grid
roots and all M(L+1) dense coefficients are nonzero, since the scales
at distinct base points are independent. Map a reduced monomial to
the following vector of **ordinary** evaluations, with no wrap at N.

    E(Y^a X^j) = (α^a A_(α,t)^j)_(α,t).

Any at most P distinct columns are independent. Here is a proof that
also works for composite base orders. Group the n≤P selected columns
by j, of sizes n_j. Let F_j be their base character matrix on the P
slots, each base point repeated L times. Its rank is n_j. On any set
R of slots the rank is at least |R| n_j/P. Indeed translate a row basis
by the transitive action of base translations and permutations of the
repeat index. These preserve row independence, and the average number
of basis rows in R is |R| n_j/P.

There exist disjoint sets of slots giving a row basis for each F_j.
For completeness, in a P-dimensional direct sum with one block of
size n_j per group and a spare block of size P−n, let U_s be the sum
of the lines of the rows F_j[s] in their respective blocks and the
whole spare block. For every nonempty R,

    dim Σ_(s∈R) U_s ≥ |R| n/P + P−n ≥ |R|.

This condition gives independent representatives, one from each U_s.
Induct on the number of spaces. A nonempty proper subset attaining
equality can be solved first, then the rest in the quotient by its
span, where the inequalities follow by adjoining that subset. Otherwise
choose any nonzero vector from the first space and quotient by its
line. Every remaining nonempty subset had at least one dimension to
spare. The single-space case is immediate. Expand the determinant of
these representatives by multilinearity over the blocks. A nonzero
term provides the required disjoint row bases.

On their union take the n by n evaluation minor. The assignment of a
slot to group j specifies the exponent j of its own independent root
variable in the determinant. Its coefficient is, up to sign, the
product of those nonzero character minors. Other assignments give
different monomials. This proves independence.

This property holds generically in the original input coefficients.
Equivalently use the columns of ordinary remainders modulo each q_α
in the bases 1,…,X^(L−1). Evaluation at the distinct roots only changes
the row basis. The remainder entries are rational functions of the
original coefficients over the base splitting field. For each column
set choose one nonzero minor as above and clear denominators. The
product of these finitely many nonzero numerators, denominators, dense
coefficients, leading terms, fibre discriminants and unit resultants is nonzero. Its
nonvanishing suffices and can already be achieved on rational tuples,
by induction using the univariate root bound. One can take the field
norm of this polynomial to descend from the cyclotomic field.

## Why no larger bit can act before the wrap

Write G=N−L−1≥3. A candidate mask of at most the proposed width
contains the dense part plus p≤G extra columns. For a bit h≥2, count
the slots whose shift by h modulo N is also in the mask. Across each
base label the dense part contributes

    max(0,L+1−h) + max(0,L+1−N+h).

For h≥4 this is ≤L−2. Indeed h≤N/2, so a positive second term requires
h=L=N/2 and the total is then 2. Each extra slot adds at most two
directed edges, so there are at most M(L−2)+2p≤P such sources.

For h=2 the baseline is M(L−1). In each parity cycle the dense part
is a nonempty contiguous proper arc. Adding slots increases the edge
count by at most their number, plus one if the cycle becomes full.
Each completion costs at least floor(G/2) extras. At most three cycles
can be completed. Thus p+3≤N−L+2≤M supplies the required bound P.

Until some X-block shift wraps a nonzero term, all rows lie in ker E.
Indeed the input does, and base shifts and unwrapped X steps act by
componentwise scalars. A shift h≥2 would need a source on at most P
columns by the edge count, since distinct terms cannot cancel in a
coordinate shift. Independence forces that source to vanish. Thus the
only way out of ker E is a multiplication by X using a nonzero term
at N−1. Since E(1) is nonzero such a step must occur.

## Rigidity

Before the first wrap, new X labels above L can appear only by
successive increments of one. Each label from L+1 through N−1 is
therefore required. As p≤G, each has exactly one base label. A base
shift cannot alter it inside the mask. Each increment between two
such labels preserves the base monomial, forcing the same a throughout.
The wrap source weighs at least wt(a)+k, giving the stated constraint.
This also proves a lower bound of N−L multiplications by X.

## A finite witness

Run `python3 -B check_optimal.py`. Over F17 with M=N=8, L=4, r=2
and T=6 the test checks the actual independence needed for both high
shifts on each candidate mask using ordinary remainder columns. It
then independently computes restricted closure for every mask of
size at most 43 containing the 40 input terms. Among 2,325 masks
exactly seven succeed, all at width 43 and precisely the predicted
constant base labels 0 through 6. This example verifies the edge
conditions directly. It makes no assumption of genericity over F17.
