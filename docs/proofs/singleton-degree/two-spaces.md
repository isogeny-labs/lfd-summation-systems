# Two different linear subspaces

Fix an ordinary binary curve
$$
 E:\quad Y^2+xY=x^3+A_2x^2+b_0,\qquad b_0\ne0 .
$$
In a finite extension $F=\mathbb F_q$ of its coefficient field, with $q=2^n=M^2$, $n=2m$, consider
$$
 f_{b,c}(x,y)=x^2y^2+cxy+c^2(x+y)^2+b,\qquad b,c\in F^* .
$$
Let $\mathcal T$ denote the nonzero rational target coordinates of $E(F)$. For binary $m$-spaces $U,V$ put
$$
 X_c=\#\{(x,y)\in U\times V:f_{b_0,c}(x,y)=0\}.
$$
We count ordered coordinate pairs. Both spaces contain zero. If $U=V$, an ordered singleton must be diagonal. We show that allowing two different linear spaces gives a positive proportion of genuine off-diagonal singletons without using cosets to distinguish the summands.

**Theorem.** Along a nested sequence of extension fields one can choose nested pairs, with at least
$$
 2^{n^2/2-O(n^{1.96})}
$$
choices of $(U,V)$ extending the preceding pair at every sufficiently late step, with the following simultaneous properties.

1. The dimension of $U\cap V$ is $O(n^{24/25})$. Trace is nonzero on each space.
2. The empirical law of $X_c$ over $c\in\mathcal T$ tends to $\operatorname{Pois}(1)$ in total variation. In particular $(1/(2e)+o(1))q$ distinct rational target coordinates have exactly one ordered solution, with $x\ne y$ and compatible rational point lifts. A prescribed singleton on the original pair of spaces can be retained at all stages, including an off-diagonal one.
3. For every $b,c\ne0$ and every $\alpha,\beta\in F$, obtaining a reduced Boolean Gröbner basis of the coordinate equations on $(\alpha+U)\times(\beta+V)$ requires iterative degree
$$
 \Omega\!\left((n/\log n)^{1/3}\right)
$$
for every binary basis and monomial order, including refutation for empty systems.

The cap allows binary linear combinations and repeated multiplication of consequences below the cap by bits with Boolean reduction. The field equations are included in the ideal. No extra equations imposing rationality or an ordering are used.

# Enlarging two seeds

Start with a pair $U_0,V_0$ in a field of degree $t$ with exactly one ordered solution for prescribed $b_*,c_*\ne0$. These coefficients and both curve parameters lie in that field. The two starting dimensions may differ. If necessary enlarge the initial field before the first step.

For example, to start on the fixed curve, choose a rational nonzero target coordinate $c_*$ after a finite extension and put $b_*=b_0$. Over the algebraic closure take an affine point $(x_*,y_*)$ of $f_{b_*,c_*}=0$ outside the lines $x=0$, $y=0$, $x=y$, $x=\sqrt{b_*}/c_*$, $y=\sqrt{b_*}/c_*$. This is possible by geometric irreducibility and the finite line intersections proved below. A finite extension contains both coordinates. The respective binary spans have just that ordered solution, and the lifting criterion below applies.

## A common subspace in the two seeds

Use *Translates*, Section 3, with
$$
 \begin{aligned}
 D&=2^t,\qquad h_0=40+7(t+1),\qquad
 w=2t\lceil8h_0/(2t)\rceil,\\
 Q&=2^{128}D,\qquad n=w(Q^3+Q^2+Q+1).
 \end{aligned}
$$
Then $n/t$ is even and $n=O(D^3\log D)$. Denote the incidence space there by $J\subset F$. Its dimension $k$ is positive and at most $O(n^{24/25})$. In fact $k$ tends to infinity since it is the width $w$ times a positive incidence rank.

Choose $s\ne0$ in the trace annihilator of $J$, put $Z=sJ+(sJ)^2$, where squares denote elementwise squares, and set
$$
 A=U_0+Z,\qquad B=V_0+Z .
$$
We can arrange that $1\notin sJ$, that $(U_0+V_0)+sJ+(sJ)^2$ is a direct sum of its three displayed summands, and that the prescribed singleton is preserved on $A\times B$.

