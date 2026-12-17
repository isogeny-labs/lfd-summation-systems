# A near fourth-root bound

**Theorem.** Fix nonzero $b,c$ in a finite binary field. There is a nested sequence of extensions $\mathbb F_{2^n}$ with nested binary spaces $U$ of dimension $n/2$ such that
$$
 (xy)^2+cxy+c^2(x+y)^2+b=0,\qquad x,y\in U
$$
has the same unique ordered zero and iterative Boolean solving degree
$$
 \Omega\!\left((n/\log n)^{1/4}\right).
$$
The options of prescribing an admissible diagonal root and a fixed point target remain available. The spaces can have full product span and maximal free sum dimension.

We count arbitrary binary row combinations and repeated multiplication of relations below the cap by bits with square-free reduction. The goal of a derivation is to recover the individual bit equations of the solution. They are the reduced basis of the singleton ideal in every monomial order. Invertible binary coordinate changes preserve the filtration. Inferring the diagonal from the promise of uniqueness is a separate rule, outside this degree model.

The proof uses the half-line radius of **Polynomial**, the cyclic transfer of **Effective**, and the covered-length filtration of **One Axis**. We retain the homological degree adjustment of **Fifth Root** but change the incidence geometry and allow forbidden products between neighboring blocks. Cyclic binary constraints descend directly, removing the large width needed both for cutting strands in an empty gap and for choosing simultaneous trace weights.

# A cyclic incidence matrix

Fix $D\ge2$. Let $q=2^u$ be the least power of two at least $2^{128}D$ and
$$
 p=(q^4-1)/(q-1)=q^3+q^2+q+1.
$$
The constant is intentionally loose. Identify the points of projective three-space over $\mathbb F_q$ with the cyclic group $\mathbb F_{q^4}^*/\mathbb F_q^*$. Let $\sigma$ denote multiplication by a generator of that group. Fix an element $\theta$ of degree four. Let $e_0$ be the projective line of the span of $1,\theta$ and $e_i=\sigma^i e_0$ for $i$ modulo $p$. Write $v_i$ for the binary incidence column of $e_i$ on the $p$ points.

## Intersection bounds

The translates are distinct. Indeed a multiplier stabilizing the line has a representative $a+b\theta$ whose product with $\theta$ lies in the same span. This forces $b=0$. Each line has $q+1$ points, and two different lines meet in at most one point.

For any point $x$ off any one line, at most **two** lines of this family through $x$ meet that line. By translation it suffices to consider $e_0$. A line through $x$ meeting $e_0$ gives a representation
$$
 x=[h(\theta)g(\theta)/f(\theta)]
$$
with $h,g,f$ nonzero polynomials of degrees at most one, the line itself being $[h(\theta)/f(\theta)] e_0$. Indeed its point of intersection is $[h(\theta)]$ and is the translate of $[f(\theta)]$. The brackets denote projective classes. Equality of two such representations implies equality of the rational functions up to a constant factor, since cross products have degree at most three. No nonconstant denominator can cancel, since then $x$ would be on $e_0$. Thus the denominator and product $hg$ are fixed up to scalars. A quadratic product has at most two choices of linear factor up to scalars, with both factors necessarily linear. A linear product permits $h$ constant or proportional to that product. A constant product has only one choice. This proves the bound.

## Binary rank

Let $C$ be the kernel over $\mathbb F_2$ of the matrix with columns $v_i$, and let $k_0$ denote its rank, so $\dim C=p-k_0$. The subspace $C$ is cyclic. We claim
$$
 0<k_0<p/64 .
$$
The rank is unchanged over $\mathbb F_q$. Choose vector representatives for the points in four coordinates. Each projective line is cut out by two linear forms $l,m$, so its indicator is the evaluation of
$$
 (1-l^{q-1})(1-m^{q-1}).
$$
Each single power has at most $4^u$ possible monomials across all forms by binary expansion. For the product, at each of the $u$ bits we distribute two units among four coordinates. Count possible final exponent vectors before any reduction on field elements.

