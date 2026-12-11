# Weighted placements

Let $H$ be a set of $h$ sites. Work in characteristic two. For each label $i$ choose a positive capacity $m_i$, a positive rank parameter $r_i$ and columns $a_{ix}\in k^{r_i}$ indexed by sites $x$. Assume every set of $r_i$ columns for the label is a basis whenever enough sites exist. Put
$$
 t=\sum_i m_i,\qquad R=\sum_i r_i.
$$
In particular $R$ counts a label once regardless of its multiplicity.

A placement assigns at most one label per site within capacities. Use a chain complex $C(U)$ on each $U\subseteq H$. In degree $b$ take the sum over placements of size $b$ on $U$ of
$$
 \bigotimes_i \operatorname{Sym}^{m_i-b_i}(k^{r_i}),
$$
where $b_i$ counts the occurrences of label $i$ in the placement. The boundary deletes one site $x$ with label $i$ and multiplies its symmetric factor by $a_{ix}$, summed over occupied sites. It squares to zero. Inclusion of site sets induces chain maps. This is the dual of the fixed-multiplicity strand of the divided-power placement differential with $r_i$ weighted rows for label $i$. The chain index $b$ corresponds to divided-power index $t-b$. There is a term for the empty placement.

**Theorem 1.** For $0\le b<t$, the homology in degree $b$ vanishes when
$$
 h\ge R+b .
$$
Consequently $h\ge R+t-1$ suffices for all positive divided-power homology to vanish.

**Theorem 2.** Take $t\ge2$ distinct labels of capacity one. If $h=R+t-2$, common evaluation points with Vandermonde columns of the indicated ranks give nonzero homology in degree $t-1$. This gives sharpness for uniform sufficient bounds. For $r_i=r$ the threshold is $t(r+1)-1$.

These results concern the placement complex. In the trace proof it is important whether the filtering has already discarded insertions of second and subsequent labels into a cell. A failure of exactness after discarding such insertions need not be a failure before filtering.

# A resolution on subsets

For a system of vector spaces $Z(U)$ with compatible maps under inclusion, write $P_A$ for the system equal to $k$ on supersets of $A$ and zero elsewhere, with identity maps where both values are $k$. By a free system we mean a direct sum of these systems. Define the deletion complex
$$
 B_i(Z;U)=\bigoplus_{I\subseteq U,\ |I|=i} Z(U\setminus I)
$$
with differential the sum of maps restoring one element from $I$. On $P_A$ this is zero if $A$ is absent, and otherwise the augmented simplex on $U\setminus A$, with empty face in degree zero. Its only possible homology is in degree zero when $U=A$.

Suppose Theorem 1 holds for a list of labels on all subsets. Put $Z(U)=H_t(C(U))$, the top cycles, and $s=R+t$. We claim that $Z$ has an objectwise exact free resolution whose term in degree $i$ uses only $P_A$ with
$$
 |A|\le s+i . \tag{1}
$$

First, $H_i(B(Z;U))=0$ for $|U|>s+i$. Apply the deletion complex to the whole placement complex and take the bounded double complex. Each placement chain term of degree $b$ is a sum of copies of $P_A$ with $|A|=b$. Hence computing deletion homology first gives zero throughout when $|U|>t$. Taking placement homology first instead, position $(i,t)$ on the second page is precisely the group in the claim. No higher differential can leave it. An incoming differential of length $p\ge2$ starts at $(i+p,t-p+1)$. This position already vanishes on the first page since the site count there is
$$
 |U|-i-p\ge R+t-p+1 .
$$
Use Theorem 1 in placement degree $t-p+1$ if this degree is nonnegative. The group thus survives to the zero limit.

For completeness, construct the resolution by choosing at each $A$ lifts of a basis of $H_0(B(Z;A))$, the quotient by images from proper subsets. Each lift defines a map from $P_A$ to $Z$. Their sum is onto by induction on subset size and induces an isomorphism on deletion homology in degree zero at every subset. For its kernel $K$, the long exact sequence gives $H_j(B(K;U))\cong H_{j+1}(B(Z;U))$ for all $j\ge0$, using the calculation for free systems. Repeat on the kernel to get (1). The construction is finite since deletion complexes have length at most $h$.


