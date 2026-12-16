# Field-size polynomials for affine law counts

Fix d≥1, s≥ceil(log₂ d), and a pair of valuations

    a=v₂(Q−1),   b=v₂(Q+1)

realized by an odd prime power Q. Consider all odd prime powers with
these valuations. For each [joint law tuple](laws.md) its count of
monic pivots is a polynomial in Q with rational coefficients of
degree at most d. Only one tuple has degree d. Both the first two
coefficients and the entire polynomial can be recovered exactly.

For example, for Q equal to 3 modulo 8 and (d,s)=(3,2), exactly
Q(Q−1)² pivots have tuple (4,4,3,−9,0,0). The tuple (3,3,2,−5,0,0)
occurs 2(Q−3)² times. In particular a tuple absent at Q=3 can occur
elsewhere in the same valuation class.

## Polynomial dependence

Let a_m=v₂(Q^m−1). It is a for odd m and a+b−1+v₂(m) for even m.
All tree shapes, stabilizer swaps, degree limits, ranks and tags in
[the compressed recurrence](histogram.md) therefore depend on Q only
through a,b. The same holds for its area statistic. The number of
non-special odd-component orbits of degree m equals N_m(Q), where

    E_m(X)=(X^m−1)/2^a_m − Σ_{j|m, j<m} E_j(X),
    N_m(X)=E_m(X)/m − [m=1].

Choosing j occupied orbits contributes binom(N_m(X),j), interpreted
as a falling factorial divided by j!. This is still correct when
the actual field has fewer than j such orbits, since it evaluates
to zero. Its degree is mj and its leading coefficient is positive.
The chosen orbits cost at least mj dimensions. The zero and special
blocks have no X dependence. Every term therefore has degree at
most d. More precisely, the degree of a nonzero cell is the maximum
sum of occupied non-special orbit degrees in a pattern for that
cell, since the leading terms are positive.

Odd powers of any seed field size q have the same two valuations.
The d+1 distinct nodes q,q³,...,q^(2d+1) thus suffice for Lagrange
interpolation over the rationals. A nonzero cell cannot vanish at
every node, so the union of their supports suffices. The implementation
uses the product of all positive pairwise node differences as a common
denominator. Each signed Lagrange denominator divides it. The exact
degree bound is proved independently of the numerical checks.

## Leading law

Put f(r)=max(1,ceil(log₂ r)), and let

    B(r)=1−(s+1)r−Σ_{j≥1}max(0,r−2^j),    k=s+f(d).

Degree d requires that each occupied non-special orbit use exactly
its own degree. Thus each representative carries a single simple
label fixed by return Frobenius. No zero or dyadic-only factor is
present. Every rank is d and there are no optional factors. Hence
the unique leading tuple is (k,k,d,B(d),0,0). Its leading coefficient
is one by total mass X^d. In the argument below, a remaining generic
part of degree n contributes leading coefficient one, also for n=0.

## The coefficient of X^(d−1)

For non-leading cells exactly one dimension can be spent beyond
the sum of occupied non-special orbit degrees. Here are all possibilities.

* A single zero leaves every rank equal to d and stays in the leading
  cell. So does doubling a label in a rational non-special block.
* A single rational dyadic root of order 2^v, 0≤v≤a, has weight
  φ(2^v), with φ(1)=1. Put t=max(s+1,v). For d=1 it contributes
  to (t,t,1,−s−1,1,1). For d=2 it contributes to (k,t,2,B(2),0,1).
  For d≥3 the slope is d and k≥s+2, so this root changes neither
  the law nor the eventual minimizer.
* The only remaining possibility is a rational non-special odd
  component carrying two distinct dyadic labels. Their ratio has
  order 2^τ. The weight for τ≥1 is

      2^(τ−2) ([τ≤a]+[τ≤b]).

  Indeed there are 2^(a−1) φ(2^τ) unordered rational pairs for
  τ≤a. A non-rational pair must be conjugate over the quadratic
  field. A label ζ then has order 2^(a+τ) because its ratio to
  its conjugate is ζ^(1−Q). This gives φ(2^(a+τ))/2 pairs for
  τ≤b. Multiply both counts by the leading coefficient 2^(−a)
  for choosing the distinguished rational odd component. Excluding
  that component from the remaining generic choices changes no
  leading coefficient.

  This last case has ranks d up to index τ−1 and d−1 thereafter.
  Both onsets equal s+f(d−1) if τ≤s+1, or τ−1+f(d) otherwise.
  The slope is d−1, the intercept is B(d−1)+max(0,τ−s−1), and
  both divisor degrees are zero.

Sum weights when tuples coincide. The leading cell has the negative
of the sum of all other coefficients of X^(d−1), by total mass.
This is −2^a for d=1, −2^a−2^(max(a,b)−1) for d=2 and
−2^(max(a,b)−1) for d≥3. The implied exceptional probability
is O(1/Q) for fixed valuations. The constant cannot be uniform
over valuations. For d=1, Q=3^(2^j) with j≥1 has 2^(j+2)
dyadic linear roots, all outside the leading cell.

## Reproduction

Run `node check_field_polynomials.cjs` here. The test covers
84 models, 1,313 tuple polynomials, 240 nonzero first corrections
and 168 predictions at held-out field sizes. It checks both a larger
odd power and another member of the same valuation class outside
the seed's odd powers. Evaluation rejects a valuation mismatch.

The [module](field_polynomials.cjs) exposes `lawPolynomials(q,d,s)`,
`evaluate(model,Q)` and `firstCorrection(q,d,s)`. Supply field sizes as
BigInt odd prime powers and use safe integer degrees and starts. A
polynomial record has low-degree-first integer coefficients in
`num` with positive common denominator `den`. The prime power
assumption is the caller's responsibility.
