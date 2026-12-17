# A nonconstant energy profile for every even h ≥ 2

Use [the dyadic limit](energy_profile.md), and write

    P(t) = 2^(−βt) H(2^t).

**Theorem.** For every even h≥2 this continuous one-periodic function
is nonconstant. In fact it cannot be C^(1,β) (one derivative that
is Hölder of exponent β), and has infinitely many nonzero Fourier
coefficients. This applies to every nontrivial h in the
[field specialization](singular.md). It concerns the energy profile,
a different function from the original multiplier F.

Here is the quantitative obstruction. Let Λ on the real line be
dH on positive frequencies and its reflection on negative frequencies,
with no mass at zero. Its Fourier transform is a positive measure M.
For every positive rational b₀ there are constants c>0 and d<1,
possibly depending on b₀ and h, such that for all small ε>0,

    M([x₀−ε,x₀+ε]) ≥ c ε^d,      x₀=b₀/log 2.

In particular no open interval of the positive axis has a bounded
density for M. The argument uses evenness in one sign lemma.
The finite sign test fails at h=3. We draw no conclusion here about
P for odd h>1. All logs without subscripts are natural.

## The physical measure and its positive pieces

Use the negative Fourier sign and e(t)=exp(2πit). For smooth
compactly supported ψ, with N=2^n, we have

    M(ψ) = Λ(ψ̂)
         = lim_n ρ^(−n) ∫∫ Σ_{j∈ℤ} ψ(N(g(x)−g(y)+j))
                     D(b)² w(x)w(y) dπ_b(x) dπ_b(y).

Here b=ℓ_1, g(t)=log₂(1+t), w(t)=(1+t)^(−α). Indeed the rescaled
spectral measures in the dyadic theorem converge on Schwartz
tests by the uniform unit-band bound and rapid decay. The constant
frequency has vanishing normalized mass. Apply Poisson summation
to ψ̂(k/N), using symmetry of the pair difference. Thus M is a
positive distribution, hence a locally finite positive measure.
Scaling Λ by the dyadic law gives M(2A)=2^(1−β) M(A).

For any fixed L≥0 and ψ≥0 retain only j=0 and pairs sharing their
first n−L digits. The same Taylor expansion and joint convergence
as in the dyadic theorem give

    M(ψ) ≥ R(b) ρ^(−L) ∫ w(t)² B(z)
           ψ(2^L (u−v)/((1+t) log 2))
           dπ_z(u) dπ_z(v) dσ₂(z) dπ'_b(t).                 (1)

Here B(z)=D(z)²/R(z) is projectively well defined, σ₂ is stationary
for the quadratic row process, and primes denote quadratic path
laws. This inequality between measures extends to Borel sets.
Only a lower bound is needed, so discarded pairs require no
cancellation argument.

## Stationary digit laws

Let σ be the [stationary law for the original rows](dimension.md).
Write

    κ = ∫ π_z dσ(z),          κ₂ = ∫ π'_z dσ₂(z).

These are nonatomic, invariant under doubling modulo one by
conditioning on the first digit and using stationarity. Both
stationary supports are forward invariant under the two matrices
because the transitions are continuous and positive. Each therefore
spans the row space by irreducibility. The measure κ is singular
since all π_z are dominated by a constant times a fixed finite sum
of basis laws by the triangle inequality for D, and each basis law
is [singular](singular.md). We use the stronger sign fact

    κ̂₂(k) > 0   for every integer k.                         (2)

### Squared coefficients and the sign lemma

Let C_N(z)=∏_{0≤r<N}(1−z^(2^r))^h, with coefficients c_a and
degree D_N=h(2^N−1). Give the point a/2^N modulo one mass
proportional to c_a². As N tends to infinity the resulting
probabilities converge to

    Σ_i R(e_i) π'_(e_i) / Σ_i R(e_i),

where e_i extracts coefficient i, 0≤i<h. In fact for a prefix v
of length l the relevant coefficients are e_i A_v A_u 1, summed
in square over i and words u of length N−l by the binary sections.
After dividing by λ₂^(N−l) this sum tends to a constant times
Σ_i R(e_i A_v), by quadratic mixing applied to (z 1)²/R(z).
The constant is positive since the stationary support spans.
Normalize by the corresponding total at l=0. Convergence on
prefixes suffices by uniform approximation. Doubling the limiting
mixture j times and then letting j grow gives κ₂, again by
quadratic mixing applied to the conditional tail law.

