# The leading constant for the number of shifts

The support obstruction in *Threshold* gives an upper bound of one for the leading constant. We reach this bound by estimating collisions only when both lists give the same typical vector of counts. The main geometric issue is that several dependent planes can add just one dimension in total. A binary basis exchange and a quartic intersection estimate control that case.

## Setting and statement

Fix an ordinary curve $E:Y^2+xY=x^3+A_2x^2+b_0$ over $\mathbb F_{2^f}$ with $b_0\ne0$ and $f$ fixed. In the extension fields of *Conditioned* let $F=\mathbb F_q$, $q=2^n=M^2$, $n=2m$, $N=n/f$ and $\sigma(x)=x^{2^f}$. Write $\mathcal T$ for the nonzero rational target coordinates. Before selecting a binary $m$-space $U$ prescribe label maps
$$
 H(x)=(\operatorname{Tr}(\lambda_jx))_{j=0}^a,\qquad
 T(c)=(\operatorname{Tr}(\mu_jc))_{j=0}^d .
$$
Trace is absolute, $\lambda_0=\mu_0=1$, and each list is binary independent. Lists may overlap. Assume
$$
 a\longrightarrow\infty,\qquad a\le\lfloor n^{0.03}\rfloor,\qquad d=o(a).
$$
For $c\in\mathcal T$ count the solutions in $U^2$ of
$$
 f_c(x,y)=x^2y^2+cxy+c^2(x+y)^2+b_0=0,\qquad x\ne y,
$$
once per unordered orbit under exchange. Let $Z_c$ classify these orbits by the unordered multiset $[H(x),H(y)]$, called the mark. With $s=2^{a+1}$ there are $p=s(s+1)/2$ marks.

For label $z$ of the target, the reference law $\Pi_z$ has independent Poisson coordinates. A mark $[u,v]$ has mean zero unless $u_0+v_0=z_0+\operatorname{Tr} A_2$. Its mean when compatible is $2/s^2$ for $u\ne v$ and $1/s^2$ for $u=v$. The total mean is $1/2$.

Let $I\subseteq\mathbb Z/N\mathbb Z$ have $k\ge1$ elements. A pattern $\mathbf z=(z_i)_{i\in I}$ is attainable if it lies in the image of the linear map $T_I(c)=(T(\sigma^ic))_{i\in I}$ on $F$. For such a pattern put
$$
 \mathcal C=\{c\in\mathcal T:T_I(c)=\mathbf z\},\qquad
 Q=\bigotimes_{i\in I}\Pi_{z_i}.
$$
Let $P_{\rm full}$ be the empirical law of $(Z_{\sigma^ic})_{i\in I}$ over $\mathcal C$, using the same space $U$ for every shift.

**Theorem.** There are nested spaces with at least $2^{n^2/4-O(n^{1.96})}$ choices per sufficiently large step, retaining the conclusions of *Threshold*, on which for every fixed $0<\delta<1$,
$$
 \sup_{1\le k\le(1-\delta)n/a,\ I,\ \mathbf z\ {\rm attainable}}
 d_{\rm TV}(P_{\rm full},Q)=o(1). \tag{1}
$$
All these cells are populated eventually. For each fixed $0<\epsilon<1$ let $K_\epsilon$ be the largest number of shifts through which every shift set and every populated cell have distance at most $\epsilon$. Then $aK_\epsilon/n\to1$ on the selected spaces, and every sequence of spaces satisfies $\limsup aK_\epsilon/n\le1$.

We first work at fixed $\delta$. The notation $2^{o(n)}$ in upper bounds allows factors polynomial in $n$ and exponential in $O(k+r+a)$, where $r$ is the seed dimension below. The estimates are uniform for $1\le k\le n/a$.

# Preparing the comparison

## Starts and thinning

