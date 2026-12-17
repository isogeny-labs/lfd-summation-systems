# When the two finite rankings stop changing

**Theorem.** For the [entry and column models](fourteenth_slope.md#independent-finite-census)
at widths 12 and 16, take all reduced positive odd pairs p,q≤N.
The least N giving all 16,384 distinct scores in either model
is **16,385**. In both models the last class to appear goes
straight to second place. Every member of this class lies
outside the first twenty-one true ranks at h=2.

## Exact ties

The key is the smaller positive representative of ±p/q
modulo M=65536. The inverse of q exists since q is odd.
The correlation is even, so equal keys give equal scores
at both widths. Conversely, both direct comparison and
independent rational sorting distinguish all possible keys.
Thus in each model every tie is accounted for by the following
rule at every N. For each odd key r<M/2 count a pairs with
residue r and b with residue −r. The unordered ties from this
key are binom(a,2)+binom(b,2) of like sign and ab of opposite
sign. Sum over keys.

| N | Pairs | Keys | Like sign | Opposite sign | Largest group |
|---:|---:|---:|---:|---:|---:|
| 8191 | 13,600,523 | 16,379 | 2,823,203,202 | 2,823,297,508 | 1,638 |
| 16383 | 54,396,641 | 16,383 | 45,156,690,288 | 45,151,501,376 | 5,461 |
| 16385 | 54,409,185 | 16,384 | 45,177,488,013 | 45,172,330,688 | 5,462 |

At both larger sizes the maximum is attained only at
10923 and 32765. The [earlier census](sixteenth_slope.md#all-ties-in-the-8191-box)
missed five keys. Four of them appear by 16383.

| Key | Entry rank at 16383 | Column rank at 16383 |
|---:|---:|---:|
| 32765 | 3 | 3 |
| 16383 | 4 | 5 |
| 16385 | 5 | 4 |
| 10923 | 63 | 60 |
| 1023 | 39 | 50 |
| 1025 | 43 | 48 |
| 129 | 59 | 77 |

The last three rows give the [infinite-depth winners](full_twenty_first.md)
at ranks 21, 19 and 20 respectively.

## The last class

If ±p/q ≡ 32767 modulo M, write x for the signed numerator.
Then x+q vanishes modulo 32768. At N≤16384 we have
|x+q|≤32766, forcing x=−q, impossible modulo M.
At 16385 the only possible nonzero multiple is 32768,
giving the two ordered pairs (16385,16383) and (16383,16385).
They are coprime and satisfy the original congruence since
32768q ≡ 32768 modulo M. Both have positive orientation.

The full exact sort puts this new key just after 1. Every
other old rank except the first therefore increases by one.
All scores are present, so the order of the distinct scores
is now fixed for every larger N, even as multiplicities change.

After choosing sign, every unit in that class has the form
1+2¹⁵w with w odd. The [nonexact comparison](fourteenth_slope.md#ordinary-residues-and-the-first-endpoint-deviations)
gives R≤24.815199 at w≠±1. The [exact comparisons](endpoint129.md)
give R≤24.8161 at w=±1. The first eighteen rates and the
three distinct rates at 1025, 129 and 1023 all exceed 24.8161
by the [sparse tests](sparse_endpoint.md).
Thus this second-place prediction fails uniformly, even
when every representative of the tied class is allowed.

## Predictions at ranks 19–21

At N=16383 the three new high scores shift the
[previous predictions](sixteenth_slope.md#what-the-finite-predictions-imply)
down three positions. For each tied pair choose the sign x
of p giving x/q ≡ r modulo M. The delay is the valuation
of x−tq at 2 for the signed center t, excluding exact equality.

| Model | Rank | r | Positive | Negative | t | Exact | Finite delays and counts |
|---|---:|---:|---:|---:|---:|---:|---|
| Entry | 19 | 32753 | 1815 | 1815 | −15 | 0 | 3630 at 15 |
| Entry | 20 | 17 | 1767 | 1767 | 17 | 1 | 1605 at 16, 964 each at 17 and 18 |
| Entry | 21 | 32751 | 1601 | 1603 | −17 | 0 | 3204 at 15 |
| Column | 19 | 8189 | 1636 | 1752 | −3 | 0 | 3388 at 13 |
| Column | 20 | 21 | 1743 | 1743 | 21 | 1 | 1924 at 16, 780 at 17, 781 at 18 |
| Column | 21 | 32747 | 1557 | 1556 | −21 | 0 | 3113 at 15 |

At every N≥16385, the entry prediction at rank 19 is 16381
and the column prediction is 24579. Their delays from −3
and 3 are exactly 14 and 13. The six rows above then occupy
ranks 20–22 in their respective models.

The exact centers 17 and 21 are already in the first fifteen.
All 20,353 other pairs in the table have R≤24.815834 by the
[same delayed bounds](sixteenth_slope.md#what-the-finite-predictions-imply).
These bounds also hold for every lift of the indicated keys,
including the two new predictions at rank 19, apart from
the exact centers. Since R(1025)>R(129)>R(1023)>24.8162440,
these finite deviations lie above at least 21 distinct
exponents. **Both models miss all of ranks 19–21 in every
box with N≥16383.** This deduction does not require the
identification of the three global winners.

## Reproduction

The [direct test](check_tenth_ranks.cpp) checks every pair,
classifies orientation by cross multiplication, accumulates
ties as each pair arrives and compares adjacent score ratios
by integer division. With N≤16385, products with an inverse
or a width index are below 2³¹. Sums of two cross products
are below 2³⁰. Ties fit in unsigned 64 bits. The
[independent test](check_nineteenth.py) enumerates a triangle
and uses inversion to supply the other half. It adds the last
boundary separately, uses packed correlations and rational
division for the complete order, and reconstructs the signed
numerators and delays in the table.

```sh
set -e
g++ -std=c++17 -O3 -march=native check_tenth_ranks.cpp -o /tmp/ranks19
/tmp/ranks19 --sixteenth
/tmp/ranks19 --nineteenth
/tmp/ranks19 --saturated
python3 -B check_nineteenth.py
python3 -B check_sixteenth_bounds.py
```
