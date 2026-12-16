# An obstruction for the linked comparison at 1

The [ninth theorem](ninth_slope.md) uses the six-change
weights W of [the linked verifier](check_linked_quadratic.cpp).
It allows both values of each of b,z at each state. This
relaxation has a growth rate **strictly above 2061/83**.
Since the [tenth comparison](tenth_slope.md) gives
R(9)<1912/77<2061/83, these weights cannot prove tenth
place by the same unrestricted inequalities. Increasing
the delay cutoff D≥7, refining the rays or changing the
candidate matrices cannot remove this obstruction.

This is a statement about an upper-bound method. The
auxiliary process below need not occur at any actual slope.

## A closed set of transitions

Use the [state and digit rules](eighth_slope.md#a-matrix-comparison-for-every-finite-delay-at-1)
with L=6. At general D the low block has length D−6 and
n=2^(D−6) is even. Fix a=e=0 and take b=z=0. For
u in {0,1}, 0≤h<32 and ℓ in {0,1}, sum the four branches
indexed by i,k in {0,1}. In the original column coordinates
the weighted operator B takes each branch to

    j = (u+i+k) mod 2,    v = (u−i+j+k)/2,
    t = 2h+(ℓ xor k),     (u′,h′,ℓ′) = (v,t mod 32,k),
    (X′,Y′,Z′) = (A_i X,A_j Y,A_k Z),    weight = W[t]/W[0].

The even numerator of v is in [−1,3], so v is 0 or 1.
The incoming high digit is zero at the low end, and a′=e′=0.
The departing pattern is zero. No D remains in this system.

Internally, complementing i,j,k sends (u,h,ℓ) to
(1−u,h,1−ℓ) and swaps both coordinates in each column.
It sends v to 1−v and preserves t. This symmetry acts within
the restriction. It differs from the complement used to
compress the full linked table. As in the earlier comparisons,
coordinates X,JY,Z also allow exchange of the first two slots,
since replacing (i,j) by (1−j,1−i) keeps j−i fixed.

## A continuous lower certificate

Construct a positive table f of quadratic forms in Z with
piecewise bilinear extension in the linear columns. Use the
[column comparison](fifth_slope.md#two-close-candidates) with
square radius m=96. There are 384 rays, and adding both
inverse images gives 940 directions. The packed index
c=2h+ℓ stores u=0. In the other half, the code 127−c refers
to its complement at u=1. For stored u=0 the branch i=1 has
v=0, while i=0 has v=k. The [state test](check_close_states.py)
compares the weights against the original file and checks
all 512 transitions, including both symmetries.

The [verifier](check_close.cpp) checks positive definiteness
of every base form. At every refined pair and stored state
it then checks

    83 Bf − 2061 f ≻ 0.

There are 64·940·941/2 = 28,305,280 checks. In computing Bf,
sum over i separately at each k, substitute A_k, multiply by
W[t] and divide by W[0] with signed truncation toward zero.
Subtract 2I for each k. The error matrix before subtraction
has absolute row sums below two. Thus the rounded result is
a lower estimate in the positive semidefinite order. The
**exact** difference is bilinear on each refined product cone,
so the boundary tests prove the inequality everywhere off
zero. No continuity of rounded expressions is needed.

At coefficient scale S=10⁸ the entries before weighting are
at most 128m²S per k in absolute value. Products with W[t]
use signed 128 bits and have magnitude below 2⁷⁰. The
rounded sum is bounded by 256m²S+4, so the final entries
are bounded by 4·2061m²S+83(256m²S+4) < 2⁵⁵.
Determinants use signed 128 bits.

The candidate search uses 48 ordinary steps, one 20-step
block with a fixed matrix correction, then six two-step blocks
with a fresh correction for each. The [matrix correction
bounds](tenth_slope.md#matrix-corrections-at-9) still hold
with 257 instead of 256 for the image bound in units of m²S.
The downward adjustment contributes at most four units per
entry. Only the independent integer comparison certifies f.

## Why this blocks every upper mesh with these choices

Let F₀=‖X‖₂‖Y‖₂‖Z‖₂² at every state and F_j=B^j F₀.
The lower certificate is continuous on normalized triples.
By compactness there are constants C>0 and β>2061/83 such
that F₀≥C f and Bf≥β f. Positivity gives F_j≥C β^j f
for every j.

Suppose a finite upper mesh on nonzero rays with positive
definite matrices H satisfied the linked inequalities at
rate ρ≤2061/83. Restrict to the choices above. On its rays
there is a common constant K with F₀≤K ZᵀH Z. Each F_j
is separately even, convex and homogeneous of degree one
in each linear slot, being a positive sum of products of
norms. Nonnegative interpolation of the transformed linear
columns therefore bounds F_j from above using values on the
upper mesh. The restricted inequalities now give
F_j≤Kρ^j ZᵀH Z by induction. At any fixed upper ray pair
and nonzero Z this contradicts the lower estimate as j grows.
The two meshes need not agree.

For an actual finite c>D, the bit inserted at position c−1
on the first step is y₀ xor k. After c−D shifts this bit
is at position D. The two choices of k cannot both have
b=0 at that time. Thus the lower process is available to the
unrestricted inequalities but does not give a lower bound for
the true slope rate.

## A test for replacement weights

The obstruction also excludes some different weights and
longer windows. Let L≥6, D>L, and give a pattern t of L bits
positive normalized weight V[t]/V[0]. Consider the directed
graph on histories h of L−1 bits. For each δ in {0,1} set
t=2h+δ, h′=t mod 2^(L−1). Put

    η = (1912/77)/(2061/83) = 158696/158697.

If positive numbers H(h) satisfy, on every edge,

    V[t]/V[0] ≥ η (W[t mod 64]/W[0]) H(h)/H(h′),

the new unrestricted comparison still cannot certify R(9)
as a strict upper threshold. Indeed project h to its low
five bits and multiply f by H(h). Its growth factor is at
least ηβ>1912/77. This includes the direct pointwise test
H=1 and any telescoping change at η=1.

Equivalently, divide the left side by η W[t mod 64]/W[0].
All directed cycle products of these ratios must be at least
one for the displayed condition to hold. Necessity follows
by multiplication. For sufficiency take H(h) as the least
product along paths from h to the all-zero history, including
the empty path at zero. Such a path exists by appending zeros,
and removing a cycle never increases the product. A simple
path realizes the minimum, and prefixing an edge proves the
condition. A cycle product below one escapes this particular
test. It need not give a successful upper bound.

The Python check uses exact fractions to test the original
weights and a seven-change example. Take H(h)=100000+(h mod 32)
and round W[t mod 64] H(h)/H(h′) to the nearest integer. These
weights are in [9500000,10000000]. They fail the pointwise
comparison at t=1 but pass the cycle test. Reducing the all-ones
weight by 1% and rounding gives a failing self-loop.

## Why more high bits alone cannot finish the comparison

The [additional bit theorem](tenth_slope.md#an-additional-bit-separates-two-infinite-families)
uses a different list of 64 weights U. Direct integer
comparison gives U[0]=W[0] and U[t]≥W[t] for every t.
Thus whenever the closed subsystem above persists, its
lower bound persists too.

For the two stored low bits of y, this yields a sharp
distinction between the four odd classes modulo 8 for this
method. The upper test succeeds at 3 and 5. At **1 and 7**
even a change of mesh or of all trial matrices cannot make
the analogous test succeed with U and unrestricted b. Here
the obstruction is for the comparison that takes the low
and high predictions independently, including when the
actual windows would overlap.

More generally, store the low s≥1 bits of y and allow
either value of its next bit before branching on i,k.
Write ε=1 or −1 and suppose w≡ε modulo 2^(s+1). Set
d=(1−ε)/2. At every step use

    y ≡ −d mod 2^(s+1).

This fixes the stored bits and the free prediction. Since

    −d + ε k = 2(−d) + (k xor d),

dropping the low bit reproduces −d modulo 2^s for **both**
branches. The next free prediction can be chosen anew.
Here w₁=d, so e=0 and the incoming top bit xor w₁ equals k.
All other transitions on the subsystem are unchanged.
In particular s=2 gives the two excluded classes above.
For w=±1 the same high choice even works with exact y=−d.

These are exactly the two congruences giving a common
fixed high state with one prediction for both branches.
Put M=2^(s+1) and let Y represent the s+1 chosen bits.
The k=0 condition floor(Y/2)≡Y modulo M/2 forces
Y+(Y mod 2)≡0 modulo M. Thus Y is 0 or M−1. For Y=0
the k=1 condition forces w≡1 modulo M. For Y=M−1 it
forces w≡−1 modulo M. The finite checker enumerates all
pairs Y,w for 1≤s≤8. This converse concerns the fixed
state only. Other invariant sets could exist.

A finite lookahead of the low register also permits this
restriction if it does not link the low and high windows.
For example, store J extra digits starting at position D
and guess the bit at D+J. Take all J+1 digits zero. For
c≥D+J+7 the six highest bits specifying h,ℓ can be chosen
independently of those zeros. Each step produces the
required next J zeros. Thus, for any fixed s,J, the lower
bound applies at arbitrarily large finite c with U or W.
This argument also applies to the cycle criterion above
when the corresponding histories fit independently.

The [one-step checks](check_close_states.py) reconstruct
46,080 examples for both signs with s in {1,2,3,8,32} and
J in {0,1,6}. The freedom to choose a new high or low
prediction is essential. Consecutive one-step witnesses
need not form a single trajectory at a fixed finite delay.

## A replacement that handles constant b

For L=6 replace W[t] by V[t]=floor(999 W[t]/1000) for odd
t and keep the even weights. This discounts the newest change.
The minimum is 9,639,806 and V[0]=10⁷. The loop at t=63
fails the cycle criterion since 999/1000<η.

With these weights the linked operator restricted to **constant
b** has rate at most 248301/10000, even with z unrestricted.
For b=0 start with a=0, u in {0,1,2} and both e,ℓ free.
Use the same j and v as above. Now

    t = 2h+(k xor e xor ℓ),     h′ = t mod 32,
    e′ = z xor (e k),           ℓ′ = e xor k.

The even numerator of v is in [−1,4], so the 384 states
are closed. This includes the whole obstructing subsystem.

Use the [quadratic upper test](eighth_slope.md#a-quadratic-form-on-the-entire-third-slot)
on 96 rays in each linear slot. For each state, unordered
ray pair and z, the [integer check](check_constant.cpp) proves

    104 Σ_(i,k) V[t] A_kᵀ (P_(i,1−j) H_child) A_k
        ≺ 2583 floor(10⁷·248301·104/(10000·2583)) H_parent.

Here P interpolates in the two linear slots. Rounding the
right side down strengthens the comparison. All weights
and the adjusted denominator are at most 10⁷, so the
[upward rounding and overflow estimates](eighth_slope.md#exact-arithmetic)
hold unchanged. Generate a candidate by 64 sweeps starting
at the same metric as in the eighth proof, then normalize
to scale 4·10⁷ and truncate. All 384·4656 base matrices
were positive definite. All **3,575,808** comparisons passed.

From any initial state, six b=0 steps clear a. Thereafter
u′≤floor((u+2)/2), so the excess over 2, initially at most
n−1, disappears in at most D−6 more steps. This finite
prefix costs a constant for each fixed D. Complementing
(a,u,ℓ) to (63−a,n+1−u,1−ℓ) and z to z xor e gives the
same result for b=1. These arguments give no estimate at
this threshold for arbitrary switching of b.

## A bound for actual paths

Take r=1+2^c w with odd 2-adic w and finite c>D≥7. Write
d=c−D. For each target T fix a single starting decomposition
T=s+t+2^c y with s=0 and 0≤t<2^c. Track the original bits
without complementing states. Write b_j for bit D of the
current t at step j, starting at j=0. With k_j bit j of K
the update inserts the low bit of y_j+w k_j at position
c−1 of t and shifts the old t down. It sets y_(j+1) to
(y_j+w k_j minus that bit)/2, starting from y₀=y.

The inserted bits in order are exactly the low bits of y+wK,
by summing these updates with weights 2^j. Thus b_(j+d)
equals bit j of y+wK. For a word of length N≥d, fixing the
b word fixes K modulo 2^(N−d) since w is odd. There are at
most 2^d choices of K per word, also for N<d.

Fix any deterministic rule predicting the next b from its
past, possibly depending on T and N. The error word recovers
the b word recursively. Hence at most

    2 Σ_(j≤N/10) binom(N,j) ≤ 2 [(10/9) 9^(1/10)]^N

words have at most N/10 mistakes or at most N/10 correct
predictions. Evaluate the binomial sum at 1/9 to get the
inequality. Using the previous bit as prediction from the
second bit onward, and allowing either first bit, gives
the same estimate with factor 4 for at most N/10 changes
or at most N/10 repetitions between consecutive bits.

To bound the [actual sum](reverse.md#reduction-to-four-upper-bounds)
on these paths, use the quartic on **rows**

    P(x,y) = 30(x⁴+y⁴)+13xy(x²+y²)+23x²y².
    169P − 10 [P(x+y,−2y)+P(−2x,x+y)]
        = 50(x⁴+y⁴)+37xy(x²+y²)+7x²y² ≥ 0.

Indeed |xy|(x²+y²)≤x⁴+y⁴, which also gives P≥17(x⁴+y⁴).
Iterate from the two basis rows and bound the square of
the sum of four squared entries by four times the sum of
their fourth powers. This proves

    Σ_K ‖A_K‖_F⁴ ≤ (240/17) (169/10)^N.

For each K, I↦J is a permutation modulo 2^N. Cauchy–Schwarz
in I gives an upper bound of Σ_I ‖A_I‖_F² ≤ 4(41/8)^N
for the first two factors by the [quadratic row estimate](neighborhoods.md#arbitrary-translates-and-rounding).
Cauchy–Schwarz in K bounds the remaining sum of ‖A_K‖_F²
by the square root of the number of eligible K times the
square root of the fourth moment. Thus the restricted sum
is bounded uniformly in T by

    4 √(4·2^d·240/17) [(41/8) √((169/9) 9^(1/10))]^N.

The rate in brackets is **below 124/5**, by raising to the
20th power. The prefactor depends on d. This argument applies
to actual paths irrespective of the weights used above.
This estimate alone leaves out paths with both more than
N/10 changes and more than N/10 repetitions. The separate
[eight-change comparison](tenth_slope.md#uniform-comparison-on-both-exact-sequences)
covers all paths on both exact sequences.

The [finite checks](check_prediction_paths.py) verify the
quartic identity, the direct moment sums through depth 12,
the rate inequality, binomial tails through length 99 and
12,288 unfolded paths with both signs of w.

## Reproduction

```sh
python3 check_close_states.py
python3 check_prediction_paths.py
g++ -O3 -std=c++17 -march=native -fopenmp check_constant.cpp -o /tmp/constant10
OMP_NUM_THREADS=2 /tmp/constant10
g++ -O3 -std=c++17 -march=native -fopenmp -ffp-contract=off check_close.cpp -o /tmp/check_close
OMP_NUM_THREADS=4 /tmp/check_close --obstruction
```