Let $W$ be the seed of *Masks*, $r=\dim W=O(n^{0.96})$, $R=2^r$, and choose $U$ uniformly among the $m$-spaces containing $W$. The rank $h$ of $T_I$ is at most $1+kd=o(n)$. By *Frobenius*, Section 2, expanding the cell indicator in a basis of the shifted coefficients gives $|\mathcal C|=q/2^{h+1}+O(M)=2^{n-o(n)}$. There are only $2^{o(n)}$ choices of $I,\mathbf z$ in this range since $\sum_{k\le n/a}\binom Nk\le 2^{O((n/a)\log a+\log n)}$ and there are $2^h$ patterns per set.

Remove starts with a short orbit and starts having any shifted solution on $W^2$. As in *Threshold*, at most $nM+2kR^2$ starts are lost, a fraction at most $2^{-n/2+o(n)}$. For each remaining start the $k$ targets are distinct. Two such lists chosen independently overlap with probability at most $2^{-n+o(n)}$ since given the first start there are at most $k^2$ choices of the second causing overlap.

Use a fixed ordering to represent each unordered orbit by one point in $F^2$. The classes of its two inputs in $F/W$ span a subspace of dimension at most two. Call dimension-two subspaces planes. For each list separately remove rank-one representatives and keep one representative per distinct plane across the list, with its shift and mark. This is deterministic before drawing $U$. Count a retained plane when it is contained in $U/W$. Write $P$ for the empirical law of these thinned counts on retained starts.

We use the elementary geometric facts from *Frobenius*, Section 3. Each target gives at most $2q$ points and at most four on any line. A binary invertible two-by-two matrix followed by a shift in $F^2$ identifies two entire quartics only for equal targets with the unshifted identity or exchange. Indeed the leading form forces a permutation, the mixed term fixes $c$ and the linear terms fix the shift. Otherwise the geometrically integral quartics have at most 16 intersections by Bézout. For a prescribed shift and mark the number of representatives is at most $Cq/s^2$ for an absolute constant $C$, by the $O(M)$ cell error in *Conditioned*.

For any $j\le 2k$ distinct targets, rank-one representatives number at most $12jR$ by the line bound, and at most $96j^2R^2$ representatives participate in repeated planes by the quartic bound over six binary matrices and $R^2$ shifts per ordered target pair. A fixed $h'$-space in the quotient has containment probability $p_{h'}$ satisfying
$$
 0\le M^{-h'}-p_{h'}\le 2^{h'}(R/M)M^{-h'}
$$
by the independent-list formula of *Frobenius*. Consequently
$$
 \mathbb E_U d_{\rm TV}(P,P_{\rm full})\le 2^{-n/2+o(n)}. \tag{2}
$$
For two disjoint lists one can further merge repeated planes between lists at probability cost $O(k^2R^2/q)=2^{-n+o(n)}$. This smaller cost is essential in the collision comparison.

## The collision to be estimated

For a single retained start, the thinned vector under random $U$ has distance at most $2^{-n/2+o(n)}$ from $Q$. The same bound holds against $Q\otimes Q$ for disjoint lists. Indeed (3) of *Frobenius* has cost at most $2^{O(j)}$ times a polynomial in $j,p$ times $R/M$ for $j\le2k$, and thinning costs at most the same order.

For two disjoint lists after the further merging write $X,Y$ for the contained counts. For $0\le b\le k$ and any set $\mathcal B$ of vectors whose totals are at least $b$, we will show
$$
 \left|\Pr_U(X=Y\in\mathcal B)-\sum_{v\in\mathcal B}Q(v)^2\right|
 \le 2^{-n+o(n)}+2^{-n/2-2ab+o(n)} . \tag{3}
$$
Here $b$ is an integer. The estimate also holds before the further merging by its probability cost. In the proof each retained plane has a side (first or second list), a position $i\in I$, and a mark. A match consists of one plane from each side with the same position and mark. A collection has $b$ matches if it contains $b$ disjoint such pairs. Thus a collision in $\mathcal B$ gives at least $b$ matches.

