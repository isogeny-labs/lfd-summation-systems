# Unit certificates on arbitrarily long chains

Take a single input of X degree at most L=2^r, 1≤r<k. Assume it is
a unit in the grid algebra. Every base fibre then has a nonzero pivot.
The [balanced construction](balanced.md) can be modified to avoid
keeping all N bare columns, even when k>B+r.

## Upper bound

Choose 1≤b≤B+r. Keep the dense base columns at 0 through L. For each
i=0,b,2b,… below k put a=2^i and w=min(b,k−i). Keep dense columns at
a+[0,L), and one bare X column at ja for 1≤j<2^w. This costs at most

    M(L+1) + ceil(k/b) (ML + 2^b).

Use W_e and ordinary remainders as in [balanced.md](balanced.md).
The first anchor W₁ follows from W₀ by the same X step. At any anchor
a the available W_a has weight ≤B+r. Isolate it on each base fibre.
Generate the isolated W_(a+c) for 1≤c<L by consecutive X steps and
pivot corrections. Before each step c−1≤L−2 so the shifted leading
exponent a+c−1 has weight at most r. All other terms fit the dense
low columns.

Advance from W_(ja) to W_((j+1)a) for j=1,…,2^w−1 by multiplying
by X^a. The bare source has weight ≤w≤B+r. To cancel the shifted
remainder add the isolated W_(a+c) with coefficients from R_(ja)
on each fibre, exactly as in the [local recurrence](width.md).
The result is the next bare column with its low remainder. Each block
ends at the next anchor or the final wrap. From W_N obtain 1 by the
terminal span argument in the balanced construction. Scalar descent
uses the same fixed mask. At b=B+r this is O(ML(1+k/(B+r))).

## A depth obstruction for any mask

Take the single input X−2 over the rationals, with arbitrary base.
Let S be the distinct X labels in a mask admitting a proof of 1.
It contains 0 and 1. For each pair of edges u→u+h and v→v+h inside S
at the same bit shift h modulo N, take the integer row

    (e_(u+h) − e_u) − (e_(v+h) − e_v)

in the coordinates S. These rows must span e₁−e₀ over the rationals.
Otherwise there is a rational vector λ annihilating every row with
λ₀=0 and λ₁=1, by translation and rescaling. Evaluate each monomial
Y^t X^u at 2^(λ_u), extending linearly over the rationals. This
annihilates the input and every permitted product of an annihilated
row. Base shifts do nothing, and each X shift multiplies evaluations
by a common scalar because its edge differences agree. Distinct
monomials remain distinct under a shift, so every used edge lies
inside S. But 1 evaluates to 1.

Choose t independent rows and t columns giving a nonsingular minor
of full rank t with determinant δ. By Cramer's rule δ(e₁−e₀) is an
integer combination of the selected rows. Pair with the exponent
labels modulo N to get N dividing δ. Expanding the minor by rows
gives 2^t signed incidence minors, each 0 or ±1. Indeed, expand along
any row with at most one nonzero entry, or use zero row sums when
all have two. Thus 2^k≤|δ|≤2^t and |S|≥k+1.

This holds regardless of budget. Equality is attained using just
0,1,2,4,…,2^(k−1). Multiply X^a−2^a by X^a and add 2^a times the
same row to double a, ending with the nonzero constant 1−2^N.
Consequently the worst-case growth at fixed M,L is linear in k.

Run `python3 -B check_radix.py`. It checks 22 unit and nonunit cases
and exhausts all masks through size k+1 for X−3 at k=2,3 over F17.
The finite examples use a unit in that field. The determinant proof
above concerns characteristic zero.