Fix an integer k and j≥1, let m=N−j>0 and δ=k/2^m.
The coefficient at frequency k after j doublings is
Σ c_a² e(−aδ)/Σ c_a². Parseval expresses this as the integral
of C_N(e(x)) times the conjugate at x+δ, normalized by the
squared norm. For even h each centered factor has constant sign,
since 1−e(x)=−2i e(x/2) sin(πx). The integral is therefore a
phase e(−D_N δ/2) times the nonnegative overlap of the moduli.
The phase tends to one as N grows with j fixed.

We need a lower bound uniform in m and j. Put f(x)=|1−e(x)|^h,
W=f² and x_r=2^r x modulo one. Under the probability proportional
to ∏_{0≤r<N} W(x_r) dx, the normalized overlap is the expectation of

    ∏_{s=1}^m f(x_(m−s)+k/2^s)/f(x_(m−s)).

Zero denominators form a null set. To control visits near them let

    Lu(t) = (1/2) Σ_{2x=t mod 1} W(x) u(x),     Z_r=L^r 1.

The ratios max Z_r / min Z_r are uniformly bounded. These are
nonnegative trigonometric polynomials of degree at most h by
frequency halving. Choose l with 2^(l−1)>2h. At any t, at least
2^(l−1) inverse paths of length l have nonzero weight, even at
t=0 by choosing odd numerators. A nonzero polynomial in this
space has at most 2h zeros. Thus L^l takes every nonnegative
mean-one polynomial in the space to a strictly positive function.
The normalized cone section is compact by the coefficient bound,
giving uniform upper and lower bounds. Apply this to normalized
Z_(r−l) and handle the finitely many smaller r by positivity.

Conditioned on x_(r+1), the two possibilities for x_r have weights
proportional to W(x_r) Z_r(x_r), by integration over earlier
preimages. Since W(x)+W(x+1/2) is bounded below, for r<N

    Prob(dist(x_r,ℤ)≤η) ≤ C η^(2h).

Choose S large so that the probability of any s>S through m with
dist(x_(m−s),ℤ)<2^(−s/2) is at most 1/4 by summation. Off this
event each corresponding ratio is at least
(1−C|k|2^(−s/2))^h by the sine bound. Enlarge S so their infinite
product is positive. Choose a small fixed η with
Prob(dist(x_m,ℤ)<η)≤1/4, using m<N. On the remaining event
each shifted point for s≤min(S,m) has distance at least η/2^s
from the integers, since doubling it s times gives x_m. These
finitely many ratios have positive uniform lower bounds. Thus
the expectation is bounded below by a positive constant depending
only on k,h. Pass first N and then j to infinity to prove (2).

## Concentration at zero on the circle

Take independent U,V with law κ and X with law κ₂. For positive
integers p,q let ω be the law of q(U−V)−pX modulo one. It is
doubling invariant with nonnegative Fourier coefficients

    ω̂(k)=|κ̂(qk)|² κ̂₂(−pk).

Some nonzero coefficient is positive. Indeed multiplication by q
preserves singularity of κ since it maps null sets to null sets,
so its image cannot be Haar. Apply (2).

For some depth l the binary entropy H_l of the level-l masses
in bits is strictly less than l, since otherwise every dyadic
partition is uniform. Put d=H_l/l. By stationarity of digit
blocks and entropy subadditivity, H_n≤nd+l. Thus at least one
length 2^(−n) bin has mass ≥2^(−nd−l) by the maximum-mass
bound on entropy. The periodic tent of radius 2^(−n) and height
one centered at that bin's midpoint integrates to at least half
this mass. The centered-at-zero tent is a normalized interval
autocorrelation with summable nonnegative Fourier coefficients.
Its integral against ω is maximal among translates at zero by
the Fourier signs. By dyadic comparison, for all small ε,

    Prob(dist(q(U−V)−pX,ℤ)≤ε) ≥ c ε^d,    d<1.               (3)

## Routing the integer differences

It suffices by scaling to take b₀=p/q in lowest terms with q odd.
We give the two uniform comparisons needed to transfer (3) into (1).

First, for any residue i modulo q and threshold J≥1 the rows
ℓ_j for j≥J, j≡i mod q span the whole row space. Call the spans
V_i. The recurrence gives V_i A_b ⊆ V_(2i+b) for b=0,1.
The directed graph is strongly connected, since appending enough
bits reaches any residue. Invertibility makes all dimensions equal
and all these inclusions equalities. Consequently T=A_1 A_0^(−1)
sends V_i on the right to V_(i+1/2), using the inverse of two
modulo q (the single residue case is immediate). Hence V_i is
invariant under T^q. As [T has a single Jordan block](multiplier.md)
at −1, T is a polynomial in T^q by truncated inversion at that
eigenvalue, where the power map has nonzero derivative. Thus all
V_i agree and irreducibility proves the claim. For any finite
spanning selection of such j,

    κ₂ ≤ C Σ_j π'_(ℓ_j).

