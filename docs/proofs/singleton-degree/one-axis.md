# Result

**Theorem.** Fix nonzero $b,c$ in a finite binary field. Along a nested tower of extensions $\mathbb F_{2^n}$ there are nested binary spaces $U$ of dimension $n/2$ such that the coordinate system
$$
 (xy)^2+cxy+c^2(x+y)^2+b=0,\qquad x,y\in U,
$$
has the same unique ordered zero and its iterative Boolean solving degree is
$$
 \Omega\!\left(\frac{n^{1/6}}{(\log n)^{5/6}}\right).
$$
In particular it is $\Omega(n^{1/10})$. The prescribed-root and fixed-target conclusions of the fixed-coefficient note apply. The spaces can have full product span and maximal free sum dimension.

The degree model allows arbitrary binary row combinations and repeated multiplication of relations below the cap by bits, reducing squares. Recovery means deriving the individual bit equations. For a singleton these form the reduced basis of its ideal in any monomial order. Invertible binary basis changes preserve the closure at each cap. If uniqueness is used as a separate inference, symmetry gives the diagonal immediately. The lower bound concerns deductions from the rows.

We use **Polynomial** for the preceding first-letter construction, **Growth** for the logarithmic paper, and **Base**, **Effective**, **Fixed** for the earlier manuscripts. The main changes are a denser incidence construction, a filtration using covered length on the cycle, and a choice of block origin separately in each strand. Only one relative trace direction is needed.

# Incidence with short cycles

Fix $D\ge2$, and put
$$
 m=20+\lceil\log_2(D+1)\rceil,\qquad
 K=256m(D+1),\qquad M=2^{24}K^4,\qquad h=128M .
$$
Here $h$ counts sites. A site has algebra $k\oplus J$ over any characteristic-two field, where $J$ is a finite-dimensional label space in degree one with all products zero. Take the tensor product over the sites. For a binary row space $C$ on the sites, use the actions $C\otimes J$ by multiplication with those weighted sums of labels, extending scalars to $k$. We call the actions exact through $D$ if the divided-power complex has no positive homology in internal degrees through $D$. In a basis of actions $l_i$ the differential is
$$
 d(u[\alpha])=\sum_{i:\alpha_i>0} l_i u[\alpha-e_i],\qquad
 \deg_{\rm int}(u[\alpha])=\deg u+|\alpha| .
$$

**Lemma.** There exists a binary $C$ of dimension at least $h-M$ giving exactness through $D$ for every $J$. Any subspace of these actions works as well.

## Random sets

Construct $h$ edges, each a $K$-element set on $M$ vertices. We require that two different edges meet at most once. For two edges $e,f$ call a third edge a connector if it contains distinct vertices $a\in e$ and $x\in f$. We require fewer than $16m$ connectors for every pair. Both properties persist when edges or vertices are deleted, with edges retaining their indices.

Take $256M$ independent uniform $K$-subsets. For any two indices the probability of at least two common vertices is at most $2K^4/M^2$ by a union bound over pairs in the first set. The expected number of bad unordered pairs is at most $256^2 K^4<M$. By Markov's inequality the probability that at least $128M$ pairs are bad is below $1/128$.

Conditional on two sets, each other index independently gives a connector with probability at most $2K^4/M^2$. The probability that some pair has at least $16m$ connectors is at most
$$
 (256M)^2 (512K^4/M)^{16m}
 =(256M)^2 2^{-240m}<1/4 .
$$
Indeed $\log_2 M\le56+8m\le11m$. Choose a successful outcome, discard one edge from every bad pair and trim to $h$. We take $C$ to be the kernel of the incidence map taking site $e$ to the vertex sum $v_e$ of its edge. This has dimension at least $h-M$.

## What must be proved