Indeed set $T=2^{\dim(U_0+V_0)+2k}$. There are $2^{n-k}$ scalar candidates. Nontrivial kernels of the map given by $d+Su+S^2v^2$, for $d\in U_0+V_0$, $u,v\in J$, exclude at most $2T$ scalar values. Membership $1\in sJ$ costs at most $2^k$ more. For singleton preservation consider only pairs of these polynomials with constants respectively in $U_0,V_0$. Apart from the prescribed constant pair, substituting into $f_{b_*,c_*}$ gives a nonzero polynomial of degree at most eight. When both entries vary, the squared product dominates. With one constant entry $y$ the coefficients $y^2+c_*^2$ and $c_*y$ cannot vanish together. For two constants use the given singleton condition on $U_0\times V_0$. Thus at most $8T^2$ further candidates are excluded, leaving a nonzero choice since $\dim(U_0+V_0)\le t$ and $t+k=o(n)$.

The preceding field lies in the trace kernel by the even relative degree, and $Z$ does also by the choice of $s$. We have
$$
 A\cap B=(U_0\cap V_0)+Z,\qquad
 2k\le\dim(A\cap B)\le r=\max(\dim A,\dim B)=O(n^{24/25}).
$$

## Independent completions

Let $U,V$ be independent uniform $m$-spaces containing $A,B$, respectively. Put $R=2^r$ and $\varepsilon=R/M$. For a seed of dimension $a$ the probability that a fixed $h$-space in its quotient is contained in the random completion modulo the seed is
$$
 p_a(h)=M^{-h}\prod_{i=0}^{h-1}
 \frac{1-2^{i+a}/M}{1-2^{i+a}/q}
$$
for $h\le m-a$ by counting independent lists, and zero above this range. In particular
$$
 0\le M^{-h}-p_a(h)\le 2^h\varepsilon M^{-h}. \tag{1}
$$
The bound follows by summing the numerator deficits. For joint requirements of ranks $h_1,h_2$ in the two quotients the probability is a product and is at most $M^{-h_1-h_2}$.

An element outside both seeds lies in $U\cap V$ with probability at most $1/q$. For elements of just one seed the bound is $1/M$. Thus
$$
 \mathbb E|(U\cap V)\setminus(A\cap B)|\le1+2\varepsilon.
$$
Any strict growth adds at least $2^{2k}$ elements, so $U\cap V=A\cap B$ with probability $1-o(1)$. The probability of either completion staying in the trace kernel is at most $2\varepsilon$, by exposing the basis extensions one vector at a time.

# A two-coordinate counting lemma

For this section fix $b\ne0$ and take one or two distinct targets $c_i\ne0$, with $1\le i\le j\le2$. Write $Y_i$ for the number of ordered solutions on $U\times V$ at target $c_i$ **outside** $A\times B$.

**Lemma.** The law of $(Y_i)$ differs from that of $j$ independent Poisson variables of mean one by $O(\varepsilon)$ in total variation. The constants are absolute.

## Retaining distinct pairs of classes

For each target the smooth completion in $\mathbb P^1\times\mathbb P^1$ has bidegree $(2,2)$. Indeed the affine partials are $cy,cx$ and the origin is absent. At $s'=1/x=0$ the unique point has $y=c$ and derivative $c^2$ in $s'$. The other infinity is symmetric, with no double infinity. Disjoint components cannot have this total bidegree by the intersection pairing. Thus the curve is geometrically integral of genus one, and Hasse–Weil gives $q+O(M)$ ordered affine points. Each vertical and horizontal fiber has size at most two since the polynomial in either coordinate has quadratic and linear coefficients that cannot vanish together.

Call the target index the color. In each color drop all points of $A\times B$, which are excluded from $Y_i$. Points with only one coordinate in its seed number at most $4R$ per color and are present with probability at most $1/M$ each. For the remaining points keep one representative with its color for each distinct pair of classes in $(F/A)\times(F/B)$, merging across colors. Both classes are nonzero.

Different points with the same classes differ by a translation in $A\times B$. The leading term forces proportionality factor one for coincident translated quartics, the $xy$ term forces equal targets, and the linear terms then force zero translation. Thus at most $16j^2R^2$ colored points can participate in nontrivial coincidences by Bézout over all translations and ordered color pairs. Here no coordinate swap is allowed by the equivalence rule, since the two classes are compared separately. Each exceptional point with both classes nonzero occurs with probability at most $1/q$.

Write $N_i$ for the number retained for color $i$, $Z_i$ for the number of its representatives contained in $U\times V$, and $\lambda_i=N_i/q$. We have
$$
 \Pr((Z_i)\ne(Y_i))=O(\varepsilon),\qquad
 N_i\le 2q,\qquad
 \lambda_i=1+O(M^{-1}+R^2/q)=1+O(\varepsilon).
$$

## Independence in both projections

