# Fixed cutoffs, ray amplitudes and high moments

Assume even h≥2, take a positive rational a and put y=a/log 2,
D=D_a, s=1−β. For N=2^n and x≥0 write

    L_x(ξ) = ∫_[0,x] e(−ξt) dH(t),       e(u)=exp(2πiu).

The [rational tangent theorem](rational_tangent.md) supplies the
locally uniform limit G_y(x) of N^(D−s) L_x(Ny). We show here
that G_y is **real and strictly increasing**, with

    G_y(x) ≍ x^(1−D),            x>0.

Thus every fixed positive cutoff exhibits the exact dyadic
asymptotic. For real offsets v, locally uniformly in x,v,

    N^(D−s) L_x(Ny+v) → A_y(x,v) = ∫_[0,x] e(−vt) dG_y(t).

We also give the leading constant for high absolute moments
over a frequency octave.

## A common tangent for the unweighted integer shifts

First take a=p/q with q odd and use the notation of the
[carry transfer](rational_tangent.md). Its closed-range operator
S satisfies S^n f→h₀ ℒ(f) uniformly on each continuous test,
where h₀ is continuous, strictly positive on interior carries and
zero at the two endpoints. In fact the interior Markov conjugate
converges to a constant and the endpoint block decays exponentially.
Writing ℓ for the interior limiting functional before adjoining
the endpoints, the upper triangular block formula gives

    ℒ(f_I,f_B) = ℓ(f_I) + Σ_{j≥0} ℓ(J B^j f_B),

with J,B the off-diagonal and boundary blocks.

Let z denote the three initial rows, with independent conditional
coordinates U,V,X of types π,π,π' and Y=q(U−V)−pX. There is a
single positive measure ζ such that for integer carry c

    2^(nD) E_z φ(2^n(c+Y)) → h₀(c,z) ζ(φ)

for continuous compactly supported φ, setting h₀=0 also outside
the closed range. Indeed choose 2^L larger than the support radius.
The terminal test f(c,z)=E_z φ(2^L(c+Y)) is continuous, and
the expression equals 2^(LD) S^(n−L) f at the starting state
for n≥L inside the range. No contribution is possible from
outside. Thus ζ(φ)=2^(LD) ℒ(f), independent of the permissible
L by evaluation at c=0 and division by h₀ there. Positivity and
local boundedness give a measure.

Now start the rows in their stationary laws σ,σ,σ₂ and sum over
integer shifts c. This gives the periodically lifted circle law
ω of Y modulo one, rescaled about zero. Only boundedly many c
can occur on each compact set. The above convergence gives a
positive scalar multiple of ζ as the limit since c=0 has positive
harmonic weight. The [circle power estimate](energy_carries.md)
and continuous majorants and minorants give ζ([−R,R]) ≍ R^D.
Also ζ(2A)=2^D ζ(A) by shifting n.

By [the sign lemma](resonance.md), ω has nonnegative Fourier
coefficients. Its periodic lift is an even positive-definite
measure: testing it on f ∗ f̃, with f smooth and compactly
supported and f̃(u)=conj(f(−u)), gives a sum of squared Fourier
moduli times the nonnegative coefficients. Positive rescaling
and dilation preserve this inequality, which passes to the
vague limit. Hence ζ is even and positive definite. It is
tempered by its growth. By the Bochner–Schwartz theorem ζ̂ is
a positive measure, nonzero by injectivity. Its scaling degree
is 1−D>0.

## The weighted physical tangent

For each starting state let the mass of a length-j triple prefix
be

    2^(jD) P_z(prefix) h₀(c_j,z_j)

if it stays in range, zero otherwise, where P_z is the original
conditional probability and c_j,z_j are the terminal states.
These masses are consistent since S h₀=h₀. They define a finite
path measure of total mass h₀(c,z). Project it to the third
coordinate X. In the [integer difference representation](rational_tangent.md)
take c=qd−p, integrate over the initial row pair with Ω_d and
third row b, multiply by R(b), and sum over d. Call the resulting
measure on [0,1] χ. Only finitely many d have an admissible carry.

For λ>0 let D_λ denote pushforward by t ↦ λt. The tangent equals

    T_y = ∫ w(X)² D_(λ(X)) ζ dχ(X),
    λ(X)=1/(q(1+X) log 2).

Indeed freeze w and λ at the first j digits of X as in the
tangent proof. On each prefix apply the unweighted limit above
after the first j steps. This gives its displayed harmonic
weight times the integral of the dilated test. The freezing
error goes to zero uniformly as j increases. The limiting test
integral varies continuously with X by uniform compact support,
so this gives exactly the stated mixture.

