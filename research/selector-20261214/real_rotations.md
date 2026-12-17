# Uniform cancellation for real rotations off the integers

For even h≥2 let κ₂ be the stationary quadratic digit law of
[the resonance theorem](resonance.md). It is mutually singular
with its image under u ↦ au+b for **every** a>0 outside the
integer powers of two and every real b. The exception is necessary
in a statement uniform in b, since a=1,b=0 gives equality.

Consequently for 0<δ<1/2 there is η=η(h,δ)>0 such that for
N=2^n and every fixed X>0,

    sup |N^(−β) Σ_{1≤k≤Nx} e(kτ) |μ̂(k)|²| = O_X(N^(−η)),

where 0≤x≤X, dist(τ,ℤ)≥δ and e(t)=exp(2πit). This strengthens
the [fixed progression estimate](energy_rate.md). It applies
also to the compensated harmonics after normalization by
N^(β+2α−1). At an integer rotation the unrestricted profile
is nonzero for x>0. No positive saving uniform over all nonzero
distances independent of N is possible by continuity.

## Centered transfer

Write h=2d and W(x)=|1−e(x)|^h, a trigonometric polynomial
of degree d. On the complex space of trigonometric polynomials
of degree at most d define

    L_b f(t) = (1/2) Σ_{2x=t mod 1} W(x)e(−bx)f(x),   b=0,1.

The space is invariant since only even frequencies survive
before halving and the maximal absolute frequency is 2d+1.
There is a strictly positive polynomial F and Λ>0 with L_0 F=ΛF.
Indeed normalize L_0 by the mean on the compact convex set of
nonnegative mean-one polynomials. Its image has positive mean
since W is positive except at the integer point. Apply Brouwer.
Every sufficiently long inverse iterate has enough positive paths
to avoid the at most 2d zeros of the fixed point, including at
t=0 where odd numerators work. Hence F>0.

In the norm sup |f/F| both operators have norm at most Λ.
For a word of length l with digits b₀,…,b_(l−1) in low-to-high
order and code r=Σ b_j 2^j, the product
L_(b_(l−1))⋯L_(b₀) sums over 2^l x=t with the phase e(−rx)
and weights 2^(−l)∏_{j<l} W(2^j x).

**Periodic gap.** If 0<r<2^l−1 this product has spectral radius
strictly below Λ^l. Otherwise take a peripheral eigenfunction
and divide it by F, calling the quotient f. Normalize sup |f|=1.
The conjugated and normalized operator averages e(−rx)f(x)
with nonnegative weights summing to one. At any maximum of |f|
every preimage with positive weight is also a maximum. Iterating
gives a dense set of maxima, since all preimages of a nonzero
circle point have positive weight, and odd numerators give a
dense family above zero. Thus |f|=1 everywhere. Equality in
the triangle inequality gives

    e(−rx) f(x) = γ f(2^l x),             |γ|=1

on all positive paths and hence everywhere by continuity.
Taking winding numbers gives −r=(2^l−1) deg f, impossible.
This proves the gap. By finite dimensionality the normalized
powers of each fixed mixed block decay exponentially, with
constants allowed to depend on that block.

## Dyadic cylinders at odd-denominator points

For word v of length n with index r and monomial indices
0≤i,j<h, the entry (A_v)_(i,j) is the coefficient at
i 2^n+r−j of C_n(z)=∏_{s<n}(1−z^(2^s))^h. On the circle,

    C_n(e(x)) = (−1)^(dn) e(d(2^n−1)x) ∏_{s<n} W(2^s x).

Consequently the entry equals (−1)^(dn) times the Fourier
coefficient of index i−d of the above word transfer applied to
e((j−d)x). This follows by integrating against e(−(i−d)2^n x)
before folding. In particular all entries are O_h(Λ^n). At
the all-zero word the entry i=j=d has absolute value
∫ L_0^n 1 ≍ Λ^n since 1 is comparable to F and L_0 is positive.

