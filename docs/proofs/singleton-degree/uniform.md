# A uniform completion theorem

Let $F=\mathbb F_q$, where $q=M^2$ and $M=2^m$. Let $H$ be the kernel of the absolute trace to $\mathbb F_2$. Consider the binary summation polynomial
$$
 f(x,y)=x^2y^2+cxy+c^2(x+y)^2+b,\qquad b,c\in F^* .
$$
Suppose a binary $a$-space $W\subseteq H$ with $a\le m$ has just one ordered zero in $W^2$. By symmetry this is a diagonal pair $(a_0,a_0)$. Choose $U$ uniformly among binary $m$-spaces in $H$ containing $W$. Write $X$ for the number of **additional unordered zeros** in $U^2$, counting an additional diagonal pair once. Set $d=m-a$, the number of dimensions still to be filled.

**Theorem.** Uniformly in the field, coefficients and singleton seed,
$$
 d_{\rm TV}(\mathcal L(X),\operatorname{Pois}(1))\le C\,2^{-d}
$$
for an absolute constant $C$. In particular the completion probability for a singleton is $e^{-1}+O(2^{-d})$. For every fixed positive $d$ there are examples in arbitrarily large fields, even with fixed coefficients and root, where the total variation distance stays bounded away from zero.

The estimate improves the sublinear-seed condition of *Abundance* to $d\to\infty$. Its constant is large. The bounded-$d$ examples establish the threshold for a uniform limit. They do not establish sharpness of the exponential rate as $d$ grows.

# Geometric input

We recall the estimates of *Abundance*, Sections 2 and 3, to specify all uniformity requirements. We may take $m\ge2$, as the remaining case is trivial by enlarging $C$. Write $A$ for the number of ordered zeros in $H^2$. We have
$$
 |2A-q|\le2M+3.
$$
Indeed the smooth bidegree $(2,2)$ model has genus one. The affine partials are $cy,cx$, the origin is absent, and in the chart $s=1/x$ the only point at $s=0$ has $y=c$ and $s$-derivative $c^2$. The other infinity is symmetric and double infinity is absent. Disjoint components cannot give this bidegree by the intersection pairing, so the curve is geometrically irreducible. The function $x$ has one double pole. The identity $h^2+h=x+y$ for $h=(xy+a_0^2+c(x+y))/c$ gives equality of traces and changes the cover $z^2+z=x$ to $(z+h)^2+(z+h)=y$ at the pole of $x$. This étale double cover is geometrically connected since a splitting function would have a single simple pole. It has genus one by Riemann–Hurwitz. Hasse–Weil gives the estimate since its affine point count is $2A$ and up to four points lie over infinity.

Associate to a pair its span modulo $W$ in $H/W$. Let $\mathcal P$ consist of the distinct planes so obtained, and let $N=|\mathcal P|$. Fix one ordered representative per plane. Put
$$
 \lambda=4N/q,\qquad Z=\#\{P\in\mathcal P:P\subseteq U/W\}.
$$
Since $2N\le A\le q$, we have $\lambda\le2$. For a fixed $r$-space in the quotient the containment probability is zero if $r>d$, and otherwise it is
$$
 p_r=(2/M)^r\prod_{i=0}^{r-1}
 \frac{1-2^{i-d}}{1-2^{i+a+1}/M^2}
$$
by counting independent lists. Thus for every relevant $r$, extending $p_r$ by zero above $d$,
$$
 0\le(2/M)^r-p_r\le 2^{r-d}(2/M)^r. \tag{1}
$$
For $r\le d$ discard the denominators for a lower bound and sum the numerator deficits. For the upper bound each ratio is at most one.

There are at most $12\cdot 2^a$ ordered pairs of rank below two, since one of $x,y,x+y$ lies in $W$ and a line meets the irreducible quartic in at most four points. Distinct unordered pairs sharing a plane differ by a binary invertible two-by-two matrix and a shift in $W^2$. Only the identity and coordinate swap preserve the curve. The degree-four term forces a permutation of the axes, and the linear coefficients then force zero shift. Thus by Bézout at most $6\cdot 16\cdot 2^{2a}$ ordered rank-two pairs share their plane with another unordered pair. Applying the count to $A-2N$ and using a union bound with $p_1,p_2$ gives
$$
 \begin{aligned}
 |\lambda-1|&\le (2M+3+24\cdot 2^a+192\cdot 2^{2a})/q,\\
 \Pr(X\ne Z)&\le24\cdot 2^{-d}+384\cdot 2^{-2d}.
 \end{aligned} \tag{2}
$$
These errors sum to at most $1024\cdot 2^{-d}$. The original diagonal is the only rank-zero pair.

# Inversion using direct sums

Call a family of planes independent if its sum is direct. On a given outcome let $I_j$ count independent $j$-subsets of the contained planes, including $I_0=1$. Let $G$ be the event that the entire contained family is independent. Let $B_l$ count **unordered** independent $l$-sets of contained planes together with one distinguished additional contained plane meeting their sum nontrivially. This last plane must be distinct from the first $l$ planes.

