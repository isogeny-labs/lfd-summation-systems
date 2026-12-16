# The eighth distinct minimum through odd parts 63 at h=2

**Open question.** After the [seventh comparison](seventh_slope.md),
does 43/32 give the next distinct minimum? Seek a uniform positive
gap for every real 1<a<2 outside

    {3/2,5/4,11/8,21/16,15/8,17/16,43/32}.

**Finite-set theorem.** Among all 825 coprime positive odd pairs
p,q≤63, normalized to [1,2) by powers of two, 43/32 is the
unique eighth minimum. Every slope a in this set other than
the first eight satisfies

    d(a) > d(43/32) + log₂(932464/932463).

Indeed the rate R on odd parts satisfies R(p/q)=G 2^(−d(p/q)).
The new comparison gives

    149/6 < 4967/200 < R(7) < 2583/104 < 8966/361 < R(43) < 2285/92.

All other rates in the finite set outside the first seven
are below 149/6 by the row tests below. The gap follows from
(8966/361)/(2583/104)=932464/932463. This also puts 7/4 ninth
in this set. The global comparison is reduced to two odd residue classes below.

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
R(7)<2583/104 and R(43)>8966/361. It uses the same linear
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
43 perform twelve [correction sweeps](sixth_slope.md#a-lower-comparison-with-local-corrections)
with P=6383 f, D=257 Bf−P, unit 10⁸ and a three-unit allowance
on each requested cut. This higher trial threshold gives slack
for rounding. An attempted final comparison at 6383/257 still
failed after 60 sweeps. That failure describes a trial table
only. The accepted lower test uses 8966/361.

The independent final pass checks every stored candidate form
positive definite and compares on all (p+1)/2 targets and
2,490·2,491/2 unordered pairs. It verifies 2583 f−104 Bf
positive definite in 12,405,180 comparisons for 7 and
361 Bf−8966 f positive definite in 68,228,490 comparisons for 43.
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

## Finite examples and handoff

Use a C++17 compiler supporting signed 128-bit integers and
Python 3.9 or later. OpenMP is optional.

```sh
g++ -std=c++17 -O3 check_column_order.cpp -o /tmp/check_column_order
g++ -std=c++17 -O3 -march=native -fopenmp check_minimizer.cpp -o /tmp/check_minimizer
g++ -std=c++17 -O3 -march=native -fopenmp check_close.cpp -o /tmp/check_close
g++ -std=c++17 -O3 -march=native -fopenmp check_adaptive.cpp -o /tmp/check_adaptive
/tmp/check_column_order --eighth
OMP_NUM_THREADS=4 /tmp/check_close
python3 check_close_states.py
OMP_NUM_THREADS=4 /tmp/check_minimizer --eighth
python3 check_eighth_states.py
python3 check_eighth_classes.py
OMP_NUM_THREADS=3 /tmp/check_adaptive --eighth-base
OMP_NUM_THREADS=3 /tmp/check_adaptive --eighth-three
OMP_NUM_THREADS=1 /tmp/check_adaptive --eighth-lifts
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
proposed D=10, L=6 linked shift at 1 on 6,094,848 examples
using c=11 through 15. This last check establishes consistency
of the transitions on these examples only.

The exponent gap above 43/32 now holds on the open octave
outside the listed exceptions, except possibly when the odd
parts give r≡±1 modulo 2,048. For irrational slopes use d=1
and G/2<24.8. For the remaining family the unresolved rate
test is R(1+2^c w)≤2583/104 for every finite c≥11 and w odd.
The shift must handle arbitrarily late deviations. A numerical
iteration alone cannot establish this.