Call a set of retained pairs independent if its first classes are linearly independent in $F/A$ and its second classes are linearly independent in $F/B$. In particular any singleton is independent. For a vector $\nu$ of color multiplicities let $I_\nu$ count independent subsets of contained pairs with those multiplicities, with $I_0=1$. Write $l=|\nu|$, $\nu!=\prod_i\nu_i!$ and $\lambda^\nu=\prod_i\lambda_i^{\nu_i}$.

In a specified ordering of $l\ge1$ colors, a first failure of independence after $h$ entries puts one coordinate in a preimage of size at most $R2^h$. The two fiber bounds give at most $4R2^h$ choices for this entry. Summing over $h<l$ gives at most $4R2^l(2q)^{l-1}$ deficient lists, including repetitions. The independent lists are counted with multiplicity $\nu!$ and have containment probability $p_{\dim A}(l)p_{\dim B}(l)$. By (1),
$$
 0\le\lambda^\nu-\nu!\,\mathbb E I_\nu
 \le 2\cdot 4^l\varepsilon+2\cdot 4^l R/q\le4\cdot 4^l\varepsilon.
$$
Thus, using $\sum_{|\nu|=l}1/\nu!=j^l/l!$,
$$
 \sum_\nu 2^{|\nu|}\left|\mathbb E I_\nu-\lambda^\nu/\nu!\right|
 =O(\varepsilon). \tag{2}
$$

## A dependent extension

Let $B_l$ count unordered independent $l$-sets of contained pairs together with another distinct contained pair whose addition breaks independence. It increases the sum of the two projection ranks by either one or zero. For a fixed sequence of $l+1$ colors first order the prefix.

In the case of one new dimension, the count before containment is at most $(2q)^l4R2^l$ by the fiber estimate. In the case of zero new dimensions, the last point must equal
$$
 w+\sum_{i=1}^l D_iP_i,\qquad w\in A\times B,
 \qquad D_i=\operatorname{diag}(e_i,f_i),\quad e_i,f_i\in\mathbb F_2 ,
$$
where $P_i$ are the prefix representatives. There are at most $R^2 4^l$ patterns. The all-zero pattern cannot give a retained point. A single identity with all other matrices zero would repeat an already merged pair of classes.

For any remaining pattern at most $17(2q)^{l-1}$ prefixes qualify. If some $D_i$ has rank one, fixing all other pairs confines the last point to a line. Each of at most four outputs then confines $P_i$ to a line, giving at most 16 inputs. Otherwise choose two identity matrices and fix the remaining inputs. For each second input the first must lie on two quartics with at most 16 intersections unless they coincide. At most one second input allows coincidence, by absence of a nonzero translation symmetry. The exceptional input permits at most $2q$ choices for the first. This proves the bound also for different colors.

Multiply by $M^{-2l-1}$ and $M^{-2l}$ respectively for the two cases. Sum over all color sequences and divide by $l!$ since the prefix is an unordered set of distinct pairs. We obtain
$$
 \mathbb E B_l\le \frac{j^{l+1}}{l!}
 \left(4\cdot 4^l\varepsilon+17\cdot 8^l\varepsilon^2\right),
 \qquad \sum_{l\ge1}3^l\mathbb E B_l=O(\varepsilon). \tag{3}
$$

## Inverting the counts

Let $G$ be the event that all contained representatives are independent in both projections. On $G^c$ every independent subset extends by inclusion to a maximal one, with some omitted pair witnessing a failed addition. Therefore
$$
 1_{G^c}\sum_\nu 2^{|\nu|}I_\nu\le \sum_{l\ge1}3^l B_l .
$$
The weight of all subsets of an $l$-set is $3^l$. This proof needs no exchange axiom for the two independence requirements.

On $G$, $I_\nu=\prod_i\binom{Z_i}{\nu_i}$. Apply binomial inversion to the subprobabilities restricted to $G$. The inverse coefficients have absolute column sums $2^{|\nu|}$ by the product formula. Replacing restricted moments with unrestricted ones costs $O(\varepsilon)$ in the sum of absolute mass errors by (3), and so does restoring the discarded masses by the empty-subset term. Equation (2) then compares with independent Poisson means $\lambda_i$, whose inverse series converge absolutely. Coupling those means to one with independent increments and restoring omitted representatives proves the lemma. $\square$

# A uniform bound in both input spaces

We need a simultaneous bound on solution spans to use the degree obstruction. For $b,c\ne0$ and $\alpha,\beta\in F$ consider the sets
$$
 \mathcal C=\{(z,w)\in F^2:f_{b,c}(z+\alpha,w+\beta)=0\}.
