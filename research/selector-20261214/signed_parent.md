# A positive signed test and a lower bound on its required depth

Use the [signed queue](signed_queue.md) for r=1±2^c. Write
A here for the **unnormalized** upper operator. It uses the
actual ray interpolation and quadratic substitutions. It has
no factors l or q. We obtain three results.

* One local table gives a positive definite parent for both
  signs at **every c≥16**.
* For that table, neither sign can satisfy the comparison
  A^(d+1) h ≤ (9929/400) A^d h at **any 0≤d≤6** at any of
  these delays. This concerns the test requiring all carries,
  ray pairs, words and quadratic inputs.
* For the remaining difference test at depth d<c one can
  replace the 3·2^d carry and prefix pairs by 2^d+2 indices.

The [difference test](signed_difference.md) now passes at
depth nine for a symmetrized version of this table and
every c≥20. The lower bound on d is specific to the original candidate.
It gives no lower bound on R(r). In fact the [direct checks](#direct-checks)
prove the desired upper bound on both signs at c=18,19.

## Table and gauges

The [generator](fit_signed_queue.py) uses the 128-ray grid of
the [third trace refinement](fine_trace.md). Starting at the
first coordinate of the auxiliary matrices, it iterates the
two local operators, projecting the extra bit against the
two queue matrices in a basis balanced by their average
covariance. Only the rounded integers enter the tests.
The binary file has 85,602,192 bytes of little-endian signed
64-bit integers in row-major order.

| Array | Shape | Divisor |
|---|---|---:|
| Ellipsoid shapes U,V | 2 × 11 × 11 | 10⁷ |
| Local table H | 24768 × 3 × 12 × 12 | 10¹² |
| Ray ticks | 128 | 1 |
| Positive gauges g | 128 | 10¹² |

Rows are ordered by carry −1,0,1 and then by the larger
and smaller ray indices a,b. At word w the quadratic
coefficients of h are

    g_a g_b tr(J^ε H F_w),

where ε=0 for minus and ε=1 for plus. Use the auxiliary
matrices and signs in [the product checker](check_queue_products.py).
There are three matrices per row for the coefficients of
x², 2xy, y². Thus each evaluation uses a single 2 by 2
symmetric form after the trace. The convention for rays is
the integer vector (360,t−360) for t<720 and (1080−t,360)
otherwise, without dividing by its length.

## A uniform parent inequality

Write [the normalized word product](signed_queue.md#uniform-control-of-the-remaining-word)
as

    F_w/(F_w)₀₀ = [ 1    xᵀ      ]
                   [ y    yxᵀ+E  ].

For every word, y lies in U times the Euclidean unit ball
and x in V times that ball. The [verifier](check_signed_parent.py)
checks this directly for all lengths through 11. On 11-bit
products it also checks

    ‖U⁻¹y‖ + ‖U⁻¹ E U‖_F / (1−‖xᵀ U‖) < 1

with a positive denominator. The largest upward bound in
millionths was 992715. This gives invariance under prepending
any 11 bits by the projective formula. For x transpose the
product and use V, giving 992001. Both shapes are symmetric,
invertible and commute with the lower eleven signs of J.
The rational inverse is verified by multiplication.

Change quadratic input by the matrix with columns (16,16)/17
and (10,−10)/17. This transforms coefficients by

    [ 256   512   256 ]
    [ 160     0  −160 ] / 289.
    [ 100  −200   100 ]

Call the transformed block array C, with each auxiliary
entry now a symmetric 2 by 2 matrix. Split at auxiliary index
zero into C₀₀, C₀₁, C₁₀, C₁₁. For c≥16 the Schur remainder
has norm at most .144·.163 < .024 by the eight-bit derivative
bound. Thus the normalized trace differs from C₀₀ in operator
norm by at most

    δ = ‖C₀₁ U‖_F + ‖V C₁₀‖_F + ‖V C₁₁ U‖_F + .024 ‖C₁₁‖_F.

This follows by Cauchy–Schwarz on the auxiliary indices. The
twist changes x by signs within the same ellipsoid and
preserves the Frobenius norm of the remainder. The block norms
count the mixed entry twice. The checker rounds each norm up
in millionths using integer square roots, then tests both
determinants and leading pivots. At **all 24,768 rows** it gives

    (.05+δ) I ≺ C₀₀ ≺ (2−δ) I.

Consequently the transformed h divided by the positive
g_a g_b (F_w)₀₀ lies strictly between .05 I and 2 I.
Order preservation and nonsingular digit substitutions
also give positive definite A^d h at every finite d.

## A witness at every delay

Use carry 1, the pair of zero-based rays (60,60), quadratic
input (23,6), and word P followed by m copies of 1, where
P consists of seven zeros and then 10, oldest first. Thus
m=c−9≥7. At this input the [integer checker](check_queue_witness.py)
gives

    (A⁷h)/(A⁶h) > 24.8307   for minus,
    (A⁷h)/(A⁶h) > 24.8290   for plus.

The two inequalities hold simultaneously over all c≥16.
If the full comparison passed at any d≤6, applying A another
6−d times would give a quotient at most 24.8225. This proves
the claimed exclusion. No accessibility claim about this
particular input is needed for the all-state comparison.

Here is the integer construction. Let D be the least common
multiple of adjacent ray determinants through the final
negative ray. Scale both linear stencils by D. For every
k-word K of length d=6,7, sum over the i branches with j fixed
by parity, accumulating the integer weights at each terminal
carry and unordered ray pair. Update the third column exactly
by the k digits. At each terminal row evaluate H on that
column and include both gauges, leaving a 12 by 12 matrix.
Multiply it on the left by F_K and on the right by F for the
suffix of P starting at index d. This order follows by cycling
the appended bits through J^ε. Sum to form L_d. The common
denominators of H, the gauges and the nine auxiliary factors
are identical for the two depths. The scaled linear stencils
give D² more at depth seven. Thus it suffices to test

    tr(K₀ F₁^m) > 0,
    K₀ = J^ε (10000 L₇ − N D² L₆)

with N=248307 or 248290 respectively. Check m=7 through 51
by direct multiplication. For every m≥52, put
e=.144·.052⁴. The eight-bit initial estimate followed by
four 11-bit derivative estimates gives ‖E_m‖_F≤e. Both
outer 52-bit words of ones give the same normalized
endpoints x₅₂,y₅₂, even when the two words overlap.
By the projective formula the distances to y_m,x_m are at
most eY/(1−XY), eX/(1−XY) with Y=.25, X=.26. The normalized
product therefore differs from the outer product
(1,y₅₂)(1,x₅₂)ᵀ by at most

    e [1+(X+Y+2XY)/(1−XY)] < 2e.

The final integer check puts the trace against this outer
product strictly above 2e ‖K₀‖_F by squaring positive sides.
This is why a finite check covers the whole tail.

## Grouping the remaining prefixes

In the [difference formula](signed_queue.md#from-the-queue-to-local-matrices),
let u be the low-bit-first value of the prefix of length d
and s the carry. For each fixed next bit and local ray pair,
B_prefix D_bit depends on s and u only through x=s−u. Indeed
with i,k fixed the transition is

    j=(x+1+k−i) mod 2,    x'=(x+1+k−i−j)/2.

Subtract twice the shifted prefix value from twice the
child carry to obtain the second identity. All other maps,
including multiplication on the left by F_k, are independent
of the prefix. Induct down to d=0 where x is the carry.
All integers in [−2^d,1] occur. For example at d=9 this
requires 514 groups per next bit. The [checker](check_signed_prefix.py)
compares 98,280 branches through d=12. The [uniform rate proof](signed_difference.md)
verifies the difference for every group, ray pair and
remaining word of length at least ten. The parent plus the witness place
no upper bound on the required depth.

## Direct checks

Use the [direct comparison](tenth_slope.md#exact-centers-through-delay-16)
with its original 64 rays, 52 iterations and the tighter
[cap and arithmetic](folded_delay.md#exact-centers) 248225/10000.
The four integer tests at p=2^c±1 for c=18,19 passed
2080·(2¹⁸+2¹⁹+2) = 1,635,782,720 matrix inequalities.
The independent check passed 6,291,472 unfolded target
branches. The largest pair of arrays uses 13,086,278,400
bytes. Run the direct test separately from the search.

## Reproduction

Run on 64-bit Linux with GCC, NumPy and SciPy. Different
floating searches can give slightly different rounded tables.
The two integer verifiers must use the same file.

```sh
g++ -std=c++17 -O3 -march=native -fopenmp check_two_centers.cpp -o /tmp/centers
OMP_NUM_THREADS=4 /tmp/centers --longer
python3 -B check_center_states.py 18 19
python3 -B check_queue_products.py
OPENBLAS_NUM_THREADS=1 python3 -B fit_signed_queue.py /tmp/signed.bin
python3 -B check_signed_parent.py /tmp/signed.bin
python3 -B check_queue_witness.py /tmp/signed.bin
python3 -B check_signed_prefix.py
```
