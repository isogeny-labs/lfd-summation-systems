# Rotations at inverse scale and Fourier decay of the limit

Let h≥2 be even, N=2^n and e(t)=exp(2πit). For some 0<η<β
depending only on h, uniformly for τ real and 0≤x≤X,

    |N^(−β) Σ_{1≤k≤Nx} e(kτ) |μ̂(k)|²|
        ≤ C_X (1+N dist(τ,ℤ))^(−η).                          (1)

This includes angles tending to zero. For every m≥1 and residue r,

    N^(−β) Σ_{1≤k≤Nx, k≡r mod m} |μ̂(k)|²
        = H(x)/m + O_X(N^(−η)),                               (2)

with the same implicit constant for all moduli. In particular the
error is relatively small when m=o(N^η) and x stays in a compact
positive interval. Both estimates hold with the exponential
compensation, normalization and limiting integral of
[the profile theorem](energy_profile.md).

For **all** h≥2, including odd h, the positive-frequency limit
satisfies

    sup_{0≤x≤X} |∫_[0,x] e(ξt) dH(t)| ≤ C_X (1+|ξ|)^(−η).     (3)

Here the exponent may depend on h. Thus every nontrivial compact
interval in the positive axis carries a restriction of dH with
positive Fourier dimension. This polynomial decay does not by
itself establish absolute continuity.

## Two consecutive blocks at a nearly unit slope

