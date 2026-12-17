# A uniform exponent jump and the width of the slow directions

Assume even h≥2. Use s=1−β, the strip maxima C_n(a), the
concentration exponent d(a), the optimal value D_* and the
partial transforms F_X from [the optimization proof](optimal_decay.md).
Let R be the nonempty finite set of minimizers in [1,2] from the
[endpoint theorem](endpoint_decay.md), and Δ(a)=dist(a,R).

**Theorem.** For some ε>0 depending on h and every a∈[1,2],

    C_n(a) ≤ C 2^(−nD_*) (1+2^n Δ(a))^(−ε).                 (1)

In particular d(a)≥D_*+ε for every a outside R. Each rational
r∈[1,2] also has its own positive jump above D_r on a punctured
neighborhood. For X>0 and N=2^n we have

    F_X(Na/log 2) ≤ C_X N^(s−D_*) (1+N Δ(a))^(−ε).           (2)

Thus for any fixed positive fraction of the critical scale,
all directions at which the partial transform reaches that
fraction lie within O(1/N) of the finite set. Conversely,
throughout sufficiently small neighborhoods of radius c_X/N
about those points we have F_X(Na/log 2) ≍_X N^(s−D_*).
The common gap concerns the complement of the minimizing set.
It does not give a common jump size at all other rational slopes.

## Counting centers with nearly maximal mass

Fix a rational r=p/q in [1,2] and put D=D_r. Let ω be the law
of q(U−V)−pX₀ modulo one from [the endpoint proof](endpoint_decay.md).
Take A≥max(3q,2(2q+p)). For a fixed sufficiently large constant K
write

    f_n(y)=K 2^(nD) ω(B(y,A 2^(−n))),           n≥1.

These functions are continuous since ω has no atoms. They are
uniformly bounded above by some M≥1 by the translated tent bound.
They satisfy

    f_(n+m)(y) ≤ f_n(y) f_m(T^n y),             n,m≥1,

where T is doubling. In fact every length-n prefix box meeting
the finer event lies entirely in the first window since its
diameter in the linear form is at most (2q+p)2^(−n), and
A 2^(−m)≤A/2. The conditional tail must meet the second window
after doubling n times. Stationary row domination costs a fixed
factor absorbed by K.

For every α>0 there is γ>0 such that for all sufficiently large n
at most 2^(αn) depth-n dyadic cells contain a point with

    f_n(y) ≥ 2^(−γn).                                         (3)

We count half-open cells on the circle, using terminating digits
at dyadic points. Counting closed cells changes only a constant
factor, absorbed by starting with a smaller α.

Suppose otherwise. There are increasing n with more than 2^(αn)
cells containing a point with f_n≥2^(−o(n)), where the loss is
uniform along the selected sequence (take γ tending to zero).
Fix c=1/(2M). For any fixed block length l, mark all starting
positions 0≤i≤n−l with f_l(T^i y)<c. Choose disjoint marked
blocks greedily from left to right. If there are b chosen blocks,
submultiplicativity gives f_n(y)≤M^(b+1)c^b=M 2^(−b), accounting
for the gaps. Hence b=o(n), and there are at most lb=o(n)
marked starts. This holds uniformly for the selected points.

The compact forward invariant set S on which f_l(T^i y)≥c
for all i≥0,l≥1 is empty or has topological entropy zero by
[the convolution argument](endpoint_decay.md). Fix a large
block length L so that fewer than 2^(αL/2) closed depth-L
cells meet S. Indeed an L-step Bowen ball of fixed small radius
meets only a bounded number of these cells, and the covering
numbers grow subexponentially. There is a finite list of the
constraints defining S such that every other closed L-cell
is disjoint from their intersection. This follows by compactness,
including if S is empty.

Partition the first n digits of any selected point into successive
L-blocks and a final shorter remainder. Every block outside the
list of cells meeting S forces a marked start at one of the fixed
offsets and lengths from the finite constraints, except for O(1)
blocks near the end. There are only o(n) such exceptional blocks.
The choices of their positions and contents cost 2^o(n) by the
binomial bound for a vanishing proportion, since L is fixed.
All other blocks give at most 2^(αn/2) possibilities together,
and the remainder costs at most 2^L. This contradicts the number
of cells and proves (3).

## Perturbations on two different scales

Write a=r+b 2^(−k) with 1≤|b|≤2, k large. We strengthen the
[endpoint perturbation estimate](endpoint_decay.md) to

    C_(k+m)(a) ≤ C 2^(−(k+m)D) 2^(−γ₀ m),      1≤m≤k,         (4)

