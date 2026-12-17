# Comparing consecutive queue states

**Theorem.** At h=2 the seventeenth distinct minimum
on the real octave is attained uniquely at **255/128**.
For every slope a outside the first seventeen,

    d(a) > d(255/128) + log₂(22275000/22274873).

Work with the same h=2 operator L, signed parent h and
[positive row propagation](full_sixteenth.md). We use the
positive test U=L¹⁴ h for both signs at every c≥18.

## A bound that depends on the current word

Normalize by complementing the entire state when the bit
immediately after the 14-bit prefix P is one. Write
x=s−value(P) in this normalization. Use the three rational
caps

    l = 24.81848,    m = 24.81880,    u = 24.81912.

The [uniform bound](full_sixteenth.md#full-comparison)
gives L U ≤ u U. We will only need this cap on a small
set H. Away from H we check L U ≤ m U. On **every**
possible successor of H we check L U ≤ l U.
Denote the set of those successors by S.

Set V=(l/m)U on S and V=U elsewhere. Then 0≺V≤U,
and L V ≤ m V everywhere. Indeed on S use
L V ≤ L U ≤ l U. On H outside S every branch has its
child in S, so L V = (l/m)L U ≤ (lu/m)U < m U,
since m²−lu=1024/10¹⁰. Elsewhere L V ≤ L U ≤ m U.
This proof also works if H intersects S.

The [positive comparison](signed_difference.md#consequence-for-rates)
therefore gives R(2^c±1)≤24.81880. The rescaling depends
only on the queue state and preserves positive definiteness
in the quadratic argument. The linear interpolation
continues to act on the same discrete ray indices.

## How to determine H and S

First apply the [depth test](check_signed_difference.cpp)
with cap m starting at depth 9 and stopping at 11.
Keep the entire group whenever even one ray pair is pending.
One such group y propagates to [2y−2,2y+1] intersected
with the next group range. Iterating to depth 14 gives

    H = ⋃_{pending y} [8y−14,8y+7] ∩ [−16384,1],

where intervals contain integers only. Outside H the
inequality at m follows by three applications of the
positive transfer. These shorten the prefix to 11 bits
in the child, preserving the distinguished zero bit.

For one forward step at **fixed** depth 14, however, the
zero bit moves into the prefix. Before renormalizing,
the two possible indices are t=floor(x/2) and t+1.
If the next distinguished bit is one, reflect each index
v to 1−16384−v. This follows by replacing the carry with
its negative and the 14 prefix bits with their complements.
Both possibilities are allowed, since the original word
contains further bits after the distinguished bit.
Taking all four indices for each x in H gives S.
The [independent checker](check_mixed17.py) enumerates
the underlying transitions on ungrouped prefixes, carries,
both choices of distinguished bits and every digit branch.
It also checks the four weighted inequalities per group.

Finally run the same depth test at l on S, starting
at depth 11 and ending at depth 14. Both tests retain
the exact same rounding estimates and check both twists.
Only λ in the initial difference changes. In particular
both numerators for λ/25 have decreased at the same divisor.

## Integer results

| Cap | Depth | Groups computed | Direct tests | Scalar visits | Pending rows |
|---|---:|---:|---:|---:|---:|
| m | 9 | 514 | 4,243,584 | 1,444,595,635 | 51,374 |
| m | 10 | 332 | 1,077,976 | 284,008,992 | 28,815 |
| m | 11 | 178 | 116,450 | 24,930,104 | 14,975 |
| l | 11 | 16 | 132,096 | 33,476,336 | 0 |

All 2,050 groups at depth 11 were covered by direct tests
or inheritance at m except for pending rows in exactly
the ten groups −1860 through −1851. Thus

    H = [−14894,−14801],
    S = [−8983,−8936] ∪ [−7447,−7400].

The successor run requested just those 96 groups at
depth 14. They reduce to 52, 28 and 16 groups at depths
13, 12 and 11. All passed already at depth 11 with the
smaller cap. The deepest scalar split in this run used
seven bits. The initial run used up to 15 bits and
retained every unresolved row as described above.

## The lower comparison at 255

Use the [folded integer comparison](sixteenth_slope.md#separating-255-and-257)
at radius 288 and scale T=5·10⁹. Start with 64
ordinary iterations followed by 24 corrected steps and
six corrected pairs. For all 128 folded targets, 1,152
rays and 2,846 refined directions, the [integer verifier](check_close.cpp)
proved positivity of the parent and

    359 C − 8910 P ≻ 0.

The latter used 518,563,968 tests. The earlier arithmetic
bounds apply with 1284·288² T < 2⁵⁹ and
257·288² T² < 2⁸⁹. The difference entries before checked
narrowing have magnitude at most (4·8910+256·359)288² T
< 2⁶⁶. The independent checker reproduces 8,538 projections,
1,024 branches and 50,176 expanded tests at small radius.

Hence R(255)>8910/359. The [sixteenth theorem](full_sixteenth.md)
places 257/256 immediately after the first fifteen.
For every remaining slope apart from 255/128,
the [restricted comparison](restricted18.md) gives rate
at most R(127)<9927/400<m or the signed argument above
applies. The ratio (8910/359)/m is 22275000/22274873.
This proves uniqueness and the uniform gap. The bound m
still exceeds the available lower bound for R(127).

The [two-state obstruction](cycle_obstruction.md)
shows that the same choice of parent with arbitrary
positive prefix weights cannot reach 7321/295 at any
fixed depth uniformly over all sufficiently long queues.

## Reproduction

Use the [same preparation](signed_difference.md#reproduction)
and the [full sixteenth checks](full_sixteenth.md#reproduction).
With the same prepared file, run

```sh
export OPENBLAS_NUM_THREADS=1
g++ -std=c++17 -O3 -march=native -mprefer-vector-width=512 -fopenmp -DSELECTOR_MIDDLE check_signed_difference.cpp -o /tmp/mid
g++ -std=c++17 -O3 -march=native -mprefer-vector-width=512 -fopenmp -DSELECTOR_AFTER check_signed_difference.cpp -o /tmp/after
OMP_NUM_THREADS=2 /tmp/mid /tmp/diff.bin > /tmp/mid.log
python3 -B check_mixed17.py --partial --missing /tmp/mid.log > /tmp/after.in
OMP_NUM_THREADS=2 /tmp/after /tmp/diff.bin < /tmp/after.in > /tmp/after.log
python3 -B check_mixed17.py /tmp/mid.log /tmp/after.log
g++ -std=c++17 -O3 -march=native -mprefer-vector-width=512 -fopenmp check_close.cpp -o /tmp/close17
OMP_NUM_THREADS=1 /tmp/close17 --lower255fine
```

The first Python call generates inputs. Only the second
one verifies complete coverage. Keep both logs from
the displayed runs. The lower test used the same candidate
and integer verifier with an exploratory eigenvalue estimate
to select the fraction. The published mode fixes this
fraction directly. No floating-point estimate is used
to accept a comparison.