# Weighted counts of direct subsets

A subset of distinct retained planes is direct when its sum is direct. Let $D_l(b)$ count direct unordered $l$-sets with at least $b$ matches before testing containment. For every fixed constant $A\ge1$,
$$
 \sum_{l\ge0} A^l q^{-l}D_l(b)\le 2^{-2ab+o(n)}. \tag{4}
$$
Indeed there are at most $4kq$ planes, and at most $2Ckq^2/s^2$ possible matched pairs, by choosing the first plane and then a plane at the corresponding position and mark. Designate $b$ such pairs in an $l$-set. Dropping disjointness and directness in the upper count gives, for $l\ge2b$,
$$
 D_l(b)\le\frac{(2Ckq^2/s^2)^b}{b!}
              \frac{(4kq)^{l-2b}}{(l-2b)!}.
$$
Each admissible set is counted with at least one designation. Summation costs at most $s^{-2b}\exp((2CA^2+4A)k)$, proving (4). The factorials keep the loss subexponential even for slowly growing $a$.

## Direct-subset moment deficits

Use one coordinate for each side, position and mark. For a multiplicity vector $\nu$ put $l=|\nu|$, let $J_\nu$ count direct contained subsets of those multiplicities and put $\rho_j=N_j/q$ where $N_j$ counts retained planes in coordinate $j$. Denote by $\mathcal M_b$ the multiplicities permitting $b$ matches, equivalently those for which the sum of the minima of corresponding left and right counts is at least $b$.

The deficits $\rho^\nu/\nu!-\mathbb E J_\nu$ are nonnegative. Their weighted sum on $\mathcal M_b$ satisfies
$$
 \sum_{\nu\in\mathcal M_b}2^{|\nu|}
 (\rho^\nu/\nu!-\mathbb E J_\nu)
 \le 2^{-n+o(n)}+2^{-n/2-2ab+o(n)}. \tag{5}
$$
To see this, expand the Poisson moments as ordered lists, each weighted $q^{-l}/l!$ when all orders of the coordinate labels are included. Direct lists lose at most $4^l(R/M)q^{-l}$ in containment probability per list before division by $l!$. Summing these losses with weights $2^l$ gives at most $(R/M)\sum_l 8^l q^{-l}D_l(b)$ by (4).

For lists failing directness, count even those outside $\mathcal M_b$. At the first failure after $u$ entries, a coordinate or sum must lie in the preimage of the earlier span of size $R4^u$. This gives at most $24kR4^u$ choices by the line bound, with at most $4kq$ in every other slot. This includes repetitions. The total weighted contribution is at most
$$
 \sum_{l\ge1}\frac{2^l}{q^l l!}
 (4kq)^{l-1}\sum_{u<l}24kR4^u
 \le (R/q)\exp(O(k))=2^{-n+o(n)} .
$$
This proves (5).

## One failed addition

Take a direct unordered prefix of $l$ contained planes, followed by a distinguished further contained plane meeting its sum. Call the dimension added the increment. For increment one and prefixes permitting $b$ matches, the expected count with prefix weights $3^l$ summed over all $l$ is bounded by
$$
 \sum_l 3^l D_l(b)\,24kR4^l M^{-2l-1}
 \le 2^{-n/2-2ab+o(n)} \tag{6}
$$
by the same line bound and (4). We next control increment zero and more complicated failures without requiring any matches.

# More than one omitted plane

In all counts below the planes are distinct. An ordered direct prefix of length $l$ will be counted with divisor $l!$ when only the subset is distinguished. The containment bounds apply to the total rank of each configuration without conditioning on maximality.

## Two inexpensive exceptional events

First, the expected number of direct contained prefixes with one contained plane of increment zero, summed with weights $3^l$, is at most $2^{-n+o(n)}$. Here are the details from *Frobenius*, Section 3. For fixed targets at all slots, the extra representative is of the form
$$
 w+\sum_{i=1}^l D_i P_i,\qquad w\in W^2,\quad
 D_i\in\operatorname{Mat}_{2\times2}(\mathbb F_2),