$$
There are fewer than $2^{4n}$ sets. Each has size at most $2q$ and at most two points on every horizontal or vertical line. For one such set define $S_1,S_2$ to be the binary spans of the two respective projections of $\mathcal C\cap(U\times V)$.

**Span bound.** With probability $1-o(1)$ the following holds simultaneously for all these sets:
$$
 \dim S_1+\dim S_2\le(8+o(1))n/\log_2 n .
$$

**Proof.** Apply the same definition of independence in $F/A$ and $F/B$ to the actual points in the translated coordinates. For $L=\log_2 n$ choose
$$
 h=\left\lceil\frac{4n}{L-2\log_2 L}\right\rceil
$$
for sufficiently large $n$. For any fixed independent $h$-set the containment probability is at most $M^{-2h}$. The chance of any such contained set on any of the curves is at most
$$
 2^{4n}(2q)^h M^{-2h}/h!=2^{4n}2^h/h!=o(1).
$$
Indeed $\log_2(h/(2e))\ge L-\log_2 L+\log_2(2/e)$, so $h\log_2(h/(2e))-4n\to\infty$, and $h!\ge(h/e)^h$.

Otherwise choose an inclusion-maximal independent subset of the contained points, of size $i<h$. Every other contained point has at least one coordinate in the corresponding preimage of the prefix span. Hence, for a fixed such prefix, the list of possible remaining points has size at most $4R2^i$. Each increases the sum of ranks by at most one. If the sum of the two quotient dimensions exceeds $2i+8$, there are nine further points jointly increasing that sum by nine. Choose them greedily, each time taking a point outside one of the current projection spans.

Count all independent prefixes and all nine-tuples from their lists of the required total rank, without conditioning on maximality. By (1) the union bound is
$$
 \begin{aligned}
 2^{4n}\sum_{i<h}\frac{(2q)^i}{i!}
  (4R2^i)^9 M^{-2i-9}
 &\le 2^{4n}(4R/M)^9\exp(2^{10})\\
 &=2^{-n/2+o(n)} .
 \end{aligned}
$$
Restoring the seed dimensions adds at most $2r=o(n/\log n)$, proving the bound. $\square$

# Applying the all-translates obstruction

We detail the change to *Translates*, Sections 2–4. Fix a completion pair with trace nonzero on both spaces. The input combination
$$
 \operatorname{Tr}(f_{b,c}/c^2)=\operatorname{Tr}(x+y)+\operatorname{Tr}(b/c^2)
$$
is nonconstant in each factor of the affine input domain. With $\delta=\sqrt b/c$, use
$$
 y=x+h^2+h+\delta,\quad G=xy+ch^2,\quad f_{b,c}=G^2+cG.
$$
For each center $(x_0,y_0)$ on the trace hyperplane choose $h_*$ with $h_*^2+h_*=x_0+y_0+\delta$. Restrict the inputs to
$$
 x=x_0+su,\quad h=h_*+sv,\quad y=y_0+su+sv+s^2v^2,
 \qquad u,v\in J .
$$
The first displacement lies in $Z\subset U$ and the second in $Z\subset V$. This is the only step that needs an inclusion of directions in the two input spaces. The local table uses the entire field and the same auxiliary cubic, and the two cuts specify $(x-x_0)/s,(h-h_*)/s\in J$. These cuts are identical to those in *Translates*. Their square closure, positive homology vanishing and filtered intersection give the same obstruction to any nonzero affine parameter consequence through cap $D$. No condition on the center beyond the trace equation is needed.

Thus any derivable affine form must vanish throughout that trace hyperplane, so is a multiple of the trace row. Indeed otherwise restriction at a center where it is nonzero would give a nonzero affine consequence in the parameters. The substitution is binary affine and preserves the cap.

By the uniform span bound, $S_1$ is a proper subspace of $U$. A nonzero functional on $U$ annihilating it, applied to $x+\alpha$, vanishes on every solution. It is independent of the trace row because it does not use the second factor. This functional belongs to the Boolean ideal by evaluation on the binary cube. For a nonempty solution set it is a linear combination of the reduced basis rows in any order: subtract the rows leading at its nonstandard variables, leaving an ideal element supported only on standard monomials, necessarily zero. Each nonstandard variable leads a row since its only proper divisor is the standard monomial one. For the empty solution set the reduced basis contains the unit. Either case contradicts the affine obstruction if the basis is obtained at cap $D$. This reasoning is unchanged by invertible binary basis changes. Now $n=O(D^3\log D)$ gives the asserted rate.

