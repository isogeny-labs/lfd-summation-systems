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
