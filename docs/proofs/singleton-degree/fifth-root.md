# Result

**Theorem.** For every fixed pair of nonzero coefficients $b,c$ in a finite binary field, there is a nested tower of extensions $\mathbb F_{2^n}$ with nested binary subspaces $U$ of dimension $n/2$ such that
$$
 (xy)^2+cxy+c^2(x+y)^2+b=0,\qquad x,y\in U
$$
has the same unique ordered zero throughout, and the iterative Boolean solving degree of its coordinate equations is
$$
 \Omega\!\left((n/\log n)^{1/5}\right).
$$
The prescribed-root and fixed-target options of the earlier fixed-coefficient note remain available. One can also require full product span and maximal free sum dimension.

We allow arbitrary binary row combinations and repeated multiplication of relations below the cap by bits, reducing squares. Recovery means deriving the bit equations of the point. These equations are the reduced basis in any monomial order, and invertible changes of binary coordinates preserve the cap. The theorem concerns derivations from the given equations. Using the promise itself to infer that the two coordinates coincide is an extra operation.

The preceding paper **One Axis** obtains a near sixth-root bound. We retain its single relative trace, filtration by covered length, and transfer to a balanced singleton. We replace its incidence lemma. The new design has $O(D^3)$ sites for cap $D$ and uses an explicit family of lines. The proof charges the number of vertices deleted at the specific homological degree where exactness is needed.

# A cubic site budget

For a label space $J$ over a field $k$ of characteristic two, a site has algebra $k\oplus J$ with $J^2=0$. Sites multiply freely across the tensor factors. A row acts on each label by multiplication by the sum of its placements with the indicated row coefficients. For a basis $l_i$ of the action space the divided-power complex has differential
$$
 d(u[\alpha])=\sum_{i:\alpha_i>0} l_i u[\alpha-e_i].
$$
Its homological degree is $|\alpha|$ and its internal degree is $\deg u+|\alpha|$. Call the actions exact through $D$ when every positive homology group vanishes in internal degrees through $D$.

**Lemma.** Let $D\ge2$ and let $q$ be the least power of two at least $2048D$. Put $M=q^3$ and $h=128M$. There is a binary row space $C$ on $h$ sites of dimension at least $h-M$ such that the actions $C\otimes J$, after scalar extension, are exact through $D$ for every finite-dimensional $J$. Every subspace of these actions works as well.

## The lines

Choose a set $T\subset\mathbb F_q$ of size 128. On the vertices of $\mathbb F_q^3$ take lines
$$
 \{(x,ax+b',(a^2+t)x+c'):x\in\mathbb F_q\},
 \qquad a,b',c'\in\mathbb F_q,\quad t\in T .
$$
The distinct lines are the $h$ edges of a hypergraph. They have $q$ vertices each and meet pairwise at most once. We use only the binary vertex sums $v_e$ of the edges as columns. Their kernel $C$ has the stated dimension.

The key bound is that for a vertex $v$ off an edge $e$, at most $B=256$ of our edges through $v$ meet $e$. Indeed, write $e$ as $(x,ux+y)$ with $u,y\in\mathbb F_q^2$, and $v=(x_0,z)$. The possible slopes of edges joining $v$ to points of $e$ are
$$
 u+(ux_0+y-z)/(x-x_0),\qquad x\ne x_0 .
$$
The numerator is nonzero. These slopes lie on a line in the slope plane. Each parabola $(a,a^2+t)$ meets this line in at most two points, including the case of a vertical line. Through $v$ each slope gives at most one edge. This proves the bound, which persists when deleting edges and deleting vertices globally.

# The degree adjustment

We spell out the algebra from **Growth**, Section 2, to specify where the homological degree matters. Use disjoint lists $A$ of active edges and $Z$ of edges whose vectors are set to zero. In the space $V$ on the vertices put
$$
 W=V/\langle v_z:z\in Z\rangle,\quad P=\Lambda(W\otimes J),
 \quad L_e=\bar v_e\otimes J,\quad I_e=(\Lambda^2 L_e),\quad
 Q=P/\sum_{e\in A}I_e .
