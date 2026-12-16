# Where the twenty-second minimum can occur

At h=2 write R=G·2^(−d). Remove the [first 21 winners](full_twenty_first.md).
Then **every** slope of rate at least R(511) has a reduced
odd ratio r of one of the following forms, up to sign.

1. The single center 511.
2. An exact center 2^c±1 with 12≤c<2210541.
3. A nonexact r=1+2^c w with c≥16 finite, w odd and w≠±1.

For rank 22 itself the [delay-12 comparison](delay12.md)
removes 511 and 4095. The [height restrictions](tail22.md) reduce the
second line to c<892860 and the third line to c<2761397400.
The last exclusion is relative to the unknown remaining supremum B.
It does not assert a comparison with R(511) for arbitrary w.

**Finite consequence.** Restrict rational slopes to reduced
odd pairs of height at most N (the maximum of the two odd parts), retaining all real irrationals.
For every 1025≤N≤4094 the unique twenty-second minimum is
at **511/256**, with gap to every larger exponent greater than

    log₂(248152219/248152070) > log₂(1+5·10⁻⁷).

These are infinite-depth exponents. The largest such box
contains 3,397,225 reduced positive odd pairs. On all
435,156,651 reduced positive odd pairs of sum below 65536
only 511 and the eight exact centers at delays 12 through
15 can reach R(511) after the first 21. The [comparison at
4097](delay12.md) leaves seven rank-22 candidates on this
region and proves uniqueness at heights 4097 through 8190.

Indeed the first 21 have odd parts of height at most 1025.
In the third case write r=±x/y with x,y positive and odd.
Then x≡±y mod 65536, so x+y≥65536 unless x=y.
Equality of x and y would give the excluded endpoints.
The smallest new exact center has height 4095. The
[finite checker](check_classes22.py) verifies the counts
by removing odd common factors. For the boxes it also
uses direct gcd enumeration.

## Exhaustion

