# A dyadic limit for sharp Fourier energy

Assume h>1. Use μ, F, ρ, β and E from [the energy theorem](energy.md),
so 2^β=2ρ and 0<β<1. With N=2^n there is a nondecreasing function
H on [0,∞) such that

    N^(−β) E(⌊Nx⌋) → H(x),     H(2x)=2^β H(x),
    H(x) ≍ x^β,                |H(x)−H(y)| ≤ C |x−y|^β.

Convergence is uniform on compact x intervals, including at zero.
Restricting to any one fixed class k≡r modulo m gives H(x)/m.
Thus the sharp sums have a continuous positive leading factor
H(x)/x^β periodic in log₂ x for x>0. Whether this factor varies
is a separate question.

For the real periodic multiplier F, write a=2α−1 and
C_α=2π(2π/log 2)^a/(log 2)², where log is natural. Then

    N^(−β−a) Σ_{1≤k≤Nx, k≡r mod m} exp(2π²k/log 2) |F̂(k)|²
        → (C_α/m) ∫_[0,x] t^a dH(t)

also locally uniformly. The exponent a is positive by the
[endpoint bound](endpoint.md). Without the compensation the full
energy is finite. For h=1 the constant F gives zero positive-frequency
energy, so the positive profile assertion would fail.

## Quadratic mixing and spatial location

Set b=ℓ_1, g(t)=log₂(1+t), w(t)=(1+t)^(−α). By the
[cylinder construction](singular.md), μ is the image of
D(b) w(t) dπ_b(t) on [0,1] under g modulo one. Write |u|=√R(u)
for the quadratic norm from the energy theorem and put
B([u])=D(u)²/R(u). This continuous projective function is bounded
above and bounded away from zero. For a length-p word v write
z_v=[b A_v] and y_v for the left endpoint of its binary interval.
There is an exact identity

    D(b)² π_b(v)² = ρ^p R(b) π'_b(v) B(z_v).

Conditionally on v the remaining coordinate, rescaled to [0,1],
has law π_(b A_v), denoted by π_(z_v). The prime on π' always
denotes the quadratic law.

The quadratic transition K' takes [u] to [u A_i] with probability
R(u A_i)/(λ₂ R(u)). Its powers converge on each continuous function
uniformly to integration against a stationary probability σ₂.
Here is the needed extension of the [entropy argument](dimension.md).
For Lipschitz f in the distance min |u±v| on unit representatives,
lift f to J(u)=R(u)f([u]), with J(0)=0. Subtract the radial terms
first and compare unit representatives, using the smaller squared
radius on the directional difference. This gives

    |J(u)−J(v)| ≤ C (|u|+|v|) |u−v|.

Sum this inequality over images by all length-p words and divide
by λ₂^p. Cauchy–Schwarz and Σ_v R(u A_v)=λ₂^p R(u) give the same
bound, uniformly in p. On unit rows this proves equicontinuity of
(K')^p f. Uniform approximation extends it to continuous f.

The maxima decrease and minima increase. Along a common subsequence
the maximizing and minimizing points tend to some z and z'. For each
fixed word, the iterates that many steps earlier must approach the
respective limiting extrema at the images of z and z'. This follows
by averaging with strictly positive path weights bounded below for
that word and using equicontinuity. The [common row contraction](period.md)
can bring the two images arbitrarily close. Hence the limits agree.
The resulting positive normalized linear functional gives σ₂ by
Riesz representation and invariance follows by shifting p.

For any continuous test G on the product of the interval and row space,

    Σ_{|v|=p} π'_b(v) G(y_v,z_v) → ∫ G(y,z) dπ'_b(y) dσ₂(z).

Indeed replace y_v by the endpoint of its first j digits. Condition
on those digits and apply the preceding convergence for p−j steps.
Let j tend to infinity using uniform continuity. This independence
in the limit concerns the terminal state and the macroscopic location.

## Smooth windows and a bound for discarded pairs

For smooth compactly supported φ on the real line put

    S_n(φ) = N^(−β) Σ_{k∈ℤ} φ(k/N) |μ̂(k)|²,
    P_N(t) = N^(−1) Σ_{k∈ℤ} φ(k/N) exp(−2πikt).

Thus S_n is the integral of P_N(g(x)−g(y)) against two copies
of D(b) w dπ_b multiplied by ρ^(−n). Two finite differences give
|P_N(t)| ≤ C_φ (1+N dist(t,ℤ))^(−2). Use the N equal bins in the
**original** coordinate. The map g induces a bi-Lipschitz circle
map since its derivative is bounded above and below by positive
constants and its two endpoint values differ by one. For bins at
cyclic index distance d the bound becomes C'_φ (1+d)^(−2).

Fix an integer L≥2 and let n>L. Keep only pairs sharing the first
p=n−L digits. Write s=⌊L/2⌋ and θ=max_{z,i} K'(i | z)<1 for the
largest single digit probability. The absolute error is at most

    C_φ (2^(−s) + θ^(L−s)).

Indeed at each signed displacement the sum of products of bin masses
is O(ρ^n) by Cauchy–Schwarz and the exact identity at depth n.
Summing the kernel bound for d>2^s gives the first term. At smaller
distances, bins in different blocks both belong to the first or
last 2^s bins of their own blocks, including across the circle seam.
Their first L−s suffix bits are all zero or all one. This union
has π'_b mass at most 2θ^(L−s) by conditioning. Thus the sum of
squared original bin masses there is O(ρ^n θ^(L−s)). Apply
Cauchy–Schwarz on this union for each displacement and sum the
inverse-square bound. The weight w is bounded throughout.

## The limiting functional

With L fixed, points in the same block have the form
x=y_v+2^(−p)u and y=y_v+2^(−p)u'. Uniformly in the block,

    N(g(x)−g(y)) = 2^L g'(y_v)(u−u') + O(2^(L−p)).

