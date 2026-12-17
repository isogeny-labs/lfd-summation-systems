# Ordering five slopes and checking both models through 8191

**At h=2, 257/256 beats 255/128.** In increasing exponent
order the five slopes are

    257/256, 255/128, 127/64, 129/128, 13/8.

The [restricted theorem](restricted18.md) proves that
the first three occupy ranks 16–18 on the octave with
the indicated exact centers excluded. The [global sixteenth](full_sixteenth.md)
and [global seventeenth](full_seventeenth.md) together
with the [global eighteenth](full_eighteenth.md) give
the same three winners on the entire octave.

All five are outside the [first fifteen](fourteenth_slope.md).
The [delay-ten comparison](endpoint129.md) puts 1025/1024
strictly between 127/64 and 129/128. Consequently 129/128
can appear no earlier than rank 20. This refutes both
proposed ranks. Other slopes could still intervene after 127/64.

With R=G·2^(−d), the comparisons are

    R(257) > 9605/387 > R(255) > 9927/400 > R(127)
           > 124083/5000 > R(129) > 9703/391 > 4963/200 > R(13).

Use the [previous proof](thirteenth_slope.md#ordering-127-and-129)
for the separation at 124083/5000. The [attainment theorem](sixteenth_attainment.md)
excludes nonattainment at rank sixteen. The stronger
[endpoint comparison](affine_cells.md) gives R(127)>206006/8301
and separates both exact endpoint sequences from 127/64
for c≥49,130.

## Separating 255 and 257

Use the same folded integer comparison as below, now with
64 ordinary iterations for each candidate. Only at 257
take the 24 corrected steps followed by six corrected pairs.
The `--order255` mode of [the verifier](check_close.cpp)
compares all refined ray pairs at all folded targets.

| p | m | Refined | Positive difference | Checks |
|---:|---:|---:|---|---:|
| 255 | 224 | 2,220 | 9605P−387C | 315,559,680 |
| 257 | 256 | 2,554 | 387C−9605P | 420,892,815 |

All 736,452,495 strict inequalities passed. The independent
geometry test covers 14,322 projections and 2,056 branches.
At 255 the proposed upper threshold 24819/1000 failed on
the same candidate. This gives no lower bound.

At scale S=5·10⁹ the [earlier arithmetic bounds](effective_delays.md#a-stronger-lower-comparison)
apply, since 1284m²S<2⁵⁹ and 257m²S²<2⁸⁹. Before checked
narrowing the absolute entry bound is
(4·9605+256·387)m²S<2⁶⁶. The smallest eigenvalue of each
positive difference exceeds 2^(−64) and the parent norm is
at most 8m²S. Since 9605·8·256²S·2⁶⁴<2¹²⁹, both comparisons
survive opposite relative shifts by ε=2^(−129). The ratio
(1+ε)/(1−ε) exceeds 1+2ε, so

    d(255/128) > d(257/256) + log₂(1+2^(−128)).

## Other integer checks

Use the [folded comparison](fourteenth_slope.md#separating-33)
at scale 5·10⁹. For a fixed odd part p use the full square
of radius m and the two sets of inverse images. For each of
(p+1)/2 folded targets include every unordered pair of refined
directions. The [verifier](check_close.cpp) checks positivity
of the parents and each listed difference, with interpolated
parent P and child sum C.

| p | m | Refined | Positive difference | Checks |
|---:|---:|---:|---|---:|
| 13 | 48 | 460 | 4963P−200C | 742,210 |
| 127 | 96 | 940 | 9927P−400C | 28,305,280 |
| 129 | 160 | 1,582 | 391C−9703P | 81,389,945 |
| 255 | 96 | 940 | 400C−9927P | 56,610,560 |
| 257 | 96 | 940 | 400C−9927P | 57,052,830 |

Take 52 ordinary iterations at 129 and 60 elsewhere. For
the three lower comparisons take 24 more with a frozen
correction, then six pairs with a fresh correction per
pair. These are candidate searches. At 129 an earlier
candidate of radius 128 failed the lower test at 3102/125.
That failure gives no upper estimate. The radius 160
comparison proves the weaker bound needed here.

The [independent check](check_sixteenth_bounds.py)
reconstructs all five refined meshes and checks 14,586
projections and 3,144 branches. It expands the comparisons
on small grids. Only the full integer verifier establishes
the 224,100,825 positive differences.

All intermediate bounds use m≤160. The earlier bounds on
candidate generation apply. The absolute entry before
checked narrowing is at most (4·9927+256·400)160²·5·10⁹<2⁶⁴.
The verifier computes differences and determinant products
in signed 128 bits and checks that individual differences
fit signed 64 bits. For the comparisons at 9927/400 the
determinant is at least one and the trace below 2⁶⁴.
As 9927·8·96²·5·10⁹·2⁶⁴<2¹²⁶, each comparison survives a
relative shift of 2^(−126) by the same eigenvalue argument
as at 33. Thus both counterexamples beat 127/64 by more
than log₂(1+2^(−125)) in exponent.

## All ties in the 8191 box

Take every coprime positive odd pair p,q≤8191. The two
[finite models](fourteenth_slope.md#independent-finite-census)
at widths 12 and 16 each yield **16,379 distinct scores**
among **13,600,523** pairs. Equal scores correspond exactly
to equality up to sign of r=p/q modulo 65536. There are
2,823,203,202 same-sign and 2,823,297,508 opposite-sign
unordered ties per model. The largest multiplicity is
1,638 at 19661 and 32763.

The [direct checker](check_tenth_ranks.cpp) computes both
masses for every represented class, sorts their quotients
exactly and verifies strict inequality at each adjacent pair.
Within each class cross multiplication determines orientation
relative to its first member. Each new member contributes
one tie for every member already present, classified by
whether their orientations agree. This counts each unordered
tie once. Products with an inverse or depth index are below
2²⁹. Signed sums of two cross-products have magnitude below
2²⁷. The tie counts use unsigned 64-bit arithmetic.

The [independent checker](check_sixteenth.py) uses packed
correlations and exact rational arithmetic. It distinguishes
all 16,384 possible classes in each model, counts positive
and negative orientations, and reconstructs the signed
numerators in the groups below.

| Representative | Entry rank | Column rank | Positive | Negative |
|---:|---:|---:|---:|---:|
| 13 | 53 | 52 | 316 | 315 |
| 127 | 57 | 72 | 395 | 394 |
| 129 | 56 | 73 | 427 | 426 |
| 255 | 23 | 41 | 419 | 419 |
| 257 | 26 | 39 | 419 | 419 |

Precisely five classes are missing. In the table, br≡a
modulo m but br≢a modulo 65536. If a signed numerator p
represented r with denominator q, then m divides bp−aq.
Since 8191(|a|+b)<m, equality bp=aq follows. This would
force br≡a modulo 65536, a contradiction.

| r | a | b | m |
|---:|---:|---:|---:|
| 10923 | 1 | 3 | 32768 |
| 16383 | −1 | 1 | 16384 |
| 16385 | 1 | 1 | 16384 |
| 32765 | −3 | 1 | 32768 |
| 32767 | −1 | 1 | 32768 |

## What the finite predictions imply

| Model | Rank | Representative | Pairs | Center up to sign | Finite delays |
|---|---:|---:|---:|---:|---|
| Entry | 16 | 32753 | 910 | 15 | 910 at 15 |
| Entry | 17 | 17 | 964 | 17 | 481 at 16, 482 at 17 |
| Entry | 18 | 32751 | 803 | 17 | 803 at 15 |
| Column | 16 | 8189 | 910 | 3 | 910 at 13 |
| Column | 17 | 21 | 781 | 21 | 390 at 16, 390 at 17 |
| Column | 18 | 32747 | 962 | 21 | 962 at 15 |

Of these 5,330 pairs, the two centers 17 and 21 are already
ranked. All 5,328 others have R≤24.815834. For 3, 15 and
21 this follows from the [retained delays](thirteenth_slope.md#residue-partition).
At 17 use the [one-change test](check_sixteenth_delay.cpp)
with D=8, 64 rays, 44 iterations and weights 10⁷ and
9900000. All the relevant finite delays exceed D. The
292 states give 76,546,048 entries and the integer bound
is 24.805303.

Since R(129)>9703/391>24.815834, all 5,328 deviations
have exponent greater than d(129/128) by more than
log₂(4851500000/4851495547). The same holds for 13/8
by its upper bound 4963/200. The three distinct rates
R(255)>R(127)>R(129) are all outside the first fifteen,
so none of these deviations can be at ranks 16 through 18.
Thus **all six finite predictions fail**.

## Extending to the full octave

The [attainment proof](sixteenth_attainment.md) shows that
the sixteenth value exists, has finitely many rational
minimizers and has a positive gap. The [accumulation theorem](rational_limits.md)
reduces all competing limits above 24.8166 to finitely
many pairs of rational coefficients. The height bounds
are too large to enumerate directly. The [restricted theorem](restricted18.md) covers all
reduced positive odd pairs through 4194301. It leaves only
the exact centers 2^c±1 for 22≤c<49,130. The
[full-octave reduction](finite18.md) proves attainment,
finite multiplicity and positive gaps at all three ranks,
resolving the earlier potential obstructions at 17 and 18.
The [integer enclosure](center_enclosure.md) gives a
precision bound for testing the remaining centers. The [nine-bit test](gram22.md)
now excludes every one of them, proving uniqueness and a
numerical gap at rank 18. The [endpoint ordering](endpoint129.md)
against 129/128 is now complete at every positive delay.

## Reproduction

```sh
g++ -std=c++17 -O3 -march=native check_tenth_ranks.cpp -o /tmp/ranks16
/tmp/ranks16 --sixteenth
python3 -B check_sixteenth.py
g++ -std=c++17 -O3 -march=native -fopenmp -ffp-contract=off check_close.cpp -o /tmp/close16
OMP_NUM_THREADS=3 /tmp/close16 --sixteenth
OMP_NUM_THREADS=4 /tmp/close16 --order255
g++ -std=c++17 -O3 -march=native -fopenmp check_sixteenth_delay.cpp -o /tmp/delay16
OMP_NUM_THREADS=1 /tmp/delay16
python3 -B check_sixteenth_bounds.py
```