Put U=24.815207. The [lower bound](isolation22.md#a-witness-after-rank-21)
gives R(511)>24.8152219. The following tests give R≤U
off the listed families, with the exact tail treated separately.
The [partition](check_thirteenth_partition.py) assigns each
odd residue modulo 4096 to exactly one class.

* The 1536 ordinary residues are covered by the
  [previous comparisons](restricted18.md#exhaustion) with
  the three replacements below. These replace 136 residues.
* The 508 delayed residues at finite deviation use the
  [rank-19 tests](restricted19.md) including the splits at
  5, 17 and 63. Keep the 128-ray bounds at 5 and 11 and
  the 96-ray bound at 63. At 129 use the
  [64-ray improvement](isolation22.md#the-first-21-values).
  At 3 use the four-change comparison below.
* The exact centers of the delayed classes outside the first
  21 are 13, 1/3, 511 and 513. At 13 use
  [R(13)<4963/200](sixteenth_slope.md). The same cap holds
  at 1/3 by the new row test. The
  [upper test](isolation22.md#other-direct-comparisons)
  gives R(513)<24.8149736.
* In the remaining four residues choose the sign so that
  r≡1 mod 2048. At 11≤c≤15 use the [finite deviation tests](fourteenth_slope.md#ordinary-residues-and-the-first-endpoint-deviations)
  with maximum 24.815199. For the two exact centers at
  c=11 use the [direct tests](isolation22.md#other-direct-comparisons)
  below 24.81512. The [trace cutoff](trace22.md#uniform-exclusions)
  excludes exact centers at c≥2210541 relative to 511.
* Real irrationals have rate below 24.8 by the
  [irrational bound](reverse.md#reduction-to-four-upper-bounds).

This also proves the stated gap in the finite boxes, which
contain none of the exact tail or the nonexact high family.

## Ordinary comparisons and 1/3

Use the [ordinary test](eighth_slope.md#ordinary-residues)
with 96 rays and 44 sweeps. The [integer verifier](check_sixteenth_delay.cpp)
covers 566,231,040 entries. Entry arithmetic is unchanged.
The larger table has 512·96³ entries, below 2³¹.
The [expanded check](check_delay18_sample.cpp) reconstructs
384 stencil entries and checks 5,120 branches and 327,680
maxima on eight rays.

| Modulus | Representative | Entries | Upper bound in millionths |
|---:|---:|---:|---:|
| 128 | 41 | 56623104 | 24812520 |
| 128 | 45 | 56623104 | 24802220 |
| 1024 | 171 | 452984832 | 24811772 |

For 1/3 use the [same 48-step candidate](restricted18.md#new-integer-tests)
at radius 12 and scale 6·10¹⁰. Test 4963P−200C on
all 124,416 comparisons. Its entries are at most
(4963+200·72)·72²·6·10¹⁰ < 2⁶³ in magnitude.
The determinant terms use signed 128-bit arithmetic.

## Four changes at 3

For r=3+2^c w at any finite c≥10 take the
[same weights and target rule](thirteenth_slope.md#residue-partition)
with D=9 and four changes. Fold by complement and exchange
as in the [one-change comparison](folded_delay.md#finite-deviations-at-the-two-lifts).
Here are the details for the longer change history.

Write the target s+t+2^c y with 0≤s≤4 and 0≤t<2^c.
Let L(t,j) be the integer formed by reading the four changes
t_l xor t_(l−1) for l=j−3,…,j, most significant first.
The stored coordinates and two predictions are

    a=floor(t/32) mod 16,   u=s+(t mod 32),   h=L(t,c−1) mod 8,
    b=t_9,                  g=t_(c−1) xor y_0.

Given i,k take j=(u+i+k) mod 2. The child coordinates are

    a′=floor(a/2)+8b,   u′=(u−i+j+3k)/2+16(a mod 2),
    h′=(2h+(g xor k)) mod 8.

The incoming weight index is 2h+(g xor k). The departing
index is L(t,9), determined by a+16b. This is the
[delayed rule](fourth_slope.md#a-common-delayed-test)
with the change product taken over positions 9 through c−1.
Allowing both predictions before summing covers overlapping
windows as well.

Complementing to (4−s,2^c−1−t,w−1−y) flips all three
digits. It takes (a,u,b,g) to (15−a,35−u,1−b,1−g).
Indeed w−1−y and y have the same low bit, while the top
bit of t flips. Since k flips too, g xor k is unchanged.
This preserves h and both weight indices. Reflect all three rays when
folding a child with b=1. In coordinates X,JY,Z exchange
the first two slots with (i,j) replaced by (1−j,1−i).
The coordinates and weights are unchanged. Store only
a<8 and unordered pairs of linear rays. The symmetries
hold before the interpolation ceilings. In the retained
order interpolate the squared slot, second linear slot,
then first linear slot.

The [folded test](check_three22.cpp) uses 96 rays per
slot and 46 trial iterations. For each b precompute sums
over i indexed by k and by the arriving change, sharing
the result between h and h+4. For g=0 use changes 0,1 at
k=0,1 and for g=1 reverse them. Apply the corresponding
weights, divide by the departing weight and round upward.
Take the maximum over b,g. At scale 10⁷ each branch is
at most 81·10⁷. The numerator with ceiling adjustment is
below 2⁵⁵. The least denominator is 9,779,693, so all
outputs fit unsigned 32 bits. All blends and final
millionth ratios fit unsigned 64 bits.

The integer maximum over 8·36·8·4656·96=1,029,832,704
entries gives R≤24812457/10⁶. The [independent sample](check_three22_direct.cpp)
uses c=15 and w=5 to realize every state and prediction
on eight rays. It expands 73,728 raw branches, compares
2,359,296 maxima with the rectangular update and matches
all 663,552 stored maxima and their complements.

## Reproduction

Run the linked earlier tests and then

```sh
set -e
d=$(mktemp -d)
g++ -O2 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=undefined check_minimizer.cpp -o "$d/row"
"$d/row" --rank22
g++ -O2 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=undefined check_delay18_sample.cpp -o "$d/sample"
"$d/sample" --rank22
g++ -O3 -std=c++17 -march=native -fopenmp -ffp-contract=off check_sixteenth_delay.cpp -o "$d/ordinary"
OMP_NUM_THREADS=4 "$d/ordinary" --rank22
g++ -O3 -std=c++17 -march=native -mprefer-vector-width=512 -fopenmp -ffp-contract=off check_three22.cpp -o "$d/fold"
OMP_NUM_THREADS=1 "$d/fold" --sample > "$d/sample.bin"
g++ -O2 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=undefined check_three22_direct.cpp -o "$d/direct"
"$d/direct" "$d/sample.bin"
OMP_NUM_THREADS=2 "$d/fold"
python3 -B check_classes22.py
```
