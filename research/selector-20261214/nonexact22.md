# Isolation of both ranks 22 and 23

At h=2, **every sequence of distinct real slopes on [1,2]**
has limsup of its rates at most U=24.815207. Consequently
the twenty-second and twenty-third distinct minima exist.
Each has finitely many ties, all rational, and a positive
gap to every larger exponent. Their gaps to accumulation
along distinct slopes are respectively greater than

    log₂(248152561/248152070) > log₂(1+1.9·10⁻⁶),
    log₂(248152219/248152070) > log₂(1+6·10⁻⁷).

The gaps here concern limits. The remaining finite candidates
can be closer to each other. These bounds do not give the
individual gaps between successive ranks.

## Reducing to the two exact sequences

Use R=G·2^(−d) and remove the [first 21 winners](full_twenty_first.md).
In the [exhaustion](classes22.md#exhaustion) only 511, the two exact
sequences 2^c±1 at c≥12 and the nonexact family at c≥16 could
exceed U. Here and below odd ratios are taken up to sign and
powers of two. The new comparison is

    R(1+2^c w) ≤ 24.8152   (c≥16 finite, w odd, w≠±1).

Thus the only remaining infinite families to consider are
the two exact ones. They have [common limit](endpoint_limits.md)
κ(1)<24.815198478 by the [third trace](trace22.md). This
proves the limsup assertion, since each odd ratio other than 1
gives just one slope on the octave. In particular **every**
Gram rate κ(u) at an odd rational unit is at most U by taking
the [limit along u(1−2^j)](rational_limits.md). The possible
obstruction in the [delay-12 analysis](delay12.md#what-failure-at-the-next-rank-would-require)
cannot occur.

There are finitely many slopes above each fixed threshold
greater than U. The two witnesses have distinct rates

    R(4097)>24.8152561>24.8152434>R(511)>24.8152219>U.

Hence at least two distinct rates remain above U. Ordering
the finite set strictly above 24.8152219 proves both claims,
including isolation after removing *all* ties at rank 22.
If 4097 does not win, it can still be a candidate at rank 23.
The [two cutoffs](mixed22.md) exclude exact signs from
c=608602 for rank 22 and c=1506775 for rank 23 with factor
1+10⁻⁸. In particular no enumeration of general odd ratios
of bounded height is needed.

## Nonexact comparison

Take W=w or −w so W≡1 mod 4. For W≡5 mod 8 use
[the three lifts](restricted19.md#three-high-register-comparisons)
at D=8 and L=5, retaining the weights and changing the
rate and the last grid. For W≡1 mod 8 the second delay
m=v₂(W−1) is finite and at least three. Use [the two shifts](tenth_slope.md#two-arbitrary-finite-delays)
at D=9, L=6 with the [same discount and rounding](full_twenty_first.md#two-finite-delays).
At w=±1 the second delay is infinite. There is no such
test at those centers.

| Normalized class | Rays | Sweeps | Positive matrices | Comparisons |
|---|---:|---:|---:|---:|
| 13 mod 16 | 26 | 40 | 14,376,960 | 57,507,840 |
| 5 mod 32 | 22 | 32 | 20,725,760 | 82,903,040 |
| 21 mod 32 | 64 | 52 | 170,393,600 | 681,574,400 |
| 1 mod 8, W≠1 | 80 | 44 | 398,131,200 | 3,185,049,600 |

The last row starts with 64 sweeps on 16 rays. After
refinement to [80 rays](check_adaptive.cpp), sample every
fourth sweep until the sample drops below 24.81503 or
76 sweeps have run. Only the positive matrix tests certify
the bounds. All use right multiplier

    2583 floor(B·248152·104/(10000·2583))

for departing weight B≤10⁷. This floor is at most 9991408.
With entry bound A=4·10⁷ the two interpolations cost at most
3A+2 and 9A+8. Each absolute comparison entry is bounded by

    2583·9991408 A + 104·10⁷·16(9A+8) < 2⁶³,

so determinants fit signed 128 bits. Both the initial
comparison constant and the weights can depend on the
delays. The rate cap holds uniformly.

The [independent expansion](check_high_sample.cpp) gave
29,733, 59,099 and 59,135 positive decisions on eight-ray
synthetic inputs, matching all 5,898,240, 11,796,480 and
11,796,480 decisions. The [second expansion](check_double_sample.cpp)
matched all 35,389,440 decisions with 178,329 positive.
The [partition check](check_nonexact22.py) covers all odd
residues mod 32, rechecks the three folded lifts including
444,096 raw transitions each, and checks the numerical gaps.

```sh
set -e
d=$(mktemp -d)
python3 -B check_nonexact22.py
python3 -B check_double_states.py
for src in check_high_sample check_high check_double_sample check_double_shift; do
    g++ -std=c++17 -march=native -ffp-contract=off -fopenmp -O3 -DSELECTOR_RANK22 "$src.cpp" -o "$d/$src"
done
for mode in lift13 lift5mod32 lift21mod32; do
    OMP_NUM_THREADS=1 "$d/check_high_sample" "$mode"
    OMP_NUM_THREADS=2 "$d/check_high" "$mode"
done
OMP_NUM_THREADS=1 "$d/check_double_sample"
OMP_NUM_THREADS=4 "$d/check_double_shift"
```
