# Two results

Work with the binary summation equation
$$
 f(x,y)=x^2y^2+cxy+c^2(x+y)^2+b=0
$$
for fixed nonzero $b,c$ in a finite binary field. Prescribe $a_0$ with $a_0^4+ca_0^2=b$ and $c^2a_0^2\ne b$, extending the initial field if necessary. A singleton is a binary linear subspace on which the only ordered zero is $(a_0,a_0)$. The binary span of $a_0$ is one example.

**Abundance theorem.** Starting with any finite singleton, there is an increasing sequence of field degrees such that at each sufficiently late step, in degree $n$, at least
$$
 2^{n^2/4-O(n^{1.96})}
$$
distinct singleton subspaces of dimension $n/2$ contain the previous space and have iterative Boolean solving degree
$$
 \Omega\big((n/\log n)^{1/3}\big).
$$
Each of these choices can be continued. They have full product span $P(U)=\langle xy:x,y\in U\rangle_{\mathbb F_2}=\mathbb F_{2^n}$ and maximal free sum dimension
$$
 \dim_{\mathbb F_2}\big(c^2\{x^2:x\in U\}\cap\{z^2+cz:z\in P(U)\}\big)=n/2 .
$$
We use the degree model and the hard seed construction of *Cube Root*. The cap allows linear combinations and repeated multiplication of lower-degree consequences by bits with Boolean reduction. The count is of embedded spaces, irrespective of bases and orders.

**Completion theorem.** Let $n=2m$, $M=2^m$, $q=M^2$, $F=\mathbb F_q$, and $H=\ker\operatorname{Tr}_{F/\mathbb F_2}$. Let $W\subset H$ be any singleton of binary dimension $a$. Choose $U$ uniformly from all $m$-spaces in $H$ containing $W$. Let $X$ count the additional unordered zeros in $U$, including any additional diagonal zero. Set
$$
 L=\left\lfloor\frac{m}{64(a+\lceil\sqrt m\rceil)}\right\rfloor .
$$
For $m\ge4096$ and $L\ge1$,
$$
 d_{\rm TV}(\mathcal L(X),\operatorname{Pois}(1))
 \le 2048\cdot 2^{a-m}+2^{-m/2}+\frac{4^L}{L!}. \tag{1}
$$
Here total variation is half the sum of the absolute differences of the masses. In particular for $a=o(m)$ the singleton probability tends to $e^{-1}$. The probability is conditional on containing $W$ and lying in $H$. The proof of this distributional result needs no solving-degree hypothesis.

# Why the parameter is one

The projective closure $C$ in $\mathbb P^1\times\mathbb P^1$ is smooth. Its affine partial derivatives are $cy,cx$ and the origin is absent. At $s=1/x=0$ its equation becomes
$$
 y^2+csy+c^2+c^2s^2y^2+bs^2=0.
$$
There is just the point $y=c$, with derivative $c^2$ in $s$. The other infinity is symmetric, and double infinity is absent. A smooth divisor of bidegree $(2,2)$ is geometrically irreducible here since disjoint components would have zero mutual intersection and therefore all be in the same ruling. By adjunction the genus is one. The function $x$ has a unique pole of order two by the displayed fiber at infinity.

On $C$ put $h=(xy+a_0^2+c(x+y))/c$. Substitution gives $h^2+h=x+y$. Thus the two absolute traces agree at every affine rational point. The cover
$$
 z^2+z=x
$$
is geometrically connected. A splitting over the geometric function field would require a function with just one simple pole, impossible on a genus-one curve by Riemann–Roch. The cover is étale wherever $x$ is regular, and at its pole we use $(z+h)^2+(z+h)=y$, with regular right hand side. Its smooth completion therefore has genus one by Riemann–Hurwitz.

Write $A$ for the number of ordered zeros in $H^2$. Each gives two points of the cover and no other affine points contribute. The two infinities contribute between zero and four rational points together. The Hasse–Weil bound gives
$$
 |2A-q|\le 2M+3. \tag{2}
$$
This trace calculation accounts for both coordinate restrictions at once.

# From pairs to distinct planes

