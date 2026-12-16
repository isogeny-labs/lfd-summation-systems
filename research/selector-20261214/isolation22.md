# A finite list of possible obstructions to the next minimum

Work at h=2 on [1,2] with rate R=G·2^(−d). Let E be a
finite set of rational slopes including both endpoints.
Identify each member with its reduced positive odd part
ratio, counting the two endpoints once. Write

    B = sup { R(a) : a outside E },
    C = max { κ(p) : p in E }.

Assume B>24.8059. Then B≥C. The following are equivalent.

1. B is attained by a nonempty finite set, with a uniform
   positive exponent gap to every remaining larger exponent.
2. B>C.
3. Some slope outside E has rate greater than C.

When E consists of all winners up through a given rank,
this decides isolation of the next rank. It does not say
that equality forces nonattainment. Infinite multiplicity
or a vanishing gap are also possible in the criterion.

There is a further restriction at equality. Put
H={p in E : κ(p)=C}. If B=C, then for some ε>0 all but
finitely many outside slopes with R>B−ε are normalized
members of the families

    p ± 2^c u,     p,u in H,     c a positive integer.

Here normalization removes sign and powers of two.
No explicit lower bound for ε is asserted.

## Proof

For any fixed odd rational p, the distinct positive odd
part ratios p(2^c−1) eventually avoid E. Their rates tend
to κ(p) by the [family theorem](rational_limits.md).
Hence κ(p)≤B for every such p, including those in E.
If B=C choose p in H. Its sequence approaches B outside
E at distinct slopes. Finitely many maximizers with a
positive gap would prevent this, even if some rates along
the sequence are equal.

Conversely if condition 1 fails there is a sequence of
distinct outside slopes whose rates tend to B. If there
are finitely many maximizers and no gap, take the sequence
outside those maximizers. Irrational slopes are eventually
absent since their rate is below 24.8. Passing to a
subsequence as in the family theorem gives fixed odd
rational coefficients p,u such that

    B = L(p,u) ≤ √(κ(p) κ(u)) ≤ B.

