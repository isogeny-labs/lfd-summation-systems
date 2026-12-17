# Many targets on a single subspace

Fix the ordinary binary curve
$$
 E:\quad Y^2+xY=x^3+A_2x^2+b,\qquad b\ne0
$$
over a finite field. Work in extensions $F=\mathbb F_{2^n}$ with $n=2m$, and put $M=2^m$, $q=M^2$. A balanced space is a binary linear $m$-space $U\subset F$. For each nonzero target coordinate $c$ use the system of binary coordinate equations
$$
 f_c(x,y)=x^2y^2+cxy+c^2(x+y)^2+b=0,\qquad x,y\in U.
$$
We count **distinct coordinates** $c$, not choices of point sign. A singleton target has exactly one ordered zero. Its zero must be diagonal $(a,a)$, with $a\ne0$ and
$$
 c=c(a)=a^2+b/a^2 .
$$

**Theorem.** Along a nested sequence of extensions, at every sufficiently late step there are at least
$$
 2^{n^2/4-O(n^{1.96})}
$$
balanced spaces containing the previous space, each with
$$
 (e^{-1}+o(1))M
$$
singleton targets. Of these, $(e^{-1}/2+o(1))M$ have rational point lifts on $E(F)$ both for the diagonal coordinate and for the target. For **every** singleton target on each such space, the iterative Boolean solving degree is
$$
 \Omega\!\left((n/\log n)^{1/3}\right).
$$
One prescribed singleton can be kept throughout. The other successful target sets are allowed to change. Every chosen space can be continued, with uniform estimates at each step.

Here the degree cap permits binary row combinations and repeated multiplication of consequences below the cap by bits, with Boolean reduction. Recovery means deriving all the individual bit equations of the solution. The argument is invariant under binary basis change, and the reduced basis for a singleton is the same for every monomial order. The uniqueness promise supplies no additional derivation rule. The assertion concerns the coordinate equations alone, without additional point equations.

The proof uses the geometric degree construction of *Cube Root*, the incidence rank estimate of *Abundance* and the counting argument of *Uniform*. We separate the common degree obstruction from the probability calculation.

# Placing the obstruction in the final field

Write $H=\ker\operatorname{Tr}_{F/\mathbb F_2}$. Suppose the previous field has degree $t$ and contains the curve coefficients and a fixed target $c_*\ne0$. Let $W_0$ be the previous singleton for $c_*$ with root $a_*$. Initially any given finite singleton works. To start from just an admissible root, take the span of $a_*$, where
$$
 a_*^4+c_*a_*^2=b,\qquad c_*^2a_*^2\ne b.
$$
The inequality excludes the off-diagonal pairs with zero. The quadratic in $a_*^2$ has two distinct nonzero roots over an extension and at most one violates the inequality. One may enlarge the starting field arbitrarily before the first step to meet the estimates below.

## Size and uniformity of the local construction

Take the parameters of *Cube Root* with digit length denoted here by $h_0$. Set
$$
 \begin{aligned}
 D&=2^t,\qquad h_0=40+7(t+1),\qquad
 w=2t\left\lceil\frac{8h_0}{2t}\right\rceil,\\
 Q&=2^{128}D,\qquad p=Q^3+Q^2+Q+1,\qquad n=wp .
 \end{aligned}
$$
We have $8h_0\le w<9h_0$ since $2t<h_0$. Also $n/t$ is even, so the preceding field lies in $H$. This $n$ is already the final degree. We have $n=O(D^3\log D)$, and $n>4D(G+2R+2)$ for $R=4h_0D$, $G=4R+1$.

Take the incidence space $V\subset F$ of *Cube Root*, Section 5, using the cyclic kernel of *Cyclic*. Explicitly, for each binary word $\gamma$ in that kernel and each $0\le j<w$ impose
$$
 \sum_{i=0}^{p-1}\gamma_i v^{2^{j+wi}}=0 .
$$
Its dimension is $k=wk_0>0$, with
$$
 k_0\le1+2\cdot4^{128+t}+4(29/4)^{128+t}.
$$
This is the carry estimate from *Abundance*, Section 6. The strict inequality $(29/4)^{25}<2^{72}$ and $w=O(t)$ imply $k=O(n^{24/25})$.