In $H/W$ associate to each additional pair the span of its two classes. Dimension zero is impossible. Dimension one requires $x$, $y$ or $x+y$ in $W$, giving at most $12\cdot 2^a$ ordered pairs by intersecting lines with the irreducible affine quartic. This bound also includes the original diagonal when counting all pairs of rank below two.

Two rank-two pairs with the same plane differ by an affine map $P\mapsto BP+v$ with $B\in\mathrm{GL}_2(\mathbb F_2)$ and $v\in W^2$. The only such maps preserving the curve are the identity and coordinate interchange. Indeed preservation makes the transformed polynomial proportional to $f$. The top part $x^2y^2$ forces a permutation of the two axes, with proportionality factor one. After removing that permutation the linear coefficients $cv_2,cv_1$ force $v=0$.

Every other map allows at most 16 source points by plane Bézout. Consequently at most $96\cdot 2^{2a}$ ordered rank-two pairs can share their plane with a different unordered pair. If $N$ counts the distinct rank-two planes, then
$$
 0\le A-2N\le12\cdot 2^a+96\cdot 2^{2a}.
$$
Put $\lambda=4N/q$. By (2),
$$
 |\lambda-1|\le (2M+3+24\cdot2^a+192\cdot 2^{2a})/q. \tag{3}
$$
In particular $\lambda\le2$ under the hypotheses of (1), since $L\ge1$ implies $a\le m/64$.

For a specified $r$-space in $H/W$, $0\le r\le m-a$, counting independent lists gives containment probability in $U/W$
$$
 p_r=(2/M)^r\prod_{i=0}^{r-1}
 \frac{1-2^{i+a}/M}{1-2^{i+a+1}/M^2}.
$$
The product lies between $1-2^{r+a}/M$ and one by bounding the sum of the numerator deficits. Let $Z$ count distinct planes contained in $U/W$. A union bound over lines and exceptional pairs gives
$$
 \Pr(X\ne Z)\le 24\cdot 2^a/M+384\cdot 2^{2a}/q. \tag{4}
$$

# Dependent lists with growing seed dimension

We give the uniform version of the moment argument of *Effective*. For $1\le j\le L$ let $B_j=2^{2a+4j+6}$ and $C_j=2^{(2a+4j+16)(j+2)}$. Then
$$
 \left|\mathbb E\binom Zj-\lambda^j/j!\right|\le C_j/M. \tag{5}
$$

Choose a fixed ordered representative for each plane. In an ordered list of $j$ planes record each increase in the dimension of the accumulated span. Write $s$ for the number of two-dimensional increases and $t$ for the number of one-dimensional increases. The total rank is $2s+t\le2L\le m-a$.

* A two-dimensional increase has at most $2q$ choices since for each $x$ the equation in $y$ is nonzero of degree at most two.
* A one-dimensional increase puts one of $x,y,x+y$ in the preimage of the previous span. It gives at most $12\cdot 2^{a+2j}$ choices by the line bound.
* A zero increase puts both coordinates in that preimage, giving at most $2^{2a+4j}$ choices.

Thus a specified pattern has at most $B_j^j q^s$ lists, even permitting repetitions. For the full-rank lists the ordered contribution with weight $p_{2j}$ differs from $N^j(4/q)^j$ by at most
$$
 8^j 2^{2j+a}/M+3^j B_j^j4^j/q.
$$
The first term bounds the containment error and the second allows for all omitted lists, since those have $s\le j-1$. Lists with $t\ge1$ contribute at most $3^j B_j^j 4^j/M$ using $p_{2s+t}\le(2/M)^{2s+t}$.

For distinct deficient lists with $t=0$, consider the first zero increase after $\ell$ independent planes. The new representative must be
$$
 v+\sum_{i=1}^\ell B_i' P_i,\quad v\in W^2,\quad
 B_i'\in\operatorname{Mat}_{2\times2}(\mathbb F_2),
$$
where $P_i$ are the previously selected pairs. There are at most $2^{2a+4\ell}$ such patterns. All matrices zero is impossible, and a single invertible matrix with the rest zero repeats a plane.

