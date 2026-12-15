# A uniform small-interval estimate away from zero

Let h≥2, including odd h. Keep β, ρ and the physical measure M
from [the energy](energy.md) and [resonance](resonance.md) proofs.
Write s=1−β=−log₂ ρ. There are constants ε_h>0 and C_h such that

    M([y−δ,y+δ]) ≤ C_h δ^(s+ε_h) |y|^(−ε_h)
                     for y≠0 and 0<δ≤|y|/2.                 (1)

Thus the [rational exponents](energy_carries.md) for even h
satisfy D≥s+ε_h simultaneously for every rational slope.
In contrast M([−δ,δ]) ≍ δ^s. The improvement must exclude
the origin or account for distance to it. We prove existence
of a uniform gap for each h, without estimating its optimal size.

## Singular translates of the quadratic digit law

Use κ₂=∫π'_z dσ₂(z) from [the stationary construction](resonance.md).
It is nonatomic and invariant under doubling. It is singular to
Lebesgue measure since all quadratic path laws are dominated by
a common finite sum of singular basis laws as in [the energy proof](energy.md).
It follows by Fourier uniqueness that some integer k≠0 satisfies

    c = ∫ e(ku) dκ₂(u) ≠ 0,       e(t)=exp(2πit).

No positivity of this coefficient is required.

