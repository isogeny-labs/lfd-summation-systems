# How much space does a selector proof use?

This note follows [the saturation theorem](active.md). Write N = 2^k for the
distinguished chain size, B for the total number of other bits, M = 2^B,
and D = B+r+1 for 1 ≤ r < k. Count distinct reduced monomials over the
whole derivation. The operation model allows linear combinations and
coordinate products of rows whose weight is strictly below the budget.

## The full filtration still grows at the same exponential rate

The number of columns at budget T is

    F(n,T) = Σ_{j=0}^{min(n,T)} binom(n,j),    n=B+k.

For m equal blocks, B=(m−1)k, r=m−1 and k≥m≥2, the improved D is
at least n/2. Binomial symmetry gives 2^(n−1) ≤ F(n,D) ≤ 2^n.
For fixed m this has rate m in k. For m=2 the fraction tends to 1/2
by the central binomial estimate. For fixed m>2 it tends to 1 by
Chebyshev's inequality for a binomial variable with mean n/2 and
variance n/4. The improved degree alone gives no exponent reduction
for this choice of columns.

## A smaller set for the proof

For 1 ≤ d < N put h=floor(log₂ d) and define

    S_d = [0,d) ∪ ⋃_{i=0}^{k−1} (2^i + [0,d)) mod N,
    |S_d| = 2^(h+1) + (k−h−1)d.

The first intervals cover [0,2^(h+1)). Each later interval adds d
fresh indices, unless h=k−1 when the first part is already the full
grid. Equivalently e is in the set if e=0 or deleting its highest
set bit leaves a number below d. This also proves closure under deleting
any subset of bits. All intervals have integer endpoints.

For d=2^r the local recurrence in [the proof](README.md) uses only S_d.
Every remainder has degree below d, and each product shifts a remainder
by a single bit. The other shifted term is the next leading power in
the recurrence, including the wrap. The same set works for every pivot
of degree at most d. With all M base monomials this gives

    M |S_d| = 2^B (k−r+1) 2^r

columns, all of weight ≤D. For m equal blocks and fixed m the rate
is now m−1 in k. This counts a space for specific derivations, with
the base factor still exponential. It bounds neither the number of
field operations for solving a system nor the cost of producing every
row in the full filtration.

For example, take the input 1, k=4 and r=1. The full ideal contains
X^6 at weight two, but 6 is outside S₂. A certificate for an arbitrary
query may need extra columns.