If a matrix has rank one, fix the other pairs. The new point is confined to a line with at most four curve points. For each possible value the selected input is also confined to a line with at most four points. Otherwise choose two invertible matrices, corresponding to $P,Q$, and fix the remaining inputs. For each $Q$, the two curve conditions on $P$ have at most 16 intersections unless the quartics coincide. Two exceptional $Q$ would give a nontrivial translation symmetry, which we excluded. The single possible exception costs at most $2q$ choices of $P$. Thus there are at most $17(2q)^{\ell-1}$ choices for the prefix including the new point, per matrix and shift pattern.

Combining with all later steps gives at most $B_j^{j+1}q^{s-1}$ lists for each specified increment sequence. Their total weighted contribution is at most $3^j B_j^{j+1}4^j/q$. Summing these bounds proves (5), since even before dividing by $j!$ the sum is at most $4\cdot12^j B_j^{j+1}/M\le C_j/M$.

# Total variation

Let $Y$ have the Poisson law of mean $\lambda$. Its binomial moments are $\lambda^j/j!$. For $k<L$ approximate the indicator of $v=k$ on nonnegative integers by
$$
 \sum_{j=k}^{L-1}(-1)^{j-k}\binom jk\binom vj.
$$
The absolute error is at most $\binom Lk\binom vL$. Indeed it vanishes for $v<L$ and otherwise equals $\binom vk\binom{v-k-1}{L-1-k}$ by partial alternating summation. The mass at $v\ge L$ is bounded in expectation by the $L$-th binomial moment.

With $E=C_L/M$, the absolute differences at $k<L$ therefore sum to at most
$$
 (2^L-1)E+(2^L-1)(2\lambda^L/L!+E).
$$
The remaining sum is at most $2\lambda^L/L!+E$. Dividing by two gives
$$
 d_{\rm TV}(\mathcal L(Z),\mathcal L(Y))\le 2^LE+4^L/L!.
$$
Here $L\le\sqrt m/64$ and $L+2\le3L$, so
$$
 (2a+4L+16)(L+2)+L\le 6(a+\lceil\sqrt m\rceil)L+L\le m/2 .
$$
Thus $2^LE\le2^{-m/2}$. Two Poisson laws can be coupled by adding an independent Poisson increment to the smaller one, for a mismatch probability at most the difference of their means. Combining (3) and (4) with this coupling proves (1), using $2^{2a}/q\le 2^{a-m}$. $\square$

# Counting hard completions

We now use the degree results of *Cube Root* and the incidence rank argument of *Cyclic*. In the notation of this paper, $m$ is the field degree **before balancing**, not the digit length of the local construction. For previous degree $t$, take cap $D=2^t$, projective field size $Q=2^u$ with $u=128+t$, and width $w$ as in *Cube Root*, so $w=O(u)$ and $t\mid w$. Put
$$
 m=w(Q^3+Q^2+Q+1).
$$
The scalar step of that construction produces a singleton $W\subset\mathbb F_{2^m}$ containing the previous space, of iterative degree greater than $D$, with $a=\dim W\le t+2wk_0$. Here $k_0$ is the binary incidence rank. This step uses only the previous singleton and its ambient degree, so the field sizes are uniform in all earlier choices.

The carry matrix in *Cyclic* bounds the number of exponent patterns in a line indicator. For
$$
 A_*=\begin{pmatrix}6&1\\4&4\end{pmatrix},\qquad
 z=(1,5/4)^\top
$$
we have $A_*z=(29/4,9)^\top\le (29/4)z$. The initial carry is zero and there are at most four terminal choices. Hence the same monomial count gives
$$
 k_0\le 1+2\cdot4^u+4(29/4)^u.
$$
The strict inequality $(29/4)^{25}<2^{72}$ absorbs the factor $w^{1/25}$ when comparing $w(29/4)^u$ with $(w2^{3u})^{24/25}$. Thus $a=O(m^{24/25})$ uniformly.

