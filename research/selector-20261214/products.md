# How many coordinate products does one certificate need?

The [width results](width.md) count columns. Here one coordinate
multiplication costs one and arbitrary linear combinations of available
rows are free. Scalars can depend on the instance. This is a derivation
length model. It excludes computing the scalars, storing the rows,
searching for a proof and writing the result.

Let L=2^r, 1≤r<k, a=k−r, M=2^B. Take **one** input q of X degree
at most L with nonzero specialization on every base fibre. It may
generate a proper ideal. Take any specified f in (q) supported in
the interval mask S_L with all base columns. Put T=B+r+1.

**Upper bound.** For any power of two S dividing M put R=M/S and

    C = R−1 + L(S−1).

One can derive f within this mask and budget in at most

    (a+2)L−1 + (3a+4)C

coordinate products. For M≥L use the power of two just below or equal
to √(M/L), otherwise take S=1. The bound is O((a+1)(√(ML)+L)).
The count has no 2^k term from stepping through the X grid.

**Lower bound.** Even allowing arbitrary width and degree, deriving
1 from a generic characteristic-zero unit q requires t products with

    t(t+1)/2 ≥ M(L+1)−1.

Thus for M≥L the upper and lower bounds for worst-case certificates
are within a factor O(k−r+1). A separate example below gives a
stronger lower bound when the target can vary.

## Two ways to share base products

Split the B base bits into two sets. The products of subsets of a set
of b bits give 2^b distinct translates of an available source, including
the empty product. Generating them takes 2^b−1 steps by appending one
new bit at a time. To sum 2^b arbitrary rows multiplied respectively by
the subset monomials, pair them across one bit v, forming A+vB in each
pair. Repeat on remaining bits. This also costs 2^b−1.

* Forward. From one row with X weight ≤r, produce up to L arbitrary
  base-function multiples. Share R translates, then combine S groups
  separately for each output. Cost at most C.
* Reverse. From L rows produce one sum of arbitrary base-function
  multiples. Form S translates of each row. Combine these freely in
  R groups and fold them into one result. Cost at most C.

In the reverse operation the sources below are differences of a bare
power and a remainder of X weight ≤r. The bare term may have X weight
r+1. Before any paid base step each bare term has at most B−1 appended
bits since the bit about to be used has yet to be appended. Remainder
terms have total weight at most B+r regardless of carries. This proves
strict source eligibility even for mixed rows.

## Construct the certificate

As in [balanced.md](balanced.md), take ordinary remainders R_e of X^e
on each fibre modulo q, zero on constant fibres. Put W_e=ρ(X^e−R_e),
where ρ imposes X^N=1. The input need not be monic. W₀ is a base
multiple of q supported on the constant fibres. A horizontal step is

    W_(e+1) = X W_e + C_e(Y) q,

since X R_e−R_(e+1) is a scalar multiple of q on each fibre.

First reach W_L from W₀ by L horizontal steps. For each of the a
anchors h=L,2L,…,N/2 build W_(h+j) for j=1,…,L−1 horizontally. The
last column is never a horizontal source. Its predecessor uses at
most r X bits, as do all earlier sources. Then double by

    W_(2h) = X^h W_h + Σ_{j<L} [X^j]R_h · W_(h+j).

The leading products cancel the shifted remainder. The remaining sum
of ordinary remainders is R_(2h), including the final step through N.
This uses one coordinate product and one reverse batch per anchor.
All raw products stay in S_L. In total there are L+aL X-coordinate
products so far.

Write R_f for the ordinary remainder of the reduced representative of
f modulo q, fibre by fibre. The intervals [0,L) and h+[0,L) partition
S_L. With the base coefficients of f, form f−R_f as a sum of W rows
using a+1 reverse batches.

Now U=W_N=1−R_N is a low row. On each nonconstant fibre solve

    H U ≡ R_f mod q,      deg H < deg q.

This is possible because gcd(q,U)=gcd(q,X^N−1) divides f there,
by ideal membership. Choose the unique solution reduced modulo q/gcd(q,U)
and use zero for constant fibres. For H=Σ H_j(Y) X^j obtain H_j U by
one forward batch. Starting with H_(L−1) U, repeatedly multiply by X,
add the next H_j U and subtract a base multiple of q to reduce. On
a degree-d fibre the raw degree is at most d, so a scalar multiple
suffices. Constant fibres stay zero. This uses L−1 more X products
and yields R_f. Add f−R_f to finish.

All q multiples can be prepared in advance. Their coefficients depend
only on the input and target. There are at most

    1 + L + a(L−1) + (L−1) ≤ (a+2)L

for initialization, horizontal steps and terminal reductions. Thus
a+2 forward batches on q suffice. Together with the U batch and
2a+1 reverse batches this gives the claimed count.

For a nonsplit base work over its finite splitting extension. Ordinary
remainders, correction scalars, the constant-fibre indicator and the
specified reduced solution H commute with Galois conjugation. The
unique interpolated base coefficients are therefore in the ground
field. The same product schedule works there without paying for
any separate fibre isolations.

## Why a generic input costs products

Divide every row of a successful derivation by the input unit. This
commutes with all coordinate products and scalar combinations. In
this unrestricted comparison the same script now builds q⁻¹ from 1.
At product i, at most i directions have been obtained. Choosing a
nonzero linear combination up to scale costs at most i−1 parameters.
A zero product can be removed. Choosing the final direction costs
at most t further parameters. For a fixed list of coordinate choices
these span at most t(t+1)/2 parameters in total. More explicitly,
choose a nonzero coefficient and normalize it to one at each step
and at the output. There are finitely many such charts and lists.
Each output is a rational function of the remaining parameters.

Inversion on projective units is rational with rational inverse by
inverting the multiplication matrix. Thus the projective family of
the reciprocals of the dense inputs has dimension M(L+1)−1. A finite
union of the lower-dimensional chart images cannot contain a generic
member, proving the bound. This argument allows arbitrary coefficients
in the proof and does not charge the computation of any of them.

For arbitrary specified targets an additional worst-case example is
q=1 and f generic in the entire supported space. The same parameter
count gives t(t+1)/2 ≥ M(a+1)L−1 without inversion. For M≥L this
narrows the worst-case gap for varying targets to O(√(a+1)). The
example says nothing about a fixed target of 1.

For the special case q=1, [the varying-target bound](targets.md)
closes the gap over both finite and infinite fields. It also gives a
separate shift lower bound for the generic fixed-target problem.

## Exact replay

Run `python3 -B check_products.py`. The 32 scripts include all bit
splits for five parameter triples, unit and proper cases, with
constant and varying-degree specializations. The proper examples have
local inputs proportional to 1, X^d or X^(d−1)(X−1) and targets
vanishing at X=1. Here H=R_f suffices. The checker computes free
coefficients separately and replays 6,328 paid products on actual
reduced rows, checking each source, product support and final target.
