# Testing the fifth distinct minimum at h=2

**Open question.** Is there an ε>0 such that
d(a) ≥ d(21/16)+ε for every real 1<a<2 outside
{3/2,5/4,11/8,21/16}?

**Partial theorem.** One may take ε=log₂(201762/201761) in
the strict comparison d(a)>d(21/16)+ε for all the indicated real
slopes except possibly rational slopes whose odd parts give
r≡±1 or ±3 modulo 256. The comparison also holds in those
classes whenever the coprime odd parts are both at most 31.

## Two close candidates

Use R(r) and G from the [fourth comparison](fourth_slope.md).
The exact inequalities are

    R(15) < 4921/198 < 1019/41 < R(21) < 2635/106.

The middle cross-products differ by one. In particular the
ratio of the lower bound at 21 to the upper bound at 15 is
201762/201761. Every other coprime odd pair p,q≤31 outside
the four earlier centers has R(p/q)<497/20=24.85, with 15
and 21 handled separately as above.

The [column test](check_column_order.cpp) uses the [exact
recurrence](reverse.md#the-exact-recurrence) for r=p=15 or 21
on integer targets 0≤T≤p. All four triples stay in this set
since the even numerator T−i+j+pk lies between −1 and 2p+1.
Let B be this exact linear transfer acting on the three columns.
Iterate on the initial product of the norms to powers 1,1,2.
At T=0 the sum of its iterates over triples of coordinate
vectors is between S_n(p,0) and 2 S_n(p,0), by comparing the
sum of two column norms with their Euclidean combination.
As max_T S_n(p,T)≤2 S_n(p,0), its rate is R(p). Any continuous
positive test function of the same homogeneities is comparable
to the initial product on unit triples by compactness. Thus a
strict positive test for Bf−αf gives R(p)>α and a strict test
for αf−Bf gives R(p)<α, again using compactness for strictness.

Use the [row cone construction](minimizer.md#a-finite-proof-on-real-cones)
on **columns** instead. The third slot is an exact quadratic,
transformed by substituting A_k z. On the first two slots the
preimages of (x,y) up to scaling are (2x,x−y) and (y−x,2y).
Add these preimages to the original square rays and remove
duplicate directions. On each refined cone pair both sides
are bilinear in the first two slots. Positive definiteness at
all pairs of boundary rays therefore suffices.

| p | Mesh radius | Refined rays | Target and ray-pair checks |
|---:|---:|---:|---:|
| 15 | 72 | 690 | 7,617,600 |
| 21 | 144 | 1,406 | 43,490,392 |

The trial table uses 48 iterations at scale 10⁸ and reflection
to fill the second half. Every target is checked independently.
Interpolation weights in a slot sum to at most 6m at radius m.
The quadratic substitution costs a factor at most four, with
four branches. Absolute entries in the integer comparisons
are bounded by (200·16+5000)(6·160)²·10⁸<2⁶⁰. Determinants
and rescaling use signed 128-bit products.

The [row checker](check_minimizer.cpp) checks 497f−20Lf
positive on 207 other pairs using 48 iterations. Use radius 8
except for q=1 with p=9,13,31 (12), p=7 (24) and p=17 (96).
The respective scales are 10¹¹ at radii 8 and 12, 10¹⁰ at
24 and 10⁸ at 96. The entry bound
(20·72+497)(6·16)²·10¹¹<2⁶¹ also covers the larger meshes at
their reduced scales.

## Uniform comparison away from two families

Apply [the fourth proof](fourth_slope.md#complete-partition)
with the same nonuniform column meshes. The new
[adaptive tests](check_adaptive.cpp) enforce 24.8535, which is
strictly below 4921/198. The ordinary classes are listed up
to sign. Each covers all lifts of the indicated residue.

| Modulus | Representatives | Rays | Steps |
|---:|---|---:|---:|
| 64 | 13,19,23,25,27 | 36 | 32 |
| 64 | 7,9,29 | 48 | 38 |
| 128 | 31,47,49,61 | 36 | 32 |
| 128 | 33 | 48 | 38 |
| 128 | 59 | 48 | 36 |
| 256 | 125 | 36 | 36 |
| 256 | 43,63,65,111,113 | 48 | 38 |
| 256 | 127 | 48 | 40 |
| 512 | 85 | 48 | 36 |

For delayed classes use [the shift proof](fourth_slope.md#a-common-delayed-test)
with L=1, 48 rays per slot and weights (10⁷,W₁). For each
signed center p/q write qr=p+2^c w after choosing sign, w odd.

| p/q | D | Least c | W₁ | Steps |
|---:|---:|---:|---:|---:|
| 21 | 6 | 7 | 9900000 | 32 |
| 15,17 | 7 | 8 | 9900000 | 38 |
| 5 | 6 | 7 | 9880000 | 36 |
| 1/3 | 8 | 9 | 9897000 | 46 |

Include the existing [delayed test at 11](fourth_slope.md#arbitrarily-late-deviations-from-11)
for c≥6, which is already below 24.842238. The exact centers
15,17,1/3 satisfy the small-pair bounds. The centers 5,11,21
are excluded from the comparison. These ordinary and delayed
classes partition 248 of 256 odd residues modulo 512, counting
the centers within their families. The [finite check](check_fifth_states.py)
also exercises 931,840 raw transitions in the new delayed tests.
For rational slopes convert to d by R=G 2^(−d) on odd parts.
For real irrational slopes use d=1 and G/2<24.8.

## Reproduction and handoff

Run from this directory with a C++17 compiler supporting
signed 128-bit integers and Python 3.9 or later.

```sh
g++ -std=c++17 -O3 check_column_order.cpp -o /tmp/check_column_order
g++ -std=c++17 -O3 -fopenmp check_minimizer.cpp -o /tmp/check_minimizer
g++ -std=c++17 -O3 -fopenmp check_adaptive.cpp -o /tmp/check_adaptive
g++ -std=c++17 -O3 -fopenmp check_second.cpp -o /tmp/check_second
/tmp/check_column_order
OMP_NUM_THREADS=3 /tmp/check_minimizer --fifth
OMP_NUM_THREADS=3 /tmp/check_adaptive --fifth
OMP_NUM_THREADS=3 /tmp/check_second --fourth
python3 check_fifth_states.py
```

The remaining cases are deviations from ±1 and ±3 at c≥8.
The fourth proof's upper bounds 24.8694 and 24.8604 do not
reach 24.8535. This leaves both classes open. A next test
could retain longer windows of changes or constrain successive
guesses of the incoming bit. If D increases, also check every
intervening residue. The finite comparisons do not settle
arbitrarily late deviations.
