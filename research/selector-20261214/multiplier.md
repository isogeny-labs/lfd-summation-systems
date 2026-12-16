# A universal dyadic profile for the two parity constants

Keep the [binary products and sections](endpoint.md) for any integer
h≥1. Write B(z)=∏_{j≥0}(1−z^(2^j))^h, λ=λ_h and α=log₂ λ.
The norm ‖·‖_r is the absolute coefficient sum weighted by r^n.

**Theorem.** There is a positive continuous function L_h on x>0
such that L_h(2x)=L_h(x)/λ. For every nonzero g holomorphic on
an annulus about the unit circle there is a constant c_g>0 with

    λ^(−k) ‖gB‖_{exp(−x/2^k)} → c_g L_h(x)

locally uniformly on x>0. Normalize c_1=1. In particular for each
[weighted parity constant](weighted.md) in the restricted model,

    2^(−kα) C_ε(exp(x/2^k)) → c_ε L_h(x).

Indeed the [endpoint reduction](endpoint.md) has
g=(1−z)^h G_ε(z) and an additional factor exp(−εx/2^(k+1))
tending to one. The dependence on the field and parity at fixed h
is entirely through a positive scalar. The function x^α L_h(x)
is periodic in log₂ x. For h=1, the absolute coefficients of B are
all one, giving L_1(x)=1/x. Periodicity alone does not imply variation.

## A common projective contraction

Work on the real vector space V of polynomials of degree below h.
Write A_0,A_1 for the sections, and call any product, including
the identity, a word. Recall from [the section argument](endpoint.md)
that the pair is irreducible. Both operators are invertible. If
either section of (1−z)^h p(z) vanishes, the other must have a zero
of multiplicity at least h at 1, which is impossible unless p=0.

We prove that for any nonzero x,y in V there are words taking
their projective images arbitrarily close together. The proof
uses two elementary observations.

1. In the ring modulo (z−1)^h the operator T=A_1 A_0^(−1) acts
   by multiplication by −z^(−1/2), expanded at 1. This follows
   by changing variable from z to z² in the section identity.
   Hence (−1)^n n^(1−h) T^n tends as n increases to a nonzero
   multiple of the rank-one map p ↦ p(1)(z−1)^(h−1).
2. A homogeneous quadratic polynomial in the entries of a word
   which vanishes for all words also vanishes in the group they
   generate. Indeed for arbitrary fixed outer factors, varying one
   generator power gives a matrix coefficient of powers of its
   tensor square. Cayley–Hamilton gives a recurrence with invertible
   constant term, extending vanishing to negative powers. Iterate
   for each position in any prescribed product.

Let M be the closure of all real scalar multiples of words. It is
a multiplicative cone. Choose P in M of minimal positive rank r
and put U=im P. The closed cone

    H = closure { P C restricted to U : C in M }

is a semigroup on U. It is nonzero by irreducibility, since the
orbit of a nonzero vector spans V. For every D in H, DP belongs
to M and has the same rank as D. Thus all nonzero members of H
are invertible on U.

The slice K of H with absolute determinant one is compact.
Otherwise normalizing an unbounded sequence by operator norm would
give a nonzero singular limit. In coordinates on U, the union of
the images of the closed unit ball under K is compact with nonempty
interior. Every element of K sends this union into itself preserving
volume, so the difference has measure zero. Its second moment
matrix S is positive definite and satisfies D S Dᵀ=S for D in K.
It follows that D S Dᵀ belongs to the line spanned by S for all
D in H, including zero.

These are homogeneous quadratic equations for D=P C restricted
to U as a function of C. They therefore hold for group words C.
Choose words L,R with P L (z−1)^(h−1) nonzero and evaluation at
one after R nonzero on U. Both exist by irreducibility. Taking
scaled limits with C=L T^n R now gives a nonzero rank-one D
satisfying the equations. Since S is positive definite, r=1.

Write P=u⊗φ. For a given pair x,y there is a word A with
φ(Ax)φ(Ay) nonzero. Otherwise the same quadratic equation holds
for group words. Choose a word L with φ(L(z−1)^(h−1)) nonzero.
For nonzero x the expression (−1)^n φ(L T^n x) is a polynomial
in n of degree h−1 minus the order of vanishing of x at one,
by the binomial expansion. Its leading coefficient is nonzero.
The same holds for y, contradicting identical vanishing of the
product. Composing A with a sequence of scaled words approaching
P proves the asserted common contraction. No single fixed generator
is assumed to be contracting.