$$
where $P_i$ are prefix representatives in $F^2$. There are at most $R^2 16^l$ patterns. All matrices zero would give rank zero and a sole nonzero invertible matrix would repeat a plane. With a rank-one matrix, fixing all other inputs confines the output to a line and each possible output confines the remaining input to another line. This gives at most 16 choices. Otherwise fix all but two inputs with invertible matrices. For each second input the first has at most 16 choices unless the quartics coincide. At most one second input gives coincidence since two would yield a nonzero translation symmetry. This exceptional input allows at most $2q$ first inputs. Thus the expected weighted count is at most
$$
 \sum_{l\ge1}\frac{3^l(2k)^{l+1}}{l!}
 R^2 16^l\,17(2q)^{l-1}q^{-l}
 \le (R^2/q)\exp(O(k)).
$$

Second, a direct contained prefix followed by two successive increments of one has probability at most $2^{-n+o(n)}$ of occurring anywhere. At the second step the preimage size is $2R4^l$. The union bound is
$$
 \sum_{l\ge1}\frac{(4kq)^l}{l!}
 (24kR4^l)(48kR4^l)M^{-2l-2}
 \le (R^2/q)\exp(O(k)).
$$
These estimates concern all direct prefixes, including prefixes obtained by exchanging planes.

## The common quotient line

Assume neither event occurs. Fix an inclusion-maximal direct subset of the contained family. Write $V=\bigoplus_{i=1}^l V_i$ for its sum in $F/W$, with $V_i$ the prefix planes. Every omitted plane meets $V$ and adds one dimension. Their images modulo $V$ must all be the same line, since two different lines would give two successive increments of one. Choose a common outside vector $w$ representing the nonzero class of this line. Each omitted plane $P$ has the form
$$
 P=\langle a_P,w+b_P\rangle,\qquad 0\ne a_P\in V,\quad b_P\in V .
$$
Here $a_P$ is the unique nonzero vector of $P\cap V$. Write $a_{P,i},b_{P,i}$ for components in $V_i$. Say $P$ is active at $i$ if $a_{P,i}\ne0$.

Project $V+\langle w\rangle$ modulo the sum of the prefix planes other than $V_i$. In this three-dimensional binary quotient, each active omitted plane projects to a plane different from $V_i$. It can replace $V_i$ in a direct prefix. Its image cannot contain the image of any other omitted plane, since that plane would have increment zero over the exchanged prefix. In particular all active images at $i$ are distinct. There are seven planes in binary dimension three, so at most six omissions are active at a fixed index.

If more than six planes are omitted, take an omitted plane $P$ and an active index $i$ for it. Choose another omitted plane $Q'$ inactive there. Its image is a line that is not in the projected plane of $P$. Equivalently
$$
 a_{Q',i}=0,\qquad a_{P,i},\ b_{P,i}+b_{Q',i}
 \quad\text{are linearly independent in }V_i . \tag{7}