# Proof of Theorem 1

For a single label with capacity $m$, the complex is the total-degree-$m$ part of the Koszul complex on the site columns, regarded as linear forms in a polynomial ring on $r$ variables. If the columns span, change basis on the site vector space to get $r$ independent variables followed by zeros. The variables have Koszul homology only at exterior degree zero with polynomial factor reduced to the constants, by taking the tensor product of their one-variable complexes. The zero columns give a free exterior factor. Thus homology can occur only in placement degree $m$.

Induct from the empty list, where the assertion is vacuous. Write $u$ for the old total capacity, $R_0$ for the old rank sum, and add a last label of capacity $m$ and rank $r$. Compute old homology first in the double complex of old and last placements. Fix a degree $b<u+m$ with $h\ge R_0+r+b$. On total degree $b$, with $j$ last placements, the old site count is $h-j$ and the old placement degree is $b-j$. If $b-j<u$, induction gives zero. Thus only the old top row can contribute, at last degree $l=b-u$ if $0\le l<m$.

That row has term in last degree $j$ equal to
$$
 \bigoplus_{|J|=j} Z(H\setminus J)\otimes \operatorname{Sym}^{m-j}(k^r),
$$
where $Z$ denotes the old top cycles. The differential restores a site to the old system and multiplies by its last-label column. Replace $Z$ by its resolution (1), with $s=R_0+u$. This produces a double complex computing the same homology since resolving at every $H\setminus J$ is exact. In resolution degree $i$, each summand $P_A$ gives the ordinary one-label complex on $H\setminus A$. When $i+j=l$,
$$
 h-|A|\ge h-R_0-u-i\ge r+l-i\ge r .
$$
The columns span and $j\le l<m$, so computing last-label homology first kills every position on that diagonal. This proves vanishing of the old top row's homology in degree $l$, completing the induction. $\square$

# A diagonal obstruction

Here is the exact criterion used for Theorem 2. Leave out the last label of capacity one, and denote the top cycles of the others by $Z$. When $h=R+t-2$, Theorem 1 for those old labels applies on $H$ and after deleting any one site. Indeed the smaller site count is $R+t-3\ge (R-r_t)+(t-1)-1$. Only the old top row remains. The homology in placement degree $t-1$ is the cokernel of
$$
 \bigoplus_{x\in H} Z(H\setminus\{x\})
 \longrightarrow Z(H)\otimes k^{r_t},
 \qquad z_x\longmapsto z_x\otimes a_{tx}. \tag{2}
$$
A sufficient condition for surjectivity is that cycles omitting at least $r_t$ sites span $Z(H)$, because the columns of the omitted sites span. This condition is sometimes stronger than necessary.

Identify sites with distinct elements of a sufficiently large field and use $a_{ix}=(1,x,\ldots,x^{r_i-1})$. Put
$$
 g(X)=\prod_{x\in H}(X-x),\qquad \lambda_x=1/g'(x),\qquad q=t-1.
$$
A top cycle on the first $q$ labels is an array on $H^q$, extended by zero on collisions. In each coordinate $i$ its fibers lie in the kernel of the corresponding Vandermonde matrix. Indeed the boundary components are indexed by the missing label and the fixed placement of the others. If those others collide the fiber is identically zero.

That kernel consists of $(\lambda_x f(x))_{x\in H}$ with $\deg f\le h-r_i-1$, by Lagrange interpolation and dimension. The leading coefficient of the degree-below-$h$ interpolant of $X^j f(X)$ is zero for $j<r_i$. Thus the array is uniquely of the form
$$
 \left(\prod_i\lambda_{x_i}\right)P(x_1,\dots,x_q),\qquad
 \deg_{X_i}P\le h-r_i-1 .
$$
This follows by tensor interpolation, or by choosing complements to the kernels in each factor. The polynomial with any two coordinates fixed to the same site $x$ is identically zero by interpolation in the rest.

Consequently
$$
 Q(X)=P(X,\ldots,X)/g(X)^{q-1}
$$
is polynomial. In the expansion about $(x,\ldots,x)$ every nonzero monomial must use at least $q-1$ variables since setting two increments to zero kills the expansion. This gives the required multiplicity at every site, including the vacuous bound for $q=1$. Moreover
$$
 \deg Q\le h-\sum_{i=1}^q(r_i+1)=r_t-1 .
