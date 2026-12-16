# Retuned angular and boundary estimates at 129

At h=2 set T=119837/4829, δ=1+10⁻⁸ and η=24.81544485.
Using the [retuned 208-ray candidate](retuned208.md) we obtain

    κ(1) < η,
    R(2^c±1)^c < 4.077747 η^c                       for c≥6,
    δ R(2^c±1) < T < R(129)                        for c≥52380.

See the [individual comparisons](endpoint129.md) for the
lower bound at 129 and the remaining delays. This sufficient
cutoff makes no prediction about the ordering at delay 52379.

## Three angular inputs

Keep the gauges, α, base, S and ρ of the retuned test.
Use the [common angular comparison](affine_cells.md) with
λ=1200000, A=1/(17⁶·2²⁶) and the same eight arcs. For the
retuned candidate change the following bounds.

* Use the pivot threshold .700. The [rowwise loss](rowwise_grid.md#a-lower-bound-per-local-state)
  beyond the two tail costs is still below .0014. Hence
  p≥(7000−3·456−208−14)/10000=.541. The minimum of the
  products of each parent floor and the **same** row's
  cubed leading coordinate, rounded down to millionths,
  is 543300.
* Use 24 instead of 18.5 or 11.9 in the local norm tests.
  In the [restoration formula](rowwise_grid.md#restoring-truncation-errors)
  block zero still costs at most 5804/S. Each unnormalized
  row of F now has norm below 1.02(24+6/S)<24.5, so the
  image error is below (5804+8·24.5/.97)/S<6007/S.
  Thus 24.001 bounds true and fitted norms in both cases.
  The spectral tests depend only on the quadratic maps.

The [integer test](affine_cells.hpp) again checks 2,136,735,744
ratios. All Gram sizes, coefficient limits and truncation
allowances are unchanged. For this mesh the largest cyclic
sum before subdivision is −1323957. Here are the three
terms, reconstructed by [direct contraction and interpolation](check_affine_sample.py).

| Indices | State | Value before ceiling | Ceiling |
|---|---:|---:|---:|
| 7, 26, 25 | 46792 | −7107297947/16128 | −440680 |
| 26, 25, 7 | 46792 | −12573935407/32256 | −389816 |
| 25, 7, 26 | 33060 | −3979277501/8064 | −493461 |

The [subdivision](check_affine_cells.py) covers all 176 cyclic
cells in 634 nodes to depth 30 and places the maximum of
the envelope in (−1345767,−1345766]. The lower endpoint
fails at a corner of a subdivided cell. This is only a
limitation of the envelope. For the chosen homogeneous pair
use (a,b)=(2u+v,v) or (u,u+2v). These cover a≥b and b≥a
respectively for u,v≥0. The new sum is 2(u+v) on either
side, so each split halves the interval in b/(a+b).
The binomial coefficients of the original split acquire
factors 2^(4−j) on the left and 2^j on the right for
the final power j of v.

In the notation of the common angular comparison take
B=1345766/3−8, allowing eight units per placement.
For D₀ as in the restoration formula the [rational check](check_retuned_cells.py)
gives

    D = (.000300·12/2²⁰)ρ² + (7600/2³⁸+7600/S)ρ³
        + α D₀(2.191,24.001,5804) + 8 D₀(.787,24.001,6007)
      < .000000306163,
    |e|/p ≤ √(A λ²/(4B)) + D/.541 < .000022824336,
    base³ (α+.000022824336) < η³.

Here the ratio uses D before the displayed upward rounding.
The third trace comparison gives κ(1)<η and the same trace
bound with initial and terminal factors for individual delays.

## Retuned boundary estimates

Use the [joint column proof](offset_joint.md) on the retuned
208-ray polygon. The [frame check](check_trace_frame.py)
bounds the initial contraction by 120.809251.
For the [linear and adjacent tests](check_offset_linear.py)
take 96 sectors per half-square with vertex scale 40.
The 14,155,776 linear tests verify `RETUNED_BOUNDS`, whose
largest entry is 6887 in ten-thousandths. The same corners
give 14,155,776 adjacent comparisons for C at r=1.2029
and 28,311,552 four-term comparisons at s₀=1.185.
Since 3.26 s₀<4, the continuation induction still applies.

The first row coordinates before scaling have magnitude at
most 20000, so the scaled coordinates remain at most 800000
in magnitude. The bounds 450000, 1300000 and 49000 on
first factors, linked factors and monomials are unchanged.
All three tests fit signed 64-bit arithmetic since

    450000·1300000·64·max(3·49000+10000+1, 12029, 85·1185) < 2⁶³.

For the [quadratic test](check_offset_joint.py) the adjacent
ratios of g are in [1/(r s₀), r s₀] by multiplying the
separate bounds for C and fⱼ. With these endpoints, all
8192 choices pass at β=.568 on 24,754 final cones.
Hence for c≥6,

    R(1±2^c)^c ≤ 1.185·.568·‖K‖₂.

Combining the trace, terminal and boundary estimates gives

    ‖K‖₂³ < (120.809251/.543300) η^(3c),
    120.809251 (1.185·.568)³ < .543300·4.077747³.

The rational logarithm intervals verify

    52379 log(T/(δ η)) < log 4.077747 < 52380 log(T/(δ η)).

## Reproduction

Generate the [retuned candidate](retuned208.md#reproduction)
and keep Python assertions enabled. Use the same candidate
for all checks. The three-slot driver requires two fresh
output paths and skips the old mesh's separate grid maxima.

```sh
set -e
d=$(mktemp -d)
g++ -std=c++17 -O3 -march=native -mprefer-vector-width=512 -fopenmp -DTHREE_QUADRATICS -DRETUNED_208 check_third_trace.cpp -lgmpxx -lgmp -o "$d/grid"
OMP_NUM_THREADS=1 "$d/grid" /tmp/retuned.bin "$d/residual.bin" "$d/cells"
python3 -B check_retuned_cells.py /tmp/retuned.bin "$d/residual.bin" "$d/cells"
python3 -B check_trace_frame.py /tmp/retuned.bin --retuned208
python3 -B check_offset_linear.py /tmp/retuned.bin --retuned208
python3 -B check_offset_joint.py --retuned208
```

The SHA-256 digests for the raw residual and cell table are
`a05d01a743ed60f20c027929e7815648e596a9aaaf540c9613913ba250c91756`
and `6f651224f4277e479cbca4275876026f10207d218ffc248859fa812a5bd74e3f`.
