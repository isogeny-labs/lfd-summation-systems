# A common angular comparison for the three cyclic placements

**Theorem.** At h=2 let η=24.8162930378 and δ=1+10⁻⁸. Then

    κ(1) < η,
    δ R(1±2^c) < 206006/8301 < R(127)     for c≥49130.

The [lower comparison at 127](quartic_grid.md#a-sharper-lower-test)
is unchanged. We improve two upper estimates. The first
keeps the angles in both the parent and the residual. The
second [keeps the columns between consecutive rows](offset_joint.md).
These estimates do not imply failure at c=49129.

## A scalar inequality before taking angular maxima

Use the same [208-ray data](rowwise_grid.md), 65,208 local
states, three quadratic inputs and normalized parent p and
residual e. Normalize each changed input to x²+y²=1. Denote
the ordered triple of input directions by w, with cyclic
shift σ. Put

    A = 1/(17⁶·2²⁶),    λ = 1200000.

For local state i define the following functions of w.

* Kᵢ is the central term plus three times the first unary
  term in the [parent calculation](check_third_trace.cpp),
  after the original mode truncations. Its integer tensor
  K has scale S²=2¹⁰². Contract each quadratic dimension
  against (x²,24xy/17,y²).
* Set hᵢ=Kᵢ−(3bᵢ+tᵢ+14)/10000, using the two tail costs
  of the [rowwise bound](rowwise_grid.md#a-lower-bound-per-local-state).
  We keep the actual evaluation in place of the lower
  eigenvalue threshold.
* Mᵢ is the Frobenius norm of the array F after contracting
  the first basis row and all three quadratic inputs in the
  [grid calculation](quartic_grid.md#keeping-all-three-quadratic-inputs),
  before truncating the quartic coefficients. Let rᵢ=‖Zᵢ‖₂
  and put Xᵢ=Mᵢ² rᵢ⁴/A.

Fix any three states i,j,k. In cyclic sums use i at w,
j at σw and k at σ²w. The identical parent error estimate
gives p≥(hᵢ+hⱼ+hₖ)/3 and p≥.568. Write D for the
[uniform residual error](rowwise_grid.md#restoring-truncation-errors)
and d=max(0,|e|−D). For each placement d≤Mᵢ rⱼ rₖ.
Multiplying the three inequalities and taking the arithmetic
mean bound on the geometric mean gives

    d²/A ≤ (Xᵢ Xⱼ Xₖ)^(1/3) ≤ (Xᵢ+Xⱼ+Xₖ)/3.

This uses cyclicity of the exact scalars. The rounded
approximations need not be cyclic. Zero row norms are allowed.

We prove below that the cyclic sum of Xᵢ−λhᵢ is at most
−1358118+3·8. Thus for B=1358118/3−8=452698,

    d²/A ≤ λp−B ≤ λ²p²/(4B),

where the final inequality follows by squaring λp−2B.
In particular

    |e|/p ≤ √(A λ²/(4B)) + D/.568 < .000022452535.

The [rational checker](check_affine_rates.py) verifies
base³(α+.000022452535) < η³. By the same [positive
comparison](third_trace.md#a-signed-test-and-its-residual)
this bounds the third trace rate and hence κ(1).

## One signed polynomial per state

Write uᵢ=ceil(10⁶ rᵢ²)≤1000021. All coefficient truncations
below are toward zero. The [cell calculation](affine_cells.hpp)
uses the 125 integer quartic coefficients c from the
[grid verifier](quartic_grid.hpp) after division by 2⁹⁰.
These represent Mᵢ²/A with individual errors below one.
Replace c by trunc(c uᵢ²/10¹²). Since Mᵢ²≥0, the upward
rounding in uᵢ is safe before either truncation.

For the parent, truncate K/2⁷⁸ to obtain scale 2²⁴. For
each of its 27 entries with m middle indices, multiply by
λ(24/17)^m/2²⁴ and truncate to an integer. Subtract this
polynomial after multiplying by x²+y² in each slot to
reach degree four per slot. Add the constant
λ(3bᵢ+tᵢ+14)/10000 separately.

For unit inputs the absolute sums of the monomials in one
slot are bounded by 5/4 for the quartic, 3/2 for the
quadratic and 29/17 for the weighted quadratic. The first
bound uses the [quartic identity](quartic_grid.md#integer-grid-computation).
The other two use |xy|≤1/2. Thus the signed polynomial
plus the constant bounds Xᵢ−λhᵢ from above after adding

    (1+1.000021²)(5/4)³ + λ·2⁻²⁴(29/17)³ + (3/2)³ < 8.

## Simultaneous bounds on angular cells

Take the eight arcs between successive rays

    (1,0), (2,1), (1,1), (1,2), (0,1),
    (−1,2), (−1,1), (−2,1), (−1,0).

These cover directions up to sign. On each arc take
(x,y)=a v+b w′ with adjacent rays v,w′ and nonnegative
a,b, not both zero. Divide the polynomial by the product
of the three factors (x²+y²)² to restore unit inputs.
All five coefficients of each denominator factor in
a,b are positive.

For a triple of arcs the numerator and denominator have
125 coefficients each. For each monomial separately take
the ceiling of the numerator coefficient divided by its
denominator coefficient and add the integer constant above.
Keep the largest such value over all states. An endpoint
coefficient is shared with the adjacent arc, including
at the antipode, so only 32 indices per slot are needed.
The run checks 65,208·32³=2,136,735,744 ratios.

At fixed angles the normalized denominator monomials are
nonnegative weights summing to one. These weights depend
only on the angles and rotate with them. Thus we can
add the three cyclically rotated tables **before** taking
a bound over the cell. The largest sum of three stored
integers is −1326530. The [independent sample](check_affine_sample.py)
rebuilds its three terms from the candidate and the raw
residual by direct contractions and interpolation on
125 points per cell.

| Indices | State | Ceiling including constant |
|---|---:|---:|
| 6, 7, 25 | 9044 | −419886 |
| 7, 25, 6 | 23505 | −474812 |
| 25, 6, 7 | 9044 | −431832 |

### Refining the common upper bound

Let Q be the product denominator and N the polynomial
obtained by multiplying each cyclic sum by its corresponding
coefficient of Q. To show N/Q≤C with C=−1358118, check
nonnegative coefficients of C Q−N. If needed, split one
cone using (a,b)=(u+v,v) and (u,u+v), with u,v≥0.
Substitute by the binomial theorem and cycle the slot
to split. The [integer recursion](check_affine_cells.py)
covers all 176 triples up to cyclic rotation, visiting
1,616 nodes to depth 42. A corner satisfies 0≤C Q−N<Q,
so lowering C by one fails for this upper envelope.
That example gives no lower bound on the true residual.
Adding the three allowances of eight proves the claimed
cyclic inequality.

### Sizes

The original grid bounds cover K and c. The signed 128-bit
products for the row norm adjustment and for the weighted
parent are below 2⁷² and 2⁶⁵ respectively, using the checked
bound 2³⁰ on the truncated K entries. Each parent contribution
is smaller than 2²⁸, with at most eight lifts per coefficient.
The combined coefficients are checked in the signed 32-bit
range. Each one-slot substitution row has absolute sum at
most 750 and denominator at most 1500. All partial sums,
ceiling adjustments and constants fit in signed 64 bits since

    2³¹·750³ + 1500³ + 120·1590 < 2⁶⁰.

The subdivision and sample checks use arbitrary precision.

## Boundary factor and reproduction

The [joint column comparison](offset_joint.md) and
[initial and terminal bounds](rowwise_grid.md#terminal-factor-and-adjacent-correlations)
give, for c≥6,

    R(1±2^c)^c ≤ 1.188·.57361·‖K‖₂
               < 1.188·.57361·(120.774018/.541535)^(1/3) η^c
               < 4.132525 η^c.

Here K denotes the correlation matrix of the polygon
argument. The [new delay cutoffs](finite18.md) use rational
logarithm intervals at all three thresholds.

Reproduce the [rowwise checks](rowwise_grid.md#reproduction)
and [column comparisons](offset_joint.md#iteration) with
assertions enabled. Use the same mesh. The following grid
invocation also produces the two files for the additional
checks and can replace the earlier grid invocation.

```sh
g++ -std=c++17 -O3 -march=native -mprefer-vector-width=512 -fopenmp -DTHREE_QUADRATICS check_third_trace.cpp -lgmpxx -lgmp -o /tmp/grid208
work=$(mktemp -d)
OMP_NUM_THREADS=4 /tmp/grid208 /tmp/mesh208.bin "$work/residual.bin" "$work/cells"
python3 -B check_affine_cells.py "$work/cells"
python3 -B check_affine_sample.py /tmp/mesh208.bin "$work/residual.bin"
python3 -B check_affine_rates.py
```
