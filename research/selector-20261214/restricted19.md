# The next three ranks outside the two-shift family

**Full octave.** At h=2 the gap from the eighteenth
distinct minimum to every larger exponent exceeds

    log₂(2060060000/2060050869).

Indeed the [eighteenth proof](full_eighteenth.md) gives
R(127)>206006/8301. Its cap 24.817001 on the remaining
rates may now be replaced by 24.8169. Only delays c≥22
used the larger cap, and the [retuned graph](retuned_graph.md)
now gives 24.815959 there. Divide the two thresholds to
obtain the displayed ratio. This applies to every real slope
outside the first eighteen.

**Restricted octave.** Retain the endpoints and all irrational
slopes. For rational slopes let r be the reduced ratio of
odd parts, allowing a choice of sign. Exclude only the
family r=1+2^c w at finite c≥16, where w≡±1 modulo 8
but w≠±1. Here w is an odd 2-adic unit, a rational with
odd numerator and denominator.

The exact centers are retained. On this set the unique
winners at ranks 19–21 are **1025/1024, 129/128 and 1023/512**.
Their gaps to every larger exponent in the set exceed,
respectively,

    log₂(248163505/248163001),   log₂(248162788/248162656),
    log₂(6204061/6204050).

## Exhaustion

Remove the [first eighteen](full_eighteenth.md) and the three
odd parts 1025, 129 and 1023. All other retained rates
satisfy R≤24.8162.

