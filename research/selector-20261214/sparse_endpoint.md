# A sparse comparison for nearby endpoint rates

For h=2 the [sparse verifier](check_sparse_endpoint.cpp) gives

    248162440/10⁷ < R(1023) < 248162656/10⁷ < 248162788/10⁷ < R(129),
    R(129)  < 248163001/10⁷ < 248163505/10⁷ < R(1025) < 248163721/10⁷.

Thus R(129)−R(1023)>132/10⁷ and R(1025)−R(129)>504/10⁷.
This resolves both signs at [delay ten](endpoint129.md).
The unsampled angles are accounted for by interpolation
and the two arguments below.

## Materializing only one fine coordinate

Take the [folded column comparison](eighth_slope.md#symmetries)
at odd p, in coordinates (X,JY,Z). Below, X and Y denote
the two linear inputs **after** this change. Use the
[aligned meshes](sparse_knots.hpp) on the square of radius
m=1260. Reflect the half lists to give n=1792 fine rays
and b=192 coarse rays. Both lists include the two
coordinate axes at ticks m and 3m. The search for the coarse intervals
penalized fourth powers of scalar interpolation errors.
For the fine mesh it penalized weighted errors subject
to retaining all the coarse boundaries. Only the resulting
integer lists enter the verification.

For every folded target store a symmetric 2×2 matrix H
at each fine-by-coarse pair, and require that the b×b
overlap is symmetric under exchange of slots. Let D(X)
and C(X) be the vectors of homogeneous fine and coarse
interpolation weights, respectively, each supported on
at most two rays. Write E for the inclusion of coarse
knots among fine knots. With H extended bilinearly to
coefficient vectors, use

    F(X,Y) = H(D(X),C(Y)) + H(D(Y),C(X)) − H(E C(X),C(Y)).

This is symmetric and agrees with H on every stored pair.
All three terms are bilinear on every pair of fine cones
since each coarse interval is a union of fine intervals.
Consequently F is also the bilinear interpolation of the
full table of n×n fine vertex values. It needs only nb
stored matrices per folded target. The negative term is
used to construct the candidate. The inequalities are
checked on the resulting F.

Use the [same four branches](tenth_slope.md#integer-comparisons)
of B. Complementation reflects both meshes by index
negation and exchanges the quadratic diagonal entries
before substitution. Exchanging the slots preserves
the branch sum. Thus in both tests one representative
per target pair and one per unordered ray pair suffice.

* **Upper.** Check F positive definite and aF−10⁷ BF
  positive definite at all pairs of fine vertices.
  Apply [separate convexity of the exact child sums](eighth_slope.md#a-quadratic-form-on-the-entire-third-slot)
  at the transformed directions. Nonnegative interpolation
  in the induction uses the full fine vertex values.
  It requires no convexity of F. This gives R(p)≤a/10⁷.
* **Lower.** For each fine vertex (x,y) include the
  preimages (2x,x−y) and (y−x,2y). Retain one ray per
  direction up to nonzero scaling, giving 4342 rays.
  On each refined cone pair both F and BF are bilinear.
  Check F and 10⁷ BF−aF positive definite at each pair
  of refined rays. Each interior comparison is then a
  nonnegative linear combination of corner comparisons.
  The [column lower test](fifth_slope.md#two-close-candidates)
  gives R(p)≥a/10⁷.

Strict tests on a finite set persist under some sufficiently
small change in a in the stronger direction. This gives the
strict versions of both estimates.

## Search and verification

The search iterates on H at fine-by-coarse pairs. It caches
the second term minus the overlap when the second input is
the image of a coarse knot. In the lower search it then
estimates a correction for overestimating the child sum
by interpolation. At a new refined ray and each coarse
knot it compares the interpolated value with the direct
one and charges the positive part of the discrepancy to
both incident vertices. It adds these adjustments for
both coordinates, holding the first estimate for 24
iterations and refreshing for six final iterations.
Floating-point values are only used to propose H.
The final check rebuilds all interpolation weights
from integers and tests the overlap symmetry exactly.

Use [integer interpolation](eighth_slope.md#integer-interpolation)
on both grids, with both slots contributing a denominator
m. The following absolute bounds on entries include all
partial sums. Put U=m² S with S the largest allowed
integer magnitude in H.

| Test | S | Parent P | Child Q |
|---|---:|---:|---:|
| Upper | 4·10⁹ | 3U | 432U |
| Lower | 10⁹ | 12U | 768U |

Indeed the sums of the interpolation numerators are at
most m and 3m for the upper parent and its images, and
2m and 4m for the lower test. Count three bilinear terms,
four child branches and a quadratic substitution with
absolute row sum at most four. All entries fit within
2⁶² in magnitude. The signed difference aP−10⁷ Q or
its negative fits within 2⁸⁵ using a≤260000000.
Divide by 2²⁴ toward zero and subtract two on each diagonal.
This pays for the symmetric truncation error by its maximum
absolute row sum. The determinant products fit signed
128-bit integers. The independent [audit](check_sparse_audit.py)
rebuilds 36,804 stencils by determinants and checks
179,712 scalar branch evaluations on small examples
against an unfolded dense table.

Each worker keeps a passing bound and weakens it only
if needed, using a search between a failing and a passing
integer. Earlier comparisons remain valid by monotonicity
of the exact inequality since P is positive definite.
No monotonicity of a rounded test or optimality of the
returned numerator is required.

## Reproduction

| Mode | p | Ordinary iterations | Additional corrected iterations | Checked pairs | Bound on R |
|---|---:|---:|---:|---:|---|
| Sample upper | 15 | 72 | 0 | 12,852,224 | <24.8526614 |
| Sample lower | 3 | 64 | 30 | 18,857,306 | >24.9729734 |
| Upper | 129 | 72 | 0 | 104,424,320 | <24.8163001 |
| Lower | 129 | 72 | 30 | 612,862,445 | >24.8162788 |
| Upper | 1023 | 80 | 0 | 822,542,336 | <24.8162656 |
| Lower | 1025 | 72 | 30 | 4,836,898,989 | >24.8163505 |
| Upper | 1025 | 80 | 0 | 824,148,864 | <24.8163721 |
| Lower | 1023 | 80 | 30 | 4,827,470,336 | >24.8162440 |

```sh
set -e
python3 -B check_sparse_audit.py
g++ -std=c++17 -O3 -ffp-contract=off -march=native -mprefer-vector-width=512 -fopenmp check_sparse_endpoint.cpp -o /tmp/sparse
OMP_NUM_THREADS=1 /tmp/sparse --sample
OMP_NUM_THREADS=1 /tmp/sparse --upper129
OMP_NUM_THREADS=2 /tmp/sparse --upper1023
OMP_NUM_THREADS=2 /tmp/sparse --lower129
OMP_NUM_THREADS=4 /tmp/sparse --lower1025
OMP_NUM_THREADS=3 /tmp/sparse --upper1025
OMP_NUM_THREADS=4 /tmp/sparse --lower1023
```

The upper test at 1023 first ran in a separate driver.
The two implementations use identical half lists, scale,
branch formulas, comparison and iteration count. The
[mesh and branch audit](check_sparse_audit.py) also checks
the integer bounds at the largest target.
