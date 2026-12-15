# Irrational slopes and the exact period of the energy profile

Use P, Λ and M from [the resonance theorem](resonance.md).
For any h≥2, any fixed positive irrational a and any ε>0,

    M([x−δ,x+δ]) = O_(a,h,ε)(δ^(1−ε)),       x=a/log 2.       (1)

Together with the power lower bound at positive rational a this
classifies the points x>0 with lower local dimension less than one
for **even** h≥2. They are exactly the rational multiples of
1/log 2. The bound is pointwise in a. It gives neither uniform
constants near rationals nor a bounded density.

For even h≥2 the normalized energy profile P has fundamental period
one. For every m≥1 and every residue r, infinitely many of its
nonzero Fourier modes have index k≡r modulo m. More precisely, the
projection onto each such class fails to be C^(1,β). The same
claims hold for the normalized compensated profile defined below.
These are Fourier modes in log scale, distinct from the original
frequency indices in [the sharp sums](energy_profile.md).

## An independent-block comparison

Take independent U,V with stationary law κ, and X with stationary
quadratic law κ₂. We first prove, for fixed irrational a,

    sup_t Prob(|U−V−aX−t|≤δ) = O_(a,h,ε)(δ^(1−ε)).             (2)

For every projective starting row z we have π_z≤Cκ and
π'_z≤Cκ₂, with C independent of depth. Indeed on word matrices A,
the averages of D(zA) on D-unit representatives under σ and R(zA)
on R-unit representatives under σ₂ are comparable respectively
to ‖A‖ and ‖A‖². Each average is continuous and positive on the
operator unit sphere since the corresponding support spans.
Apply the cylinder formulas and pass to Borel sets. In particular
any n consecutive blocks of length L have joint probability at
most C^n times the product of their respective stationary block
probabilities, by conditioning.

Let B=2^L, and let p_i and b_i be the stationary probabilities of
base-B digit i under κ and κ₂. Put w_s=Σ_i p_i p_(i−s) with
indices modulo B. For the base-B digits of (U−V) modulo one,
a digit s requires the original digit difference to be congruent
to s or s+1, since the tail borrows at most one. Endpoint ambiguities
have zero mass by nonatomicity and independence. Consequently each
length-n prefix of the digit pair ((U−V) mod 1, X) has probability
at most (2C³)^n times its probability under independent successive
digit pairs with weights

    d_(s,i) = (w_s+w_(s+1)) b_i / 2.

This follows by summing over all permitted original digits at
each position, ignoring any incompatibilities between borrows.
The weights sum to one.

### The largest pair probability

By Cauchy–Schwarz and the [squared mass estimate](energy.md),

    max_s w_s ≤ Σ_i p_i² ≤ C_h ρ^L.

For the last inequality one can average the uniform row estimate
by Jensen. To bound b_i write G_L(z)=∏_{0≤j<L}(1−z^(2^j)).
Each entry of a word matrix of length L is a coefficient of a
monomial times G_L^h by [binary sectioning](endpoint.md).
With t_j=cos(2π 2^j y) we have

    3(t_j+1/2)=2(t_j+1/2)²+t_j−t_(j+1),
    log(2−2t_j) ≤ log 3 − (2/3)(t_j+1/2).

Sum to obtain ‖G_L‖_∞≤exp(2/9) 3^(L/2) on the unit circle.
The mean square of G_L is 2^L by unique binary expansion.
Hence each coefficient of G_L^h is bounded by its integral
absolute norm, at most C_h (2·3^((h−2)/2))^L for h≥2.
The quadratic probability formula now gives

    max_i b_i ≤ C_h (4·3^(h−2)/λ₂)^L,
    max_(s,i) d_(s,i) ≤ C_h (4·3^(h−2)/λ²)^L ≤ C_h (4/9)^L,

using ρ=λ₂/λ² and λ≥3^(h/2). Thus for all sufficiently large L
the maximum is strictly below 1/B.

## Separation and the dimension input

The independent digit projection is the real self-similar measure
with maps x ↦ (x+s−ai)/B and positive probabilities d_(s,i).
At level n the difference of two distinct translations has form
(I−aJ)/B^n, where |I|,|J|<B^n and they are not both zero by
uniqueness of finite base-B digits.

Take infinitely many coprime approximants P₀/Q with
|a−P₀/Q|<1/Q², and choose n with B^n≤Q/2<B^(n+1). If J≠0,
the integer QI−P₀J is nonzero since 0<|J|<Q. Thus
|I−aJ|≥1/Q−|J|/Q²≥1/(2Q). If J=0 use |I|≥1.
This gives gaps at least (4B)^(−1) B^(−2n) along an unbounded
sequence of n. In particular exponential separation holds even
for irrationals with exceptionally good approximations at other
levels.

