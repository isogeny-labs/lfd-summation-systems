# Testing the seventh distinct minimum at h=2

**Partial theorem.** For every real 1<a<2 outside
{3/2,5/4,11/8,21/16,15/8,17/16}, we have

    d(a) > d(17/16) + log₂(422400/422399)

except possibly for rational slopes whose odd parts give
r≡±1 modulo 512. The inequality also holds in this
family if both coprime odd parts are at most 31. Whether the
same separation holds on the entire octave remains open.

## The candidate and small pairs

Use the [sixth comparison](sixth_slope.md) and its notation.
The new integer comparisons give

    4969/200 = 24.845 < 24.847 < 2112/85 < R(17) < 1963/79.

Thus a uniform bound of 24.847 on any remaining family suffices
for the displayed gap, since (2112/85)/24.847 = 422400/422399.
Use R(p/q)=G 2^(−d(p/q)) on positive odd parts and d=1,
G/2<24.8 for real irrational slopes.

The [column test](check_column_order.cpp) uses all 18 integer
targets at p=17. As in the fifth proof, the numerator T−i+j+17k
lies between −1 and 35, so every even value gives an interior
target from 0 through 17. The upper test uses radius 96, giving
940 refined rays and 15,904,800 comparisons. The lower test uses
radius 144 with 1,406 refined rays and 35,583,048 comparisons.
Both start with 48 iterations at scale 10⁸. For the lower test
use the [local corrections](sixth_slope.md#a-lower-comparison-with-local-corrections)
with P=2112 f and D=85 Bf−P. The same arithmetic bounds apply
because 144≤156. Only the final independent positive-definiteness
checks are needed for the conclusion. A separate construction
at radius 96 gave the weaker lower bound 4547/183.

The [row test](check_minimizer.cpp) verifies 4969 f−200 Lf
positive definite for the 206 other coprime odd pairs p,q≤31
excluding the six earlier centers and 17 itself. In particular
it treats the exact additional center 1/3. Use 48 iterations
at mesh radius 8 and scale 10¹¹, except at q=1 with p=9,13,31
(radius 12) or p=7 (24), where the scale is 10¹⁰. The entry
bound (200·72+4969)(6·8)²·10¹¹<2⁶² dominates the other radii
at their reduced scale. Determinants use signed 128-bit products.

## Infinite families

Retain the partition and shifts from the
[sixth comparison](sixth_slope.md#all-competing-directions).
The [adaptive verifier](check_adaptive.cpp) tests the ordinary
classes and the delayed classes at 3, 5, 15, 17, 21 and 1/3 at
24.847. These changes suffice in the ordinary partition.

| Representatives up to sign | Modulus | Rays per slot | Steps | Upper bound in reference run |
|---|---:|---:|---:|---:|
| 29 | 64 | 64 | 38 | 24.8378 |
| 31, 47 | 128 | 48 | 40 | 24.8399 |
| 127 | 256 | 64 | 40 | 24.8368 |
| 255 | 512 | 64 | 40 | 24.8371 |

At 3 the two-change bound from the sixth comparison was
24.851908. Use a longer window in the [common delayed
test](fourth_slope.md#a-common-delayed-test). Take D=7, L=3,
64 rays, 38 iterations and

    W = (10000000,9801987,9910404,9890603,
         9950125,9851119,9940180,9860975).

Thus u=s+(t mod 16), a=t₄+2t₅+4t₆ and h=δ_(c−1)+2δ_(c−2).
The same proof works for every c≥8. It gives 20·8·4=640
states. The integer test checks 167,772,160 entries with
an upper bound of 24.840329 in the reference run.

The separate delayed 11 test already gives 24.842238. The
delayed 17 test applies to every r=±(17+2^c w) with c≥8
finite and w odd. The exact center is excluded. With the
other exact centers treated as above or excluded by the
theorem, the checks cover 254 of 256 odd residues modulo
512 counting the centers in their families.

## Reproduction and handoff

Use Python 3.9 or later and a C++17 compiler supporting
signed 128-bit integers. OpenMP is optional.

```sh
g++ -std=c++17 -O3 check_column_order.cpp -o /tmp/check_column_order
g++ -std=c++17 -O3 -fopenmp check_minimizer.cpp -o /tmp/check_minimizer
g++ -std=c++17 -O3 -fopenmp check_adaptive.cpp -o /tmp/check_adaptive
g++ -std=c++17 -O3 -fopenmp check_second.cpp -o /tmp/check_second
/tmp/check_column_order --seventh
OMP_NUM_THREADS=3 /tmp/check_minimizer --seventh
OMP_NUM_THREADS=3 /tmp/check_adaptive --seventh-base
OMP_NUM_THREADS=3 /tmp/check_second --fourth
python3 check_fifth_states.py
python3 check_seventh_states.py
```

The [finite examples](check_seventh_states.py) compare the
recurrence with direct matrix products and the terminal carry
at all 18 targets and depths 1 through 6. At target zero the
terminal function of the sixth examples gives 13,024 at depth
1 and 181,735,426,576 at depth 6. These checks alone give no
asymptotic bounds. The script also tests 153,600 raw updates
at 3 and checks that all 640 stored states are exercised.

The ordinary test at ±255 modulo 512 covers exactly the
deviations from ±1 at c=8. The trial with 48 rays returned
24.847306, missing the required threshold. The remaining
family is r=±(1+2^c w), c≥9 finite and w odd.
The sixth comparison's linked upper bound 24.851267 exceeds
even the upper bound 1963/79 at 17. This leaves the question
open. It supplies no lower bound on actual rates. One next
test is to increase the seven-bit memory of the linked transfer
while retaining its two prediction bits. The extra
ordinary test at ±255 permits D=8 and c≥9. A larger mesh
will need more memory or another symmetry reduction.