We give the induction in detail because the neighborhoods may now overlap. Use the algebraic reduction of Growth, Section 2. Allow active edges $A$ and a disjoint list $B$ of edges whose vectors are killed. With $V$ the space on the vertices write
$$
 W=V/\langle v_b:b\in B\rangle,\quad
 P=\Lambda(W\otimes J),\quad L_e=\bar v_e\otimes J,\quad
 I_e=(\Lambda^2 L_e)\subset P,\quad Q=P/\sum_{e\in A} I_e .
$$
Let $F$ be the complex obtained from the tensor product of the individual graded free resolutions of $k\oplus J$ over $\Lambda J$ by extending scalars to $P$ using the active vectors. Use one free generator in degree zero and minimal resolutions. Zeroth homology is $Q$. Recall three facts from that reduction.

1. This tensor resolution before extension is over the exterior algebra of the formal site generators. Splitting the map on generators into kernel, image and an unused complement shows that after extension the homology is the divided-power homology for the kernel actions tensored with the exterior algebra of that complement. One can resolve the quotient by the kernel using the one-variable exterior resolutions.
2. First homology vanishing through a cap implies vanishing of all positive homology there. A graded free cover over the kernel exterior algebra obtained by lifting a basis modulo its generators then has kernel zero through the cap, by the first Tor test and degree induction. Restriction of the free cover to a smaller exterior algebra stays free.
3. If every active vector is nonzero modulo $B$, each separate site resolution remains exact after extension since $P$ is free over $\Lambda L_e$. Thus first homology vanishes if each relation
$$
 \sum_{e\in A} y_e=0,\qquad y_e\in I_e \tag{1}
$$
is generated by pair relations, placing a common element of $I_e I_f$ in two components. The single-site second differentials cover internal relations and mixed second differentials give these pair relations.

## The induction

For cap $0\le d\le D$, assume $|B|\le D-d$ and
$$
 |e|\ge64m(D+d)\qquad(e\in A).
$$
We impose no lower bound on sizes in $B$. All lists satisfy the two intersection conditions of the random construction. Every active edge contains a vertex outside the union of $B$, by the pair intersection bound. We prove positive exactness of $F$ through $d$. The cases zero and one follow from the generator degrees. Assume the result for lower caps and take a relation (1) in degree $d$.

For a fixed active $e$ and each $a\in e$, let $N_a$ consist of $a$ and all vertices of all other edges through $a$. Then $N_a\cap e=\{a\}$. We use the following bounds.

* A different edge $f$ meets at most $16m+1$ neighborhoods. One may correspond to its common vertex with $e$. For any other such neighborhood an edge through $a$ meeting $f$ supplies a connector, distinct for different $a$.
* A vertex belongs to at most $16m+1$ neighborhoods. This is immediate on $e$. Otherwise take any edge containing the vertex, if there is one, and apply the preceding bound.
* Deleting a union of neighborhoods entirely removes any $f\ne e$ incident to a chosen $a$. An edge $f\ne e$ incident to none of them loses at most $16m$ vertices. Every lost vertex then witnesses a connector, which can meet $f$ in at most one vertex.

Choose a pool of $32mD$ vertices $a$ in $e$ whose neighborhoods miss every killed edge, reserving one more such vertex as a pivot. This is possible since at most $(16m+1)|B|$ vertices are excluded. For $2\le s\le d$ let $l=d-s$. Use as batches **all** $s$-element subsets of the pool. Move $e$ to the killed list, giving the quotient
$$
 Q'=P/(L_e,\ I_f:f\in A\setminus\{e\}).
$$
For any collection $T$ of batches let $Q'_T$ be the analogous quotient after deleting all neighborhoods indexed by their union. Drop the active edges entirely deleted. The killed edges are retained with their projected vectors. The pivot of $e$ survives and is outside the old killed edges. Every surviving active edge has size at least $64m(D+d)-16m\ge64m(D+l)$ and the killed count is at most $D-l$. Thus the induction applies in degree $l$ to every one of these systems, including $T=\varnothing$.


We claim injectivity of the restriction
$$
 (Q')_l\longrightarrow \bigoplus_{|T|=1}(Q'_T)_l . \tag{2}