Read the bits from low to high. The total incoming carry is zero or one, since the lower bits have total mass less than twice the current place value. With no carry, the four output bits have either two ones and no next carry, or zero ones and one next carry. With one incoming carry they have three ones and no next carry, or one and one next carry. Ignoring the location of any incoming carry only enlarges the list of possible output bit patterns. Thus counts are bounded by paths in the matrix
$$
 A=\begin{pmatrix}6&1\\4&4\end{pmatrix}
$$
in the order zero, one. The last carry can be located in at most four ways. For $z=(1,3/2)^\top$, $Az\le (15/2)z$ entrywise. Hence
$$
 k_0\le 1+2\cdot4^u+4(15/2)^u < 8^u/64 < p/64 ,
$$
where $u\ge128$ suffices by division by $8^u$. The rank is positive since there is a nonempty line. This argument uses the dependence of the incidence columns in characteristic two even though the numbers of rows and columns coincide.


# Exactness with neighboring conflicts

Use a scalar field of characteristic two. Take any finite set of labels. Variables are pairs $(i,\lambda)$ of a site $i$ modulo $p$ and a label $\lambda$. We allow an arbitrary list of forbidden products of two variables with **different labels** whose sites differ by $0,1$ or $-1$. Work in the exterior algebra on the variables modulo those products. The exterior algebra is commutative here with all linear squares zero. One may first erase arbitrary variables on at most $3D$ distinct sites, setting their actions to zero.

**Lemma.** Act by $C$ on the site indices separately for each label, using the original kernel before erasures. The divided-power complex of these actions has no positive homology through internal degree $D$.

For clarity, in a basis $l_i$ of formal actions the differential and degrees are
$$
 d(v[\alpha])=\sum_{i:\alpha_i>0} l_i v[\alpha-e_i],\qquad
 \deg_{\rm hom}=|\alpha|,\qquad \deg_{\rm int}=\deg v+|\alpha|.
$$
In this formula $e_i$ denotes the unit multi-index. In the geometry below it continues to denote a projective line.

## The induction setting

Work on any remaining subset $X$ of the original projective points and any list of live site indices. Use the columns of the live lines restricted to $X$. The cyclic shifts in geometric operations will always refer to the **original** lines, even if some sites have disappeared. On the live sites set a list $Z$ of variables to zero. Call the rest active and use any permitted graph of forbidden pairs on the active variables.

Let $V$ have basis the remaining points separately for each label. Write $v_{i\lambda}$ for the restricted line sum in the indicated label, and put
$$
 W=V/\langle v_{i\lambda}:(i,\lambda)\in Z\rangle,\qquad P=\Lambda W .
$$
For any variable $x$ denote the image of its vector by $u_x$. Let $E$ be the exterior algebra on the formal active variables and $S$ its quotient by the forbidden products. The map $E\to P$ sends $x$ to $u_x$. The quotient
$$
 Q=P/(u_x u_y:\{x,y\}\text{ forbidden})
$$
is $S\otimes_E P$.

Use the two-sided normalized bar complex
$$
 F_j=S\otimes (E_+)^{\otimes j}\otimes P
$$
with tensor products over the field, $E_+$ the positive part, and differential summing the adjacent multiplications and the two end actions. Its homology is $\operatorname{Tor}^E_j(S,P)$ by the bar resolution. In particular $H_0=Q$. A basis consists of monomials in each factor, subject to the forbidden pairs in $S$. Internal degree $l$ uses at most $l$ letters in total and has $j\le l$. Keeping this functorial complex will make projection maps explicit.

For cap $0\le d\le D$ suppose
$$
 |e_i\cap X|\ge K_d=256(D+d)\quad\text{at every live site},\qquad
 \#\{\text{sites in }Z\}\le 3D+6(D-d). \tag{1}
$$
We prove $H_1(F)$ vanishes through internal degree $d$ by induction on $d$.

## The homological test