We use the homogeneous real self-similar measure theorem of
P. Shmerkin, *On Furstenberg's intersection conjecture, self-similar
measures, and the L^q norms of convolutions*, Annals of Mathematics
189 (2019), 319–391. For common ratio 1/B and exponential separation
along a subsequence as above, the L^q dimension for finite q>1 is

    min(1, −log_B(Σ d_(s,i)^q)/(q−1)).

The dimension here uses sums of q-th powers of masses in equal
dyadic bins. No separation of the support intervals is assumed.
Since Σ d^q≤(max d)^(q−1), the dimension equals one for L large.

Fix 0<ε<1. First choose L large enough also to have 2C³≤B^(ε/4).
Take q>4/ε. For all sufficiently large n the independent projected
law has sum of q-th powers at scale B^(−n) at most
B^(−n(q−1)(1−ε/4)). Its mass on any interval of length O_a(B^(−n))
is at most O_a(B^(−n(1−1/q)(1−ε/4))) by bounding each bin.

Take B^(−n−1)<δ≤B^(−n). In the original event split off the
integer part of U−V, which has only two possibilities. For each
resulting target, take all digit pair prefixes that can reach the
target window. Under the independent law every continuation of
one of these prefixes lands in the window enlarged on both sides
by (1+|a|)B^(−n). Apply the probability comparison and the preceding
interval bound. The loss B^(nε/4) leaves an exponent at least 1−ε.
This proves (2) with constants allowed to depend on the chosen L.

## From stationary projections to physical mass

Let M_L denote the positive measure on the right of (1) in
[the resonance proof](resonance.md). Then M_L tends vaguely to M.
To see this directly, test with a smooth function supported in
[−A,A]. In the Poisson formula only pairs at cyclic depth-n bin
distance O_A(1) contribute, by the bi-Lipschitz circle map g.
For fixed large L and n>L discard pairs in different depth-(n−L)
blocks. Each discarded bin is one of the first or last O_A(1)
in its block and so belongs to a set of quadratic path probability
O_A(θ^L), with θ<1 the largest quadratic digit probability. This
uses L−O_A(1) equal suffix bits. As in [the dyadic proof](energy_profile.md),
Cauchy–Schwarz for each bounded displacement gives normalized
error O_A(θ^L) times the test supremum. This includes the circle
seam. With n→∞ at fixed L the retained part tends to M_L.
The resulting test estimate also gives convergence on continuous
compactly supported functions by approximation.

In M_L split u and v into their depth-L indices i,j and tails
U,V. The window centered at a/log 2 requires

    |i−j+U−V−a(1+t)| ≤ 2(log 2) δ.

Only O_a(1) integer differences i−j are possible for δ≤1.
For fixed z and prefixes, the two independent conditional tails
and t are dominated jointly by C³ times κ×κ×κ₂. Thus (2) bounds
their contribution in probability by O_(a,h,ε)(δ^(1−ε)).
For each difference the sum of the two prefix mass products
over all pairs is at most Σ_i π_z(i)²≤C_h ρ^L, cancelling the
factor ρ^(−L) in M_L. The remaining weights are bounded.
The upper bound is uniform in L. Apply a smooth majorant of
the window supported in twice its radius and let L grow to
obtain (1).

## Projecting the logarithmic Fourier modes

Now let h be even. Define c_j=2^(j/m), e(t)=exp(2πit), and

    P_r(t) = (1/m) Σ_{j=0}^{m−1} e(−rj/m) P(t+j/m).

These are the Fourier projections onto the signed indices k≡r
modulo m. For H_r(x)=x^β P_r(log₂x), the even extension Λ_r of
its Stieltjes derivative on x>0 and the Fourier dual M_r satisfy

    Λ_r(A) = (1/m) Σ_j e(−rj/m) c_j^(−β) Λ(c_j A),
    M_r(A) = (1/m) Σ_j e(−rj/m) c_j^(1−β) M(A/c_j).

The first identity follows by writing H_r as the same combination
of H(c_j x). The second follows by changing variables in the Fourier
test. These are locally finite complex measures.

Test M_r with a nonnegative smooth bump of height one on the
δ-neighborhood of 1/log 2 and supported in twice that neighborhood,
obtained by rescaling a fixed bump. The j=0 term is at least
c δ^d/m with d<1 by [rational resonance](resonance.md).
For 0<j<m the numbers 1/c_j are irrational by unique factorization.
Each other term is O(δ^(1−ε)) by (1). Choose ε<1−d. Thus the
real part is bounded below by a positive constant times δ^d for
small δ. If P_r were C^(1,β), the half-phase shift estimate in
the resonance proof would bound the absolute value of this same
test by O(δ log(1/δ)). That estimate uses only the density difference
bound and applies unchanged to complex densities. This proves the
regularity obstruction for every r. In particular no projection
has finite Fourier support.

