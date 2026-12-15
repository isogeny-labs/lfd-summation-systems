# The optimal uniform Fourier exponent

Assume even h≥2, write s=1−β, and use the [dyadic limit](energy_profile.md)
and [physical measure](resonance.md). For X>0 put

    F_X(ξ) = sup_{0≤x≤X} |∫_[0,x] exp(−2πiξt) dH(t)|.

For a positive rational a let D_a be the [carry exponent](energy_carries.md)
at y=a/log 2. The following minimum exists and satisfies

    s < D_* = min_{a∈ℚ∩[1,2]} D_a < 1.

**Theorem.** For every X>0 the supremum of exponents γ for which
F_X(ξ)=O_X((1+|ξ|)^(−γ)) is D_*−s. In fact as n tends to infinity,

    F_X(2^n a/log 2) ≍ 2^(−n(D_a−s))        for fixed rational a>0,
    lim_n log₂(F_X(2^n a/log 2))/n = −β      for fixed irrational a>0.

The constants for fixed directions may depend on a. In particular
a rational direction witnesses the obstruction to every larger
uniform exponent. We do not identify the minimizing rational or
assert a uniform big-O bound at the supremum.

## A compact optimization over slopes

Take independent U,V,X₀ with laws κ,κ,κ₂ respectively as in the
[stationary comparison](energy_period.md). For 1≤a≤2 let

    C_n(a) = sup_t Prob(|U−V−aX₀−t|≤2^(−n)).

Each function C_n is continuous. Indeed the projected laws have
no atoms by conditioning on V,X₀, so bounded convergence gives
joint continuity in a,t. The centers can be restricted to a
fixed compact interval by the bounded support. Also C_n≥c 2^(−n)
by covering that support.

There is a constant K≥1 independent of a,n,m such that

    C_(n+m)(a) ≤ K C_n(a) C_m(a).

To see this, condition on the three length-n prefixes. The
conditional tails are dominated by a constant times the stationary
product, since each is a mixture of conditional row laws. The
tail window has radius 2^(−m), with unchanged slope and a new
center. The contributing prefix boxes lie wholly within radius
5·2^(−n) of the original center by their projected diameters.
Five radius-2^(−n) intervals cover that enlargement. This proves
the inequality. By subadditivity,

    d(a) = lim_n −log₂ C_n(a)/n
         = sup_{n≥1} −log₂(K C_n(a))/n

exists and is lower semicontinuous. It lies in [0,1].
For irrational a the [independent projection estimate](energy_period.md)
gives d(a)=1.

For rational a=p/q in lowest terms set
W(r)=Prob(dist(q(U−V)−pX₀,ℤ)≤r). By the carry estimates
W(r) ≍ r^(D_a). If q is even, remove its powers of two first
in this circle law by independence and doubling invariance of
U,V. The resulting slope differs by a dyadic factor, preserving
D_a. The same observation applies to p and X₀.

For small δ=2^(−n) we have

    W(qδ) ≤ C_(p,q) C_n(a),          C_n(a) ≤ 2W(2qδ).

The first event is a union of boundedly many translated strips.
For the second, a strip of radius δ maps into a circle interval
of radius qδ. Majorize its indicator by twice the height-one
tent of radius 2qδ at its center. The [Fourier signs](resonance.md)
make the expectation of this tent maximal at zero, where it is
bounded by W(2qδ). Thus d(a)=D_a.

Since d attains its minimum on [1,2] and d(1)<1, at least one
minimizer is rational. The [uniform gap](energy_gap.md) gives
D_*>s. For each s<d₀<D_* we have

    sup_{1≤a≤2} C_n(a) ≤ C_(d₀) 2^(−nd₀).

In fact every a has a block length l with K C_l(a)<2^(−ld₀).
This persists on an open neighborhood. Take a finite subcover,
then at each a repeat one appropriate block, with bounded
remainder. The constant need not be controlled as d₀ tends to D_*.

## Physical masses and partial transforms

The [physical comparison](energy_period.md) now gives, uniformly
for y=a/log 2, a∈[1,2] and 0<r≤1,

    M([y−r,y+r]) ≤ C_(d₀) r^d₀.

Indeed its fixed difference estimate needs only boundedly many
translated strip probabilities at radius 2(log 2)r, and the
quadratic prefix sum cancels the normalization. Write B(y,r)
for the closed interval. By M(2A)=2^s M(A),

    M(B(2^n y,R)) ≤ C 2^(n(s−d₀)) R^d₀,      0<R≤2^n.          (1)

At fixed rational a the analogous estimate holds with d₀=D_a
and a matching lower bound for R≤c_a 2^n by the carry theorem.
At fixed irrational a take any d₀<1 above s by the pointwise
bound in the period proof, with constants depending on a.
We also have M(B(0,R)) ≍ R^s for all R>0.

For every real ξ,

    F_X(ξ) ≤ C_X ∫ min(1,1/|ξ−u|) dM(u).                     (2)

To justify this use Λ, the even extension of dH, with M its
Fourier transform. Smooth the indicator of [0,x] by convolution
with a compactly supported nonnegative approximate identity of
mass one, then modulate. On the physical side the transform of
the smoothed indicator is bounded by the same majorant as the
original one. Reflection is harmless since M is even. The
integral is finite by s<1 and the growth at zero. On the spectral
side Λ has no atoms at the endpoints, so passing to the limit
gives (2), uniformly in x≤X.

Put ξ=2^n y. Use (1) on the unit ball and on successive shells
of outer radii 2^j through 2^n. The sum is bounded by a constant
times

    2^(n(s−d₀)) Σ_{j≥0} 2^(j(d₀−1)).

Larger shells contribute O(2^(n(s−1))) by centered growth.
For a fixed direction the same argument works with the cutoff
c_a 2^n. Thus every exponent d₀−s below D_*−s works uniformly
by covering the positive axis at high frequency with the dyadic
octaves and using reflection. For a fixed rational direction
we obtain the upper bound with its exact D_a. For a fixed
irrational direction we obtain any saving below β.

## Matching lower bounds

For χ(t)=(1−|t|/X)_+, its Fourier transform is
X (sin(πXu)/(πXu))², nonnegative and bounded below near zero.
Therefore, with some r_X,c_X>0,

    c_X M(B(ξ,r_X)) ≤ ∫ χ̂(ξ−u) dM(u)
                    = ∫ χ(t) exp(−2πiξt) dΛ(t)
                    ≤ 2 F_X(ξ).

The identity follows by the same mollification, now with the
continuous tent. The last integral is twice the average over
0≤x≤X of the real part of the partial transforms, by evenness
and Fubini. Apply the rational lower bound on B(2^n y,r_X).
In particular the minimizing rational excludes any uniform
exponent larger than D_*−s.

For any sufficiently large |ξ|, taking x=1/(6|ξ|) in the
supremum gives a real part at least H(x)/2 ≍ |ξ|^(−β).
Combined with the fixed irrational upper bound this proves
the stated logarithmic limit. The supremum over cutoffs is
essential to these arguments. They do not give matching lower
bounds at each prescribed cutoff.

## Reproduction

Run `node check_optimal_decay.cjs`. The verifier uses independent
binary digits with weights (1,2) for U,V and a difference of
two independent strings with weights (1,3) for X₀. The latter
choice gives the needed Fourier signs in a finite model.
For depths through eight and reduced slopes in [1,2] with
denominator at most five it checks 5,424 translated tents,
579,428 conditional windows and 308 bounds on two-block maxima.
The finite model verifies arithmetic and does not identify
a minimizer for the stationary laws.
