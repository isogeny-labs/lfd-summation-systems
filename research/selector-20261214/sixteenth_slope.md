# Two counterexamples and the census through 8191

**127/64 cannot be sixteenth, and 129/128 cannot be
seventeenth** at h=2. Both 255/128 and 257/256 have
strictly smaller exponents than 127/64. In the notation
R=G·2^(−d) we have

    min(R(255),R(257)) > 9927/400 > R(127)
                       > 124083/5000 > R(129).

Use the [earlier ordering](thirteenth_slope.md#ordering-127-and-129)
for the second line. All four slopes are outside the
[first fifteen](fourteenth_slope.md). Even if the first two
rates coincide, at least one distinct value intervenes before
127/64 and two before 129/128. These inequalities leave the
relative order of 255/128 and 257/256 open. The [attainment theorem](sixteenth_attainment.md)
excludes nonattainment at rank sixteen.

## Integer checks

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
Thus **all six finite predictions fail** even without knowing
the order of 255 and 257.

## What remains

The [attainment proof](sixteenth_attainment.md) shows that
the sixteenth value exists, has finitely many rational
minimizers and has a positive gap. The identity and number
of those minimizers are open. The first comparison to
tighten is between 255 and 257. Even a strict ordering
would leave other ordinary residues, delayed deviations
and the centers 2^c±1 for c≥9 to compare. The attainment
argument alone gives no numerical gap within its compact
set and does not settle ranks 17 or 18.

## Reproduction

```sh
g++ -std=c++17 -O3 -march=native check_tenth_ranks.cpp -o /tmp/ranks16
/tmp/ranks16 --sixteenth
python3 -B check_sixteenth.py
g++ -std=c++17 -O3 -march=native -fopenmp -ffp-contract=off check_close.cpp -o /tmp/close16
OMP_NUM_THREADS=3 /tmp/close16 --sixteenth
g++ -std=c++17 -O3 -march=native -fopenmp check_sixteenth_delay.cpp -o /tmp/delay16
OMP_NUM_THREADS=1 /tmp/delay16
python3 -B check_sixteenth_bounds.py
```
