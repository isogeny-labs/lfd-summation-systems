# How much space does a selector proof use?

This note follows [the saturation theorem](active.md). Write N = 2^k for the
distinguished chain size, B for the total number of other bits, M = 2^B,
and D = B+r+1 for 1 ≤ r < k. Count distinct reduced monomials over the
whole derivation. The operation model allows linear combinations and
coordinate products of rows whose weight is strictly below the budget.

## The full filtration still grows at the same exponential rate

The number of columns at budget T is

    F(n,T) = Σ_{j=0}^{min(n,T)} binom(n,j),    n=B+k.

For m equal blocks, B=(m−1)k, r=m−1 and k≥m≥2, the improved D is
at least n/2. Binomial symmetry gives 2^(n−1) ≤ F(n,D) ≤ 2^n.
For fixed m this has rate m in k. For m=2 the fraction tends to 1/2
by the central binomial estimate. For fixed m>2 it tends to 1 by
Chebyshev's inequality for a binomial variable with mean n/2 and
variance n/4. The improved degree alone gives no exponent reduction
for this choice of columns.

## A smaller set for the proof

For 1 ≤ d < N put h=floor(log₂ d) and define

    S_d = [0,d) ∪ ⋃_{i=0}^{k−1} (2^i + [0,d)) mod N,
    |S_d| = 2^(h+1) + (k−h−1)d.

The first intervals cover [0,2^(h+1)). Each later interval adds d
fresh indices, unless h=k−1 when the first part is already the full
grid. Equivalently e is in the set if e=0 or deleting its highest
set bit leaves a number below d. This also proves closure under deleting
any subset of bits. All intervals have integer endpoints.

For d=2^r the local recurrence in [the proof](README.md) uses only S_d.
Every remainder has degree below d, and each product shifts a remainder
by a single bit. The other shifted term is the next leading power in
the recurrence, including the wrap. The same set works for every pivot
of degree at most d. With all M base monomials this gives

    M |S_d| = 2^B (k−r+1) 2^r

columns, all of weight ≤D. For m equal blocks and fixed m the rate
is now m−1 in k. This counts a space for specific derivations, with
the base factor still exponential. It bounds neither the number of
field operations for solving a system nor the cost of producing every
row in the full filtration.

For example, take the input 1, k=4 and r=1. The full ideal contains
X^6 at weight two, but 6 is outside S₂. A certificate for an arbitrary
query may need extra columns.

## A sharp extension of the degree hypothesis

In the coverage condition of [active.md](active.md), replace the local
ordinary-degree limit 2^r by **L ≤ 2^(r+1)−2** with L positive. Keep
the global pivot weight condition. Every conclusion there still holds.
In particular the new limit is sharp for a guarantee based just on
ordinary degree in X. At degree 2^(r+1)−1 take the single monomial
X^(2^(r+1)−1) times the product of all B base coordinates. This unit has
weight D. Its line is frozen at budget D and misses 1.

Here is the new local argument. For a monic specialized pivot q of
degree d in [1,L], let R_e be the ordinary remainder of X^e modulo q,
and W_e = ρ(X^e − R_e), with ρ imposing X^N = 1. All exponents below
d have weight ≤r. Initially W_e=0 for e<d and W_d=q. For a bit value
b<N, if R_(e−b)=Σ c_j X^j, use

    W_e = X^b W_(e−b) + Σ_{j<d} c_j W_(b+j).

This follows by reducing X^b R_(e−b) modulo q before cyclic reduction.
We show every required source fits local budget r+1.

1. Set H=2^h with h=floor(log₂ d). Ascend from d+1 through H+d−1
   with b=1, except at e=2H when h=r, where b=2. In the exception
   2H−2≥d and b+j≤d+1<e. Otherwise b+j≤d. For h<r all source
   indices are below 2^(r+1)−1. For h=r, the first two numbers of
   weight r+1 are 2H−1 and 3H−1. The exceptional step skips the first
   as a source and the second is out of range. Wrap can only reduce
   weight. All indices through H+d−1 are now available.
2. For i=h through k−1, let a=2^i. Given the window W_(a+j) for
   0≤j<d, derive W_(2a) with b=a. The source leading term has weight
   one. For j=1,…,d−1 derive W_(2a+j) using the lowest set bit b of j.
   Its source has leading weight at most 1+wt(j−b)≤r. The corrections
   b+c for c<d are ≤H+d−1. Skip previously known rows.

The unreduced indices obtained are exactly S_d together with [N,N+d).
Indeed the initial segment combines the windows through H, and all
later windows start at powers of two through N. Any overlap across N
is already covered by the terminal window. Thus the raw products
and corrected rows stay inside S_d modulo N. Exactly |S_d|−1
coordinate products suffice after skipping repeats and the d+1 free
indices. By the terminal Bézout argument of [the original proof](README.md),
the last window spans the low multiples of gcd(q,X^N−1).
The rows with distinct leading exponents in S_d outside [0,d) are
independent modulo the low part. Together the rank is |S_d| minus
the gcd degree. A constant nonzero pivot supplies 1 directly.

