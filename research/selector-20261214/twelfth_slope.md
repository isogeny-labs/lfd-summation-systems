# The two finite predictions for twelfth place at h=2

**Theorem.** Pool all the pairs in the first 19 distinct scores
of either finite model at depths 12 and 16, allowing coprime
positive odd p,q≤1023 and keeping every tie. Among the 152
pairs in this union, **63/32 is twelfth at infinite depth**.
Every remaining pair outside the first twelve satisfies

    d(p/q) > d(63/32) + log₂((720/29)/24.826004).

Both models give a different finite prediction for twelfth
place. All 40 pairs tied at that position across the two
predictions have strictly larger exponents than 63/32.

## Exhaustive finite comparisons

As in the [eleventh comparison](eleventh_slope.md#exhaustive-finite-examples)
take r=p/q modulo 65536 up to sign. There are 212,447 reduced
pairs and 16,135 represented classes. In each model the score
distinguishes these classes. There are 662,274 unordered pairs
of different entries tied at equal residues and 704,826 at
opposite residues. The largest group has size 31.

The [direct verifier](check_tenth_ranks.cpp) lifts each inverse
modulo successive powers of two. The products of a numerator
or denominator with a depth index or inverse are below 2²⁶.
The earlier mass bounds apply unchanged. Since the correlation
is even, each representative gives the mass of its entire
group at both depths. The verifier sorts all pairs by exact
ratios and checks every pair of tied entries by cross multiplication
modulo 65536. The [independent verifier](check_twelfth.py)
uses the earlier integer-packed correlations, rational arithmetic
and modular inverses to check the rankings.

The first seven groups in each model are represented by
1, 3, 5, 11, 21, 15, 17. The following table gives the next
thirteen residues up to sign.

| Ranks | Entry | Column |
|---|---|---|
| 8–11 | 255, 32513, 43, 257 | 43, 32725, 7, 65 |
| 12 | 32725 (24 pairs) | 32703 (16 pairs) |
| 13–16 | 7, 32511, 63, 65 | 9, 63, 32705, 257 |
| 17–20 | 32705, 32703, 85, 1023 | 32511, 255, 32513, 85 |

## Comparison on the union

Normalize by powers of two into the octave. The [eleventh
theorem](eleventh_slope.md) orders the first eleven and
the [tenth comparison](tenth_slope.md) gives R(63)>720/29.
The union through position 19 contains these twelve centers.
Their groups are singletons except at 65, which contains
17 pairs. For each of the 16 others choose the sign with
r≡65 modulo 65536. The signed rational is different from
65 by coprimality and positivity of the original pair.
Thus the delayed bound at 65 applies.

Use the [residue bounds](eleventh_slope.md#a-uniform-comparison-away-from-1-modulo-2048)
for all other groups.

* The classes 32725, 32705 and 32703 are 32768 minus
  43, 63 and 65. After choosing sign, each differs from
  its center at exactly bit 15. The corresponding upper
  bounds are 24.818271, 24.820352 and 24.823504.
* The classes 255, 257, 32511 and 32513 reduce to ±255 or
  ±257 modulo 1024. The larger bound is 24.826004.
* The entire class at 85 has rate at most 24.825389.

These exhaust the union. The largest upper bound is strictly
below 720/29, proving the stated gap. The additional group
at 1023 in the entry model's twentieth position is outside
this argument. Its earlier upper bound 24.828053 exceeds
720/29.

## Reproduction and open comparison

```sh
g++ -std=c++17 -O3 -march=native check_tenth_ranks.cpp -o /tmp/ranks12
/tmp/ranks12 --twelfth
python3 -B check_twelfth.py
```

The finite predictions do not settle the whole octave.
A sufficient next test is R(63)>15170/611 together with
upper bounds at 15170/611 for the two linked residues ±1
modulo 2048 outside the endpoints. The other ordinary and
delayed bounds already lie below this proposed separator.
A quantitative gap also needs strict slack on at least one
side of that comparison.
