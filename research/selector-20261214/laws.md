# Counting full affine laws

The [onset histogram](histogram.md) distinguishes K and T. It can
also count monic degree-d pivots by the entire tuple

    (K, T, R, β, degree of least divisor, degree of greatest divisor).

The optimum price is Rk+β from K onwards. Both divisor degrees here
describe the final set from T onwards. They refer to omitted divisors
in the [restricted stage model](stages.md). The field has odd prime
power size Q, supplied by the caller.

For example, at Q=9, d=4, s=2 the cells (3,3,2,−5,0,0) and
(3,3,2,−5,0,1) have counts 160 and 8. Although their price laws
and onsets agree, the latter pivots have another eventual minimizer.

## One more statistic

Accumulate A=Σ_{s<i≤J} r_i. For a subtree of height h count just
the indices through h. When joining children, add both A values
and, if h>s, the new top rank. Indeed different children have
disjoint images up to h−1. When Frobenius exchanges the children,
both contribute to A even though there is only one pattern choice.
At height zero A=0. Scale A by the odd-component orbit length and
add over distinct odd components. A positive zero multiplicity adds
max(0,J−s) since s≥ceil(log₂ d). This adds at most dJ+1 possibilities
per state, retaining a polynomial operation bound. For queries only
about (K,T), the implementation skips this refinement.

Let b=max(J,s). For sufficiently large k, the uncapped intermediate
sum is A+(k−b−1)R. For an eventual grid pivot the intercept is

    β = A−(b+1)R.

For every other pivot the no-omission formula applies in the tail.
Only the last anchors remain capped. These already have rank R.
The terminal charge adds one, giving

    β = 1+A−(b+1)R − Σ_{j≥1} max(0,R−2^j).

This sum is finite. These derivations identify the final affine
line, so the [exact onset](exact_depth.md) ensures it holds all
the way back to K. The calculation also works when s exceeds J.

For an eventual grid pivot both extremal degrees are d. Otherwise
the least divisor is 1. The greatest has positive degree exactly
when R=2 and the dyadic block has maximum multiplicity one. In this
case its degree equals the degree of that block, by the
[full-set theorem](full.md).

## Verification

Run `node check_laws.cjs` and `node check_histogram.cjs` here.
The API `require("./stage_histogram.cjs").affineLaws(9n,4,2)`
returns a Map from comma-separated tuples to BigInt counts.
The area and intercept are computed with BigInt even for large starts.

The direct oracle prices every option, obtains slope and intercept
from the final two depths beyond the uniform bound, and checks
the extremal masks by inclusion. All 28,942 profiles across 34
histograms agree. Projecting onto (K,T) also reproduces the original
counts, including on (257,8,3), (27,8,6) and (9,6,10^12), with
538, 19 and 15 distinct full tuples respectively.