We spell out the uniformity used from the earlier degree proof. For any $a,c\in F^*$ with $a^4+ca^2=b$, and nonzero $s\in F$, use
$$
 x=a+su,\qquad h=sv,\qquad y=x+h^2+h,\qquad u,v\in V.
$$
The parameter equations of
$$
 G_0=x^2+x(h^2+h)+a^2+ch^2=0
$$
have no nonzero affine parameter consequence at cap $D$. The following points are important when $a,c$ are chosen only after $V$ has been fixed.

* The auxiliary cubic in *Polynomial* and *Cube Root* works over any perfect coefficient field containing $a,c$. The required conditions $a\ne0$ and $a^2\ne c$ hold by $b\ne0$. Choose that field to be $F$ itself and construct the local table separately for this pair. No generic table with exceptional specializations is needed.
* The pole estimates, endpoint bound, forbidden core intervals and radius use only $D$ and the digit length. For cyclic transfer the shifted coefficients have to be fixed by the $2^n$-power map. This holds on $F$ even if the coefficient period equals the entire cycle. The gap condition above involves no additional factor for that period.
* The enlarged arcs and block labels use just the width interval above. Frozen letters erase at most $3D$ blocks. The neighboring-conflict lemma of *Cyclic* applies independently of the number of labels. Its two cut spaces are the copies of the same binary kernel defining $V$. Scaling by $s$ rescales the movable symbols by nonzero factors, while translation to $a$ changes only the affine parts of the cuts. The cuts pass through $(a,0)$ and their span remains closed under squaring. Thus the filtered intersection argument in *Cube Root* applies with exactly this $V$.

This uses the local degree result before its scalar selection and balancing steps. In particular, only the proof of the obstruction for a given pair uses its own local table. The binary subspace is common.

## One choice of scalar

Restrict $s$ to $V^\perp$ under the absolute trace pairing. There are $2^{n-k}$ candidates. Then $sV$ and its square lie in $H$ by trace invariance. With $\phi$ denoting squaring, put
$$
 W=W_0+sV+s^2\phi(V),\qquad T=2^{\dim W_0+2k}.
$$
The scalar exclusions for the prescribed target cost at most $8T^2+2T+2^k$ choices, as in *Quantitative*, Section 7. Indeed the $T$ polynomials $u_0+Zu+Z^2v^2$ for $u_0\in W_0$ and $u,v\in V$ exclude at most $2T$ choices by nontrivial kernel and $1\in sV$ costs at most $2^k$. Substitution of two entries in $f_{c_*}$ gives degree at most eight. For two varying entries the squared product strictly dominates. With one constant entry $y$, the two coefficients $y^2+c_*^2$ and $c_*y$ cannot vanish together. Constant entries use the preceding singleton, exempting its solution.

Since $k=o(n)$ and $\dim W_0\le t$, the exclusions leave a nonzero candidate for all sufficiently large $t$. Fix one. The sum is direct, $1\notin sV$, and $W\subset H$ is a singleton for $c_*$ with
$$
 r=\dim W=O(n^{24/25}).
$$

For any completion $W\subset U\subset H$ and any singleton target $c$ with root $a\in U$, the above affine restriction lies in $U^2$. It is injective since $h\mapsto h^2+h$ has kernel $\{0,1\}$ and $1\notin sV$. Direct substitution gives $f_c=G_0^2+cG_0$. Thus the restricted binary rows are linear combinations of the rows of $G_0$. Derivations restrict without increasing the cap, since an input bit becomes an affine form. Deriving every solution bit would yield a nonzero affine parameter relation as $k>0$, a contradiction. This proves the bound $>D$ simultaneously for all singleton targets on any completion.

# Two target coordinates in a random completion

For the rest of the proof choose $U$ uniformly from the $m$-spaces of $H$ containing $W$. The next estimate works also for a different seed $W'$ of dimension $r'\le m$. Write $d=m-r'$.

**Lemma.** Suppose $W'\subset H$ is a singleton for each of $j=1$ or $2$ distinct nonzero target coordinates. In a uniform completion of $W'$, the numbers of additional unordered zeros at the $j$ coordinates have joint total variation distance $O(2^{-d})$ from $j$ independent Poisson variables of mean one. The constants are absolute. In particular the joint probability of retaining all singletons is
$$
 e^{-j}+O(2^{-d}). \tag{1}