$$
Use the double complex from Growth, Section 2, with the above batches. In internal degree $l$, place the extended resolution of each system at its collection $T$, in horizontal degree $|T|$, including the empty collection. The horizontal differential sums the maps adding one batch. These project coefficients and keep the formal factor of each surviving edge. A disappearing edge maps by killing its positive resolution degrees and keeping the unit. This is a chain map since its vector goes to zero. The maps compose. Vertical homology is supported in degree zero by induction.

To verify horizontal exactness choose common bases. The old killed vectors are away from the whole deletion region, so take a basis there modulo those relations, retaining the reserved pivot. The new killed vector eliminates that pivot in every system. Together with the surviving vertices of the deletion region the remaining basis vectors make the coefficient maps coordinate deletions. In particular every exterior monomial either survives unchanged or vanishes.

At the empty collection a tensor basis term of internal degree $l$ uses at most $l$ factors counting coefficient letters and positive formal resolution factors. Each coefficient letter is lost for at most $16m+1$ individual choices of a pool vertex. A positive formal factor disappears precisely when its edge is removed, which happens exactly when a chosen vertex belongs to that edge. Indeed otherwise at most $16m$ of its vertices are deleted, even for the entire union. It therefore forbids at most one individual choice. The term survives a collection precisely when its union avoids this list of forbidden vertices. At least $32mD-(16m+1)l\ge s$ choices remain, so some batch avoids the list. The term contributes the augmented cochain complex of the nonempty simplex on the avoiding batches. Every term in a projected system arises this way. This proves horizontal exactness, with no disjointness assumption on batches or neighborhoods. The bounded double complex now gives (2).

Finally filter $y_e$ in (1) by powers of $(L_e)$, starting with $s=2$. At stage $s$ the class belongs to $\Lambda^s L_e\otimes P/(L_e)$. For each choice of $s$ distinct basis labels and any batch, match its vertices bijectively to the labels. Apply the corresponding $s$ exterior contractions to (1), then restrict to the one-batch quotient. These contractions descend through the old killed vectors, which avoid all matched vertices. On $y_e$ the result is precisely the chosen coefficient projected to the quotient. All derivatives must hit the displayed $s$ factors and any higher layer dies. For $f\ne e$ at most one matched vertex can be on $f$. If there is one, that edge is entirely deleted and at least one of its two required factors remains after contraction. If there is none, the surviving product belongs to the other edge ideal or is zero. Thus only the desired coefficient can contribute. It vanishes by (2).

It follows that each coefficient modulo $(L_e)$ lifts into the sum of the other ideals. Multiply those lifts by the $s$ displayed factors and subtract pair relations, which raises $y_e$ into the next layer. After $s=d$ it is zero. Discard $e$ and repeat on the remaining relation. This proves the induction and, with no initial killed edges, the lemma. $\square$


# A filtration by covered length

Take a seed field degree $t\le D$ and use
$$
 R=4mD,\qquad G=4R+1,\qquad L=8R,
$$
$$
 w=t\left\lceil\frac{4096mD^2}{t}\right\rceil,\qquad
 p=h+4D,\quad r=p-2M,\quad n=wp .
$$
We have $w\ge DL$, $w\le8192mD^2$, $n>4D(G+2R+2)$ and $r\le h-M$. Here $p$ may be composite. Write $F=\mathbb F_{2^n}$. The coefficients and the chosen root lie in the seed field.

Use Polynomial, Sections 2–5, and the cyclic table transfer of Effective. To record the local dependencies, the first-letter projection for cost $i$ separates the derivatives of that cost modulo sums of earlier derivatives times $2^{mj}$-th powers for earlier costs $j$. The use of separate Laurent bases at the two poles is legitimate because each change of basis is over a perfect constant field and the orders at either pole lie in an interval shorter than $2^{mi}$. The height estimate on the recovered coefficients thus applies to both poles of the original coefficients. In the expansion algorithm the front can absorb a letter only at a gap below $mi$ for front budget $i$. Once the input list is exhausted, taking roots or passing to a nonconstant tail spends at least the displacement in the potential $4\log_2 H$. These are the sources of the forbidden diameter and overshoot bound $R$. Translation gives the same bounds at every starting position, and $t\mid n$ ensures periodic coefficients. The clearance inequality above permits cutting the cycle as in Effective.

