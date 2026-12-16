# Ranks sixteen through eighteen on a restricted octave

At h=2 retain the endpoints and every irrational real
slope. For rationals in [1,2] write r for the ratio of
the reduced odd parts. Exclude only the following sets.

1. For any (p,q,D) in the list below, qr≡±p modulo
   2^(D+1) but qr≠±p. The five centers themselves stay in.

       (1,3,9), (5,1,6), (9,1,6), (11,1,8), (43,1,7).

2. The exact odd parts 2^c±1 with 9≤c<2,040,000.
3. After choosing sign, r=1+2^c w for finite c≥16,
   where w is an odd unit different from both 1 and −1.

**Theorem.** On this set the unique sixteenth, seventeenth
and eighteenth minimizers are respectively **257/256,
255/128 and 127/64**. With d the infinite-depth exponent,

    d(255/128) > d(257/256) + log₂(1+2^(−128)),
    d(127/64) > d(255/128) + log₂(1+2^(−125)),
    d(a) > d(127/64) + log₂(1+10⁻⁸)

for every remaining a in the set outside the first
eighteen. The exclusions are unresolved for the full
ranking. This theorem does not say that the excluded
slopes beat any of these three candidates.

## Exhaustion

The [first fifteen](fourteenth_slope.md) remain in the
set. The [direct comparisons](sixteenth_slope.md) give
the first two gaps. The [lower bound and endpoint proof](endpoint208.md)
give R(127)>1762/71 and the last gap for both exact
sequences at c≥2,040,000. Otherwise it suffices to prove
R≤24.8166, since 24.8166·(1+10⁻⁸)<1762/71.

Use the [partition modulo 4096](thirteenth_slope.md#residue-partition).
All 1,536 ordinary residues now have cap 24.815982.
This follows from the retained integer bounds and five
new comparisons below. Among the 508 delayed residues,
184 correspond to the five groups in exclusion 1. Keep
their exact centers. For all other finite deviations in
the delayed part the largest bound is 24.816512, using
the refinements at 17 and 63 below.

The exact centers in this part of the partition are the
fourteen nonendpoint winners from the first fifteen, the
three claimed winners, 13, 129, 1/3, and the four excluded
centers 511,513,1023,1025. At 13 and 129 use the
[direct bounds](sixteenth_slope.md), and at 1/3 use the
new bound below.

The four other residues are ±1 modulo 2048. Apart from the
endpoints write r=1+2^c w after choosing sign, with c≥11
finite and w odd. The two exact signs were treated above
or excluded. For nonexact w use the [bounds for finite
deviations at 11≤c≤15](fourteenth_slope.md#ordinary-residues-and-the-first-endpoint-deviations),
whose maximum is 24.815199. The third exclusion covers
the rest. For real irrationals the rate is below 24.8.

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

## Finite scope and reproduction

Of the 13,600,523 coprime positive odd pairs through
8191, the theorem covers **12,378,638**. In this box
exclusion 3 cannot occur since the sum of the odd parts
is less than 65536. There are nine excluded exact centers
from 511 through 8191. To count exclusion 1, count all
pairs in each signed progression and subtract the primitive
counts in boxes scaled down by each odd common divisor
greater than one. Odd rescaling preserves every congruence.
Restore the five exact centers. The [partition checker](check_restricted18.py)
compares this computation to the independent census modulo
65536. In the smaller box through 257, 1,165 pairs remain
excluded.

In addition to the [direct checks](sixteenth_slope.md#reproduction)
and [endpoint checks](endpoint208.md#reproduction), run

```sh
g++ -std=c++17 -O3 -march=native check_minimizer.cpp -o /tmp/third18
/tmp/third18 --sixteenth
g++ -std=c++17 -O3 -march=native -fopenmp check_sixteenth_delay.cpp -o /tmp/res18
OMP_NUM_THREADS=3 /tmp/res18 --ordinary
OMP_NUM_THREADS=2 /tmp/res18 --late63
python3 -B check_restricted18.py
```
