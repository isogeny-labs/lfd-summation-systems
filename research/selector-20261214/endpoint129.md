# Comparing 129 with both infinite endpoint sequences

**Theorem.** At h=2 put Z = R(2^c±1) with c a positive
integer. Let D=248162788/248162656. The complete ordering is

| Delays | Minus sign | Plus sign |
|---|---|---|
| 1 through 6 | Z > D R(129) | Z > D R(129) |
| 7 | Z > D R(129) | Z = R(129) |
| 8 | Z > D R(129) | Z > D R(129) |
| 9 | D Z < R(129) | D Z < R(129) |
| 10 | D Z < R(129) | Z > D R(129) |
| Every c ≥ 11 | D Z < R(129) | D Z < R(129) |

The only equality is 2⁷+1=129 itself. Thus **1025/1024**
is the sole exponent below that of **129/128** among
these two sequences at delays c≥9. Since the
[first eighteen](full_eighteenth.md) also precede it,
129/128 cannot occupy any of the first nineteen ranks.
The other families must still be checked to identify
the nineteenth winners globally.

## Proof

The [first fifteen](fourteenth_slope.md) cover c≤6,
including both normalized endpoints for odd part 1.
At c=7 the minus sign is 127, and at c=8 both signs
outrank 127. All those rates exceed 206006/8301.
The [rank gaps](full_eighteenth.md) also settle the
ordering against 127 itself. Its only equality is the
minus sign at c=7, and every term from c=9 onward
is strictly below it in rate.

Put T=119837/4829 and δ=1+10⁻⁸. We prove

    T < 248162788/10⁷ < R(129) < 248163001/10⁷,
    R(1023) < 248162656/10⁷,
    R(1025) > 248163505/10⁷,
    Z ≤ 248161/10⁴ < T/δ   for c=9 and all c≥11.

Now 248161/10⁴ < 248162656/10⁷ and
D·248163001/10⁷ < 248163505/10⁷ < 206006/8301.
This proves the table and a uniform exponent separation
greater than log₂ D in every strict comparison with 129.

## The center

The [sparse comparison](sparse_endpoint.md) proves the
bounds at 129 in 104,424,320 upper and 612,862,445 lower
integer tests. Its 822,542,336 upper tests at 1023 give
R(1023)<248162656/10⁷, while 4,836,898,989 lower checks
at 1025 give R(1025)>248163505/10⁷. The dense test proves
the weaker lower bound T and an independent upper bound.

