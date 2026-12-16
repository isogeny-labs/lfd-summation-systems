# Four finite words on the retuned signed mesh

For h=2 and c∈{18,19,20,21}, both signs satisfy

    R(2^c±1) ≤ 24.815810 < (119837/4829)/(1+10⁻⁸).

These delays precede the [uniform comparison](retuned_graph.md).
Together with the [smaller delays](endpoint129.md) this leaves
only the two signs at c=10 to compare against 129.

## The local inequalities

Use the [same 208-ray signed parent](retuned_cycle.md) and
U=L¹²h₀. Normalize the marker to zero, write x for the
normalized carry minus the twelve-bit prefix value and W for
the entire suffix following the marker. Its length ℓ=c−13
is 5, 6, 7 or 8. Let q be its binary value, oldest bit most
significant. Keep the four tables separate, storing their
columns in increasing order of ℓ and then q.

Use the [finite-word verifier](check_suffix20.cpp) for both
twists. As in the [delay-20 argument](suffix20.md#computing-local-rates)
the difference of the exact parent and child terms is affine
in the rate. Blend the two computations at 24.81 and 24.824
to find a sufficient integer cap m(x,q) in millionths for
each local inequality. Increasing a passing cap preserves
the **exact** inequality since U is positive definite.
Each thread keeps its own sufficient caps and the maximum
over threads suffices at all 21,736 unordered ray pairs.

The [word check](prepare_suffix20.py) replaces the previous
absolute sum bound 4 by 6 for both the normalized matrix
and its dyadic truncation. This is needed for the shorter
words. The checked bound on a coefficient after truncation
at 2³¹ is still 2²⁵. Hence every partial sum of integer
products has magnitude at most 6·2⁵⁰ < 2⁵³ and is exact
in binary64. The [original rounding proof](suffix20.md#error-and-integer-sizes)
now uses

    6(781001/2⁵⁸ + 2⁻³¹) + 2²⁸/2⁵⁶ + 2⁻⁴⁸ < 2⁻²⁷.

Thus the same diagonal correction suffices. Each corrected
entry is bounded by 14000(6·2⁴² + 2·2²¹) < 2⁵⁹, so the
determinant calculation fits signed 128 bits.

## Why weights matter

For the unweighted U the comparison 10⁶ LU≤24816100 U
**fails at every one of these four delays**. Take initial
carry zero, prefix value 255 (oldest bit least significant),
marker zero, zero twist, ray indices (187,187) and direction
(1,−1). Use the suffix 00 followed by ℓ−2 ones.

The [ungrouped calculation](check_single20.cpp) takes the
actual prefix bits and evaluates 294,604 reachable rows.
Write A for the resulting integer matrix in units of 2⁻⁵⁸,
and G for the exact ordered product of the suffix matrices.
The [rational witness](check_retuned_witness.py) bounds
the normalized signed difference in this direction by

    (tr(A G) ± 4·781001 Σ|Gᵢⱼ|) / (2⁵⁸ G₀₀).

Here G₀₀>0 and the factor four counts the absolute
quadratic coefficients 1, −2 and 1. With outward rounding
after multiplication by 10¹² the intervals are

| Delay | q | Lower | Upper |
|---:|---:|---:|---:|
| 18 | 7 | −38346020 | −38345914 |
| 19 | 15 | −51076542 | −51076458 |
| 20 | 31 | −55178781 | −55178712 |
| 21 | 63 | −70996629 | −70996569 |

All multipliers removed from the difference are positive.
These examples rule out this particular unweighted test.
They give no lower bound on the endpoint rates.

## Weighted proof

At each width w=2^ℓ apply the same [prefix transitions](suffix20.md#successors-at-fixed-depth)
as for delay 20. The child column before normalization is
(2q+d) mod w with d the appended bit, and complementation
uses w−1 minus this column. Both twists and both possible
carries are covered. The weights depend on x and q at
this width alone.

| c | Width | Threshold M in millionths | Updates | Maximum weight | Cycle length |
|---:|---:|---:|---:|---:|---:|
| 18 | 32 | 24815810 | 13 | 10000695928 | 9 |
| 19 | 64 | 24815734 | 19 | 10000807977 | 9 |
| 20 | 128 | 24815643 | 38 | 10001155773 | 7 |
| 21 | 256 | 24815627 | 50 | 10001026004 | 7 |

The [graph checker](check_retuned_graph.py) verifies
m(i)v(j)≤M v(i) with positive integer weights
on every arc i→j. There are 4,098·480·21,736·2 =
85,511,162,880 local combinations and 7,868,160 arcs.
The four maximum-successor inequalities per node give
L(vU)≤(M/10⁶) vU and hence the stated rate by the same
positive comparison.

For each width the checker also follows the listed cycle
in `FINITE`, verifies every arc and checks the product
of the costs lies in ((M−1)^k,M^k] for cycle length k.
Positive weights cancel around the cycle, excluding M−1
even with real weights. Each M is therefore the least
integer threshold for that table and this arc test.
The optimality statement is restricted to these checks.

## Reproduction

Use the signed input, prepared difference and directory
from [the retuned cycle](retuned_cycle.md#reproduction).

```sh
set -e
python3 -B prepare_suffix20.py --retuned208 > "$d/words"
g++ -std=c++17 -O3 -march=native -mprefer-vector-width=512 -fopenmp -DRETUNED_208 check_suffix20.cpp -o "$d/finite"
OMP_NUM_THREADS=2 "$d/finite" "$d/diff" "$d/words" -4096 1 > "$d/shortrows"
python3 -B fit_suffix_graph.py "$d/shortrows" "$d/shortcaps" "$d/shortweights" --retuned208 finite
python3 -B check_retuned_graph.py "$d/shortweights" "$d/shortrows" --finite
g++ -std=c++17 -O3 -march=native -fopenmp -DRETUNED_208 check_single20.cpp -o "$d/single"
"$d/single" "$d/diff" > "$d/direction"
python3 -B check_retuned_witness.py "$d/direction"
```

SHA-256 for these local caps with row labels and for the
resulting weights respectively

* `8696e2855af86b3e576562ddb750339174e837289d54324945d499c3b52a0e70`
* `d048dbae64994f0fa4c3c3cbaf106896b326b6142d3082f2f516bd4e219eade1`
