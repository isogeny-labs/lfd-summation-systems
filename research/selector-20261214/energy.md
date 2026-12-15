# Fourier energy in every arithmetic progression

Assume h>1 and keep [the coefficient measure](singular.md), its
weighted image μ on the logarithmic circle and the real periodic
factor F. Let λ be the section growth rate. There is a positive
definite quadratic form R on rows such that

    Σ_{i=0,1} R(ℓ A_i) = λ₂ R(ℓ).

Put ρ=λ₂/λ² and β=log₂(2ρ).

**Theorem.** We have 0<β<1. For every fixed modulus m≥1 and
every residue r, as N tends to infinity,

    E(N) = Σ_{1≤k≤N} |μ̂(k)|² ≍ N^β,
    Σ_{1≤k≤N, k≡r mod m} |μ̂(k)|² = E(N)/m + o(N^β).

Both conclusions hold also with |μ̂(k)|² replaced by
exp(2π²k/log 2)|F̂(k)|² and exponent β replaced by β+2α−1.
The exponential weight removes the decay from the gamma factor.
No equidistribution of the unweighted, exponentially small
harmonics is implied. The h=1 constant profile is excluded.

## A probability law for squared masses

Apply Brouwer's theorem on positive semidefinite matrices of trace one
to S ↦ Σ_i A_i S A_iᵀ normalized by trace. The trace is positive by
invertibility. At a fixed point the null rows of R(ℓ)=ℓ S ℓᵀ form
an invariant subspace and hence are zero. This gives λ₂>0, unique
by comparing any two such forms up to constants and iterating.

For any starting row define a second path law by the cylinder masses

    π'_ℓ(v) = R(ℓ A_v)/(λ₂^n R(ℓ)),   n=|v|.

It is consistent. By equivalence of the norms D and √R, uniformly
in the initial row and the word,

    π_ℓ(v)² ≍ ρ^n π'_ℓ(v).

In particular Σ_{|v|=n} π_ℓ(v)² ≍ ρ^n. The original probabilities
are bounded above by (1−η)^n, so ρ<1. For a fixed block length
with no uniform row, compactness gives an infimum of the sum of
squares strictly greater than 2^(−block length). Iterating the
lower bound by conditioning proves ρ>1/2.

We need the second path law to have the same singularity properties.
Here are the details that change in the [cylinder](singular.md) and
[rotation](period.md) proofs.

* The transition probabilities are positive and bounded away from
  zero and one. A uniform row at all levels would have constant √R
  along its orbit under the matrices √(2/λ₂) A_i. The same
  finite-orbit contradiction using the rank-one limit applies.
  The resulting strict block bound on the square-root sums proves
  singularity for every initial row.
* For R-unit rows the sum of absolute differences of level-n
  probabilities is at most 2√R(ℓ−ℓ') by factoring the difference
  of squares and applying Cauchy–Schwarz and the transfer identity.
  One can use either sign. This gives the same uniform continuity
  in the doubling argument. All laws are dominated by one fixed
  finite sum of basis laws up to a constant, by expanding the
  initial row in a basis and applying Cauchy–Schwarz.
* The common projective contraction depends only on the matrices.
  Therefore the Fourier decay argument at non-dyadic frequencies,
  and then singularity under irrational affine changes of variable,
  apply verbatim with these bounds.

Let ξ be the image of π' starting at ℓ_1 under x ↦ log₂(1+x)
on [0,1]. As for μ, its translates by distinct rational angles
modulo one are mutually singular.

## Squared masses after the change of variables

Write I_j for equal bins of width 1/L, with L=2^n, on the circle.
Take σ a translate of μ and ξ_σ the corresponding translate of ξ.
Then

    Σ_j σ(I_j)² ≍ ρ^n,
    σ(I_j)² ≤ C ρ^n ξ_σ(I_j^*),

where the star means a fixed number of adjacent bins added on both
sides. The logarithmic map on the unit interval has derivative
bounded above and away from zero, and the extra weight in μ is
bounded above and below. Each bin meets only boundedly many images
of depth-n cylinders, which are themselves contained in the enlarged
bin. Apply Cauchy–Schwarz and the squared-cylinder estimate. The
reverse finite-overlap comparison gives the lower bound for the
sum. A pointwise lower bound in the unexpanded bins is unnecessary.

For two distinct rational translates σ,σ' and any fixed shift j
in bin units, with indices modulo L,

    Σ_i σ(I_i) σ'(I_(i+j)) = o(ρ^n).

Indeed choose disjoint compact sets carrying all but ε of the two
auxiliary probabilities. Once the enlarged shifted bins are
smaller than their separation, at least one enlarged bin misses
its corresponding compact set. Split according to which one misses.
Bounded overlap and Cauchy–Schwarz give O(√ε ρ^n). For arbitrary
shifts the uniform bound O(ρ^n) follows without separation.

## Sharp cutoffs

The Fejér kernel with triangular frequency weights (1−|k|/L)_+
is at most C L/(1+L dist(x,ℤ))² and at least cL for distances
at most 1/(2L). Integrating against pairs of points of μ and using
the bin estimates gives a weighted energy comparable to Lρ^n.
For the lower bound take pairs in the same bin at level n+1.
For the upper bound group pairs by bin displacement and sum the
inverse-square majorant. Removing the constant term and pairing
opposite frequencies proves the required lower bound. For an
arbitrary interval of J consecutive frequencies, a translated
triangle at a dyadic scale comparable to 4J majorizes its indicator
up to a constant. Modulation leaves the kernel modulus unchanged.
Thus the energy on every such interval is O(J^β). This proves
the upper bound for E(N), with all N covered by dyadic comparison.

For any smooth compactly supported function φ, the kernel with
Fourier weights φ(k/N) is O_φ(N/(1+N dist(x,ℤ))²) by two finite
differences. Use L≤N<2L. Integrating against two distinct translates,
the fixed displacement bounds give o(N^β) for each of finitely
many displacements, and the uniform estimate bounds the remaining
tail by O(N^β) times a summable tail. Consequently for every
nonintegral rational angle t,

    Σ_k φ(k/N) exp(2πikt) |μ̂(k)|² = o(N^β).

Approximate the positive-frequency cutoff by a smooth function
between zero and one agreeing with it outside endpoint bands of
width δN. The error is O((δN+1)^β) by the uniform interval bound.
Let N increase, then δ decrease. Discrete Fourier inversion on
residues gives the share 1/m. Negative frequencies follow by
conjugation.

Finally the [gamma formula](singular.md) and Stirling give the
compensated harmonic energy per positive k as a positive constant
times k^(2α−1)|μ̂(−k)|² times 1+o(1). Summation by parts preserves
the little-oh residue errors with exponent increased by 2α−1.
For the matching lower bound discard frequencies below δN for
a sufficiently small fixed δ, using E(δN)=O((δN)^β).

## Reproduction

For h=2, R(x,y)=x²+y²+(5−√17)xy/2 and λ₂=1+√17 by substitution.
Run `node check_energy.cjs`. The test checks 11,253 rows exactly
in the real quadratic field, and 1,050 finite progression identities
by reducing integer coefficient arrays at primitive dyadic roots
of unity. The finite arrays use binary polynomial prefixes. They
test the projection algebra and do not approximate the irrational
Fourier phases of the limiting measure or bound the little-oh error.