This follows on cylinders by expanding a unit row in the selected
basis and applying Cauchy–Schwarz to the quadratic norm.

Second, fix any two words I,J of equal length. In the measure
B(z) dσ₂(z) dπ_z(u) dπ_z(v), restrict u,v to prefixes I,J
respectively. The resulting unnormalized law of the two tails
dominates a positive constant times κ×κ. To see this take unit
representatives R(z)=1. On tail cylinders with word matrices
C,E the mass is, apart from the common powers of λ,

    ∫ D(z A_I C) D(z A_J E) dσ₂(z).

This is at least c ‖C‖ ‖E‖. By compactness it suffices to show
strict positivity for every pair of norm-one matrices, including
singular ones. Choose a nonzero column from each of A_I C and
A_J E. From any nonzero row in the support a common word makes
both evaluations nonzero. Indeed if their product vanished on
all words, the [quadratic extension argument](multiplier.md)
would give vanishing on group words. Insert a word carrying the
row to one nonzero on (z−1)^(h−1) in the polynomial model, then
use powers of T. After removing the sign both evaluations are
nonzero polynomials in the exponent by the single Jordan block
with that eigenvector. This contradicts joint vanishing of their
product. Forward invariance gives the required point in the
support. The cylinder masses of κ are bounded above by a constant
times the corresponding operator norm divided by λ to the word
length. This proves the comparison on rectangles and hence on
Borel sets by dyadic approximation.

Now split (3) over integers a with −p−q−1≤a≤q+1. For each such a
choose finitely many spanning j≥3 with pj≡a modulo q, large enough
that m=(pj−a)/q≥1. Write D=floor(log₂ j). In (1) restrict t
to the depth-D interval where 1+t=(j+X)/2^D. Its conditional
tail has law π'_(ℓ_j) since b=ℓ_1. Choose r>D with m<2^r and
restrict u,v to depth-r intervals whose indices differ by m.
Their difference is (m+U−V)/2^r. Taking L=r−D in (1) gives

    2^L (u−v)/((1+t) log 2) − p/(q log 2)
        = [q(U−V)−pX−a] / [q(j+X) log 2].

The weights w² are bounded below. Each restriction therefore
bounds M of a ball of radius O(ε) about x₀ from below by a positive
constant times the corresponding tail probability with numerator
of magnitude ≤ε. Apply the second comparison, sum over the selected
j and apply the first, then sum over a. All collections are finite,
so overlapping lower bounds cost at most their count. Equation (3)
proves the claimed power lower bound after rescaling ε.

## Consequences for smoothness

Suppose P were C^(1,β). On either half-line Λ would have density
A(ξ)=|ξ|^(β−1) Q(log₂|ξ|) for a bounded β-Hölder periodic Q,
by differentiation. For any fixed shift s and |ξ|>2|s|+1,

    |A(ξ+s)−A(ξ)| ≤ C_s / |ξ|.

Take a smooth compactly supported nonnegative bump ψ majorizing
one on [−1,1]. The mass of the ε-ball at x₀>0 is at most

    ε ∫ e(−x₀ξ) ψ̂(εξ) A(ξ) dξ.

Shift the integral by s=1/(2x₀) and average the two expressions.
The phase changes sign. In the resulting difference the bounded
ξ region costs O(ε) by local integrability. The density difference
contributes O(ε log(1/ε)) by the displayed estimate and rapid
decay. The change in ψ̂ costs O(ε² ∫ (1+ε|ξ|)^(−2)
|ξ|^(β−1) dξ)=O(ε^(2−β)). This contradicts the power lower
bound since d<1. Thus P cannot even have the indicated Hölder
derivative. A finite Fourier series would be smooth.

Every fixed progression inherits this oscillation by the factor
1/m. The compensated harmonic profile cannot be a pure power
either. Differentiating its Stieltjes integral as a measure and
dividing out t^(2α−1) for t>0 would force H to be a pure power.

## Reproduction

Run `node check_resonance.cjs` and `node check_routing.cjs`.
The first verifies 928 positive centered sums in the real field
of sixteenth roots for h=2,4,6,8 through product depth 10 and
shift denominator 16. At h=3, N=m=2, k=1 the centered sum is
−18√2, so the even-h sign argument does not extend as stated.
The second checks 2,320 spanning bases modulo 65537 at these
four even h, 11,600 routes and 742,400 exact quarter-grid
identities for coprime 1≤p≤8 and odd 1≤q≤9. These check the
finite inputs. Neither estimates the limiting entropy gap.
