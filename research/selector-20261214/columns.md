# Removing the twist-weight factor for a common polynomial

Use the [twist hypotheses](twist.md) with b=0. Thus after Z=χX
and monic normalization **every nonconstant fibre has the same
polynomial p(Z)**, of degree 1≤d≤L. Leading coefficients may differ.
Constant and inactive fibres may occur anywhere. Write T=B+r+1
for the strict source budget, D=ML and H=k−r+1.

**Claim.** For any base monomial χ, every supported target in (q)
admits a certificate costing

    O(H + √(HD) + d(B+H))

coordinate products with free linear combinations. In particular,
for bounded d and positive active density the worst target costs
Θ(H+√(HD)), uniformly over the twist and depth. This includes
d=L with repeated roots. The same matching order holds when
H d²=O(D), by combining this result with the earlier twist bound.
No change in the allowed columns or source budget is needed.

[Exact stage counts](stages.md) reduce the number of column shifts
by working backwards from the required final row.

## Choose a scale before starting

Let A be the nonconstant sites and E their indicator. The common p
is defined over the ground field by Galois invariance. Suppose
|A|≥2. We need a base function λ supported on A, nonzero everywhere
there, such that λχ^(L−1) has **zero coefficient at the base monomial
of weight B**. When d<L this condition can be omitted.

Here is a construction over the ground field K. Write the geometric
sites of A as Galois orbits with representative α_i and finite
separable point field K_i. By Fourier inversion the coefficient in
question is

    M^(−1) Σ_i Tr_(K_i/K)(β_i λ(α_i)),
    β_i = χ(α_i)^(L−1) ∏_j α_(i,j),

where j runs over base blocks, using one generator per block.
Indeed the top exponent on a cyclic block of size m is m−1, and
α^(−(m−1))=α. All β_i are nonzero. With two or more orbits prescribe
nonzero traces summing to zero by using pairs (1,−1) and one triple
(1,1,−2) for an odd number. Each trace map is surjective by
separability. For just one orbit of degree at least two take a
nonzero element of the trace kernel. Divide the chosen elements by
β_i, extend by conjugation and interpolate, putting zero outside A.

A single nonconstant site is rational, so the ordinary X pivot
already satisfies [the earlier restricted bound](reduced.md) with
b=0 and cost O(H+√(HD)+H√d). No scale is needed then.

## Two stages

Write R_e for the ordinary remainder of Z^e modulo p. The notation
below evaluates Z=χX and imposes X^N=1 after ordinary division.
Maintain the row λ(Z^h−R_h) at each power h from L through N.
As in [the twist proof](twist.md), the initial row and λp are
available by full low batches on q. The scale is included in their
free coefficients. Keep the nonzero constant-fibre indicator E₀
separately.

Until h≥2^m, where m is the longest base depth, use the ordinary
twisted doubling, scaled by λ on both input rows. There are at
most B such steps. Each costs O((B+1)√d) using low bits in Z, with
the base shifts applied first. Together this is O(√D) because
B(B+1)=O(2^(B/2)) and d≤L. If the wrap has already occurred, skip
the second stage.

At the first remaining anchor h we have χ^h=1 on the entire base.
Make d rows

    V_j = λ (Z^(h+j) − R_(h+j)),           0≤j<d.

Starting from V₀, multiply by Z and add the coefficient of Z^(d−1)
in R_(h+j) times λp to get V_(j+1). The source index j≤d−2≤L−2
ensures X weight at most r throughout the base shifts. These
initializations cost at most (d−1)(B+1) products in total.

For each remaining doubling use the old rows simultaneously.

    V'_j = X^h V_j + Σ_{c<d} [Z^c]R_(h+j) V_c.

Since X^h=Z^h, the shifted remainder cancels. Reducing Z^h R_(h+j)
modulo p gives R_(2h+j). All coefficients in the sum are ground-field
scalars. The identity holds also when 2h=N, when the leading
window wraps into the low columns. This costs d products per step.

Only j=L−1 could have leading X weight r+1. This happens only for
d=L, and its base coefficient is λχ^(L−1) at every such anchor.
The choice of scale bounds that coefficient's weight by B−1. The
whole source therefore has weight ≤B+r. All shifted low terms stay
in h+[0,L), and the new leading term stays in the next window or
wraps. No projection or deletion of over-budget terms is used.

For each saved anchor add X^h E₀ to V₀, using one paid X shift.
For the last row add E₀. Compared with the ordinary X construction,
the resulting rows are scaled by λχ^h on A and unchanged elsewhere.
Absorb the pointwise inverse on A into the final low coefficients,
including at h=N. The unsplit final batch costs O(H+√(HD)) and
the argument above proves the claim.

For bounded d, B=O(√D) suffices. If H d²=O(D) and H≥B then
d(B+H)=O(√(HD)). If H<B, the direct twisted bound already suffices,
since H(B+1)² d/D ≤ B(B+1)²/2^B is bounded. Use the lower bound
in [windows.md](windows.md) under the stated density hypothesis.

## A necessary check at full degree

Over F17 take Y⁴=1, X^16=1, χ=Y³, p=Z²−1, L=2. With scale 1,
the column at h=4, j=1 contains Y³ X⁵ of weight four. This is the
budget itself, so the next shift is forbidden. A scale nulling the
top coefficient fixes this script.

Run `python3 -B check_columns.py`. The checker tests the failed
unscaled shift and the scaled replay. It also checks 131 scripts
with 15,154 paid products, including 3,148 column shifts. Every
propagated column is compared against its defining remainder identity
and each final target is checked in the original X coordinates.
