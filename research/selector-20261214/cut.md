# One directed cut chooses all stages

Use the exact [stage model](stages.md). Suppose the factor split is
given as p=F ∏ f_i, where the f_i are precisely the monic irreducible
grid factors of multiplicity one. F contains everything else, including
all copies of any repeated grid factor. Dropping i means f_i divides
the chosen terminal divisor g.

## Rank as weighted coverage

At each intermediate anchor h compute the minimal polynomial μ of
Z^h modulo F, with μ=1 if F=1. For each f_i the minimal polynomial
φ_i of the same power modulo f_i is irreducible, since the quotient
is a field. Group equal φ_i into one feature of weight deg φ_i.
Chinese remaindering makes the minimal polynomial of a product of
coprime factors the least common multiple of the individual ones.

Thus ρ_h(g) is the total weight of features touched by dropped
indices. The other rank ρ_h(p/g) is deg μ plus the total weight
touched by kept indices among features **not dividing μ**. This
accounts for collisions even if μ has repeated factors. Compute
each minimal polynomial by the first linear dependence among
successive powers, starting with 1.

## Directed network

Use a common vertex for each optional index. Source side means
dropped. For each h use fresh auxiliary vertices, with m=N/(2h).

* For each feature create a vertex a and add infinite arcs i→a
  from its members. Add a→x with capacity its weight to a shared
  stage vertex x, then x→sink of capacity m. If x is on the source
  side the price is m. Otherwise only touched features need pay.
* Add source→y of capacity 2m and y→sink of capacity deg μ. For
  each feature not dividing μ create a vertex b, add y→b with
  capacity its weight and infinite arcs b→i to its members.
  Placing y on the sink side pays 2m. Otherwise the baseline and
  weights touched by kept indices are paid.
* Charge the terminal indicator just once. If F≠1 use a unit arc
  source→sink. Otherwise use source→z of capacity one with infinite
  arcs z→i for all optional indices.

These gadgets independently minimize to the two truncated ranks and
the terminal indicator. No rank exceeds d, so the two truncation
capacities can be capped at d. Here k−start is the number of
doublings with h₀=2^start. Capacity d(k−start)+1 suffices for
infinite arcs because the schedule using all columns is cheaper.
Network size is O(d(k−start)) vertices and arcs. This count excludes
obtaining the factors and the minimal polynomials.

## Scalar extension

Splitting the grid does not lower the minimum. Over a splitting
field the optional vertices can be taken as individual roots.
The fixed minimal polynomial stays the same by invariance of
linear dependence under scalar extension. The Galois action permutes
vertices and features and preserves capacities. The least source side
of all minimum cuts is itself a minimum source side. Indeed after
maximum flow the source-reachable residual vertices form a minimum
cut and must lie inside every minimum source side, since no residual
arc crosses one outwards. This least side is invariant, so its
optional roots form a ground-field divisor. No separability of the
fixed part is required. Passing beyond the splitting field cannot
change the optional factors or ranks.

## Checks

Run `python3 -B check_cut.py`. The checker compares the price and
least minimizer against all 545 divisor choices over 275 small
pivots. With N=512, L=h₀=16 over F7681 take ζ=4055 of order 512,
F=(Z−1)² and optional roots ζ^i for i=1,…,7,16. Of 256 choices,
dropping exactly 1 through 7 uniquely achieves 23 shifts. Both
extremes cost 24. The repeated factor in F matters. A separate
126-factor case checks the chosen price by ranks without enumerating
subsets.