Use the quadratic conditional laws π'_z. For closed depth-l
dyadic bins I,J let A_l(a) be the supremum over starting rows
z,z' and intercepts t of

    Σ_{I∩(aJ+t)≠∅} √(π'_z(I)π'_(z')(J)).

On compact positive slope intervals this is bounded by a constant
by degrees and Cauchy–Schwarz, and A_(l+r)(a)≤A_l(a)A_r(a) by
[conditioning](energy_rate.md).

Let B=2^k, a=1+c/B, 1≤c≤2 and 0≤m≤k. We prove that

    A_(k+m)(a) ≤ C θ^m,                 θ<1,                  (4)

with constants depending only on h. This estimate uses
[the three-variable contraction](energy_gap.md), valid for
odd h as well. Specifically, for any 1≤c≤2 and real b, over
depth-m boxes in the variables U,V,Z meeting U−V−cZ=b the sum
of the weights

    √(κ₂(I_U) κ₂(I_V)) κ₂(I_Z)

is O(θ^m). The same holds for a strip of half-width 2·2^(−m)
by using the five intercept offsets j·2^(−m), −2≤j≤2.
Indeed the range of the linear form on a box has length at
least 2^(−m).

Write the two coordinates of a witnessing point as
u=(I+U)/B and v=(J+V)/B, now using I,J as depth-k indices.
The equation u−av=t gives

    U−V−cv = Bt−d,                     d=I−J.

In particular |d−Bt|≤3, so only a bounded number of differences
occur. After conditioning on the prefixes, the tail weights in
the sum are bounded by C√(κ₂(I_U)κ₂(I_V)) by
[uniform row domination](energy_period.md). Bound the square
root of the product of prefix masses by half their sum. For each
fixed d we can use the three-variable contraction for both terms.

* For the J mass take Z=v. Its depth-m bin is the ancestor of J.
  With J fixed, I is determined. For fixed two tail bins, the
  sum of J masses within an ancestor is bounded by its mass,
  hence by a constant times the corresponding κ₂ mass. Every
  relevant box meets the exact plane displayed above.
* For the I mass take Z=u. We have
  U−V−cu=Bt−d−cd/B−c(U−V)/B. The last term has magnitude
  at most 2/B≤2·2^(−m). Group the I masses by their depth-m
  ancestors, using that J is now determined. The strip estimate
  applies at the fixed intercept Bt−d−cd/B.

Boundary points may be assigned to either closed bin in these
inclusions, since the prescribed ancestor always contains the
witness. Endpoints have zero mass. This proves (4).

For sufficiently large k, C θ^k≤θ^(k/2). If l≥2k, split l into
⌊l/(2k)⌋ full blocks of length 2k and a remainder. Each full
block gains θ^(k/2), and the remainder costs at most a fixed
factor. As k⌊l/(2k)⌋≥l/4, this is O(θ^(l/8)). For k≤l≤2k use
(4) with m=l−k, and for l<k use boundedness. Consequently for
some σ>0 and all sufficiently small a−1>0,

    A_l(a) ≤ C (1+2^l (a−1))^(−σ).                            (5)

The same bound at a=1 is just boundedness. No evenness has
entered so far.

## Passing through the circle seam

For any fixed integer j and a near one,

    A_l(2^j a) ≤ C_j A_(l−|j|)(a)       for l≥|j|.

If j>0 split v into its first j digits and a tail, conditioning
the second row. In the equation u=2^j a v+t this leaves slope a
and changes the intercept. Coarsen u by its last j digits, using
Cauchy–Schwarz to bound the sum of square roots of the descendant
masses by 2^(j/2) times the square root of the ancestor mass.
Sum over the finitely many initial v prefixes. For j<0 split
u into its first −j digits instead, multiply by 2^(−j), and
coarsen v. The finitely many shorter depths have bounded sums.

By conjugation and periodicity take 0≤τ≤1/2. For τ small,
2^τ−1 ≍ τ. The preceding comparison and (5) control the finitely
many slopes 2^(τ+j), |j|≤3, in [the rotated shell proof](energy_rate.md).
In detail, distance at most 2^(−l) of g(u)−g(v)−τ from the
integers puts the pair in one of the affine strips of width
O(2^(−l)) with these slopes. Each uses boundedly many exact
graphs shifted by integer multiples of 2^(−l). The quadratic
comparison of cylinder masses therefore bounds the original
weighted pair mass by

    C ρ^l (1+2^l τ)^(−σ).

For even h and the remaining angles bounded away from zero,
[compact uniform contraction](real_rotations.md) bounds A_l
for these slopes by an exponential in l, which yields the same
estimate after decreasing σ. This is the only step requiring
evenness.

Summing the sharp Dirichlet shells from l=0 through n gives at most

    C_X Σ_l 2^(−β(n−l)) (1+2^l τ)^(−σ).

Take 0<η<min(σ,β). Since 1+Nτ≤2^(n−l)(1+2^l τ), the sum
is O_X((1+Nτ)^(−η)) by a geometric series. This proves (1),
and for odd h it proves the same bound on a fixed neighborhood
of zero modulo one. For the compensated version apply summation
by parts with the increasing scaled weight t^(2α−1). The
absolute Stirling remainder is O_X(N^(−1)) as in the
[rate proof](energy_rate.md) and is smaller than the claimed bound.

## Progressions and the limiting measure

Decrease η if needed to include the unrestricted convergence
rate in [the sharp estimate](energy_rate.md). In the finite
Fourier projection for (2), the zero term divided by m is
H(x)/m+O_X(N^(−η)/m). For the other terms (1) gives a total
bound of

    (2C_X/m) Σ_{j=1}^{⌊m/2⌋} (1+Nj/m)^(−η) ≤ C'_X N^(−η)

because η<1. The same calculation works after compensation.
For m much larger than N some classes are empty at fixed x,
so the relative conclusion cannot extend to arbitrary m.

For any fixed real ξ use τ=ξ/N. For large n this is inside
the neighborhood of zero even without the even-h extension.
The left side of (1) tends to the absolute value in (3) by
[convergence of the rescaled measures](energy_profile.md)
and absence of endpoint atoms. The constants are independent
of ξ, proving (3). Subtract two partial integrals for a compact
subinterval. Its measure is positive by strict increase. In
the usual Fourier-dimension convention this gives at least
min(2η,1) for the restriction. For sufficiently small fixed
nonzero ξ the integral at x=1 is nonzero by continuity from
ξ=0. Thus a bound tending to zero for every sequence of
nonintegral rotations would be false at the inverse scale.

## Reproduction

Run `node check_rotation_scale.cjs`. Using integer endpoints
on 105 grids with 1≤m≤k≤5 and reduced c in [1,2] of denominator
at most four, the script checks 10,426,416 closed bin pairs
and 31,279,248 strip covers. It tests both choices of prefix
in (4), including the corrected intercept for Z=u. These are
geometric checks and supply no numerical contraction exponent.