$$
The exterior algebra is commutative in characteristic two. Let $E$ be the exterior algebra on formal copies of $J$ for the active edges and $S$ the corresponding tensor product of site algebras. The edge vectors give a map $E\to P$. For each site take a minimal graded free resolution of $k\oplus J$ over $\Lambda J$. Tensor over the field and extend scalars from $E$ to $P$, giving a complex $F$. It has zeroth homology $Q$.

Let $N$ be the kernel of the linear generator map $E_1\to P_1$. The homology of $F$ is $\operatorname{Tor}^{\Lambda N}(S,k)$ tensored with the exterior algebra on a complement of the image in $P_1$. Indeed splitting the generator map makes $P$ a sum of shifted copies of $E/(N)$ and the tensor of the one-generator resolutions resolves this quotient over $E$. The differentials in those resolutions are multiplication by the generators, giving exactly the divided-power complex.

**Degree shift.** If $H_1(F)$ vanishes through internal degree $c$, then for every $j\ge1$,
$$
 H_j(F)_l=0\qquad\text{when }l\le c+j-1 . \tag{1}
$$
To prove this choose a free cover $G\to S$ over $\Lambda N$ by lifting a basis modulo the generators. For its kernel $K$, the first Tor is $K/(N)K$, so $K$ is zero through $c$ by degree induction. For $j\ge2$ the relevant Tor of $S$ is the Tor of $K$ at index $j-1$. The divided-power term there uses a coefficient in degree $l-j+1\le c$, proving the assertion. The unused exterior complement cannot decrease internal degree. The free cover is still free on restriction to a smaller generator space and still an isomorphism through $c$, proving the subspace assertion once exactness is established.

When the active vectors are nonzero in $W$, first homology vanishes in degree $d$ if each relation
$$
 \sum_{e\in A}y_e=0,\qquad y_e\in (I_e)_d \tag{2}
$$
is generated by placing a common product from $I_e I_f$ in two components. Indeed the resolution for each individual site remains exact after extension since $P$ is free over $\Lambda L_e$. Its second differential accounts for representations of zero inside that site. Mixed second differentials give precisely the product relations between sites.


# Successive restrictions

Keep $D$ fixed. For every hypergraph with the two intersection properties of Section 2, prove vanishing of $H_1(F)$ through $d$ by induction on $0\le d\le D$, assuming
$$
 |Z|\le D-d,\qquad |f|\ge K_d=1024(D+d)\quad(f\in A\cup Z).
$$
This time the size condition includes the edges set to zero. Every active edge has a vertex outside all those edges by pairwise linearity, so its vector is nonzero modulo them. The cases $d=0,1$ follow from the resolution degrees. The assertion at lower caps applies to the current lists as well. For (2) in degree $d$, fix $e\in A$.

## Neighborhoods and private pivots

For each $a\in e$ let $N_a$ consist of $a$ and the union of all other edges containing it. We have $e\cap N_a=\{a\}$. An outside vertex belongs to at most $B$ such neighborhoods by the point-line bound. If a different edge $f$ misses $a$, it loses at most $B$ vertices on deletion of $N_a$. Indeed each loss requires a distinct edge through $a$ meeting $f$. An edge containing $a$ is deleted entirely.

For each edge of $Z\cup\{e\}$ choose a pivot vertex on that edge outside all the others of this list. Such vertices exist because an edge meets at most $|Z|$ others in this list, each in at most one vertex. Exclude from $e$ its pivot, all vertices on old edges in $Z$, and all $a$ with $N_a$ containing a pivot of an edge in $Z$. This excludes at most $1+(B+1)|Z|$ vertices. Choose a pool $U$ of $512D$ remaining vertices. The size bound guarantees this many.

Set the vector of $e$ to zero as well, leaving the other active edges. For $T\subset U$ of size at most $d$, delete the union of $N_a$ for $a\in T$. Denote the resulting quotient and extended resolution by $Q_T,F_T$. In particular
$$
 Q_\varnothing=P/(L_e,\ I_f:f\in A\setminus\{e\}).
