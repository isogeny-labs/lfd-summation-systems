# The tenth distinct minimum at h=2

**Theorem.** The tenth distinct minimizing slope is **9/8**.
For every real 1<a<2 outside
{3/2,5/4,11/8,21/16,15/8,17/16,43/32,7/4,9/8},

    d(a) > d(9/8) + log₂(149480000/149479911).

The endpoints 1 and 2 share the minimum. The [ninth proof](ninth_slope.md)
orders all preceding values. The key step here is a
[single comparison for two infinite sequences](#uniform-comparison-on-both-exact-sequences).
It bounds all their paths at once, even where the older
weights fail. The proof uses finite integer certificates.

**Four-candidate theorem.** The [ninth comparison](ninth_slope.md)
leaves 63/32 and 65/64 as the tenth-place estimates in two
finite models through odd parts 127. Neither can be tenth.
The infinite-depth exponents are strictly ordered.

    d(9/8) < d(65/64) < d(63/32) < d(85/64).

The rate R on positive odd parts satisfies
R(p/q)=G 2^(−d(p/q)). The following are strict rational bounds.

| p | Lower bound for R(p) | Upper bound for R(p) |
|---:|---:|---:|
| 9 | 7474/301 | 1912/77 |
| 65 | 22991/926 | 3327/134 |
| 63 | 720/29 | 22991/926 |
| 85 | 273/11 | 422/17 |

Indeed 422/17 < 720/29, R(63) < 22991/926 < R(65)
and 3327/134 < 7474/301. Higher rates give lower exponents.
Since the ninth theorem already places all four outside
the first nine, none of the three defeated candidates can
be tenth.

**Bounded-height theorem.** Among all positive coprime odd
pairs p,q with p+q<4096, normalize p/q by powers of two into
the octave. The tenth distinct minimum is **9/8**. Outside the
first nine and 9/8,

    d(p/q) > d(9/8) + log₂(74740000/74738601).

This holds at infinite depth. It includes every one of the
13,231 pairs through 255 in the finite experiment below.

**Intermediate reduction to two sequences.** On the whole closed octave,
outside the first nine slopes, 9/8 and the two sequences

    1 + 2^(−c),    2 − 2^(1−c),    c≥17 integer,

the [two-delay theorem](#two-arbitrary-finite-delays),
[exact centers](#exact-centers-through-delay-16) and the
other comparisons below give

    d(a) > d(9/8) + log₂(149480000/149479911).

Indeed a remaining signed odd ratio would have to equal
1±2^c exactly. Removing the sign and normalizing by powers
of two gives precisely the displayed slopes. Thus **every
reduced positive odd pair with q>1** satisfies the gap.
This also covers every coprime odd pair with p+q<131072.
For irrational a use
[d(a)=1 and G/2<24.8](reverse.md#reduction-to-four-upper-bounds).
The exponent gap follows since the largest certified cap
outside the exceptions is 496611/20000 and R(9)>7474/301.

## Integer comparisons

Use the [folded column comparison](eighth_slope.md#separating-the-overlapping-intervals)
with target 0≤T≤p. For i,k single bits choose j=(T+i+k) mod 2.
The even numerator T−i+j+pk lies between −1 and 2p+1.
Thus the next target lies in [0,p]. The exchange and complement
symmetries apply for every odd p. The operator B and the two
cone inequalities are those in the [column proof](fifth_slope.md#two-close-candidates).

The [verifier](check_close.cpp) checks the same upper and lower
tests on a mesh specific to each pair. For 9 and 85 use all
4m integer ticks on the half-square of radius m. For 63 and
65 use the eighth proof's nonuniform list. Include the two
inverse images of each direction and identify collinear rays.
The last slot is a symmetric quadratic. Check positive
definiteness of each candidate and of the prescribed difference
on all (p+1)/2 targets and all unordered refined ray pairs.

| p | m | Rays | Refined | Iterations | Comparisons per side |
|---:|---:|---:|---:|---:|---:|
| 9 | 132 | 528 | 1,286 | 48 | 4,137,705 |
| 85 | 96 | 384 | 940 | 48 | 19,017,610 |
| 63 | 768 | 1,066 | 2,490 | 60 | 99,241,440 |
| 65 | 768 | 1,066 | 2,490 | 60 | 102,342,735 |

After checking the upper inequality, apply the
[local corrections](sixth_slope.md#a-lower-comparison-with-local-corrections)
at 9 with pilot 1465/59 for 15 sweeps and at 85 with pilot
695/28 for seven sweeps. The other two lower tests use the
uncorrected candidate. All final comparisons are separate
from the pilot. In particular, the trial at 9 on a uniform
radius-96 mesh failed to certify 1465/59 even with 52
corrections at that threshold. This supplies no upper bound.

The bounds of the eighth comparison on signed integer
arithmetic still apply. The coefficient sums for a refined
parent and image are at most 2m and 4m respectively. At
scale 10⁸ the comparison entry bound is at most
(4·8966+256·361)·768²·10⁸ < 2⁶³. Even allowing a trial
gain of half the parent term, the corresponding bound
(6·6383+256·257)·768²·10⁸ is below 2⁶³. Rescaling products,
the trial gain and determinant tests use signed 128 bits.

### Matrix corrections at 9

The preceding scalar corrections give R(9)>1316/53. To
improve this to **R(9)>7474/301**, keep the same 528 rays
but raise the candidate scale S to 5·10⁹. The pilot now
subtracts a symmetric matrix at each vertex. This allows
different correction sizes in different directions.

Start with 52 ordinary iterations. For each target, evaluate
Bf at the vertex pairs and truncate the entries after dividing
by m² to obtain g. At a refined pair off this grid let E be
the interpolated g minus Bf at that pair, divided by the product
of the two parent coefficient sums. At each incident vertex
accumulate a matrix L starting at zero. Skip negative semidefinite
E−L. Otherwise add its positive spectral part rounded entrywise
to nearest, plus the identity. Use the resulting table in
place of a scalar correction, subtracting m²L from the raw
image at each vertex before rescaling. Hold L fixed for 24
iterations. Then perform six blocks of two iterations, rebuilding
L from zero at the start of each block.

The spectral calculation uses floating point only to find
a candidate. Regardless of rounding, the final integer test
requires 301 Bf−7474 f positive definite at every refined
pair and every target. All 4,137,705 comparisons passed.

For S≤5·10⁹ and m≤768, entries of Bf are bounded in magnitude
by 256m²S. Interpolation of g contributes at most 1024m²S.
The code checks each updated L entry against S, so the residual
before division is bounded by 1284m²S < 2⁶². The spectral
part has norm at most twice the largest absolute entry, with
room for rounding. The adjusted raw image is bounded by
257m²S, with rescaling products below 2⁹³. The scaled
comparison differences use signed 128 bits and are checked
to fit in signed 64 bits before the determinant test.

### Separating 63 and 65

The coarse tests give R(63)<8243/332 and R(65)>720/29.
Bisect each interval wider than one tick in the adaptive grid.
The widths are 1, 2, 4 and 8, so each new width still divides
m and its left endpoint. This also preserves reflection symmetry.
There are 2,032 base rays and 4,796 refined directions after
adding the two inverse images.

For each p, initialize the new table from its 60-step candidate
by averaging at inserted midpoints in each linear slot,
truncating the signed coefficients after both slots. Run 28
ordinary iterations on this grid at scale 10⁸. Multiply the
entries by 50 and use S=5·10⁹ from here on.

* At 63 run 16 ordinary iterations. Check 22991 f−926 Bf
  positive definite in all 368,102,592 comparisons.
* At 65 use one fixed matrix correction table for 24 iterations.
  Then apply the local corrections below and check
  926 Bf−22991 f positive definite in all 379,605,798 comparisons.

The extra precision matters. The 28-step candidate at 63
certified only the weaker bound 248283/10000 in the earlier
test. At 22991/926 it failed 10 comparisons. At 65 the
matrix pilot still failed 448 comparisons before the local
corrections. After one sweep two failed, and after two none
failed. A separate final pass checks every inequality and
every candidate form independently of those counts.

For a local sweep freeze f and start with zero matrices C
at all vertices. At each failed pair compute E=22991 f−926 Bf
and let k be 22991 times the product of the parent coefficient
sums. At every incident vertex take A=E/k−C. Skip if its
largest eigenvalue is at most −2. For a nonscalar A, replace
negative eigenvalues by zero. Leave a scalar A unchanged.
Round the entries to nearest, add four times the identity,
and accumulate this increment into C. Subtract C from f
after the sweep. Allow at most six sweeps. As with the
initial matrix corrections, only the final integer test
certifies the result.

The scaled differences are bounded in magnitude by
(4·22991+256·926)·768²·S < 2⁷⁰ before the signed 64-bit
range check. Since k≥22991 and C is checked against S,
the entries of A have magnitude below 2⁴⁹. The code checks
the corrected table against S after each sweep.

## Exhaustive finite examples through 255

The [finite scan](check_tenth_ranks.cpp) enumerates all 13,231
coprime positive odd pairs p,q≤255, including both directions.
At N=2ⁿ form digit products by prepending a high bit. In each
model let w and u denote the linear and quadratic weights of
the [finite comparison](check_minimizer.py). For the cyclic
correlation C(h)=Σ_i w(i)w(i+h), the normalized mass is

    Σ_t u(qt) C(pt) / ((Σ w)² Σ u).

All indices are modulo N. The odd denominator permutes the
indices, so this parameterization needs no division. Compare
the ratio from depth 12 to depth 16 by the Euclidean algorithm,
cancelling common normalizations. Only the displayed logs
use floating point. Since the induced column 1-norm of each
digit matrix is two, w≤2N and u≤2N². Thus C≤4N³,
the numerator is ≤8N⁶ and the denominator is ≤8N⁷.
At N≤2¹⁶ the correlations fit in 64 unsigned bits and both
mass components fit in 128 unsigned bits.

Both lists have 11,999 distinct scores and their first 17
positions are strict. Every tie below them has ps+qr=65536
for pairs (p,q),(r,s). These give opposite residues at both
depths, so evenness of the correlation explains the ties.
The finite rankings vary when the search expands.

| Model | Rank of 43/32 | Rank of 7/4 | Rank of 9/8 | Rank of 63/32 | Rank of 65/64 |
|---|---:|---:|---:|---:|---:|
| Entry | 10 | 12 | 17 | 14 | 15 |
| Column | 8 | 9 | 11 | 12 | 10 |

In particular even the proven eighth and ninth positions
are displaced in the entry model. This scan does not give
infinite-depth enclosures for all 13,231 pairs.

## Ordinary and delayed classes

Set the new cap to 24.8301, strictly below 7474/301. Reuse
the [ninth partition](ninth_slope.md#the-smaller-cap) and
the actual printed bounds in `check_ninth_bounds.py`.
Retain the ordinary representatives 25,27 modulo 64,
29,31,35,55,57,59,61 modulo 128, 111,113,125 modulo 256 and
85 modulo 512. Keep the delayed comparisons at 5, 11, 15,
17 and 21. Their largest printed bound together with these
ordinary tests was 24.829990 at 5.

The [additional tests](check_tenth_classes.cpp) use the same
integer acceptance rule. Include each representative's negative.
Each ordinary test covers all lifts. Each delayed test covers
qr=±(p+2^c w) for all odd w and finite c>D, with q=1 unless
specified. At 3 use the four-change weights from the
[eighth test](check_adaptive.cpp) with 42 iterations and 96
rays per slot. At 1/3 use 46 iterations with the two-change
array (10000000,9890603,9954106,9936204). The three tests
at 511, 1023 and 2047 use 48 iterations. All remaining
tests use 44 iterations. The other delayed tests use one change
with weights (10000000,9925000) at 7 and (10000000,9900000)
elsewhere.

| Test | Rays per slot | Upper bound |
|---|---:|---:|
| 13 mod 64 | 64 | 24.823635 |
| 19 mod 64 | 64 | 24.822124 |
| 23 mod 64 | 96 | 24.828443 |
| 49 mod 128 | 48 | 24.819075 |
| 47 mod 128 | 96 | 24.822882 |
| 33 mod 128 | 96 | 24.829888 |
| 127 mod 512 | 64 | 24.823801 |
| 129 mod 512 | 64 | 24.823272 |
| 255 mod 1024 | 64 | 24.825783 |
| 257 mod 1024 | 64 | 24.826004 |
| 511 mod 1024 | 96 | 24.827558 |
| 1023 mod 2048 | 96 | 24.828053 |
| 2047 mod 4096 | 64 | 24.829461 |
| Delayed 1/3, D=8 | 96 | 24.828925 |
| Delayed 3, D=7 | 96 | 24.827657 |
| Delayed 7, D=6 | 48 | 24.804444 |
| Delayed 9, D=6 | 96 | 24.818991 |
| Delayed 43, D=7 | 96 | 24.818271 |
| Delayed 63, D=7 | 96 | 24.820352 |
| Delayed 65, D=7 | 96 | 24.823504 |

In particular the previous ordinary class at 9 modulo 128
splits into the exact center and all deviations covered by
the new shift. For the classes at 63 and 65 modulo 256,
the delayed tests bound every finite deviation. The direct
column comparisons bound the exact centers by less than
24.8301. Thus on the covered classes, outside the first nine
and 9/8,

    d(a) > d(9/8) + log₂((7474/301)/24.8301).

### Splitting the remaining residues at 127 and 255

Up to sign, each representative in the first column below
gives the two representatives in the second at twice the
modulus.

| Original class | Lifts up to sign |
|---|---|
| 127 mod 256 | 127, 129 mod 512 |
| 255 mod 512 | 255, 257 mod 1024 |

The [ordinary comparison](reverse.md#three-residue-tests)
keeps one more bit of the target after splitting. At modulus
M and representative p it stores d=T mod (M/2). For a common
b in {0,1} let T=d+bM/2 modulo M. The child target for each
branch is

    d′ = ((d+bM/2−i+j+pk) mod M)/2,    j=(d+i+k) mod 2.

Changing r by M changes the child by a multiple of M/2.
Thus the integer comparison covers all lifts, including the
exact center, without restricting how late any bit changes.
Three further ordinary tests handle the next three possible
depths. For r=1+2^c w with w odd and c in {9,10,11}, the
residue is −(2^c−1) modulo 2^(c+1). The tests for 511, 1023
and 2047 therefore apply, including the other sign by symmetry.
Only the modulus limit in the ordinary verifier changes, from
2,048 to 4,096. Its largest new target expression before
reduction is below 4·4,096. Array offsets use size_t.

The [partition check](check_tenth_classes.py) compares the
target formula directly on 163,840 transitions for the
seven tests. The integer bounds used 402,653,184 entries
for the first four and 1,895,825,408 for the last three.

There are now 1,454 ordinary and 592 delayed residues modulo
4,096, counting the centers in their classes. The two linked
residues are precisely ±1 modulo 4,096. Since q is odd,
a pair in these classes satisfies 4096 | p−q or 4096 | p+q.
For p+q<4096 this forces p=q, hence (p,q)=(1,1) by coprimality.
This is the minimum already at the endpoints. All ten candidates
occur in the range. There are 1,699,019 pairs in total, since
at fixed even sum s the admissible p are precisely the units
modulo s. In particular p,q≤255 gives p+q≤510. The partition
proof and the strict rate comparison therefore give the
bounded-height theorem independently of the finite rankings.

The [row checker](check_minimizer.cpp) gives R(1/3), R(127)
and R(255) each below 1167/47 < 24.8301. It uses the
[row cone comparison](minimizer.md#a-finite-proof-on-real-cones)
at radius 12 for 48 iterations with scale 6·10¹⁰. The entry
bound (47·72+1167)·(6·12)²·6·10¹⁰ is below 2⁶¹.

Trials at 63 and 65 modulo 256 and at delayed 7 with D=6
and weights (10000000,9900000) gave 24.831968, 24.831695
and 24.831697 respectively, all using 96 rays. A delayed
trial at 127 with D=7 and the same weights gave 24.839806.
At 127 changing the second weight to 9975000 and using 48
iterations still gave 24.831036, above even 7474/301.
At 1/3 the previous weights (10000000,9897916,9956819,9940841)
gave 24.830758 on the same grid as the successful test.
At 3 the same four-change weights and 42 iterations gave
24.831036 with 64 rays and 24.832753 with 72 rays. These
failed trials do not give lower bounds.

## An additional bit separates two infinite families

**Theorem.** For every finite c≥10 and every odd 2-adic w
congruent to 3 or 5 modulo 8,

    R(1+2^c w) ≤ 248301/10000.

This controls **all paths** for half the odd multipliers
at each such delay. For example, it handles r=12289 and
r=20481 at c=12. At p+q=4096 all 2,048 odd pairs are
coprime, and taking r=−p/q gives w=−1/q≡−q modulo 8.
Thus 1,024 of these pairs also satisfy the rate cap.
It leaves w≡1,7 modulo 8 untreated by this theorem.

### High digits

Use the [linked state](eighth_slope.md#a-matrix-comparison-for-every-finite-delay-at-1)
with D=9, L=6, n=8. Thus a=floor(t/8) mod 64 and u=s+(t mod 8).
Keep h,e,ℓ as before
and now store z=y₁ xor w₁. Choose the common predictions
b=t₉ and λ=y₂ xor w₁ before branching on i,k. Set
m=w₁ xor w₂, which equals one precisely in the two classes
of the theorem. The updated high bits are

    e′ = z xor (e k),   ℓ′ = e xor k,
    z′ = λ xor (k (m xor (e z))).

Indeed y′ results from dropping the low bit of y+wk. For k=1
the carry into bit 2 is the majority of y₁,w₁,y₀. This equals
w₁ xor (e z), since both other digits must disagree with w₁
to change the majority. For k=0 there is no carry. This proves
the extra update. The distinction matters even when e=z=λ=0
and k=1, since then z′=m.

The low update uses j=(u+i+k) mod 2,

    a′ = floor(a/2)+32b,   u′ = (u−i+j+k)/2+4(a mod 2),
    t_in = 2h+(k xor e xor ℓ),   h′ = t_in mod 32.

Let t_out be the pattern of six successive differences of
a+64b with the newest change at the low end. As before
the product of the normalized window weights changes by
W[t_in]/W[t_out], now for the 64 weights in
[Extra](check_extra.cpp). Overlap of windows only restricts
the predictions.

Complementing s,t,y to 2−s,2^c−1−t,w−1−y and all three
branch digits to their opposites acts by

    (a,u,h,z,e,ℓ) ↦ (63−a,9−u,h,z xor e,e,1−ℓ),
    (b,λ) ↦ (1−b, λ xor m xor (e OR z)).

The high formulas follow by subtraction modulo 8, also
checked for every y and odd w modulo 8. Both difference
patterns are unchanged. Exchange of the first two columns
in the X,JY coordinates keeps j−i fixed and preserves the
state, as in the eighth proof.

### Integer certificate

Store a<32, 0≤u<10, h<32 and slot 4z+2e+ℓ. The 81,920
states each use 2,080 unordered pairs of 64 rays. At every
entry and each b,λ check

    104 Σ_(i,k) W[t_in] A_kᵀ (P_(i,1−j) H_child) A_k
        ≺ 2583 floor(W[t_out]·248301·104/(10000·2583)) H_parent.

The floor only tightens the test. After 64 trial sweeps on
16 rays and 12 on 64 rays, all 170,393,600 integer matrices
passed positivity and all 681,574,400 strict comparisons
passed. The [arithmetic bounds](eighth_slope.md#exact-arithmetic)
apply unchanged since both the weights and the adjusted
right factor inside the floor are at most 10⁷. The same
[convexity induction](eighth_slope.md#a-quadratic-form-on-the-entire-third-slot)
works for the enlarged table. The rate is uniform in c,w,
though the initial bound on the inverse window product can
depend on c.

The [state checks](check_extra_states.py) verify 1,310,720
packed branches, 690,816 direct target transitions with
signed examples, and the count at p+q=4096. The
[expanded sample](check_extra_sample.cpp) reconstructs
targets for w=5, c=17 on a separate eight-ray test.
All 11,796,480 comparisons matched, including 59,688
positive cases on the test table. It also checks the
interpolation stencils on the two production grids.

## Four more depths in the high register

**Theorem.** For 3≤j≤6 let M=2^j. For every finite c≥9
and w≡M±1 modulo 2M,

    R(1+2^c w) ≤ 496611/20000 < 7474/301.

The cap 24.83055 gives an exponent gap above 9/8 exceeding
log₂(149480000/149479911). This is smaller than the gap
from the 24.8301 cap in the bounded-height theorem.

For c≥12, combine this with the additional bit theorem at
j=2. Every odd w except ±1 modulo 128 is covered. Indeed
unless w≡±1 modulo 128 there is a unique j in {2,…,6}
equal to max(v₂(w−1),v₂(w+1)). At p+q=4096, choose
r=−p/q so that w=−1/q. Inversion permutes odd classes
modulo 128. This covers **1,984 of the 2,048 pairs** at
that sum, leaving q≡±1 modulo 128.

### One modular addition

Keep the linked decomposition T=s+t+2^c y. Use D=8 and
five successive changes per pattern, so n=8, a=floor(t/8)
mod 32, u=s+(t mod 8), and h stores the four most recent
changes at the high end of t. Write η for bit 1 of w.
Take ℓ=t_(c−1) xor η. Define U modulo 2M by

    U(y) = y for η=0,    U(y) = −1−y for η=1.

In the first case w≡M+1, and in the second −w≡M+1.
Thus U(y+wk)=U(y)+(M+1)k modulo 2M. Digitwise
complementation commutes with dropping the low bit,
including for signed representatives. Store P=U(y) mod M
and guess μ=floor(U(y)/M) using the representative from
0 through 2M−1. For a common choice b=t₈ and μ, put
e=P mod 2. The high updates are

    P′ = floor((P+Mμ+(M+1)k)/2) mod M,   ℓ′ = e xor k,
    t_in = 2h+(ℓ xor e xor k),           h′ = t_in mod 16.

With low digit i and third digit k, set j₀=(u+i+k) mod 2.
The low updates are a′=floor(a/2)+16b and
u′=(u−i+j₀+k)/2+4(a mod 2). The departing pattern t_out
uses the five differences of a+32b, newest at the low end.
Overlapping windows can only reduce the available choices.

The original complement sends y to w−1−y. Direct substitution
gives U(w−1−y)=M−U(y) modulo 2M in both cases. Hence P
goes to −P modulo M and μ goes to μ xor [P=0]. The other
entries transform as (a,u,h,ℓ,b) ↦ (31−a,9−u,h,1−ℓ,1−b).
This justifies the reflected child lookup for b=1. Exchange
of the first two linear slots again preserves the state.

### Exact upper inequalities

The [verifier](check_high.cpp) stores a<16 and slot 2P+ℓ,
with 136 unordered pairs of 16 rays per state. Use its
32 listed weights W. For each b,μ the upper inequality
is the one in the preceding section with right multiplier

    2583 floor(W[t_out]·496611·104/(20000·2583)).

The product of normalized window weights telescopes exactly
as before. All integer bounds and the convexity induction
still apply. In particular 496611·104 < 20000·2583. The
trial uses 40 sweeps, then checks positivity of every
truncated matrix and verifies the four inequalities by
integer arithmetic independently of the trial.

| j | w modulo 2M | States | Matrices | Inequalities |
|---:|:---|---:|---:|---:|
| 3 | 7, 9 mod 16 | 40,960 | 5,570,560 | 22,282,240 |
| 4 | 15, 17 mod 32 | 81,920 | 11,141,120 | 44,564,480 |
| 5 | 31, 33 mod 64 | 163,840 | 22,282,240 | 89,128,960 |
| 6 | 63, 65 mod 128 | 327,680 | 44,564,480 | 178,257,920 |

All 334,233,600 inequalities passed. The [state checks](check_high_states.py)
verify the carry bit by bit on 9,830,400 packed branches,
compare 1,776,384 actual transitions, and enumerate the
pairs at sum 4096. On an eight-ray sample the [expanded
test](check_high_sample.cpp) reconstructs the integer targets
for c=15 and w=M+1. All 88,473,600 comparisons matched,
including both signs of the test outcome at every depth.

## Two arbitrary finite delays

**Theorem.** For c≥10 and odd 2-adic w≡±1 modulo 8, with
w different from both 1 and −1, one has

    R(1+2^c w) ≤ 496611/20000.

Together with the additional bit theorem this leaves only
**w=1 and w=−1** for c≥12. Here c is finite throughout.
The second shift below works for every finite position of
the first change in w after sign normalization. No passage
to a limit in the exponent is used.

### Two shifts and their carries

In the linked decomposition T=s+t+2^c y, normalize the
high part by setting (Y,W)=(y,w) for w≡1 modulo 8 and
(Y,W)=(−1−y,−w) otherwise. Set η=w₁. The bit inserted
in t is ((Y+Wk) mod 2) xor η. After removing this bit
in the original coordinates, the normalized high value is
floor((Y+Wk)/2) since complementation commutes with shifting.

Write W=1+2^m v, m≥3 finite, v odd. Decompose

    Y = σ+x+2^m z,    σ in {0,1},    0≤x<2^m.

We may start at σ=0. At each branch use

    σ′ = floor((σ+x₀+k)/2),
    x′ = floor(x/2)+2^(m−1) ((z+k) mod 2),
    z′ = floor((z+vk)/2).

These give the shifted Y exactly. In particular v odd is
essential to the shared prediction of the top bit of x′.

For the first register use D=9, L=6, with a,u,h as in the
additional bit theorem. Store ℓ=t_(c−1) xor η. For the second
register store d=σ+x₀ in {0,1,2} and A=x₁. The four branches
at a state use three common guesses

    b=t₉,    μ=x₂,    f=x_(m−1) xor z₀.

With e=d mod 2 the additional bit theorem's low update and
incoming pattern still apply. Replace its high update by

    ℓ′=e xor k,    d′=floor((d+k)/2)+A,    A′=μ.

The triple (A,d,ℓ) has 12 possibilities and is stored as
2(3A+d)+ℓ. Under complementation Y goes to W−1−Y, so we can
use (1−σ,2^m−1−x,v−1−z). This replaces the triple by
(1−A,2−d,1−ℓ) and complements all three guesses. It flips f
because v−1 is even. Exchanging the first two linear slots
preserves the whole update.

### The second weight

Use the 64 first-register weights from [DoubleShift](check_double_shift.cpp).
Multiply the first window product by

    ∏_(2≤j<m) α^(x_j xor x_(j−1)),    α=995/1000.

The ratio of the new second product to the old one is
α^(f xor k) / α^(A xor μ). This holds also at m=3. Neither
the possible overlap of predicted digits nor constraints on
their past can invalidate a bound checked at all eight triples.
Both products are positive with a lower bound for fixed c,m.
The prefactor in the convexity induction may depend on c,m.
The rate bound does not.

Write B_in,B_out for the first weights on the arriving and
departing patterns, respectively. Use the preceding matrix
test with the replacements

    B_in  ↦ ceil(B_in α^(f xor k)),
    B_out ↦ floor(B_out α^(A xor μ)).

Round the departing weight down before applying the floor
for the 496611/20000 rate. All adjusted weights are at most
10⁷. Upward interpolation and substitution preserve positive
semidefinite order, so these roundings strengthen the test
and the prior arithmetic bounds apply. The trial combines
the two choices of f first, followed by μ and then b.

The trial used 64 sweeps at 16 rays and eight sweeps at 64 rays.
All 122,880·2,080 = 255,590,400 matrices passed positivity.
All **2,044,723,200 integer comparisons** passed. The
[independent state checks](check_double_states.py) verify
1,966,080 packed branches, 15,872 second-register transitions
and 346,752 first-register transitions. On an eight-ray
test table the [independent expansion](check_double_sample.cpp)
uses actual targets at c=17, m=4, v=1. All 35,389,440
comparisons matched, including 179,711 positive cases.

### Why the second shift stops at exact w

At w=±1 the normalized multiplier is exactly one. The odd
v required by the second weight does not exist. In fact we
can work at T=0 using the [uniform factor two](reverse.md#reduction-to-four-upper-bounds)
between the zero-target and maximal sums. For w=1 take
(s,t,y)=(0,0,0). For w=−1 take (1,2^c−1,−1). Both start at
Y=0 and both branches keep Y=0, so e=0 is fixed and ℓ′=k.
This simplifies the remaining operator. The [obstruction](linked_obstruction.md)
still applies to the earlier weights even with this simplification.

## Exact centers through delay 16

The [direct verifier](check_two_centers.cpp) proves
R(p)≤248301/10000 at p=2^c±1 for 12≤c≤16. This pushes
the two remaining sequences out to c≥17.

For each positive odd p use the [integer target](#integer-comparisons)
from 0 to p. Store only 0≤T≤(p−1)/2. For each i,k take
j=(T+i+k) mod 2 and V=(T−i+j+pk)/2. If V exceeds (p−1)/2,
use p−V, reflect both linear images and swap the diagonal
entries of the child matrix before substitution by A_k.
These operations implement simultaneous complementation of
the target, digits and columns. In particular the reflection
is chosen separately for each child. Exchange of the two
linear slots in coordinates X,JY preserves j−i.

Use the same upward stencils as the additional bit theorem,
with 64 rays. There is no free prediction and no window
weight. At each stored target and unordered pair test

    10000 Σ_(i,k) A_kᵀ (P_(i,1−j) H_child) A_k ≺ 248301 H_parent.

With B=4·10⁷ the absolute entry bound for the difference
is 248301 B + 10000·16·(9B+8) < 2⁴⁶. As before the determinant
test uses signed 128 bits. The trial starts at the earlier
fixed metric and applies 52 sweeps. Its sampled ratios are
diagnostic. The final integer step checks every matrix and
every difference for positive definiteness. The same
convexity induction bounds the sum at target zero, which
suffices by the factor-two comparison.

All 2,080·Σ_(c=12..16) (2^c+1) = 264,120,480 upper tests
passed. An [independent checker](check_center_states.py)
visits all 1,015,848 full target branches, tests the
symmetries and verifies the three column maps on a basis.

The first pair beyond this finite check is (131071,1). Among
the **1,740,638,809** positive coprime odd pairs with
p+q<131072, the tenth distinct minimum is 9/8 and the gap
outside the first ten exceeds log₂(149480000/149479911).
The count is the sum of φ(n) over even 2≤n<131072.

## Uniform comparison on both exact sequences

**Theorem.** For each integer c≥11 and either sign,

    R(1±2^c) ≤ 496611/20000.

The previous reductions only need c≥17. The finite center
tests above give an independent overlap and a tighter bound
at those ten centers.

### Fixed high state

Write r=1+(1−2ε)2^c with ε a bit. In the target recurrence
take T=s+t−ε·2^c with 0≤s≤2, 0≤t<2^c. Start at T=0
by choosing (s,t)=(ε,ε·(2^c−1)). By the [target comparison](reverse.md#reduction-to-four-upper-bounds),
it suffices to bound the sum starting at zero. For bits i,k
take j=(s+t+i+k) mod 2. The steps

    s′ = (s+(t mod 2)−i+j+k)/2,
    t′ = floor(t/2)+2^(c−1)(k xor ε)

give 2(s′+t′−ε·2^c)=T−i+j+rk. The numerator defining s′
is even and lies between −1 and 5. Thus s′ remains in range.
The high value −ε is fixed for both choices of k.

For the [linked comparison](eighth_slope.md#a-matrix-comparison-for-every-finite-delay-at-1)
use D=10 and L=8. Let P_j(t) encode the last eight adjacent
changes up to bit j, with the change at j in the low bit.
Define

    a = floor(t/4) mod 256,   u = s+(t mod 4),
    h = P_(c−1)(t) mod 128,   ℓ = t_(c−1) xor ε.

Only one common prediction b=t₁₀ is needed. The child is

    j = (u+i+k) mod 2,         v = (u−i+j+k)/2+2(a mod 2),
    a′ = floor(a/2)+128b,      u′ = v,
    t_in = 2h+(ℓ xor k),       h′ = t_in mod 128,   ℓ′ = k.

Both signs have identical rules. With the 256 integer
weights W in [Exact](check_exact.cpp), set

    V(t) = ∏_(10≤j<c) (W[P_j(t)]/10⁷).

Here each factor is normalized separately. The outgoing
pattern t_out=P₁₀(t) is determined by a+256b. Thus
V(t′)/V(t)=W[t_in]/W[t_out]. This uses only shifting,
including when c=11 or when the two windows overlap.
The weights differ from the [obstructed choices](linked_obstruction.md).

### Symmetries and arithmetic

Complement s,t to 2−s,2^c−1−t and flip all three digits.
This sends (a,u,h,ℓ,b) to (255−a,5−u,h,1−ℓ,1−b),
leaving the weight ratio unchanged. In coordinates X,JY,Z
the exchange of the first two slots, accompanied by
(i,j)↦(1−j,1−i), preserves the child and both patterns.
Store a<128 and unordered pairs of rays. For b=1 take the
complemented child, reflect the two ray indices, and swap
the two diagonals of its matrix before substitution by A_k.

At each stored entry and each b the verifier tests

    104 Σ_(i,k) W[t_in] A_kᵀ (P_(i,1−j) H_child) A_k
        ≺ 2583 floor(W[t_out]·496611·104/(20000·2583)) H_parent.

The interpolation operator here acts on the linear columns.
The [upward rounding and integer bounds](eighth_slope.md#exact-arithmetic)
hold unchanged, since all weights and the adjusted departing
factor are at most 10⁷. Each candidate is positive definite.
The [induction on the actual sums](eighth_slope.md#a-quadratic-form-on-the-entire-third-slot)
now gives the claimed uniform rate. Its initial constant
may depend on c since it uses the positive minimum of V.

### Reproduction details

Storage is split into 128 arrays indexed by a. The outputs
2d and 2d+1 together use only input arrays d and 127−d,
for 0≤d<64. These input pairs partition the table, so the
two arrays can be reused as scratch space after their only
use in a sweep. This implements a synchronous update.

A floating trial starts at the earlier fixed metric, runs
72 sweeps on 16 rays, interpolates and runs 28 sweeps
on 64 rays. The sampled stopping rule does not certify the
result. The final integer pass checks all 196,608·2,080 =
408,944,640 matrices for positive definiteness and verifies
**817,889,280 inequalities**. All passed.

The [state checker](check_exact_states.py) verifies both
symmetries, input and output addressing, 1,572,864 folded
branches and 69,960 signed transitions with window updates.
The [expanded sample](check_exact_sample.cpp) reconstructs
both signs using actual target arithmetic at c=20 on eight
rays. All 14,155,776 comparisons agreed with the folded
implementation, including 71,880 positive cases on the
sample table. It also verifies the production stencils.

### Combining the comparisons

By the [partition check](check_tenth_classes.py), outside the
ranked exceptions the ordinary and delayed classes have
rate at most 24.8301. This includes the exact centers 1/3,
63 and 65. In either remaining residue class take the sign
with r≡1 modulo 4096. The equality r=1 gives the endpoints.
Otherwise r=1+2^c w with finite c≥12 and w odd.

* For w≡3 or 5 modulo 8 use the additional bit.
* For w≡±1 modulo 8 with w≠±1 use the two finite shifts.
* For w=±1 use the exact sequence comparison above.

These cases exhaust the signed rational ratios and give
R≤496611/20000 in all three cases. In particular the direct
checks at c=12 through 16 are optional for the global claim.
On irrational slopes d=1 and G/2<24.8. The strict lower
bound R(9)>7474/301 therefore gives the claimed gap, since

    (7474/301)/(496611/20000) = 149480000/149479911 > 1.

No finite-depth ranking and no uniformity in the initial
constants as the delays grow are required.

## Reproduction and handoff

```sh
g++ -std=c++17 -O3 -march=native check_tenth_ranks.cpp -o /tmp/rank10
g++ -std=c++17 -O3 -march=native -fopenmp -ffp-contract=off check_close.cpp -o /tmp/check_close
g++ -std=c++17 -O3 -march=native -fopenmp check_adaptive.cpp -o /tmp/adaptive10
g++ -std=c++17 -O3 -march=native check_minimizer.cpp -o /tmp/rows10
g++ -std=c++17 -O3 -march=native -fopenmp check_tenth_classes.cpp -o /tmp/classes10
/tmp/rank10
g++ -std=c++17 -O3 -march=native -fopenmp check_extra.cpp -o /tmp/extra10
g++ -std=c++17 -O3 -march=native -fopenmp check_extra_sample.cpp -o /tmp/extra_sample10
g++ -std=c++17 -O3 -march=native -fopenmp check_high.cpp -o /tmp/high10
g++ -std=c++17 -O3 -march=native -fopenmp check_high_sample.cpp -o /tmp/expandedhigh10
g++ -std=c++17 -O3 -march=native -fopenmp check_double_shift.cpp -o /tmp/double62
g++ -std=c++17 -O3 -march=native -fopenmp check_double_sample.cpp -o /tmp/ds_sample10
g++ -std=c++17 -O3 -march=native -fopenmp check_two_centers.cpp -o /tmp/two_centers
g++ -std=c++17 -O3 -march=native -fopenmp check_exact.cpp -o /tmp/exact_fine
g++ -std=c++17 -O3 -march=native -fopenmp check_exact_sample.cpp -o /tmp/samfine8
python3 -B check_exact_states.py
OMP_NUM_THREADS=1 /tmp/samfine8
OMP_NUM_THREADS=4 /tmp/exact_fine
python3 check_center_states.py
OMP_NUM_THREADS=4 /tmp/two_centers
python3 check_double_states.py
OMP_NUM_THREADS=1 /tmp/ds_sample10
OMP_NUM_THREADS=4 /tmp/double62
python3 check_high_states.py
for j in 3 4 5 6
do
    OMP_NUM_THREADS=1 /tmp/expandedhigh10 "$j"
    OMP_NUM_THREADS=2 /tmp/high10 "$j"
done
python3 check_extra_states.py
OMP_NUM_THREADS=1 /tmp/extra_sample10
OMP_NUM_THREADS=4 /tmp/extra10
python3 check_close_states.py
python3 check_tenth_classes.py
OMP_NUM_THREADS=2 python3 check_ninth_bounds.py /tmp/adaptive10
OMP_NUM_THREADS=1 /tmp/classes10
OMP_NUM_THREADS=1 /tmp/classes10 --centers
OMP_NUM_THREADS=1 /tmp/classes10 --third
OMP_NUM_THREADS=4 /tmp/classes10 --three
OMP_NUM_THREADS=2 /tmp/classes10 --lifts
OMP_NUM_THREADS=2 /tmp/classes10 --high-lifts
/tmp/rows10 --tenth
OMP_NUM_THREADS=4 /tmp/check_close --tenth
OMP_NUM_THREADS=4 /tmp/check_close --matrix
OMP_NUM_THREADS=4 /tmp/check_close --obstruction
OMP_NUM_THREADS=4 /tmp/check_close --sharpen
```

Run the large tests separately. At 3 the trial holds two
arrays of 1,358,954,496 floats, about 10.1 GiB in total
before temporary buffers.

The independent geometry check reconstructs both uniform grids
and both adaptive grids. On a smaller nonuniform grid it checks
3,240, 27,864, 20,736 and 21,384 expanded comparisons at 9, 85,
63 and 65 respectively. A further 520 tests compare direct digit
sums with the recursion at all targets for 63 and 65 through
depth four.

The [earlier obstruction](linked_obstruction.md) concerns a
specific choice of weights. The eight-change weights avoid
it without a restriction on prediction paths. The strict
ordering at 65 and 63 is a starting point for eleventh
place. The cap 496611/20000 is too large to establish that
rank, and the finite rankings do not establish it either.
