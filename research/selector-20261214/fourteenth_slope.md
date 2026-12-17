# The fourteenth and fifteenth distinct minima at h=2

**Theorem.** On the entire real octave [1,2], **85/64**
and **33/32** are the unique fourteenth and fifteenth
distinct minimizing slopes respectively. Count the two
endpoints as one minimum. The [first thirteen](full_thirteenth.md) were
established previously. The gaps satisfy

    d(33/32) > d(85/64) + log₂(347501/347500),
    d(a) > d(33/32) + log₂(1+2^(−134))

for every real a in [1,2] outside the first fifteen. In
particular these rankings hold at infinite depth for all
**435,156,651** reduced positive odd pairs with p+q<65536,
including the **3,398,953** pairs through 4095. See the
[independent counts](check_thirteenth_partition.py).

The two *finite* models disagree with this ranking in the
4095 box. Both give false predictions at ranks 14 and 15.
The proof below concerns the infinite-depth exponent.

## Separating 33

For R=G·2^(−d), use the [previous bounds](thirteenth_slope.md)
and the following new comparison at 33.

    R(31) > 9929/400 > R(85) > 49643/2000 > 695/28 > R(33)
          > (248212/10000)(1+2^(−134)).

Apply the [matrix correction](tenth_slope.md#matrix-corrections-at-9)
to [the folded test](check_close.cpp) with uniform radius
m=256 and scale S=5·10⁹. After 52 ordinary iterations check
695P−28C positive definite for each interpolated parent P
and child sum C. Then take 24 steps with a frozen correction,
followed by six pairs of steps with a new correction per pair.
Check 10000C−248212P positive definite. The 1,024 base rays
give 2,554 refined directions. Both passes covered all
17·2554·2555/2 = 55,466,495 inequalities. The larger
lower threshold 4443/179 failed on this candidate. This
does not give an upper bound on the true rate.

The [earlier integer bounds](effective_delays.md#a-stronger-lower-comparison)
on candidate generation apply since m≤320. The larger
pre-narrowing bound (4·248212+256·10000)m²S is below 2⁷⁰.
The differences are formed in signed 128 bits, checked to
fit signed 64 bits and tested with signed 128-bit products.
Each positive difference has determinant at least one and
trace below 2⁶⁴, so its smallest eigenvalue exceeds 2^(−64).
The parent norm is at most its trace, bounded by 8m²S.
Since 248212·8m²S·2⁶⁴<2¹³⁴ the asserted relative shift
preserves strict positivity. The first gap follows from
(49643/2000)/(695/28)=347501/347500.

At 1/3 the [row test](check_minimizer.cpp) with radius 12,
scale 6·10¹⁰ and 48 steps gives R(1/3)<1241/50. The 6 carries
and 144 directions per slot give 124,416 tests of 1241P−50C.
The entry bound is (50·72+1241)·72²·6·10¹⁰<2⁶¹.
Both this and the prior 695/28 test passed a build with
undefined-behavior sanitization.

## Ordinary residues and the first endpoint deviations

Use the [partition](thirteenth_slope.md#residue-partition).
All ordinary and noncentral delayed tests on the 2,044
residues outside ±1 modulo 2048 have upper bound at most
24.8212. At the centers remove the ranked values, use the
new test at 1/3, and keep the 24.8212 bound on 13 and
2^c±1 for 7≤c≤10. The [irrational bound](reverse.md#reduction-to-four-upper-bounds)
is 24.8.

Of the four remaining odd residues modulo 4096 choose the
sign with r≡1 modulo 2048. Equality with 1 gives the endpoints. Otherwise
write r=1+2^c w with w odd and finite c≥11. First suppose
11≤c≤15. Up to sign every
such r is either a center p=2^c±1 or a deviation p+2^j z
with j>c+1 finite and z odd. This follows by choosing the
lift from w modulo 4. It includes arbitrary later digits.

For deviations use the [folded test](folded_delay.md#finite-deviations-at-the-two-lifts)
at D=c+1 and 32 rays. Keep the 44 steps and both weights.
The stored count per sign is (2^c+p+1)·528·32. Here are
the integer maxima divided by 10⁶. The tests at c=14,15
are retained from the earlier calculation.

| c | p=2^c−1 | p=2^c+1 |
|---:|---:|---:|
| 11 | 24.814554 | 24.815055 |
| 12 | 24.814793 | 24.815199 |
| 13 | 24.814508 | 24.814853 |
| 14 | 24.814789 | 24.815074 |
| 15 | 24.814896 | 24.815154 |

The six new tests cover 968,985,600 entries. The executable
uses the earlier acceptance threshold. The separate log
check below requires the six final bounds to be at most
24.8212. The independent carry and stencil checks include
8,389,312 branches and 2,520 unfolded comparisons.

At the exact centers keep the [direct checks through 14](thirteenth_slope.md#the-first-endpoint-deviations)
and apply the [same test](check_two_centers.cpp) at c=15.
With 96 rays and 52 sweeps at each sign, all 152,572,464
inequalities passed at 248212/10000. The integer bounds
are unchanged and the independent target check covered
262,152 branches. This proves the cap outside the first fifteen
except for c≥16.

## All remaining endpoint deviations

Fix a finite c≥16 after the sign choice above. The following
two comparisons use the same cap 248212/10000.

* If w is 1 or −1 exactly, the [ten-step signed proof](signed_triples.md)
  treats both signs for every such c at once. The parent
  is already positive for c≥16. Direct evaluation of short
  suffixes allows the same test to cover all longer suffixes.
* For every other w, the [linked tests](linked_lifts.md)
  use two lifts of 5 modulo 8 after normalizing the sign
  of w, or a second finite delay when w≡±1 modulo 8.
  The latter delay has no upper limit.

The cases exhaust the odd units. In particular no bound
on the numerator, denominator or position of the next
nonzero digit is needed. Thus every real slope outside the
first fifteen has rate at most 248212/10000. The strict
lower bound at 33 and the separation of 85 from 33 now
give the two global gaps and uniqueness.

## Independent finite census

Use both [models](thirteenth_slope.md#exhaustive-finite-examples)
at widths 12 and 16 on coprime positive odd p,q≤4095. Both
have 16,365 distinct scores. In each model two pairs are
tied exactly when their residues p/q agree up to sign modulo
65536. There are 176,301,092 unordered ties at equal residues
and 176,501,314 at opposite residues. The two largest groups
have size 455 at representatives 3641 and 32759.

The [direct test](check_tenth_ranks.cpp) computes one mass per
represented class, sorts all pairs by exact quotients and
checks the cross-products of every tied pair modulo 65536.
All index and inverse products are below 2²⁸. Signed sums
of cross-products have magnitude below 2²⁵. The [independent
test](check_fourteenth.py) uses packed correlations and
rational arithmetic, distinguishes all 16,384 possible
classes in each model and counts the two orientations in
each represented class separately.

| Residue up to sign | Positive | Negative | Entry rank | Column rank |
|---:|---:|---:|---:|---:|
| 31 | 67 | 66 | 37 | 41 |
| 85 | 109 | 109 | 27 | 35 |
| 33 | 125 | 124 | 42 | 47 |
| 127 | 98 | 97 | 49 | 64 |
| 129 | 114 | 113 | 48 | 65 |

Entry ranks 14 and 15 give residues 8189 and 24579 with
341 pairs each. Up to sign all are deviations from 3 at
bit 13. Column ranks 14 and 15 give 17 and 32751 with 242
and 241 pairs respectively. One pair is the earlier center
17. The other 482 deviate from 17 at bits 16 and 15.
Hence 1,164 of the 1,165 predictions have R≤24.816993
by the delayed bounds at 3 and 17. None has either rank
at infinite depth.

## Reproduction

Start with the [previous checks](full_thirteenth.md#reproduction).
The [arithmetic check](check_fourteenth_bounds.py) includes
7,662 independent ray projections and 6,664 expanded
comparisons on a small grid. Run the large tests sequentially.

```sh
python3 -B check_fourteenth.py
python3 -B check_fourteenth_bounds.py
python3 -B check_thirteenth_partition.py
g++ -std=c++17 -O3 -march=native check_tenth_ranks.cpp -o /tmp/ranks14
/tmp/ranks14 --fourteenth
g++ -std=c++17 -O3 -march=native check_minimizer.cpp -o /tmp/row14
/tmp/row14 --fourteenth
g++ -std=c++17 -O3 -march=native -fopenmp -ffp-contract=off check_close.cpp -o /tmp/close14
export OMP_NUM_THREADS=2
/tmp/close14 --fourteenth
g++ -std=c++17 -O3 -march=native -fopenmp check_folded_delay.cpp -o /tmp/fold14
python3 -B check_folded_delay.py /tmp/fold14
for c in 11 12 13; do /tmp/fold14 "$c" || exit 1; done > /tmp/fold14.log
python3 -B check_fourteenth_bounds.py /tmp/fold14.log
g++ -std=c++17 -O3 -march=native -fopenmp check_two_centers.cpp -o /tmp/centers14
/tmp/centers14 --fourteenth
python3 -B check_center_states.py 15
```

For the two uniform comparisons run the additional
[linked checks](linked_lifts.md#reproduction) and [signed
checks](signed_triples.md#reproduction). Only the exhaustive
integer passes establish the uniform bounds.

## Handoff

The proof determines the first fifteen distinct ranks.
It gives an upper bound of 24.8212 on every remaining
rate. In particular it does not rank the two sequences
of odd parts 2^c±1 among the remaining slopes.