$$
A new active edge disappears exactly when it contains a selected vertex. Otherwise it loses at most $B|T|$ vertices, strictly fewer than its size. Every edge in $Z$ also loses at most $B|T|$, since the selected vertices avoid these edges. The central edge loses just $|T|$. The two intersection bounds still hold.

All chosen pivots survive. In the quotient vertex space, deleting the pivot coordinates gives a basis consisting of the images of the other surviving vertices. To see this, the relations have the identity matrix on the pivot columns, even when some nonpivot vertices of several killed edges disappear. Under further deletion, the map in these bases retains each surviving basis vector and sends each deleted one to zero. Thus the bases are compatible. For each formal resolution factor, further deletion preserves it when its active edge survives, and otherwise keeps the unit and kills positive resolution degrees. These maps on the extended complexes are chain maps because the disappearing edge projects to zero. They compose.

## Detection in degree $l$

Let $2\le s\le d$ and $l=d-s$. We need injectivity of
$$
 (Q_\varnothing)_l\longrightarrow
 \bigoplus_{T\subset U,\ |T|=s}(Q_T)_l . \tag{3}
$$
It suffices to prove, for every fixed $T_0$ of size $b<s$, injectivity of
$$
 (Q_{T_0})_l\longrightarrow
 \bigoplus_{a\in U\setminus T_0}(Q_{T_0\cup\{a\}})_l . \tag{4}
$$
Indeed, if a class vanishes after every $s$ deletions, (4) applied in decreasing order of $b$ forces all the earlier images to vanish.

For (4), form the double complex in internal degree $l$ with terms at $(i,j)$
$$
 \bigoplus_{\substack{I\subset U\setminus T_0\\|I|=i}}
 (F_{T_0\cup I})_{j,l},\qquad 0\le i\le l+1 ,
$$
where $j$ denotes resolution degree. The horizontal differential adds a vertex to $I$ and sums the projections, starting at the empty set. The vertical one lowers $j$. The total cochain degree is $i-j$. All terms have $b+i\le s-1+l+1=d$. There is no need to project beyond this range.

**Horizontal calculation.** For a fixed resolution degree use the common bases above. A basis term at $I=\varnothing$ involves at most $l$ factors counting exterior letters and formal resolution factors of positive degree. Each exterior letter is lost under at most $B$ individual vertex choices. Each positive formal factor is lost under at most one, since its edge meets $e$ at most once. Throughout the truncated complex a term survives exactly when all choices avoid its forbidden list. Every basis term in a further quotient has such an antecedent. There is at least one avoiding choice since $512D-b>Bl$. Thus each term gives the augmented simplex on the avoiding choices, truncated after column $l+1$, exact through column $l$. The free resolution degrees satisfy $j\le l$ since each positive homological step costs at least one internal degree. The horizontal calculation therefore gives zero total cohomology in total degree zero.

**Vertical calculation.** Taking resolution homology first, the second page at $(0,0)$ is the kernel of (4). It has no incoming higher differential. For each possible outgoing differential of length $i\ge2$ its target is $(i,i-1)$. For $2\le i\le l+1$ set
$$
 c=l-i+2,\qquad d-c=s+i-2 .
$$
Then $1\le c<d$. At column $i$ each surviving edge, including those whose vectors are killed, has at least
$$
 K_d-B(b+i)\ge K_d-2B(s+i-2)\ge K_c
$$
vertices, because $b+i\le s-1+i\le 2(s+i-2)$. Also $|Z|+1\le D-c$. The inductive hypothesis gives first homology vanishing through $c$ on these systems. By (1), homology at index $i-1$ vanishes in internal degree $l=c+i-2$. Thus every target already vanishes on the first page. When $l=0$ there are no higher targets. The bounded double complex forces the kernel at $(0,0)$ to vanish, proving (4) and (3).

## Removal of the central component

Return to (2) and suppose $y_e\in (L_e)^s$, beginning with $s=2$. Its class modulo $(L_e)^{s+1}$ is in
$$
 \Lambda^s L_e\otimes P/(L_e).
