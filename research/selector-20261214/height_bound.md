# A finite height bound for every thirteenth-place slope

Use the [attainment theorem](attainment.md) at h=2. Write R₁₃ for
the highest rate after the first twelve distinct values and U
for the compact search set in that theorem. The height of an odd
rational a/b in lowest terms is max(|a|,b), with b positive.
Use this height for a real rational slope after removing powers
of two. Assign infinite height to irrationals.

**Theorem.** Define the following explicit integers and rational
number, leaving the powers unevaluated.

    L = 2^56,    ℓ = 4^L,    γ = 1/(65536 ℓ),
    D = 2^16 / γ²,    X = L D^(1/γ).

Every thirteenth-place slope has height **less than 2^X**.
For every real slope of height at least 2^X the exponent is
strictly greater than the thirteenth exponent plus γ/8.
For the [finite upper estimates](attainment.md#finite-approximation-and-the-remaining-comparison)

    H_n(r) = max_t S_n(r,t),    A_n = (max_(r∈U) H_n(r))^(1/n),

one also has

    R₁₃ ≤ A_X ≤ 2^(γ/16) R₁₃.                                   (1)

The same construction works with γ replaced by any smaller
positive reciprocal power of two and D,X recomputed. Thus
(1) gives a width for a prescribed error without knowing the
maximizers or waiting for two searches to meet.

This reduces identification to a finite list of rational
candidates. The list is far too large to enumerate in practice.
It neither establishes uniqueness of 31/16 nor gives a
numerical gap to all nonwinners **inside** the list. The key
step is to apply lattice separation to a maximizer of a
**finite** sum. This puts a bound on the width needed before
applying the same test at infinite depth.

## Uniform estimates at finite widths

Set B=24.8228, P=2^44 and λ=15170/611. The [lower bound at
31](effective_delays.md#a-stronger-lower-comparison) gives B<R₁₃.
For every r∈U and j≥1,

    H_j(r) ≤ B^j 2^(j/2048+P).                                   (2)

To prove this, recall that U consists of ±31 and the signed
units r=1+2^c w with w odd and 14≤c<230,000,000, together
with their negatives. It suffices to consider the positive
choice of the initial sign, by exchanging the linear words.
Use the [twelfth comparisons](twelfth_slope.md#uniform-upper-comparison)
at λ, without needing the extra pattern improvement.

First consider w≡3,5 modulo 8, or w≡σ modulo 8 for σ=±1
with d=v₂(w−σ)<2^43. In the first case put d=0 for the
following bound. The [additional bit](tenth_slope.md#an-additional-bit-separates-two-infinite-families)
and [two-shift](tenth_slope.md#two-arbitrary-finite-delays)
certificates give the finite upper bound

    H_j(r) ≤ 2^(128+c+d) λ^j.

Indeed the product in the [column induction](eighth_slope.md#a-quadratic-form-on-the-entire-third-slot)
lies between 2^(−c−d) and one, since there are at most c+d
normalized weights, each at least 1/2. At each ray pair the
integer positive definite matrix has largest eigenvalue at
most 8·10⁷ and smallest at least 1/(8·10⁷) by its determinant.
The rays in [the mesh](check_adaptive.cpp) are p divided by
floor √(10000‖p‖²−8769 p₁p₂), where ‖p‖≥360. They have norm
at most one and include both axes at scale 1/100. Allow 100²
for initial linear evaluations, eight basis choices, the
eigenvalue ratio and a factor two for the
[zero-target bound](neighborhoods.md#two-submultiplicative-bounds).
Their product is below 2^128. The cap on the weighted transfer
contributes λ^j. Since 128+c+d<P and λ/B<2^(1/3072), this
proves (2) here.

For d≥2^43, including equality w=σ with d infinite, split
j into blocks of length 2^43 and at most one shorter block.
On each block r agrees with r₀=1+σ2^c. By submultiplicativity,
the [two-bit guard inequality](attainment.md#a-two-bit-inequality-for-rational-rates)
and R(r₀)≤λ, the cost is at most

    2^((c+12)(j/2^43+1)) λ^j.

Indeed for any rational u of height h with R(u)≤25 the guard
inequality gives H_i(u)≤1024 h R(u)^i. Here h≤2^(c+1).
The displayed estimate implies (2). For ±31 apply the guard
inequality directly at the full width. Using only a limiting
bound in place of (2) would leave the required starting
width unspecified.

We will also use, for all odd units, the estimates

    Σ_t S_j(r,t) ≤ 2^12 (3.105² · 41/8)^j,
    v_j(x) Σ_i v_j(i) ≤ 8 · 20.5^j.                               (3)

The [quadratic bounds](neighborhoods.md#arbitrary-translates-and-rounding)
give Σ v_j≤4(41/8)^j and v_j(x)≤2·4^j by the column-sum norm.
For the linear bound interpolate the two digit images on the
[64 rays](check_sixth_c.py) of radius 360, up to sign. The
[constant checker](check_height_constants.py) verifies a
positive vector f with max f<4 min f and (D₀+D₁)f<3.105 f
for the two raw interpolation matrices. The terminal ray
norm is at most √2·360. Separate convexity and the two axis
starts give Σ W_j ≤ 2√2·4·3.105^j < 16·3.105^j. Summing
over all targets removes the congruence, giving (3).

## Choosing two widths

The sequence A_j is nonincreasing along powers of two and
bounded below by R₁₃. By (2),

    log₂(A_L/R₁₃) ≤ 1/2048 + P/L < 1/16.

Consider the 1/γ consecutive steps from L to X that multiply
the width by D. For some J and M=DJ in this sequence,

    A_J ≤ b 2^(γ/16),    b=A_M ≥ R₁₃.

Otherwise the total logarithmic drop would exceed 1/16.
We do not need to locate the step. Set N=256 J/γ. Splitting
at multiples of J, with the remainder estimated by (2),
gives for r∈U

    H_s(r) ≤ b^s 2^(γs/16+2J)              for every s≥1,
    H_n(r) ≤ b^n 2^(γn/8)                  for every n≥N.          (4)

The empty remainder contributes one. In particular N≥256L
and γN≥256L.

## Counting large targets

For each r∈U and n≥N we claim

    #{t : S_n(r,t) ≥ b^n 2^(−γn)} < 2^(n/4).                    (5)

Use the [nonnegative Fourier transform](neighborhoods.md#two-submultiplicative-bounds)
of f_n with S_n(t)=f_n(t)+f_n(t−r), suppressing r. Otherwise
there are at least 2^(n/4−1) points with f_n≥b^n 2^(−γn−1).

### Extracting balanced bits

Read these points from the low end in blocks of k=4096 bits.
Keep one point per prefix ending at the last complete block,
losing a factor at most 2^k. Work back toward the root.
At each level group parents by s=floor log₂(number of live
children) and the first bit in the block at which their
children differ, using a special marker for a single child.
Trim each parent to 2^s children, preserving the two values
of the differing bit if s>0. Keep the class with the largest
number of leaves after trimming. All children at this step have
equal numbers of descendant leaves by induction. The loss
per level is at most 2(k+1)²<2^26. Thus the log₂ of the
remaining size exceeds

    n/4−1−k−26n/k > .23 n.

That logarithm is the sum of the common s values. At least
.23 n/k blocks therefore have a first differing bit. Take
the earliest such bit, select the L-bit interval starting
there and discard starts in that interval. Repeat, dropping
any final incomplete interval. Each selected interval and
the final fragment remove at most L/k+2 starts. We obtain
at least .23 n/(L+2k)−1 ≥ n/(5L) disjoint intervals.

At a selected block choose a child of either parity at the
distinguished bit with equal probability, fixing one child
per parity at each surviving parent. At all other blocks
use a deterministic surviving child. This defines a law ν
supported on the large f_n values. Given **all** digits
before any selected interval, its first bit is balanced,
since the earlier bits within that block agree.

### Smoothing by signed sums

Let σ=(ν∗ν̃)^{∗ℓ} on the n-bit group, where ν̃ is reflection.
For any selected interval, condition on all lower input
digits of the 2ℓ independent copies. The carry is fixed.
Each L-bit input law has balanced parity. Write Q=2^L.
Such a law is an average of equiprobable pairs of opposite
parity. For its unnormalized probability transform φ,
convexity and permutation of frequencies by each odd
difference give

    Σ_(ξ≠0) |φ(ξ)|^(2ℓ)
        ≤ Σ_(ξ≠0) |cos(πξ/Q)|^(2ℓ)
        ≤ 2 Σ_(i≥1) exp(−4i²) < 1.

Indeed sin(πi/Q)≥2i/Q for 0≤i≤Q/2 and ℓ=Q². Apply Hölder
to the product of the 2ℓ transforms, which can differ under
the conditioning. Fourier inversion bounds every output
atom by 2/Q. This also holds given just the lower output
digits, by averaging.

### Upper and lower estimates

Integrate S_n against σ. Split the words into the selected
intervals and the intervening gaps. For given lower words
and output, the next congruence has a known additive offset.
Bound the remaining high sums uniformly before summing the
current block, as in the [unit proof](unit_pruning.md#counting-large-translates).
A selected interval costs at most

    (2/2^L) Σ_t S_L(r,t) ≤ B^L 2^(−L/160)

by (3). Each gap costs at most (2), regardless of length.
There are at most 2n/L gaps. Consequently

    ∫ S_n dσ ≤ b^n 2^[n(1/2048 + 2P/L − 1/800)]
              < b^n 2^(−n/4096).

On the other hand Jensen on the nonnegative Fourier
coefficients of f_n normalized by f_n(0) gives

    ∫ S_n dσ ≥ ∫ f_n dσ ≥ (∫ f_n dν)^(2ℓ) / f_n(0)^(2ℓ−1)
              ≥ b^n 2^(−5ℓγn).

For the last inequality use the support of ν, f_n(0)≤H_n,
(4) and γn≥1. Since 5ℓγ<1/4096, this contradiction proves (5).

## A finite drop at a separated width

At width n call the lattice of pairs (d,x) with
d−rx≡0 modulo 2^(2n) separated if every nonzero vector
has sup norm at least 2^n/4. We prove for n≥N

    separation implies H_(2n)(r) ≤ b^(2n) 2^(−γn/2).             (6)

Fix a target. Split at n and write q=2^n. For the low digits
set d=I−J and x equal to the quadratic word. The high target
is (target−d+rx)/q modulo q. Differences of pairs giving the
same high target lie in the lattice. Tiling [−q,q) × [0,q)
by squares of side q/4 bounds multiplicity by 32. For a
fixed pair the low mass is at most v_n(x) Σ v_n by
Cauchy–Schwarz, hence at most 8·20.5^n.

For the fewer than 2^(n/4) large high targets use (4).
For the others use the threshold in (5) and bound the
entire low mass by (4). Since 20.5/B<2^(−34/128), this gives

    H_(2n)(r) / b^(2n) ≤ 256 · 2^(−n/64+γn/8) + 2^(−7γn/8)
                        < 2^(−γn/2).

## From a finite maximizer to the height bound

Choose r in U with H_M(r)=b^M. At **every** integer n in
[N,M/2] its lattice fails to be separated. Indeed split M
into at least one block of length 2n and a remainder shorter
than 2n. With (6) on every full block and (4) on the remainder
the logarithmic excess over b^M would be at most

    −γn/2 + 2γn/16 + 2J < 0.

Choose a short nonzero vector at each width. Consecutive
determinants are divisible by 2^(2n) and smaller in absolute
value, so they all vanish. The vectors have one common
primitive direction, say (a,d) with d>0. Both coordinates
are odd since the original coordinates have equal valuations.
The height of u=a/d is less than 2^N. At any tested width
n, cancellation of the integer multiplier of (a,d), of
absolute value below 2^n/4, gives agreement of u and r
modulo 2^n.

Put p=M/2. Then u∈U. Indeed p exceeds 230,000,000, so
membership in E is determined by these bits. If r=±31
then |a∓31d|≤32·2^N<2^p implies u=r. By the guard bound,

    b^p ≤ H_p(r) = H_p(u) ≤ 2^(N+10) R₁₃^p.

The first inequality follows from H_M(r)≤H_p(r)².
Our choice of D gives N+10≤γp/16, hence b≤2^(γ/16)R₁₃.
Since A_X≤A_M this proves (1).

Finally any r∈U with R(r)≥R₁₃ 2^(−γ/8) has no separated
width n≥N, by (6) and R(r)≤H_(2n)(r)^(1/(2n)). The same
direction argument now runs to infinity, forcing r=u
exactly and giving height less than 2^N≤2^X. For slopes
outside U and the first twelve, the [effective](effective_delays.md)
and [restricted](thirteenth_slope.md) gaps exceed γ/8.
The earlier twelve all have height at most 65. This proves
the full assertion. Here γ≤2⁻¹⁶/4^L ensures
γ/8 < log₂(1+10⁻⁸).

## Reproduction

Use the prior [twelfth certificates](twelfth_slope.md#reproduction-and-handoff)
and the [attainment inputs](attainment.md). The following
additional checks do not construct integers of size 2^X.

```sh
python3 -B check_neighborhoods.py
python3 -B check_twelfth_gap.py
python3 -B check_height_constants.py
python3 -B check_height_examples.py
```

The [rational checks](check_height_constants.py) use γℓ and
the scaled ratios γN/J and γ²M/J. The [toy examples](check_height_examples.py)
exercise conditional smoothing on 93 selected intervals with
655 prefix bounds, and check 2,192 lattice splits. They do
not enumerate the candidate list.