The law χ has full support. In any nonempty open subinterval
choose a nondyadic X and an integer d nearest a(1+X). Choose
nondyadic U,V in (0,1) with U−V=a(1+X)−d, possible since this
difference has modulus at most 1/2. Then c+Y=0, and at every
depth the carry equals minus the remaining tail form, strictly
between −q and p+q. Every finite prefix thus has positive
harmonic weight from any starting rows. A sufficiently long
third prefix is contained in the chosen subinterval and Ω_d
has positive mass by its construction from positive cylinder
masses at any depth with 2^L>|d|. This proves the assertion.

Since (D_λ ζ)^ = λ^(−1) D_(1/λ) ζ̂, the Fourier transform of
T_y is a positive even measure. It has full support: a positive
support point of ζ̂ exists by evenness, nonvanishing and positive
scaling degree, and all its dyadic copies belong to the support.
The dilations 1/λ(X) cover a full octave with positive mass on
every relative open subinterval. Their products with those
dyadic copies cover the positive axis. Reflection and closure
finish the argument. For arbitrary rational a remove denominator
powers of two via T_(2y)=2^(s−D) T_y, preserving these conclusions.

## Every cutoff and bounded offsets

Extend the kernel formula for G_y to all real x by oriented
integration. It defines a continuous function since T_y has
growth exponent D<1. Its distributional derivative is the
reflection of the Fourier transform of T_y, hence that transform
itself by evenness. This follows by testing against a smooth
compactly supported function and integrating by parts first
with a bounded frequency cutoff, then passing to the limit by
the kernel tail bound. Since G_y(0)=0 it is real. Full support
gives strict increase and continuity excludes atoms of dG_y.
Its dyadic scaling then yields G_y(x) ≍ x^(1−D).

Integration by parts against e(−vt) transfers the locally uniform
convergence of partial integrals to the asserted offset formula,
uniform on compact (x,v) sets. For each x>0 the amplitude is
entire in v and nonzero at zero, so its real zeros, if any,
are isolated. In particular

    |L_x(Ny)| ∼ N^(s−D) G_y(x).

## Exact high moments

Let R be the finite set of minimizing slopes in [1,2],
D_* their common dimension and ε the exponent in the
[angular estimate](peak_isolation.md). For any fixed x>0 and
any real p>1/ε,

    N^(p(D_*−s)) ∫_[N/log 2, 2N/log 2] |L_x(ξ)|^p dξ
        → Σ_{a∈R} ∫_{J_a} |A_(a/log 2)(x,v)|^p dv,

where J_a is the whole real line for 1<a<2, the positive
half-line for a=1 and the negative half-line for a=2.
The limit is finite and strictly positive. Equivalently the
two boundary terms each take half their own full integral by
conjugate symmetry. No assumption that an endpoint minimizes
is needed.

Indeed partition the octave by the nearest minimizing frequency
Na/log 2, breaking ties arbitrarily. On each piece write
v=ξ−Na/log 2, with unit Jacobian. In this coordinate its indicator
converges almost everywhere to that of J_a. The normalized
integrand extended by zero is bounded by C_x(1+|v|)^(−pε)
by the angular estimate, so dominated convergence applies.
Each term is positive by continuity at zero. This argument does
not determine the threshold for smaller p or give numerical
values of the constants.

## The maximizing offset

Fix x>0. In each of the nearest-center cells just used, the
maximum of |L_x| is unique for all sufficiently large n and is
at distance o(1) from its center. Use closed cells, with a shared
midpoint immaterial to this claim. In fact for v≠0,

    |A_y(x,v)| < G_y(x)

since equality in the triangle inequality would force a constant
phase on [0,x] by full support. The second derivative in v of
|A_y(x,v)|² at zero is

    −4π² ∫_[0,x] ∫_[0,x] (t−u)² dG_y(t) dG_y(u) < 0.

Offset convergence holds with two derivatives on compact sets
by the same integration by parts with the extra powers of t.
The angular bound first confines any maximizing offset to a
fixed compact set. Strict inequality away from zero and compact
convergence then force all maximizing offsets to tend to zero.
On a small fixed neighborhood the normalized squared modulus
is eventually strictly concave, also on either one-sided
boundary cell. This proves uniqueness there. In particular

    N^(D_*−s) max_{N/log 2≤ξ≤2N/log 2} |L_x(ξ)|
        → max_{a∈R} G_(a/log 2)(x).

No uniqueness across cells with the same limiting height is claimed.

## Reproduction

Run `node check_ray_moments.cjs`. On cyclic groups of sizes
4,8,16,32 the verifier uses integer arithmetic at primitive
roots of unity. It checks 180 signed convolution squares,
180 spectral weights, 180 even moments through order ten and
360 half-period sums with half weight at both endpoints. The
finite examples test dilation and symmetry identities. The
continuous tail integrability uses the angular bound.
