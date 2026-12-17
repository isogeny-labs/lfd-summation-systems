# Linear width for balanced chains

Keep [the notation and product rule](width.md), including 1≤L≤2^(r+1)−2.
Suppose B+r≥k. On **every** base fibre require a nonzero pivot of
**global** X degree at most L. Different pivots are allowed.
In particular this holds for the all-nonvanishing single-input setting
of [the summation proof](README.md), with L=2^(m−1) and B=(m−1)k.

Allow all M base columns at each X exponent 0 through L, and allow the
single bare column X^j at each remaining exponent j<N. This costs

    M(L+1) + N−L−1.

For budget T≥D add visible input terms and query terms of weight ≤T,
including all prefixes formed by deleting base bits in a fixed order.
This adds at most B columns per term, since the bare column is already
present. For low-degree inputs and the query 1 no additions are needed.

**Claim.** The restricted closure equals the intersection of the visible
ideal with this space. This gives linear width in M for fixed L when
B≥k. In the m=5, k=16 example the new width is 17·2^64+65519, compared
with 208·2^64 for the interval construction.

## Proof

Work over the base splitting field. For each α normalize the pivot
specialization q_α to be monic. Write R_e for the base-dependent
ordinary remainder of X^e modulo q_α, defined to be zero on constant
pivots. Pivots can be isolated with base products since all their terms
fit the dense columns and have weight ≤B+r. Define

    W_e = ρ(X^e − R_e)         for 0≤e≤N.

The key is to keep the leading X term common across the entire base.
W₀ is the sum of the indicators of constant-pivot fibres, already
available. Given W_e for e<N, multiply by X. The bare exponent
weighs at most k≤B+r and every remainder weighs at most B+r.
The raw result fits the bare next column and the dense columns up
to L. Add the isolated rows with coefficients given by

    X R_e(α) − R_(e+1)(α) = c_α q_α.

These are scalar multiples since multiplication by X raises ordinary
degree by at most one. The difference is zero on constant pivots.
This proves the recurrence including the final wrap.

W_N = 1−R_N lies entirely in the dense low columns. Isolate it on each
nonconstant fibre by base multiplication. Repeatedly multiply by X
and reduce by the isolated pivot. The reduced sources have degree below
deg q_α, so each source weighs ≤B+r and each raw product fits. This
produces the terminal Bézout span of [the local proof](README.md).
Consequently every W_j can be corrected to X^j−π(X^j), with π the
fibrewise remainder modulo gcd(q_α,X^N−1). The difference of the two
remainders is a low multiple of that gcd. Constants require no change.

Append base bits to each bare correction along the included prefix
path. The projected part commutes with base multiplication and stays
low. Every proper prefix weighs <T. This gives f−π(f) for every
allowed f. Subtract from visible inputs to obtain their projections.
Propagate these by base bits and by **X alone**, subtracting the
available corrections for products of low rows. No higher X shift
is needed because these coordinates generate the algebra. This
proves the claim by linearity. Descent is as in [the mask proof](width.md).

## Limits and a matching worst case

For a sole unit input, every allowed column is in the closure. With
linear combinations free, spanning the space costs exactly its
dimension minus one in coordinate products. Indeed until the current
span is closed some eligible product adds a new dimension. This count
does not include finding the products or performing linear algebra.

Even for the query 1, any monomial mask can require at least M(L+1)
columns in the worst case. Over the rationals take a single input
with constant term 1 and coefficient 1/(2M(L+1)) on every other
dense column. It is a unit by the triangle inequality on the complex
grid. All its columns must be admitted even to start. This lower bound
comes from dense input size. It gives no such obstruction for sparse
inputs. The linear bound also retains every bare X exponent and makes
no claim of sublinear work in N.

Run `python3 -B check_balanced.py` for 64 core masks and 64 with
additional terms. These use the elimination and evaluation checks
of [check_mask.py](check_mask.py) with varying degrees, constant
pivots and multiple inputs.