Let $N=\ker(E_1\to W)$. As in Fifth Root, splitting the generator map identifies the homology with $\operatorname{Tor}^{\Lambda N}_j(S,k)$ tensored with the exterior algebra on a complement of the image in $W$, where $k$ is the scalar field. Indeed $P$ is a sum of shifts of $E/(N)$ and the tensor product of one-generator exterior resolutions gives the divided-power complex for $N$. Here $S$ is a module over $\Lambda N$ by the action of the linear forms in $N$.

If first homology vanishes through $c$, then
$$
 H_j(F)_l=0 \qquad(j\ge1,\ l\le c+j-1). \tag{2}
$$
A free cover of $S$ over $\Lambda N$ obtained by lifting a basis modulo the generators has kernel zero through $c$, since first Tor is this kernel modulo the generators. Dimension shifting to index $j-1$ for the kernel uses coefficient degree $l-j+1\le c$, giving (2). The exterior complement causes only nonnegative shifts.

To prove the assertion in degree $d$ it suffices to show that every relation
$$
 \sum_{\{x,y\}}u_x u_y f_{xy}=0,\qquad f_{xy}\in P_{d-2}, \tag{3}
$$
over forbidden pairs is generated by the following elementary relations.

* In component $xy$ one can put a multiple of $u_x$ or $u_y$.
* Between components $xy$ and $xz$ one can put $u_z$ and $u_y$, respectively, times a common coefficient.
* For two disjoint pairs one can put the product from each pair in the opposite component times a common coefficient.

In fact these relations all lift from relations over $E$ on the monomial generators of its forbidden ideal $I$. Their span suffices because first Tor is the kernel of $I\otimes_E P\to P$ by the defining exact sequence of $S$. We need only the stated sufficiency. Degrees zero and one are automatic. At step $d\ge2$ all lower caps already apply by (1).


# Paired deletions

Fix one target pair $xy$ in (3) with $x=(i,\lambda)$ and $y=(j,\mu)$. In particular $\lambda\ne\mu$. Enlarge $Z$ to $Z'$ by adding all variables paired with either $x$ or $y$ in the current forbidden list. This includes $x,y$. All additional sites lie within one step of $i$ or $j$, so the set $P_*$ of sites of $Z'$ together with those two three-site neighborhoods has size at most $3D+6(D-d)+6\le9D$. All of its sites that occur in the graph are live. When necessary ignore nonlive indices for choosing pivots. For each live site $k$ in $P_*$ choose a pivot on $e_k\cap X$ outside all the other lines in $P_*$. These exist by (1) and pairwise linearity.

## The geometric operation

For a point $a\in e_i\cap X$ delete sites in the set
$$
 H_i(a)=\{g+t:g\ne i,\ a\in e_g,\ t=-1,0,1\}
$$
and the points in
$$
 A_i(a)=\{a\}\cup\bigcup_{k\in H_i(a)} e_k.
$$
These sets are defined in the original geometry. Of course only live sites and remaining points can actually be removed. Use the analogous operation at $j$.

Two bounds govern the operation.

1. Each fixed point $z$ lies in $A_i(a)$ for at most seven choices of $a$. For a fixed $t$, an occurrence in $e_{g+t}$ requires $\sigma^{-t}z\in e_g$ with $g\ne i$. If $\sigma^{-t}z\notin e_i$ there are at most two such lines meeting $e_i$, each giving at most one $a$. Otherwise only $a=\sigma^{-t}z$ can work. Count the three shifts and the exceptional point $a$ itself.
2. A line $e_k$ whose site is not deleted loses at most seven points. For a given $t$, the deleting lines $e_{g+t}$ all pass through $\sigma^t a$. If this point is off $e_k$, at most two meet $e_k$. If it is on $e_k$, every intersection is the same point because the line itself is not deleted. Add the single point $a$.

Choose points $a$ avoiding all other lines in $P_*$ except $e_i$, and such that $A_i(a)$ misses every chosen pivot. The number excluded is at most $8|P_*|\le72D$. Do the same for $b\in e_j\cap X$ with exception $e_j$. Every protected live site retains its pivot and cannot be deleted.

