# Sharp uniform onset over an odd finite field

Fix Q an odd prime power, d≥1 and s≥w=ceil(log₂ d). Let W be the
maximum [exact onset](exact_depth.md) over **all** monic pivots of
degree d over F_Q. Thus W is the first depth from which each pivot
has its own affine price and constant least divisor. This assertion
does not impose a common slope or a common divisor.
For separate maxima in the two grid classes see [the refinement](classes.md).

For d=1, W=max(s+1,v₂(Q−1)). For d≥2 put

    e=floor(log₂ d),   n=2^e,   c=v₂(Q²−1)−1,   J=c+e,
    δ = [2d>3n and (n≥8 or Q+1 is not a power of two)].

Then the sharp value is

    W = max(s+w, J+[d>n], J+w−2+δ).

For instance Q=7 and Q=23 both give J=5 at d=7. With s=3 their
maxima are respectively 6 and 7. The value of J alone cannot decide W.

## Upper bound

Call the exponent of two in a nonzero root's multiplicative order
its depth. The [valuation argument](depth.md) bounds it by J. For
t≥1 a primitive root of order 2^(c+t) has degree exactly 2^t over
F_Q. Indeed the least extension degree m with 2^(c+t) dividing
Q^m−1 is 2^t. An element's odd and dyadic components are powers of
the element, so its degree is the lcm of their degrees.

A pivot eventually dividing a grid has onset at most max(s+1,J+1).
When d=n, a root of depth J consumes all n dimensions in its
Frobenius orbit. All roots then have that same depth, with one sign
at J−1, so the extra delay at J is impossible. Without such a root
the first complete grid has index at most J−1. This proves the
required bound in this case.

For any remaining pivot, the permanent term in the exact onset is
at most s+w. Transient indices i≤J−2 contribute at most J+w−2.
Consider i=J−1 only if r_(J−1)>r_J and i>s. Zero has stabilized.
A merger at J needs a depth-J root, since all other nonzero images
at J−1 have odd order and squaring is injective on those elements.
There is room for exactly one depth-J orbit of size n, necessarily
simple since d<2n. Its odd component has degree b dividing n. At
J−1 its images are the negatives of b distinct odd-order elements.
These do not merge among themselves at J. A merger therefore needs
a second orbit with the same odd components, of size at least b.
Consequently

    d>n,    b≤d−n,    b≤n/2,    r_(J−1)≤d−n+b.

Here w=e+1. An extra delay needs r_(J−1)>n, hence 2d>3n.
For n=2 this is impossible. For n=4 it needs b=2, impossible if
Q+1 is a power of two since then every odd-order element of F_(Q²)
lies in F_Q. This proves the δ restriction.

## Attainment

The pivot (Z−1)^d attains s+w for d≥2. For d=1 a nongrid pivot gives
s+1, and a primitive dyadic element of F_Q realizes the other term.

Suppose the grid term wins strictly over s+w and is maximal. Take
the orbit of a primitive element of order 2^J. For each set bit t≥1
of d−n add an orbit of order 2^(c+t), and for bit zero add 1 when
needed. These orbits are disjoint and have exactly the requested
sizes. The first complete grid is J. For d>n both signs occur at
J−1 and J≥s+2, so the onset is J+1. For d=n it is J.

It remains to attain a strictly winning third term. Then n≥8 or
n=4 with δ=1. Choose γ of order the odd part of Q^(n/4)+1. Its
degree is n/2. For n≥8 the odd part exceeds one since Q^(n/4)
is 1 modulo 8, and for n=4 this follows from δ. Modulo that odd
part Q^(n/4) is −1, so the order of Q divides n/2 but not n/4.

Take j=J−1+δ and ζ of order 2^j. Use the two orbits of γ and γζ,
of sizes n/2 and 2^δ n/2. Fill the remaining degree with copies of
1. At i=j−1 the two sets of images are opposite signs of the same
odd orbit, disjoint from 1. They merge at j. Thus r_i=d if δ=0
and r_i=d−n/2>n if δ=1. In both cases ceil(log₂ r_i)=w and i>s
because the third term beats s+w. The pivot never divides any grid,
so this transient index certifies onset at least i+w=W.

## Reproduction

[stage_worst.py](stage_worst.py) returns W and constructs witnesses
as multisets of exponents of a primitive M-th root. The Frobenius
action is multiplication by Q modulo M. These labels specify the
polynomials in a splitting field without choosing field coordinates.
The caller supplies an odd prime power.

Run `python3 -B check_worst.py`. For 58,418 monic pivots in seven
prime fields it compares 180 exhaustive maxima with W. It separately
checks 10,500 witnesses over 21 field sizes through degree 100 using
Frobenius invariance, image multiplicities and the last price difference
before onset when that depth exists. Only the restricted stage price
is covered.