Take $F=\mathbb F_{2^{2m}}$. Its absolute trace vanishes on $\mathbb F_{2^m}$ by the even extension degree, so $W\subset H$. The completion theorem applies for all sufficiently large $t$ with $L=\Omega(m^{1/25})$. The singleton fraction is
$$
 e^{-1}+O\!\left(\exp(-\Omega(m^{1/25}\log m))\right),
$$
by the factorial bound in (1).

Full product span costs a negligible additional probability. A nonzero binary functional $\ell$ on $F$ gives a nondegenerate pairing $\ell(xy)$. If it kills $P(U)$, the successive basis prefixes extending $W$ must be totally isotropic. At dimension $i$ the next vector lies in an orthogonal complement of size $2^{2m-i}$ among $2^{2m-1}-2^i$ possible choices in $H$ outside the prefix. This exposure is uniform by symmetry. A union bound over functionals gives failure probability at most
$$
 2^{2m}\prod_{i=a}^{m-1}2^{2-i}
 =2^{2m+2(m-a)-(m-a)(m+a-1)/2}=2^{-\Omega(m^2)}.
$$
If the full product span holds, $\{z^2+cz:z\in F\}=c^2H$ and $U\subset H$ imply maximal free sum dimension, since $\operatorname{Tr}(x^2)=\operatorname{Tr}(x)$.

The completions correspond to $(m-a)$-spaces in dimension $2m-1-a$. Already the graphs of linear maps from a fixed $(m-a)$-space to a fixed complementary space give $2^{(m-a)(m-1)}$ possibilities. A fraction $e^{-1}+o(1)$ of **all** completions has the joint properties. This yields at least
$$
 (e^{-1}+o(1))2^{(m-a)(m-1)}
 =2^{n^2/4-O(n^{1.96})},\qquad n=2m.
$$

Every completion retains the degree obstruction. Use compatible coordinates and set the additional input bits to zero. Every Boolean derivation restricts without an increase in degree, and recovering all individual bit equations would recover those on $W$. The extension-field coordinate rows restrict to the old rows and zeros in a compatible output basis. Invertible binary coordinate changes preserve this filtration. For a singleton the reduced Gröbner basis consists of the individual bit equations for every monomial order.

Since $n=O(D^3\log D)$ the stated lower bound follows. Earlier finite steps, if needed, can use the balancing extension of *Cube Root* until the estimates apply. Any choice of a successful completion can serve as the next seed. $\square$

# Scope

The probability in (1) refers to a uniform completion of a specified seed inside a specified hyperplane. The count does not imply positive density among all balanced subspaces or among all singleton instances. The sequence of degrees grows very rapidly. The abundance theorem depends on the preceding lower-bound manuscripts, which await independent review. The completion theorem stands separately.

# Reproducible checks

Run `verify_abundance.py` with Python 3.10 or newer and assertions enabled. Compare with `abundance-checks.txt`. The program uses polynomial-basis binary fields and checks the defining polynomials for irreducibility. It checks two trace-cover counts in each of degrees 8, 10, 12 and 16. At degree eight it also tests the pair list against exhaustive evaluation.

The following rows use integer bit patterns in the polynomial bases. The seed begins with $a_0$ and is extended greedily in increasing field-element order while preserving uniqueness. The last column counts singletons with full product span.

| Degree | $c$ | $a_0$ | $a$ | Completions | $X\ne Z$ | $X=0$ | Both |
|------:|----:|------:|----:|------------:|---------:|------:|-----:|
| 8 | 1 | 2 | 1 | 1395 | 433 | 494 | 426 |
| 8 | 1 | 2 | 2 | 155 | 59 | 71 | 60 |
| 8 | 32 | 1 | 1 | 1395 | 322 | 483 | 359 |
| 10 | 1 | 2 | 3 | 651 | 223 | 320 | 313 |

For each completion the checker counts extra unordered zeros directly, compares with weighted line and plane counts, and computes the product rank for singletons. The first three binomial moments of the distinct-plane count agree with the counts from dimensions of spans. The checker also tests 12,300 finite inversion identities, 384 moment inequalities and the carry exponent. The small fields test the counting identities outside the asymptotic regime. They do not certify the degree bound or convergence rate.