with constants allowed to depend on r. Let B=2^k and take any
window of radius 2^(−k−m) centered at t. Keep the length-k
prefix triples I,J,K₀ meeting it. Each such prefix box lies in
the width-7/B rational window, just as in the endpoint proof.
Give these triples weight B^D times their stationary probabilities
and project to centers y=qBt+qbK₀/B modulo one.

The resulting measure σ has mass O(1). The same prefix calculation
as in the endpoint proof gives, uniformly for l≤k,

    σ(depth-l cell) ≤ C 2^(−κl),          κ=log₂(9/4)−D>0.

Explicitly, a fixed l-digit third prefix permits boundedly many
first-minus-second differences. Their combined probability times
the third mass is O((4/9)^l). The remaining conditional rational
strip costs O(2^(−(k−l)D)). Each center cell lifts to boundedly
many third-prefix cells by 1≤|b|≤2.

After multiplying the original event by qB, its remaining
conditional tails must satisfy the mod-one window around y of
radius q 2^(−m)+2q/B≤A 2^(−m). Stationary domination thus bounds
the original probability by

    C 2^(−(k+m)D) ∫ f_m(y) dσ(y).

Apply (3) with α=κ/2. The high cells have σ mass O(2^(−κm/2)).
On the complement f_m≤2^(−γm). This proves (4) with
γ₀=min(κ/2,γ), increasing the constant for small m.

## Uniformity and angular scale

For n≤k, direct comparison with r gives C_n(a)≤C 2^(−nD).
For k<n≤2k use (4). For n>2k repeat blocks of length 2k using
the [submultiplicative bound](optimal_decay.md) with constant K₁.
For large k, K₁ C_(2k)(a)≤2^(−2kD) 2^(−γ₀k/2).
Bound the remainder of length below 2k by C times its unperturbed
exponential using the first two cases. Since k⌊n/(2k)⌋≥n/4
for n≥2k, these estimates give, on a full neighborhood of r,

    C_n(a) ≤ C_r 2^(−nD) (1+2^n |a−r|)^(−γ₀/8).

This includes r by the rational estimate. It gives the asserted
strict exponent jump at that r. Apply the bound at each of the
finitely many minimizers. On the compact remainder d>D_*,
so a finite cover by strict contracting blocks as in the
optimization proof gives C_n≤C 2^(−n(D_*+ε)) there for some
ε>0. Decrease ε to cover all the neighborhoods and to satisfy
D_*+ε<1. This proves (1) and gives the common exponent jump.

## The Fourier estimate and a matching core

By the [physical measure comparison](energy_period.md), for
0<u≤1 the bound for M(B(a/log 2,u)) is

    C u^D_* (1+Δ(a)/u)^(−ε).

Indeed the comparison uses strip radii only a fixed multiple
of u, and one can round to dyadic radii at constant cost.
Scale by N and apply [the Fourier shell bound](optimal_decay.md).
For radii 1≤R₀≤N at center Na/log 2 the physical mass is at most

    C N^(s−D_*) R₀^D_* (1+N Δ(a)/R₀)^(−ε).

Pulling out (1+N Δ(a))^(−ε) loses at most R₀^ε.
After division by R₀ the dyadic shell sum converges since
D_*+ε<1. The unit ball obeys the same bound at R₀=1. The
remaining large shells cost O(N^(s−1)), also within (2).

Conversely, [the triangular test](optimal_decay.md) bounds
F_X(ξ) from below by a positive constant times M(B(ξ,r_X))
for fixed r_X>0. If NΔ(a)/log 2≤r_X/2, this ball contains
the ball of radius r_X/2 about the corresponding minimizing
ray. Its mass is comparable to N^(s−D_*) by the rational
power law and dyadic scaling, uniformly over the finite set.
This proves the matching core assertion.

## Reproduction

Run `node check_peak_isolation.cjs`. On all binary words through
length ten, the test compares greedy packing with an independent
dynamic optimum using the submultiplicative example 2 raised to
minus the number of digit changes. It verifies 16,388 word splits
and 18,434 packings. As a separate finite entropy check it verifies
263,338 block entropy bounds by integer powers, including every
nonempty subset of binary words at lengths through four. For
periodically continued words these follow from the entropy cover
inequality since every bit occurs in the same number of cyclic
windows. The proof above counts forbidden blocks directly. Neither
finite check estimates the size of the exponent jump.
