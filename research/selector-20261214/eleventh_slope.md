# Comparing candidates for the eleventh distinct minimum at h=2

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
```

The [previous reproduction commands](tenth_slope.md#reproduction-and-handoff)
include the two refined comparisons used here. The remaining
global question is whether all other slopes can be bounded at
or below λ, or whether a competing slope exists. The earlier
uniform rate cap 496611/20000 exceeds λ.
