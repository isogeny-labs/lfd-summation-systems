# The twelfth distinct minimum at h=2

**Theorem.** On the real octave, the twelfth distinct minimizing
slope is **63/32**. For every real 1<a<2 outside
{3/2,5/4,11/8,21/16,15/8,17/16,43/32,7/4,9/8,65/64,63/32},

    d(a) > d(63/32) + log₂(247501/247500).

The [eleventh proof](eleventh_slope.md) orders the preceding
values with the endpoints sharing one minimum. The global
argument uses a [lower comparison at 63](#an-improved-lower-comparison-at-63),
an [optimal rescaling](#optimal-rescaling-by-the-departing-pattern)
for the rounding factors and a [uniform upper comparison](#uniform-upper-comparison).
The finite rankings provide separate examples.

**Finite shortlist theorem.** Pool all the pairs in the first 19 distinct scores
of either finite model at depths 12 and 16, allowing coprime
positive odd p,q≤1023 and keeping every tie. Among the 152
pairs in this union, **63/32 is twelfth at infinite depth**.
Every remaining pair outside the first twelve satisfies

    d(p/q) > d(63/32) + log₂((720/29)/24.826004).

Both models give a different finite prediction for twelfth
place. All 40 pairs tied at that position across the two
predictions have strictly larger exponents than 63/32.

## Exhaustive finite comparisons

As in the [eleventh comparison](eleventh_slope.md#exhaustive-finite-examples)
take r=p/q modulo 65536 up to sign. There are 212,447 reduced
pairs and 16,135 represented classes. In each model the score
distinguishes these classes. There are 662,274 unordered pairs
of different entries tied at equal residues and 704,826 at
opposite residues. The largest group has size 31.

The [direct verifier](check_tenth_ranks.cpp) lifts each inverse
modulo successive powers of two. The products of a numerator
or denominator with a depth index or inverse are below 2²⁶.
The earlier mass bounds apply unchanged. Since the correlation
is even, each representative gives the mass of its entire
group at both depths. The verifier sorts all pairs by exact
ratios and checks every pair of tied entries by cross multiplication
modulo 65536. The [independent verifier](check_twelfth.py)
uses the earlier integer-packed correlations, rational arithmetic
and modular inverses to check the rankings.

The first seven groups in each model are represented by
1, 3, 5, 11, 21, 15, 17. The following table gives the next
thirteen residues up to sign.

| Ranks | Entry | Column |
|---|---|---|
| 8–11 | 255, 32513, 43, 257 | 43, 32725, 7, 65 |
| 12 | 32725 (24 pairs) | 32703 (16 pairs) |
| 13–16 | 7, 32511, 63, 65 | 9, 63, 32705, 257 |
| 17–20 | 32705, 32703, 85, 1023 | 32511, 255, 32513, 85 |

## Comparison on the union

Normalize by powers of two into the octave. The [eleventh
theorem](eleventh_slope.md) orders the first eleven and
the [tenth comparison](tenth_slope.md) gives R(63)>720/29.
The union through position 19 contains these twelve centers.
Their groups are singletons except at 65, which contains
17 pairs. For each of the 16 others choose the sign with
r≡65 modulo 65536. The signed rational is different from
65 by coprimality and positivity of the original pair.
Thus the delayed bound at 65 applies.

Use the [residue bounds](eleventh_slope.md#a-uniform-comparison-away-from-1-modulo-2048)
for all other groups.

* The classes 32725, 32705 and 32703 are 32768 minus
  43, 63 and 65. After choosing sign, each differs from
  its center at exactly bit 15. The corresponding upper
  bounds are 24.818271, 24.820352 and 24.823504.
* The classes 255, 257, 32511 and 32513 reduce to ±255 or
  ±257 modulo 1024. The larger bound is 24.826004.
* The entire class at 85 has rate at most 24.825389.

These exhaust the union. The largest upper bound is strictly
below 720/29, proving the stated gap. The additional group
at 1023 in the entry model's twentieth position is outside
this argument. Its earlier upper bound 24.828053 exceeds
720/29.

## An improved lower comparison at 63

**Theorem.** R(63)>15170/611. In particular

    R(85) < 422/17 < 720/29 < 15170/611 < R(63).

Use the [same refined grid](tenth_slope.md#separating-63-and-65)
as for the upper comparison at 63. Begin with 60 iterations
on 1,066 rays, prolong to 2,032 rays, and run 28 ordinary
iterations at scale 10⁸. Multiply the candidate by 50. For
the next 24 iterations at scale S=5·10⁹, use a single
[fixed matrix correction](tenth_slope.md#matrix-corrections-at-9)
computed from this rescaled table. This step only generates
the candidate. No local correction sweeps are needed.

The [integer checker](check_close.cpp) verifies the 66,096,896
candidate forms and tests 611 C−15170 P positive definite
at all 32 targets and all unordered pairs of 4,796 refined
directions. Here P is the unnormalized interpolated parent
and C the exact child sum as in the earlier proof. All
368,102,592 comparisons passed. On the same table all 368,102,592
comparisons with 623 C−15468 P also passed. Thus in fact

    R(63) > 15468/623 > 15170/611.

The [previous arithmetic bounds](tenth_slope.md#matrix-corrections-at-9)
hold with m=768. The largest scaled comparison entry before
the range check is bounded by (4·15468+256·623)m²S < 2⁷⁰.
Signed 128-bit differences are checked to fit signed 64
bits before the determinant test.

The additional group at 1023 has 16 pairs. The upper bound
24.828053 applies to every one. Thus the first twenty groups
of both models together contain 168 pairs, and 63/32 is
twelfth in the union.

## Optimal rescaling by the departing pattern

Set λ=15170/611. Consider the [three linked comparisons](eleventh_slope.md#both-linked-classes-at-the-smaller-cap),
changing the [right multiplier](selector_cap.hpp) to

    2583 floor(s floor(b)),       s = 104λ/2583 = 2960/2961.

Here b is the unrounded departing weight W[p] for the departing
pattern p=P_D. In the two-shift test b can also be 199W[p]/200.
All entering weights are still rounded upward. In particular
the integer rule on the right is at most 2583·10⁷ and the
[earlier arithmetic bounds](eighth_slope.md#exact-arithmetic)
apply. Before division, the numerator 15170·104·floor(b)
is below 2⁴⁴.

**Lemma.** Whenever the linked integer comparisons pass at λ,
their rate bound improves to λβ, where

    β³ = 2501624458853493099957859707 / 2501624622166886114430036800,
    1 − 21761/10¹² < β < 1 − 21760/10¹² = 781249983/781250000.

This β is optimal for the pattern inequalities below.

### The loss at one step can be zero

Relative to the multiplier 104λb the checked multiplier has
ratio floor(s floor(b))/(s b). For each of the three tables
let F[p] be the maximum of this ratio over its permitted
departures at p, allowing both choices in the two-shift test.
All ratios are positive and at most one. In the exact-sequence
table W[221]=9720963 is a multiple of 2961. Thus F[221]=1,
and a uniform strict loss cannot be read off one step at a time.

If the pattern has length L, the next pattern q satisfies

    q = (2p+δ) mod 2^L,    δ in {0,1}.

Indeed the register shifts right and the newest change is
stored at the low end. At the shortest delay c=D+1, including
c=11 for the exact sequences, the top change uses the inserted
bit. Both possible values are allowed. Complementation leaves
the changes invariant. Thus 221 can only be followed by 186
or 187 in the exact table, and neither has zero loss.

### Rational certificate and sharpness

For each table seek positive A[p] satisfying, for both successors,

    F[p]³ A[q] ≤ β³ A[p].

The [checker](check_twelfth_gap.py) starts all entries at one.
At each step replace each A[p] simultaneously by the larger
of its current value and F[p]³ max_q A[q]/β³. The first
unchanged updates are 6, 9 and 18 for the additional bit,
two-shift and exact tables respectively. The proof only uses
the final checks of all 128 + 128 + 512 directed inequalities
over rational numbers.

Multiply the weight product V in the [column induction](eighth_slope.md#a-quadratic-form-on-the-entire-third-slot)
by A[p]^(1/3), retaining the second weight product when present.
The original weighted inequality has upper factor at most
λF[p]. For every child, A[q]^(1/3) is at most βA[p]^(1/3)/F[p].
Each summand is positive semidefinite, so this common bound
can be used even when q depends on the branch. The new factor
is at most λβ. The finite positive table changes only the
initial constant for a fixed delay. This proves the lemma's
rate claim for arbitrarily long finite delays.

In the two-shift table the cycle 45 → 27 → 54 → 45 gives
F[45]F[27]F[54]=β³. Multiplying the three edge inequalities
cancels every A value. Hence no smaller common factor works
for this system of inequalities. The cycle concerns the
relaxed pattern graph. It supplies no lower bound on the
rate of an actual slope.

## Uniform upper comparison

Use the [partition modulo 2048](eleventh_slope.md#a-uniform-comparison-away-from-1-modulo-2048).
Its 726 ordinary and 296 delayed residues retain their
bounds for every lift away from the ranked centers. The
largest of the bounds is 24.828053. At the exact center
1/3 use R(1/3)<720/29. The [eleventh theorem](eleventh_slope.md)
orders the preceding values. For irrational slopes use
[d=1 and G/2<24.8](reverse.md#reduction-to-four-upper-bounds).

In the two remaining classes choose the sign with r≡1
modulo 2048. If r=1 the slope is an endpoint. Otherwise
r=1+2^c w with finite c≥11 and odd w. Use the following
tests at λ with the same weights, cutoffs and integer
stencils as in the [eleventh proof](eleventh_slope.md#both-linked-classes-at-the-smaller-cap).
The candidate generator uses the same stopping threshold
24.82817, which exceeds λ. Only the independent integer
pass at λ determines acceptance.

| Range of w | Rays | Coarse + fine sweeps | Matrices | Integer comparisons |
|---|---:|---:|---:|---:|
| [3,5 mod 8](tenth_slope.md#an-additional-bit-separates-two-infinite-families) | 64 | 64 + 16 | 170,393,600 | 681,574,400 |
| [±1 mod 8 except ±1](tenth_slope.md#two-arbitrary-finite-delays) | 64 | 64 + 8 | 255,590,400 | 2,044,723,200 |
| [Exactly ±1](tenth_slope.md#uniform-comparison-on-both-exact-sequences) | 96 | 72 + 32 | 915,406,848 | 1,830,813,696 |

All positivity tests and upper inequalities in the table
passed. In the third row the same table covers both signs
at every c≥11, including overlapping bit windows. The
independent eight-ray tests for the first two cases matched
11,796,480 and 35,389,440 expanded comparisons,
including 59,623 and 179,506 positive cases respectively.
The exact-sequence sample also matched all 14,155,776
decisions with 71,791 positive cases.

The cases exhaust the odd multipliers. For every slope
outside the first twelve the rate is therefore below λ·781249983/781250000. The
improved lower comparison gives the claimed exponent gap,
since

    (15468/623)/(λ·781249983/781250000)
      = 246118437500000/246117442561151 > 247501/247500.

Using λ alone in the denominator would not give this last
inequality.

## Reproduction and handoff

```sh
g++ -std=c++17 -O3 -march=native check_tenth_ranks.cpp -o /tmp/ranks12
/tmp/ranks12 --twelfth
python3 -B check_twelfth.py
python3 -B check_twelfth_gap.py
g++ -std=c++17 -O3 -march=native -ffp-contract=off -fopenmp check_close.cpp -o /tmp/close12
OMP_NUM_THREADS=4 /tmp/close12 --twelfth
for name in extra_sample double_sample exact_sample extra double_shift exact
do
    g++ -std=c++17 -O3 -march=native -fopenmp -DSELECTOR_TWELFTH \
        "check_$name.cpp" -o "/tmp/run12_$name"
    OMP_NUM_THREADS=4 "/tmp/run12_$name"
done
```

Run the full checks sequentially. The 96-ray table by itself
uses about 10.3 GiB for matrix entries. The [earlier commands](eleventh_slope.md#reproduction-and-handoff)
reproduce the retained bounds.

The next open comparison concerns thirteenth place. The
current argument separates 85/64 from 63/32. It does not
order 85/64 relative to all later slopes or establish that
the remaining infimum is attained.