Both Gram rates must equal B. The [strict comparisons](shifted_cycles.md#strict-comparison-with-the-multiplier-itself)
give R(p)>B and R(u)>B. Thus both normalized coefficients
must be in E, so B=C and both are in H. Conditions 2 and 3
are equivalent by the definition of the supremum.

Finally if there were infinitely many exceptions to the
family assertion for every ε>0, choose a distinct exception
at ε=1/n successively. The same subsequence argument puts
a subsequence inside the displayed families, a contradiction.

## The first 21 values

Take E from the [full ranking](full_twenty_first.md). Here
B≤24.8162. The following bounds use the [early twist tests](sixteenth_attainment.md#sharper-bounds-away-from-the-endpoints)
and [delayed comparison table](check_thirteenth_partition.py).
At a center p the latter applies to p−2^c p by taking w=−p
and every sufficiently large finite c. Take the limit.

| Odd part p | Bound on κ(p) |
|---|---:|
| 1 | <24.815444842112 |
| All other winners through 17 | <24.8104 |
| 127 | ≤24.812434 |
| 129 | ≤24.804838 |
| 1023 | ≤24.810747 |
| 1025 | ≤24.811281 |

At 129 replace the old 48-ray test (24.815307) with the
[same one-change test](check_thirteenth_classes.cpp) on
64 rays, D=8, 44 sweeps and weights (10000000,9930000).
All 516·64³=135,266,304 integer maxima pass at 24.804838.
The [eight-ray sample](check_delay18_sample.cpp) expands
8,256 branches, checks 49,152 overlaps and matches 264,192
integer maxima. The [integer sizes](restricted18.md#new-integer-tests)
are unchanged.

For p=1 keep the [joint angular bound](retuned_cells.md)
before rounding the cyclic residual to 0.000022824336.
With b the rational upper rounding of the norm term and
e the error computed in [the verifier](check_retuned_cells.py),

    κ(1)³ ≤ BASE³ (ALPHA + b + e/0.541) < 24.815444842112³.

The same expression exceeds 24.815444842111³. This last
inequality is about the upper estimate only.

Thus a single outside rate at least 24.815444842112
would force an isolated twenty-second minimum. If instead
B>24.812434 but isolation fails, only p=u=1 can occur,
so all sufficiently close competitors apart from finitely
many exceptions lie on the two exact endpoint sequences.
The upper bounds alone do not establish that κ(1) is
the largest of the excluded Gram rates.

## A uniform bound on mixed limits

The [rank-21 gap](full_twenty_first.md) already gives
κ(u)≤B≤24.8162 for every odd rational u. If just one
coefficient p represents any of the twenty excluded
nonendpoint slopes, use the Gram inequality to get

    L(p,u)² ≤ 24.812434 · 24.8162 < 24.814317².

This covers u of arbitrarily large height. In particular
no fixed family involving one of those twenty coefficients
can accumulate at a higher rate.

## A witness after rank 21

At delay 9 the odd part 511 is outside the exclusions. Use
the [sparse comparison](sparse_endpoint.md) with 80 ordinary
and 30 corrected iterations to get

    248152434/10⁷ > R(511) > 248152219/10⁷ > 24.814317.

The upper comparison uses the same 80 ordinary iterations
with no correction, testing the original 1,792 rays. This
encloses the rate in an interval of width 0.0000215.

Consequently the criterion applies unconditionally at this
rank. There is an isolated twenty-second value of finite
multiplicity **if and only if B>κ(1)**. In the failure case,
all sufficiently close competitors outside a finite set
are normalized members of the two exact endpoint families.
This does not exclude an actual maximizer at equality.

The 208-ray upper bound alone leaves the alternative open.
The [352- and 384-ray tests](trace22.md) now prove
κ(1)<24.815198478. Thus the twenty-second minimum exists
with finite multiplicity and a positive gap on the full
real octave. The [finite reduction](cover22.md) gives
a terminating search for a finite list of candidates.

The [saturated ranks](saturated22.md) have upper bounds
24.805303 and 24.813341 on every member of the two
rank-22 prediction classes. Thus neither prediction can
attain the twenty-second value. This
conclusion holds for every box of side N≥16385.

## Other direct comparisons

Use the sparse upper test with 80 ordinary iterations
at 513. At delay 11 use the [direct comparison](endpoint129.md#smaller-delays)
on the same 288 rays with 64 sweeps and cap 2481512/100000.
The absolute difference entries for the latter are bounded
by 2481512·U+100000·16·(9U+8)<2⁵⁰ for U=4·10⁷,
so the determinant products fit signed 128 bits.

| Odd part | Test | Rays | Integer comparisons |
|---:|---|---:|---:|
| 511 | Upper | 1792 | 411,271,168 |
| 511 | Lower | 4342 | 2,413,735,168 |
| 513 | Upper | 1792 | 412,877,696 |
| 2047 | Upper | 288 | 42,614,784 |
| 2049 | Upper | 288 | 42,656,400 |

These give R(513)<248149736/10⁷ and both signs at delay 11
strictly below 24.81512. Thus 511 has the largest rate
of these four centers. The result leaves other delays,
including c=12, open below the new [tail cutoff](trace22.md#uniform-exclusions).

The independent checks cover all 20,496 unfolded branches
at these four centers. Run the linked
proofs and the following tests.

```sh
set -e
g++ -std=c++17 -O3 -march=native -fopenmp -ffp-contract=off check_thirteenth_classes.cpp -o /tmp/classes22
OMP_NUM_THREADS=1 /tmp/classes22 --twist129
g++ -std=c++17 -O2 -fsanitize=undefined -fno-sanitize-recover=undefined check_delay18_sample.cpp -o /tmp/audit22
/tmp/audit22 --twist129
python3 -B check_sparse_audit.py
g++ -std=c++17 -O3 -ffp-contract=off -march=native -mprefer-vector-width=512 -fopenmp check_sparse_endpoint.cpp -o /tmp/sparse22
OMP_NUM_THREADS=4 /tmp/sparse22 --upper511
OMP_NUM_THREADS=4 /tmp/sparse22 --lower511
OMP_NUM_THREADS=4 /tmp/sparse22 --upper513
g++ -std=c++17 -O3 -ffp-contract=off -march=native -fopenmp check_two_centers.cpp -o /tmp/compare22
OMP_NUM_THREADS=1 /tmp/compare22 --delay11
python3 -B check_isolation22.py
```
