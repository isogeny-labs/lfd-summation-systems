# A weighted error bound for long words

Use the matrices of `check_queue_products.py`. Write the product for word
$W$, divided by its positive $(0,0)$ entry, as
$$
\begin{pmatrix}1&x_W^T\\y_W&y_W x_W^T+E_W\end{pmatrix}.
$$
The endpoint bound $\|x_W\|_2<0.26$ for all lengths comes from the
11-letter induction in the [queue proof](signed_queue.md#uniform-control-of-the-remaining-word). Set $L=\mathtt{LEFT}/256$ and
$R=\mathtt{RIGHT}/256$ from `check_weighted_schur.py`. For every word of
length at least 12,
$$
b(W)=\|R^{-1} E_W L^{-1}\|_F < 1094/10^6.
$$

To reproduce the finite checks, run `python3 check_queue_products.py` and
`python3 check_weighted_schur.py`. The latter checks that $L,R$ are
symmetric, invertible and commute with the lower sign block $D$ of $J$.
Complementing every bit conjugates the product by $J$, preserving all the
norms below. Enumeration through depth 14 with first bit fixed at zero
gives strict upper bounds $1094,771,542$ in millionths for $b$ at
lengths $12,13,14$, respectively. The checks use integer arithmetic after
clearing denominators, rounding each scaled norm to the next integer.

For $W=ZP$ with $|P|=3$, set $d=1+x_Z^T y_P$. Direct block multiplication
and subtraction of $y_W x_W^T$ gives
$$
E_W^T=E_P^T(I-x_Z y_P^T/d)E_Z^T/d.
$$
For all such $P$, the checker verifies
$$
\|L^{-1} E_P^T L\|_{op} < 0.548,\quad \|L^{-1} E_P^T\|_{op} < 0.220,
\quad \|y_P^T L\|_2 < 0.335,\quad \|y_P\|_2 < 0.174.
$$
The first two use the Euclidean operator norm. For a rational
matrix $A/n$ and bound $t/1000$, the verifier checks positive
pivots of $(nt)^2 I-10^6 A^T A$ over the rationals.
Thus $d\ge h=1-0.26\cdot0.174>0$. In $L^{-1} E_W^T R^{-1}$ insert
$LL^{-1}$ immediately before $E_Z^T$. Using $\|AB\|_F\le\|A\|_{op}\|B\|_F$ and the
rank-one norm formula gives
$$
b(W)\le \frac{0.548 + 0.220\cdot 0.26\cdot 0.335/h}{h}\, b(Z)
\le 0.595\, b(Z).
$$
Removing the final triple repeatedly until reaching length 12, 13 or 14
proves the claim. More precisely each removal contributes a factor 0.595
to the bound for the corresponding base length.

By cyclicity of trace and Cauchy–Schwarz, for either twist $\epsilon$ and
any real $11\times11$ matrix $K$,
$$
|\mathrm{tr}(D^\epsilon K E_W)|
\le \|L K R\|_F\, b(W)
\le 0.001094\,\|L K R\|_F \qquad (|W|\ge 12).
$$
This controls only the Schur remainder. It does not control the two endpoint
terms. The weighted and unweighted estimates can be used together by
taking their minimum.

For integer $K$ with entries bounded in magnitude by $2^{36}$, the checked
absolute row sums of $L,R$ are below 11 and 18. Symmetry gives the same
column bounds. Hence all partial sums in computing
$\mathtt{LEFT}\,K\,\mathtt{RIGHT}$ have magnitude below
$11\cdot18\cdot256^2\cdot2^{36}<2^{60}$, and the squared Frobenius norm
is below $121\cdot2^{120}<2^{127}$. Use a wide type for squaring and
round the square root up before applying the rational factor
$1094/(256^2\cdot10^6)$.

The new bound can be worse for some matrices. Take $K=e_i e_j^T$ with
one-based coordinates. The length-at-least-ten bound used by the [signed
difference verifier](signed_difference.md#controlling-all-suffixes) costs $0.068$ for each such matrix. For lengths at
least 12, the weighted bound costs
$0.001094\,\|L e_i\|_2\|R e_j\|_2$. For $(i,j)=(1,10),(1,1),(7,2)$
these costs are approximately $0.00302933,0.02089210,0.09666563$,
respectively. Thus the last example favors the older bound.
