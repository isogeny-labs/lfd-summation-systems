# The third trace separates both exact endpoint tails from 31/16

At h=2, with the [trace notation](endpoint_traces.md),

    Λ ≤ t₃^(1/3) < 24.8219 < 3500/141 < R(31).

The [128-ray refinement](fine_trace.md) lowers the rate bound
to 24.81725 and the delay cutoff to 9500. The original
64-ray proof below is independent of that refinement.

This settles the limit comparison. The [second trace](trace_obstruction.md)
gives a bound on the wrong side of R(31). The third trace also gives
an **individual** bound for either sign, for all m ≥ 131072,

    (1 + 10⁻⁸) R(1 ± 2^m) < 3500/141.

The certificate below does not cover arbitrary multipliers w in
1+2^m w. On its own it leaves m=15 through 131071 to
compare, after the [earlier bounds](thirteenth_slope.md).
By the [real limit comparison](real_rows.md), any rational multipliers
of odd denominator tending in the reals to a signed power of two
also have limsup at most Λ. The [twisted bound](twisted_rows.md)
gives the same conclusion for multipliers tending 2-adically to ±1
with subexponential height. In fact both conclusions still give a strict comparison
with 3500/141 when the limiting multiplier, after removing sign
and powers of two, is **any** rational covered by the extended
restricted octave theorem outside the first twelve. Indeed for
that unit u the same two bounds give limsup at most

    √(Λ κ(u)) ≤ √(Λ R(u)) < √(24.8219 · 31029/1250) < 3500/141.

Use doubling invariance of j in the real case, j(u)=κ(u),
and the upper comparison for 31. Neither conclusion supplies
a uniform cutoff over those sequences.

## Reproduce the certificate

On little-endian 64-bit Linux with GCC, GMP, Python, NumPy and SciPy,
run from this directory

```sh
OPENBLAS_NUM_THREADS=1 python3 -B fit_third_trace.py /tmp/candidate3.bin
g++ -std=c++17 -O3 -march=native -fopenmp check_third_trace.cpp -lgmpxx -lgmp -o /tmp/check3
OMP_NUM_THREADS=4 /tmp/check3 /tmp/candidate3.bin
python3 -B check_third_constants.py
```

The [search](fit_third_trace.py) uses floating point. It projects a
power iteration onto 32 directions per edge and balances the residual
by fitting ellipsoids. Different numerical libraries can give
different candidates. Only the [integer verifier](check_third_trace.cpp)
and [rational bounds](check_third_constants.py) enter the proof. A
failed fit is inconclusive. Run Python with assertions enabled.
The temporary file is 16,752,392 bytes. It contains signed 64-bit
integers in row-major order. After the 64 integer mesh ticks, the
arrays h, F, G, Z, R, Zh and L below have common denominator S=2^51.
The verifier replaces each cyclic orbit of G by its minimum so that
the symmetry is exact.

## A transfer on three edges

