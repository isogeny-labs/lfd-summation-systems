# Forward minimal polynomials and backward divisor recovery

[DepthLaw](stage_depth.py) now computes the [scan](scan.md) and
[exact onset](exact_depth.md) using polynomial arithmetic alone.
The original power-basis solver remains an independent reference.

## Forward step

Let μ₀=p and let μ_i be the monic minimal polynomial of Z^(2^i)
modulo p. Split μ_i(Y)=A(Y²)+Y B(Y²), and set D=gcd(A,B) monic.
Then

    μ_(i+1)(X) = monic((A(X)² − X B(X)²) / D(X)),
    r_i − r_(i+1) = deg D.

Indeed h(X) annihilates the next element iff h(Y²) is divisible
by μ_i(Y). Write its cofactor U(Y²)+Y V(Y²). Vanishing of the odd
part says BU+AV=0, so (U,V) is a polynomial multiple of
(A/D,−B/D) by coprimality. This includes either part being zero.
The even part now gives precisely the ideal displayed above.
The two terms of the numerator have different degree parity when
both are nonzero, and the maximum degree is deg μ_i.

No separability assumption enters this identity. A single step
without loss does not certify stability. For instance 1 and 4 in
F17 give successive ranks 2,2,1. The first index with μ_i=X−1 is
exactly the first grid containing the whole pivot with multiplicities.

## Backward step

Given a polynomial T and the chain up to j, compute

    E_j = gcd(μ_j,T),
    E_i = gcd(μ_i,E_(i+1)(X²))     for i=j−1,...,0.

Then E₀=gcd(p,T(Z^(2^j))). In fact E_i is the gcd of μ_i with
T(X^(2^(j−i))). Substitution preserves a monic gcd by the divisibility
and Bézout identities. The extra factor constraint μ_(i+1)(X²)
is redundant because μ_i divides it. This also proves the formula
at zero and for repeated factors.

Use T=X−1 at j=k for the grid gcd. For the winning threshold j of
the scan, use the j-th minimal polynomial of the fixed part F as T.
Taking gcd of E₀ with S gives exactly the optional factors to keep
since S divides p. The implementation visits thresholds in descending
order, updating only for a strict saving.

With d=deg p and J as in [the depth bound](depth.md), at most
O(J+1) polynomial steps suffice per query, including initialization.
All have input and intermediate degrees at most 2d. This takes
O((J+1)d²) field operations with schoolbook arithmetic and Euclidean
division, counting field inverses as single operations. The chains
store O((J+1)d) coefficients. This excludes bit costs of integer
prices and field operations. For k>J only the bounded profile and
closed sums are needed for the price and least divisor. These bounds
concern the restricted stage model.

## Reproduction

Run the following in this directory with Python 3.

* `python3 -B check_polynomial.py` compares 3,073 minimal polynomials
  to first linear dependence and 18,438 pullbacks to modular evaluation.
* `python3 -B check_scan.py` compares both solvers with exhaustive
  and cut oracles, including a strict threshold, 126 optional factors
  and depth 256.
* `python3 -B check_depth.py` and `python3 -B check_exact_depth.py`
  exercise bounded and unbounded queries, onset and tie classification.