The weight product tends uniformly to w(y_v)² in the sense that
the difference vanishes. On bounded t intervals P_N(t/N) tends
uniformly to φ̂(t) by Riemann sums, with the same negative sign
in the transform. The normalized block mass sum is O(ρ^(−L)),
fixed at this stage. It follows by the exact identity and joint
convergence that the retained contribution tends to

    T_L(φ) = R(b) ρ^(−L) ∫ w(y)² B(z)
              [∫ φ(t) |π̂_z(2^L g'(y)t)|² dt] dπ'_b(y) dσ₂(z).

Here π̂ is the real-frequency Fourier transform on the interval.
The integrand is continuous by the [uniform row estimate](period.md)
and compact frequency support. The two conditional copies are
independent given the common prefix, which gives the squared modulus.
Rescaling R cancels between R(b) and B.

The discarded-pair bound controls limsup_n |S_n(φ)−T_L(φ)|.
Comparing any two L via the same n shows T_L is Cauchy, and then
S_n has the same limit. This gives a geometric truncation bound
in L for the smooth limiting functional. It supplies no rate in n
for the mixing step.

## Sharp windows, progressions and harmonics

The [uniform interval estimate](energy.md) bounds the normalized
energy in any frequency band of scaled length δ by C(δ+1/N)^β.
Approximate the indicator of (0,x] by smooth windows differing
only in δ-neighborhoods of the endpoints, valued between zero and
one. The bound proves existence of H(x) by taking n to infinity
and then δ to zero. It gives the stated Hölder estimate directly.
Pointwise convergence of increasing functions to a continuous
limit is uniform on compact intervals by a finite partition.
The growth bounds follow from E(J) ≍ J^β and the scaling law
by shifting n by one.

For x>0 the progression error o(⌊Nx⌋^β) in the energy theorem
is o(N^β) at fixed x. The same partition argument applies, including
zero. Equivalently, the rescaled positive-frequency masses in each
class converge on compact intervals to dH/m, with no endpoint
atoms. By the [gamma formula](singular.md) and Stirling, the
compensated term is C_α k^a |μ̂(−k)|² times a factor tending to
one. The moduli at ±k agree. Discarding finitely many terms costs
o(1) after normalization, and on the remaining tail the relative
error can be made arbitrarily small. Integrate the continuous weight
t^a against the rescaled masses and use the same partition argument.
This proves the claimed compensated limit.

## Every open interval receives energy

Repeat the proof with g(y)=y and w=1, keeping the factor D(b).
The interval bound and two-sided growth follow by the same bin
and Fejér estimates, now with the original bins. Let H₀ be the
result and η₀=dH₀ on the positive half-line. Put c(y)=g'(y)
for the original logarithmic map. Substituting u=c(y)t in T_L
for smooth φ supported on positive frequencies gives

    ∫ φ(t) dH(t) = ∫ [w(y)²/c(y)] ∫ φ(u/c(y)) dη₀(u) dπ'_b(y).

Indeed the linear formula uses the tests φ(·/c(y)), whose supports
and first two derivative bounds are uniform. Its discarded-pair
estimate is uniform in y, justifying passage to the limit under
the integral. Continuous compactly supported tests follow by
approximation. Both the reciprocal dilation and the Jacobian
factor here come from the frequency substitution.

Choose any positive support point u of η₀, which exists by growth.
Every 2^j u for integer j belongs to its support by scaling. The
range of 1/c(y) is [log 2,2 log 2], and π'_b has full support.
The displayed positive mixture therefore has every point of
[2^j u log 2,2^(j+1) u log 2] in its support. These intervals
cover the positive axis. In particular H is strictly increasing.

## Reproduction

Run `node check_energy_profile.cjs` in this directory. At h=2 the
test compares direct absolute polynomial coefficients on [1,2)
with section rows on grids of depth 3 through 8. It checks 1,944
prefix weights in ℚ(√17) and 414 triangular-kernel pair sums in
138 cases, split into same-block, internal boundary and circular
wrap contributions. This finite test uses a linear coordinate.
Logarithmic distortion, mixing and sharp convergence are proved
above and have no numerical cutoff in this test.