Use the [digit expansion](endpoint_traces.md#a-test-with-a-fixed-number-of-carries).
Complement the J word on each edge. This preserves its norm since
swapping the two coordinates conjugates the digit matrices.
Writing i,j for the two linear digits after this change, the carry
on an edge satisfies

    2s' = s + 1 + δ − i − j,     δ = x − x_prev.

Here x is the current vertex digit and prev is the preceding vertex
of the three-cycle. Choose i freely and determine j by parity.
The carry stays in {−1,0,1}. Start at zero and leave the exit free.

For a mesh tick u in [0,1440) take p=(360,u−360) below 720 and
p=(1080−u,360) otherwise. Identify opposite rays. The final interval
ends at −p₀. For each image A_i p_a, after a possible sign change,
expand in its enclosing rays p_b with nonnegative coefficients
by determinants. Denote the resulting two sparse matrices by D_i.
The mesh includes both coordinate axes. By separate convexity and
degree-one homogeneity in every linear slot, replacing each update
by this interpolation bounds all the exact sums above. Only the
exact sums need this convexity. The quadratic slots remain exact.

Use the positive vector h on rays and the rational scales

    l = 3.104218227018166,   q = 5.123105626,   base = l² q / 2.

Let U_i(a,b)=D_i(a,b)h_b/(l h_a). Divide the test on a pair of
linear rays by h_a h_b. In this gauge let M_δ sum
2 U_i ⊗ U_j with the above carry update. Symmetry allows unordered
pairs, with both choices of i counted even on the diagonal.
There are 3·64·65/2 = 6240 local states. On quadratic coefficients
(a,b,c) representing [[a,b],[b,c]], put

    V₀ = [[1,2,1],[0,−2,−2],[0,0,4]],
    V₁ = [[4,0,0],[−2,−2,0],[1,2,1]].

These are the pullbacks by A₀ and A₁. The normalized operator is

    B = Σ_(x₁,x₂,x₃) ⊗_i (M_(x_i−x_prev) ⊗ V_(x_i)/q).

Undoing the normalization multiplies each step by base³. The
operator preserves pointwise order on quadratic forms evaluated
on triples of real columns, since each summand uses nonnegative
linear weights and an actual substitution of columns.

## A signed test and its residual

Each row F_a has length 32 with f_a=F_a[0] in (.97,1.02).
The core G has dimensions 96³, one index (basis,quadratic)
per edge. Define H by contracting G against F_a on each basis
index, leaving the three quadratic indices. Core entries and
basis columns can have either sign. For comparison change each
quadratic input column from z to Jz, where

    J = [[16,10],[16,−10]]/17,    Q = J^(−T) J^(−1).

Use the coefficient change

    T = [[3072,6144,3072],[2720,0,−2720],[1200,−2400,1200]]/3468.

To get the actual congruence by J, embed the output (a,b,c)
as [[a,12b/17],[12b/17,c]]. This embedding contracts Euclidean
norm into Frobenius norm since 2·12²<17². In these coordinates
Q becomes the identity. All subsequent comparisons divide by
the product of the three f values.

**Parent.** Write F_a/f_a as (1,tail). Fit the tail by Zh_a L,
using 31 coordinates, with row norm of Zh at most ρ=1.00001.
Apply diag(1,L) ⊗ T on all three modes of G. Split the result
by the number of tail indices. With zero such indices obtain
a central 8 by 8 matrix. With one, contract the first tail
against the corresponding row of Zh and embed as above.
For every row the verifier checks that the central matrix plus
three times this one-edge contribution lies strictly between
.70 I and 1.30 I by fraction-free positive pivots. Average the
three cyclic placements, using the respective row at each edge.
The remaining two-tail block has norm at most .062 and the
three-tail block at most .031 in the rounded calculation.
The error budget below allows cyclic copies of the rounded
blocks since the corresponding exact blocks are cyclic copies.
Altogether the extra loss on either side is less than .218.
Thus the normalized H lies between .482 I and 1.518 I.

**Residual.** Fit the 128 columns

    [F, M₋ F, M₀ F, M₊ F] / f ≈ Z R

with rowwise division. Z has 128 coordinates per row of norm
at most ρ. Split the 128 by 128 matrix R into four blocks of
32 columns, denoted by P and R_δ. At α=1.016481678 form

    E = Σ_x [⊗_i (R_(x_i−x_prev) ⊗ T V_(x_i)/q)] G
        − α [⊗_i (P ⊗ T)] G.

The verifier sums the constant words and the cyclic rotations
of 001 and 110. It finds Frobenius norm at most .000200 for
the rounded core of size 384³. Contracting against three rows
of Z costs at most ρ³ by Cauchy–Schwarz. Accounting for errors
gives norm less than .000203 for the true normalized BH−αH.
In particular

    B H ≤ (α + .000203/.482) H,
    base³ (α + .000203/.482) < 24.8219³.

This proves the asserted trace rate by iteration. In particular
no positivity of a projected transfer or accuracy of an estimated
eigenvalue is assumed.

## Integer error budget

The [rational checker](check_third_constants.py) checks the
following allowances. All norms of coefficient arrays here are
Euclidean, including Frobenius for matrices.

* Each local M weight is truncated downward to units of 1/S.
  There are at most eight terms, |F|<64 entrywise and f>.9.
  The row fit check allows 1024 units plus two divisions with
  error at most one unit each. Thus each entry costs less than
  (8·64/.9+1024+2)/S < 1600/S. Both true and fitted row norms
  are at most 25 by the check at 24 before these errors. The
  row error is at most Δ=9600/S since √32<6.
* For the parent use t=3 and for an image use t=1.1, bounding
  the Frobenius norms of T and TV_i/q respectively. Telescoping
  the three row replacements costs at most 3·25²·4·t³ Δ since
  the verifier checks ‖G‖≤4.
* In one mode the verifier first contracts 32 coefficients and
  truncates, then applies the rational three-coordinate matrix
  and truncates. For N output entries this introduces norm error
  at most (1+t)√N/S, with previous errors amplified by at most
  t times the Frobenius norm of the basis matrix. The latter
  is checked at 400 for diag(1,L) and 135 for each residual
  block. For the parent √N≤941 at each stage. For the residual
  take bounds 1900,3800,7600 in order. Multiplication by α
  costs one additional truncation, bounded by 7600/S.
* For the positive test multiply its three-mode error by
  (1+ρ)³ for the separate blocks, then add the row error.
  Also allow 3·.062 ρ²+.031 ρ³ for the higher blocks.
  For the residual add the eight word errors and α times the
  parent-block error to the rounded norm and final truncation,
  multiply by ρ³, then add the corresponding row errors.

GMP handles arc weights and the matrix pivot checks. For
signed 128-bit accumulators the loaded entries are below 64 S
in magnitude except L below 256 S. A mode dot product is
bounded by 32·256·64 S². After dividing by S the second
numerator is below 3·2¹⁶·32·256·64 S·10⁹. Outputs are checked
below 64 S before narrowing. Residual sums stay below 640 S.
Local fits use at most 128 products and the unary matrices
use at most 31 products with factor three. All these sums
fit, as do the individual squares. Squared norm budgets are
decremented with a check after every term.

## A finite bound at both signs

Restore the ray gauges. At a terminal linear slot the verifier
checks ‖p_a‖ ≤ 2.2·360 h_a. For the two initial unit basis
columns the sum of h at their ticks is below 1.17, with a
factor 1/360 for unit scaling. In a quadratic slot Q has
least eigenvalue 289/512>.56 and diagonal below 1.01.
Consequently the terminal Euclidean square costs at most
1/.56 against Q and the two starting evaluations sum to
less than 2.02. The ratio of parent constants after restoring
the f factors is at most (1.518/.482)(1.02/.97)³ < 4.

Use the sum over initial basis columns to dominate every
Frobenius norm, with exact summation for each squared norm.
For η=24.8219 and D=(2.2·1.17)²·2.02/.56 this proves

    T_m(3) ≤ 4 D³ η^(3m).

Thus by the [individual row estimate](endpoint_rows.md#an-upper-estimate-on-each-exact-sequence),

    R(1±2^m)^m ≤ √3 T_m(3)^(1/3) < 66 η^m.

The first sixteen binomial terms of
((3500/141)/(η(1+10⁻⁸)))^131072 already exceed 66.
This gives the uniform strict comparison for both tails.
