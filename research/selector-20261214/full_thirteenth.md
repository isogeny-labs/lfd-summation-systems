# The thirteenth distinct minimum at h=2

**Theorem.** On the real octave [1,2], exactly one slope,
**31/16**, attains the thirteenth distinct minimum of the exponent.
For every real 1<a<2 outside

    {3/2, 5/4, 11/8, 21/16, 15/8, 17/16, 43/32, 7/4, 9/8, 65/64, 63/32, 31/16},

we have

    d(a) > d(31/16) + log₂(4597200/4597127).

The endpoints share one value. The [twelfth theorem](twelfth_slope.md)
orders the first twelve. In the notation R=G·2^(−d), the
[lower certificate](effective_delays.md#a-stronger-lower-comparison)
at 31 gives R(31)>11493/463. We prove R≤9929/400 everywhere
outside the first thirteen. Dividing these bounds gives the stated gap.
In particular the conjecture that 85/64 is thirteenth fails.
The [four-way comparison](thirteenth_slope.md#ordering-127-and-129)
orders 31/16, 85/64, 127/64, 129/128 by increasing exponent.
It does not establish that the last three ranks are consecutive.

## Exhaustion of the octave

For irrational slopes use [d=1, G/2<24.8](reverse.md#reduction-to-four-upper-bounds).
For rational slopes remove powers of two and take the ratio r
of the reduced positive odd parts. Use the sign symmetry in
the rate and the [residue partition](thirteenth_slope.md#residue-partition).

* The 1,536 ordinary residues modulo 4096 and the noncentral
  members of the 508 delayed residues have R≤24.8212.
* At the delayed centers remove the ranked odd parts
  3, 5, 7, 9, 11, 15, 17, 21, 31, 43, 63 and 65.
  For 13 and 2^c±1 with 7≤c≤10 use the direct cap 24.8212.
  For 1/3 use 695/28. For [33 and 85](thirteenth_slope.md#exact-comparisons-at-31-and-33)
  use 12411/500 and 9929/400 respectively. The only positive
  reduced ratio equal to the center 31 up to sign is 31 itself,
  giving exactly 31/16 in [1,2].
* In the other four residues choose the sign with r≡1 modulo
  2048. Equality gives the endpoints. Otherwise there is a unique
  finite c≥11 with r=1+2^c w and w odd. For w=±1 the
  [direct comparisons](thirteenth_slope.md#the-first-endpoint-deviations)
  through c=14, [c=15 to 17](folded_delay.md#exact-centers),
  [c=18,19](signed_parent.md#direct-checks) and the
  [signed comparison](signed_difference.md) for c≥20 give the
  required bound. The two tests below handle every other w.

This argument uses neither a height cutoff nor an exchange of
limits. In particular, an arbitrarily late first difference
from a center is included whenever the difference is nonzero.
The finite model ranks of 31/16 are only 28 and 32 in the
[2047 box](thirteenth_slope.md#exhaustive-finite-examples).

## One more high bit

For w≡3 or 5 modulo 8, use the [additional bit test](tenth_slope.md#an-additional-bit-separates-two-infinite-families)
with D=9, L=6 and the same 64 weights. The key distinction
is w₁ xor w₂=1. At a branch k, put e=y₀ xor w₁, z=y₁ xor w₁
and choose λ=y₂ xor w₁ before the branch sum. The carry
from the second bit in y+wk gives

    e′ = z xor (e k),    z′ = λ xor (k (1 xor (e z))).

This uses only the stated bits of w. Check both choices of
λ and both choices of the low prediction b=t₉. The
[verifier](check_extra.cpp) uses the same reflected child
indices and unordered ray pairs as before, with a finer grid
and smaller cap. It covers every finite c≥10.

## A second finite delay

For w≡1,7 modulo 8 with w≠±1, set η=w₁ and normalize W=(−1)^η w
without truncation. Then m=v₂(W−1)≥3 is finite. Use the
[two shifts](tenth_slope.md#two-arbitrary-finite-delays) unchanged
at D=9, L=6, with 64 weights and second discount 995/1000.
This applies for every finite c≥10. Test all eight common
predictions, rounding the discounted departing weight down
and arriving weights up. The proof uses the oddness of
(W−1)/2^m. This explains the separate treatment of exact
signs above. The induction constant can depend on c and m.
The exponential rate bound is independent of both.

## Integer tests

Use the [matrix upper inequality](tenth_slope.md#exact-upper-inequalities)
with departing weight B after any discounts and right multiplier

    2583 floor(B·N·104/(D₀·2583)).

Here N/D₀ is the cap in the table. All arriving weights
are at most 10⁷. The floor tightens the inequality since the
parent is positive definite. The numerator inside the floor
is at most 10,326,160,000,000 < 2⁴⁴ and N·104<D₀·2583. Thus the [signed integer
bounds](eighth_slope.md#exact-arithmetic) apply. In particular
the absolute difference entries are below 2⁶³, with products
for determinants in signed 128 bits. The [convexity induction](eighth_slope.md#a-quadratic-form-on-the-entire-third-slot)
then proves each rate cap. Only the rounded integer checks
are used in this implication.

| Test | Cap | Rays | Sweeps | Positive matrices | Strict comparisons |
|---|---:|---:|---:|---:|---:|
| 3,5 mod 8 | 9929/400 | 96 | 64 coarse + 36 fine | 381,419,520 | 1,525,678,080 |
| Second delay | 9929/400 | 64 | 64 coarse + 12 fine | 255,590,400 | 2,044,723,200 |

In both tests the coarse grid has 16 rays and the
sampled stopping threshold on the fine grid is 24.82225.
The final verification covers every entry. The two tests passed a total of
3,570,401,280 strict integer inequalities.

The separate eight-ray expansions compare the packed tests
with direct substitutions at actual targets. The additional
bit test matched 11,796,480 decisions, with 59,479 positive
cases. The second delay matched 35,389,440
decisions, with 179,005 positive cases. Both outcomes are
intentional on these independent sample tables. The state
tests check 1,310,720 packed and 690,816 raw transitions
for the additional bit, and 1,966,080 packed, 15,872 second-register and 346,752
first-register transitions for the second delay.

## Reproduction

Run the [previous comparisons](thirteenth_slope.md#reproduction-and-handoff),
including the [stronger lower test](effective_delays.md#reproduction)
at 31 and the direct and signed tests linked above. The new
checks are as follows. Run the large tests sequentially.

```sh
python3 -B check_full_thirteenth.py
python3 -B check_extra_states.py
python3 -B check_double_states.py
for name in extra extra_sample double_shift double_sample; do
    g++ -std=c++17 -O3 -march=native -fopenmp -DSELECTOR_THIRTEENTH check_$name.cpp -o /tmp/$name
    OMP_NUM_THREADS=2 /tmp/$name
done
```
