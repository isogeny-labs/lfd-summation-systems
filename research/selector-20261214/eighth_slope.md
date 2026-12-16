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
in this set. Comparison with arbitrary larger odd parts is open.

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

## Finite examples and handoff

Use a C++17 compiler supporting signed 128-bit integers and
Python 3.9 or later. OpenMP is optional.

```sh
g++ -std=c++17 -O3 check_column_order.cpp -o /tmp/check_column_order
g++ -std=c++17 -O3 -march=native -fopenmp check_minimizer.cpp -o /tmp/check_minimizer
g++ -std=c++17 -O3 -march=native -fopenmp check_close.cpp -o /tmp/check_close
/tmp/check_column_order --eighth
OMP_NUM_THREADS=4 /tmp/check_close
python3 check_close_states.py
OMP_NUM_THREADS=4 /tmp/check_minimizer --eighth
python3 check_eighth_states.py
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

For a global result it suffices to bound R by 2583/104 outside
the first eight centers. The [seventh proof](seventh_slope.md)
only gives 24.847 there. Test ordinary lifts and every finite
first difference from the centers, including ±43, at a lower
threshold. No failure of a relaxed upper test by itself implies
a counterexample.
