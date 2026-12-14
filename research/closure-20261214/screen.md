# Which three-block combinations reach degree 17?

For each of the eight [inputs](coefficients.csv) in [the preceding descent](three.md), **106 independent combinations survive**. Each nonzero survivor has degree exactly 17. Their projections have a limitation when used to construct degree-20 rows for a fourth descent. The limitation concerns this construction alone. It leaves the proposed depth-five interval at 21–22.

## The full kernel

Use the 15³ shifts on X,Y,Z from the preceding descent, leaving U,V unchanged. The coefficient tensor of the input is symmetric. A shift adds 0 through 14 to each of the first three exponents, so no intermediate exponent exceeds 30 and every weight is at most four. Degree means total binary weight. Let K be the kernel of projection onto **all** coefficients of degree at least 18. To reach 18 each exponent must have weight at least two and the last two must have combined weight at least six.

K is stable under permutations of the first three axes. In the symmetric subspace use sums over distinct permutations of each shift and retain only sorted output triples. In the subspace negated by swapping X,Y use differences of shifts with first index smaller than the second and retain output triples with the same strict inequality. Equal indices give zero in this second calculation. Both calculations retain U ≤ V by the untouched symmetry.

| Subspace | Rows | Columns | Rank | Nullity |
|---|---:|---:|---:|---:|
| Symmetric | 1,910 | 680 | 680 | 0 |
| Negated by swapping X,Y | 3,875 | 1,575 | 1,503 | 72 |

These two tests suffice. The permutation average of every member of K vanishes because it is symmetric and still in K. Six is invertible in each field. Subtracting that average writes any member as a sum of permutation differences. Each such difference telescopes along transpositions, and every individual difference is negated by its transposition. Therefore the three copies of the 72-dimensional space obtained by permuting axes span K. Their combined rank is 106.

## What happens after three more multiplications?

Multiply by one bit in each of Z,U,V. Look only at degree-20 coefficients with these three blocks full in their low five bits. This is a necessary projection for isolating a row missing four bits of X and one of Y. A repeated coordinate strictly reduces the possible degree. Thus the three exponents before multiplication must each have weight four and lack precisely the bit used. U,V can only start at 15. Z can start at 15, 23, 27, 29 or 30. The remaining 250 pairs of exponents in X,Y have total weight five.

The fixed calculation fills bit 16 in all three blocks. The combined calculation concatenates the five projected maps, allowing a separate member of K for each choice in Z. The 25 target entries have weights (1,4) in X,Y. The mixed entries have weights (2,3) or (3,2).

| Projection | All | Target only | Target removed | Mixed only |
|---|---:|---:|---:|---:|
| Fixed | 106 | 10 | 106 | 106 |
| Combined | 140 | 10 | 140 | 134 |

The fixed map is injective on K. This proves the assertion about degree 17. In either map, deleting the target leaves the full rank unchanged. Thus no nonzero projected vector can be supported solely on that target. Exchanging X,Y gives the same obstruction. The combined image does contain a six-dimensional subspace supported on the **union** of the two orientations, since 140 − 134 = 6. Every nonzero vector there involves both orientations. This projection says nothing about cancellation of terms outside it. A five-hole pattern wholly in X would require Y to reach exponent 31, impossible with these shifts and multipliers.

## Reproduction

From this directory with the dependencies in [three.md](three.md) and assertions enabled, run

```sh
python3 screen.py
git diff --exit-code -- screen.csv
```

[Results per input](screen.csv) use modular elimination in FLINT. The script checks the kernel columns by integer multiplication, repeats the projection ranks with separate NumPy elimination and reconstructs a survivor with a nonzero target entry per input by direct convolution. It checks all ordered X,Y,Z coefficients of degree at least 18 for that witness and the entire fixed projection. The integer sums fit in signed 64 bits even with a factor of six for orbit sums.

**Next test.** At depth five, start with degree at most 18 instead. Before multiplying by the three bits of value 16, kill only degree-18 terms missing all three of those bits. Any repeated top bit squares to one, reducing the candidate degree by two. Check whether the surviving degree-17 coefficients can isolate the target, and account for every other degree-20 term before using such a row in a descent.