We claim the pointwise inequality
$$
 1_{G^c}\sum_{j\ge0}2^j I_j\le\sum_{l\ge1}3^l B_l. \tag{3}
$$
On $G^c$, every independent set extends to an inclusion-maximal one among the contained planes. This maximal set omits some contained plane, and each omitted plane meets its sum by maximality. Thus every independent set is a subset of the first part of at least one witness counted on the right. The total weight of all subsets of an $l$-set is $3^l$. This argument only uses inclusion and finiteness.

Write
$$
 S=\sum_{j\ge0}2^j\left|\mathbb E I_j-\lambda^j/j!\right|,
 \qquad T=\sum_{l\ge1}3^l\mathbb E B_l .
$$
Then
$$
 d_{\rm TV}(\mathcal L(Z),\operatorname{Pois}(\lambda))\le S/2+T. \tag{4}
$$
Indeed on $G$ the $I_j$ are $\binom Zj$. Exact binomial inversion for the subprobabilities $\Pr(Z=k,G)$ uses $\mathbb E[I_j1_G]$ with coefficients $(-1)^{j-k}\binom jk$ for $j\ge k$. The corresponding series with $\lambda^j/j!$ gives the Poisson masses by absolute convergence. The absolute column sums are $2^j$. Replacing the restricted moments by $\mathbb E I_j$ therefore costs at most $T$ in the sum of absolute errors by (3). The comparison with the Poisson series costs $S$, and adding the discarded masses costs at most $T$ by the $j=0$ term of (3). This proves (4).

# The independent moments

Let $R_j$ be the number of ordered independent lists of $j$ planes in $\mathcal P$. For $j\ge1$,
$$
 N^j-R_j\le 4\cdot 2^a4^j(q/2)^{j-1}. \tag{5}
$$
Indeed at the first failure after $i$ independent entries, at least one of $x,y,x+y$ for the next representative lies in the preimage of their sum. This is a set of size $2^{a+2i}$. Thus there are at most $12\cdot 2^{a+2i}$ choices for this entry, including repetitions. Bound all other entries by $q/2$ choices each and use $12\sum_{i<j}4^i\le4\cdot4^j$.

Since $\mathbb E I_j=R_jp_{2j}/j!$, (1) and (5) give
$$
 0\le \lambda^j-j!\,\mathbb E I_j
 \le \lambda^j 4^j 2^{-d}+8\cdot 8^j 2^a/q
 \le 9\cdot 8^j 2^{-d}.
$$
This remains true for $2j>d$, where the containment probability vanishes. The zeroth moments agree, so
$$
 S\le9e^{16}2^{-d}. \tag{6}
$$

# One dependent extension

Split $B_l$ according as the extra plane increases dimension by one or by zero. In the first case there are at most $(q/2)^l$ ordered prefixes and $12\cdot 2^{a+2l}$ choices for the last plane by the line bound. Every witness has $l!$ orderings of its prefix. The contribution to $\mathbb E B_l$ is at most
$$
 \frac{(q/2)^l}{l!}\,12\cdot2^{a+2l}(2/M)^{2l+1}
 =24\cdot2^{-d}\frac{8^l}{l!}.
$$

For a zero increase the extra representative must be of the form
$$
 v+\sum_{i=1}^l D_i P_i,\qquad v\in W^2,\quad
 D_i\in\operatorname{Mat}_{2\times2}(\mathbb F_2),
$$
where $P_i$ are the ordered coordinate pairs chosen for the prefix. There are at most $2^{2a}16^l$ patterns. For each pattern at most $17(q/2)^{l-1}$ ordered prefixes qualify, by the following argument.

* Zero matrices throughout give no plane. One invertible matrix alone repeats a plane.
* If some $D_i$ has rank one, fix all the other pairs. The new point lies on a line, so has at most four choices. Each choice restricts $P_i$ to another line with at most four curve points.
* Otherwise choose two invertible matrices with inputs $P,Q$ and fix the other pairs. For fixed $Q$, the conditions on $P$ intersect the quartic with its invertible affine image. There are at most 16 choices unless the curves coincide. Coincidence for two distinct $Q$ would imply a nonzero translation symmetry. The one possible exceptional $Q$ allows at most $q/2$ choices of $P$ from the selected representatives. Thus the two inputs together have at most $17(q/2)$ choices.

The zero-increase contribution to $\mathbb E B_l$ is therefore at most
$$
 \frac{17(q/2)^{l-1}}{l!}\,2^{2a}16^l(2/M)^{2l}
 =34\cdot2^{-2d}\frac{32^l}{l!}.
$$
The factorial survives here because the extra plane is distinguished and the prefix is an unordered set of distinct planes. We conclude
$$
 T\le24e^{24}2^{-d}+34e^{96}2^{-2d}. \tag{7}
$$

Combine (2), (4), (6) and (7), coupling the Poisson means by an independent increment. For $m\ge2$ the distance to $\operatorname{Pois}(1)$ is at most
$$
 \min\{1,\ (1024+5e^{16}+24e^{24})2^{-d}+34e^{96}2^{-2d}\}.