At radius m=384 use the [folded comparison](check_close.cpp)
with the [same grid and arithmetic as at 127](nine_cycle.md#independent-upper-bound-at-127).
The scale is S=5·10⁹. Use 64 ordinary iterations for
the upper bound and then 24 iterations with a frozen
correction and six refreshed two-step blocks for the
lower bound. The candidates must pass the integer tests

    248164 P − 10000 C ≻ 0,    4829 C − 119837 P ≻ 0,

where P denotes the respective interpolated parent
and C its child sum. At each of 65 folded targets
test every unordered pair of 3,820 refined directions
from the 1,536-ray mesh. This gives 474,377,150 strict
checks per bound. Before checked narrowing the absolute
difference entries are below
(4·248164+256·10000)m² S < 2⁷². The iteration bounds
1284m² S < 2⁶⁰ and 257m² S² < 2⁹⁰ are unchanged.
The [independent test](check_129_bounds.py) checks
11,460 projections, 520 unfolded branches and 25,480
expanded comparisons on a small mesh.

## Independent aligned mesh

As a check with no sparse extension we also obtain

    190167/7663 < R(129) < 190614/7681.

This improves the sparse upper bound slightly. Its lower
bound alone does not separate 129 from the cap at 1023.
Use the [aligned half list](center_knots.hpp) at m=1260
with S=2·10⁹. Reflection gives 1,792 rays and the two
inverse images per ray give a total of 4,370 directions
after deduplication. Here both slots use the full mesh.
Use 72 ordinary iterations for the upper test, followed
by 28 with a frozen correction and six refreshed pairs
for the lower test. Each passed 620,791,275 integer
comparisons on the refined directions.

The independent determinant construction checks 13,110
projections. The same iteration estimates now give
1284m² S < 2⁶² and 257m² S² < 2⁹¹. Before checked
narrowing the absolute differences are bounded by
(4·190614+256·7681)m² S < 2⁷⁴. Each candidate is tested
separately. The search also tried weaker fractions with
the same read-only comparison.

## Smaller delays

Apply the [direct upper test](restricted18.md#exact-centers-through-delay-nineteen)
with the new [nonuniform linear meshes](check_adaptive.cpp).
The mesh searches tried symmetric exchanges of rays on
the square to lower the dominant eigenvalue of the
single linear transfer. The proof uses only the resulting
grids and the integer tests on all folded rows. At
p=2^c±1 the number of comparisons is (p+1)m(m+1)/4
for m rays. Both signs are required.

| Delays | Rays | Sweeps | Rate cap | Comparisons |
|---|---:|---:|---:|---:|
| 9, 11, 12, 13 | 288 | 56 | 124079/5000 | 618,080,832 |
| 14, 15 | 128 | 64 | 248161/10000 | 405,815,424 |
| 16 | 128 | 72 | 248161/10000 | 541,073,472 |
| 17 | 128 | 80 | 248161/10000 | 1,082,138,688 |

For each fraction a/b the bound
a B + 16 b (9B+8) < 2⁴⁶ with B=4·10⁷ applies
before the determinant tests. The geometry checks
cover 832 interpolation stencils. The counts include
118,816, 393,232, 524,296 and 1,048,584 unfolded branches
respectively in the independent tests. At c=17 the
[paired sweep](check_paired_center.cpp) stores one candidate
table and rounds the relevant rows afresh in the final
integer check. Eight small odd centers on each of the two
paired grids reproduce the ordinary two-table iteration
for four sweeps. Both caps times δ are
below T. At 1023 and 1025 the same 288-ray search
with 56 sweeps failed to certify 3102/125. These
failures do not determine the sign of either comparison.

## Delays 18 through 21

The [four finite suffix tests](retuned_finite.md) give the
uniform bound 24.815810 for both signs on this range.
Each unweighted parent fails at 24.8161. Positive integer
weights on the four graphs give the stronger result.

## Every delay from 22 onward

The [retuned nine-bit test](retuned_graph.md) gives the
uniform upper bound 24.815959 at both signs for every
c≥22. This is below T/δ. The following independent trace
calculation avoids the large graph at sufficiently long delays.

The [paired trace estimate](retuned208.md) and the stronger
lower bound T give the sufficient cutoff 142901. The
[joint angular and boundary estimates](retuned_cells.md)
give R(2^c±1)^c < 4.077747 η^c for both signs at c≥6
with η=24.81544485. The rational logarithm checks give

    52379 log(T/(δ η)) < log 4.077747 < 52380 log(T/(δ η)).

The left inequality concerns only the estimate.

## Reproduction

First verify the [retuned candidate](retuned208.md#reproduction)
and the [three-slot test](retuned_cells.md#reproduction).
Run the [sparse tests](sparse_endpoint.md#reproduction)
and both the [finite](retuned_finite.md#reproduction) and
[uniform](retuned_graph.md#reproduction) signed graph tests.
For the direct checks run

```sh
set -e
g++ -std=c++17 -O3 -march=native -ffp-contract=off -fopenmp check_close.cpp -o /tmp/close129
OMP_NUM_THREADS=1 /tmp/close129 --bounds129
OMP_NUM_THREADS=2 /tmp/close129 --aligned129
g++ -std=c++17 -O3 -march=native -ffp-contract=off -fopenmp check_two_centers.cpp -o /tmp/centers129
OMP_NUM_THREADS=2 /tmp/centers129 --compare129
OMP_NUM_THREADS=1 /tmp/centers129 --outer129
g++ -std=c++17 -O3 -march=native -ffp-contract=off -fopenmp check_paired_center.cpp -o /tmp/paired129
OMP_NUM_THREADS=3 /tmp/paired129 --sample
OMP_NUM_THREADS=1 /tmp/paired129 --outer129
g++ -std=c++17 -O2 check_high_sample.cpp -o /tmp/edges129
/tmp/edges129 compare129
python3 -B check_129_bounds.py
```

The wide center run also tried intermediate upper
thresholds before accepting 248164/10000. These extra
read-only checks leave the candidates unchanged. The
outer delays were tested in separate drivers using
the same grid and comparison kernel.