Choose $32D$ ordered pairs $(a,b)$ among these choices, with distinct first coordinates and distinct second coordinates. Impose the additional condition
$$
 a\in e_g,\quad b\in e_{g+t},\quad t\in\{-1,0,1\}
 \quad\Longrightarrow\quad (g,g+t)=(i,j). \tag{4}
$$
To see that the choice is possible fix any allowed $a$. For each $t$, candidate second lines pass through $\sigma^t a$. If this point is off $e_j$, at most two values of $b$ can arise. If it lies on $e_j$ then $a\in e_{j-t}$, forcing $j-t=i$ by the avoidance of the other protected lines. The only unwanted value on $e_j$ is then $\sigma^t a$. Thus at most six values of $b$ need exclusion. Greedy pairing works since each side initially has at least $K_d-72D$ choices. This also handles $i=j$.

Call each pair a batch. A batch deletes the union of its two site sets and of its two point sets. No site of $Z'$ disappears. Each point is deleted by at most fourteen batches, and each site also by at most fourteen, since deleting a site removes every point of its line. Any surviving site loses at most fourteen points per batch.

## Injectivity on the target coefficients

Use the system with $Z'$ killed and the induced graph on the remaining variables. For a set $T$ of batches perform their deletions and denote the new quotient and bar complex by $Q_T,F_T$. In particular
$$
 Q_\varnothing=P/(u_z:z\in Z',\ u_g u_h:\{g,h\}\text{ forbidden}),
$$
where the notation denotes the ideal generated by both lists. Put $l=d-2$. We claim that
$$
 (Q_\varnothing)_l\longrightarrow \bigoplus_{|T|=1}(Q_T)_l
 \quad\text{is injective}. \tag{5}
$$

Use the augmented cochain complex of projections on the batches from column zero to column $l+1$, with the bar complexes in the vertical direction. At position $(s,v)$ take the direct sum of the terms of $F_T$ of resolution degree $v$ and internal degree $l$ over $|T|=s$. The horizontal maps sum the projections adding one batch. The projection sends deleted variables to zero in $E,S$ and deletes point coordinates before taking quotients in $P$. This respects the end actions since the column of a removed site projects to zero. Thus the maps commute with the bar differentials and compose.

For every label, the killed columns have an identity submatrix at their private pivots. It persists through each deletion. Hence the nonpivot point coordinates for that label give a common basis with the deleted points dropped. The same description holds for the exterior monomials. In the factors $E_+$ and $S$ the formal monomials simply survive or disappear, since the graph on the surviving variables is induced. Thus every basis term is the projection of a term in column zero and survives precisely on the subsets avoiding the batches that destroy one of its letters. Each of the $l$ letters forbids at most fourteen batches. Since $32D>14l$, the horizontal complex splits into augmented cochain complexes of nonempty simplexes truncated after column $l+1$. They are exact through column $l$. As $v\le l$, the total complex in degree $s-v$ has zero cohomology at degree zero.

Taking bar homology first, the second page at $(0,0)$ is the kernel in (5). There is no incoming higher differential. A target at $(s,s-1)$ for $2\le s\le l+1$ uses the lower cap $c=d-s$, which is at least one. The surviving sites have size at least $K_d-14s\ge K_c$, and the killed site count is at most $3D+6(D-d)+6\le 3D+6(D-c)$. Apply induction and (2) at index $s-1$ and internal degree $l=c+s-2$. Every possible target is zero. This proves (5) by the bounded double complex, including the case $l=0$.


## Isolating a pair

For a batch $(a,b)$ contract (3) first at point $a$ with label $\lambda$ and at point $b$ with label $\mu$, then project to the corresponding $Q_T$. These exterior derivations are well-defined before enlarging $Z$. Indeed $a$ avoids other protected lines, and the variable at $i$ with label $\lambda$ is active. The argument at $b$ is identical. The different labels allow us to distinguish the two contractions.

A term in which both contractions hit the two displayed linear factors can contribute only for the target by (4), orienting the factors by their labels. That contribution is the projection of $f_{xy}$. If neither hits those factors, the forbidden product remains zero in the quotient. Suppose just the first contraction hits a displayed factor, say the one indexed by $(g,\lambda)$. If $g=i$, its partner is killed by $Z'$. If $g\ne i$, its partner is at a site in $H_i(a)$, so that partner projects to zero. The same reasoning applies to the other contraction. Consequently the coefficient $f_{xy}$ vanishes in every one-batch quotient and hence in $Q_\varnothing$ by (5).

Express $f_{xy}$ in the defining ideal of that quotient inside $P$. Multiples of $u_x$ or $u_y$ are removed by the first type of elementary relation. Multiples of the other new killed vectors can be removed by relations with pairs sharing an endpoint. Products from forbidden pairs disjoint from $xy$ use the third type. Thus we reduce the target coefficient to zero. Delete the target pair from the graph, retaining all active variables and the original $Z$. Repeat with the shorter relation. This uses the inductive hypothesis only at lower caps, for arbitrary permitted graphs. The resulting elementary relations all lift for the original graph. This proves the asserted vanishing of first homology.

Initially take all points and sites, and set the erased variables to zero. Hypothesis (1) at $d=D$ holds. The space $N$ is exactly the projection of the full incidence kernel for each label to the remaining variables. Indeed a linear combination goes to zero modulo the erased vectors exactly when it has a lift to a dependency of the original columns. This projection is injective on dependencies since the erased columns of each label are independent, by their private points. Thus the same formal index space works before and after erasures. Applying (2) proves the lemma. $\square$

# Binary descent and the tower

Take a seed degree $t$ and $D=\max(2,t)$. The radius of Polynomial is $R=4mD$ with $m=20+\lceil\log_2(D+1)\rceil$. Put
$$
 G=4R+1,\quad L=8R,\quad w=t\lceil L/t\rceil,\quad n=wp .
$$
Then $L\le w<L+t$ unless the ceiling is exact, in which case $w=L$. The degree $n$ is divisible by $t$ and exceeds $4D(G+2R+2)$. Apply the cyclic transfer with the covered-length filtration of One Axis, Section 3. It uses the component overshoot $R$, forbidden diameters at most $R$, and $G<L$. On a nonnormal insertion the additional covered length is at most $2R$, so the filtration leaves only isolated insertions at distance at least $L$. At most $D$ frozen units erase all sites at distance below $L$ from them.

Write the cyclic positions as $b'+wi$ for $0\le b'<w$ and $i$ modulo $p$. Use a separate label for every pair of an offset $b'$ and one of the two movable coordinates. An erased neighborhood touches at most three blocks, so the affected block indices number at most $3D$. Every forbidden product is within a block or across adjacent blocks since $w\ge L$. Two distinct positions of the same label are at least $w$ apart. Thus the lemma applies directly, without cutting in an empty offset gap.

For $F=\mathbb F_{2^n}$ take the binary space
$$
 V_0=\left\{v\in F:
 \sum_{i=0}^{p-1}c_i v^{2^{b'+wi}}=0
 \quad(c\in C,\ 0\le b'<w)\right\}.
$$
The equations in full-field conjugate coordinates span $w$ independent copies of $C$. Squaring shifts to the next offset, and at the last offset it shifts block indices by one. Cyclicity and binary coefficients give stability. To see the dimension over the binary field, use the invertible Moore transform from bits to conjugates. In bit coordinates squaring the row coefficients alone now preserves their span, since the bits are idempotent. The unique reduced row echelon basis is fixed entrywise by squaring and hence is binary. Therefore
$$
 k=\dim_{\mathbb F_2}V_0=w k_0,\qquad 0<k<n/64 .
$$
This argument needs no inclusion of the auxiliary geometry field $\mathbb F_q$ in $F$.

As in One Axis, the two copies of the cuts in conjugate coordinates are exactly the actions of the lemma on the graded pieces. For the affine family $x=a_0+su,\ H=sv$, $u,v\in V_0$, $s\ne0$, the nonzero scalar factors on symbols can be removed by rescaling the variables, preserving graph relations. The affine cuts pass through $(a_0,0)$ and remain closed under squaring. Lifting first boundaries from the graded pieces cancels mixed products and puts repeated-index contributions into lower-cost cut multiples via the square rule. Thus Base, Section 6.1, gives the filtered intersection identity that permits repeated reuse after degree drops. There is no nonzero affine parameter consequence at cap $D$ for
$$
 G_0=x^2+x(H^2+H)+a_0^2+cH^2=0 .
$$

Start with an admissible root $a_0^4+ca_0^2=b$ and $c^2a_0^2\ne b$. As in Fixed, one of the two diagonal roots works after a finite extension and its binary span is an initial singleton. For a seed $W_0$ in degree $t$, the bound $n\ge2\dim W_0+4k+6$ holds by the parameters above. Hence the scalar count of Growth, Section 5, gives a direct sum $W_0+sV_0+s^2\phi(V_0)$ retaining the singleton, with $1\notin sV_0$ and $\phi(v)=v^2$. The restriction $y=x+H^2+H$ is injective in the parameters together with $x$, and the original polynomial becomes $G_0^2+cG_0$. Recovery would contradict the affine obstruction. The balancing extension of Effective preserves this by restriction, contains the seed field and space, and permits the product and sum properties stated above.

The balanced degree $n'$ is bounded by
$$
 n'\le258wp=O(D^4\log D)
$$
since $q<2^{129}D$ and $w=O(D\log D)$. The degrees strictly increase. Iterating with the previous degree as the next $t$ gives the theorem since the required cap exceeds $D$ and $\log D\le\log n'$. $\square$

# Limits

The cyclic row space is explicit. The scalar selection and the balancing step are existence arguments and the constants in the geometry are large. The result is for a constructed subsequence, with no claim about typical instances or algorithmic runtime. The proof depends on the preceding local and balancing results and awaits independent review.


# Exact checks

Run **verify_cyclic.py** beside **verify_growth.py** and **verify_quantitative.py**. Compare to **cyclic-checks.txt**. The program checks the size, deletion and degree inequalities for caps two through 256. It uses binary polynomial arithmetic for the following separate tests.

* It builds the orbit using a primitive element for both the multiplier and $\theta$. It checks pair intersections via differences in the cyclic group and enumerates the lines through each external point meeting the central line. Direct binary elimination and the polynomial greatest common divisor with $X^p+1$ give the same ranks.

| $q$ | Sites | Binary rank | Kernel dimension | Maximum off-line count |
|---:|---:|---:|---:|---:|
| 2 | 15 | 11 | 4 | 2 |
| 4 | 85 | 61 | 24 | 2 |
| 8 | 585 | 401 | 184 | 2 |
| 16 | 4369 | 2801 | 1568 | 2 |

* At $q=16$ and target sites zero and $j$ for $j=-1,0,1$, the program checks (4) on candidate pairs after excluding other protected lines. It rejects 71 for double hits and a further 306 for losing a reserved pivot. The 298 remaining pairs pass the partner-deletion and protected-site checks. The maximum individual point count and maximum single-operation loss on a surviving line are both six.
* At $q=2$ it computes the binary descent directly in field degrees 30 and 45. The constraint ranks are eight and twelve, respectively, as predicted by multiplying the four-dimensional kernel by the block width.
* With two labels on 15 sites and forbidden offsets zero and one, at degree three the term dimensions are $3250,3240,1080,120$ and the map ranks are $2280,960,120$. Positive homology vanishes. For offsets $-1,0,1$ and both labels erased on the first three sites the first homology remains zero. Erasing both on the first four sites gives first homology of dimension 20.

These examples are far below the required geometric sizes. They test the maps and include a negative control. The general rank and exactness bounds are mathematical arguments, independent of extrapolation from these tests.
