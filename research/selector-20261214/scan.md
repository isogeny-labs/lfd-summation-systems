# The stage optimum from two rank profiles

The [stage theorem](stages.md) minimizes over divisors. Here we
compute the same optimum and the least minimizing divisor without
factoring p or constructing a flow network. The scan takes linear
time in the number of anchors **once the ranks are known**.

[Large depths](depth.md) need only a bounded number of power ranks
over a fixed odd finite field.

## Algorithm

Form the monic polynomials

    G=gcd(p,Z^N−1),     S=G/gcd(G,p/G),     F=p/S.

Since Z^N−1 is squarefree, S consists exactly of the grid factors
of multiplicity one in p. It suffices to square modulo p to compute
G. We call g dividing S the omitted divisor. The anchor range below
is h₀<h<N in increasing powers of two. Put

    m_h=N/(2h),     r_h=ρ_h(p),     f_h=ρ_h(F).

Recall that ρ_h(A) is the degree of the minimal polynomial of Z^h
modulo A, zero for A=1. If F=1 omit everything. Indeed any split
costs at least min(m_h,r_h) at each anchor by subadditivity of
ranks, and only g=p avoids the terminal shift. If S=1 there is
only g=1. In the remaining case every choice pays one at wrap.

Compute the no-omission price and one score per threshold j.

    P₀ = 1 + Σ_h min(2m_h, r_h),
    P(j) = 1 + Σ_{h<j} r_h + Σ_{h≥j} (m_h + min(2m_h, f_h)).

The minimum of these numbers is exact. Initialize the second score
with all anchors in its last sum and move one summand at a time.
When P₀ ties, return g=1. Otherwise take the latest minimizing j.
With μ_j the minimal polynomial of Z^j modulo F, return

    g_j = S / gcd(S, μ_j(Z^j)).

Compute the composition modulo S. This is a single polynomial
evaluation on a residue. No power up to N needs to be expanded.
The returned divisor divides every other minimizer.

## Proof

Use the [least common multiple description](cut.md) of the ranks.
At j the omitted factors in g_j have power images disjoint from
the spectrum of F. The remaining simple factors have images already
in that spectrum. Disjointness of the omitted and remaining images
persists at every finer h<j, since equality there would imply equality
after powering to j. Thus the sum of their two ranks is r_h. For
h≥j each retained simple image is still covered by F, so the rank
of the remaining part is f_h. These statements also hold with
multiplicities in F since the added factors are separable. Thus g_j
costs at most P(j). These divisors decrease by divisibility as j
increases.

Now take any minimizer beating P₀. At a given anchor write
a_h=ρ_h(g) and b_h=ρ_h(p/g). We have r_h≤a_h+b_h.
At some anchor the price is strictly below min(2m_h,r_h).
This requires a_h>m_h and b_h<m_h. Indeed if a_h≤m_h then
a_h+min(2m_h,b_h)≥min(2m_h,r_h), and when both ranks reach m_h
the price is at least 2m_h.

For every polynomial A we have ρ_h(A)≤2ρ_(2h)(A) by partitioning
powers into even and odd. Hence a_h>m_h persists at all coarser
anchors, while b_h<m_h persists at all finer ones. Let j be the
first anchor with a_j>m_j. At h<j the price is a_h+b_h≥r_h.
At h≥j the price is at least m_h+min(2m_h,f_h). The total is
therefore at least P(j), proving equality by the candidate bound.

Finally b_j<m_j, and equality forces b_j=f_j. Every retained
simple factor at j must therefore have image covered by F, so g_j
divides g. Each minimizer beating P₀ thus contains a minimizing
threshold divisor. Nesting proves the least-divisor assertion.
The reasoning applies even if the fixed part is inseparable.

## Verification

Run `python3 -B check_scan.py` and `python3 -B check_columns.py`.
The first checks both the price and the least divisor against
exhaustive search and minimum cut on 825 small cases and 120 random
mixed cases, including 181 ties. It also checks the strict interior
example, a 126-factor case and depth 256. The latter two compare
against the network without a subset search.

The second replays the selected representatives in the complete
certificate. Across 131 examples, replacing the ordinary lift by
the optimizer reduces 1,554 late shifts to 1,513, or 13,560 total
products to 13,519. The original full-column schedule used 15,154.
Only the specified late-stage transitions have been optimized.
