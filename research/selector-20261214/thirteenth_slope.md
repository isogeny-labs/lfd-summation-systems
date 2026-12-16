# Comparing candidates for thirteenth place at h=2

**Theorem.** The exponent at 85/64 is strictly smaller than
at the ten normalized centers with odd parts 2^c±1 for
7≤c≤11. In particular this separates 85/64 from 127/64
and 129/128. The same strict comparison holds for all 410
pairs at distinct finite ranks 13 through 16 in the column
model through 2047. For each of these competitors a,

    d(a) > d(85/64) + log₂(248215/248212).

The [twelfth theorem](twelfth_slope.md) places 85/64 outside
the first twelve. This comparison does not decide thirteenth
place on the whole octave.

## A lower comparison at 85

The [integer comparison](check_close.cpp) proves

    49643/2000 < R(85) < 422/17,

where the upper bound comes from the [tenth comparison](tenth_slope.md).
Take the uniform square of radius m=160 with 640 rays.
The two inverse images give 1,582 refined directions in all.
Use scale S=5·10⁹. Apply 52 ordinary iterations, then 24 with
a single [matrix correction](tenth_slope.md#matrix-corrections-at-9)
computed at the start of that block. Run six further blocks
of two iterations, rebuilding the correction before each block.

Check every candidate for positive definiteness and verify
2000 C−49643 P positive definite for the unnormalized image
C and interpolated parent P at all 43 folded targets and
all unordered refined direction pairs. All 53,842,579 integer
comparisons passed. As before the entry bound before the
signed 64-bit range check is at most

    (4·49643+256·2000)m²S < 2⁶⁷.

Differences and determinant products use signed 128 bits.
The previous bounds for the pilot apply since m≤768.
The extra blocks matter for this construction. Before those
blocks a local correction trial at the same threshold began
with 787 failed comparisons and still had 291 entering its
sixth sweep. This supplies no upper bound on R(85).

## Centers and delayed competitors

For the ten odd parts use the [direct integer comparison](tenth_slope.md#exact-centers-through-delay-16)
at 96 rays, 52 iterations and upper cap 248212/10000. The
[verifier](check_two_centers.cpp) checked all 3,973·4,656 =
18,498,288 inequalities. The earlier bound for each entry
decreases since only the numerator changes from 248301 to
248212. The independent checker verifies all 31,784 full
target branches.

For the four column ranks below take r=p/q modulo 65536,
up to sign. Each representative admits a sign with
r≡5+2¹³ modulo 2¹⁴. In particular this is a finite deviation
from 5 at exactly bit 13. The [delayed test at 5](eleventh_slope.md#a-uniform-comparison-away-from-1-modulo-2048)
gives R≤24.820324 for every such pair.

| Distinct column rank | Representative | Pairs |
|---:|---:|---:|
| 13 | 8197 | 103 |
| 14 | 24571 | 102 |
| 15 | 8187 | 102 |
| 16 | 24581 | 103 |

The larger of these caps is 24.8212. Dividing the strict
lower bound at 85 by this cap gives the claimed gap ratio.

## Exhaustive finite examples

Use both [finite models](twelfth_slope.md#exhaustive-finite-comparisons)
at depths 12 and 16 on all 850,105 coprime positive odd pairs
p,q≤2047. The [C++ checker](check_tenth_ranks.cpp) uses one
mass per class up to sign and checks each pair of tied entries
by cross multiplication. Index products are below 2²⁷.
The earlier unsigned mass bounds still apply. The [independent
checker](check_thirteenth.py) uses integer-packed correlations
and counts the two signs within each class. If these counts
are u,v, the numbers of unordered ties are

    u(u−1)/2 + v(v−1)/2    and    uv.

In each model 16,315 distinct scores occur. There are
10,985,044 same-sign and 11,087,846 opposite-sign ties.
These exhaust all ties. Two groups attain the maximum
multiplicity of 120. The group at ±85 has 25 pairs of
each sign. It ranks 21st in the entry model and 26th in
the column model, counting distinct scores.

The entry model puts ±257 at rank 13, with 54 pairs.
The exact center (257,1) is covered above. The other
53 need separate comparisons, since a finite congruence
does not force equality at infinite depth.

## Reproduction and handoff

```sh
g++ -std=c++17 -O3 -march=native check_tenth_ranks.cpp -o /tmp/ranks13
g++ -std=c++17 -O3 -march=native -fopenmp -ffp-contract=off check_close.cpp -o /tmp/close13
g++ -std=c++17 -O3 -march=native -fopenmp check_two_centers.cpp -o /tmp/centers13
/tmp/ranks13 --thirteenth
python3 -B check_thirteenth.py
OMP_NUM_THREADS=4 /tmp/close13 --thirteenth
OMP_NUM_THREADS=1 /tmp/centers13 --thirteenth
```

For a global theorem, separate the center 85 from every
finite deviation in its ordinary class, tighten the other
bounds above the proposed separator, and handle both
sequences 2^c±1 at arbitrary c. The earlier uniform upper
bound exceeds the new lower bound at 85. Existence of
a thirteenth minimum is still open.
