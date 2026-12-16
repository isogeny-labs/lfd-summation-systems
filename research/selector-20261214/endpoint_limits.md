# A common limit for the two endpoint sequences

Use the [column products and rate R](reverse.md#reduction-to-four-upper-bounds)
at h=2. Write W_m(x)=‖A_x‖_F for an m-bit word, including
leading zeros, v_m=W_m² and q=2^m. Define the cyclic correlation

    C_m(t) = Σ_{i mod q} W_m(i) W_m(i−t).

**Theorem.** Both sequences R(2^c+1) and R(2^c−1) converge,
and their limits coincide. The common value is

    Λ = inf_{m≥1} ‖K_m‖₂^(1/m),
    K_m(y,x) = W_m(y) C_m(x−y) W_m(x).

Here the norm is the Euclidean operator norm. Each K_m is
positive semidefinite by the Gram representation of the
correlation. There is a two-sided finite approximation below.

More generally fix nonzero odd a and positive odd b with
gcd(a,b)=1. The same conclusion holds for

    R(1+2^c a/b)    and    R(1−2^c a/b).

The limit may depend on |a|/b. The proof uses **actual**
word sums at unbounded depths. It does not assume any
inequality for the eight-change weights. Its constants
depend on the fixed multiplier. The theorem alone does
not compare Λ with R(31) or prove a uniform gap when a,b
vary with c.

## An auxiliary matrix and finite bounds

Put L=|a|+2b, S={−L,…,L}. At each width m define a strictly
positive q by q matrix and its Perron root by

    H_m(y,x) = v_m(x) Σ_{τ∈S} C_m(x+(ay+τ)/b),
    h_m = ρ(H_m).

All arguments of C_m are taken modulo q, using the inverse
of b. Set d=floor((L+(b−1)/2)/b) and

    κ = 56^(−4) 6^(−d/2) / (2L+1).

Choose any even e≥2 with b dividing 2^e−1. Choose g≥3e so
G=2^g satisfies

    bG ≥ max(64b, 10L, 10(|a|+b)·2^(3e)).

The limit Λ(a/b) exists and for every m≥1 satisfies

    (κ h_m)^(1/(m+g)) ≤ Λ(a/b) ≤ h_m^(1/m).                    (1)

We will prove

    h_(m+n) ≤ h_m h_n,
    R(1+2^m a/b)^m ≤ h_m,
    R(1+2^(m+g) a/b)^(m+g) ≥ κ h_m.                            (2)

These imply convergence to inf h_m^(1/m) by subadditivity
of log h_m and squeezing. The h_m are bounded below by
one and above by h₁^m. A second use of the construction
will give the lower estimate in (1), which does not follow
just by letting m grow in (2).

## Upper estimates

An entry sums the weights W_m(I)W_m(J)v_m(x) for all τ
in S and data words satisfying

    ay+τ+b(x−I+J) = q s.                                        (3)

The exit carry s belongs to S since the absolute numerator
is at most L(q−1)+L. Split every (m+n)-bit word into its
low m and high n digits. Norm submultiplicativity bounds
its weight by the product of the two shorter weights.
Equation (3) for the low digits passes s to the high digits
as their incoming τ. Summing independently over every high
incoming carry therefore gives the entrywise inequality

    H_(m+n)(y+qY,x+qX) ≤ H_m(y,x) H_n(Y,X).

Monotonicity of the Perron root and the tensor product
formula prove the first inequality of (2).

For the actual multiplier 1+q a/b start at target zero
and measure targets in units of 1/b. At a row with target
ay+τ, (3) is the admissibility rule. The next target is
ax+s. Thus y is the previous x word, initially zero.
Splitting a length km sum into k rows and allowing the
incoming carries independently gives

    S_(km)(1+q a/b,0) ≤ (H_m^k 1)(0).

The [target bound](reverse.md#reduction-to-four-upper-bounds)
max_T S_n(r,T)≤2 S_n(r,0) removes the choice of initial
target in the rate. Taking roots gives the second inequality.

## Three facts about the two digit matrices

**Neighboring words.** Cyclic neighbors have Frobenius
norms within a factor √6. For j trailing ones the changing
suffixes have products X=A₀ A₁^j and Y=A₁ A₀^j.
Writing t=(−2)^j and h=(1−t)/3 gives

    X^(-1) Y = [ 2(h−1)/t   1 ]
               [    −1      0 ].

The diagonal entry has absolute value at most two. The
matrix and its inverse have Frobenius norm at most √6.
The common left prefix preserves this comparison.
At wraparound swapping coordinates conjugates the all-zero
word to the all-one word, so the norms are equal.

**Eight adjacent choices.** For any unit real row f and
unit real column z, in an aligned interval of eight g-bit
words at most two satisfy |f A_x z|<1/28. To see this,
first take g=3. For each triple of distinct words i,j,k
the [exact calculation](check_width3_guard.py) expresses
the form ‖z‖² as a linear combination with rational
coefficients α,β,γ of

    det(A_i z,A_j z), det(A_i z,A_k z), det(A_j z,A_k z).

Put U_i=αA_j+βA_k, U_j=−αA_i+γA_k, U_k=−βA_i−γA_j.
For all 56 triples the squared Frobenius norms of
U_i±U_j±U_k are at most 2725/16<14². With f' completing
f to a positively oriented orthonormal frame this gives

    1 = Σ_t (f A_t z)(f' U_t z) ≤ 14 max_t |f A_t z|.

Indeed the sum of the absolute second factors is bounded
using the corresponding choice of signs. To add a fixed
high prefix, note that the induced column-sum norm of a
length j product is at most 2^j, its Frobenius norm is at
most √2·2^j, and its absolute determinant is 2^j.
Its least singular value is therefore at least 1/√2.
This proves the claim with room to spare.

**A prescribed residue.** For each unit pair f,z and every residue
modulo b there is a choice of guard word B in that residue with

    0 ≤ B < 2^(3e),    |f A_B z| ≥ 1/28

for the same arbitrary unit vectors, using g digits for B.
Place the residue in the lowest e bits. Each of the next
two e-bit blocks is independently all zero or all one.
All four choices preserve the residue. Pad with high zeros.
For Q=2^e, l=(Q−1)/3, put P=A₀^e and F=A₁^e. Directly,

    P = [ 1  0 ]    F = [ Q  −l ]
        [−l  Q ]        [ 0   1 ],

    (P−F)² = 8l² Id,
    3(PF−FP) − l(P²−F²)/(Q+1) = 8l² J,    J(x,y)=(y,−x).

For unit vectors, if T is the largest absolute evaluation
on the four products, then |fz|≤T/(2l²) and
|fJz|≤5T/(6l²). Their squared sum is one, hence T≥l².
The fixed low and high words each lose at most √2 by the
least singular value estimate. The required bound follows.

For any previously accumulated matrix P₀ and next data
matrix F₀, use a largest column of P₀ and largest row of
F₀, normalized to unit length. A good guard then gives

    ‖F₀ A_guard P₀‖_F ≥ ‖F₀‖_F ‖P₀‖_F / 56.                   (4)

## Joining rows into a single stream

Take k rows contributing to H_m, with arbitrary incoming
values τ_i and x₀=0. Fix the first two rows to zero words
and zero incoming carries. Their only effect on the sum
is a fixed positive prefactor and reducing the free length
by two. In particular the k-th root of the total data
weight tends to h_m.

In each row let u_i be the centered residue of τ_i modulo b.
Replace I_i by I_i+(u_i−τ_i)/b modulo q. This preserves (3)
with u_i in place of τ_i and gives a new exit carry s_i in S.
The neighboring-word bound costs at most 6^(d/2) per row.
We now insert g digits after each data row except the last.
Write U_i,V_i,B_i for the guards on I,J,x respectively,
with B₀=0. We require

    a B_(i−1) + s_i + b(B_i−U_i+V_i) = G u_(i+1).                (5)

To verify the indexing, the actual multiplier is now
1+qG a/b. At the start of row i the scaled target is

    a(x_(i−1)+q B_(i−1)) + u_i.

After m digits this becomes a B_(i−1)+s_i+aG x_i.
The next g digits give a(x_i+qB_i)+u_(i+1) by (5).
The initial target is zero. The last row needs only
divisibility through its m digits.

Choose each B_i in the residue specified by

    a B_i ≡ G u_(i+2) − s_(i+1)  (mod b)

when the next guard is needed. For the last guard use
residue zero. All data are available before the choices,
and a is a unit modulo b. For the first equation (5) the
required congruence holds because s₁=u₂=B₀=0. Use the
prescribed-residue lemma to satisfy (4) for the x stream.

The required difference Δ=U_i−V_i is now integral, with

    |Δ| ≤ (1+|a|/b)·2^(3e) + L/b + G/2 ≤ 7G/10.

The interval of V_i with both guards in [0,G) contains
an aligned interval of eight, since it contains at least
15 consecutive integers. Of those eight choices at most
two fail (4) for J and at most four fail for I, since the
translated interval meets at most two aligned intervals.
Select one successful choice, breaking ties deterministically.
Proceed in increasing row order, so the accumulated matrices
in (4) are already known.

There are at most |S|^k data paths producing the same guarded
word triple. Given the incoming τ-list, one recovers every
original data word by undoing the shifts. The product of
the three estimates (4), with the last slot squared, loses
at most 56⁴ per seam. Consequently the sum at target zero
of length k(m+g)−g dominates κ^k times the total data weight.
Taking k-th roots proves the last inequality of (2).

## Joining columns to bound the limit from below

Take t independent columns of k data rows each, as above.
Fix the first two rows of each column to zero. We construct
one path of k rows of width N=t(m+g)−g for H_N.
Concatenate the data across each row, from low to high.
Use u_{ij},s_{ij} for the adjusted incoming and outgoing
carries of row i, column j. The incoming carry in H_N is
u_{i1}. Between columns j and j+1 impose

    a B_{i−1,j} + s_{ij} + b(B_{ij}−U_{ij}+V_{ij}) = G u_{i,j+1}.

This time the term B_{i−1,j} comes from the previous row
of the wide x word in (3). For each seam take B_{0,j}=0.
The first row condition holds by its zero data. Choose
B_{ij} in the residue specified by the equation one row
below it, using zero as the free residue at the bottom.
Use the same bounds and choices as in (5), processing
columns from low to high and rows from top to bottom.
The carry identity at each seam ensures (3) for the entire
wide row. In particular no assumption of independence of
the outgoing carries is needed for the constructed path.

There are at most |S|^(kt) preimages of each expanded path
recording the wide I,J,x words and incoming carry on every
row. There are at most kt applications of the joint guard bound. The k-th root
as k tends to infinity gives

    h_N ≥ κ^t h_m^t.

Taking N-th roots as t tends to infinity proves (1).
The ratio of the upper to lower estimate in (1) is at
most (h₁^g/κ)^(1/(m+g)), tending to one for fixed a,b.

## Sign symmetry and the exact sequences

Let P permute indices by x↦−x modulo q. Abbreviate the
matrices for a and −a by H₊ and H₋. Then H₋=P H₊.
Also H₋≤6 H₊P entrywise, since C_m is even, S is
symmetric and v_m(−x)=v_m(x−1)≤6v_m(x). The equality
uses the coordinate swap conjugating the two digit
matrices and hence preserving the weight under bitwise
complement. Thus H₋²≤6 H₊². Interchanging signs gives
the reverse inequality with the same factor. Their
m-th root limits agree.

For a=−1,b=1, the τ=0 contribution is the matrix
C_m(x−y)v_m(x), diagonally similar to K_m. Each of the
seven terms is bounded by 6^(3/2) times this contribution
by shifting one factor in C_m. Thus

    ‖K_m‖₂ ≤ h_m ≤ 7·6^(3/2) ‖K_m‖₂.

Finally the norms of K_m are submultiplicative. Split
into low m and high n digits. For each fixed low pair
y,x, bound the correlation by splitting its two words.
For each low word pair of difference x−y modulo q,
the high difference is X−Y plus a fixed integer offset.
The resulting high matrix has entries

    W_n(Y) C_n(X−Y+offset) W_n(X).

This is a cross Gram matrix of the same weighted translates
as K_n, with a common cyclic shift applied to one family.
Its norm is at most ‖K_n‖₂ by Cauchy–Schwarz. Summing with
the nonnegative low weights, the block norm is at most
K_m(y,x)‖K_n‖₂. Here nonnegative entrywise domination
implies norm domination by taking absolute values of test
vectors. Apply the block estimates to the vector of norms
of the input blocks. This proves

    ‖K_(m+n)‖₂ ≤ ‖K_m‖₂ ‖K_n‖₂,

giving the claimed infimum. Negating a slope preserves
R, so the negative branch also gives R(2^c−1).

The [block comparisons](endpoint_rows.md) give the sharper
estimates (‖K_m‖₂/28⁴)^(1/(m+3)) ≤ Λ ≤ ‖K_m‖₂^(1/m) for
the two exact sequences and a separate test uniform in w.

The [cyclic trace bounds](endpoint_traces.md) also approach
Λ from above and below. At each fixed trace order the digit
calculation uses a carry set independent of m.

## Reproduction and remaining comparison

Run these from this directory with Python 3.

```sh
python3 -B check_width3_guard.py
python3 -B check_row_joins.py
python3 -B check_row_products.py
python3 -B check_endpoint_traces.py
```

The [incidence check](check_width3_guard.py) uses determinants
and rational coefficients only. The [word test](check_row_joins.py)
checks 104 examples by reconstructing the whole target-zero
congruence and each entire row of the rectangular construction.
It checks the norm inequalities by squaring. The [product
test](check_row_products.py) brackets Frobenius norms by
integer multiples of 10^(−6). It verifies 599,184 carry
shifts, 127,008 tensor entries and 98,280 signed comparisons
on the stated small widths. The tests illustrate the
general proofs and do not estimate Λ to the precision
required for thirteenth place.

In particular a single upper certificate ‖K_m‖₂ < (3500/141)^m
would separate both **sufficiently late** exact sequences
from R(31). Conversely a lower bound in (1) exceeding
31029/1250 would put both sufficiently late sequences above
R(31). Neither comparison is asserted here. Neither one
by itself handles varying odd multipliers.