$$
In particular $C=1024+5e^{16}+24e^{24}+\sqrt{34}\,e^{48}$ suffices by $\min(1,x^2)\le x$ for $x\ge0$. This constant covers $m=1$ as well. $\square$

# The boundary at a fixed number of remaining dimensions

Fix $\omega\in\mathbb F_4$ with $\omega^2+\omega=1$ and choose $s\in\mathbb F_{16}$ with $s^2+s=\omega$. Take $c=1$, $a_0=s$ and $b=s^4+s^2=\omega^2$. For $m\equiv2\bmod4$, let $K=\mathbb F_{2^m}\subset F$. Then $s^M=s+1$, since the fourth power interchanges the roots and $m/2$ is odd. In particular $s\notin K$, and
$$
 \operatorname{Tr}_{F/\mathbb F_2}(su)=\operatorname{Tr}_{K/\mathbb F_2}(u)
 \qquad (u\in K).
$$
The space $sK\cap H$ has dimension $m-1$ and contains $s$ since $m$ is even.

On $x=su$, $y=sv$, $u,v\in K$, the equation becomes
$$
 u^2v^2+1+s^{-2}\big(uv+(u+v)^2+1\big)=0 .
$$
The two coefficients $1,s^{-2}$ are independent over $K$. Thus $uv=1$ and $u+v=0$, forcing $u=v=1$. For each fixed $d\ge1$ and every such $m>d$ choose any $(m-d)$-space $W$ in $sK\cap H$ containing $s$. It is a singleton.

For any two cosets of $W$ with representatives $r,t\in F$, write $x=r+su$, $y=t+sv$ and enlarge the parameter sets to $u,v\in K$. The polynomial
$$
 g(u,v)=s^{-4}f(r+su,t+sv)
$$
and its coefficient conjugate under the $M$-th power both vanish at every solution over $K$. Each has geometrically irreducible closure of bidegree $(2,2)$, by the separate affine coordinate changes. They have the same leading coefficient one at $u^2v^2$ but distinct $uv$ coefficients $s^{-2}$ and $(s+1)^{-2}$. Hence their intersection number is $2\cdot2+2\cdot2=8$, bounding the number of ordered solutions in the two cosets by eight.

Every completion contains just $2^d$ cosets of $W$, so $X\le8\cdot4^d$ identically. The Poisson mass above this bound is a positive constant depending only on $d$. This proves the bounded-$d$ assertion. When $d=0$ a singleton seed already fills the completion, so $X=0$ deterministically. $\square$

# Hard singleton completions

In *Abundance*, Section 6, the seed for the near cube-root degree lower bound has $a=O(m^{24/25})$, with final degree $n=2m$. Thus the fraction of its trace-hyperplane completions that are singletons is
$$
 e^{-1}+O(2^{-m+a})=e^{-1}+O(2^{-n/2+O(n^{24/25})}).
$$
The same formula holds if full product span and maximal free sum dimension are required. Indeed a nonzero binary functional annihilating the products would force total isotropy for a nondegenerate pairing, giving failure probability at most
$$
 2^{2m+2(m-a)-(m-a)(m+a-1)/2}=2^{-\Omega(m^2)}
$$
by the successive basis count there. Full product span and containment in $H$ imply maximal free sum dimension. The degree obstruction persists by restriction to the seed. Consequently this sharpens the error on the fraction giving the joint properties, with the same count of at least $2^{n^2/4-O(n^{1.96})}$ choices along the nested sequence.

The degree application depends on the earlier manuscripts, which await independent review. The distribution theorem is independent of their solving-degree arguments. All sampling statements here condition on containment of the prescribed seed inside the absolute trace hyperplane. No claim about the typical solving degree of an unrestricted balanced space follows.

# Reproducible checks

Run `verify_uniform.py` with Python 3.10 or newer next to `verify_abundance.py` and compare the output with `uniform-checks.txt`. The program checks 22,352 integer comparisons for the two witness coefficients.

In field degree ten take $c=1$ and $a_0$ represented by the bit pattern 2 modulo the polynomial with bit pattern 0x409. The seed is the span of $a_0$. There are 247 distinct planes. The checker enumerates all 200,787 completions and verifies (3) on every dependent outcome. There are 24,547 such outcomes. The independent totals for sizes zero, one and two are 200,787, 160,797 and 29,336. Restricting to $G$ gives 176,240, 101,035 and 13,905. Inversion of the restricted totals recovers the counts for $Z=0,1,2$ on $G$, respectively 89,110, 73,225 and 13,905. Both types of witness occur.

The degree-twelve example uses the scaled subfield with $m=6$ and the polynomial of bit pattern 0x1053. For $d=1,2,3$ the checker enumerates 63, 2,667 and 97,155 completions. The largest numbers of ordered solutions per ordered pair of seed cosets are six, three and two respectively. These tests check finite identities and examples. They do not establish asymptotic convergence.