$$
Indeed containment would mean that the latter sum is a multiple of $a_{P,i}$. Adding $a_P$ or $a_{Q'}$ to the respective $b$ vectors does not affect the criterion.

## Counting (7) by intersection

We bound the probability of any such prefix with $P,Q'$ by $2^{-n+o(n)}$. Use an ordered prefix with representatives $P_1,\ldots,P_l$, and denote the representatives of $P,Q'$ by $X',Y'\in F^2$. Each representative gives an ordered basis of its plane modulo $W$. For the two omitted planes choose binary invertible matrices $A,B$ changing those bases to $(a_P,w+b_P)$ and $(a_{Q'},w+b_{Q'})$. Express $a_P,a_{Q'}$ and $b_P+b_{Q'}$ in the prefix bases. Lifting the three relations gives
$$
 \begin{aligned}
 (AX')_1 &= e_1+\sum_j u_j P_j,\\
 (BY')_1 &= e_2+\sum_j v_j P_j,\\
 (AX')_2+(BY')_2 &= e_3+\sum_j t_j P_j ,
 \end{aligned}
$$
where $e_1,e_2,e_3\in W$ and $u_j,v_j,t_j$ are binary row vectors of length two. By (7), $v_i=0$ and the matrix with rows $u_i,t_i$ is invertible. The unknown outside vector has canceled. There are at most $36lR^3 2^{6l}$ choices of these patterns including $i$.

Fix the targets and all prefix inputs except $P_i$. The second equation confines $Y'$ to a line, hence gives at most four possibilities. For each, the other two equations express $X'$ as an invertible binary linear transformation of $P_i$ plus a fixed translation. There are at most 16 choices for $P_i$ by intersection of the two quartics, unless they coincide. Coincidence contributes **no** valid choices, since then $X'$ equals $P_i$ or its exchange and repeats its plane. In either case $X'$ is determined once $P_i$ is fixed.

For a valid configuration containment costs at most $M^{-2l-1}$. Counting these prefixes and their two distinguished omissions, without requiring maximality in the upper count, gives
$$
 \sum_{l\ge1}\frac{(2k)^{l+2}}{l!}
 36lR^3 2^{6l}\,64(2q)^{l-1}M^{-2l-1}
 \le \frac{R^3}{qM}\exp(O(k)) .
$$
The divisor $l!$ is valid since every ordering of the same prefix permits the corresponding relabeling of the active index and the relations. Combining all three exceptional events, outside probability $2^{-n+o(n)}$ every maximal direct prefix omits at most six planes.

# Inverting only on the matched outcomes

Let $G$ mean the entire contained family is direct, and write
$$
 \mathcal D=\{(v,v):v\in\mathcal B\}.
$$
On $G$, $J_\nu$ is the product of binomial coefficients of the realized counts. Apply multivariate binomial inversion to the subprobability restricted to $G$. In the probability assigned to $\mathcal D$ the column indexed by $\nu$ has coefficient
$$
 c_\nu=\sum_{z\in\mathcal D,\ z\le\nu}(-1)^{|\nu|-|z|}
             \prod_j\binom{\nu_j}{z_j}.
$$
Thus $|c_\nu|\le2^{|\nu|}$ and $c_\nu=0$ off $\mathcal M_b$. Inversion for independent Poisson means $\rho$ is absolutely convergent since $\sum_\nu 2^{|\nu|}\rho^\nu/\nu!=\exp(2\sum_j\rho_j)<\infty$.

On $G^c$ every direct subset with $b$ matches extends to a maximal direct subset still having those matches, with a distinguished omitted plane of increment zero or one. The total weight of subsets of a prefix of length $l$ is $3^l$. Consequently
$$
 \sum_{\nu\in\mathcal M_b} 2^{|\nu|}
 \mathbb E(1_{G^c}J_\nu)
 \le 2^{-n+o(n)}+2^{-n/2-2ab+o(n)}
$$
by the increment-zero estimate and (6). This weighted estimate needs no bound on the number of omissions. Together with (5) it compares the probability of $\mathcal D$ on $G$ with the Poisson probability of $\mathcal D$ at means $\rho$.

To restore the actual probability on $G^c$ we now use Section 4. Outside its three exceptional events, a collision in $\mathcal D$ has a maximal direct subset with at least $(b-6)_+$ matches: removal of each plane breaks at most one of a designated set of disjoint matches. On $G^c$ this prefix has a further plane of increment one. By (6) at $(b-6)_+$, the probability costs at most $2^{-n/2-2ab+o(n)}$ since $12a=o(n)$. The exceptional events cost $2^{-n+o(n)}$ without weights.

Finally let $Q_1,Q_2$ be the independent Poisson vector laws on each side at the retained means $\rho$. Each differs from $Q$ in total variation by at most $2^{-n/2+o(n)}$ by the cell estimate and total deletion counts divided by $q$. For any of these three laws the mass of a vector of total at least $b$ is bounded by $(C/s^2)^b\le2^{-2ab+o(n)}$ for large $n$, by the individual mean bound and $b\le k=o(n)$. In
$$
 \sum_{v\in\mathcal B}\big(Q_1(v)Q_2(v)-Q(v)^2\big)
$$
change one factor at a time, bounding the other by this maximum mass. The absolute cost is at most $2^{-n/2-2ab+o(n)}$. Restoring the inter-list duplicates as in Section 2 proves (3).

# Concentration up to the support threshold

Fix $0<\delta<1$ and set $\tau=\delta/16$. For $k\le(1-\delta)n/a$ put
$$
 b=\max(0,\lfloor k/2-\tau n/a\rfloor),\qquad
 B=\lceil k/2+\tau n/a\rceil,\qquad
 \mathcal B=\{v:b\le |v|\le B\}.
$$
Then
$$
 2ab\ge ak-2\tau n-2a,\qquad
 \log_2|\mathcal B|\le\log_2\binom{kp+B}B
 \le ak+2\tau n+o(n).
$$
Indeed $k/B\le2$ and $\log_2(e(1+2p))\le2a+O(1)$. Under $Q$ the total is Poisson of mean $k/2$. The upper and lower Poisson tail inequalities of *Threshold* give $Q(\mathcal B^c)\le 2\exp(-c_\delta n/a)$ for some $c_\delta>0$, since the deviation is at least $\tau n/a$ and $k\le n/a$. The lower tail is absent when $b=0$.

For two retained starts drawn independently with replacement the probability of a collision in $\mathcal B$, given $U$, is $\sum_{v\in\mathcal B}P(v)^2$. Averaging over $U$ and using (3) with overlap probability $2^{-n+o(n)}$ bounds the difference from $\sum_{v\in\mathcal B}Q(v)^2$. For the mixed term $\sum_{v\in\mathcal B}(\mathbb E P(v)-Q(v))Q(v)$, the one-list comparison and the maximum atom bound give absolute error at most $2^{-n/2-2ab+o(n)}$. Expanding the square gives
$$
 \mathbb E\sum_{v\in\mathcal B}(P(v)-Q(v))^2
 \le 2^{-n+o(n)}+2^{-n/2-2ab+o(n)} .
$$
Hence by Cauchy–Schwarz
$$
 \mathbb E\left(\sum_{v\in\mathcal B}|P(v)-Q(v)|\right)^2
 \le 2^{-(\delta-2\tau)n+o(n)}
       +2^{-(1/2-4\tau)n+o(n)} . \tag{9}
$$
Both exponents give exponential decay. The ordinary two-list comparison in Section 2 applied to $\mathcal B^c\times\mathcal B^c$ and the marginal comparison give
$\mathbb E(P(\mathcal B^c)-Q(\mathcal B^c))^2\le 2^{-n/2+o(n)}$
by the same expansion with a single event. This separates the stochastic tail error from the deterministic Poisson tail.

By Markov's inequality on (2), (9) and the tail event bound, with probability $1-o(1)$ all three errors (thinning distance, sum of absolute errors on the band and absolute tail event error) are at most $2^{-\delta n/32}$ simultaneously over all the $2^{o(n)}$ settings of shifts and patterns. The sum of individual tail mass errors is at most the tail event error plus twice $Q(\mathcal B^c)$. This proves (1) for fixed $\delta$ with error $O(2^{-\delta n/32}+\exp(-c_\delta n/a))$.

## Selecting the nested spaces

To obtain a single sequence for all fixed margins, apply the fixed-margin statement with $\delta=1/j$ for integers $j\ge2$. At each step impose the first $J$ margins, increasing $J$ sufficiently slowly that the total failure probability and the maximum of their error bounds both tend to zero. Explicitly for each $J$ wait until the sum of the first $J$ failure bounds and the maximum of their distance bounds are each at most $1/J$, choosing increasing cutoffs. All estimates are uniform over the previous seed choices for the given dimensions and mask counts. The ranges are monotone in the margin, so this covers every fixed $\delta>0$.

Intersect these high-probability requirements with the selection of *Threshold*, Section 5. The prescribed unrestricted solution orbit survives with probability $e^{-1/2}+o(1)$ and the other preceding requirements cost $o(1)$. There are at least $2^{(m-r)m}$ completions before selection by counting graphs in $F/W$, giving the claimed abundance. Each choice can start the next step.

In particular the earlier degree dichotomy remains valid separately for each translated system with nonzero coefficients and target data specialized. For the polynomial with constant term $b_0$ replaced by any $b_*\ne0$ and target $c\ne0$, intersect the allowed input labels with $u_0+v_0=\operatorname{Tr}(b_*/c^2)$. If the intersection is empty a unit is derivable by degree $2(a+1)+1$. Otherwise the affine consequences through the earlier cap are exactly the pullbacks of the affine forms vanishing on the compatible labels. The iterative Boolean degree for obtaining the reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and order. This uses *Conditioned*, Section 5, with no new degree assumption.

For the upper bound, (2) of *Threshold* gives distance tending uniformly to one on every populated cell at $k=\lceil(1+\delta)n/a\rceil$, for any fixed $0<\delta<1/2$, since $\log_2|\mathcal C|\le n$. This shift count is available eventually as $a\to\infty$ with $f$ fixed. Together with (1) this proves the claim about $K_\epsilon$. $\square$

# Scope

The leading constant is for the full vector of marked counts with $d=o(a)$. The argument leaves the width and shape of the transition near $ak=n$ open. Deterministic rules applied to the vector inherit the total variation upper bound. Including actual diagonal points affects at most $kM$ starts because $x=y\ne0$ forces $c=x^2+b_0/x^2$. Absolute approximation near this scale does not guarantee a relative estimate for every rare event. The earlier simultaneous singleton estimates remain in their stated range. The selected spaces lie on a sparse tower, and the degree conclusions depend on earlier filtered-algebra arguments awaiting independent review.

# Reproducible checks

Run `python3 verify_sharp.py | diff - sharp-checks.txt` in the manuscript directory with assertions enabled and Python 3.10 or newer. Field elements are integers encoding polynomial basis coefficients.

- In binary dimension five, start with two coordinate planes spanning a hyperplane. Enumerate all 120 planes meeting the hyperplane in a line. At each prefix index the six active images occur. Among 22,848 ordered exchange tests, 5,184 give a zero increment after replacement. All 2,304 cases of active and inactive planes avoiding containment satisfy (7) for both choices of each outside basis vector.
- In the field of order 16 with modulus 0x13 and $b_0=1$, the checker compares all nonzero target pairs under all six invertible binary linear maps and every translation. Of 345,600 comparisons, only the 30 expected identities and swaps give coincidence. The largest proper affine intersection has size eight.
- For two marks on each side the checker evaluates the diagonal inversion columns for totals two and three on 625 multiplicity vectors. It verifies the vanishing condition, absolute coefficient bound and inversion on every input vector in the box.
- In the field of order 256 with modulus 0x11b, take $b_0=1$, $A_2=0$, input and target mask lists $(1,16)$ and $(1,2)$, zero seed and conjugate rational coordinates 3 and 5. After thinning there are 278 planes. Over all 200,787 four-dimensional spaces, direct enumeration gives 11,253 matched-pair incidences of rank three and 3,123 of rank four, agreeing with Gaussian binomial counts. There are 5,423 nonempty matching outcomes, 925 with the entire contained family direct.

These checks test finite identities and cases of the argument. They do not verify the asymptotic selection or the earlier filtered intersection theorem.
