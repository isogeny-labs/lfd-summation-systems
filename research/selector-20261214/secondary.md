# A periodic second-order correction

Keep [the transfer notation](unweighted.md). In particular Q is a fixed
odd prime power, h=2^(v₂(Q²−1)−3), M=floor(d/2) and ε=d mod 2.
Set C(v)=C_ε(exp v). Define

    F(x)=x/(exp(x)−1),    y_n=log₂(n/(h log₂ n)),
    ψ(y)=Σ_{j∈ℤ} (F(2^(j−y))−[j<0]) − y,
    κ_n=h−1+h(y_n+ψ(y_n)),    κ=κ_M,    τ=κ/M.

Only large n and M are used. The function ψ is smooth, periodic
of period one and nonconstant. With the weighted absolute error D_d
at weight one, the following refinement holds as d increases:

    Q^(d/2) D_d(1) / b_M
        = C(τ) − κ C''(τ)/(2M²) + o_Q(C(τ)/κ).

In particular for h=1, equivalently Q equal to 3 or 5 modulo 8,

    V_d = Q^(−d/2) b_M μ_ε M / (2(κ_M + 1 + o_Q(1))).

Here V_d is total variation and μ_ε is the positive constant in the
[block average proof](unweighted.md). The additive one comes from
the curvature of the local partition ratios.

## The scale of the first difference

Let c_n=b_n−b_(n−1) as before, extended by zero for negative n.
We first prove n c_n/b_n=κ_n+o(1). Put v=h log₂(n)/n and let
u range over powers of two. The rectangle identity in the transfer
proof sums

    R_n(u)=u Σ_{j≥1} c_(n−ju)/b_n

with weights h for u>1 and 2h−1 for u=1. We may replace R_n(u)
by F(vu) with total absolute error o(1).

* For vu≤a with a small, both terms differ from one by O(vu)
  using the rectangle bounds and 0≤1−F(x)≤x. The dyadic sum
  is O(a).
* On a≤vu≤B with a,B fixed positive, the ratios in the transfer
  proof give c_(n−m)/b_n=v exp(−mv)(1+o(1)) uniformly for bounded
  mv. Thus the finite initial terms converge uniformly to those
  of vu Σ_{j≥1} exp(−jvu).
* For all m≥0 one has c_(n−m)/b_n≤C v exp(−c mv) for fixed
  positive C,c. For m≤n/2 use the global b ratio bound and the
  estimate for c_(n−m)/b_(n−m). Beyond n/2 use monotonicity and
  decrease c, with zero terms for m>n. This controls the preceding
  infinite sum uniformly and bounds the total tail vu>B by a
  dyadic sum of O(vu exp(−c vu)) for large B.

Taking the limits proves the replacement. Reindexing gives
Σ_{i≥0} F(v2^i)=y_n+ψ(y_n)+O(v). The extra h−1 unit colors
contribute h−1+o(1). The defining series for ψ and each derivative
converge locally uniformly by geometric decay on the left and
exponential decay on the right. Shifting the index gives periodicity.

## Nonconstancy with integer certificates

[check_secondary.cjs](check_secondary.cjs) certifies, with endpoints
in units of 2^(−64),

    9223621858501997936 ≤ 2^64 ψ(0)   ≤ 9223621858501998264,
    9223122214424754112 ≤ 2^64 ψ(1/2) ≤ 9223122214424754440.

In particular the difference exceeds 27·10^(−6). For reproducibility
sum j=−64 through 6 and use adjacent dyadic bounds for 1/√2 by
integer bisection. F decreases. At 0<x≤64 truncate the positive
series for 1/F at x^256/257!. All later term ratios are below
one half, so the omitted sum is at most that last term. Invert
the two rational bounds and round outwards. The omitted negative
tail has magnitude at most 2^(−64) by 1−F(x)≤x. For the positive
tail F(x)≤2x·2^(−x) for x≥64. Successive majorants at doubled
arguments at least halve, giving at most 256·2^(−64) in total.
The phases y_n tend to infinity with positive increments tending
to zero, so both phases occur as subsequential limits modulo one.

## Curvature in the transfer

Write η_M=sup_{m≥M/2}|m c_m/b_m−κ_m|, which tends to zero.
Bounded derivatives of ψ imply κ_(M−i)=κ+O_Q(i/M) for i≤M/2.
Let x=nτ. For 0≤n≤M/2 summing log(1−c_(M−i)/b_(M−i)) over
0≤i<n gives

    log(b_(M−n)/b_M) = −x − x²/(2κ)
        + O_Q((x²+x³)/κ² + xη_M/κ + xκ/M).

Indeed expanding 1/(M−i) to first order gives n(n−1)/(2M²)
in the sum. The κ variation costs O(n²/M²), the reciprocal
remainder costs O(κ n³/M³) and the squared log terms cost
O(nκ²/M²). The displayed bound absorbs replacing n(n−1) by n².
Both the actual log and the two-term approximation are at most
−c x for a fixed c>0. Thus replacing the ratio by
exp(−x)(1−x²/(2κ)) costs at most the displayed error plus
O(x⁴/κ²), all times O(exp(−c x)), by the mean value theorem and
the Taylor remainder for exp(−x²/(2κ)).

Use the [diagonal replacement](unweighted.md) at t=0. Its error
O_Q((κ/M)M^α) is o(C(τ)/κ) by [endpoint growth](endpoint.md).
Negative indices cost O(1), also negligible since α≥1. The tail
n>M/2 costs exponentially little in κ relative to C(τ), by the
global ratio bound and the same exponential tail estimate. For
the other terms, summing the errors against |A_(2n+ε)| costs
o(C(τ)/κ) because any fixed power of x is absorbed by decreasing
c, and C(cτ)≍C(τ). Changing n to n+ε/2 in the approximating
weight costs O_Q(τ C(τ)). We may therefore sum over both signs of
the parity series, restoring the bounded negative part. Absolute
convergence and termwise differentiation for small positive τ
give precisely C(τ)−κ C''(τ)/(2M²).

For h=1 the prefix discrepancy in [the block proof](unweighted.md)
is O_Q(1+log N). Apply summation by parts separately to the
exponential weight and to (n+ε/2)² exp(−τ(n+ε/2)). This yields

    C(τ)=μ_ε/τ+O_Q(log(1/τ)),
    C''(τ)=2μ_ε/τ³+O_Q(τ^(−2) log(1/τ)).

For the second error, integrate the absolute derivative of the
second weight against 1+log(2+n) and substitute x=τn. This avoids
differentiating an asymptotic error term. The relative correction
is −1/κ+o(1/κ), giving the claimed denominator.

## Reproduction

Run `node check_secondary.cjs`. In addition to the interval proof,
476 finite dyadic brackets are checked using independent coin-change
counts for h=1,2,4,8. For even u the sharper upper bound
u Σ c_(n−ju)≤2 b_(n−u/2) follows by taking the first u/2 positions
of each rectangle. None of these finite checks supplies an explicit
threshold for the asymptotic remainder.
