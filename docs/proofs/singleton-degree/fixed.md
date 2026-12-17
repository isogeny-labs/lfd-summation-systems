# A nested sequence for any fixed coefficients

Fix a finite binary field $K$ and $b,c\in K^*$. In extensions of $K$ consider the binary coordinate equations
$$
 f(x,y)=(xy)^2+cxy+c^2(x+y)^2+b=0,\qquad x,y\in U
$$
for a common binary linear space $U$. As in the base manuscript, we count ordered zeros and allow repeated multiplication by bits below a cap in the Boolean ring. Arbitrary binary bases and all monomial orders give the same iterative cap for a singleton.

**Theorem.** Over a tower of finite extensions of $K$ there are nested spaces $U_1\subset U_2\subset\cdots$ with the same unique zero $(a,a)$, balanced dimensions $n_i=2\dim U_i$, and maximal free sum dimensions. Their iterative caps tend to infinity. The coefficients $b,c$ stay fixed. The coordinate $a$ can be prescribed in the algebraic closure exactly when
$$
 a^4+ca^2=b,\qquad c^2a^2\ne b .
$$
More generally the tower can start above any given finite singleton space for those coefficients and that diagonal zero.

**Necessity and initial choice.** A unique ordered zero is diagonal by symmetry, and $a\ne0$ by $b\ne0$. Every space contains zero, so $(0,a)$ rules out $c^2a^2=b$. Conversely these two conditions ensure that $\langle a\rangle_{\mathbb F_2}$ has precisely that singleton. The polynomial $z^2+cz+b$ has two distinct nonzero roots over the algebraic closure. Taking square roots gives two diagonal coordinates and at most one can fail the inequality. They are defined over at most a quadratic extension of $K$.

On $v^2+uv=u^3+a_2u^2+b$ one may also fix $a_2$ and a target point of coordinate $c$. The points with coordinate $a$ exist over a finite extension, and their doubles have coordinate $a^2+b/a^2=c$. The two signs of the point with coordinate $a$ give opposite doubles, so one gives the prescribed target since $c\ne0$. Enlarge the starting field to contain the chosen point if needed. No extra point equations are imposed on the polynomial derivation.

# An obstruction on an affine family

Start with a singleton space $W_0$ of dimension $w$ over the binary field inside $K_0=\mathbb F_{2^t}$, where $K_0$ contains all coefficients and the chosen $a$. Here $K_0$ is an extension of $K$. Fix a cap $D\ge2$. Choose
$$
 n=t\prod_{p\in\mathcal P}p,\qquad F=\mathbb F_{2^n},\qquad
 V=\bigcap_{p\in\mathcal P}\ker\operatorname{Tr}_{F/\mathbb F_{2^{n/p}}}.
$$
The new primes are distinct, odd, arbitrarily large and do not divide $t$. Write $k=t\prod_{p\in\mathcal P}(p-1)$. The conjugate index grid has an extra coordinate modulo $t$ with no cuts in that direction. In particular $\dim V=k$ and $V$ is stable under squaring.

For each $s\in F^*$ use the affine parameterization
$$
 x=a+su,\qquad h=sv,\qquad y=x+h^2+h,\qquad u,v\in V.
$$
The associated stronger equation and the given one satisfy
$$
 G=x^2+x(h^2+h)+a^2+ch^2=xy+a^2+ch^2,
 \qquad f=G^2+cG .
$$
We claim that for sufficiently large new primes the cap-$D$ closure in the **parameters** of $G=0$ has no nonzero affine consequence, uniformly in $s$.

Here are the dependencies of this claim on the base manuscript *Unbounded iterative solving degree for singleton binary summation systems* and its effective supplement.

1. Apply Proposition 3 directly over the perfect field $K_0$ using the given $a,c$. Geometric smoothness needs $a\ne0$ and $a^2\ne c$, which hold because $b\ne0$. The proof uses a rational point at infinity for distinct valuations and two rational poles for Cartier compression. The same two points and differential exist over $K_0$. Jet interpolation is over closed points of the perfect field. All basis choices use linear algebra over that field. In particular no generic specialization lemma is needed. The finite table search of the supplement can use coefficients from $K_0$ itself, encoded by $t$ bits in a fixed basis. It terminates by this same proposition. A shift by $n$ fixes the coefficients.
2. In the filtered algebra for the cycle keep $x_i,h_i$ as the original letters. The restrictions on the full-field coordinates now impose the **affine** rows
$$
 \sum_{i\in\ell}s_i^{-1}(x_i+a_i),\qquad
 \sum_{i\in\ell}s_i^{-1}h_i,\qquad
 s_i=s^{2^i},\quad a_i=a^{2^i},