# Histogram and simultaneous selection

For the fixed curve, the number of rational nonzero target coordinates satisfies $|\mathcal T|=q/2+O(M)$ by Hasse–Weil. At most $2R^2$ targets have a solution on $A\times B$, because for a fixed input pair the polynomial in $c$ has degree at most two and is never identically zero. The exceptional fraction is $O(\varepsilon^2)$. Off this list the variables $X_c$ agree with the additional counts in the lemma.

Write $\pi$ for the Poisson law of mean one and $P$ for the empirical law on $\mathcal T$. For any subset $T'$ of the nonnegative integers,
$$
 \mathbb E\big(P(T')-\pi(T')\big)^2=O(\varepsilon).
$$
Expand the square over ordered pairs of targets. The equal-target terms contribute at most $1/|\mathcal T|$, the terms touching the exceptional list cost $O(\varepsilon^2)$, and every other centered product has expectation $O(\varepsilon)$ by the joint lemma. The bound is uniform in $T'$.

For masses zero through $m$ sum the expected absolute errors, at most $O((m+1)\sqrt\varepsilon)$ by Cauchy–Schwarz. The expected error in the remaining tail is at most $O(\sqrt\varepsilon)+2/(m+1)!$ by applying the same bound to the tail event and bounding its Poisson probability by the $(m+1)$-st binomial moment. Consequently $d_{\rm TV}(P,\pi)\le n^2\sqrt\varepsilon=o(1)$ outside an event of probability $O(1/n)$.

On $U\cap V=A\cap B$ the diagonal affects at most $R$ targets, since each nonzero $x=y$ determines $c=x^2+b_0/x^2$. Thus $(1/(2e)+o(1))q$ rational coordinates have one ordered solution with distinct summands. For such a pair, both coordinates admit compatible rational point lifts as in *Ordered*, Section 2. Explicitly the trace identity gives $\operatorname{Tr}(x+y)=\operatorname{Tr}(b_0/c^2)$. For $x\ne0$ the summation equation implies
$$
 \operatorname{Tr}(x+A_2+b_0/x^2)
 =\operatorname{Tr}(x+y+c+A_2)
 =\operatorname{Tr}(c+A_2+b_0/c^2)=0.
$$
The same applies to $y$ and the zero coordinate lifts separately. For distinct coordinates the two chord choices have sum $xy/(x+y)^2$ and product $(x^2y^2+b_0)/(x+y)^2$ in their resulting coordinates, giving exactly the roots of the summation polynomial in $c$. Hence signs can be chosen to realize the target.

Finally apply the one-color lemma to the prescribed coefficients $b_*,c_*$ and the seed product with its one solution. It gives probability $e^{-1}+O(\varepsilon)$ of no additional solution. The intersection, trace, span and histogram requirements together cost $o(1)$ in probability. Thus a fraction $e^{-1}+o(1)$ of completion pairs retains all the properties. Counting graphs into complements in the two quotient spaces gives at least
$$
 2^{(m-\dim A)m+(m-\dim B)m}
$$
completion pairs before selection. This proves the claimed count and allows the next step from any selected pair. $\square$

# Scope

The spaces are independent random completions only before the final selection. They share a prescribed subspace, whose dimension is sublinear and grows along the tower. The argument does not give complementary spaces or a typical-case degree estimate for unrestricted random pairs. The histogram proof uses the small seed dimensions and the fixed curve. The degree application relies on the preceding filtered-algebra and incidence results, which await independent review. It concerns the stated iterative model along a sparse sequence of field degrees and gives no general running-time bound.

# Reproducible checks

Run `python3 verify_two.py | diff - two-checks.txt` with Python 3.10 or newer, assertions enabled and the *Abundance* and *Ordered* scripts in the same directory. The field uses polynomial basis modulus $z^6+z+1$ and the curve has $(b_0,A_2)=(20,0)$ in integer encoding. The script checks the lifting identity by the chord formula on distinct inputs for all 31 nonzero rational target coordinates.

At target 1 the prescribed pair is $(2,23)$. Starting from the respective spans of 2 and 23 gives 24,025 pairs of three-dimensional completions, of which 9,116 preserve that singleton. Adjoining 1 to both seeds gives 225 pairs, of which 109 preserve it. Across the 751,750 target entries the script checks the first moments by containment counts, a mixed moment for two targets by the two projection ranks, and the total intersection sizes. For the second family it checks maximal independent prefixes and subsequent rank increments. A synthetic list also tests nine successive increases. These finite checks test the counting identities. They do not certify the asymptotic estimates or the degree obstruction.