Let B be odd and 0<j<B. The binary expansion of j/B repeats a
mixed block starting at the first digit, by invertibility of two
modulo B. Its depth-n prefix matrix therefore has norm at most
C Λ^n θ^n for some θ<1. Indeed the transfer reads the digits
in reverse, giving at most a bounded incomplete block and powers
of the reversed repeating block. By [stationary comparison](energy_period.md),

    κ₂([0,2^(−n)]) ≍ (Λ²/λ₂)^n,
    κ₂(depth-n bin containing j/B) ≤ C (Λ²/λ₂)^n θ^(2n).

Moreover j/B is at least 2^(−n)/B from the dyadic bin boundaries
since B is odd and 2^n j/B is nonintegral. Thus its interval of
radius 2^(−n)/B stays in that bin up to null endpoints.

## Odd multiplications and singularity

For two distinct positive odd integers p<q consider the laws of
pU and qU modulo one for U of law κ₂. Compare their masses in
the radius-2^(−n) circle ball about zero. For either multiplier B
the interior preimages have total mass o((Λ²/λ₂)^n) by the
previous estimate and finiteness. The two endpoint pieces near
zero and one are nested, larger for p. Already near zero their
difference contains 2^(−n) times a fixed dyadic subinterval of
(1/q,1/p). Its mass is at least a fixed positive fraction of
the all-zero prefix mass by uniform positivity of transitions.
Hence the two laws differ.

By [strict Fourier positivity](resonance.md) and uniqueness,
there is an integer k with |κ̂₂(pk)|≠|κ̂₂(qk)|. In particular
this argument needs even h. It does not extend from distinct
complex coefficients alone to distinct magnitudes.

Let a=P/Q>0 be rational in lowest terms and not a power of two.
The odd parts of P and Q are distinct, and doubling invariance
allows removal of their powers of two in Fourier coefficients.
Choose k giving the preceding magnitude difference. To compare
U and aU+b, multiply both by Q modulo one. Along a strictly
increasing sequence n_j with e(k 2^(n_j) Qb) tending to a unit
complex number, average the tests e(k 2^(n_j) t). Under the
first image these averages converge in L² to κ̂₂(−kQ), by
[stationary mixing](energy_gap.md). Under the second they
converge to κ̂₂(−kP) times the limiting phase. The limits have
different magnitudes. Passing to a common almost sure subsequence
separates the image laws and hence the original laws. Irrational
a are covered by [the affine singularity argument](energy.md)
using domination by a finite sum of quadratic basis laws.

## Uniformity over rotations

In the [sharp rotation proof](energy_rate.md) allow τ throughout
[δ,1−δ] by periodicity. All slopes 2^(τ+j), |j|≤3, belong
to a compact subset of the positive axis disjoint from the
powers of two. Take the supremum over this compact set in the
closed-bin overlap estimate there. Submultiplicativity still
holds since conditioning preserves the slope, and the degrees
are uniformly bounded. For uniform decay, any sequence of
nonempty graphs has bounded intercepts and a subsequence of
parameters converging to another admissible affine map.
Disjoint compact cores for the limiting laws separate all
sufficiently fine matched bins along this subsequence since
the affine maps converge uniformly on [0,1]. The same
Cauchy–Schwarz estimate gives uniform contraction at some
fixed block length.

The strip comparison and Dirichlet shell sum therefore give
C_(X,δ)(n+1) max(2^(−β),θ)^n with a common θ<1. Take any
η strictly between zero and min(β,−log₂ θ). The compensated
version follows by the same summation by parts with the
absolute Stirling error controlled by unrestricted energy.

## Reproduction

Run `node check_real_rotations.cjs`. The verifier checks 140,760
centered transfer entries at h=2,4,6,8 through length eight.
It includes the extra frequencies ±(d+1), which still give an
invariant space by the same halving argument. At h=2 we have
Λ=2 from L_0 1=2. For the 494 mixed words tested the induced
column norm of the cube is strictly below 2^(3n). The constant
words attain 2^n on a single frequency. This verifies finite
spectral gaps and illustrates why the mixed-block hypothesis
matters. The uniform estimate follows from the proof above.