$$
for each line $\ell$ in a new prime direction. Their common affine subspace is the parameter domain in $x,h$ under the Moore transformation. The projection to linear parts is injective on the row span, since all rows vanish at $x=a,h=0$ and no nonzero constant can vanish there.
3. In the associated pieces of the pair-penalty filtration each allowed multiplication adds an isolated label. On such a piece, multiply each basis word by the product of the $s_i^{-1}$ over its movable labels. This invertible diagonal map intertwines unweighted insertion with weighted insertion, also when a site is absent. Consequently the line complex on the symbols has the same homology as the unweighted one. Lemma 4 of the base manuscript still applies with the extra uncut grid coordinate. In the proof for a new prime $p$, the other coordinates, including the one modulo $t$, index the labels in a cell. Previous cuts preserve that cell. Proximity on the full cycle implies proximity modulo $p$. The number of labels inside a cell has no role in the placement bound.
4. The square of each affine cut is the cut on the translated line since indices advance by one. The filtered-quotient proof in Section 6.1 therefore goes through. More explicitly, a drop at weight $j$ among products of the cuts gives a symbol cycle in homological degree one. Lifting a mixed boundary cancels by commutativity and lifting a repeated-index boundary leaves a cut times a coefficient of weight at most $j-2$. Thus the span of cut multiples through cost $j$ intersects lower weight in exactly the span through cost $j-1$. At weight one the remaining affine coordinates are precisely unrestricted parameters together with any extra independent letters of the model. The bit forms for $u,v$ are affine combinations of full-field bit forms and are idempotent by the square carry. They have no affine dependence in the quotient, since $(u,v)\mapsto(x,h)$ is an affine isomorphism onto the restricted space. Evaluation therefore obstructs every iterative derivation of a nonzero affine equation from $G$.

For explicit thresholds take a passing table of radius $R$ from the effective supplement, and form $G_{\rm gap}=4R+1,S,L,B,P$ there using this gap. Use only primes greater than $P$, and require $n>4D(G_{\rm gap}+2R+2)$. The proof above adds no restriction on the magnitude or field degree of $s$.

# Preserving the unique zero

Consider the enlarged binary space
$$
 W_s=W_0+s V+s^2 V .
$$
It contains the two parameterized coordinates, since $v^2\in V$. Use the following elementary estimate. With $T=2^{w+2k}$, there are at most
$$
 8T^2+2T+2^k
$$
bad nonzero choices of $s$ for which either the sum is not direct, $1\in sV$, or the enlarged system has an additional zero.

Indeed the entries of $W_s$ are evaluations of $T$ distinct polynomials
$$
 X(Z)=d+Zu+Z^2v,\qquad d\in W_0,\quad u,v\in V.
$$
A nonzero such polynomial vanishes in at most two places, giving the directness estimate. Membership of one in $sV$ excludes fewer than $2^k$ values. For any two entries $X,Y$ other than the constant pair $(a,a)$, the polynomial $f(X,Y)$ is nonzero of degree at most eight. For constant pairs this follows from the seed. If both are nonconstant, $(XY)^2$ has strictly greatest degree. If exactly one varies, say $X$, the quadratic and linear coefficients in $X$ are $Y^2+c^2$ and $cY$, which cannot both vanish. The root bound and a union bound prove the estimate.

Require $n\ge2w+4k+6$ as well as the table and prime bounds. This guarantees more available nonzero scalars than the displayed exclusion count. It is attainable by multiplying successive eligible primes, since $k/n$ tends to zero and $w$ is fixed during this step. Choose any remaining $s$. Then $W_s$ has dimension $w+2k$, has the original singleton, and the affine parameterization into $W_s\times W_s$ is injective. Indeed $h\mapsto h^2+h$ has trivial kernel on $sV$.

If the cap on $W_s$ recovered every coordinate equation, restrict the derivations to the affine parameterization. Multiplications by bits become multiplications by affine forms, and Boolean degree never increases. The restricted inputs are in the binary span of the rows of $G$, since $z\mapsto z^2+cz$ is binary linear. The parameterization has positive rank, so some recovered equation restricts to a nonzero affine relation, contradicting the preceding obstruction. Thus the cap on $W_s$ exceeds $D$.

# Balancing and iteration

Apply the explicit extension argument of the effective supplement with seed degree $n$ and seed dimension $w+2k$. We may take
$$
 m=n\left\lceil\frac{256(w+2k)+32768}{n}\right\rceil .
$$
It produces a space of dimension $m$ in degree $2m$ containing $W_s$, preserving the singleton and the lower bound, with full product span and maximal free sum dimension. Take this space as $W_0$ at the next step and its ambient field as $K_0$. With successive caps $2,3,4,\ldots$, this constructs the nested tower claimed above. No changes to the original coefficients or target are made. This is a worst-case existence statement for growing extension fields. It gives no density statement for random subspaces or bound at a prescribed extension degree.

# Checks

The accompanying **verify_fixed.py** checks all nonzero coefficient pairs over the field of four elements for which the diagonal roots already lie there. Exactly two prescribed-root cases fail the inequality. It then sets $b=c=1$ and uses a small Frobenius-stable test space $V=\mathbb F_4$ in $\mathbb F_{65536}$ with $W_0$ generated by a nonbinary element of $V$. Of 65,535 nonzero scalars, three are rejected by the kernel test, 12 more by directness and 240 more by an extra zero. The remaining 65,280 pass. For the first passing scalar it also checks injectivity of all 16 parameter pairs and the identity for $G$. This test covers the scalar argument only. The trace-complex and local-basis arguments rely on the written proofs. The manuscripts have no independent peer review or formal verification.