For one input with every fibre of the same positive degree d and all
gcds equal to 1, the entire space on M times |S_d| columns can be
generated in exactly M|S_d|−1 products over a splitting field. To
obtain the M specialized rows, split one base bit at a time from
highest to lowest within each block. On a parent indicator the next
coordinate takes two opposite nonzero values ±u. One product and
linear combinations with coefficients 1/2 and ±1/(2u) give both
children. All sources have weight ≤B+r. This uses M−1 products, then
M(|S_d|−1) locally. The input gives one dimension and each product
can add at most one. This optimum is for spanning this whole space.

## Sparse queries, multiple inputs and exact dimensions

Fix T≥D. A mask is a set of allowed reduced monomials. Start with every
base monomial at each exponent in S_L. Include each visible input
(weight ≤T) and desired query of weight ≤T. For every added monomial
include its prefixes obtained by repeatedly clearing the highest X bit
while retaining its base part. For pivot inputs used in coverage, add
all base monomials at their X exponents and those prefixes. It is safe
to include every eligible pivot. Require all columns to weigh ≤T, as
the construction ensures. For globally X-degree ≤L pivots the extra
cost beyond M|S_L| is at most the sum of X popcounts over input and
query terms, with no M multiplier.

Allow a coordinate multiplication only when its source weighs <T and
the **entire** product lies in the mask. Never discard offending terms.
Let U be the masked space. Then the restricted closure equals I_T ∩ U,
where I_T is the visible ideal of [active.md](active.md).

Indeed, pivot isolation keeps the same X support and the new local
recurrence stays in S_L. The projector π from that proof maps active
rows into the dense low part, and multiplying a projected row by one
coordinate stays in the core. Every needed coordinate correction is
available there. For any active-supported f in U insert X bits in
ascending order on whole coefficient functions. Each prefix fits by
construction, and its projected part fits after a shift. The source
before the last step weighs at most max(T−1,B+r). Thus f−π(f) is
derivable. Apply this first to visible inputs. Their projections now
propagate by all coordinates inside the core, giving π(I_T). Apply
the same correction to the desired row in I_T ∩ U. The reverse
inclusion follows from ideal membership. For scalar descent, each
linear source restriction is an intersection with a coordinate
preimage of U and a filtration space. These kernels, sums and images
commute with field extension at each stage of closure.

Write A for the active base points, M_j for the base columns at X^j,
and e_j for their evaluation rank on the inactive points. Let s_α be
the degree of the gcd of X^N−1 with all visible inputs at α. Then

    dim(I_T ∩ U) = Σ_j (|M_j| − e_j) − Σ_{α∈A} s_α.

Inactive vanishing is imposed separately on each coefficient. On the
resulting kernel the active remainders map onto the direct sum of
the local quotients, since any remainder of degree below s_α≤L lifts
by the base indicator in the core. The kernel of that map is exactly
the desired ideal slice. This proof also covers an empty active set.

### Reproduction

Run `python3 -B check_width.py`, `python3 -B check_ladder.py` and
`python3 -B check_mask.py` here. The first checks 2,035 interval counts
and compares binary filtrations. The second checks 2,640 local systems
including 1,076 with d>N/2, plus eight frozen boundary examples.
The third compares 120 restricted closure dimensions with both the
formula and direct intersections using all cyclic translates. It
eliminates the forbidden source columns separately for each bit.
Testing only the current basis rows would miss legal combinations.

## Stronger results and scope

* [Balanced chains](balanced.md) use M(L+1)+N−L−1 columns for the core
  when B+r≥k and every fibre has a globally low pivot.
* [Monomial changes of variable](twist.md) extend the product bounds
  to pivots with base dependence removed by scaling X.
* [General inputs](windows.md) removes the nonzero-fibre assumption
  and bounds product counts for every fixed input with dense activity.
* [Coordinate products](products.md) gives separate upper and lower
  bounds for deriving one target when linear combinations are free.
* [Exact balanced optimum](optimal.md) proves a matching generic lower
  bound and classifies every minimum mask in its stated range.
* [Long chains](radix.md) use radix windows for unit certificates and
  prove that some inputs require at least k+1 distinct X labels.
* [Filtered ranks](profile.md) compute the full ideal profile without
  enumerating the X grid, even below the saturation budget.

These results are written proofs with finite tests. The Lean modules
in the earlier PRs cover the earlier abstract recurrence and saturation
hypotheses. They do not certify these extensions.
