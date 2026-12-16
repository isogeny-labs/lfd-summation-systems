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
| 9 | 1316/53 | 1912/77 |
| 65 | 720/29 | 3327/134 |
| 63 | 720/29 | 8243/332 |
| 85 | 273/11 | 422/17 |

Indeed 422/17 < 720/29 and both 3327/134 and 8243/332
are below 1316/53. The intervals for 63 and 65 overlap.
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

## Reproduction and handoff

```sh
g++ -std=c++17 -O3 -march=native check_tenth_ranks.cpp -o /tmp/rank10
g++ -std=c++17 -O3 -march=native -fopenmp check_close.cpp -o /tmp/check_close
/tmp/rank10
python3 check_close_states.py
OMP_NUM_THREADS=4 /tmp/check_close --tenth
```

The independent geometry check reconstructs both uniform grids
and the adaptive grid. On a smaller nonuniform grid it checks
3,240, 27,864, 20,736 and 21,384 expanded comparisons at 9, 85,
63 and 65 respectively.

To complete the comparison, separate R(63) and R(65), and
either prove a uniform rate cap below 1316/53 on all remaining
slopes or find a competing slope. A cap of 24.8301 would
suffice. This needs a separate delayed test for deviations
from 9, new ordinary tests and tighter estimates on earlier
delayed classes, especially near ±1.
