# Testing the eighth distinct minimum at h=2

**Open question.** After the [seventh comparison](seventh_slope.md),
does 43/32 give the next distinct minimum? Seek a uniform positive
gap for every real 1<a<2 outside

    {3/2,5/4,11/8,21/16,15/8,17/16,43/32}.

**Partial result.** Among all 825 coprime positive odd pairs
p,q≤63, only 7/4 and 43/32 remain candidates for eighth place.
The bounds below overlap. They leave open their order, the
possibility of a tie and the comparison with larger pairs.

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
/tmp/check_column_order --eighth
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

The finite rankings do not prove an asymptotic order. The
next test is R(43)>6383/257, which would separate the two
remaining small pairs. Even then a global proof requires
improving the seventh comparison's uniform bounds and treating
arbitrarily late deviations, including those from ±43.
