# Ranks sixteen through eighteen on a restricted octave

At h=2 retain the endpoints and every irrational real
slope. For rationals in [1,2] write r for the ratio of
the reduced odd parts. Exclude only the exact odd
parts 2^c±1 with 19≤c<263,825. See the
[full-octave reduction](finite18.md) for the consequences.

In particular the ranking below holds for **all 55,701,461,811
reduced positive odd pairs through 524285**, including the
entire 8191 box of the two finite models.

**Theorem.** On this set the unique sixteenth, seventeenth
and eighteenth minimizers are respectively **257/256,
255/128 and 127/64**. With d the infinite-depth exponent,

    d(255/128) > d(257/256) + log₂(1+2^(−128)),
    d(127/64) > d(255/128) + log₂(1+2^(−125)),
    d(a) > d(127/64) + log₂(1+10⁻⁸)

for every remaining a in the set outside the first
eighteen. The [full sixteenth theorem](full_sixteenth.md)
now handles the excluded centers for rank 16. The
[full seventeenth theorem](full_seventeenth.md) handles
them for rank 17. They remain candidates for rank 18.

## Exhaustion

The [first fifteen](fourteenth_slope.md) remain in the
set. The [direct comparisons](sixteenth_slope.md) give
the first two gaps. The [lower bound and endpoint proof](endpoint208.md)
give R(127)>7321/295 and the last gap for both exact
sequences at c≥263,825. Otherwise it suffices to prove
R≤24.8169, since 24.8169·(1+10⁻⁸)<1762/71<7321/295.

