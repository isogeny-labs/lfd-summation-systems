# The eleventh distinct minimum at h=2

**Theorem.** The eleventh distinct minimizing slope is **65/64**.
For every real 1<a<2 outside
{3/2,5/4,11/8,21/16,15/8,17/16,43/32,7/4,9/8,65/64},

    d(a) > d(65/64) + log₂(1 + 2^(−132)).

The [tenth theorem](tenth_slope.md) orders the preceding
values, counting the endpoints 1 and 2 as one minimum.
The proof here combines a quantitative separation at 63
and 65 with a [residue partition](#a-uniform-comparison-away-from-1-modulo-2048)
and [three uniform estimates](#both-linked-classes-at-the-smaller-cap).
The finite rankings below are independent checks on examples.

**Theorem on the finite shortlists.** Form both lists of the first
18 distinct finite scores among coprime positive odd p,q≤511 at
depths 12 and 16. Include every tied pair. At **infinite depth**
the eleventh distinct minimum among the slopes in their union
is 65/64. For any slope a in that union outside the first eleven,

    d(a) > d(65/64) + log₂(1 + 2^(−132)).

Normalize ratios by powers of two as in the [tenth proof](tenth_slope.md).
This result does not assume that either finite model identifies
the global eleventh minimum. In fact **every pair at the eleventh
score of either model loses to 65/64**.

## An explicit gap at the close comparison

Use the [integer separation of 63 and 65](tenth_slope.md#separating-63-and-65).
Let λ=22991/926 and ε=2^(−133). At every refined comparison let
P be the unnormalized parent matrix and C its image. For 63 set
D=22991P−926C and for 65 set D=926C−22991P. Both tables passed
the integer positive definiteness checks. Thus det D≥1, and the
range check in `difference` implies tr D<2⁶⁴. Consequently

    λ_min(D) ≥ det D / tr D > 2^(−64).

The [parent edge sums](eighth_slope.md#final-checks-and-arithmetic)
are at most 2·768, and the final scale is 5·10⁹. Hence

    λ_max(P) ≤ tr P ≤ 8·768²·5·10⁹,
    22991·8·768²·5·10⁹·2⁶⁴ < 2¹³³.

Thus D−ε·22991P stays positive definite. Applying the same cone
comparison at the shifted thresholds gives

    R(63) < λ(1−ε),    R(65) > λ(1+ε).

In particular their rate ratio R(65)/R(63) exceeds 1+2ε. All
upper bounds at most 24.828 are also strictly below λ(1−ε).
The proof uses the stored integer scales, without subtracting
two floating point estimates.

## Other centers

For p=2^c±1, c=7 through 11, use the [direct comparison](tenth_slope.md#exact-centers-through-delay-16)
with 64 rays and the same 52-step initialization. Replace
248301/10000 by 24828/1000. The integer difference bound is

    24828 B + 1000·16·(9B+8) < 2⁴³,    B=4·10⁷.

All 8,263,840 inequalities passed over 3,973 folded targets.
The independent full-target test checked 31,784 branches.
This proves in particular that 127/64, 129/128, 255/128
and 257/256 all have larger exponents than 65/64. The
[direct row test](check_minimizer.cpp) also gives R(1/3)<720/29
using the same mesh, scale and iteration count as for the tenth
comparison. Both integer coefficients decrease from 1167 and 47.

## Exhaustive finite examples

Use the [same two scores](tenth_slope.md#exhaustive-finite-examples-through-255).
The largest index product is now below 2²⁵. All other bounds on
the integer arithmetic are unchanged. [Direct enumeration](check_tenth_ranks.cpp)
checks all 53,187 reduced pairs in each model. In each case there
are 15,441 distinct scores. Of the unordered pairs of different
entries tied on score, 32,152 have equal residues modulo 65,536
and 45,100 have opposite residues. This accounts for every tie.
Here the residue of (p,q) is p/q modulo the depth modulus.

An [independent calculation](check_eleventh_alias.py) builds the
matrix products from the other end. It uses exact cyclic
correlations by integer multiplication. For nonnegative arrays
A,B the coefficient of each term in the convolution is at most
ΣA·max B. The packing radix exceeds this bound. Reversing A
and folding the product coefficients at the array length gives
the correlation at every shift.

For modulus N=2ⁿ write C for the linear autocorrelation. To
calculate Σ_k u(k) C(rk), split k by additive order m. Orders
1 and 2 contribute a constant for odd r. For each m≥4 enumerate
representatives t_i=(N/m)5^i with 0≤i<m/4, checking that they
exhaust the order-m elements up to sign. For r=±5^j the contribution
is the correlation of u(t_i)+u(−t_i) with C(t_i) at shift j,
since C is even. Direct sums check eight residues at each depth.

In both models, even on **all** odd residues up to sign, the
masses at each depth are distinct and the ratio of masses at
depths 16 and 12 distinguishes all 16,384 signed classes at depth
16. These are finite statements. The first 18 distinct scores
in the sampled box have the following representatives up to sign
modulo 65,536.

| Ranks | Entry | Column |
|---|---|---|
| 1–7 | 1, 3, 5, 11, 21, 15, 17 | 1, 3, 5, 11, 21, 15, 17 |
| 8–13 | 255, 32513, 43, 257, 7, 32511 | 43, 7, 65, 32703, 9, 63 |
| 14–18 | 63, 65, 32703, 85, 9 | 257, 32511, 255, 32513, 85 |

The two sets coincide. The ten earlier minima and the direct
centers 63, 65, 85 each occur as singleton pairs (p,1). For
85 use R(85)<422/17. The other five classes are covered by
the [tenth residue bounds](tenth_slope.md#ordinary-and-delayed-classes).

* The four classes 255, 257, 32511 and 32513 reduce to ±255
  or ±257 modulo 1024. Their rates are at most 24.826004.
* For 32703 choose the sign giving r≡65+2¹⁵ modulo 2¹⁶.
  The delayed bound at 65 gives R≤24.823504.

In particular the four-way tie at 257 and the eight-way tie
at 32703 both fall strictly below the rate at 65. The gap at
63 and the [tenth theorem](tenth_slope.md) now prove the claim.

## A uniform comparison away from ±1 modulo 2048

Write r for the ratio of reduced odd parts. In the [tenth partition](tenth_slope.md#ordinary-and-delayed-classes)
keep the ordinary test at 1023 modulo 2048 and omit 2047 modulo
4096. Thus the two linked classes start at c=11. Split 23 modulo
64 into 23,41 modulo 128 up to sign. Likewise split 33 modulo
128 into 33,95 modulo 256. Use these [new bounds](check_eleventh_classes.cpp)
and retain all other ordinary and delayed comparisons, except
for the replacements listed here.

| Test | Rays per slot | Bound |
|---|---:|---:|
| 23 mod 128 | 64 | 24.804715 |
| 41 mod 128 | 64 | 24.815982 |
| 33 mod 256 | 64 | 24.827947 |
| 95 mod 256 | 64 | 24.798565 |
| 31 mod 128 | 96 | 24.826239 |
| 61 mod 128 | 48 | 24.817522 |
| 85 mod 512 | 96 | 24.825389 |
| Delayed 5, D=6 | 64 | 24.820324 |
| Delayed 1/3, D=8 | 96 | 24.826481 |

Use 44 iterations except at 1/3 where we use 46.
At 5 keep the previous weights. At 1/3 use
(10000000,9876766,9948135,9928259). The [delayed rule](eighth_slope.md#delayed-residues)
holds for every finite c>D, including when the windows overlap.
The scale and integer operations are unchanged.

The [partition checker](check_eleventh.py) records the printed
bounds including those reproduced by the earlier commands.
It checks every odd residue modulo 2048. The 27 ordinary
tests cover 726 residues and the 12 delayed tests cover
296, counting their centers. The two other residues are ±1.
The largest retained bound is 24.828053 at 1023 modulo 2048,
below λ(1−ε). For the centers of the delayed tests use
the earlier rankings, the bound at 1/3, and the separation
of 63 from 65. Hence the claimed gap holds throughout these
1,022 residues outside the first eleven.

## Both linked classes at the smaller cap

Take the sign with r≡1 modulo 2048. Equality r=1 gives
the endpoints. Otherwise write r=1+2^c w with c≥11 finite
and w odd. Use the three comparisons below with the same
weights, cutoffs and integer stencils as before. Set the
[common cap](selector_cap.hpp) by compiling with
`-DSELECTOR_ELEVENTH`. The default modes retain the earlier
tests. For departing weight B the new right multiplier is

    2583 floor(B·22991·104/(926·2583)).

The numerator is at most 23910640000000 and the fraction
inside the floor is at most B, so the [old integer bounds](eighth_slope.md#exact-arithmetic)
continue to apply.

| Range of w | Rays | Coarse + fine sweeps | Matrices | Integer comparisons |
|---|---:|---:|---:|---:|
| [3,5 mod 8](tenth_slope.md#an-additional-bit-separates-two-infinite-families) | 64 | 64 + 16 | 170,393,600 | 681,574,400 |
| [±1 mod 8 except ±1](tenth_slope.md#two-arbitrary-finite-delays) | 64 | 64 + 8 | 255,590,400 | 2,044,723,200 |
| [Exactly ±1](tenth_slope.md#uniform-comparison-on-both-exact-sequences) | 96 | 72 + 32 | 915,406,848 | 1,830,813,696 |

All upper inequalities and positivity tests passed. In the
last row the 96-ray mesh has 4,656 unordered pairs, and the
two signs share a single table. Candidate generation uses
the sampled stopping threshold 24.82817. The final pass is
exhaustive. On independent eight-ray tables there were
11,796,480, 35,389,440 and 14,155,776 matching decisions
respectively. The positive counts were 59,625, 179,520 and
71,796. The arbitrary sample tables test both outcomes.

The floor itself provides strict slack. Reduce the fraction

    λ·104/2583 = 1195532/1195929.

Including the rounded discounts in the two-shift test, all
448 departing weights satisfy 8·1195929 < B ≤ 10⁷ < 9·1195929.
Thus the floor loses at least 1/1195929 in absolute value.
Relative to B·1195532/1195929 the loss is at least
1/(10⁷·1195532) > 2^(−44). This gives a uniform bound
below λ(1−ε) over all three cases. The induction constants
can depend on both finite delays. No continuity assumption
at infinite delay is needed.

Combining the partition with these two classes gives the
upper bound λ(1−ε) for every unranked rational slope.
For irrational slopes [d=1 and G/2<24.8](reverse.md#reduction-to-four-upper-bounds).
Since R(65)>λ(1+ε), the ratio exceeds 1+2ε in every case,
as claimed.

## Reproduction and handoff

```sh
g++ -std=c++17 -O3 -march=native check_tenth_ranks.cpp -o /tmp/ranks11
g++ -std=c++17 -O3 -march=native check_minimizer.cpp -o /tmp/rows11
g++ -std=c++17 -O3 -march=native -fopenmp check_two_centers.cpp -o /tmp/centers11
/tmp/ranks11 --eleventh
python3 -B check_eleventh_alias.py
/tmp/rows11 --eleventh
OMP_NUM_THREADS=1 /tmp/centers11 --eleventh
python3 -B check_eleventh.py
g++ -std=c++17 -O3 -march=native -fopenmp check_eleventh_classes.cpp -o /tmp/ord11
OMP_NUM_THREADS=1 /tmp/ord11
OMP_NUM_THREADS=1 /tmp/ord11 --third
for name in extra_sample double_sample exact_sample extra double_shift exact
do
    g++ -std=c++17 -O3 -march=native -fopenmp -DSELECTOR_ELEVENTH \
        "check_$name.cpp" -o "/tmp/run11_$name"
    OMP_NUM_THREADS=3 "/tmp/run11_$name"
done
```

The full 96-ray run used the literal constants in the new mode.
The source matches after substituting those constants in the
shared implementation. All three expanded tests were also run
with the shared cap and with the previous defaults.

The [previous reproduction commands](tenth_slope.md#reproduction-and-handoff)
include the two refined comparisons and the earlier residue
tests used here. Run the full-size programs separately.
The largest table, for the exact sequences, holds about
10.3 GiB of matrix entries before temporary storage.

Twelfth place remains open. The earlier lower bound
R(63)>720/29 is below several of these upper bounds. A
sharper lower comparison at 63 or tighter global upper tests
are needed to establish the next rank.