Doubling is mixing for κ₂. Indeed for two cylinder events condition
on the earlier one. Given its prefix, the probability of seeing
the later cylinder after a gap of n digits is an average of
(K')^n f over the conditional terminal states, with f the continuous
cylinder probability. By [quadratic mixing](energy_profile.md) it
converges uniformly to the stationary probability of that cylinder.
Cylinder approximation extends this to square-integrable tests.

For any strictly increasing nonnegative integer sequence n_j, the
averages of e(k 2^(n_j) u) for 1≤j≤J converge in L²(κ₂) to c.
Indeed the covariance of the centered terms tends to zero as the
index gap tends to infinity. The pairs of bounded gap contribute
O(1/J) to the mean square for each fixed gap cutoff.

For a shift b with kb non-dyadic choose n_j so that e(k 2^(n_j) b)
converges to some z≠1. Otherwise the distance of 2^n kb to the
integers tends to zero, impossible since it eventually doubles
at every step unless zero. Under translation by b the same
averages converge in L² to zc, by the convergence of these phases.
A common subsequence gives distinct almost sure limits, proving
mutual singularity of κ₂ and its translate. This holds on the
circle and hence also on the real line.

In particular for independent U,V,X of law κ₂ and any a≠0,t,
the two joint laws

    (U,X),             (V+aX+t,X)

are mutually singular. A common positive submeasure could be
disintegrated over the shared X law, giving conditional
submeasures dominated by both first-coordinate laws almost
everywhere. Equivalently, take its densities in the two joint
laws and integrate the densities on each fiber, using a countable
generating family of intervals to compare them. But k(aX+t) is
dyadic for only countably many X. Thus the common measure is zero.

## Uniform contraction on binary grids

Let 1≤a≤2. Write I,J,K for indices of closed bins of length
2^(−n) in [0,1], and let G_n(a,t) be the triples of bins meeting

    u−v−a x=t.

Masses of their endpoints vanish. Regard the triples as edges
between (I,K) and (J,K). Both degrees are at most five, because
for fixed I,K the possible real indices J lie in an interval
of length 2+a≤4, and likewise on reversing the roles. Four
does not suffice at a=2. With n=3, t=0, I=4 and K=0 the five
values J=1,…,5 all occur.

For arbitrary starting rows z₁,z₂,z₃ take the sum

    Σ_{G_n(a,t)} √(π'_(z₁)(I) π'_(z₂)(J)) π'_(z₃)(K).

Let A_n be the supremum over these rows, 1≤a≤2 and all t.
Cauchy–Schwarz and the degrees give A_n≤5. Splitting words
after n digits gives A_(n+m)≤A_n A_m. Indeed a contributing
prefix must meet the same plane, and in the conditional tails
the slope stays fixed while the intercept becomes
2^n t−I+J+aK. Each of the three path laws conditions to a law
of the same family.

We claim A_n→0. By [stationary domination](energy_period.md)
it suffices to replace all three laws by κ₂ and show uniform
decay of that sum. Otherwise pass to a sequence of increasing
depths with a positive lower bound and parameters tending to
a,t. The intercepts are bounded since an intersection requires
−3≤t≤1. By joint singularity take disjoint compact cores of
the two limiting joint laws, each missing probability at most η.
For a bin pair (I,K) use its rectangle in (u,x) coordinates.
For (J,K) use the image of its rectangle by
(v,x) ↦ (v+ax+t,x) at the **limiting** parameters.

For large depths no edge can have both rectangles meeting
their respective cores. The diameters tend uniformly to zero,
and points witnessing the edge give images at distance tending
uniformly to zero under the limiting parameters. This contradicts
the positive separation of the cores if both meet. Split edges
according to which rectangle misses its core. The corresponding
sum of vertex probabilities on that side, with multiplicities,
is at most 5η. The other side contributes at most 5. Taking
square roots by Cauchy–Schwarz bounds the sum by 10√η. Since
η is arbitrary this proves uniform decay.

Choose a block with A_l<1. Submultiplicativity then yields
A_n≤C θ^n for some θ<1. We may take θ close enough to one
that ε_h=−log₂ θ is less than β.

## From the strip to the physical measure

Now take independent U,V,X with laws κ,κ,κ₂ respectively,
using the original stationary law for the first two. For
every depth-n cylinder we have

    κ(I) ≤ C ρ^(n/2) √κ₂(I).

This follows directly from the stationary norm comparisons
κ(I) ≍ λ^(−n) ‖A_I‖ and κ₂(I) ≍ λ₂^(−n) ‖A_I‖².
The contracted sum also bounds the sum with all three laws κ₂
up to constants. Indeed κ₂ is bounded by a finite sum of fixed
basis path laws, and the square root of a sum is at most the
sum of the square roots. Thus the total κ×κ×κ₂ probability
of the triples in G_n(a,t) is at most C ρ^n θ^n.

For 2^(−n−1)<δ≤2^(−n), a bin triple meeting the strip
|u−v−ax−t|≤δ belongs to one of G_n(a,t+j2^(−n)) for
j=−1,0,1. The image of the triple under the linear form
is a closed interval of length (2+a)2^(−n), so it contains
one of these three points whenever it meets the strip.
Consequently

    sup_{1≤a≤2,t∈ℝ} Prob(|U−V−aX−t|≤δ) ≤ C δ^(s+ε_h).

Use [the physical measure comparison](energy_period.md) near
y=a/log 2. On splitting the two prefixes at depth L we need
|i−j+U−V−a(1+X)|≤2(log 2)δ. Only a bounded number of
differences are possible uniformly on 1≤a≤2, δ≤1. Conditional
rows are uniformly dominated by the stationary laws, and the
prefix sum for each difference is O(ρ^L), cancelling ρ^(−L).
The bound passes to M by a smooth majorant and then L→∞.
Larger bounded radii cost a constant by local finiteness.

By reflection and M(2A)=2^s M(A) rescale any nonzero center
into this octave. Scaling the radius as well gives (1).
Finally M is a nonzero positive measure since its Fourier
dual is nonzero. Some bounded centered interval has positive
finite mass. Dyadic scaling and monotonicity give the asserted
two-sided estimate at zero, precluding any larger exponent there.

## Reproduction

Run `node check_energy_gap.cjs`. It compares direct extrema on
closed boxes against recursive intercept updates for reduced
slopes in [1,2] with denominator at most six and depths 1 to 4.
Across 11,456 intercept cases and 25,584,920 boxes the verifier
checks 1,698,840 plane intersections and 2,634,840 strip boxes.
Peak degrees are four below slope two and five at slope two.
The grid checks verify the geometry. They do not certify an
explicit contraction length or numerical exponent gap.
