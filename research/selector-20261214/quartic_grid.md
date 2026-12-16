# Three quadratic inputs and a shorter list for rank 18

At h=2 put η=24.8164055 and δ=1+10⁻⁸. We prove

    κ(1) < η,
    δ R(1±2^c) < 206006/8301 < R(127)   for every c≥82478.

Thus the [full-octave list](finite18.md) for rank 18 now
has **164,917** entries, including 127. There are still
82,458 delays with two signs each to compare. No assertion
of sharpness at the cutoff or of a unique global winner
at this rank follows from the bound.

## A sharper lower test

At 127 use the [folded integer verifier](check_close.cpp)
with the same [lower schedule](endpoint208.md#the-lower-bound),
now at radius 448 and scale T=5·10⁹. Use 64 ordinary steps,
24 corrected steps and six corrected pairs. The 64 folded
targets have 1,792 base rays and 4,460 refined directions.
The parent is positive definite and all 636,673,920 tests of

    8301 C − 206006 P ≻ 0

passed. The [iteration bounds](effective_delays.md#a-stronger-lower-comparison)
use 1284·448² T < 2⁶¹ and 257·448² T² < 2⁹¹. The difference
entries have magnitude at most (4·206006+256·8301)448² T
< 2⁷² before checked narrowing to the open interval
(−2⁶³,2⁶³). Negation is safe and determinant products fit
signed 128 bits. At 165058/6651 the test failed on this same
candidate. The verifier is read-only, so this failed trial
can be omitted. It gives no upper bound on R(127).

## Keeping all three quadratic inputs

Use exactly the [paired comparison](two_quadratics.md),
including the mesh, candidate, central plus unary tests,
four row classes, residual E and error bounds. Here each
mode of E has 128 basis indices and three quadratic indices.
We improve the estimate on the residual by retaining all
three pure quadratic vectors

    z(x,y)=(x²,24xy/17,y²),    x²+y²=1.

Truncate E toward zero at scale 2³⁸ and the first fitted
row Zₐ at scale 2²⁰. Contract the first basis index with
this row and all three quadratic indices with the z vectors.
Two free basis indices remain. Write F for the resulting
128 by 128 array, in real units. We bound its Frobenius
norm for all three input directions.

### From sixteen directions to the circle

Take the ordered rays

    (1,0), (5,1), (5,2), (3,2), (1,1), (2,3), (2,5), (1,5)

and their rotations by π/2. The maximum gap θ modulo π
has tan θ=4/19, as checked by cross and dot products.
Normalize each ray to unit length for this argument.

Hold two inputs fixed. As the remaining angle t varies,
F is of the form A+B cos(2t)+C sin(2t). Suppose its
maximum norm M is positive and is attained at t₀.
Project F onto the unit vector F(t₀)/M. This scalar
function has absolute value at most M and attains M at
t₀. It therefore has the form

    a+(M−a) cos(2(t−t₀)),    0≤a≤M.

Indeed the derivative vanishes there, and evaluation at
t₀+π/2 gives 2a−M≥−M. At the nearest grid direction
the projection is at least M cos θ. This also gives the
norm estimate when M=0. Apply the estimate successively
to the three inputs. The squared maximum over all inputs
is at most (377/361)³ times the squared grid maximum.

### Integer grid computation

The [grid verifier](quartic_grid.hpp) squares the norm
by taking a Gram matrix before applying the first row.
Index a quadratic triple by b∈{0,1,2}³. Its numerator
uses the monomials x², xy, y² with weights 17,24,17,
and common denominator 17 per input. At fixed first basis
indices i,j, take dot products of the remaining 128²
entries for triples b and b′, apply their six weights,
and collect the coefficient at exponent tuple b+b′.
There are 5³ coefficients. Swapping i,j and b,b′
simultaneously leaves the tuple unchanged, so i>j can
be counted twice and i<j omitted. Contract i,j against
the same truncated row for each of the 65,208 local states.

The coefficients now have denominator 17⁶·2¹¹⁶. Truncate
each signed numerator toward zero after division by 2⁹⁰.
At a grid triple evaluate the three quartics with integer
coordinates. Divide by the product of the three (x²+y²)²
and take the ceiling, keeping the largest value P in
the class. This costs 267,091,968 evaluations.

| Parent threshold in thousandths | Rows | P | Attaining row, zero-based |
|---:|---:|---:|---:|
| 727 | 58 | 501790 | 32240 |
| 733 | 2,864 | 579403 | 53976 |
| 765 | 2,759 | 587160 | 53694 |
| 779 | 59,527 | 600326 | 52457 |

To restore the coefficient truncations, set u=|x| and
v=|y|. The absolute sum of the five monomials is

    (5(u²+v²)²−(u−v)⁴)/4.

On three unit inputs the total allowance is at most
(5/4)³<2. Consequently a valid bound on ‖F‖² is

    (P+2) (377/361)³ / (17⁶·2²⁶).

An [independent sample](check_grid_sample.py) applies
the first row before taking the Gram matrix. It verifies
the exact maximizing fractions on six rows, including all
four leaders. At row 9044 the peak ceiling before coefficient
truncation is 568867 and afterwards 568866. Dropping the
allowance would therefore fail to bound that row by its
own rounded ceiling.

### Integer sizes

Let L=.000300·2³⁸. The truncated tensor has integer norm
at most L and each signed dot product has absolute sum at
most L²<2⁵³. At most 2·24⁶ is used as a weight.
In each exponent bucket, b determines b′ uniquely when
present. Thus by Cauchy–Schwarz the absolute sum over
these paired slices for fixed i,j is bounded by the product
of the two full slice norms. The off-diagonal factor of
two counts the two ordered pairs. Applying Cauchy–Schwarz
again to the sum over i,j against the row gives the bound

    24⁶ (ρ·2²⁰·L)² < 2¹²¹

on every partial sum, with ρ=1.00001. The intermediate
Gram bucket alone has bound 2·24⁶ L²<2⁸².

After division by 2⁹⁰ the absolute coefficients are below
2³¹. On the integer grid the absolute monomial sum per
input is at most 1031. The overall denominator from ray
lengths is at most 29⁶. Hence 2³¹·1031³+29⁶ fits in signed
64 bits. The running maximum is below 2³² by the same
normalized monomial identity. Its product with the ray
denominator is below 2⁶².

## Restoring errors and taking the rate

For each class let M be the square root of the displayed
bound on ‖F‖² rounded up to units of 10⁻¹². In the notation
of the [paired error calculation](two_quadratics.md#errors-and-integer-arithmetic)
use

    u = (M + .000300·12/2²⁰)ρ²
        + (7600/2³⁸ + 7600/S)ρ³
        + αD(3,19) + 8D(1.1,12).

The first term restores the first fitted row and contracts
the other two. The next term restores the extra tensor
truncation and the earlier multiplication by α. Indeed
√(384³)<7600. The mode and fit errors are unchanged.
Averaging the three placements of the exact cyclic scalar
as before gives the maximum of 1000u/(p−159) over the
table, where p is the first column. The [rational checks](check_quartic_grid.py)
give a ratio below .0000362634 and

    base³ (α + .0000362634) < η³.

The same frame bound gives R(1±2^c)^c < 7.45 η^c for
c≥6. For each threshold T in the [finite list](finite18.md)
the checker verifies (C−1) log(T/(δ η)) < log 7.45
< C log(T/(δ η)) using rational intervals.

## Reproduction

Use the [208-ray preparation](endpoint208.md#reproduction)
and [paired checks](two_quadratics.md#reproduction).
Keep the same mesh file. The optional second argument to
the grid executable saves its pre-truncation residual for
the independent sample. Use a fresh path for this file.

```sh
g++ -std=c++17 -O3 -march=native -mprefer-vector-width=512 -fopenmp -ffp-contract=off check_close.cpp -o /tmp/close448
OMP_NUM_THREADS=4 /tmp/close448 --lower127wide
g++ -std=c++17 -O3 -march=native -mprefer-vector-width=512 -fopenmp -DTHREE_QUADRATICS check_third_trace.cpp -lgmpxx -lgmp -o /tmp/grid208
work=$(mktemp -d)
OMP_NUM_THREADS=4 /tmp/grid208 /tmp/mesh208.bin "$work/residual.bin"
python3 -B check_grid_sample.py /tmp/mesh208.bin "$work/residual.bin"
python3 -B check_quartic_grid.py
```
