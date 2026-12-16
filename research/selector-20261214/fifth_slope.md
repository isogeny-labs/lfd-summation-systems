# The fifth distinct minimum at h=2

**Theorem.** For every real 1<a<2 outside {3/2,5/4,11/8,21/16},

    d(a) > d(21/16) + log₂(9843/9842).

Together with the [fourth comparison](fourth_slope.md), this
identifies the first five distinct minima on the closed octave.
They occur at {1,2}, then 3/2, 5/4, 11/8 and 21/16.

This is a computer-assisted proof. It combines a lower test
R(21)>3281/132 with R(r)≤4921/198 for all other odd
2-adic units outside {±1,±3,±5,±11,±21}. Their ratio gives
the stated gap. As before, remove powers of two and use
R(p/q)=G 2^(−d(p/q)) on positive odd parts. For irrational
real slopes use d=1 and G/2<24.8.

## Two close candidates

Use R(r) and G from the [fourth comparison](fourth_slope.md).
The exact inequalities are

    R(15) < 4921/198 < 3281/132 < R(21) < 2635/106.

The ratio (3281/132)/(4921/198) reduces to 9843/9842.
Every coprime positive odd pair p,q≤31 outside the four
earlier centers and {15,21} has R(p/q)<497/20=24.85.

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

Apply the [cone construction](minimizer.md#a-finite-proof-on-real-cones)
to columns. The third slot is an exact quadratic,
transformed by substituting A_k z. On the first two slots the
preimages of (x,y) up to scaling are (2x,x−y) and (y−x,2y).
Add these preimages to the original square rays and remove
duplicate directions. On each refined cone pair both sides
are bilinear in the first two slots. Positive definiteness at
all pairs of boundary rays therefore suffices.

| p | Mesh radius | Refined rays | Target and ray-pair checks |
|---:|---:|---:|---:|
| 15 | 72 | 690 | 7,617,600 |
| 21 | 240 | 2,344 | 120,875,392 |

The column trial table uses 48 iterations at scale 10⁸ and reflection
to fill the second half. Every target is checked independently.
Interpolation weights in a slot sum to at most 6m at radius m.
The quadratic substitution costs a factor at most four, with
four branches. Absolute entries in the integer comparisons
are bounded by (200·16+5000)(6·240)²·10⁸<2⁶¹. Determinants
and rescaling use signed 128-bit products.

The [row checker](check_minimizer.cpp) checks 497f−20Lf
positive on 207 other pairs using 48 iterations. Use radius 8
except for q=1 with p=9,13,31 (12), p=7 (24) and p=17 (96).
The respective scales are 10¹¹ at radii 8 and 12, 10¹⁰ at
24 and 10⁸ at 96. The entry bound
(20·72+497)(6·16)²·10¹¹<2⁶¹ also covers the larger meshes at
their reduced scales.

## Covering the odd units

Apply [the fourth proof](fourth_slope.md#complete-partition)
with nonuniform column meshes. The [adaptive tests](check_adaptive.cpp)
enforce 24.8535, strictly below 4921/198, on all ordinary and
delayed classes tested here.
The ordinary classes are listed up to sign. Each covers all
lifts of the indicated residue.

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

For the following delayed classes use [the shift proof](fourth_slope.md#a-common-delayed-test)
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
15,17,1/3 satisfy the small-pair bounds. The centers 1,3,5,11,21
are excluded from the comparison. With the delayed classes
±1 and ±3 modulo 256 treated below, the families partition
all 256 odd residues modulo 512, including their exact centers.

## Delayed classes at 3 and 1

Use D=7 for both. At 3 take the two-change transfer from the
[fourth proof](fourth_slope.md#a-common-delayed-test) with
W=(10000000,9806000,9936000,9869000). The only changes are
72 rays per slot and 40 iterations. This bounds the ratio by
24.8520 in the reference run.

### Linking consecutive predictions at 1

For r=1+2^c w with c≥8 finite and w odd, use the fourth proof's
decomposition T=s+t+2^c y. Here 0≤s≤2 and 0≤t<2^c. Take L=5.
The usual state has

    u=s+(t mod 4),    a=floor(t/4) mod 32,    h=P_(c−1) mod 16,

where P_j is the five-bit window of changes ending at bit j,
newest change first in low-to-high order. Now retain two extra
bits e=y₀ xor w₁ and l=t_(c−1) xor w₁. Thus the prediction g
in the shift proof is fixed as e xor l. Write b=t₇ and
z=y₁ xor w₁. Maximize only over (b,z), with the same choice for
all four branches i,k. The transitions are

    j=(u+i+k) mod 2,             Δ=k xor e xor l,
    u'=(u−i+j+k)/2+2(a mod 2),  a'=floor(a/2)+16b,
    h'=(2h+Δ) mod 16,           e'=z xor (e k),   l'=e xor k.

Indeed t'_(c−1) is y₀ xor k. Since y' is (y+wk) with its
low bit removed, y'₀ is y₁ xor (w₁ k) xor (y₀ k), the last
term coming from the carry. This proves both extra updates
without fixing any higher bits of w. In particular the next
prediction cannot be chosen independently for each child.

Use the 32 integer weights in `Linked` and the 64-ray meshes in
`nodes`. As in the fourth proof, the weight ratio is
W[2h+Δ]/W[P₇], where P₇ is determined by a+32b. No disjointness
of the two windows is required. At c=8 the weight product has
just one factor, which is replaced by the incoming factor.

### Why half the states suffice

Let J exchange the two coordinates of a column. Complement all
three digits and change

    (s,t,y) ↦ (2−s, 2^c−1−t, w−1−y).

This takes T to r−T. On stored states the involution is

    (a,u,h,e,l) ↦ (31−a, 5−u, h, e, 1−l).

Use choices (1−b,z xor e) on the other side. This is a bijection
of the four choices independent of i,k. The transition equations
show the children correspond under the same involution. Both
the incoming and departing change windows stay fixed. Conjugating
the column matrices by J interchanges them. On each mesh J
acts up to sign by ray index j ↦ −j modulo 64, since the lists
are reflected and the ray lengths are symmetric. Evenness
handles the endpoint sign. The exact convex interpolation
therefore commutes with this action in all three slots.

Define the test table for a≥16 by the involution and J on each
ray of the stored half. It suffices to bound the exact operator
at a<16. If b=1 the child lies in the omitted half, so the code
changes the child state to its partner and reflects the **output
indices of each interpolation stencil**. The nonnegative weights
stay attached to their own indices. This gives an upper test at
every stored entry by the [integer rounding argument](fourth_slope.md#integer-bounds-for-nonuniform-meshes).
The symmetry concerns the exact transfer and does not require
rounding errors to be symmetric.

The table has 16·6·16·4=6144 stored states. With 48 trial
iterations the checker tests 1,610,612,736 entries in integer
arithmetic. The resulting integer upper bound in the reference
run was 24.851267. Positivity and the transfer bound imply the rate
bound by the same induction as for unlinked windows, with a
depth-zero constant that can depend on the first differing bit.

## Reproduction and handoff

Run from this directory with a C++17 compiler supporting
signed 128-bit integers, 64-bit size_t and Python 3.9 or later.
Use a machine with at least 16 GB of memory. The linked test
requires two 6 GiB arrays plus scratch space. To split the run,
replace `--fifth` on check_adaptive by two invocations with
`--fifth-base` and `--linked`. The sampled ratios printed during
the trial iterations play no role in acceptance.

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

The [finite checks](check_fifth_states.py) exercise 1,003,520 raw
delayed updates, 368,640 linked updates and all 98,304
complement identities on the stored half of the states. The
shift argument works for every finite first difference, including
delays beyond the examples. The integer tests bound the
asymptotic rates. They provide no uniform finite-depth prefactor.

The next candidate from the finite rankings is 15/8. Start with
a lower test at 15, then check which upper tests remain below
that new threshold. The present comparison alone leaves the
sixth minimum open.