Use the [partition modulo 4096](thirteenth_slope.md#residue-partition).
All 1,536 ordinary residues now have cap 24.815982.
This follows from the retained integer bounds and five
new comparisons below. In the 508 delayed residues,
every finite deviation has cap 24.816512. The new tests
cover the 184 residues at 1/3, 5, 9, 11 and 43 as well as
the earlier refinements at 17 and 63.

The exact centers in this part of the partition are the
fourteen nonendpoint winners from the first fifteen, the
three claimed winners, 13, 129, 1/3, 511, 513, 1023 and
1025. At 13 and 129 use the [direct bounds](sixteenth_slope.md).
The other required upper bounds appear below.

The four other residues are ±1 modulo 2048. Apart from the
endpoints write r=1+2^c w after choosing sign, with c≥11
finite and w odd. For 11≤c≤15 use the center checks below
at w=±1 and the [finite deviations](fourteenth_slope.md#ordinary-residues-and-the-first-endpoint-deviations)
with maximum 24.815199 otherwise. At c≥16 use the [high-register tests](high18.md)
for every w≠±1. For w=±1 use the direct tests through
c=18 and the exact tail bound from 263,825 onward. For real irrationals
the rate is below 24.8.

## New integer tests

Use [the ordinary rule](eighth_slope.md#ordinary-residues)
with the [same arithmetic](check_adaptive.cpp).
Each [new test](check_sixteenth_delay.cpp) takes 48 sweeps.
Bounds in this table are in millionths. The two signs and
all higher lifts are included.

| Modulus | Representative | Rays | Entries | Bound |
|---:|---:|---:|---:|---:|
| 128 | 49 | 64 | 16,777,216 | 24808836 |
| 128 | 59 | 64 | 16,777,216 | 24808253 |
| 128 | 61 | 64 | 16,777,216 | 24807211 |
| 256 | 47 | 64 | 33,554,432 | 24807535 |
| 256 | 81 | 64 | 33,554,432 | 24809209 |
| 512 | 239 | 48 | 28,311,552 | 24780191 |
| 512 | 193 | 48 | 28,311,552 | 24804068 |

In each of the old classes ±p modulo 256 at p=17 and 63,
a deviation at exactly bit eight has the representative
256−p modulo 512. These are the last two ordinary tests.
At every later finite deviation use the [one-change rule](eighth_slope.md#delayed-residues)
at D=8 with 64 rays, weights (10000000,9900000) and
44 sweeps. At 17 retain the bound 24.805303. At 63 the
384 states give 100,663,296 entries and bound 24.816512.
The integer sizes are unchanged from the test at 17.
These are the observed maxima. The executable requires
at most 24.810000 for the ordinary runs and 24.816600
at 63. Both acceptance thresholds suffice for the theorem.

At the exact center 1/3 use the [row test](check_minimizer.cpp)
of the fourteenth proof at radius 12 and scale 6·10¹⁰.
After 48 steps the six carries and 144 directions per
slot give 124,416 positive tests of 3102P−125C. The
absolute entry bound is (125·72+3102)·72²·6·10¹⁰<2⁶².
This proves R(1/3)<24.816 and also passed a build with
undefined-behavior sanitization.

## Five delayed families

Use the [delayed rule](eighth_slope.md#delayed-residues)
for qr=p+2^c w with w odd and c>D finite, after choosing
the sign. One change uses weights (10000000,9910000)
at 9 and 43, and (10000000,9900000) at 11. Use two
changes with (10000000,9859449,9947682,9911304) at 5
and (10000000,9876766,9948135,9928259) at 1/3.

| p/q | D | Rays | Sweeps | Entries | Bound in millionths |
|---:|---:|---:|---:|---:|---:|
| 9 | 6 | 64 | 44 | 22,020,096 | 24805036 |
| 43 | 7 | 64 | 44 | 56,623,104 | 24804558 |
| 5 | 7 | 96 | 46 | 268,959,744 | 24816369 |
| 11 | 8 | 96 | 44 | 247,726,080 | 24816366 |
| 1/3 | 9 | 96 | 46 | 948,436,992 | 24815207 |

At 5 the unsplit D=6 candidate reached only 24.817012.
A deviation at exactly bit seven gives ±123 modulo 256.
Its ordinary check with 48 rays and 48 sweeps gave
24.785916 on 14,155,776 entries. All later finite
deviations use the D=7 row. The six runs together check
1,557,921,792 entries and require an upper bound at most
24.8166. Each of the four terms is at most 81·10⁷ by
the earlier interpolation bounds. After weighting and
division the ceiling is at most 3,410,526,316, below 2³².

The [independent sample](check_delay18_sample.cpp) tests
864 interpolation stencils, 372,736 overlapping-window
transitions and 32,320 expanded branches. All 1,067,008
eight-ray integer maxima matched, including the split at 5.
The sample also passed with undefined-behavior sanitization.

## Exact centers through delay eighteen

Use the [fixed-center comparison](check_two_centers.cpp)
with the [same folding and convexity proof](tenth_slope.md#exact-centers-through-delay-16).
Use 52 sweeps for c≤16 then 60 for c=17 and 68 for c=18. At p=2^c±1 there are
(p+1)/2 folded targets and m(m+1)/2 unordered ray pairs.
For the 128-ray grid use the linear directions of the
[fine trace](fine_trace.md). At c=10 instead take equally
spaced ticks on the square, step six at 1023 and five at
1025. The 96-ray grid is unchanged.

| c | Rays at −, + | Comparisons at − | Comparisons at + |
|---:|---:|---:|---:|
| 9 | 128, 128 | 2,113,536 | 2,121,792 |
| 10 | 240, 288 | 14,807,040 | 21,349,008 |
| 11 | 128, 128 | 8,454,144 | 8,462,400 |
| 12 | 128, 128 | 16,908,288 | 16,916,544 |
| 13 | 128, 128 | 33,816,576 | 33,824,832 |
| 14 | 96, 96 | 38,141,952 | 38,146,608 |
| 15 | 96, 96 | 76,283,904 | 76,288,560 |
| 16 | 96, 96 | 152,567,808 | 152,572,464 |
| 17 | 96, 96 | 305,135,616 | 305,140,272 |
| 18 | 96, 96 | 610,271,232 | 610,275,888 |

Each parent P and each difference 248169P−10000C is
positive definite, where C includes the upward rounding
of the child sum. The [blend bounds](eighth_slope.md#exact-arithmetic)
give absolute difference entries at most
248169B+10000·16·(9B+8)<2⁴⁶ with B=4·10⁷.
The independent checks cover 4,190,288 unfolded branches
and 1,504 stencils. All 2,523,598,464 matrix comparisons
are required. Both c=10 tests failed on the 128-ray grid.
These failures only reject the coarser certificates.

## Finite scope and reproduction

Every excluded pair has denominator one and numerator
at least 524287. This covers all 55,701,461,811 ordered
reduced odd pairs in the box through 524285, as well as
every reduced odd pair of any height with denominator
greater than one. There are 27,850,812,569 covered
pairs of sum below 524288. The [partition checker](check_restricted18.py) groups
pairs by their exact odd gcd, and compares the 8191 count
with the independent census. The results here concern
infinite-depth rates. The finite-model census still uses
the original box through 8191.

In addition to the [direct checks](sixteenth_slope.md#reproduction)
and [endpoint checks](endpoint208.md#reproduction), run

```sh
g++ -std=c++17 -O3 -march=native check_minimizer.cpp -o /tmp/third18
/tmp/third18 --sixteenth
g++ -std=c++17 -O3 -march=native -fopenmp check_sixteenth_delay.cpp -o /tmp/res18
OMP_NUM_THREADS=3 /tmp/res18 --ordinary
OMP_NUM_THREADS=2 /tmp/res18 --late63
OMP_NUM_THREADS=2 /tmp/res18 --remaining
g++ -std=c++17 -O2 -fsanitize=undefined -fno-sanitize-recover=all check_delay18_sample.cpp -o /tmp/delay18sample
/tmp/delay18sample
g++ -std=c++17 -O3 -march=native -fopenmp -ffp-contract=off check_two_centers.cpp -o /tmp/centers18
OMP_NUM_THREADS=2 /tmp/centers18 --early18
OMP_NUM_THREADS=2 /tmp/centers18 --late18
OMP_NUM_THREADS=4 /tmp/centers18 --delay18
g++ -std=c++17 -O2 check_high_sample.cpp -o /tmp/edges18
/tmp/edges18 centers18
python3 -B check_restricted18.py
```