$$

**Proof.** We give the changes to *Uniform*, Sections 2–5. A color denotes a target. In $H/W'$ associate to each additional pair the span of its classes. For each color the trace cover gives $q/2+O(M)$ ordered pairs in $H^2$. At most $12\cdot 2^{r'}$ have dimension below two by the line bound.

Merge all repeated planes, keeping one ordered representative with one color per plane. A repetition beyond swapping the coordinates of one pair of a single color requires an invertible binary matrix and a shift in $(W')^2$. For different colors the two curves cannot agree after such a map. Indeed the top part forces a permutation of the axes and proportionality factor one, and then the $xy$ coefficient forces equal targets. For one color equality requires also zero shift. Thus by Bézout only $O(2^{2r'})$ ordered pairs across the colors can be involved in such collisions. For the retained counts $N_i$ of each color,
$$
 \lambda_i=4N_i/q=1+O(2^{-d}),\qquad N_i\le q/2
$$
for $m\ge2$, using the trace estimate in *Uniform*. By the containment probabilities $p_h\le(2/M)^h$ for an $h$-space, the retained counts inside the random completion differ from the desired random vector with probability $O(2^{-d})$.

Let $I_\alpha$ count sets of retained planes inside the completion forming a direct sum, with color counts $\alpha=(\alpha_1,\dots,\alpha_j)$. Let $l=|\alpha|$, $\alpha!=\prod_i\alpha_i!$, and $\lambda^\alpha=\prod_i\lambda_i^{\alpha_i}$. The independent-moment comparison is
$$
 \sum_\alpha 2^{|\alpha|}\left|\mathbb E I_\alpha-\lambda^\alpha/\alpha!\right|
 =O(2^{-d}). \tag{2}
