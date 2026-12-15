# Transfer to unweighted slope loss

Use [the signed diagonals and weighted error D_d](weighted.md)
and [the endpoint exponent α](endpoint.md). Fix an odd prime power
Q, put h=2^(v₂(Q²−1)−3), M=floor(d/2), ε=d mod 2, and let

    σ = h log₂(M)/M.

All statements below are as d tends to infinity.

**Theorem.** For any real sequence t=t_d≥0 tending to zero,

    (Q/exp(t))^(d/2) D_d(exp(t)) / b_M  ∼  C_ε(exp(t+σ)).

In particular the unweighted total variation error satisfies

    V_d ∼ ½ Q^(−d/2) b_M C_ε(exp(σ))
        ≍_Q Q^(−d/2) b_M (M/log M)^α.

This removes the polynomial slack in [the binary partition estimate](sharp_rate.md).
For Q equal to 3 or 5 modulo 8 we further obtain

    V_d ∼ (μ_ε/2) Q^(−d/2) b_M M/log₂ M

with a positive constant μ_ε on each parity. No analogous constant
is assumed for h>1.

## A local estimate for the binary coefficients

Put c_n=b_n−b_(n−1), extending both sequences by zero for negative
indices. Its generating function is (1−x)/P(x), so c_n counts
partitions into dyadic parts with k_0=2h−1 colors for ones and
k_i=h for each 2^i with i>0. The c_n are nondecreasing since
there is at least one unit color. The logarithmic derivative gives

    n c_n = Σ_{u=2^i≤n} k_i u Σ_{j≥1} c_(n−ju).

Rectangle bounds from monotonicity give

    b_n−u c_n ≤ b_(n−u) ≤ u Σ_{j≥1} c_(n−ju) ≤ b_(n−1).

Summing the upper estimate yields n c_n/b_n≤h log₂ n+O_h(1).
For the lower bound retain just u≤n/log n. The sum of k_i u
over these terms is O_h(n/log n), so the total subtraction in
units of b_n is bounded. Thus

    c_n/b_n = (h log₂ n+O_h(log log n))/n.

By summing log(1−c_n/b_n), uniformly for 0≤m≤B/σ at fixed B,

    b_(M−m)/b_M = exp(−mσ)(1+o(1)).

For all 0≤m≤M this ratio is at most C exp(−c mσ) with c>0.
Indeed apply the lower estimate for c_n/b_n on the last
min(m,floor(M/2)) indices.

## Replacing the coefficients in the diagonals

Write a_n=A_(2n+ε), with [A from the Laurent formula](weighted.md).
Set τ=t+σ. The endpoint theorem gives

    C_ε(exp τ) ≍ τ^(−α).

The negative n terms in the weighted diagonal sum and the limiting
Laurent norm cost O_Q(1) by the negative-index estimate in the
weighted theorem, taking any fixed upper weight strictly below Q.
For 0≤n≤M the diagonal has j=M−n. We replace b_(j−l) by b_j
throughout its signed sum. The absolute error in this replacement
before dividing by b_M is at most l c_M per coefficient, including
l>j, by monotonicity. The inequality ||x|−|y||≤|x−y| lets us apply
the same bound inside the absolute sum.

Here is the summability estimate needed to control this error.
For f from [the analytic factorization](sharp_rate.md), some U>1
and small v>0,

    Σ_{a≥0} exp(−va) |f_(a,l)| ≤ C U^(−l) v^(−α).

Indeed the coefficient of u^l in E has coefficient norm at radius
one bounded by C U^(−l), by analyticity on a larger bidisc.
Multiply by P(w²), whose norm at exp(−v) is O(v^(−α)) by the
infinite product estimate in [the endpoint proof](endpoint.md).
With v=max(t,1/M)/2 this implies

    Σ_{n=0}^M exp(−tn) |f_(2n+ε+r+2l,l)|
      ≤ C exp(v(ε+r+2l)) U^(−l) v^(−α).

The cutoff at M costs at most a factor exp(1). Summing over r≥1
and l≥0 with weights Q^(−r/2) l is bounded by C v^(−α) for all
large M. Hence the normalized replacement error is
O(σ v^(−α))=o(τ^(−α)), since τ/v=O_Q(log M).

After replacement the positive-index contribution is

    exp(−εt/2) Σ_{n=0}^M exp(−tn) (b_(M−n)/b_M) |a_n|.

For n≤B/τ the local coefficient estimate applies uniformly and
B/τ<M eventually. Replacing the ratio there by exp(−nσ) costs
o(τ^(−α)) at fixed B. Both tails past B/τ are bounded by
C exp(−c' B) τ^(−α) using the global ratio bound and the endpoint
estimate at a fixed positive multiple of τ. First let M increase,
then let B increase. Restoring the factor exp(−εσ/2)=1+o(1)
gives the theorem.

## A leading constant when h=1

Here B(z)=∏_{i≥0}(1−z^(2^i)) has coefficients t_n equal to
the sign (−1) raised to the binary digit sum of n, with t_n=0
for n<0. The endpoint proof writes a_n=Σ_j g_j t_(n−j) for an
analytic Laurent multiplier g. In particular L=Σ_j |j g_j| is
finite. For D=2^k put

    μ_(ε,k) = D^(−1) Σ_{0≤n<D} |Σ_{0≤n−j<D} g_j t_(n−j)|.

On every aligned block of D consecutive nonnegative integers the
input is the first block up to one common sign. Restricting each
convolution to inputs inside the same block therefore gives total
absolute value D μ_(ε,k). Removing the restriction changes that
sum by at most L since at most |j| positions cross a boundary for
shift j. The limsup and liminf of the prefix averages of |a_n|
are thus within L/D of μ_(ε,k) for every k. They agree, defining
μ_ε. Every aligned block sum differs from D μ_ε by at most 2L.
Decomposing an arbitrary prefix into dyadic blocks gives discrepancy
O_Q(1+log N) at length N. Abel summation yields

    C_ε(exp v) = μ_ε/v + O_Q(1+log(1/v))   as v decreases to zero.

The bounded negative part and parity factor do not affect this
estimate. Since α=1 here, the lower bound in the endpoint theorem
forces μ_ε>0.

## Finite verification

Run `node check_unweighted.cjs` in this directory. The test checks
20,480 partition coefficients, the rectangle inequalities, 3,600
finite diagonal replacement bounds and 16,284 aligned blocks with
two synthetic Laurent filters. It uses degree 48 as the finite
reference for differences of loss probabilities. These tests
neither compute the actual μ_ε nor certify asymptotic accuracy at
a particular degree.
