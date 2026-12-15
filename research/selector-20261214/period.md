# Fundamental period and Fourier progressions

Assume h>1 in [the coefficient measure theorem](singular.md).
Write ν for the limiting measure, μ for its weighted image on
the logarithmic circle, and F(y)=2^(αy)L_h(2^y).

**Theorem.** The fundamental period of F is one. For every modulus
m≥1 and every residue r, infinitely many Fourier coefficients
with k≡r modulo m are nonzero. In fact

    limsup_{k→+∞, k≡r mod m} |F̂(k)|^(1/k) = exp(−π²/log 2).

This does not assert that every coefficient is nonzero. The
exception h=1 gives a constant F. The proof below also shows that
ν is mutually singular with each of its affine images under
x ↦ a x+b with irrational a.

## Uniform Fourier decay on a doubling orbit

For a nonzero real row ℓ let π_ℓ be its binary path probability
measure on [0,1], using the transitions from [the cylinder proof](singular.md).
Use the distance min D(ℓ±ℓ') between projective states normalized
by D=1. The total absolute difference between their level-k masses
is at most this distance. Indeed for either sign it is bounded by

    λ^(−k) Σ_{|v|=k} D((ℓ±ℓ') A_v) = D(ℓ±ℓ').

This passes to integrals of continuous functions of modulus at most
one by approximating each function with dyadic steps. In particular
the following functions are uniformly Lipschitz in the state, with
e(t)=exp(2πit):

    Φ_n(ℓ)=∫ e(2^n t x) dπ_ℓ(x).

We claim sup_ℓ |Φ_n(ℓ)| tends to zero for every real t that is
not a dyadic rational. The recursion is

    Φ_(n+1)(ℓ)=p_0(ℓ)Φ_n(ℓA_0)+p_1(ℓ)e(2^n t)Φ_n(ℓA_1).

The suprema decrease to some M. Suppose M>0. Take a subsequence
along which e(2^n t) tends to any given cluster point z and
maximizing states for |Φ_(n+1)| converge to ℓ. In the expansion
through any fixed number of steps every path has probability bounded
below by a positive constant, and the maximum modulus at the
remaining depth tends to M. Therefore every phase-adjusted term
has modulus tending to M and the pairwise differences tend to zero.
This follows by expanding the weighted variance around the average.

Compare paths 0G and 1G with the same arbitrary fixed suffix G.
All phase factors from G cancel. By continuity of the state maps
and uniform Lipschitz control, along this same subsequence

    Φ_(n−|G|)(ℓ A_0 G) − z Φ_(n−|G|)(ℓ A_1 G) → 0,

where G also denotes its matrix. The two unadjusted moduli tend
to M. The [common contraction](multiplier.md) applies to row
states as well. To see this, transpose the rank-one limit and
reverse words. The dual is irreducible and the transposed group
contains Tᵀ, where T=A_1 A_0^(−1). It is a single Jordan block
at −1 because T+I acts on jets by multiplication by a series of
order one. For any nonzero vector, the leading coefficient of
(−1)^n (Tᵀ)^n applied to that vector lies in the one-dimensional
eigenspace and is nonzero. As in the common contraction proof,
choose a fixed outer word taking that eigenvector outside the
rank-one kernel, then extend the quadratic avoidance identity to
group words. This gives simultaneous avoidance for the two inputs.

Thus a fixed G can bring the two resulting states arbitrarily
close. The Lipschitz bound forces M|1−z|=0. Every cluster point
is one, so the distance of 2^n t from the integers tends to zero.
Once that distance stays below 1/4 it doubles at each step and
must be zero. This contradicts the choice of t.

Dyadic frequencies cannot simply be included. At h=1 the conditional
law is uniform, but for h>1 each π_ℓ is singular. Its integer Fourier
coefficients cannot all vanish away from zero. The argument only
forces decay on the non-dyadic orbits stated above.

## Incompatible changes of scale

Fix a D-unit basis of the row space. Every π_ℓ is bounded as a
measure by a common constant times the sum of the basis measures.
This follows first on cylinders from bounded coordinates and the
triangle inequality for D, then on all Borel sets. That sum is
singular for h>1. Under x ↦ 2^n x modulo one, any π_ℓ becomes
a mixture of such laws by conditioning on the first n digits.
It remains bounded by the same finite singular measure.

By contrast, for irrational a the doubling pushforwards of
the affine image of any π_ℓ under x ↦ ax+b converge weakly to
Lebesgue probability on the circle. Each nonzero integer frequency
k gives a phase of modulus one times the transform at 2^n ka.
Here ka cannot be dyadic. Trigonometric polynomial approximation
gives the asserted convergence. This is a statement about measures,
without a pointwise equidistribution assumption.

A nonzero common positive submeasure of the two laws would have
a subsequential weak limit under these same doubling maps, by
compactness of the circle. It would have unchanged positive mass
but be dominated by both Lebesgue and the fixed singular measure.
This is impossible. Apply this argument to each pair of the
countably many normalized unit restrictions of ν and of its
affine image, absorbing integer translations into the phase.
Pairwise singularity gives singularity of the sums.

## From rotations to harmonics

Translating μ by a nonzero rational angle j/m modulo one, with
0<j<m, corresponds on [1,2) to two pieces with scaling factors
2^(j/m) and 2^(j/m−1). Both are irrational by unique factorization.
The positive weight used to form μ does not affect singularity.
Thus the m translates by j/m are pairwise mutually singular.
Their discrete Fourier projection

    μ_r = (1/m) Σ_{0≤j<m} e(rj/m) (rotation by j/m)_* μ

is a nonzero singular complex measure. Its coefficients agree
with those of μ on k≡r modulo m and vanish elsewhere.

In particular each such progression has root limsup one in
absolute frequency, by uniqueness of Fourier coefficients and
singularity. The same holds separately in each direction. Indeed,
if the coefficients in one half-line decayed exponentially, one
could subtract a continuous density with those coefficients.
The F. and M. Riesz theorem on the circle says that a finite
complex measure whose negative Fourier coefficients vanish is
absolutely continuous. Use reflection for the other half-line.
This would force μ_r to be absolutely continuous, a contradiction.

Now apply the [gamma formula](singular.md) using the opposite
residue for μ and Stirling's formula. This proves the stated
limsup. A proper fundamental period of a continuous nonconstant
one-periodic function would be 1/m for some integer m>1, forcing
Fourier support in multiples of m. The progression theorem rules
this out.

## Exact finite tests

Run `node check_period.cjs`. The [residue routine](phase_residues.cjs)
groups finite cylinder masses by frequency times the low-bit index
modulo m. It computes the phase recursion before evaluating at a
root of unity. Direct binary products agree on 20,160 vectors,
including 896 dyadic collapses, composite moduli and negative
frequencies. The finite comparisons exercise the indexing, without
asserting a rate for irrational frequencies.