$$
To see this, fix a sequence of $l$ colors in grouped order with these multiplicities. The count of ordered lists failing directness is at most
$$
 4\cdot2^{r'}4^l(q/2)^{l-1}
$$
for $l\ge1$, by the first-failure line bound of *Uniform* for the specified color. Each independent set gives $\alpha!$ such orderings. Using
$0\le (2/M)^{2l}-p_{2l}\le 4^l2^{-d}(2/M)^{2l}$
gives absolute moment error at most $9\cdot8^l2^{-d}/\alpha!$. Summing uses $\sum_{|\alpha|=l}1/\alpha!=j^l/l!$.

As in *Uniform*, let $B_l$ count an independent unordered $l$-set of contained planes with one additional distinct contained plane meeting its sum nontrivially. For each of at most $j^{l+1}$ specified color sequences, order the prefix and use the same two counts as there. An increase of one costs at most $12\cdot2^{r'+2l}$ choices after the prefix. For a zero increase write the new pair as the sum of a seed translation and binary matrix images of the earlier pairs. For every such pattern there are at most $17(q/2)^{l-1}$ possible prefixes. In fact a rank-one matrix gives two line intersections. With two invertible matrices the two quartics in one input can coincide for at most one value of the other input by absence of translation symmetry. A sole invertible matrix would repeat an already merged plane. These arguments permit different specified colors. Summing ordered lists over colors before dividing by $l!$ therefore gives
$$
 \mathbb E B_l\le\frac{j^{l+1}}{l!}
 \left(24\cdot 8^l2^{-d}+34\cdot32^l2^{-2d}\right).
$$
In particular $\sum_{l\ge1}3^l\mathbb E B_l=O(2^{-d})$.

When the contained family is independent, $I_\alpha$ is the product of binomial coefficients of its color counts. Multivariate inversion has absolute column sums $2^{|\alpha|}$ by multiplying the one-variable formulas. On the complementary event each independent subset extends to a maximal one with a further plane meeting its sum. Thus the discarded weighted count is bounded by $\sum_l3^l B_l$ pointwise, including the empty subset. Applying inversion on the independent event and (2) proves the conclusion for independent Poisson means $\lambda_i$. Coupling the means to one and restoring exceptional pairs proves the lemma. $\square$

# Conditioning on new diagonal roots

The common seed need not be a singleton for any of the new targets before their roots are added. We show that, for almost all choices, adjoining the candidate roots gives exactly the seeds required by (1).

Write $R_0=2^r=|W|$. Consider $j=1,2$ ordered candidates $a_1,\ldots,a_j\in H$. Outside at most
$$
 O(R_0^2 q^{j-1}) \tag{3}
$$
tuples, the classes modulo $W$ are independent, the targets $c(a_i)$ are defined, nonzero and distinct, and
$$
 W'=W+\langle a_1,\ldots,a_j\rangle_{\mathbb F_2}
$$
is a singleton at every one of these targets.

Dependence costs $O(R_0q^{j-1})$ choices. The coordinate exclusions cost $O(q^{j-1})$ since each target has at most two nonzero diagonal roots and $c(a)=0$ has at most one. To treat extra pairs, take formal variables in place of the $a_i$. Fix a target variable $z=a_i$. For a pair in $W'$ write
$$
 x=P+\epsilon z,\qquad y=Q'+\delta z ,
$$
where $\epsilon,\delta\in\mathbb F_2$ and $P,Q'$ are affine forms in the other candidate, if present, with constants in $W$ and binary linear coefficients. Work over the rational function field in the other variable. Apart from the prescribed formal pair $(z,z)$, $f_{z^2+b/z^2}(x,y)$ is a nonzero Laurent polynomial in $z$.

* If neither entry moves and $P\ne Q'$, the leading term is $(P+Q')^2z^4$. For equal entries the coefficient of $z^2$ is $P^2$ unless both are zero, when the value is $b$.
* If precisely one entry moves, the term of degree six has coefficient one.
* If both move, the degree-four terms from the squared product and the mixed product cancel. The coefficient at degree four is then $(P+Q')^2$. For $P=Q'$ the expression reduces to $P^4+(z^2+b/z^2)P^2$, nonzero unless $P=0$.

After multiplication by $z^4$ the polynomial has total degree at most ten. Each pattern therefore excludes at most $10q^{j-1}$ tuples in $F^j$ by the polynomial zero bound. There are at most $j(2^j R_0)^2$ patterns, proving (3). The argument tests identities before specialization, so even exceptional values of the other root are accounted for.

# Concentration of the number of targets

Let $B\subset H$ be any deterministic filter on candidate roots. Write $\beta=2|B|/q$ and let $Y_B$ count the nonzero $a\in B\cap U$ with $c(a)\ne0$ for which $U$ is a singleton at $c(a)$. Two successful roots cannot share a target, so this is also a count of distinct target coordinates. We claim
$$
 \mathbb E(Y_B/M)=\beta e^{-1}+O(R_0/M),\qquad
 \operatorname{Var}(Y_B/M)=O(R_0/M). \tag{4}
$$

For $j=1,2$ the independent tuples modulo $W$ are contained in $U$ with probability
$$
 p_j=\prod_{i=0}^{j-1}\frac{2^{m-r}-2^i}{2^{n-1-r}-2^i}
 =(2/M)^j(1+O(R_0/M)).
$$
Conditionally the law is uniform among completions of $W'$. For tuples outside (3), apply (1) to this seed of dimension $r+j$. Their total contribution to $\mathbb E Y_B^j$ is
$$
 \big(|B|^j+O(R_0^2 q^{j-1})\big)p_j
 \big(e^{-j}+O(R_0/M)\big).
$$
This means a sum with a uniform error per tuple, including when $B$ is small. Exceptional independent tuples cost at most $O(R_0^2 q^{j-1}p_j)$. Dependent tuples must be counted differently because of their larger containment probability. In each realized $U$ at most $R_0$ single roots and at most $3R_0M$ ordered pairs are dependent modulo $W$, by testing either root or their sum for membership in $W$. Dividing by $M^j$ proves
$$
 \mathbb E (Y_B/M)^j=(\beta e^{-1})^j+O(R_0/M)
$$
and hence (4). In particular, with probability $1-O((R_0/M)^{1/2})$ the normalized count differs from $\beta e^{-1}$ by at most $(R_0/M)^{1/4}$, by the second moment about that value.

## Rational lifts

Take $B=H$ for the total count. For the lifted count use
$$
 B_E=\{a\in H\setminus\{0\}:\operatorname{Tr}(a+A_2+b/a^2)=0\}.
$$
This is the criterion for $a$ to be the coordinate of a rational point, obtained by dividing the curve equation by $a^2$. For $c=c(a)\ne0$, we have
$$
 b/c^2=(a^2/c)^2+a^2/c,\qquad
 \operatorname{Tr}(c)=\operatorname{Tr}(a+b/a^2).
$$
Thus the rationality condition at $c$ is identical. The ordinary doubling formula gives $x(2P)=a^2+b/a^2$ when $x(P)=a$, so the target is actually reached by doubling a rational lift. Opposite signs on $P$ yield opposite target signs.

Put $\eta=\sqrt b\ne0$ and $\chi(x)=(-1)^{\operatorname{Tr}(x)}$. On $H$ the second trace test uses $A_2+\eta/a$. Consequently
$$
 4|B_E|=\sum_{a\in F^*}(1+\chi(a))(1+\chi(A_2)\chi(\eta/a))=q+O(M).
$$
The two single character sums are $-1$ before constant factors. The mixed sum is a binary Kloosterman sum of magnitude at most $2M$ by the Weil bound. Equivalently the cover $z^2+z=x+\eta/x$ has two simple poles of the right side, hence genus one, with one rational point above each pole. Its Hasse–Weil estimate gives the bound. This proves $\beta_E=1/2+O(1/M)$.

# Completing the tower

By (4) both counts have the asserted asymptotics outside a set of probability $o(1)$. Independently of this estimate, the probability of retaining the prescribed singleton is $e^{-1}+O(R_0/M)$ by *Uniform*. No independence of these events is needed. We can also require full product span. As in *Abundance*, failure has probability at most
$$
 2^{2m+2(m-r)-(m-r)(m+r-1)/2}=2^{-\Omega(m^2)}.
$$
This follows by exposing a basis extending $W$ and summing over nonzero functionals whose product pairing could make the entire space totally isotropic. Containment in $H$ then gives maximal free sum dimension for every nonzero $c$ since $\{z^2+cz:z\in F\}=c^2H$ and $c^2U^2\subseteq c^2H$, with $U^2$ denoting the set of squares.

A fraction $e^{-1}+o(1)$ of all completions therefore satisfies the two count estimates, the product requirement and the prescribed singleton. There are at least $2^{(m-r)(m-1)}$ completions by taking graphs from a fixed $(m-r)$-space to a complementary $(m-1)$-space in $H/W$. Since $r=O(n^{24/25})$, this gives the claimed number. Each successful space is a valid next seed for $c_*$. The degree sequence depends only on previous degrees. The cap exceeds $D$ and $n=O(D^3\log D)$, proving the simultaneous rate. $\square$

# Scope

The degree result depends on the earlier lower-bound manuscripts and awaits independent review. The counts refer to many targets on each constructed space, along rapidly growing field degrees. Even on such a space these targets form a vanishing fraction of all field elements. This gives no typical running-time estimate. The concentration argument by itself uses only the small seed and the trace hyperplane, independent of the lower-bound construction.

# Reproducible checks

Run `verify_many.py` with Python 3.10 or newer alongside `verify_abundance.py` and compare with `many-checks.txt`. The program checks the tower inequalities for preceding degrees 1 through 256. It then uses the field of order 256 in the polynomial basis of modulus 0x11b. The entries below are bit patterns. The last two columns sum the total and liftable singleton target counts over all completions.

| $b$ | $A_2$ | Seed basis | Completions | All | Liftable |
|----:|------:|:-----------|------------:|----:|---------:|
| 20 | 0 | 2 | 1395 | 7638 | 3450 |
| 20 | 32 | 2, 5 | 155 | 854 | 461 |
| 1 | 0 | 2 | 1395 | 7415 | 3709 |

The checker scans all nonzero targets and counts an off-diagonal pair in both orders. It compares the singleton set with the one obtained by scanning diagonal roots. It verifies both second moments by ordered root pairs, checks the containment counts by the rank modulo the seed, and tests that exceptional independent pairs cannot jointly succeed. It compares the trace criterion and doubling formula with rational point enumeration. The finite examples test identities, not the asymptotic constants or the degree obstruction.
