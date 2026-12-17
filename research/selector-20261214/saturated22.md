# A sharp box for every binary width

For m≥3 put h=2^(m−2). Use the smaller positive representative
r of ±p/q modulo 4h as a key, for coprime positive odd p,q.
The least N such that **every key** is represented with p,q≤N
is h+1. This concerns keys. Distinct scores for distinct keys
need a separate verification for any chosen model.

Indeed the key 2h−1 requires x+q≡0 modulo 2h, for some signed
numerator x=±p. If N≤h then |x+q|≤2h−2, forcing x=−q and
giving key 1 instead. Conversely, take x=r and q=1 at r≤h+1.
For any remaining key let d=2h−r. Choose the least positive odd
q with qd≥h−1 and set x=2h−qd. Then q≤h−1 and

    h−1 ≤ qd < h−1+2d ≤ 3h−7.

Thus 0<|x|≤h+1. Also gcd(x,q)=gcd(2h,q)=1 and
x−rq=2h(1−q) vanishes modulo 4h. Taking p=|x| gives the key.

## Exact predictions from N=16385 onward

The [two finite models](finite19.md) at widths 12 and 16
distinguish every key modulo 65536 up to sign. Consequently
these ranks hold for every N≥16385. Counts of positive and
negative orientations refer just to the first such box.
Here x/q≡r modulo 65536 and j=v₂(x−tq) for x≠tq.

| Model | Rank | r | Positive | Negative | t | j | Upper bound on R for finite j |
|---|---:|---:|---:|---:|---:|---|---:|
| Entry | 22 | 32751 | 1602 | 1603 | −17 | 15 | 24.805303 |
| Entry | 23 | 8195 | 1753 | 1635 | 3 | 13 | 24.812457 |
| Entry | 24 | 24573 | 1635 | 1752 | −3 | 13 | 24.812457 |
| Entry | 25 | 8189 | 1636 | 1752 | −3 | 13 | 24.812457 |
| Column | 22 | 32747 | 1558 | 1556 | −21 | 15 | 24.813341 |
| Column | 23 | 15 | 1457 | 1458 | 15 | ≥16 | 24.812264 |
| Column | 24 | 32753 | 1815 | 1815 | −15 | 15 | 24.812264 |
| Column | 25 | 17 | 1768 | 1767 | 17 | ≥16 | 24.805303 |

These upper bounds hold in **every larger box**. At r≠t
the valuation of (r−t)q is below 16 and is unchanged upon
adding any multiple of 65536. At r=t each class contains
one exact center, already among the first seven. All
remaining pairs have j≥16. Each such delay occurs in some
box by taking x=t±2^j and q=1. Apply the [delayed bounds](thirteenth_slope.md#residue-partition)
with the [four-change improvement at 3](classes22.md#four-changes-at-3)
and the [improvement at 17](sixteenth_slope.md#what-the-finite-predictions-imply).

At N=16385 the finite delay counts for key 15 are 1821,
1092 and 1 at j=16,17,18. For key 17 they are 1606, 964
and 964. The exact centers are omitted from these counts.

The [lower test at 511](isolation22.md#a-witness-after-rank-21)
gives R(511)>24.8152219, strictly above both rank-22
caps. In fact no member of any of the eight classes can
realize the [twenty-second minimum](trace22.md). Centers
15 and 17 belong to earlier ranks. All finite deviations
in the table have rate below R(511). The [isolation proof](nonexact22.md) shows rank 23 also
exists and has rate at least R(511). Thus every tie at
either rank misses all eight classes in both models.
For N≥4097 both witnesses 4097 and 511 are in the box
with strictly ordered rates, so the same conclusion
holds for both box ranks whenever the table is saturated.

The [integer test](check_saturated22.py) constructs every
key at widths 3 through 16. It compares each claimed score
with all 16,384 scores by cross multiplication and counts
orientations by reconstructing the denominator at each
numerator. Run the [base census](finite19.md#reproduction)
and `python3 -B check_saturated22.py`.


## An interval of impossible predictions at every height

At h=2 retain all irrationals and restrict rationals to the
box of odd parts of side N. For **every N≥1025** the
infinite-depth twenty-second minimum exists in this set.
Every minimizer has finite rank **at most 10 or at least 57**
in each of the two models on the same box. This excludes
all 46 intervening distinct scores, including every tie.
The same dichotomy holds at rank 23 for N≥4097. Both
4097 and 511 are present, so the twenty-third rate is at
least R(511) and every tie is again in the table below.
The dichotomy also applies to a global rank-22 winner in
any box containing its odd parts. In fact, from N=4097
onward, either the winner is 4097/4096 or it scores in the
top ten in both models. The [delay-12 proof](delay12.md)
rules out both 511 and 4095 there. In the first case the
entry and column rank numbers are at least 94 and 60
respectively. Every remaining candidate agrees with an
endpoint up to sign at width 12.

Indeed the first 21 real minima are present and so is 511/256.
There are only finitely many rational slopes in a box and the
irrational rate is below 24.8. The [residue reduction](classes22.md)
therefore leaves only 511, the exact signs at delays 12–15
or ratios congruent to ±1 modulo 65536. These are necessary
conditions. The table retains all of them even if direct
comparisons can remove more. Finite rank counts distinct
scores from largest to smallest, using the ratio of masses
at widths 16 and 12 as in the [finite census](finite19.md).

| Odd parts or class | Key | Entry at saturation | Column at saturation | Entry at N=p | Column at N=p |
|---|---:|---:|---:|---:|---:|
| 511 | 511 | 159 | 371 | 80 | 221 |
| 4095 | 4095 | 101 | 70 | 88 | 57 |
| 4097 | 4097 | 103 | 69 | 94 | 60 |
| 8191 | 8191 | 8 | 8 | | |
| 8193 | 8193 | 7 | 10 | | |
| 16383 | 16383 | 5 | 6 | | |
| 16385 | 16385 | 6 | 5 | | |
| 32767 and 32769 | 32767 | 2 | 2 | | |
| ±1 mod 65536 | 1 | 1 | 1 | | |

For fixed key its rank number can only increase as new keys
enter. Thus the last six rows use just the saturated rank.
For each of the first three rows the candidate has odd
parts (p,1). It requires N≥p, so use the two rightmost
columns at its first possible height. This argument covers
the models even before saturation.

The [direct C++ calculation](check_tenth_ranks.cpp) uses
the representatives (r,1) for all 16,384 keys, sorts the
scores by Euclidean division and records first appearances
through height 4097 from coprime pairs. The independent
[packed calculation](check_saturated22.py) uses integer cross
multiplication and includes unreduced pairs. Cancelling an
odd common divisor preserves the key and cannot increase
height. The three boxes have 15,441, 16,365 and 16,371 keys.
Both calculations give the ranks above.

```sh
g++ -std=c++17 -O3 -march=native check_tenth_ranks.cpp -o /tmp/projection22
/tmp/projection22 --projection22
python3 -B check_saturated22.py
```