Finally set b=2α−1 and normalize the compensated limit by

    Q(t) = C_α x^(−β−b) ∫_[0,x] u^b dH(u),      x=2^t.

Integration by parts gives Q=C_α(P−bJ), where
J(t)=∫₀¹ v^(β+b−1) P(t+log₂ v) dv. The function P is β-Hölder
by the dyadic theorem and periodicity. Substitution gives
J'(t)=(log 2)(P(t)−(β+b)J(t)), so J is C^(1,β). Its projections
are as well. Hence all the projected regularity obstructions
persist for Q. Equivalently its mode k is multiplied relative
to P by C_α(β+iτ)/(β+b+iτ), τ=2πk/log 2, which never vanishes.

Both continuous one-periodic functions have fundamental period
one. An irrational additional period forces constancy, and a
rational period with denominator m>1 forces all modes outside
the multiples of m to vanish. Both are excluded.

## A power lower bound on the number of positive modes

There is γ>0 depending on h such that for every fixed m,r and
all large N at least c_(h,m) N^γ positive indices k<N in that
class have nonzero coefficient in P and Q.

On the log line form the periodic measure ν by pushing the positive
part of M under x ↦ log₂ x with weight x^(β−1). Periodicity follows
from M(2A)=2^(1−β)M(A). Use one period on the circle and write
t₀=log₂(1/log 2). For a real shift s of P the corresponding
M_s(A)=2^((1−β)s) M(2^(−s)A) gives ν_s(E)=ν(E−s).

If P̂(k)=0, averaging H_s(x)=x^β P(log₂ x+s) against e(−ks) ds
over 0≤s≤1 gives zero. The same holds for the even derivative
measures, their Fourier transforms M_s and the weighted images ν_s.
Indeed one may test against Schwartz functions before averaging,
using uniform polynomial growth from bounded dilations. On the
log line first use compactly supported tests and then use periodicity.
Thus ∫ e(kt) dν(t)=0, by testing the averaged circle measure with
e(kt). The positive exponent here compensates for the reversed
translation of the Fourier dual.

Let ν^[r]=(1/m)Σ_j e(−rj/m) ν_(j/m) with j=0,…,m−1. Use

    K_N(t)=Σ_{k=0}^{N−1} (1−k/N)e(kt).

Its real part is half of one plus the Fejér kernel, hence
nonnegative everywhere and at least cN within distance 1/(2N)
of zero. Partial summation gives |K_N(t)|≤C min(N,1/dist(t,ℤ)).
In the integral of K_N(t−t₀) against ν^[r], the real part of the
j=0 contribution is at least c_m N^(1−d), by the rational lower
bound at 1/log 2. Each nonzero translate has mass O(s^(1−ε))
within radius s of t₀ by (1), since the log coordinate and weight
are locally regular and the corresponding slope is irrational.
Its integral costs O(N^ε) in modulus by splitting at radius 1/N
and summing over dyadic shells. Choose 0<ε<1−d.

The integral thus has magnitude at least c'_m N^(1−d). Expanding
the kernel selects exactly k≡r modulo m. Each term has magnitude
at most the total circle mass of ν and vanishes if P̂(k)=0.
Removing k=0 costs O(1). Take γ=1−d. The compensated multiplier
on each mode is nonzero, so the counts apply to Q as well.

## Dimension of the physical measure

For any h≥2, M is nonatomic. For fixed L the measure M_L has no
atoms by conditioning on every variable except u. The remainder
estimate on a fixed compact set above is uniform in the supremum
norm, so testing with shrinking bumps at any given point bounds
its mass under M by O(θ^L). Let L grow.

By (1), reflection and the absence of atoms at the countable
exceptions, the lower local dimension is at least one M-almost
everywhere. Conversely, in any bounded interval the union of
depth-n bins of mass below 2^(−n(1+ε)) has mass O(2^(−nε)).
By Borel–Cantelli, almost every point eventually has a bin of
at least this mass inside its radius-2^(−n) ball. Interpolate
radii and let ε decrease to zero. Hence M is exact dimensional
of dimension one. This alone does not imply absolute continuity.

## Reproduction

Run `node check_energy_period.cjs`. It checks 2,168,256 digit
conditions with the two possible incoming borrows, 5,820 mass
inequalities for independent coefficient-weighted digits and
347,472 integer norm bounds for slope √2. The mass examples use
h=2,3,4,6,8 and B=2,4,8,16 with grids through 256 points. These
finite checks exercise the arithmetic. The L^q dimension theorem
is an external mathematical input, not certified by the script.
