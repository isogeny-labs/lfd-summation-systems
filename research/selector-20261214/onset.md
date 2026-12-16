# When does doubling reduce to a scalar?

In the [restricted construction](reduced.md) let t count the non-scalar
anchors among L,2L,…,N/2. Ignore the inactive and constant fibres,
which have separate treatment. Assume at least one nonconstant fibre.
Here L=2^r, N=2^k and 1≤r<k.

## Exact criterion over any field of characteristic different from two

A common scalar c at anchor h exists exactly when every nonconstant
pivot divides X^h−c. If every pivot is a monomial up to scale, the
scalar is zero starting at L. Otherwise a common scalar must be nonzero.
In that case every pivot must be squarefree and have only nonzero
roots, since h is a power of two. Use the union of all their roots in
an algebraic closure. Every ratio of two roots must have order a power
of two. If any condition fails, t=k−r.

Conversely under these conditions let 2^m be the largest order of
a root ratio, allowing m=0. All h-th powers agree exactly when 2^m
divides h. This follows by comparing each root with one fixed root.
Squarefreeness gives polynomial divisibility and Galois invariance
of the common remainder gives a ground-field scalar. Equivalently
the remainders are computed in the separable base splitting field,
and all their scalar values coincide. Thus

    t = max(0, min(k,m) − r).

For instance X^L+1 has scalar −1 already at L. A repeated nonzero
root prevents any shortcut, even if all distinct roots agree.

## Sharp maximum for grid divisors over a finite field

Let Q be an odd prime power. Require every nonconstant specialized
pivot to divide X^N−1 up to scale. Let v₂ be the exponent of two in
a positive integer. Put a=v₂(Q−1) and c=v₂(Q²−1)−1.

**At least one base bit.** Let u be the minimal extension degree
splitting the base, the order of Q modulo 2^l for l the longest
base depth. Then the exact worst case over ground-field inputs is

    max t = min(k−r, c + v₂(u)).

Indeed for odd j, v₂(Q^j−1)=a, and for even j it equals c+v₂(j).
Factor off the odd part by the geometric series, then square
successively. After the first squaring each further squaring adds
one because odd squares are 1 modulo 8. Each pivot root has degree
e≤L over F_(Q^u), so its order divides Q^(ue)−1. It is a power of
two dividing 2^s for s=min(k,r+c+v₂(u)). This proves the upper bound.

For equality choose a base point with one primitive coordinate in
a longest block. Its Frobenius orbit has length u and excludes the
identity point. At it prescribe the monic minimal polynomial over
F_(Q^u) of a primitive root of order 2^s. The degree is at most L,
since 2^s divides Q^(uL)−1. Assign its Frobenius conjugates around
the orbit, and X−1 elsewhere. Interpolation descends to F_Q by
equivariance. The identity forces the common scalar to be 1, and
the primitive root rules this out until exponent 2^s. This proves
sharpness including the case s=k when no earlier anchor works.

**No base bits.** Define s_j=min(k,v₂(Q^(2^j)−1)), including
s₀=min(k,a). With just one pivot the answer instead is

    max t = max(0, s_(r−1) − r, s_r − a − r).

Every root orbit has power-of-two size, since its length divides
the order of the unit group modulo 2^k. If two or more orbits
occur each has size ≤L/2. All their roots then have order dividing
2^s_(r−1). A primitive root of that order together with its orbit
and the separate root 1 attains this bound within the degree limit.
For a single orbit of a root ζ of order 2^v, agreement at h means
ζ^(h(Q−1))=1. Here v≤s_r, attained by a primitive root of order
2^s_r and its orbit. Taking the larger of these possibilities
gives the stated maximum.

For example Q=3, r=1 and k=5 give maxima 1 without a base and 2
with one base bit. One cannot force the scalar to be 1 by adding
a second fibre in the former case. Also the splitting degree
matters. For Q=3 and a longest base depth l≥3 one has v₂(u)=l−2.
The bound can then grow with l even over this fixed ground field.

## Product consequence and checks

With fixed Q and bounded u the number of non-scalar steps is bounded
independently of r and k. The earlier construction with all B base
bits retained therefore gives Θ(H+√(HML)) worst-target products for
each grid-divisor input with positive active density. The same holds
for unbounded u whenever c+v₂(u)=O(√H). General pivots need not
satisfy the grid-divisor hypothesis.

Run `python3 -B check_onset.py`. The checker represents roots by
cyclic labels and applies Frobenius permutations. It checks both
maxima across 2,352 parameter choices and verifies the descended
orbit construction explicitly. Independently it tests 228 actual
monic divisors over F3, F5 and F7 by polynomial division.
