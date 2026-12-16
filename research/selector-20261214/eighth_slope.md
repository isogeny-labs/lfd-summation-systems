# The eighth distinct minimum at h=2

**Theorem.** For every real 1<a<2 outside
{3/2,5/4,11/8,21/16,15/8,17/16,43/32},

    d(a) > d(43/32) + log₂(932464/932463).

The [seventh comparison](seventh_slope.md) orders the first
seven values, with {1,2} giving the first on the closed octave.
This computer-assisted proof puts 43/32 eighth. Among the 825
coprime positive odd pairs p,q≤63, normalized to [1,2) by powers
of two, it also puts 7/4 ninth.

Indeed the rate R on odd parts satisfies R(p/q)=G 2^(−d(p/q)).
The new comparison gives

    149/6 < 4967/200 < 1366/55 < R(7) < 2583/104 < 8966/361 < R(43) < 2285/92.

All other rates in the finite set outside the first seven
are below 149/6 by the row tests below. The gap follows from
(8966/361)/(2583/104)=932464/932463. This also puts 7/4 ninth
in this set. The rest of the proof handles every other slope.

## Two-sided comparisons

Use the [column transfer](fifth_slope.md#two-close-candidates)
with p=7 or 43 and integer targets 0 through p. The even numerator
T−i+j+pk lies between −1 and 2p+1, so all four branches stay
in this target set. The [integer tests](check_column_order.cpp) give

    4967/200 < R(7)  < 6383/257,
    4967/200 < R(43) < 2285/92.

Each test starts with 48 iterations at scale 10⁸. The two lower
tests apply the [local corrections](sixth_slope.md#a-lower-comparison-with-local-corrections)
to P=4967 f and D=200 Bf−P, with at most 52 sweeps. The final
positive-definiteness tests use all targets and refined ray pairs.

| p | Test | Radius | Refined rays | Comparisons |
|---:|---|---:|---:|---:|
| 7 | Upper | 216 | 2,124 | 36,091,008 |
| 7 | Lower | 96 | 940 | 7,068,800 |
| 43 | Each | 96 | 940 | 38,878,400 |

The absolute comparison entries are bounded by
(260·16+6400)(6·240)²·10⁸<2⁶¹. At radius 96 even adding the
correction allowance 2500 to the first factor keeps the bound
below 2⁶¹. Determinants and intermediate rescaling products use
signed 128-bit integers.

## Separating the overlapping intervals

The [adaptive column comparison](check_close.cpp) gives
1366/55<R(7)<2583/104 and R(43)>8966/361. It uses the same linear
column recurrence B but changes the mesh and stores fewer
entries by symmetry.

### Integer interpolation

Take m=768. Parametrize the half-square by (m,t−m) for 0≤t≤2m
and (3m−t,m) for 2m≤t≤4m. The list in `grid()` and its reflection
give 1,066 base rays. The mesh was chosen by subdividing intervals
where estimates of the single-column norm had large midpoint
interpolation error. Only the given list and the integer checks
matter for the proof.

After choosing the sign of (x,y) so x+y>0 or x+y=0 and x>0, set
r=max(x,y) and h=m(r+y) for x≥y, h=m(3r−x) otherwise. If h/r
lies in the mesh interval [a,a+d), its interpolation coefficients
are (r−v)/m and v/m, with

    v=(h−ar)/d.

The code checks d divides a and m, hence v is integral. The
terminal endpoint is the negative of the first ray. The grid
contains the corner 2m, so interpolation is along one side.
As in the earlier column tests, include the two preimages
(2x,x−y) and (y−x,2y) of every base direction. There are 2,490
refined rays after identifying directions up to nonzero scaling.
Both sides of the comparison are bilinear in the first two
columns on each refined cone pair. It suffices to compare the
quadratic forms in the third column at the refined boundary rays.

### Symmetries

Use coordinates (X,JY,Z) where J exchanges the two components
of a column. At target T and digits i,k take j=(T+i+k) mod 2
and c=(T−i+j+pk)/2. The linear slots now use digits i and 1−j
because J A_j=A_(1−j) J. Exchanging the two slots and replacing
(i,j) by (1−j,1−i) preserves c and permutes the branches. Thus
we can define our candidate by symmetry from unordered pairs.

Complementing all digits sends T to p−T and c to p−c, and
applies J to each column. This commutes with exchange. Store
only T<p/2. For c>p/2, use p−c, negate both base ray indices
modulo 1,066, and reverse the diagonal coefficients of the
resulting quadratic form **before** substitution by A_k. The
mixed coefficient is unchanged. Each of the four interpolated
vertex lookups sorts its two indices. These rules define the
full table without imposing symmetry on arbitrary competitors.

The base mesh is invariant under J up to sign. The preimages
are permuted projectively since J exchanges A₀ and A₁. Thus
interpolation respects these symmetries and the comparison on
the omitted targets and ray pairs follows by homogeneity. The
code never assumes an index order on the appended preimages.

### Final checks and arithmetic

The candidates start with 48 iterations at scale S=10⁸. At
each p perform twelve [correction sweeps](sixth_slope.md#a-lower-comparison-with-local-corrections)
with unit 10⁸ and a three-unit allowance on each requested cut.
At p=7 first check the upper inequality, then take P=2583 f
and D=104 Bf−P. At p=43 use P=6383 f and D=257 Bf−P.

These trial thresholds give slack for rounding. The pilot at 7
still had 11,517,293 failed trial comparisons at the start of
the last sweep. Indeed the upper certificate rules out that
trial threshold as a strict lower bound. At 43 an attempted final
comparison at 6383/257 failed after 60 sweeps. A failure on a
particular table by itself gives no rate bound.

The independent final pass checks every stored candidate form
positive definite and compares on all (p+1)/2 targets and
2,490·2,491/2 unordered pairs. At 7 it verifies positivity of
2583 f−104 Bf before correction and 55 Bf−1366 f after correction,
with 12,405,180 comparisons each. At 43 it verifies positivity
of 361 Bf−8966 f in 68,228,490 comparisons.
The common denominator m² is cleared on both sides.

The edge sums in the parent and child slots are checked to be
at most 2m and 4m respectively. Each quadratic substitution
costs at most a factor four. With four branches the absolute
integer comparison entries are bounded by

    (4·8966+256·361)m² S < 2⁶³.

Even allowing the trial gain of half the base, the analogous
bound is (6·6383+256·257)m² S < 2⁶³. Candidate rescaling,
trial gain products and determinants use signed 128-bit integers.
A vertex times the cut unit fits in signed 64 bits.

## Other pairs through 63

Exclude the seven earlier centers and the two pairs above.
The [row tests](check_minimizer.cpp) check 149 f−6 Lf positive
definite for all 816 remaining pairs. Thus R(p/q)<149/6<4967/200.
The rate comparison follows from the [row cone proof](minimizer.md#a-finite-proof-on-real-cones).
Each test uses 48 iterations, trying radii 8, 12, 24 and 48
until the final check passes. The scales are 3·10¹², 3·10¹¹,
3·10¹¹ and 3·10¹⁰ respectively. The absolute entry bound
(6·72+149)(6·8)²·3·10¹²<2⁶² dominates all four cases.

The choice of denominator matters for integer precision. At
29/47 the earlier radius-8 trial with scale 10¹¹ failed at the
threshold 4967/200 even after 240 iterations. The smaller
coefficients 149 and 6 allow 30 times the scale while testing
a stricter bound. Failure of the first trial alone gives no
lower bound for R(29/47).

## A partition at the new threshold

For odd 2-adic units we use the [low-bit recurrence](reverse.md#the-exact-recurrence).
Write T for its target, i,j,k for the digits, and X,Y,Z for
the columns. Use the [ordinary test](reverse.md#three-residue-tests)
and the [common delayed test](fourth_slope.md#a-common-delayed-test)
with the new parameters below. In both, the [adaptive checker](check_adaptive.cpp)
enforces 24.836538, strictly below 2583/104. The [integer
bounds](fourth_slope.md#integer-bounds-for-nonuniform-meshes)
on the stencils are unchanged. The 96-ray lists are on the same
square and the same coefficient-sum checks apply.

### Ordinary residues

Each representative includes its negative. Every lift of that
residue is covered, using the same choice of target lift for the
four branches in a sum.

| Modulus | Representatives | Rays per slot | Steps |
|---:|---|---:|---:|
| 64 | 25,27 | 36 | 32 |
| 64 | 13,19 | 48 | 40 |
| 64 | 23 | 64 | 40 |
| 128 | 49,61 | 36 | 32 |
| 128 | 59 | 48 | 36 |
| 128 | 29,35,47,55,57 | 48 | 40 |
| 128 | 31,33 | 64 | 40 |
| 128 | 9 | 96 | 40 |
| 256 | 125 | 36 | 36 |
| 256 | 111,113 | 48 | 38 |
| 256 | 63,65 | 64 | 40 |
| 256 | 127 | 96 | 40 |
| 512 | 85 | 64 | 40 |
| 512 | 255 | 96 | 40 |
| 1,024 | 511 | 64 | 44 |
| 2,048 | 1023 | 64 | 46 |

The largest ordinary upper bound in the reference run was
24.836334 at ±47 modulo 128. The last two tests cover first
differences from ±1 at c=9 and c=10. They returned 24.831059
and 24.831548 respectively.

### Delayed residues

After choosing sign write qr=p+2^c w with w odd and c>D
finite. Use L consecutive changes in the shift weight. The
arrays W for L>1 are listed in `eighth_base` and `eighth_three`.
For L=1 use (10000000,9900000).

| p/q | D | L | Rays per slot | Steps | Reference upper |
|---|---:|---:|---:|---:|---:|
| 3 | 7 | 4 | 64 | 42 | 24.831036 |
| 5 | 6 | 2 | 48 | 40 | 24.829990 |
| 1/3 | 8 | 2 | 64 | 46 | 24.834095 |
| 7 | 6 | 1 | 64 | 40 | 24.835581 |
| 11 | 5 | 1 | 64 | 40 | 24.826790 |
| 21 | 6 | 1 | 48 | 32 | 24.827263 |
| 15 | 7 | 1 | 48 | 38 | 24.823946 |
| 17 | 7 | 1 | 48 | 38 | 24.816993 |
| 43 | 7 | 1 | 48 | 40 | 24.833688 |

At 3 the previous L=3 weights on 96 rays gave 24.837014,
which missed the new threshold. The L=4 test verifies
402,653,184 entries. At 43 the test covers every deviation
in the old ordinary class ±43 modulo 256. Among the exact
centers, 7 and 1/3 are bounded by the finite comparisons.
The others belong to the first eight.

These ordinary and delayed families account for 790 and 232
of the 1,024 odd residues modulo 2,048, including the centers
in their respective families. The remaining two are ±1 modulo 2,048.

The largest integer bound printed by the three adaptive commands
is 24836334/10⁶. Since this is smaller than 1366/55, the same
runs put the rates of every covered deviation below R(7).
Here a deviation excludes the exact centers in the delayed
families. This sharper observation uses the actual reported
bounds. The 24.836538 cutoff alone would be insufficient.

## A matrix comparison for every finite delay at 1

Choose the sign so that r=1+2^c w for odd w and finite c≥11.
Use the [linked predictions](seventh_slope.md#linked-predictions-for-every-finite-delay-c9)
with D=10 and L=6. In T=s+t+2^c y take 0≤s≤2, 0≤t<2^c.
Every target has such a decomposition, for instance with s=0.
If δ_j=t_j xor t_(j−1), let P_j store δ_j through δ_(j−5)
in order from low to high bits. Store

    a=floor(t/16) mod 64,   u=s+(t mod 16),    h=P_(c−1) mod 32,
    e=y₀ xor w₁,            l=t_(c−1) xor w₁.

For each common choice b=t₁₀ and z=y₁ xor w₁, use four branches
i,k with

    j=(u+i+k) mod 2,             Δ=k xor e xor l,
    u'=(u−i+j+k)/2+8(a mod 2),  a'=floor(a/2)+32b,
    h'=(2h+Δ) mod 32,           e'=z xor (e k),   l'=e xor k.

Indeed s'=(s+t₀−i+j+k)/2 lies in [0,2] by parity. Shift t
down, inserting y₀ xor k at the top, and remove the low bit of
y+wk to obtain y'. The carry from y₀+k contributes y₀ k to
the new low bit of y'. This gives the claimed e' and preserves
the target recurrence. Use the 64 weights W in
[`Transfer`](check_linked_quadratic.cpp) and put

    V(t) = ∏_(10≤j<c) (W[P_j]/10⁷).

The shift drops P₁₀, determined by the seven bits of a+64b,
and adds 2h+Δ. Consequently V(t')/V(t)=W[2h+Δ]/W[P₁₀].
This holds even at c=11 when the product has one factor.
Overlapping windows merely restrict the choices of b,z, so
checking all four choices covers every possible target.

### A quadratic form on the entire third slot

Use the two symmetries from the [seventh proof](seventh_slope.md#two-symmetries).
In the coordinates X,JY,Z the first two digits are i,1−j.
Swapping those two slots and taking (i,j) to (1−j,1−i)
preserves the child and both weights. Complementation acts by

    (a,u,h,e,l) ↦ (63−a,17−u,h,e,1−l),   (b,z) ↦ (1−b,z xor e).

It applies J to all three columns. Store only a<32 and unordered
pairs of linear rays. For b=1 complement the child, negate both
output ray indices modulo 96, and exchange the diagonal entries
of its matrix before substituting A_k. Sorting the indices at
each lookup implements the exchange symmetry. Exact interpolation
respects both symmetries since J exchanges A₀ and A₁ by conjugation
and permutes the normalized rays up to sign.

Let H be a table of positive definite symmetric 2×2 matrices on
these states and ray pairs. Let P_(i,1−j) interpolate the first
two slots of the child table at the transformed rays. For each
choice of b,z at every stored entry test

    Σ_(i,k) W[2h+Δ] A_kᵀ (P_(i,1−j) H_child) A_k
        ≺ ρ W[P₁₀] H_parent.

Here ≺ means the difference is positive definite. The same
inequalities then hold on the full table. The use of a matrix
keeps the third column Z arbitrary. In particular no sampling of
its direction is needed.

For fixed c the minimum of V is positive. At depth zero finiteness
and positive definiteness give a constant C such that the
[exact column sum](reverse.md#the-exact-recurrence) on every
linear ray pair is bounded by C V(t) ZᵀH Z. At depth n the
bound acquires a factor ρ^n. To prove the induction step, apply
separate convexity and homogeneity of the exact child sum in
the linear slots, use the previous bound at the rays, and apply
the displayed inequality with the actual b,z. The table itself
needs no convexity. Both basis directions occur up to scaling.
Thus the Frobenius sum has the same growth bound and R(r)≤ρ.
The constant C may depend on c, while ρ is independent of c.

### Exact arithmetic

The [adaptive stencils](check_adaptive.cpp) round nonnegative
coefficients upward to multiples of 1/Q, Q=2²⁵. Increasing them
preserves the matrix upper bound by positive definiteness.
Interpolate the second slot, then the first. At each blend
truncate all three signed entries towards zero and add 2 to
both diagonal entries. Each truncation error has absolute row
sums less than 2, so the result dominates the exact blend.
Nonnegative combinations and congruence preserve this order.
It suffices to check the rounded inequalities at stored entries
even if the rounding breaks symmetry.

With B=4·10⁷ the input entries have magnitude ≤B. The stencil
sums are ≤3Q, so the two blend bounds are 3B+2 and 9B+8.
Each substitution by A_k costs at most a factor four in absolute
entry size. For ρ=2583/104, clearing the denominator gives the
signed entry bound

    10⁷ (2583 B + 104·16·(9B+8)) = 7023600133120000000 < 2⁶³.

The blend numerators also fit in signed 64 bits. Positivity
compares the product of the diagonal entries with the square of
the mixed entry in signed 128 bits and checks the leading entry
is positive.

### Results

The pilot starts with diagonal entries 1 and mixed entry
−0.4384471872. It runs 72 sweeps on 16 rays, interpolates to
96 rays, then runs up to 56 sweeps. Every fourth fine sweep it
can stop if a sample falls below 24.83627. At each step it
combines two competing forms by adding the positive part of
their difference in a fixed metric to the second form. The
verifier uses the listed integer weights directly. It makes no
assumptions about how the weights or candidate matrices were
obtained.

After normalization and truncation the verifier checks all
73,728·4,656=343,277,568 matrices positive definite. It then
tests all four choices per entry. **All 1,373,110,272 integer
comparisons passed at ρ=2583/104** after 32 fine sweeps.
This proves R(1+2^c w)≤2583/104 for every finite c≥11 and odd w.
An earlier set of weights passed at 1565/63, but missed the
tighter bound in 370,696,400 comparisons after 44 sweeps.
The successful weights were calibrated on a 32-ray pilot.

### Conclusion

For a rational slope strictly inside the octave the odd parts
give a positive ratio r≠1. The partition now covers all 1,024
odd residues. In the delayed classes either the deviation is
finite or the ratio equals the center up to sign. The exact
centers still needed are 7 and 1/3. Their rates are below
2583/104 by the finite tests. For an irrational slope d=1
and G/2<24.8 by the [row estimate](neighborhoods.md#arbitrary-translates-and-rounding).
Hence in every required case G 2^(−d(a))≤2583/104. Dividing
the strict lower bound on R(43) by this quantity proves the
claimed uniform gap.

**Consequence for the seventh minimum.** Outside the first
seven centers all other rates are below 1565/63 or bounded
by it, including R(43)<2285/92<1565/63. Hence the exponent
gap in the [seventh theorem](seventh_slope.md) can be increased
to log₂(133056/133025), using (2112/85)/(1565/63).

## Finite examples and handoff

Use a C++17 compiler supporting signed 128-bit integers and
Python 3.9 or later. OpenMP is optional. Allow 9 GiB of memory
for the full matrix check alone.

```sh
g++ -std=c++17 -O3 check_column_order.cpp -o /tmp/check_column_order
g++ -std=c++17 -O3 -march=native -fopenmp check_minimizer.cpp -o /tmp/check_minimizer
g++ -std=c++17 -O3 -march=native -fopenmp check_close.cpp -o /tmp/check_close
g++ -std=c++17 -O3 -march=native -fopenmp check_adaptive.cpp -o /tmp/check_adaptive
g++ -std=c++17 -O3 -march=native -fopenmp check_linked_quadratic.cpp -o /tmp/check_linked_quadratic
g++ -std=c++17 -O3 -fopenmp check_quadratic_sample.cpp -o /tmp/check_quadratic_sample
/tmp/check_column_order --eighth
OMP_NUM_THREADS=4 /tmp/check_close
python3 check_close_states.py
OMP_NUM_THREADS=4 /tmp/check_minimizer --eighth
python3 check_eighth_states.py
python3 check_eighth_classes.py
OMP_NUM_THREADS=3 /tmp/check_adaptive --eighth-base
OMP_NUM_THREADS=3 /tmp/check_adaptive --eighth-three
OMP_NUM_THREADS=1 /tmp/check_adaptive --eighth-lifts
OMP_NUM_THREADS=1 /tmp/check_quadratic_sample
OMP_NUM_THREADS=4 /tmp/check_linked_quadratic
```

The [finite checks](check_eighth_states.py) compare depth-16
to depth-12 normalized masses by exact rational arithmetic.
The eighth estimate changes when the search expands.

| Model | Through 31 | Through 63 |
|---|---|---|
| Entry | 7/4 at 0.990940454 | 43/32 at 0.990882166 |
| Column | 7/4 at 0.991592963 | 43/32 at 0.991338768 |

At both search sizes the first seven places agree with the
earlier proofs. Through 63 both finite models put 7/4 ninth.
An independent direct autocorrelation calculation agreed on
these ranks. The script also compares the low-bit recurrence
with direct products at depths 1 through 6 on all 8 and 44
targets, giving 312 checks. At target zero and depth 6 the
values are 93,889,109,304 and 440,917,735,504 respectively.

The [geometry checks](check_close_states.py) reconstruct the
interpolation weights by determinants on the actual grid. A
small nonuniform grid checks 16,848 expanded comparisons using
all targets and ordered pairs. Three evaluation vectors recover
the full quadratic including its mixed term. The integer cone
tests above establish the ordering at infinite depth.

The [class checks](check_eighth_classes.py) partition all
odd residues modulo 2,048. They test 1,184,256 raw transitions
for the nine delayed families in the table. They also check the
D=10, L=6 linked shift at 1 on 6,094,848 examples
using c=11 through 15. This last check establishes consistency
of the transitions on these examples only.

The [expanded check](check_quadratic_sample.cpp) independently
reconstructs the signed-square geometry for 8, 16 and 96 rays,
checking 240 image stencils including reflection and rounding.
It expands an eight-ray table into the original coordinates at
c=18, w=1, computes the substitutions on three vectors, and
checks the rounded blends against rational interpolation.
All 10,616,832 comparisons on the random test table matched
the packed implementation, including 53,760 positives and
10,563,072 failures. This checks the implementation on both
sides of the test.

For a ninth-place comparison the remaining issue is to move
the linked bound strictly below 1366/55 with a uniform margin.
The largest ordinary or other delayed bound, 24.836334, is
already below this threshold. The sampled value 24.836168
at the last fine sweep suggests retesting with a smaller cap.
Only the exact matrix inequalities can certify that improvement.
