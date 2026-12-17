# The thirteenth distinct minimum at h=2

**[Full-octave theorem](full_thirteenth.md).** The unique
thirteenth minimizer is **31/16**. Every real slope a in [1,2]
outside the first thirteen satisfies

    d(a) > d(31/16) + log₂(4597200/4597127).

The final proof combines the residue partition and center
comparisons below with two linked tests and the signed
endpoint bound. The earlier restricted results and limits
of other methods are retained here.

**85/64 cannot be the thirteenth distinct minimum.** In fact

    49643/2000 < R(85) < 9929/400 < 3500/141 < R(31) < 31029/1250.

Here r denotes the ratio of reduced odd parts, normalized by
powers of two into the real octave when writing the slope.
Since R=G·2^(−d), larger R means smaller exponent.
The [twelfth theorem](twelfth_slope.md) places 31/16 and
85/64 outside the first twelve. Thus 31/16 is a genuine
counterexample.

**Full-octave existence theorem.** The [thirteenth value is
attained](attainment.md) by finitely many rational slopes and
has a uniform positive gap to the next larger exponents.
The proof gives converging upper and lower bounds for its
rate. The [height theorem](height_bound.md) gives an explicit
finite search bound and a gap above that height. The bound
is too large for direct enumeration. The final proof avoids this enumeration.

**Finite set theorem.** On the 850,105 reduced positive odd
pairs p,q≤2047 the thirteenth distinct minimum of the
infinite-depth exponent is **31/16**, attained only by
(31,1) after normalization. Both finite rankings miss it.

**Restricted octave theorem.** Exclude only late deviations from the endpoints.
More precisely, exclude those r for which, after choosing
sign, the following holds with w odd (both numerator and
denominator odd in lowest terms).

    r = 1 + 2^c w,    c ≥ 14,    except w=±1 at c=14.

Keep both endpoints, all exact centers of the residue
partition and all irrationals. On this set the thirteenth distinct minimum
is **31/16**. For every remaining slope a outside the first
thirteen,

    d(a) > d(31/16) + log₂(1400000/1399989).

