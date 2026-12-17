# Both endpoint limits are below the rate at 127

**Theorem.** At h=2, with η=24.816760 and δ=1+10⁻⁸,

    κ(1) < η < 1762/71 < 7321/295 < R(127),
    δ R(1±2^c) < 7321/295     for every c≥263,825.

Here κ(1) is the [common limit](endpoint_limits.md) of the two
exact sequences. Thus both families eventually have exponent
greater than d(127/64) by more than log₂ δ. This leaves a
finite interval of delays to compare directly. The assertion
does not give a uniform cutoff for arbitrary odd multipliers.

The [paired comparison](two_quadratics.md) improves the
limiting bound to 24.8164918 and the cutoff to 109,029.

## The lower bound

Use the [folded verifier](check_close.cpp) at p=127 with
the [same lower schedule as at 257](sixteenth_slope.md#separating-255-and-257).
At radius 224 and scale 5·10⁹ the 896 base directions
give 2,220 refined directions and 64 folded targets.
All 157,779,840 tests of 71C−1762P passed. The entry
bound before narrowing is (4·1762+256·71)·224²·5·10⁹<2⁶³.
The larger thresholds 24817/1000 and 7321/295 failed on
this candidate. Neither failure proves an upper bound.

Use the same schedule and scale at radius 320. There are
1,280 directions and 3,182 refined directions. All
324,105,792 strict comparisons of 295C−7321P passed.
The [radius 320 bounds](effective_delays.md#a-stronger-lower-comparison)
apply to the search. The absolute entry bound before
checked narrowing is (4·7321+256·295)·320²·5·10⁹<2⁶⁶.
The trial at 24817/1000 again missed the threshold.

## A quadratic constraint in the third trace

Use the [three-edge transfer](third_trace.md) and
[one-row contraction](fine_trace.md#a-sharper-bound-for-the-residual),
now at 208 rays. The [search](fit_third_trace.py) adds
40 ticks and their reflections to the previous mesh.
The [integer test](check_third_trace.cpp) still uses 32
basis columns. Only the number of local rows changes,
to 3·208·209/2=65,208. Set

    l = 3.104058614219190,    α = 1.016510127,
    base = l²·5.123105626/2,    S = 2^51.

Keep the same pivot tests and the .062 and .031 tail
budgets for the parent. The normalized parent remains
between .482 I and 1.518 I. We strengthen this below. The rounded residual tensor E
again has Frobenius norm at most .000300. After flattening
on the first mode, contract its row Gram matrix against
each fitted row truncated toward zero to multiples of
2⁻¹⁴. This leaves a 3 by 3 matrix Q for the first
quadratic slot. The stored integer q is S²·2²⁸ Q.

We only need to evaluate Q on

    z = (x²,24xy/17,y²),       x²+y²=1.

Indeed this is the [quadratic embedding](third_trace.md)
after changing coordinates in the input slots. We have
‖z‖₂≤1 since (24/17)²≤2. The matrix

    N = [   0     0   288 ]
        [   0  −289     0 ]
        [ 288     0     0 ]

satisfies zᵀNz=0. For every fitted row the new test requires

    43² I + (300/288) N − 10¹² Q ≻ 0.

Consequently zᵀQz < (.000043)². The correction gives
no such claim on arbitrary unit vectors in three dimensions.
Only the first quadratic slot uses the identity. The other
two slots retain their original norm bounds.

Multiply the test by 288 S²·2²⁸ and use positive pivots
over the integers. Each entry of q has magnitude at most
128²·2²⁸·(.000300 S)²<2¹²¹ by the original Cauchy–Schwarz
bound, including partial sums. This is within the range
of the signed 128-bit accumulator and the split conversion
to GMP. The factor S²·2²⁸=2¹³⁰ is formed in GMP from the
first multiplication. The full test also passed with
undefined-behavior sanitization.

With ρ=1.00001 restore the fitted row at cost
.000300·12/2¹⁴, then multiply the sum with .000043 by ρ².
The other terms in the [error budget](third_trace.md#integer-error-budget)
are unchanged except for α. In particular the dimensions
of the contracted cores have not changed. The
[rational bounds](check_endpoint208.py) give

    residual < .000045322,
    base³ (α + .000045322/.482) < 24.816876³.

This gives the earlier rate bound 24.816876 by the
third trace. The refinement below keeps the residual
unchanged and improves the parent instead.

## Contracting one fitted row of the parent

In the [parent test](third_trace.md#integer-error-budget)
the verifier now tests the stronger lower pivot threshold
.727 in place of .70, retaining the upper threshold 1.30.
For the blocks with two or three tail indices, retain
the Frobenius bounds .062 and .031. We charge less than
these amounts by contracting the first tail index against
the actual fitted row.

Let A be either rounded block, cyclically placed so the
first two indices are tails. Separate the first basis
index i from its quadratic index. Form the 31 by 31 Gram
matrix G of slices Aᵢ, summing over everything else,
including the first quadratic index. For a row z of Zh,
set v=trunc(1024 z) componentwise. The [test](check_third_trace.cpp)
checks for each of the 65,208 rows

    vᵀ (S² G) v ≤ floor(1024 S b)²,

with b=.0456 for the two-tail block and .0208 for the
three-tail block. All entries of v have magnitude at most
1024. By Cauchy–Schwarz the absolute sum, including every
intermediate sum of products, is at most

    (31 · 1024 · .062 S)² < 2¹²⁷.

Form the cap in signed 128-bit arithmetic before division.
The contraction by v/1024 therefore has Frobenius norm at
most b. Restoring z costs at most 6/1024 times the original
block norm since √31<6. Each remaining tail row costs at
most ρ=1.00001. The exact tensor is cyclic, so charge the
two-tail estimate three times with the corresponding first
row at each placement. The earlier mode errors still cover
using rounded blocks for these placements.

Let E be the parent mode error and U the row replacement
error from the [original calculation](check_third_constants.py).
The [rational checker](check_endpoint208.py) verifies

    3(.0456 + .062·6/1024)ρ + (.0208 + .031·6/1024)ρ²
        + (1+ρ)³ E + U < .159.

Consequently the normalized parent exceeds .568 I and

    base³ (α + .000045322/.568) < η³.

The positive comparison gives the new bound for κ(1).

## The shorter cutoff

Repeat the [polygon proof](fine_trace.md#a-polygon-for-the-linear-slots)
with 208 in place of 128 in the cyclic indexing, edge sum
and perimeter. The rank, quadratic coordinates and gauge
units are unchanged. The [frame checker](check_trace_frame.py)
verifies the supporting lines, the symmetrized gauge and
the initial contraction on this very same candidate. The
old boundary factor is below 275, using the terminal
lower bound .482·.97³. The same initial contraction now
has boundary factor below 275·.482/.568. All 2,457,600
linked comparisons passed with upper bound 1.207379<1.21.
The [adjacent-correlation estimate](fine_trace.md#from-the-trace-to-a-single-delay)
gives R(1±2^c)^c < 7.45 η^c for c≥6, since
275·.482·1.21³ < .568·7.45³. The advertised cutoff follows from

    263825 log((7321/295)/(δ η)) > log 7.45.

## Reproduction

Use the [third trace environment](third_trace.md#reproduce-the-certificate).
The candidate has 106,857,800 bytes. Both the C++ trace
check and the frame check must read that same file.
The independent Python check covers 6,660 and 9,546
projections, 512 branches per run and 25,088 expanded
small-grid comparisons per run.

```sh
g++ -std=c++17 -O3 -march=native -fopenmp -ffp-contract=off check_close.cpp -o /tmp/close208
OMP_NUM_THREADS=3 /tmp/close208 --lower127
OMP_NUM_THREADS=1 /tmp/close208 --lower127fine
OPENBLAS_NUM_THREADS=1 python3 -B fit_third_trace.py /tmp/mesh208.bin --endpoint208
g++ -std=c++17 -O3 -march=native -fopenmp -DENDPOINT_208 check_third_trace.cpp -lgmpxx -lgmp -o /tmp/cert208
OMP_NUM_THREADS=4 /tmp/cert208 /tmp/mesh208.bin
python3 -B check_trace_frame.py /tmp/mesh208.bin --endpoint208
python3 -B check_endpoint208.py
```