## Norm transfer

For even continuous functions homogeneous of degree one under
positive scaling put

    Tf(p) = (f(A_0 p)+f(A_1 p))/λ.

Here T denotes the transfer operator only. Use uniform convergence
on the unit sphere. The bounds in [the endpoint proof](endpoint.md)
show that T^k applied to the coefficient norm stays between fixed
positive multiples of that norm. Hence powers of T are uniformly
bounded, and the iterated norms are uniformly Lipschitz. A uniformly
convergent subsequence of Cesàro averages gives a norm N with TN=N
by telescoping. Normalize N(1)=1, with 1 the constant polynomial.

On real projective space the corresponding averaging operator
maps f/N to Tf/N. Its transition weights N(A_i p)/(λN(p))
are continuous and strictly positive. For a Lipschitz homogeneous
f, the iterates T^k f are equicontinuous since differences at p,q
are bounded by the Lipschitz constant times T^k‖·‖(p−q).
Consequently the ratios to N are equicontinuous on projective space.

The maxima of the ratios decrease and the minima increase. Take
a subsequence of maximizing and minimizing points converging to
x and y respectively. For any fixed word A of length l, the
ratios l iterations earlier approach the same respective limiting
extrema at Ax and Ay. Indeed their weighted average reaches the
limiting extremum and each fixed path has weight bounded below
on the compact space. Equicontinuity permits passage from the
subsequence of points to x and y. Common contraction now forces
the extrema to agree. Thus

    T^k f → c(f) N

uniformly. By density of Lipschitz functions on the sphere,
symmetrization and homogeneous extension, this holds for all the
continuous homogeneous functions above. Convergence is uniform
over compact families by power boundedness and finite nets.

## Radial passage and the upper edge

For real p of degree below h let F_k(p,x)=λ^(−k) ‖pB‖_{exp(−x/2^k)}.
Since B(z)=(1−z)^h B(z²), splitting by parity gives

    F_(k+1) = T F_k + R_k,
    R_k(p,x) = (exp(−x/2^(k+1))−1) F_k(A_1 p,x) / λ.

On compact positive x intervals, F_k stays uniformly bounded on
the unit sphere by the product norm bound, so R_k is O(2^(−k)).
All these families depend continuously on x, by absolute convergence
for each k. Expand the recurrence as T^k F_0 plus the sum of
T^(k−1−j) R_j over 0≤j<k. Each fixed term converges to a multiple
of N uniformly on the interval, and the tails are uniformly small.
Thus F_k(p,x) tends to N(p)L_h(x). Taking p=1 proves positivity
by [the radial bounds](endpoint.md) and shifting k proves the scaling
relation. For complex p use |z|=¼∫₀^(2π)|Re(exp(iθ)z)| dθ,
averaging the real limits. This again gives a scalar times L_h(x).

For polynomial g of degree m, fix t and D=2^t. In gB_t keep only
degrees below hD. Their sections modulo D all have degree below h.
For fixed t, multiplying this truncation by B(z^D) and taking the
normalized radial norm gives a limit proportional to L_h(x), since
each residue contributes λ^(−t) times its F_(k−t) and a residue
weight tending to one. There are at most max(0,m−h+1) discarded
terms. Their coefficients stay bounded independently of t, since
reversing B_t gives B_t up to sign and its fixed initial coefficients
stabilize. The discarded contribution to the normalized norm is
therefore O_g(λ^(−t)) on each compact x interval for k≥t. The
scalars for the truncations are Cauchy by evaluation at x=1.
Sending t to infinity proves the polynomial assertion.

Fixed shifts have limiting weight one. This handles Laurent
polynomials. For g analytic on a unit annulus the absolute
coefficient norms of truncation errors tend uniformly to zero on
a narrower annulus. Apply the norm bound for B and the same scalar
argument. The analytic multiplier lower bound in [the endpoint
proof](endpoint.md) ensures a strictly positive scalar.

## Reproduction

Run `node check_multiplier.cjs` here. The script checks 1,496 local
expansion coefficients through h=16, 144 exact finite radial identities
at rational radii (including the unweighted finite product) and 25
upper-edge norms. The [section routines](sections.cjs) use increasing
monomial order and process low bits first. The finite tests check the
identities used by the proof. They do not estimate an infinite profile
or supply a numerical convergence rate.
