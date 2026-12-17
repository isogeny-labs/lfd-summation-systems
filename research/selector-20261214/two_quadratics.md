# Pairing the parent and residual on each local row

For h=2 set η=24.8164918 and δ=1+10⁻⁸. With the
[same 208-ray candidate](endpoint208.md) we obtain

    κ(1) < η,
    δ R(1±2^c) < 7321/295 < R(127)   for c≥109029.

The first inequality bounds the common limit. The second
excludes both exact sequences from rank 18 for every
indicated delay. The remaining comparison is described
in the [finite list](finite18.md).

The [three-slot grid](quartic_grid.md) strengthens these
bounds and reduces the cutoff to 82,478.

## Two quadratic slots

Use the exact [three-edge comparison](third_trace.md#a-signed-test-and-its-residual)
with the constants of the 208-ray test. In particular
S=2⁵¹, α=1.016510127, ρ=1.00001 and
base=3.104058614219190²·5.123105626/2. Normalize by
the three positive leading entries f and perform the
same changes of coordinates. Each unit column (x,y)
acts on the three quadratic coefficients by

    z=(x², 24xy/17, y²),  ‖z‖≤1,  zᵀNz=0,
    N = [[0,0,288],[0,−289,0],[288,0,0]].

Let E be the rounded residual of shape 384³ in real
units. We retain its verified norm bound .000300.
Regard each mode as a basis index of size 128 followed
by a quadratic index of size three. Flatten E into H,

    H[(i,b,c),(j,t)] = E[3i+b,3j+c,t],

with i,j<128, b,c<3, t<384 and indices starting at zero.
For local row a, truncate Zₐ toward zero to multiples of
2⁻²¹ to obtain v. Contract i against v in H and let Q be
the 9 by 9 row Gram matrix of this contraction. The
[integer test](check_third_trace.cpp) uses

    A = [[51,31,196],[31,109,12],[196,12,−118]],
    B = [[49,−6,120],[−6,40,−49],[120,−49,−112]].

For cap m from the table below it verifies

    m² I + (100/288)(N ⊗ A + B ⊗ N) − 10¹⁴ Q ≻ 0.

The correction vanishes on z₁ ⊗ z₂. Thus after applying
these first two quadratic columns, the remaining vector
has norm below m·10⁻⁷. Contract against Z₂ ⊗ Z₃ ⊗ z₃ at
cost at most ρ². Restoring the truncated first row costs
at most .000300·12/2²¹ before this factor. The correction
uses the pure quadratic identity twice. It need not be
positive on general nine-dimensional inputs.

## Pair the tests before averaging

For each row a use the largest passing lower threshold
p/1000 in the [central plus three unary test](third_trace.md#a-signed-test-and-its-residual).
The minimum required threshold remains .727. Require
the residual test on the **same** row with the paired
cap m.

| p | m | Rows |
|---:|---:|---:|
| 727 | 255 | 58 |
| 733 | 263 | 2,864 |
| 765 | 265 | 2,759 |
| 779 | 283 | 59,527 |

Write h for the true normalized parent evaluated at a
triple of local rows and quadratic columns. Write e for
the true normalized residual. Let u(m) denote the upper
bound on the absolute residual derived below. Then

    h > (1/3) Σᵢ (pᵢ−159)/1000,
    |e| ≤ (1/3) Σᵢ u(mᵢ).

For the first line average the three cyclic placements
of the central plus three unary bound, charging the same
[total loss below .159](endpoint208.md#contracting-one-fitted-row-of-the-parent)
for the rest. For the second line either of the three
rows can occupy the first slot. The exact core G and
the exact operator are invariant under cyclic rotation
of all slots together. Each placement bounds the same
scalar, so one may average. The rounded arrays need no
additional symmetry. Therefore |e|/h is bounded above
by the maximum of u(m)·1000/(p−159) over the four rows
of the table. No assumption about which local rows occur
together is used.

## Errors and integer arithmetic

In the [fit check](trace_modes.hpp) additionally require
norm at most 18.5 for the leading block and 11.9 for
each image before fit and truncation errors. The
[original error allowance](third_trace.md#integer-error-budget)
Δ=9600/S puts both the true and fitted norms below
b=19 for the leading block and b=12 for an image.
Use t=3 and t=1.1 respectively for the quadratic maps.

For a three-mode calculation put n₁=1900, n₂=3800,
n₃=7600. A truncation introduced at stage j has norm
at most (1+t)nⱼ/S. Evaluate the j processed slots against
the fitted rows Z and pure quadratic vectors, at cost
at most ρʲ. Each remaining **exact** mode followed by
evaluation uses its own fitted product ZR and quadratic
map, at cost at most bt. This is a telescoping sum of
local errors with the remaining maps applied exactly.
Adding the row replacements gives

    D(t,b) = Σⱼ (1+t)nⱼ ρʲ (bt)^(3−j)/S + 3b²·4t³ Δ,
    u(m) = (m/10⁷ + .000300·12/2²¹) ρ² + 7600 ρ³/S
           + αD(3,19) + 8D(1.1,12).

The second term covers the final multiplication by α.
The [rational checks](check_two_quadratics.py) give a
maximum ratio below .0000468677 and

    base³ (α + .0000468677) < η³.

For the Gram calculation let r=2²¹v. For each fixed
quadratic pair u the rows Hᵢᵤ have sum of squared norms
at most .000300². Hence Σᵢ |rᵢ| ‖Hᵢᵤ‖ ≤ 2²¹ρ·.000300
by Cauchy–Schwarz. Applying this on both sides bounds
the absolute sum for an integer entry of the contracted
Gram, including partial sums, by

    (S·2²¹ρ·.000300)² < 2¹²¹.

The split conversion from signed 128-bit integers at
bit 60 is safe. The integer multiplier S²·2⁴²=2¹⁴⁴
is formed in GMP. The verifier multiplies the comparison
by 288 times this multiplier and uses fraction-free
positive pivots on the lower triangle.

## From the comparison to delays

The [frame and adjacent-correlation arguments](fine_trace.md#from-the-trace-to-a-single-delay)
apply unchanged, since the uniform parent floor is
still .568 and the mesh, gauges and core are unchanged.
Thus R(1±2^c)^c < 7.45 η^c for c≥6. The checker verifies
both sides of the cutoff at each threshold by rational
logarithm intervals. These cutoffs concern the bound,
without a claim of sharpness for either sequence.

## Reproduction

Use the [208-ray preparation and checks](endpoint208.md#reproduction)
including the frame calculation on the very same file.
Then run

```sh
g++ -std=c++17 -O3 -march=native -fopenmp -DENDPOINT_208 -DTWO_QUADRATICS check_third_trace.cpp -lgmpxx -lgmp -o /tmp/paired208
OMP_NUM_THREADS=2 /tmp/paired208 /tmp/mesh208.bin
python3 -B check_two_quadratics.py
```
