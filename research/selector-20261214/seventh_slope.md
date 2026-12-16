# The seventh distinct minimum at h=2

**Theorem.** For every real 1<a<2 outside
{3/2,5/4,11/8,21/16,15/8,17/16}, we have

    d(a) > d(17/16) + log₂(422400/422399).

The [sixth comparison](sixth_slope.md) puts {1,2}, 3/2, 5/4,
11/8, 21/16 and 15/8 first on the closed octave. This
computer-assisted proof places 17/16 seventh.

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

The separate [delayed 11 test](check_second.cpp) gives 24.842238. The
delayed 17 test applies to every r=±(17+2^c w) with c≥8
finite and w odd. The exact center is excluded.
The ordinary test at ±255 modulo 512 covers the
deviations from ±1 with c=8. A 48-ray trial there
gave 24.847306, too high for this comparison. The 64-ray
test passes. The only family left is ±1 modulo 512.

## Linked predictions for every finite delay c≥9

Choose the sign so r=1+2^c w, with w odd. Use the
[linked prediction](fifth_slope.md#linking-consecutive-predictions-at-1)
at D=8 and L=6. Write T=s+t+2^c y with 0≤s≤2, 0≤t<2^c.
Let δ_j=t_j xor t_(j−1), and P_j have bits δ_j through
δ_(j−5), newest first starting at the low bit. Use the
64 integers W in `Folded` in the adaptive verifier. Store

    a=floor(t/4) mod 64,   u=s+(t mod 4),    h=P_(c−1) mod 32,
    e=y₀ xor w₁,           l=t_(c−1) xor w₁.

For the common guesses b=t₈ and z=y₁ xor w₁, the four branches
indexed by i,k have

    j=(u+i+k) mod 2,             Δ=k xor e xor l,
    u'=(u−i+j+k)/2+2(a mod 2),  a'=floor(a/2)+32b,
    h'=(2h+Δ) mod 32,           e'=z xor (e k),    l'=e xor k.

Indeed t shifts down with new top bit y₀ xor k. The carry from
y₀+k in y+wk gives the update for e. As in the common delayed
test, set V(t) to the product of W[P_j]/10⁷ for 8≤j<c. Then

    V(t')/V(t) = W[2h+Δ]/W[P₈],

where a+64b supplies bits 2 through 8 for P₈. This is valid
also at c=9 with one factor. Maximize over b,z **after**
summing the four weighted interpolations. Allowing all choices
covers every actual pair even when the windows overlap.

### Two symmetries

Write J for coordinate exchange on one column. The
[complement symmetry](fifth_slope.md#why-half-the-states-suffice)
acts here by

    (a,u,h,e,l) ↦ (63−a,5−u,h,e,1−l),    (b,z) ↦ (1−b,z xor e).

It complements all three digits and applies J to all three
columns. A second symmetry exchanges the first two columns
while applying J to both. In fact

    (i,j,k) ↦ (1−j,1−i,k)

preserves −i+j, the parity condition, every child state and
both weight indices at fixed b,z. Since J A_i = A_(1−i) J,
the resulting action on the transformed columns is the same
exchange with J. The two linear meshes agree, and J acts by
negating the ray index modulo 64, up to sign. Hence both
symmetries commute with exact interpolation and with the
maximum over the common guesses.

Use coordinates (X,Y,Z) with Y equal to J applied to the
original second column. Its digit becomes 1−j. The second
symmetry now simply exchanges X and Y. Extend the candidate
from a<32 and ray indices x≤y by both symmetries, which
commute. A lookup sorts x,y before reading the triangular
array. At b=1 first complement the child state and reflect
each output index of the interpolation stencil. There is no
multiplicity factor. Every original branch is still summed.
It suffices to prove the exact inequality at the stored
entries, even when the rounding errors lack these symmetries.

### Integer comparison and memory

Keep the [fourth comparison's integer stencils](fourth_slope.md#integer-bounds-for-nonuniform-meshes)
with Q=2²⁵ and scale 10⁷. At fixed k and guesses apply the
second linear slot, then the first, with ceilings. Add the
two i terms before applying the common quadratic stencil with
another ceiling. This dominates the exact interpolation by
linearity and nonnegativity. The intermediate bounds in units
of the scale are 3, 9, 18, 162. Even 162·10⁷ Q+Q fits in
64 unsigned bits. The weighted sum over k and the final ceiling
use the same bounds as before. In particular the numerator is
at most 324·10¹⁴ and the result is at most
ceil(324·10⁷·20/19)<2³².

There are 32·6·32·4=24,576 stored states and 64·65/2
linear ray pairs, for 3,271,557,120 entries including the last
slot. A slab holds all entries at a fixed a. Outputs 2d and
2d+1 read exactly the slab pair d and 31−d for 0≤d<16.
These pairs partition the input, so two temporary slabs suffice
for a trial sweep. The integer comparison keeps the entire
input fixed and checks one output slab at a time.

The pilot starts from ones and rescales by 0.04 per sweep.
It stops after 72 steps or when the sampled ratio drops below
24.846 at a multiple of four. Only the final integer test
contributes to the proof. It requires 1≤f≤10⁷ and
floor(10⁶ g/f)+1≤24847000 at **every** stored coordinate,
where g is the rounded upper table. The reference run took
28 sweeps and returned 24.844253. The largest upper bound in
the ordinary and delayed tests was 24.845652, at ±63 modulo 256.

By the common delayed induction the exact depth-m sums on
rays are bounded by C_r (24.847)^m V(t) f. For fixed c the
positive factors range over a finite set, so a depth-zero
constant exists. The coordinate axes are present. This gives
R(r)≤24.847 for every such unit. The bound on rates is uniform
in c, while C_r may depend on c. The exact center ±1 is excluded.
There are 208 ordinary and 48 delayed residues modulo 512,
including the exact centers in their families. As in the fifth
comparison the only exact center still to bound separately is
±1/3, covered above.
No uniform finite-depth prefactor is asserted.

## Reproduction and handoff

Use Python 3.9 or later and a C++17 compiler supporting
128-bit integers and 64-bit size_t. OpenMP is optional.
Allow 16 GiB of memory for the linked comparison alone.
Its trial arrays use about 13 GiB. The smaller comparison
in `check_folded.cpp` is a separate regression test.

```sh
g++ -std=c++17 -O3 check_column_order.cpp -o /tmp/check_column_order
g++ -std=c++17 -O3 -fopenmp check_minimizer.cpp -o /tmp/check_minimizer
g++ -std=c++17 -O3 -march=native -fopenmp check_adaptive.cpp -o /tmp/check_adaptive
g++ -std=c++17 -O3 -fopenmp check_second.cpp -o /tmp/check_second
g++ -std=c++17 -O3 check_folded.cpp -o /tmp/check_folded
/tmp/check_column_order --seventh
OMP_NUM_THREADS=3 /tmp/check_minimizer --seventh
OMP_NUM_THREADS=3 /tmp/check_adaptive --seventh-base
OMP_NUM_THREADS=3 /tmp/check_second --seventh
/tmp/check_folded
OMP_NUM_THREADS=4 /tmp/check_adaptive --seventh-linked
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

The same script checks 1,523,712 raw transitions at 1 for
c=9 through 13, reaching all 24,576 stored states. It tests
both symmetries on all 393,216 state and digit choices.
The [packing test](check_folded.cpp) expands
a deterministic random positive table on two eight-ray meshes
into the original coordinates. All 7,077,888 packed outputs
match the direct computation, which uses the full 25,165,824
input entries. This check shares the mesh stencils and independently
evaluates the projections and carry lookups. It also compares 393,216 branch projections
under both symmetries before intermediate ceilings.

The finite rankings from depth 12 to depth 16 put 7/4 next
through odd parts 31 in both models. Extending the search
through 63 puts 43/32 ahead of 7/4 in both. Start the eighth
comparison by separating these two rates rigorously. The finite
rankings alone cannot identify the next minimum.
