# Joint bounds for all three cyclic placements

At h=2 write η=24.8163719438 and δ=1+10⁻⁸. Then

    κ(1) < η,
    δ R(1±2^c) < 206006/8301 < R(127)   for c≥77320.

The [common angular comparison](affine_cells.md) strengthens
both bounds using the same candidate.

The second inequality uses the [lower test at 127](quartic_grid.md#a-sharper-lower-test).
For the upper bounds we reuse the [three-input grid](quartic_grid.md),
including the same mesh, residual, 65,208 local states and
267,091,968 evaluations. The new estimate keeps each local
residual together with the squared norm of its own fitted row
and the lower bound for its own parent contribution.

## A lower bound per local state

Use [the same parent check](endpoint208.md#contracting-one-fitted-row-of-the-parent).
For state i let pᵢ be a passing integer threshold in thousandths
for the central plus three times unary test. Starting at the
certified tier threshold, bisect up to 1300 using positive
integer pivots. Likewise let bᵢ and tᵢ be passing upper bounds
in ten-thousandths from the two-tail and three-tail Gram
tests for that row. Bisect from 456 and 208 respectively,
comparing against floor(1024 S bᵢ/10000)² and its analogue.
All three searches keep a passing endpoint. Put

    Hᵢ = 10pᵢ − 3bᵢ − tᵢ − 14,    hᵢ = Hᵢ/10000 ≥ .568.

The true normalized parent on any triple is at least the
arithmetic mean of the three hᵢ. Indeed the three cyclic
placements charge each first row once for the two-tail
block. For the three-tail block average the three bounds
on the same exact scalar. This uses cyclicity before
rounding as in the [paired proof](two_quadratics.md).
For ρ=1.00001 the loss beyond the displayed row costs
is at most

    3[(ρ−1)·.0456 + ρ·.062·6/1024]
      + (ρ²−1)·.0208 + ρ²·.031·6/1024
      + (1+ρ)³ E + U < .0014,

with E and U the original parent mode and row errors.

## Upper bounds using cyclicity

Write rᵢ=‖Zᵢ‖₂ for the norm of the untruncated fitted
row. Let Pᵢ be the peak ceiling for that state from the
[integer grid](quartic_grid.md#integer-grid-computation). Set

    A = (377/361)³/(17⁶·2²⁶),    Mᵢ² = A(Pᵢ+2).

For any triple i,j,k the true scalar residual e satisfies
|e| ≤ D + Mᵢ rⱼ rₖ with the same D below for all three
placements. The minimum of the three products is at most
their geometric mean, which equals the geometric mean of
Mᵢ rᵢ², Mⱼ rⱼ², Mₖ rₖ². Bound this by their arithmetic
mean. This argument includes zero norms and does not
require the rounded arrays to be cyclic.

To bound Mᵢ rᵢ²/hᵢ, use integers

    uᵢ = ceil(10⁶ rᵢ²),
    Bᵢ = ceil((Pᵢ+2) uᵢ²/10¹²),
    Jᵢ = ceil(10⁸ Bᵢ/Hᵢ²).

The [grid check](quartic_grid.hpp) gives the following
maxima, still grouped by the original tiers for comparison.

| Tier | Maximum Jᵢ | State i | Hᵢ | Pᵢ |
|---:|---:|---:|---:|---:|
| 727 | 851068 | 32240 | 6050 | 501790 |
| 733 | 1443064 | 23505 | 5828 | 525868 |
| 765 | 1263625 | 54852 | 6287 | 570717 |
| 779 | 1167699 | 54872 | 6612 | 568178 |

An [independent sample](check_joint_sample.py) recomputes
all four leading states. It contracts the tail rows before
squaring, tests the parent threshold and the next integer
with rational pivots and recomputes the grid peak by
contracting the fitted row before forming the Gram matrix.

Thus |e| divided by the parent is bounded by
√(A max Jᵢ) + D/.568. The sum of squares at scale S²
times 10⁶ plus S² is below 2¹²³. Since uᵢ≤1000021 and
Pᵢ≤600326, the numerator including ceiling adjustment
in Bᵢ is below 2⁶⁰. The one in Jᵢ is below 2⁶³.

## Restoring truncation errors

For the [mode calculation](two_quadratics.md#errors-and-integer-arithmetic)
we can use spectral norms. For each map A₀/n equal to
T/3468 or TVᵢ/(3468·5.123105626), check positive leading
principal minors of (tn)² I−A₀ A₀ᵀ with t=2.191 or .787,
respectively. Each map acts on one tensor index, so its
Euclidean operator norm suffices by summing squared bounds
on all the fibers.

Block zero in the [fit test](trace_modes.hpp) has no
interpolation. The 1024 units and two divisions per entry
give row error below 5804/S since √32·1026<5804.
The true block norm is at most 18.5+6/S. Thus each
unnormalized F row has norm below 1.02(18.5+6/S)<19.
For an image, the eight weight errors together cost
at most 8·19/(.97 S) in vector norm. This gives total
error below 5961/S. The true and fitted norms are below
18.501 and 11.901 for the two block types, using the
existing fit tests at 18.5 and 11.9.

For nⱼ=1900,3800,7600 set

    D₀(t,b,z) = Σⱼ (1+t)nⱼ ρʲ (bt)^(3−j)/S + 12 b² t³ z/S,
    D = (.000300·12/2²⁰)ρ² + (7600/2³⁸+7600/S)ρ³
        + αD₀(2.191,18.501,5804) + 8D₀(.787,11.901,5961).

These terms restore the first fitted row, tensor truncations,
mode errors and row replacements. The [rational checks](check_rowwise_grid.py)
give √(A max Jᵢ) + D/.568 < 0.000032149082 and
base³(α + 0.000032149082) < η³.

## Terminal factor and adjacent correlations

For the [polygon argument](fine_trace.md#a-polygon-for-the-linear-slots)
the terminal bound needs the product of the three local
f factors times the normalized parent. By arithmetic and
geometric means it is at least the geometric mean of the
three values fᵢ³ hᵢ. The [verifier](check_third_trace.cpp)
checks that the minimum of these, rounded down to millionths,
is 541535. The same [initial contraction](check_trace_frame.py)
is below 120.774018.

The [linked check](check_tight_frame.py) uses the [same maps
and proof](fine_trace.md#an-adjacent-correlation-bound) with
96 angular sectors instead of 40 and vertex scale 100.
All 14,155,776 comparisons pass at 1.2029. The base and
linked nonnegative integer coordinates are below 1,100,000
and 3,300,000. Even multiplying each 64-term dot product
by 12029 stays below 2⁶³. Therefore, for c≥6,

    R(1±2^c)^c ≤ 1.2029 (120.774018/.541535)^(1/3) η^c
               < 7.2948 η^c.

The [list cutoffs](finite18.md) use rational logarithm
intervals. They need no assumption of sharpness at C−1.

## Reproduction

Repeat the [grid run](quartic_grid.md#reproduction) with
the same candidate and saved residual, keeping Python
assertions enabled. Then run

```sh
python3 -B check_trace_frame.py /tmp/mesh208.bin --endpoint208
python3 -B check_tight_frame.py /tmp/mesh208.bin
python3 -B check_rowwise_grid.py
python3 -B check_joint_sample.py /tmp/mesh208.bin "$work/residual.bin"
```