For a normal word $W$ of total weight $j$, take the union $U(W)$ of the forward arcs $[z,z+L)$ on the circle of circumference $n$ starting at its letter positions $z$. Define a penalty
$$
 \rho(W)=jL-|U(W)| .
$$
Arc length is measured in sites. A higher-cost letter contributes its cost to the first term and a single arc to the second term.

On the weight-graded algebra consider insertion of a cost-one letter $x$ or the auxiliary coordinate. For an unchanged normal insertion the penalty increases by the overlap length of its arc with the old union. It stays equal precisely when the insertion is at distance at least $L$ from every previous letter. In the nonnormal case the insertion has distance at most $R$ from an old letter by heredity and the forbidden diameter bound. Hence its arc adds at most $R$ to the covered length before expansion.

Only the component containing the inserted letter can change. Before expansion its consecutive gaps are at most $G<L$, so its arcs cover the whole interval from its first position to its last plus $L$, using a cut in a large empty gap. Every output position is at or after that first position and at most $R$ beyond the last. Its new arcs are therefore contained in the old interval extended by $R$ on the right. Thus the total covered length can grow by at most $2R$ compared with the word before insertion. At unchanged output weight $j+1$ the penalty increases by at least $L-2R>0$. Terms of smaller weight are absent from this graded calculation.

Filter by the spans of words above each penalty threshold. The associated action now inserts exactly the distant isolated letters. Freeze all letters other than isolated cost-one $x$ and auxiliary-coordinate letters, with isolation meaning distance at least $L$ from every other unit. Removing or adding isolated letters leaves the frozen configuration unchanged, and a new disjoint arc increases the weight by one without changing the penalty. Conversely all placements of such isolated letters are normal since $L>R$. The remaining action is on two labels per site, forbidding products at distances below $L$ and removing neighborhoods of radius $L-1$ of at most $D$ frozen units. This is the model required by the filtered argument of Base, Section 6.

# One relative trace direction

Choose $r$ weights $\beta_u\in F$ and impose on $v\in F$ the binary linear constraints
$$
 \operatorname{Tr}_{F/\mathbb F_{2^w}}(\beta_u v)=0,\qquad 1\le u\le r.
$$
On the full set of conjugates, a line consists of all positions in a given residue class modulo $w$. Each row has the weight $\beta_u^{2^i}$ at position $i$ on that line. Conjugating each trace through the $w$ offsets gives all the equations by the invertible Moore change of coordinates. There are two copies of the rows, one per movable label. Use formal row indices before removing any sites.

## Rotating the blocks

Decompose the divided-power complex on a frozen piece by the total multiplicities of each offset modulo $w$ and each label. Multiplicities count occupied sites and divided-power indices. The differential preserves these counts. A nonempty strand of internal weight at most $D$ uses at most $D$ distinct offsets.

Let $a$ be an active offset just after a largest cyclic gap among them. With one offset take the entire circle as its gap. Reindex the actual positions of sites by
$$
 a+b'+wj\pmod n,\qquad 0\le b'<w,\quad j\bmod p .
