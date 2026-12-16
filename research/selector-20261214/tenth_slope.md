# Comparing candidates for the tenth distinct minimum at h=2

**Four-candidate theorem.** The [ninth comparison](ninth_slope.md)
leaves 63/32 and 65/64 as the tenth-place estimates in two
finite models through odd parts 127. Neither can be tenth.
Among 9/8, 63/32, 65/64 and 85/64, **9/8 has strictly the
smallest exponent** and 85/64 has strictly the largest.

The rate R on positive odd parts satisfies
R(p/q)=G 2^(−d(p/q)). The following are strict rational bounds.

| p | Lower bound for R(p) | Upper bound for R(p) |
|---:|---:|---:|
| 9 | 7474/301 | 1912/77 |
| 65 | 720/29 | 3327/134 |
| 63 | 720/29 | 248283/10000 |
| 85 | 273/11 | 422/17 |

Indeed 422/17 < 720/29 and both 3327/134 and 248283/10000
are below 7474/301. The intervals for 63 and 65 overlap.
Since the ninth theorem already places all four outside
the first nine, none of the three defeated candidates can
be tenth. The global result for 9/8 remains open.

## Integer comparisons

Use the [folded column comparison](eighth_slope.md#separating-the-overlapping-intervals)
with target 0≤T≤p. For i,k single bits choose j=(T+i+k) mod 2.
The even numerator T−i+j+pk lies between −1 and 2p+1.
Thus the next target lies in [0,p]. The exchange and complement
symmetries apply for every odd p. The operator B and the two
cone inequalities are those in the [column proof](fifth_slope.md#two-close-candidates).

The [verifier](check_close.cpp) checks the same upper and lower
tests on a mesh specific to each pair. For 9 and 85 use all
4m integer ticks on the half-square of radius m. For 63 and
65 use the eighth proof's nonuniform list. Include the two
inverse images of each direction and identify collinear rays.
The last slot is a symmetric quadratic. Check positive
definiteness of each candidate and of the prescribed difference
on all (p+1)/2 targets and all unordered refined ray pairs.

| p | m | Rays | Refined | Iterations | Comparisons per side |
|---:|---:|---:|---:|---:|---:|
| 9 | 132 | 528 | 1,286 | 48 | 4,137,705 |
| 85 | 96 | 384 | 940 | 48 | 19,017,610 |
| 63 | 768 | 1,066 | 2,490 | 60 | 99,241,440 |
| 65 | 768 | 1,066 | 2,490 | 60 | 102,342,735 |

After checking the upper inequality, apply the
[local corrections](sixth_slope.md#a-lower-comparison-with-local-corrections)
at 9 with pilot 1465/59 for 15 sweeps and at 85 with pilot
695/28 for seven sweeps. The other two lower tests use the
uncorrected candidate. All final comparisons are separate
from the pilot. In particular, the trial at 9 on a uniform
radius-96 mesh failed to certify 1465/59 even with 52
corrections at that threshold. This supplies no upper bound.

The bounds of the eighth comparison on signed integer
arithmetic still apply. The coefficient sums for a refined
parent and image are at most 2m and 4m respectively. At
scale 10⁸ the comparison entry bound is at most
(4·8966+256·361)·768²·10⁸ < 2⁶³. Even allowing a trial
gain of half the parent term, the corresponding bound
(6·6383+256·257)·768²·10⁸ is below 2⁶³. Rescaling products,
the trial gain and determinant tests use signed 128 bits.

### Matrix corrections at 9

The preceding scalar corrections give R(9)>1316/53. To
improve this to **R(9)>7474/301**, keep the same 528 rays
but raise the candidate scale S to 5·10⁹. The pilot now
subtracts a symmetric matrix at each vertex. This allows
different correction sizes in different directions.

Start with 52 ordinary iterations. For each target, evaluate
Bf at the vertex pairs and truncate the entries after dividing
by m² to obtain g. At a refined pair off this grid let E be
the interpolated g minus Bf at that pair, divided by the product
of the two parent coefficient sums. At each incident vertex
accumulate a matrix L starting at zero. Skip negative semidefinite
E−L. Otherwise add its positive spectral part rounded entrywise
to nearest, plus the identity. Use the resulting table in
place of a scalar correction, subtracting m²L from the raw
image at each vertex before rescaling. Hold L fixed for 24
iterations. Then perform six blocks of two iterations, rebuilding
L from zero at the start of each block.

The spectral calculation uses floating point only to find
a candidate. Regardless of rounding, the final integer test
requires 301 Bf−7474 f positive definite at every refined
pair and every target. All 4,137,705 comparisons passed.

For S≤5·10⁹ and m≤768, entries of Bf are bounded in magnitude
by 256m²S. Interpolation of g contributes at most 1024m²S.
The code checks each updated L entry against S, so the residual
before division is bounded by 1284m²S < 2⁶². The spectral
part has norm at most twice the largest absolute entry, with
room for rounding. The adjusted raw image is bounded by
257m²S, with rescaling products below 2⁹³. The scaled
comparison differences use signed 128 bits and are checked
to fit in signed 64 bits before the determinant test.

### Sharper upper comparison for 63

The preceding tests give R(63)<8243/332. To lower the bound
to 248283/10000, bisect each interval wider than one tick
in the adaptive grid. The widths are 1, 2, 4 and 8, so each
new width still divides m and its left endpoint. This also
preserves the reflection symmetry. There are 2,032 base rays
and 4,796 refined directions after adding the two inverse images.

Initialize the new table from the preceding 60-step candidate
by averaging at the inserted midpoints in each linear slot,
truncating the signed coefficients after both slots. Run 28
more iterations. Only the independent final check matters.
It verifies positivity of 248283 f−10000 Bf in all 368,102,592
comparisons. For this larger multiplier the verifier computes
each scaled difference in signed 128-bit arithmetic, bounded
in magnitude by (4·248283+256·10000)·768²·10⁸ < 2⁶⁸.
Each result is checked to fit in signed 64 bits before the
128-bit determinant test.

## Exhaustive finite examples through 255

The [finite scan](check_tenth_ranks.cpp) enumerates all 13,231
coprime positive odd pairs p,q≤255, including both directions.
At N=2ⁿ form digit products by prepending a high bit. In each
model let w and u denote the linear and quadratic weights of
the [finite comparison](check_minimizer.py). For the cyclic
correlation C(h)=Σ_i w(i)w(i+h), the normalized mass is

    Σ_t u(qt) C(pt) / ((Σ w)² Σ u).

All indices are modulo N. The odd denominator permutes the
indices, so this parameterization needs no division. Compare
the ratio from depth 12 to depth 16 by the Euclidean algorithm,
cancelling common normalizations. Only the displayed logs
use floating point. Since the induced column 1-norm of each
digit matrix is two, w≤2N and u≤2N². Thus C≤4N³,
the numerator is ≤8N⁶ and the denominator is ≤8N⁷.
At N≤2¹⁶ the correlations fit in 64 unsigned bits and both
mass components fit in 128 unsigned bits.

Both lists have 11,999 distinct scores and their first 17
positions are strict. Every tie below them has ps+qr=65536
for pairs (p,q),(r,s). These give opposite residues at both
depths, so evenness of the correlation explains the ties.
The finite rankings vary when the search expands.

| Model | Rank of 43/32 | Rank of 7/4 | Rank of 9/8 | Rank of 63/32 | Rank of 65/64 |
|---|---:|---:|---:|---:|---:|
| Entry | 10 | 12 | 17 | 14 | 15 |
| Column | 8 | 9 | 11 | 12 | 10 |

In particular even the proven eighth and ninth positions
are displaced in the entry model. This scan does not give
infinite-depth enclosures for all 13,231 pairs.

## Partial uniform comparison

Set the new cap to 24.8301, strictly below 7474/301. Reuse
the [ninth partition](ninth_slope.md#the-smaller-cap) and
the actual printed bounds in `check_ninth_bounds.py`.
Retain the ordinary representatives 25,27 modulo 64,
29,31,35,55,57,59,61 modulo 128, 111,113,125 modulo 256 and
85 modulo 512. Keep the delayed comparisons at 5, 11, 15,
17 and 21. Their largest printed bound together with these
ordinary tests was 24.829990 at 5.

The [additional tests](check_tenth_classes.cpp) use the same
integer acceptance rule. Include each representative's negative.
Each ordinary test covers all lifts. Each delayed test covers
qr=±(p+2^c w) for all odd w and finite c>D, with q=1 unless
specified. Use 44 iterations and a single-change weight array
(10000000,9925000) at 7 or (10000000,9900000) at the other
integer centers. At 1/3 use 46 iterations with the two-change
array (10000000,9890603,9954106,9936204).

| Test | Rays per slot | Upper bound |
|---|---:|---:|
| 13 mod 64 | 64 | 24.823635 |
| 19 mod 64 | 64 | 24.822124 |
| 23 mod 64 | 96 | 24.828443 |
| 49 mod 128 | 48 | 24.819075 |
| 47 mod 128 | 96 | 24.822882 |
| 33 mod 128 | 96 | 24.829888 |
| Delayed 1/3, D=8 | 96 | 24.828925 |
| Delayed 7, D=6 | 48 | 24.804444 |
| Delayed 9, D=6 | 96 | 24.818991 |
| Delayed 43, D=7 | 96 | 24.818271 |
| Delayed 63, D=7 | 96 | 24.820352 |
| Delayed 65, D=7 | 96 | 24.823504 |

In particular the previous ordinary class at 9 modulo 128
splits into the exact center and all deviations covered by
the new shift. For the classes at 63 and 65 modulo 256,
the delayed tests bound every finite deviation. The direct
column comparisons bound the exact centers by less than
24.8301. Thus on the covered classes, outside the first nine
and 9/8,

    d(a) > d(9/8) + log₂((7474/301)/24.8301).

The [partition check](check_tenth_classes.py) counts 696
ordinary and 280 delayed residues modulo 2,048, counting
the centers in their classes. The 48 pending residues
are precisely ±1, ±3 and ±127 modulo 256.

Among the 13,231 pairs through 255, 562 lie in these
pending classes, including exact centers. The enclosures
already control some individual slopes within these families.

The [row checker](check_minimizer.cpp) gives R(1/3), R(127)
and R(255) each below 1167/47 < 24.8301. It uses the
[row cone comparison](minimizer.md#a-finite-proof-on-real-cones)
at radius 12 for 48 iterations with scale 6·10¹⁰. The entry
bound (47·72+1167)·(6·12)²·6·10¹⁰ is below 2⁶¹.

Trials at 63 and 65 modulo 256 and at delayed 7 with D=6
and weights (10000000,9900000) gave 24.831968, 24.831695
and 24.831697 respectively, all using 96 rays. A delayed
trial at 127 with D=7 and the same weights gave 24.839806.
At 1/3 the previous weights (10000000,9897916,9956819,9940841)
gave 24.830758 on the same grid as the successful test.
These failed trials do not give lower bounds.

## Reproduction and handoff

```sh
g++ -std=c++17 -O3 -march=native check_tenth_ranks.cpp -o /tmp/rank10
g++ -std=c++17 -O3 -march=native -fopenmp -ffp-contract=off check_close.cpp -o /tmp/check_close
g++ -std=c++17 -O3 -march=native -fopenmp check_adaptive.cpp -o /tmp/adaptive10
g++ -std=c++17 -O3 -march=native check_minimizer.cpp -o /tmp/rows10
g++ -std=c++17 -O3 -march=native -fopenmp check_tenth_classes.cpp -o /tmp/classes10
/tmp/rank10
python3 check_close_states.py
python3 check_tenth_classes.py
OMP_NUM_THREADS=2 python3 check_ninth_bounds.py /tmp/adaptive10
OMP_NUM_THREADS=1 /tmp/classes10
OMP_NUM_THREADS=1 /tmp/classes10 --centers
OMP_NUM_THREADS=1 /tmp/classes10 --third
/tmp/rows10 --tenth
OMP_NUM_THREADS=4 /tmp/check_close --tenth
OMP_NUM_THREADS=4 /tmp/check_close --matrix
OMP_NUM_THREADS=4 /tmp/check_close --sharpen
```

The independent geometry check reconstructs both uniform grids
and both adaptive grids. On a smaller nonuniform grid it checks
3,240, 27,864, 20,736 and 21,384 expanded comparisons at 9, 85,
63 and 65 respectively.

To complete the comparison, separate R(63) and R(65), and
either prove a uniform rate cap below 7474/301 on all remaining
slopes or find a competing slope. A cap of 24.8301 would
suffice. The delayed test at 9 is complete. The pending
classes require tighter estimates, especially near ±1.