$$
Choose $s$ distinct basis labels, and match them to any $s$ distinct vertices of $U$. Apply the corresponding exterior contractions to (2) before setting $e$ to zero. They are well-defined modulo the old killed vectors because no matched vertex lies on their edges. Project the result to $Q_T$ for the set $T$ of the matched vertices.

On the central component all derivatives must hit the $s$ displayed factors, and precisely the matched coefficient survives. A higher layer retains a factor from $L_e$ and disappears. On another component $y_f$ there are two required factors from $L_f$. If $f$ contains a matched vertex, at most one contraction can hit these factors, since $f$ meets $e$ at most once. The whole edge is deleted, so the other factor vanishes. If $f$ contains no matched vertex, its two factors still form a relation in the projected quotient. This proves vanishing of the chosen coefficient under all maps in (3).

Consequently every coefficient is zero in $Q_\varnothing$. Lift its expression modulo $(L_e)$ in the sum of the other edge ideals and multiply back by the $s$ central factors. The lifted terms belong to $I_e I_f$ for the respective other edges. Subtract the corresponding pair relations to place $y_e$ in $(L_e)^{s+1}$. Iterate up to $s=d$ and remove the now zero component. Repeat with the shorter active list. This proves the claimed generation of relations and completes the induction. The original lines satisfy $q\ge K_D$ with $Z$ empty, proving the lemma. $\square$


# Transfer to summation systems

We give the parameters and check the uses of the old incidence bound. Start with a singleton space in seed degree $t$ containing the fixed coefficients in its field and the diagonal coordinate $a_0$ in its space. As in **Fixed**, one can choose $a_0$ with $a_0^4+ca_0^2=b$ and $c^2a_0^2\ne b$, taking its binary span initially. The first equation has two distinct solutions in the algebraic closure, at most one excluded by the second condition. One can enlarge the initial field to include a prescribed point target.

Set $D=\max(2,t)$ and use $M,h$ of Section 2. Let
$$
 m=20+\lceil\log_2(D+1)\rceil,\qquad R=4mD,\qquad G=4R+1,\qquad L=8R,
$$
$$
 w=t\left\lceil4096mD^2/t\right\rceil,\qquad p=h+4D,\qquad
 r=p-2M,\qquad n=wp .
$$
In particular $r\le h-M$ since $4D\le M$. We have $DL\le w\le8192mD^2$, $n>4D(G+2R+2)$ and $t\mid n$.

**Local part.** Use the radius $R$ from **Polynomial** and the transfer in **Effective**. The filtration in One Axis, Section 3, depends on the component expansion staying between its first site and its last site plus $R$. Because $G<L$, forward arcs of length $L$ from the input sites cover the interval of the component through its last position plus $L$. A nonnormal insertion is within $R$ of an old site. Hence insertion and re-expansion together add at most $2R$ in covered length, strictly less than $L$. The equality pieces for the penalty given by weight times $L$ minus covered length have exactly the separated-site actions there. No incidence estimate enters this step.

**Trace part.** As in One Axis, Section 4, on each frozen piece the divided-power differential preserves total multiplicities of labels and offsets modulo $w$. Rotate the width-$w$ blocks on the whole strand to start just after a largest offset gap. With at most $D$ occupied or indexed offsets, this gap has length at least $w/D\ge L$. Interactions across blocks vanish on the active support. At most $3D$ blocks are damaged by frozen neighborhoods and at most another $D$ become fixed under the filtration retaining first insertions. This leaves at least $h=p-4D$ blocks. Extra blocks can be set aside by a degree filtration. The lemma applies to $r$ binary rows on the retained blocks for all labels simultaneously.