**Two more complete delays.** The [folded comparisons](folded_delay.md)
add back every w at c=14,15 and both exact signs at c=16,17.
The [next four checks](signed_parent.md#direct-checks) add
both signs at c=18,19 with the same gap. In particular the infinite-depth ranking
now holds on all **435,156,651** reduced positive odd pairs
with p+q<65536, including the **217,585,349** pairs through
32767. The finite model census remains through 2047.

**Exact sequences settled.** The [signed difference proof](signed_difference.md)
adds both signs w=±1 at **every** c≥20 with the original
gap. More generally, agreement of w with either sign for
16,300,000 bits suffices at every c≥16 with a uniform gap
greater than log₂(1+10⁻⁸).

**Uniform extension.** Add back every c≥230,000,000. The [effective delay bound](effective_delays.md)
proves the same ranking with a uniform exponent gap greater
than log₂(1+10⁻⁸). Already from c≥1,900,000 only exact rational
w=a/b with max(|a|,b)<2^5499 could remain, and from c≥5504
a lattice test covers additional multipliers. The new comparison
also improves the lower estimate to R(31)>11493/463.

**Earlier extension to both exact tails.** Add back all 2^c±1 with
c≥9500. The [refined third trace](fine_trace.md) proves

    Λ ≤ t₃^(1/3) < 24.81725,    (1+10⁻⁸) R(2^c±1) < 3500/141.

On this larger set the same ranking holds, with uniform exponent
gap greater than log₂(1+10⁻⁸). The same gap holds on adding
the [nine neighborhoods](agreement.md) and the
[conditional entropy classes](history.md) with unrestricted
higher digits. For example, for c≥82000 it suffices that
w≡±1 modulo 2^(2c). That argument alone leaves 15≤c≤9499 for the two exact
sequences, and odd multipliers outside the covered classes.
There is an [infinite-depth obstruction](exact_obstruction.md)
for the earlier proof technique with its eight-change weights.
Its restricted growth exceeds 31029/1250, above even R(31).
No claim of nonattainment follows from this obstruction.

**Endpoint limit theorem.** Both exact sequences have the
[same limiting rate](endpoint_limits.md), given by an infimum
of finite matrix norms with converging two-sided bounds.
More generally the two signs have a common limit for each
fixed odd rational w. A [block test](endpoint_rows.md)
also applies to varying w. The [real dilation bound](real_rows.md)
handles converging real multipliers even with unbounded
denominators. The [twisted Gram bound](twisted_rows.md)
also covers 2-adically converging multipliers of subexponential
height. For these sequences the [Fourier reduction](shifted_cycles.md)
gives a sharper upper bound with a uniform trace approximation.
The [second moment theorem](collision.md) proves a limiting
cap strictly below 24.70 whenever the odd multipliers tend
to an irrational 2-adic unit. It has **no height restriction**.
Only rational 2-adic limits can occur along a sequence
challenging the cutoff. The [second trace lower certificate](trace_obstruction.md)
proves that the second moment alone fails for ±1.
But the [upper certificate](parallel_trace.md) proves
√t₂<24.82916. Using both traces, the [two-step bound](history.md)
gives limsup R(1+2^c w)<24.8221 when c tends to infinity
and v₂(w−σ)−c tends to infinity for one sign σ.
The [three-window bound](three_windows.md) covers **all**
relative speeds of approach to a rational unit when the
multiplier differs from its limit. It reduces arbitrarily late
deviations to eleven fixed-multiplier comparisons.
The [twisted trace certificates](twisted_trace.md) settle
all eleven. This gives a uniform strict gap for **all sufficiently
late deviations**, with no height restriction. The [final proof](full_thirteenth.md) covers intermediate
delays as well.

## Exact comparisons at 31 and 33

Use the [refined comparison](tenth_slope.md#matrix-corrections-at-9)
at scale S=5·10⁹ with a uniform square of radius m.
For the upper bounds use 52 ordinary iterations.
At 31 run a further 24 steps with a frozen matrix correction
and six two-step blocks with a new correction each time.
The [integer verifier](check_close.cpp) tests positivity
of all base forms and the following strict matrix differences
at every folded target and unordered refined pair. P is
the interpolated parent and C the exact child sum.

| Center | m | Rays | Refined | Positive difference | Checks |
|---:|---:|---:|---:|---|---:|
| 31 | 192 | 768 | 1,900 | 31029 P − 1250 C | 28,895,200 |
| 31 | 192 | 768 | 1,900 | 141 C − 3500 P | 28,895,200 |
| 33 | 128 | 512 | 1,274 | 12411 P − 500 C | 13,806,975 |

For these checks the entry bound before checked narrowing is
(4·31029+256·1250)m²S < 2⁶⁷. Differences and determinant
products are computed in signed 128 bits. The [independent
test](check_counterexample.py) reconstructs the grid, checks
14,268 raw projections and 608 direct carry examples through
depth four, and compares folded and expanded sums on a small
grid for 31, 33 and 85.

## Two-sided comparison at 85

The [integer comparison](check_close.cpp) proves

    49643/2000 < R(85) < 9929/400.

Take the uniform square of radius m=160 with 640 rays.
The two inverse images give 1,582 refined directions in all.
Use scale S=5·10⁹. Apply 52 ordinary iterations, then 24 with
a single [matrix correction](tenth_slope.md#matrix-corrections-at-9)
computed at the start of that block. Run six further blocks
of two iterations, rebuilding the correction before each block.

After the ordinary steps verify 9929 P−400 C. After the
correction blocks verify 2000 C−49643 P positive definite for the unnormalized image
C and interpolated parent P at all 43 folded targets and
all unordered refined direction pairs. All 53,842,579 integer
comparisons passed on each side. As before the entry bound before the
signed 64-bit range check is at most

    (4·49643+256·2000)m²S < 2⁶⁷.

Differences and determinant products use signed 128 bits.
The previous bounds for the pilot apply since m≤768.
The extra blocks matter for this construction. Before those
blocks a local correction trial at the same threshold began
with 787 failed comparisons and still had 291 entering its
sixth sweep. This supplies no upper bound on R(85).

## Ordering 127 and 129

The two exact centers at delay seven satisfy

    R(129) < 124083/5000 < R(127) < 248212/10000 < R(85).

In increasing exponent order this gives 31/16, 85/64, 127/64,
129/128 among these four. The upper bound at 127 follows
in the next section.

For the middle comparison use the same m=160, S=5·10⁹ and
1,582 refined directions as at 85. Run 60 ordinary iterations.
At 129 test 124083 P−5000 C. At 127 apply the 24 corrected
steps and six two-step correction blocks as at 85, then test
5000 C−124083 P. There are 65 and 64 folded targets respectively.
The verifier passed all 81,389,945 and 80,137,792 strict tests.
The bound before checked narrowing is

    (4·124083+256·5000)m²S < 2⁶⁸.

The [independent checker](check_counterexample.py) adds 9,492 raw
edge projections, 1,032 direct carry checks and 50,568 expanded
comparisons on a small mesh for these centers. As in the
[eleventh comparison](eleventh_slope.md#an-explicit-gap-at-the-close-comparison),
each positive difference has integer determinant at least one
and trace below 2⁶⁴. Since 124083·8m²S·2⁶⁴ < 2¹³², the comparison
survives a relative shift of 2^(−132) on both sides. In particular
R(127)/R(129) > 1+2^(−131).

## Centers and delayed competitors

For the ten odd parts 2^c±1 with 7≤c≤11 use the [direct integer comparison](tenth_slope.md#exact-centers-through-delay-16)
at 96 rays, 52 iterations and upper cap 248212/10000. The
[verifier](check_two_centers.cpp) checked all 3,973·4,656 =
18,498,288 inequalities. The earlier bound for each entry
decreases since only the numerator changes from 248301 to
248212. The independent checker verifies all 31,784 full
target branches.

For the four column ranks below take r=p/q modulo 65536,
up to sign. Each representative admits a sign with
r≡5+2¹³ modulo 2¹⁴. In particular this is a finite deviation
from 5 at exactly bit 13. The [delayed test at 5](eleventh_slope.md#a-uniform-comparison-away-from-1-modulo-2048)
gives R≤24.820324 for every such pair.

| Distinct column rank | Representative | Pairs |
|---:|---:|---:|
| 13 | 8197 | 103 |
| 14 | 24571 | 102 |
| 15 | 8187 | 102 |
| 16 | 24581 | 103 |

The larger of these caps is 24.8212. Dividing the strict
lower bound at 85 by this cap gives a gap of more than log₂(248215/248212) relative to 85.

## Exhaustive finite examples

Use both [finite models](twelfth_slope.md#exhaustive-finite-comparisons)
at depths 12 and 16 on all 850,105 coprime positive odd pairs
p,q≤2047. The [C++ checker](check_tenth_ranks.cpp) uses one
mass per class up to sign and checks each pair of tied entries
by cross multiplication. Index products are below 2²⁷.
The earlier unsigned mass bounds still apply. The [independent
checker](check_thirteenth.py) uses integer-packed correlations
and counts the two signs within each class. If these counts
are u,v, the numbers of unordered ties are

    u(u−1)/2 + v(v−1)/2    and    uv.

In each model 16,315 distinct scores occur. There are
10,985,044 same-sign and 11,087,846 opposite-sign ties.
These exhaust all ties. Two groups attain the maximum
multiplicity of 120. The group at ±85 has 25 pairs of
each sign. It ranks 21st in the entry model and 26th in
the column model, counting distinct scores.

The entry model puts ±257 at rank 13. The following
[delay census](check_thirteenth.py) chooses the signed
numerator b in [−2047,2047] for each positive odd denominator
q≤2047 and class p, with b≡pq modulo 65536. Such b is unique
when it exists. Discard nonreduced pairs. For b≠pq the
delay is the valuation of pq−b.

| p | Center | c=16 | c=17 | c=18 | c=19 |
|---:|---:|---:|---:|---:|---:|
| 257 | 1 | 23 | 14 | 8 | 8 |
| 255 | 1 | 31 | 14 | 8 | 0 |
| 127 | 1 | 26 | 16 | 0 | 0 |
| 129 | 1 | 26 | 16 | 16 | 0 |
| 85 | 1 | 25 | 24 | 0 | 0 |

All 255 noncenters are covered by the delayed bounds below.
The four centers other than 85 are covered by the direct
comparisons. In particular **all 54** pairs at entry rank 13
have larger exponents than 85/64. The class at 31 consists
only of (31,1) and ranks 28th and 32nd in the two models.
The 63 pairs at ±33 rank 33rd and 37th respectively.

## Residue partition

Use the [ordinary rule](eighth_slope.md#ordinary-residues)
and the [delayed rule](eighth_slope.md#delayed-residues).
The [partition checker](check_thirteenth_partition.py)
records all upper bounds in millionths, including the
[retained bounds](eleventh_slope.md#a-uniform-comparison-away-from-1-modulo-2048).
The [new tests](check_thirteenth_classes.cpp) in this section
use 44 steps except at 3 and 1/3, with cap 24.8212.
The later endpoint tests use separate caps. The
ordinary tests use 48 rays per slot except at 171 modulo
1024 which uses 64 rays. All include both
signs and every lift.

| Modulus | New ordinary representatives |
|---:|---|
| 64 | 25, 27 |
| 128 | 19, 45, 51, 53 |
| 256 | 35, 47, 81, 93, 97, 107, 115, 117, 125 |
| 512 | 191, 223, 225, 235, 241, 245, 253 |
| 1024 | 171, 509 |

The new one-change tests apply to r=p+2^c w after choosing
sign, with finite c>D. Use one change and W=(10⁷,W₁).
This includes arbitrarily late deviations. In particular
every finite deviation in the class ±31 modulo 512 is
separated from the actual center.

| p | D | Rays | W₁ | Largest bound |
|---|---:|---:|---:|---:|
| 13 | 7 | 36 | 9925000 | 24.808884 |
| 31, 33, 85 | 8 | 36 | 9925000 | 24.810894 |
| 11, 15, 21 | 8 | 64 | 9900000 | 24.819708 |
| 65, 127, 129 | 8 | 48 | 9930000 | 24.815307 |
| 255, 257 | 9 | 48 | 9930000 | 24.814507 |
| 511, 513 | 10 | 48 | 9930000 | 24.811193 |
| 1023, 1025 | 11 | 48 | 9930000 | 24.811281 |

For 3r=1+2^c w with finite c≥10 use two changes, D=9,
64 rays and 46 iterations. The weights (10000000,9876766,
9948135,9928259) are the same as in the eleventh proof.
All 281,018,368 entries passed at 24.818696.

For r=3+2^c w with finite c≥10 take four changes, D=9,
64 rays, 46 iterations and the weights from the
[tenth proof](check_tenth_classes.cpp). The 4,608 states
give 1,207,959,552 entries. The integer maximum gives
24.815834. At scale 10⁷ a pair of terms at fixed k is at
most 2·3·3·9·10⁷. The weighted numerator including upward
rounding is below 2⁵⁵. Dividing by the minimum weight
9,779,693 gives a ceiling below 2³². The
[eight-ray check](check_thirteenth_three.cpp) expands all
choices of b,g,i,k and agrees with the shared evaluation
on all 2,359,296 integer maxima.

Among the 2,048 odd residues modulo 4096 the ordinary
classes cover 1,536 and the delayed classes 508, including
their centers. The other four are ±1 modulo 2048,
including the endpoints. We refine these below. The checker
compares direct congruences with lifts by modular inversion
and tests the ordinary and delayed carry formulas.

For the exact centers use the first twelve, the bounds at
31, 33 and 85, and the ten direct comparisons. The same
direct test at 13 passes 32,592 inequalities at 24.8212.
At 1/3 the [row comparison](check_minimizer.cpp) gives
R(1/3)<695/28 with radius 12, 48 iterations and scale
6·10¹⁰. Its arithmetic bound decreases from the eleventh
comparison. For irrational slopes use
[d=1 and G/2<24.8](reverse.md#reduction-to-four-upper-bounds).
All these rates outside the first thirteen are below
9929/400. Dividing 3500/141 by this cap gives the stated
gap ratio.

## The first endpoint deviations

Suppose r=1+2^c w with w odd after choosing sign.
Since w≡±1 modulo 4, up to sign the two possibilities
modulo 2^(c+2) are 2^c−1 and 2^c+1. For each p in this
pair take D=c+1. Apart from the direct center, the signed
ratio is p+2^j z for some finite j>D with z odd. Use
the one-change test with W=(10000000,9930000), 36 rays
and 44 iterations. Each reported bound is strictly below
9929/400.

| c | Center | Entries | Upper bound on finite deviations |
|---:|---:|---:|---:|
| 11 | 2047 | 382,205,952 | 24.821443 |
| 11 | 2049 | 382,392,576 | 24.821946 |
| 12 | 4095 | 764,411,904 | 24.821665 |
| 12 | 4097 | 764,598,528 | 24.822074 |
| 13 | 8191 | 1,528,823,808 | 24.821379 |
| 13 | 8193 | 1,529,010,432 | 24.821728 |

For these tests there are 2(2^(D−1)+p+1) states.
The [adaptive checker](check_adaptive.cpp) increases the
state limit only for 36 rays and one change. Each array
is indexed using the state times 36³ plus the ray offset.
Only the number of states grows. The entry arithmetic
is unchanged. The largest test has 32,772 states.
Its two four-byte arrays use 12,232,083,456 bytes together.
Run these tests sequentially. The three refinements leave
only ±1 modulo 16384, or four residues modulo 32768,
before separating the exact centers.

At the centers themselves, use the direct comparisons for
2047 and 2049 above. Use the same 96 rays, 52 iterations and
cap 24.8212 at both signs of 2^c±1 for c=12,13,14.
These six additional tests passed 133,510,800 integer
comparisons. The independent checker verifies 229,400
target branches. Together the direct tests cover both
sequences for every 7≤c≤14. For the earlier terms c=1
through 6 the odd parts are 1, 3, 5, 7, 9, 15, 17, 31,
33, 63 and 65. All are covered by the earlier rankings
or the direct comparisons here.

## Larger finite sets

For reduced positive odd parts p,q with p+q<16384, the only
way to have p≡±q modulo 16384 is p=q=1. Thus the restricted
octave theorem applies to all **27,194,505** pairs in this
range, including all **13,600,523** reduced positive odd
pairs through 8191.

For an odd box limit N, count the pairs by their larger
coordinate m. For m>1 the φ(m) units split equally between
odd and even representatives by reflection about m/2.
The odd half gives both orientations, hence φ(m) pairs.
The count at m=1 is one. The [partition checker](check_thirteenth_partition.py)
compares the resulting sum over odd m with a recurrence
that removes pairs by their exact odd gcd. For a fixed even
sum m, the count is φ(m) since choosing a unit p modulo m
forces p and m−p odd and coprime. Summing over even m
below the cutoff gives the triangular count. A second
recurrence checks this count by subtracting pairs by gcd.
This extension concerns infinite-depth ordering. The two finite models
above were evaluated through 2047.

## Proof on the full finite set

Before the endpoint refinement the restricted theorem ranks 31/16 thirteenth
at infinite depth among **849,081** of the 850,105 reduced
pairs in the finite examples. The [census](check_thirteenth.py)
counts all pairs by congruence and keeps the exact centers.
The 1,024 pairs outside this count have p+q=2048. Indeed
|p−q|<2048 and p=q gives the retained center. The sum is
positive and below 4096, so only 2048 is possible. Conversely
all odd p with q=2048−p are coprime to q. For q≡1 modulo 4 choose the positive numerator and for
q≡3 choose its negative. Then

    2047q − p = 2048(q−1)   if q≡1,
    2049q + p = 2048(q+1)   if q≡3.

The first difference vanishes only at (2047,1).
Each nonzero difference has valuation at least 13,
so the new delayed tests apply to all 1,023 other pairs.
For each center the counts are 2^(21−c) at each delay
13≤c≤21. At 2049 there is one more pair at c=22.
This accounts for all 850,105 pairs. The first twelve
and 31 are represented with denominator one. A slope
normalized to 31/16 can only have reduced odd parts 31,1.
The uniform gap on the restricted octave thus proves the
finite set theorem, including uniqueness.

## Reproduction and handoff

```sh
g++ -std=c++17 -O3 -march=native check_tenth_ranks.cpp -o /tmp/ranks13
g++ -std=c++17 -O3 -march=native -fopenmp -ffp-contract=off check_close.cpp -o /tmp/close13
g++ -std=c++17 -O3 -march=native -fopenmp check_two_centers.cpp -o /tmp/centers13
/tmp/ranks13 --thirteenth
python3 -B check_thirteenth.py
OMP_NUM_THREADS=4 /tmp/close13 --thirteenth
OMP_NUM_THREADS=1 /tmp/centers13 --thirteenth
OMP_NUM_THREADS=4 /tmp/close13 --counterexample
OMP_NUM_THREADS=4 /tmp/close13 --order127
OMP_NUM_THREADS=4 /tmp/close13 --exact-obstruction
OMP_NUM_THREADS=1 /tmp/centers13 --center13
OMP_NUM_THREADS=1 /tmp/centers13 --further
g++ -std=c++17 -O3 -march=native check_minimizer.cpp -o /tmp/rows13
/tmp/rows13 --thirteenth
g++ -std=c++17 -O3 -march=native -fopenmp check_thirteenth_classes.cpp -o /tmp/classes13
export OMP_NUM_THREADS=4
/tmp/classes13
/tmp/classes13 --centers
/tmp/classes13 --small
/tmp/classes13 --middle
/tmp/classes13 --third
/tmp/classes13 --three
g++ -std=c++17 -O3 -march=native check_thirteenth_three.cpp -o /tmp/sample13
/tmp/sample13
/tmp/classes13 --lifts
/tmp/classes13 --endpoint
/tmp/classes13 --endpoint12
/tmp/classes13 --endpoint13
python3 -B check_counterexample.py
python3 -B check_thirteenth_partition.py
python3 -B check_restricted_exact.py
python3 -B check_restricted_blocks.py
```

The [earlier commands](eleventh_slope.md#reproduction-and-handoff)
reproduce the retained bounds. For later extensions run the
[three-window](three_windows.md#reproduction), [twisted
trace](twisted_trace.md#reproduction), [effective delay](effective_delays.md#reproduction),
[attainment](attainment.md#finite-checks), [height](height_bound.md#reproduction),
[folded delay](folded_delay.md#reproduction), [signed queue](signed_queue.md#reproduction),
[parent](signed_parent.md#reproduction) and
[signed difference](signed_difference.md#reproduction) checks.

**Handoff.** The [final checks](full_thirteenth.md#reproduction)
complete the octave. For a subsequent ranking, the largest
unresolved competitors include 85 and 33. The 9929/400
upper bound does not separate them, and it is above the
present lower bound for 85. The two finite rankings do
not settle this comparison.
