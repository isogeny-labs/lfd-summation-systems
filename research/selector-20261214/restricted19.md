# The next two ranks outside five families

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
following cases, with finite delays and w an odd 2-adic
unit (here a rational with odd numerator and denominator).

* r=5+2^c w at c≥8, or r=11+2^c w or 63+2^c w at c≥9.
* r=1+2^c w at c≥16, where w≡11 or 21 modulo 32.
* r=1+2^c w at c≥16, where w≡±1 modulo 8 but w≠±1.

The exact centers are retained. On this set the unique
nineteenth and twentieth winners are **1025/1024 and 129/128**.
Their gaps to every larger exponent in the set exceed,
respectively,

    log₂(248163505/248163001),    log₂(248162788/248162656).

## Exhaustion

Remove the [first eighteen](full_eighteenth.md) and the three
odd parts 1025, 129 and 1023. All other retained rates
satisfy R≤24.8162.

1. Apply the [residue partition](restricted18.md#exhaustion)
   modulo 4096. All 1,536 ordinary classes pass at 24.815982.
   Among 508 delayed residues the [integer check](check_rank19_partition.py)
   finds exactly 64 whose recorded caps exceed 24.8162.
   They are the 32 residues ±5 modulo 256, the 16 residues
   ±11 modulo 512 and the 16 residues ±63 modulo 512.
   This gives the first three exclusions only at finite
   deviations. The earlier splits at 5, 17 and 63 are
   included in this count.
2. Among exact centers in these classes, use the
   [direct comparisons](sixteenth_slope.md) at 13,
   the [bound at 1/3](restricted18.md#new-integer-tests),
   and the [exact endpoint bounds](endpoint129.md) at
   511 and 513. All the others have already been removed.
3. The four remaining residues are ±1 modulo 2048.
   For 11≤c≤15 use the [finite deviations](fourteenth_slope.md#ordinary-residues-and-the-first-endpoint-deviations)
   at 24.815199. For either exact sign and every c≥11
   use [24.8161](endpoint129.md). At c≥16 the two high
   tests below cover every remaining case outside the
   exclusions. Irrational slopes have R<24.8 by the
   [earlier reduction](reverse.md#reduction-to-four-upper-bounds).

Finally the [sparse comparisons](sparse_endpoint.md) give

    R(1025) > 24.8163505 > 24.8163001 > R(129),
    R(129) > 24.8162788 > 24.8162656 > R(1023).

This proves both restricted ranks and the indicated gaps.
The [finite model predictions](finite19.md) concern different
scores. None of the exclusions has been shown to contain a
counterexample to the proposed full ranking.

## Two high-register comparisons

Use the [earlier transfer and reflection](high18.md#one-more-bit-in-the-high-register)
for c≥16. Put W=w or −w according as w is 1 or 3 modulo 4.
Keep the same weights, D=8 and L=5. At depth d=3 take W≡13
modulo 16, and at depth d=4 take W≡5 modulo 32. The
[verifier](check_high.cpp) uses new integer half grids on
the same radius-360 square. The comparison now uses the
floor of 248162·104 times the weight divided by 10000·2583,
at most 9,991,811. Decreasing the cap leaves the earlier
integer size bounds valid.

| d | w modulo 32 | Rays | Sweeps | Entries | Comparisons |
|---:|---|---:|---:|---:|---:|
| 3 | 3, 13, 19, 29 | 26 | 40 | 14,376,960 | 57,507,840 |
| 4 | 5, 27 | 22 | 32 | 20,725,760 | 82,903,040 |

The [independent test](check_high_sample.cpp) reconstructs both
grids and expands the original column recurrence on eight
rays. All 5,898,240 and 11,796,480 decisions agree, including
29,746 and 59,138 positive comparisons on the synthetic inputs.

## Reproduction

Verify the cited earlier bounds, including the
[sparse tests](sparse_endpoint.md#reproduction), then run

```sh
set -e
for src in check_high_sample check_high; do
    g++ -std=c++17 -O3 -march=native -DSELECTOR_NINETEENTH -ffp-contract=off -fopenmp "$src.cpp" -o "/tmp/$src"
    for mode in lift13 lift5mod32; do
        OMP_NUM_THREADS=1 "/tmp/$src" "$mode"
    done
done
python3 -B check_rank19_partition.py
```
