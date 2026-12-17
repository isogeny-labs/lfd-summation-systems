# The sixth distinct minimum at h=2

**Theorem.** For every real 1<a<2 outside
{3/2,5/4,11/8,21/16,15/8},

    d(a) > d(15/8) + log₂(91125/91124).

The [fifth comparison](fifth_slope.md) places the dyadic
endpoints, 3/2, 5/4, 11/8 and 21/16 first. This computer-assisted
proof puts 15/8 next. It uses

    6213/250 = 24.852 < 2187/88 < R(15) < 4921/198,
    R(r) ≤ 6213/250 for all odd units outside
    {±1,±3,±5,±11,±21,±15}.

Indeed the ratio (2187/88)/(6213/250) reduces to 91125/91124.
As in the fifth proof, remove powers of two from rational slopes
and use R(p/q)=G 2^(−d(p/q)) on positive odd parts. For real
irrational slopes use d=1 and G/2<24.8.

## A lower comparison with local corrections

Use the [exact low-bit column transfer](fifth_slope.md#two-close-candidates)
B at p=15, on integer targets from 0 through 15. The existing
upper certificate has mesh radius 72. For the lower test use
radius 156 and the same 48 initial iterations at scale 10⁸.
The first two columns each have 624 initial rays and 1,532
refined rays, and the third remains an exact quadratic.

The [column verifier](check_column_order.cpp) tries to improve
the initial table by decreasing vertex forms at failed comparisons.
At each refined pair let

    P = 2187 f,      D = 88 Bf − P

with the common positive interpolation denominator cleared.
Where D fails positive definiteness, search by bisection for
a small integer j between 0 and U/2, U=10⁷, that makes
D+trunc(jP/U) positive definite. Truncate each entry toward zero.
Mark every vertex contributing to P with the largest requested
cut j+2. After scanning the pairs, scale the three entries of
each marked vertex form by (U−cut)/U, truncating toward zero.

Changing a vertex also affects child sums, so repeat for at most
52 sweeps. This is only a way of finding a candidate. No claim
of monotonicity after truncation or convergence is needed.
The verifier separately requires a positive candidate and
88 Bf−2187 f positive definite at all 16·1532²=37,552,384
target and refined-ray pairs. The cone argument then gives the
strict lower bound at infinite depth.

The cuts cannot increase the absolute entry bound 10⁸. The
comparison and any trial correction have absolute entries at
most (200·16+5000+2500)(6·156)²·10⁸<2⁶⁰. Products by j and
determinants use signed 128-bit integers. An independent trial
used generalized eigenvalues to choose the cuts and confirmed
the same lower threshold by a full integer comparison.
A smaller trial with radius 120 and 28 integer correction
sweeps failed the final test at 2187/88. This only rules out
that particular trial table.

## All competing directions

Retain the [partition](fifth_slope.md#covering-the-odd-units)
and the [linked prediction at 1](fifth_slope.md#linking-consecutive-predictions-at-1).
The [adaptive verifier](check_adaptive.cpp) checks all ordinary
and delayed tests in that partition at 24.852, except the separate
delayed 11 test which already gives 24.842238. The six changes
below use the same shift depths and weight arrays as before.
The last column rounds the upper bounds from a reference run
further upward.

| Class up to sign | Rays per slot | Steps | Upper bound |
|---|---:|---:|---:|
| 23 mod 64 | 48 | 38 | 24.8418 |
| 7 mod 64 | 64 | 38 | 24.8430 |
| 9 mod 64 | 64 | 38 | 24.8421 |
| 43 mod 256 | 64 | 38 | 24.8433 |
| Deviations from 5, c≥7 | 64 | 36 | 24.8426 |
| Deviations from 1/3, c≥9 | 64 | 46 | 24.8435 |

The largest ratio was below 24.85191 at the delayed test for 3.
The test at 1 still uses the two linked bits. The shift arguments
hold for arbitrarily late deviations, including from 15 itself.
The exact centers 17 and 1/3 have R<24.85 by the 207 small-pair
tests in the [row verifier](check_minimizer.cpp). The other
exact signed centers are excluded. This completes the partition.

## Reproduction and handoff

Use the same requirements as the fifth comparison, including
16 GB of memory for the linked test. The adaptive command can
also be split into `--sixth-base` and `--sixth-linked`.

```sh
g++ -std=c++17 -O3 check_column_order.cpp -o /tmp/check_column_order
g++ -std=c++17 -O3 -fopenmp check_adaptive.cpp -o /tmp/check_adaptive
g++ -std=c++17 -O3 -fopenmp check_minimizer.cpp -o /tmp/check_minimizer
g++ -std=c++17 -O3 -fopenmp check_second.cpp -o /tmp/check_second
/tmp/check_column_order --sixth
OMP_NUM_THREADS=3 /tmp/check_adaptive --sixth
OMP_NUM_THREADS=3 /tmp/check_minimizer --fifth
OMP_NUM_THREADS=3 /tmp/check_second --fourth
python3 check_fifth_states.py
python3 check_sixth_states.py
```

The fifth comparison's Python tests apply unchanged because
the partition and all shift states are the same. The [new
finite examples](check_sixth_states.py) compare the low-bit
recurrence with direct word products at all 16 targets and
depths 1 through 6. They use the terminal function

    (T+1) ‖x‖₁ ‖y‖₁ ‖z‖₂²

on initial columns (1,2), (−3,1), (2,−1). For example the
sum at target 0 is 11,776 at depth 1 and 175,564,770,904 at
depth 6. The factor T+1 checks the final carry. These 96 tests
check finite identities only.

The exponent gap does not supply a uniform finite-depth prefactor.
A natural next test is a two-sided comparison at 17/16.
A seventh minimum requires a new uniform bound below its rate.
