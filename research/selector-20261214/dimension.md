# Exact dimension of the limiting coefficient measure

Use [the row process](singular.md) and logarithms base two in
this note. For every starting row, the conditional measure π_ℓ
has the same almost-sure local dimension Δ_h. The same holds for
ν on the positive half-line and for its [weighted logarithmic
image](period.md) μ. This also gives their Hausdorff dimension,
meaning the infimum of dimensions of sets carrying full measure.
The support itself contains intervals.

Let K act on continuous functions on dual projective space by

    Kf(ℓ) = Σ_{i=0,1} p_i(ℓ) f(ℓ A_i),
    p_i(ℓ) = D(ℓ A_i)/(λ D(ℓ)).

**Theorem.** There is a unique stationary probability σ, and

    Δ_h = ∫ [−Σ_i p_i log₂ p_i] dσ.

We have Δ_1=1 and 0<Δ_h<1 for h>1. In particular,

    0.882 < Δ_2 < 0.994.

## Convergence and entropy

The [norm transfer proof](multiplier.md) works on rows with
harmonic norm D. The dual common contraction was checked in
[the Fourier argument](period.md). To see equicontinuity directly,
lift Lipschitz f to the homogeneous function D(ℓ)f([ℓ]), set to
zero at zero. This lift is Lipschitz by comparing normalized
representatives and using the triangle inequality for D. In
iterating, differences are bounded by its Lipschitz constant times

    λ^(−n) Σ_{|v|=n} D((ℓ−ℓ')A_v) = D(ℓ−ℓ').

Consequently the same maximum and minimum argument gives uniform
convergence of K^n f to a constant. Uniform approximation extends
this to continuous f. The limiting positive normalized linear
functional represents a probability σ by the Riesz representation
theorem. It is invariant, and every invariant probability has
these same integrals by uniform convergence.

Write H for the binary entropy function of the two transitions
and X_j for the projective row after j steps. To justify the law
of large numbers from every start, take any continuous f. For
fixed m the function f−K^m f equals (I−K)g with
g=Σ_{j<m} K^j f. Its averages on a path tend almost surely to
zero by telescoping and the bounded martingale differences
g(X_{j+1})−Kg(X_j). Here bounded martingale differences have
vanishing averages by the second moment bound on square-index
subsequences, Borel–Cantelli and interpolation between squares.
Take the countable intersection over m, then use uniform
convergence of K^m f. This applies in particular to H.

The negative logarithm of the realized transition probability
minus H(X_j) is also a bounded martingale difference since
η≤p_i≤1−η. Thus at almost every point, the negative log mass of
its length-n cylinder divided by n tends to Δ_h. This number is
positive by the same bounds. It is one for h=1. If it were one
for h>1, both probabilities would equal one half on the support
of σ by continuity. That support is forward invariant under both
maps by positivity and stationarity. A row there would split
uniformly at all depths, excluded by [the singularity proof](singular.md).

For Euclidean balls the same dimension follows because terminal
runs of equal digits have length O(log n) almost surely. Indeed
the probability of at least j equal final digits is at most
2(1−η)^j, so take a sufficiently large multiple of log n and use
Borel–Cantelli. Neighboring cylinders then share all but O(log n)
digits and have log masses differing by O(log n). The ball of
radius 2^(−n) contains the current interval and meets at most its
two neighbors apart from endpoints. Interpolating radii gives
the claimed local limit. Unit boundaries have no mass. Positive
rescalings, bounded positive weights on [1,2) and the local
bi-Lipschitz logarithm preserve it.

For clarity, the Hausdorff upper bound follows by covering paths
whose cylinder masses are eventually at least 2^(−n(Δ_h+ε)).
At each level there are at most 2^(n(Δ_h+ε)) such cylinders.
For the lower bound restrict to a positive-measure subset with
a common threshold below which ball masses at its points are
bounded by radius to the power Δ_h−ε. Any cover by small sets
can be replaced by balls centered on this subset of at most
twice the diameters. Summing their masses proves the lower bound.
Send ε to zero.

## Certified bounds from finite words

For q>0 put

    P(q) = lim_n (1/n) log₂ Σ_{|v|=n} ‖A_v‖₁^q,

using the induced column norm. The limit exists by submultiplicativity
and is finite by invertibility. For any fixed u with coefficient
norm one the sum over ‖A_v u‖₁^q is bounded above by the operator
sum. Conversely the operator sum is bounded above by the sum of
the h coordinate-vector tests. In particular P(1)=log₂ λ by
[the endpoint bounds](endpoint.md).

Define S_n(q,u)=Σ_{|v|=n} ‖A_v u‖₁^q. Uniform inequalities
S_(n+1)≤a S_n or S_(n+1)≥a S_n at one finite n imply respectively
P(q)≤log₂ a or P(q)≥log₂ a. Indeed apply the same positive
summation operator repeatedly, then evaluate on a basis.

For a fixed initial row the sum of q-th powers of cylinder
probabilities is at most C_q λ^(−nq) Σ ‖A_v‖₁^q by norm
equivalence. Shannon entropy divided by n tends to Δ_h by the
chain rule and uniform convergence above. Comparing it with
Rényi entropies via Jensen gives

    Δ_h ≥ (q log₂ λ−P(q))/(q−1)   for q>1,
    Δ_h ≤ (P(q)−q log₂ λ)/(1−q)   for 0<q<1.

These bounds with exact pressures converge to Δ_h as q approaches
one. Indeed let M_n(q) be the supremum of the sum of q-th powers
of cylinder probabilities over starting rows. It is submultiplicative
by conditioning. Testing a fixed dual basis gives the reverse
operator comparison up to a constant independent of n, hence
P(q)−q log₂ λ=inf_n (1/n)log₂ M_n(q). At a fixed n the first
order Taylor formula for log₂ of the sum at q=1 has derivative
minus the block entropy, uniformly in the starting row by compactness
and positivity. The supremum selects the minimum entropy on the
right and maximum on the left, to first order. Their per-symbol
values converge to Δ_h by the chain rule. Combining the fixed-n
upper bound on pressure with Jensen and then increasing n proves
both limits.

## The h=2 certificate

For the column (x,y), the two images are (x,x−2y) and (y−2x,y).
By reversal and homogeneity it suffices to test (32768,t) with
−32768≤t≤32768. [The interval verifier](check_dimension.cjs)
bisects this continuous interval. On each subinterval every
coordinate after a fixed word is affine in t. Bound its absolute
value below by zero if it changes sign and otherwise by its smaller
endpoint magnitude. Bound the norm above by its larger endpoint
norm using convexity. Integer square roots with denominator 256
give outward bounds checked by squared integer comparisons.

On 1,033 subintervals through depth 11 these tests certify

    S_10(1/2,u) ≤ (62/25) S_9(1/2,u),
    S_10(1,u)   ≥ (309/100) S_9(1,u),
    S_10(3/2,u) ≤ 4 S_9(3/2,u).

Therefore 3 log₂(309/100)−4 ≤ Δ_2 ≤ 2 log₂(62/25)−log₂(309/100).
The verifier checks the stated decimal enclosure by integer powers.
Run `node check_dimension.cjs`. The enclosure covers the dimension
of the limiting measure, not an estimate of the support dimension.
