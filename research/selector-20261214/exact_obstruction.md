# A limit of the eight-change endpoint comparison

**Theorem.** The [exact sequence test](tenth_slope.md#uniform-comparison-on-both-exact-sequences)
with its [256 weights W](check_exact.cpp) has a restricted
operator of growth strictly greater than 31029/1250.
In particular, this test cannot lower its upper bound to
the [rate at 31](thirteenth_slope.md), which is below 31029/1250.
This also rules out the lower threshold of 9929/400 at 85.
The obstruction holds for any cutoff D>8 and any finite mesh.
It also holds for fixed-length block tests under the boundary
conditions below, even if they test only reachable states.

The [linear observation theorem](linear_observations.md)
extends this to arbitrary fixed parity observations and
gives sharp rank thresholds for the two signs. A single
nonlinearly selected bit can escape this particular test.

This is a limitation of this comparison. The restricted
growth is **not** a lower bound for either actual sequence.

## Restriction and lower bound

Use the notation of the exact sequence test, with
n=2^(D−8), a=floor(t/n) mod 256 and u=s+(t mod n).
Keep a=0 and set the departing bit b to zero. For u in
{0,1}, 0≤h<128 and ℓ in {0,1}, sum the four branches
i,k in {0,1} of the operator B given by

    j = (u+i+k) mod 2,       v = (u−i+j+k)/2,
    p = 2h+(ℓ xor k),        (u′,h′,ℓ′) = (v,p mod 128,k),
    (X′,Y′,Z′) = (A_i X,A_j Y,A_k Z),    weight = W[p]/W[0].

The numerator of v is even in [−1,3], so v is a bit.
The outgoing pattern is zero and a′=0. The formulas are
independent of D and of the sign ε in r=1+(1−2ε)2^c.

Use the [internal symmetry and cone proof](linked_obstruction.md#a-closed-set-of-transitions)
with eight changes. Simultaneously flip all digits, u and ℓ,
and swap the coordinates of each column. This flips v and
preserves p. Replacing i,j by 1−j,1−i allows exchange of
X and JY. Store the u=0 half at code C=2h+ℓ. There p=C xor k.
Put d=2(p mod 128)+k. For i=1 the child code is d.
For i=0 the child carry is k, giving code d for k=0 and
511−(d xor 1) for k=1 before reflection in the evaluator.

The [integer verifier](check_close.cpp) uses radius m=96,
384 rays and 940 directions after adding inverse images.
At scale S=5·10⁹ run 48 ordinary steps, 20 steps with one
fixed matrix correction, then six two-step blocks each with
a fresh correction. The verifier checks all 256·384·385/2
base forms for positive definiteness. Let f be their
piecewise bilinear extension, quadratic in Z. All 113,221,120
refined comparisons passed for

    1250 Bf − 31029 f ≻ 0.

For each k sum the two transformed forms and multiply by
W[p]/W[0]. After truncation toward zero subtract 2I.
The error before subtraction has absolute row sums below
two, so this gives a lower bound in matrix order. The
unrounded difference is bilinear on every refined product
cone. Hence the strict comparison holds on all nonzero triples.

The [previous correction bounds](linked_obstruction.md#a-continuous-lower-certificate)
apply with the same allowance of four units for downward
rounding. Entries before weighting have absolute value
at most 128m²S per k. The product with W[p] is below 2⁷⁶.
The final difference has entries of magnitude at most

    (4·31029 + 256·1250)m²S + 5000 < 2⁶⁵.

The code computes in signed 128 bits and checks that each
entry lies strictly between −2⁶³ and 2⁶³ before multiplying
for the determinant. The [independent test](check_restricted_exact.py)
compares both weight arrays, checks 2,048 branches and
8,192 signed realizations, and checks the folded algebra
against 100,352 expanded cases on a small grid.

## Reachable blocks of arbitrary fixed length

Fix a block length M≥1. Suppose a positive definite upper
table on a finite mesh uses the state (a,u,h,ℓ) at block
boundaries, with the prescribed weight product V(t).
Allow a further positive scalar depending on the departing
pattern, as in the [twelfth comparison](twelfth_slope.md#optimal-rescaling-by-the-departing-pattern).
Require the M-step inequality at factor ρ^M for each
reachable starting decomposition and **all** input mesh
ray pairs and third columns there. Use nonnegative upper interpolation either on the exact
terminal transforms or within the block. Alternatively
test an exact inequality on all continuous inputs.

Take c≥D+M+10 and write R=2^c. For each restricted state
choose s=u. Encode ℓ xor ε and the seven changes h in
the top eight bits of t. Set bit D+M+1 to one and all
remaining bits to zero. Then 0<t<R. On every branch the
bits through position D stay zero for M steps, including
at the terminal boundary. Thus a and the departing pattern
are zero throughout. The extra scalar cancels. The ratio
of terminal to initial V is exactly the product of the M
restricted weights.

To reach this decomposition from target zero, put N=R²
and use words of 2c bits, least significant bit first.
Choose K and λ as follows.

| ε | K | λ |
|---|---|---|
| 0 | Rt | Rt |
| 1 | N−Rt−1 | N+(1−t)R−1 |

Then rK=N(t−εR)+λ with 0<λ<N. Let x=λ−Nu,
I=max(x,0) and J=max(−x,0). The congruence
rK−I+J≡0 modulo N enforces the digit rule at every prefix.
The final target is t−εR+u. Its register is t since the
top c bits of K, complemented for ε=1, give t.
Hence its carry is u. Prepending zero triples leaves the
initial decomposition unchanged and aligns the prefix
length with the block boundary. The [finite check](check_restricted_blocks.py)
tests M=1,2,3 for both signs, including 4,608 aligned prefixes
and 172,032 paths in all.

## Why block tests still fail

Set F₀=‖X‖₂‖Y‖₂‖Z‖₂² and F_j=B^j F₀. By compactness
on normalized triples F₀≥C f and Bf≥β f for C>0 and
β>31029/1250. Thus F_j≥C β^j f. On the upper rays
F₀ is bounded by K₀ times the corresponding upper form
for some common K₀. Each F_j is separately even, convex
and homogeneous of degree one in X and Y, so positive
interpolation bounds it from above on transformed inputs.
Applying the block inequality at the chosen witnesses
gives by induction F_(mM) at most K₀ ρ^(mM) times the
upper form on the rays. This contradicts the lower bound
if ρ≤31029/1250.

## Necessary window coverage

The same obstruction gives a lower bound on the amount of
register information needed by this proof method. Allow the
boundary form to depend on s and **all** bits at positions
0 through d and the top E bits, where d≥D and E≥8. Retain
the same product V. For each fixed delay c it is necessary
for a successful comparison at ρ≤31029/1250 that

    (d+1) + E + M ≥ c.

In fact if c≥d+E+M+2, use arbitrary top E bits, set bit
d+M+1 to one and make the other bits zero. The same prefix
proof reaches each such state. At the next boundary all
bits through d are still zero. The new top E bits are
determined by the initial top E bits and the inserted digits.
They therefore index another state in this restricted set.
Projecting the top E bits to the top eight recovers exactly
the operator above, including the weights. Pull back the
lower functions F_j along this projection. The same
contradiction follows on the enlarged table, since the
constant K₀ can be chosen uniformly over its finitely many
states for this fixed c. The window sizes and M may thus
even depend on c. The inequality is only necessary.

For the positive sequence alone the necessary condition
strengthens to (d+1)+E+M ≥ c+1. At equality c=d+E+M+1
in the previous bound there is no spare bit. Simply omit
it. For ε=0 and t>0 the prefix construction still works.
For ε=0 and t=0 use K=1 and λ=R+1. Then 0<λ<N and the
top c digits of K are zero. Both choices of u are reached.
This last construction does not extend to the negative
sequence. For r=1−R and any length with word modulus N,
rK−I+J ≥ −R(N−1)>−RN, so target −R is unreachable.

With d=D+2 and E=10 the [additional check](check_restricted_blocks.py)
tests all choices of the two extra top bits. It verifies
12,288 aligned prefixes and 344,064 paths, including the
whole terminal window.

The induction reuses a different witnessing register at
each block boundary with the same stored state. At a fixed
actual delay the first inserted bit k xor ε reaches position
D after c−D shifts. Both choices of k cannot keep b=0.
The argument leaves open tables that retain more history,
different weights, or tests restricted to column directions
actually reached by each prefix.
