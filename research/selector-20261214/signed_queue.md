# A signed matrix test for both exact endpoint sequences

For either sign in r=1±2^c, the same two small matrices can
encode the entire delayed word. The two rate tests differ by
one diagonal involution at the boundary. This note proves the
reduction, gives a rational pair of noncommuting matrices of
size 12 and bounds their products at **all** lengths. It leaves
the local comparison against the desired rate open. The
[positive parent](signed_parent.md) now passes uniformly.
For that candidate the difference comparison requires d≥7.

The [eight-change obstruction](exact_obstruction.md) assumes
a particular product of scalar weights. Here neither the product
nor the local test coefficients need have nonnegative entries.
We require positivity after contraction with each actual word.

## From the queue to local matrices

Write ε=0 for minus and ε=1 for plus. Store a word w of c bits,
oldest first, with value t in low-bit-first order. Use target

    T=s−t+ε·2^c,    −1≤s≤1.

Start at s=−ε and t=ε(2^c−1). This gives T=0, enough by
[max S_n ≤ 2 S_n(0)](reverse.md#reduction-to-four-upper-bounds).
As in the [third trace](third_trace.md#a-transfer-on-three-edges),
complement the second linear digit and conjugate that column
by coordinate exchange. If b is the oldest bit, choose i,k freely,
choose j by parity, and put

    2s' = s+1+k−b−i−j,      t' = floor(t/2)+2^(c−1)(k xor ε).

The even numerator lies between −3 and 3. Direct substitution
gives 2T'=T+1−i−j+rk. All exit states are allowed.

Use a finite linear ray grid as in the third trace, containing
both axes. Let T_bk sum the two branches at i=0,1 on local
arrays indexed by carry, unordered pair of linear rays and
three quadratic coefficients. This is M_(k−b) ⊗ (V_k/q)
in that gauge. Let A act on local arrays depending also on
w by summing T_bk on the two children with k xor ε appended.
This is the normalized one-step upper operator. It preserves
pointwise order on quadratic forms. A positive definite array
U satisfying AU ≤ λ U gives R(r) ≤ λ·base by induction using
ray interpolation of the exact sums and comparison at the
initial basis columns. Here base=l²q/2 as in the third trace.
The depth-zero comparison constant may depend on c.

Take any square matrices F₀,F₁ with F₁=J F₀ J, J²=I, and let
F_w be the ordered product from oldest to newest. J here acts
on the auxiliary matrix indices only. Replace each scalar
coefficient of a local array by a matrix H_z of this size. Put

    h_z(w) = tr(J^ε H_z F_w),
    B_b H = Σ_k T_bk (F_k H),     D_b = λ H F_b − B_b H.

Multiplication on the auxiliary indices commutes with the
local maps. Write w=P b W with |P|=d<c. For B_P compose the
oldest operator on the outside, with the empty product equal
to identity. Then, coefficient by coefficient,

    (A^d h)(w)         = tr(J^ε (B_P H) F_b F_W),
    ((λ−A) A^d h)(w)   = tr(J^ε (B_P D_b) F_W).

Indeed cycling the appended matrix to the left uses
F_(k xor ε) J^ε = J^ε F_k. Iterating proves the first formula.
Apply it to the one-step difference for the second, since no
appended bit has left the queue before step d+1. Thus it is
enough to check positive definiteness of the first trace and
positive semidefiniteness of the second, for both ε. In
particular h itself need not be positive when d>0.

## Uniform control of the remaining word

Use the [displayed integer matrices](check_queue_products.py)
divided by 10⁷, with J the diagonal of the listed signs.
These entries are fixed test data. The proof does not require
an estimate of the error of the numerical fit that suggested them.
Every product G=F_W has G₀₀>0. In the decomposition

    G/G₀₀ = [ 1    xᵀ       ]
            [ y    yxᵀ + E  ]

we have ‖y‖<Y=.25, ‖x‖<X=.26. For lengths 8,9,10,11 the
respective upper bounds for ‖E‖_F are .144,.099,.068,.046.
Any additional 4,8,11 bits can multiply these upper bounds
by .8,.163,.052 respectively. In particular the bound .144
holds at every length ≥8. For either twist at those lengths,

    tr(J^ε G)/G₀₀ ≥ 1−XY−√11 · .144 > .457.

For the proof, a product with normalized blocks as above
acts on the column (1,v) by normalizing the top coordinate,
giving the map

    f_G(v) = y + E v/(1+xᵀv).

At ‖v‖≤Y put δ=1−‖x‖Y. The denominator is at least δ, and
the derivative has operator norm at most ‖E‖_F/δ² by the
quotient rule. The derivative at zero is E. Products compose
the maps in order, provided the normalizing factors are positive.

The integer checker enumerates every word through length 11
and uses upward bounds on norms by integer square roots. For
each length-11 block it checks

    ‖y‖ + Y‖E‖_F/(1−Y‖x‖) < Y,
    ‖x‖ + X‖E‖_F/(1−X‖y‖) < X.

The first inequality and positive denominators allow prepending
11 bits indefinitely, starting from the remaining short word.
Transposition and appending 11 bits give the second bound.
Finally the derivative tests at lengths 4,8,11 and the chain
rule give the claimed decay by prepending blocks to the initial
word. The test on the trace uses Cauchy–Schwarz on the last
eleven diagonal entries.

## A finite sufficient comparison

For any one trace above write C for the matrix array to the
left of F_W, including the twist. For fixed local carry and
rays regard C as a block matrix of 2 by 2 quadratic forms.
A coefficient triple (a,b,c) denotes the form with diagonal
a,c and mixed entry b. Put K² equal to the sum of squared
Frobenius norms of all the blocks. Contracting against any
auxiliary matrix of Frobenius norm δ costs at most Kδ in
operator norm on the resulting form.

Choose L≥8. For |W|<2L test the needed lengths directly.
Otherwise write W=U M V with |U|=|V|=L. Allow M to be empty.
For n≥8 let e(n)=.144·.8^floor((n−8)/4), a bound valid for
every length at least n. The product formulas give

    ‖y_W−y_U‖ ≤ e(L)Y/(1−XY),     ‖x_W−x_V‖ ≤ e(L)X/(1−XY).

Thus F_W divided by its positive top entry differs from
(1,y_U) (1,x_V)ᵀ, using column concatenation, by at most

    δ_L = e(2L) + e(L)(X+Y+2XY)/(1−XY)

in Frobenius norm. Indeed the lower right outer product costs
at most X times the first error plus Y times the second.
For all U,V test the rank-one contraction above Kδ_L times
the identity. Together with the short tests this suffices
uniformly for every c>d in the desired range. Moreover if the
true normalized contractions have a uniform strictly positive
margin, this finite test eventually passes since δ_L tends to
zero and the local list is finite. The two outer words need
not be enumerated to the same depth in a sharper implementation.

This gives a specific remaining verification obligation. Find
H,d and λ with λ·base below R(31), and verify the two local
inequalities. The word bounds alone imply no such comparison.

## Reproduction

Run `python3 -B check_queue_products.py`. In addition to 4,095
products including the identity it checks 12,240 original
carry branches through c=8 and 1,922 trace identities for
arbitrary local matrices by comparing their coefficients.
The latter include both twists and all appended and remaining
words of lengths zero through four.