$$
Every active $b'$ satisfies $b'\le w-w/D$. Thus different blocks $j$ have no mutual conflicts on the active offsets, including at the wrap, since the free gap is at least $w/D\ge L$. This is a change of block boundaries on the whole strand. It gives the weights
$$
 \left(\gamma_u^{\,2^{wj}}\right)^{2^{b'}},\qquad \gamma_u=\beta_u^{2^a} . \tag{3}
$$
The block indices themselves have been rotated, so all labels see the same ordering of the unsquared columns.

At most $3D$ blocks are damaged because each frozen neighborhood meets at most three blocks. Filter by the total degree in these blocks to retain only insertions elsewhere. On the intact blocks filter by the excess of degree over number of occupied blocks. This is nondecreasing. Only first insertions in empty blocks survive, so blocks of degree at least two are fixed factors and cost at most another $D$ blocks. At least $p-4D=h$ intact blocks remain. Retain any $h$ of these by a further filtration by degree in the surplus blocks. Empty and singly occupied states are both retained on each of the chosen blocks. No choice depends on which of these two states is present.

The resulting problem is the site algebra of Section 2 with one site per retained block. The basis of the label space consists of the active offset-label pairs, and the matrix for such a label has rows (3) restricted to the retained indices. Fixed factors merely reduce the total degree and the prescribed multiplicities. Products between active sites in different blocks are unrestricted, which justifies these tensor decompositions.

## Simultaneous choice of weights

We prove that the weights can be chosen to give positive exactness for every resulting test. Allow any rotation $a$, any retained set of $h$ blocks, any ordered list of positive label multiplicities of total at most $D$ and any associated offsets $b'\le w-w/D$. To simplify counting allow repeated offset values. Separate the strand before checking ranks.

As in Growth, write the $\gamma_u$ in a basis of $F$ over the subfield of size $2^w$. The $p$ entries $\gamma_u^{2^{wj}}$ are linear forms in the $p$ coordinates with invertible Moore coefficient matrix. Use those linear forms and raise them to the powers in (3) to give polynomial entries representing the desired functions on the coordinate grid. Over the algebraic closure we can specialize the unsquared columns on the retained set to any binary matrix of $r$ independent rows from Section 2, because $r\le h-M$. The Frobenius powers leave its entries unchanged. Every label now sees the same binary matrix, so the lemma certifies exactness.

Take a nonzero minor of the attained rank for each differential of positive rank and multiply them. The specialized value proves nonvanishing as a polynomial. Its nonzero locus preserves exactness because the differentials compose to zero and consecutive ranks cannot sum to more than the middle dimension. The sum of chain dimensions on a test strand is at most $(2Dp)^D$ by encoding basis terms as multisets of placement symbols and formal indices with at most $D$ active labels. The product degree is therefore at most $(2Dp)^D2^{w-w/D}$.

For independent uniform weights, the coordinates for any prescribed rotation are independent uniform subfield elements. A polynomial zero bound on that grid and a union bound give total failure probability at most
$$
 w\, p^{4D}(2w)^{2D}(2Dp)^D\,2^{-w/D}<1.
$$
Here the retained set is specified by its $4D$ omissions, and the factor $(2w)^{2D}$ covers compositions and ordered offsets. The inequality follows from $\log_2 p\le12m$, $\log_2 w\le4m$ and $w/D\ge4096mD$. This proves simultaneous existence. Degree-one strands in particular ensure full row rank on the undeleted lines.


# Recovering the lower bound

Let $V_0$ denote the binary kernel of the trace equations, with dimension $k$. The full rank and the independent offsets give
$$
 k=w(p-r)=2Mw,\qquad 0<k/n=2M/p<1/64.
$$
The filtered exactness passes back through the finite filtrations of Section 4 and then the covered-length filtration. Indeed a cycle's first component can be removed by lifting a boundary until nothing remains. Thus the degree-one homology required by Base vanishes through $D$ for the original graded actions.

Take a seed singleton with binary space $W_0$ in field degree $t$ containing the prescribed $a_0$ with $a_0^4+ca_0^2=b$ and $c^2a_0^2\ne b$. As in Fixed, one can start with its binary span, enlarging the starting field for a chosen point target. Such a root always exists in a finite extension since $z^2+cz+b$ has two different nonzero roots and at most one fails the inequality on taking square roots.

For the affine restriction $x=a_0+su,\ H=sv$ with $u,v\in V_0$ and $s\ne0$, use the stronger equation
$$
 G_0=x^2+x(H^2+H)+a_0^2+cH^2=0 .
$$
Here $H$ denotes the auxiliary coordinate. The scalar factors in the conjugate symbols are removed by diagonal rescaling of movable labels in the penalty pieces, which preserves all the site exclusions. The affine rows pass through $(a_0,0)$, and squaring permutes their conjugates, preserving their span. On a degree drop among cut multiples, first homology vanishing lets one subtract lifts of mixed boundaries, which cancel, and repeated-index boundaries, which contribute squares of the cuts at lower cost. This is the filtered intersection identity of Base, Section 6.1. Its successive quotient embeddings preserve the evaluation of relations even when a lower-degree relation is multiplied again. Hence the parameter system has no nonzero affine consequence at cap $D$.

Use $W_s=W_0+sV_0+s^2\phi(V_0)$ with $\phi(v)=v^2$. The counting argument of Growth, Section 5, excludes at most $8T^2+2T+2^k$ scalars with $T=2^{\dim W_0+2k}$. We have $n\ge2\dim W_0+4k+6$ since $\dim W_0\le t\le D$ and $k<n/64$. Thus some nonzero scalar gives a direct sum preserving the singleton and $1\notin sV_0$. The parametrization $y=x+H^2+H$ gives pairs in this space, injectively in $u,v$. The original polynomial restricts to $G_0^2+cG_0$, so recovery would contradict the affine obstruction.

The balancing lemma in Effective gives a balanced singleton containing the new space in a field of degree
$$
 n'=2n\left\lceil(256(\dim W_0+2k)+32768)/n\right\rceil\le258n .
$$
Its full product span and maximal free sum dimension are available as before. Restriction preserves the obstruction. At each step set $D=\max(2,t)$ for the previous field degree $t$. Then $t\mid n$, the new degree grows strictly, and
$$
 n'\le258wp=O(D^6 m^5)=O(D^6(\log D)^5).
$$
As $\log D\le\log n'$ and recovery needs cap above $D$, the claimed rate follows. $\square$

# Scope and dependencies

This is a written research argument awaiting independent review. It replaces the incidence, separation and trace stages in the earlier papers. It uses the first-letter radius of Polynomial, the cyclic transfer in Effective, and the filtered obstruction, scalar count and balancing of the preceding manuscripts. The construction is existential with large constants. It gives no estimates of typical behavior, no bound for algorithms using uniqueness as an extra rule, and no efficient procedure to find the weights.


# Reproducible checks

Run **verify_axis.py** with **verify_growth.py** and **verify_quantitative.py** in the same directory. The supplied **axis-checks.txt** is the expected output. All arithmetic is integral or over binary fields.

* The script checks 2,796,160 induction sizes through $D=256$, including the active edge and pool bounds. It also checks the grid union estimate, clearance and incidence parameters.
* For a central edge of size nine and nine incident triples, consecutive triples share an outside vertex in cyclic order. The program kills the central vector and works with two labels. It computes (2) by forming each quotient's linear relations in an exterior monomial basis and pulling the dual bases back to the original space. The batches are all pairs from the indicated pool.

| Pool | Internal degree | Source dimension | Joint rank |
|---:|---:|---:|---:|
| 4 | 2 | 552 | 500 |
| 8 | 2 | 552 | 552 |
| 8 | 3 | 5696 | 5696 |

* Before killing the central vector, the same incidence example gives a one-dimensional binary kernel. At degree four the two-label divided-power maps have ranks $1455,465,75,5$ and all positive homology vanishes.
* On a cycle of length 31, with $R=1$, the script checks 83,930 insertions at a fixed origin with an old position at distance at most one. It covers every possible output position of the affected component simultaneously. The maximum extra covered length is two.
* With three weights the direct trace ranks and conjugate ranks agree at 15 and 18 in field degrees 35 and 36. There are 4383 checks of (3), including rotations across the cyclic origin and a composite block count.

The small cases are tests of the mechanisms, outside the sufficient asymptotic parameters. The four-vertex pool is a negative control. These checks do not replace the proofs.
