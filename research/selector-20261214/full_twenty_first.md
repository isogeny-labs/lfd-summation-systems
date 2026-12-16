# Distinct minima 19–21 on the full real octave

**Theorem.** At h=2 the next three distinct minima of the
infinite-depth exponent d on [1,2] are attained uniquely at
**1025/1024, 129/128 and 1023/512**, in that order.
For each row below the exponent at every slope with larger
exponent exceeds the winning exponent by more than the
stated amount.

| Rank | Winner | Lower bound for the gap |
|---:|---|---|
| 18 | 127/64 | log₂(2060060000000/2060007048021) |
| 19 | 1025/1024 | log₂(248163505/248163001) |
| 20 | 129/128 | log₂(62040697/62040664) |
| 21 | 1023/512 | log₂(6204061/6204050) |

The [two finite rankings](finite19.md) miss all three winners
in every box of odd parts of side at least 16,383. Their
rankings of distinct scores stop changing at 16,385.

## Proof

Write R=G·2^(−d), so larger rates correspond to smaller
exponents. The [first eighteen](full_eighteenth.md) are
already ranked. The [restricted proof](restricted19.md)
bounds all remaining rates by 24.8162 except for the
three claimed winners and one family. For that family,
after choosing sign and removing powers of two, write

    r=1+2^c w,   c≥16 finite,   w≡±1 mod 8,   w≠±1.

Here w is a rational with odd numerator and denominator.
Choose W=w or −w with W≡1 mod 8. Then m=v₂(W−1) is finite
and at least 3. Apply the [two linked shifts](tenth_slope.md#two-arbitrary-finite-delays)
with D=9, L=6 and the second shift parameters of the
[earlier test](high18.md#the-last-nonexact-family). Both
delays may be arbitrarily large. The comparison below
gives R≤24.8162 uniformly, although the initial comparison
constant may depend on c and m. At W=1 this reasoning
fails because the second delay is infinite. Both exact
signs are covered separately by the [endpoint proof](endpoint129.md).

Now use the [sparse bounds](sparse_endpoint.md) and the
[lower bound at 127](quartic_grid.md#a-sharper-lower-test).

    206006/8301 < R(127)
    24.8163505 < R(1025) < 24.8163721
    24.8162788 < R(129)  < 24.8163001
    24.8162440 < R(1023) < 24.8162656

Divide each lower threshold by the following upper threshold,
using 24.8162 in the last row, and take logarithms to base two.
This gives the table. In particular accumulation among all
remaining slopes cannot invalidate any of these gaps. The
argument leaves rank 22 open.

## Two finite delays

Use the [same 64 weights and discount 995/1000](check_double_shift.cpp).
For every stored positive matrix compare all eight choices
of the two incoming predictions and the second change.
Round discounted arrivals up and departures down. With B
the resulting departing weight use the right multiplier

    2583 floor(B·248162·104/(10000·2583)).

The numerator is at most 258088480000000 and the floor at
most 9991811. Both decrease from the [previous arithmetic](linked_lifts.md#final-tests),
so absolute difference entries remain below 2⁶³ and
determinants fit signed 128 bits.

Take 64 iterations at 16 rays, then refine to 64 rays.
The search stops at the first sampled peak below 24.81602
at a multiple of four iterations or after 76 iterations.
Here it used 56 fine iterations. The sample only selects
the candidate. The full integer check passed at 248162/10000
on all 122,880 states, 255,590,400 positive matrices and
2,044,723,200 comparisons.

The [expanded sample](check_double_sample.cpp) matched all
35,389,440 decisions, including 178,423 positive decisions
on synthetic data. The separate [state check](check_double_states.py)
covered 1,966,080 packed branches and 346,752 and 15,872
transitions in the first and second registers respectively.

## Reproduction

Run the linked [restricted tests](restricted19.md#reproduction)
and [finite census](finite19.md#reproduction), then

```sh
set -e
python3 -B check_double_states.py
g++ -std=c++17 -O2 -DSELECTOR_NINETEENTH check_double_sample.cpp -o /tmp/doublesample19
/tmp/doublesample19
g++ -std=c++17 -O3 -march=native -fopenmp -ffp-contract=off -DSELECTOR_NINETEENTH check_double_shift.cpp -o /tmp/double19
OMP_NUM_THREADS=4 /tmp/double19
python3 -B check_rank19_partition.py
```