1. Apply the [residue partition](restricted18.md#exhaustion)
   modulo 4096. All 1,536 ordinary classes pass at 24.815982.
   Among 508 delayed residues the [integer check](check_rank19_partition.py)
   finds exactly 64 whose previous caps exceed 24.8162.
   They are the 32 residues ±5 modulo 256, the 16 residues
   ±11 modulo 512 and the 16 residues ±63 modulo 512.
   The tests below settle all 64, including arbitrary
   lifts at each finite deviation.
   The earlier splits at 5, 17 and 63 are included.
2. Among exact centers in these classes, use the
   [direct comparisons](sixteenth_slope.md) at 13,
   the [bound at 1/3](restricted18.md#new-integer-tests),
   and the [exact endpoint bounds](endpoint129.md) at
   511 and 513. All the others have already been removed.
3. The four remaining residues are ±1 modulo 2048.
   For 11≤c≤15 use the [finite deviations](fourteenth_slope.md#ordinary-residues-and-the-first-endpoint-deviations)
   at 24.815199. For either exact sign and every c≥11
   use [24.8161](endpoint129.md). At c≥16 the three high
   tests below cover every remaining case outside the
   exclusions. Irrational slopes have R<24.8 by the
   [earlier reduction](reverse.md#reduction-to-four-upper-bounds).

Finally the [sparse comparisons](sparse_endpoint.md) give

    R(1025) > 24.8163505 > 24.8163001 > R(129),
    R(129) > 24.8162788 > 24.8162656 > R(1023) > 24.8162440.

This proves all three restricted ranks and the indicated gaps.
The [finite model predictions](finite19.md) concern different
scores. The [two-shift comparison](full_twenty_first.md) now covers
the remaining family and strengthens the gap at rank 18.

## A finer test at 63

Use the [same one-change comparison](restricted18.md#new-integer-tests)
with D=8, p=63, q=1 and weights (10000000,9900000).
Replace 64 rays by 96 in all three slots. After 44 iterations
the [integer test](check_sixteenth_delay.cpp) gives
R≤24.812608 on all 384·96³=339,738,624 entries.
The previous grid gave 24.816512. All integer sizes are
covered by the [96-ray arithmetic](restricted18.md#five-delayed-families).
The [independent test](check_delay18_sample.cpp) checks
49,152 overlaps at the short delays, expands 6,144 branches
and reproduces all 196,608 maxima on eight rays.

## The remaining delayed residues

Use the [same delayed rule](restricted18.md#five-delayed-families)
with the same weights and depths at 5 and 11. Choose the sign
of r so that r=p+2^c w with w an odd rational unit and c>D
finite. Exact equality r=p was covered among the earlier
winners. Keep 128 rays in all three slots. In both linear slots
use the outer endpoint grid at 129. For the third slot use the
[new square grid](check_adaptive.cpp). The search exchanged
ticks to decrease the measured growth of the sum of the two
quadratic interpolation operators on a single slot. Only
the final list of ticks and the integer tests enter the proof.

| p | D | Weights | Sweeps | Entries | Upper bound |
|---:|---:|---|---:|---:|---:|
| 11 | 8 | 10000000, 9900000 | 44 | 587,202,560 | 24.815030 |
| 5 | 7 | 10000000, 9859449, 9947682, 9911304 | 46 | 637,534,208 | 24.815046 |

These bounds cover every finite delay in the 48 remaining
residues. The old arithmetic applies without enlarging the
integer word sizes. The ray coordinates have the same bounds
and the sums of upward-rounded weights in units of 2⁻²⁵
are still at most three in a linear slot and nine in the
quadratic slot. Each of the four terms is at most 81·10⁷
and the weighted ceiling is at most 3,410,526,316 < 2³².
The largest table contains 304·128³ entries.

The [independent checker](check_delay18_sample.cpp) verifies
all 512 stencils of the new grid. On eight rays at 11 and 5
it checks 106,496 short-window overlaps, 9,344 expanded
branches and 299,008 integer maxima. These runs passed
undefined-behavior sanitization.

The additional `--split19` test records a failed attempt to
improve the bounds at 96 rays. At 11 split off the first
deviation, ±501 modulo 1024, using 48 rays and 48 sweeps.
At 5 split off ±251 modulo 512 in the same way. The ordinary
tests give 24.774361 and 24.791140 respectively. The remaining
delays use D=9 at 11 and D=8 at 5, with the same weights and
46 and 48 sweeps. Their caps remain 24.816366 and 24.816369.
They do not establish the required bound of 24.8162.

## Three high-register comparisons

Use the [earlier transfer and reflection](high18.md#one-more-bit-in-the-high-register)
for c≥16. Put W=w or −w according as w is 1 or 3 modulo 4.
Keep the same weights, D=8 and L=5. At depth d=3 take W≡13
modulo 16, and at depth d=4 take W≡5 or 21 modulo 32. The
[verifier](check_high.cpp) uses two new half grids and the
existing 48-ray grid on the same radius-360 square. The comparison now uses the
floor of 248162·104 times the weight divided by 10000·2583,
at most 9,991,811. Decreasing the cap leaves the earlier
integer size bounds valid.

| d | w modulo 32 | Rays | Sweeps | Entries | Comparisons |
|---:|---|---:|---:|---:|---:|
| 3 | 3, 13, 19, 29 | 26 | 40 | 14,376,960 | 57,507,840 |
| 4 | 5, 27 | 22 | 32 | 20,725,760 | 82,903,040 |
| 4 | 11, 21 | 48 | 56 | 96,337,920 | 385,351,680 |

The [independent test](check_high_sample.cpp) reconstructs all three
grids and expands the original column recurrence on eight
rays. All 5,898,240 decisions at depth three and 11,796,480 at
each depth-four lift agree. The respective positive counts
on the synthetic inputs are 29,746, 59,138 and 59,159.

## Reproduction

Verify the cited earlier bounds, including the
[sparse tests](sparse_endpoint.md#reproduction), then run

```sh
set -e
for src in check_high_sample check_high; do
    g++ -std=c++17 -O3 -march=native -DSELECTOR_NINETEENTH -ffp-contract=off -fopenmp "$src.cpp" -o "/tmp/$src"
    for mode in lift13 lift5mod32 lift21mod32; do
        OMP_NUM_THREADS=1 "/tmp/$src" "$mode"
    done
done
g++ -std=c++17 -O3 -march=native -fopenmp -ffp-contract=off check_sixteenth_delay.cpp -o /tmp/delay19
OMP_NUM_THREADS=2 /tmp/delay19 --fine63
OMP_NUM_THREADS=2 /tmp/delay19 --wide19
OMP_NUM_THREADS=2 /tmp/delay19 --split19
g++ -std=c++17 -O2 -fsanitize=undefined -fno-sanitize-recover=undefined check_delay18_sample.cpp -o /tmp/dsample19
/tmp/dsample19 --nineteenth
python3 -B check_rank19_partition.py
```