For clarity, choose weights $\beta_u\in F=\mathbb F_{2^n}$ imposing
$\operatorname{Tr}_{F/\mathbb F_{2^w}}(\beta_u v)=0$ for $1\le u\le r$. For a rotation $a$ the columns of their conjugate-coordinate matrices are the $2^{b'}$ powers of the columns $(\gamma_u^{2^{wj}})_u$ where $\gamma_u=\beta_u^{2^a}$, $j$ indexes blocks and $b'\le w-w/D$ indexes rotated offsets. On the subfield coordinate grid the unsquared columns are given by invertible Moore linear forms. Over the algebraic closure they can be specialized to the common binary rows from the lemma, certifying nonzero products of differential minors. Binary entries are fixed by all the required powers. The original union bound on the failure probability is
$$
 w\,p^{4D}(2w)^{2D}(2Dp)^D2^{-w/D}<1.
$$
Indeed $\log_2 p\le12m$ since $q<4096D$ and $p=128q^3+4D$, and $\log_2 w\le4m$. This handles all rotation and deletion tests, and degree one gives full row rank. Only the intermediate incidence matrix is explicit. The simultaneous choice of trace weights is still existential.

The trace kernel $V_0$ has dimension $k=2Mw$ with $0<k/n<1/64$. Exactness through the cap passes back through the finite filtrations. On the affine restriction $x=a_0+su,\ H=sv$ for $u,v\in V_0$, the row scalings are invertible on the separated-site pieces and the affine cut span is closed under squaring. Thus the first-homology lifting argument of **Base**, Section 6.1, gives no nonzero affine parameter consequence at cap $D$ for
$$
 G_0=x^2+x(H^2+H)+a_0^2+cH^2=0 .
$$
In particular the filtered intersection identity controls repeated uses of degree falls.

**Singleton and nesting.** The scalar exclusion count in One Axis, Section 5, needs $n\ge 2\dim W_0+4k+6$ for the seed space $W_0$. This follows from $\dim W_0\le t\le D$ and the parameters above. It gives a scalar $s\ne0$ for which $W_0+sV_0+s^2\phi(V_0)$ is a direct sum preserving the singleton and $1\notin sV_0$, with $\phi(v)=v^2$. The injective affine parametrization using $y=x+H^2+H$ lands in the enlarged space, and the summation polynomial restricts to $G_0^2+cG_0$. The obstruction survives the balancing extension by restriction. This gives a balanced singleton containing the old instance in degree
$$
 n'\le258wp=O(D^5\log D).
$$
The balancing lemma also gives the asserted product and sum properties. The degree increases strictly, so iterating with the previous degree as the next $t$ and using $\log D\le\log n'$ proves the theorem. $\square$

# Scope

This lower bound holds on the constructed subsequence. It gives no typical-case estimate or running-time lower bound. Its dependence on the preceding local and transfer results is essential. The full argument remains a research draft pending independent review.


# Reproducible checks

Use **verify_fifth.py** with **verify_quantitative.py** in the same directory and compare with **fifth-checks.txt**. The script uses integer arithmetic and finite fields.

* The program checks the site, width, clearance and grid budgets for caps two through 256. Across six outer caps it checks 3,152,136 higher differential targets, taking the largest permitted base deletion size $b=s-1$.
* For smaller fields, the script constructs lines with one, two or three parabolas. It checks pairwise linearity and the count through each external vertex. Translation of the last two coordinates preserves the family, so the tested central lines use both intercepts zero.

| Field order | Parabolas | Lines | External point tests | Maximum count |
|---:|---:|---:|---:|---:|
| 4 | 1 | 64 | 240 | 1 |
| 8 | 2 | 1024 | 8064 | 3 |
| 16 | 3 | 12288 | 195840 | 5 |

* The quotient test uses two labels, a central edge of size twelve and two previously killed edges. The latter lose coordinates under projection, and both of their pivots occur in active edges. The program eliminates pivots explicitly. It compares projection after elimination with elimination after projection across 232 transitions between 93 quotients. It verifies injectivity of 37 families of one-vertex extensions in degree two by computing dual bases of the projected quotients and pulling them back.
* For the direct restriction to all pairs from an eight-vertex pool, the joint rank equals the source dimension $1023$. Using only four vertices gives rank $971$ and a kernel of dimension $52$.

The small geometric and quotient examples use parameters below the sufficient sizes. They check specific parts of the proof and a negative control. They do not check the asymptotic conclusion by enumerating its instances.