$$
If the cycle omits site $x$, setting even one coordinate to $x$ kills $P$. The diagonal then has multiplicity at least $q$ there, so $Q(x)=0$.

Pair the coefficients of $Q$ in ascending powers with the last vector in $k^{r_t}$ to define a linear functional on the codomain of (2). It kills the image. To see that it is nonzero, choose disjoint site sets $B_i$ of sizes $r_i+1$ for the old labels. They fit by the displayed degree calculation. Take
$$
 P=\prod_{i=1}^q\prod_{x\notin B_i}(X_i-x).
$$
This has the required degrees and vanishes on collisions, hence gives an old cycle. Its diagonal is a nonzero polynomial and so is $Q$. This proves Theorem 2. $\square$


# Consequences for the trace argument

Suppose there are at least $D\ge2$ labels with the same rank-$r$ Vandermonde matrix on the same $h\ge1$ sites, and all products within a site are zero. The condition
$$
 h\ge D(r+1)-1 \tag{3}
$$
is necessary for positive exactness through internal degree $D$. It is sufficient if all labels have rank at most $r$ and the column condition of Theorem 1 holds.

To see necessity, recall why exactness passes to a smaller row space. The insertion actions define a module over the exterior algebra on the formal rows. The divided-power complex computes Tor against the ground field, since for one exterior generator multiplication by that generator gives a free resolution with one term in every nonnegative homological degree, and tensor products give the full resolution. Take a graded free cover by lifting a basis modulo the row ideal. Vanishing of first Tor through degree $D$ says the kernel modulo the row ideal times the kernel vanishes there. By degree induction the kernel itself vanishes through $D$. This cover remains free on restriction to any row subspace and remains an isomorphism through $D$, proving the assertion. In particular a dependency of rows already fails in degree one.

If $h=1$ and $r=1$, the two-label strand has a nonzero class in placement degree one, as two single placements map into a one-dimensional empty-placement term and there is no double placement. If $h<r$ use dependence. Otherwise for $h\ge2$ below (3), choose the least $2\le t\le D$ with $h\le t(r+1)-2$. Then $h\ge2t-2$, using minimality for $t>2$. Thus $t\le h-t+2\le tr$. Choose $t$ positive ranks at most $r$ summing to $h-t+2$ and use the initial rows of each of these $t$ labels. Theorem 2 contradicts exactness for that subspace.

In the quantitative supplement, at a fixed offset within a block, the degree-one space in a cell has many independent labels indexed by other grid coordinates after earlier linear cuts. Their weights in the new direction are identical. In a model retaining only first insertions in isolated cells, whenever at least $D$ such labels remain at one offset, (3) is compulsory. In particular replacing the grouping step by a sharper *uniform* weighted placement estimate on those cells cannot remove the factor $D$ per direction. This is a limitation on that proof step. The actual cell algebra may allow many factors within a single cell, and the full filtered system may have different homology. Other coefficient choices are also outside the necessity statement.

# Reproducible checks

The scripts use the field routines in **verify_quantitative.py**. Sites for the Vandermonde examples are the first $h$ field elements in binary polynomial order in the field of 32 elements. A twist $e_i$ replaces $x$ for label $i$ by $x^{2^{e_i}}$.

* **verify_placement.py** computes all maps in 39 cases, including repeated labels. With ranks $(2,2,2)$, capacities $(1,1,1)$ and seven sites, the chain dimensions are $8,84,252,210$. With common weights the ranks are $8,76,175$, giving one class in degree two. Twists $(0,1,2)$ change the last rank to $176$ and this class disappears. At eight sites both choices have exactness below the top.
* **verify_deletion.py** independently computes old top cycles, their subspace generated by cycles omitting enough sites, and the rank in (2). With six sites, three labels of rank two and twists $(0,1,2)$, the old top space has dimension ten. No nonzero cycles there are generated on four sites, yet (2) is onto. Thus the sufficient support condition genuinely loses information.
* The separate private-site example in **trace-generic.md** and **verify_star.py** concerns sparse rows and explains why a simpler pivot argument fails.

These are finite exact computations. The general proofs above have not been independently reviewed.
