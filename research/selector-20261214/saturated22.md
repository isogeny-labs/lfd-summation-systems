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
in the table have rate below R(511). This alone does not
decide predictions for the true ranks 23–25.

The [integer test](check_saturated22.py) constructs every
key at widths 3 through 16. It compares each claimed score
with all 16,384 scores by cross multiplication and counts
orientations by reconstructing the denominator at each
numerator. Run the [base census](finite19.md#reproduction)
and `python3 -B check_saturated22.py`.
