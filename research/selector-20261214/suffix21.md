# Common weights for delays 20 and 21

At h=2, for either sign and c=20,21, we get

    R(2^c±1) ≤ 24.816790.

This is below 24.8169 and separates both delays from 127/64
by the [restricted comparison](restricted18.md). The old
[delay-20 weights](suffix20.md) fail at **every** larger
delay. We fit new weights for the two delays simultaneously.

## The observed bits

Use the same positive test U=L¹²h, state normalization, x and
seven-bit index q as in the [first suffix test](suffix20.md).
At delay 21 the word W has eight bits. Divide its integer index
by two and discard the remainder to obtain q. The normalized
eighth bit d enters the child index. At delay 20 this bit is
appended by the queue step. At delay 21 the appended bit lies
outside the observation. In either case taking both values of
d gives the same [four successors](suffix20.md#successors-at-fixed-depth).

For each node take the largest of the local rates for W=q at
delay 20 and W=2q,2q+1 at delay 21, in millionths. These are
the output rates of the [local verifier](check_suffix20.cpp)
before weighting. All eight-bit words satisfy the same
[entry sum and rounding bounds](suffix20.md#error-and-integer-sizes)
as the seven-bit words by [integer multiplication](prepare_suffix20.py).
Only the number of columns in the dot products changes.
The 17,322,541,056 delay-21 checks bring the total over both
delays to 25,983,811,584 combinations of group, ray pair,
word and twist.

At (−768,71) raise the rate to at least 24817800 and at
(−256,24) to at least 24818000. These two additional costs
cover [all longer continuations](alltails.md) there, including
the witnesses against the old weights. In particular at
(−768,71) the two delay-21 tests give 24817257 and 24817204,
and at (−256,24) they give 24817425 and 24817363. The extra
costs exceed all four finite bounds. The graph remains
valid for every c≥22 because d is still the eighth old bit.
The [nine-bit proof](gram22.md) uses a different graph to
control every node at all delays from 22 on.

## A sharp integer threshold for this table

Call the resulting costs mᵢ. The [search](fit_suffix_graph.py)
starts all weights at 10¹⁰ and simultaneously replaces each
weight by the larger of its old value and

    ceil(mᵢ maxⱼ vⱼ / 24816790)

over successors j. The [independent checker](check_common21.py)
rebuilds the costs directly from both raw tables. It enumerates
393,216 ungrouped digit and prefix transitions at delay 20 and
786,432 at delay 21, each standing for 64 fillings of the six
bits behind the first observed one. It checks the column shifts
separately and verifies all 2,098,176 inequalities.

At 369,586 nodes the eight-bit maximum exceeds the
seven-bit rate. The 524,544 combined costs range from
24814384 to 24818802. The weights stabilize after 26
updates with maximum 10000860323. Minimum slack is zero.
For comparison, SHA-256 of the concatenated delay-21
table with prefix tags is
`bab6dba82f5574dafb5d16f0182b8843d9c4b95731247707e0f6f90addd7294e`.
The weight table has digest
`0e7fdf64f47e77167311f19983a51da1fc955251cdae2b48561eea4574babaef`.

Thus at both delays L(vU)≤24.816790 vU. Indeed summing the
positive pullbacks costs at most maxⱼ vⱼ times LU, and
10⁶ LU≤mᵢ U. The [growth argument](signed_difference.md#consequence-for-rates)
gives the claimed bound.

For this table and maximum-child comparison, 24816789 would
be impossible even with **real** positive weights. Here is
a directed cycle, with the last row returning to the first.

| x | q | mᵢ |
|---:|---:|---:|
| −3618 | 113 | 24817058 |
| −2286 | 29 | 24817244 |
| −1143 | 59 | 24816403 |
| −572 | 119 | 24817120 |
| −3809 | 17 | 24817107 |
| −1905 | 35 | 24816240 |
| −953 | 71 | 24816355 |

Multiplying the seven inequalities cancels the weights and
forces the seventh power of the threshold to be at least
the product of the seven entries. The checker verifies that
this product exceeds 24816789⁷. This establishes optimality
in integer millionths only for these sufficient inequalities.
It gives no lower bound on either actual rate and allows
improvements by tighter costs or a different comparison.

## Reproduction

Use the [delay-20 commands](suffix20.md#reproduction), keeping
the unmodified delay-20 weights for the counterexamples.
Run the [two longer-word checks](alltails.md#reproduction).
With the same d directory and /tmp/diff.bin run the following.
The four ranges may also be run sequentially.

```sh
set -e
python3 -B prepare_suffix20.py --delay21 > "$d/words21"
g++ -std=c++17 -O3 -march=native -mprefer-vector-width=512 -fopenmp -DSELECTOR_DELAY21 check_suffix20.cpp -o "$d/local21"
for i in 0 1 2 3; do
    lo=$((-4096+1024*i))
    hi=$((lo+1023))
    if [ "$i" = 3 ]; then hi=1; fi
    "$d/local21" /tmp/diff.bin "$d/words21" "$lo" "$hi" > "$d/extra$i" &
done
wait
cat "$d"/extra[0123] > "$d/rows21"
python3 -B fit_suffix_graph.py "$d/rows" "$d/joint" "$d/v21" --delay21 "$d/rows21"
python3 -B check_common21.py "$d/v21" "$d/rows" "$d/rows21"
```
