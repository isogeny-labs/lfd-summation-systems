# Geometric samples attain the Gaussian profile

The unrestricted empirical approximation in *Window* allows the observations to be chosen separately. Here all observations arise from a single binary subspace. We prove the same limiting profile for a prescribed family of shift sets and target patterns. The proof bounds the probability of a collision between two lists that are each internally direct, even when their union has dependencies.

## Setup

Use the tower of *Conditioned* with $q=2^n=M^2$, $n=2m$, $F=\mathbb F_q$ and $\sigma(x)=x^{2^f}$. The ordinary curve
$$
 E:\quad Y^2+xY=x^3+A_2x^2+b_0,\qquad b_0\ne0
$$
is fixed over $\mathbb F_{2^f}$, where $f$ is fixed and divides $n$. Prescribe
$$
 H(x)=(\operatorname{Tr}(\lambda_jx))_{j=0}^a,\qquad
 T(c)=(\operatorname{Tr}(\mu_jc))_{j=0}^d
$$
using absolute trace, $\lambda_0=\mu_0=1$, and two individually binary independent lists. Assume $a\to\infty$, $a\le n^{0.03}$ and $d=o(a)$.

For a binary $m$-space $U$ let $Z_c$ count the unordered orbits of solutions of
$$
 f_c(x,y)=x^2y^2+cxy+c^2(x+y)^2+b_0=0,\qquad x,y\in U,\quad x\ne y ,
$$
under exchange, by their mark $[H(x),H(y)]$ (an unordered multiset). Write $s=2^{a+1}$. A setting consists of $I\subseteq\mathbb Z/(n/f)\mathbb Z$ with $k=|I|\sim n/a$ and an attainable pattern $\mathbf z$ in the image on $F$ of $T_I(c)=(T(\sigma^ic))_{i\in I}$. Let $\mathcal C$ be the $L$ nonzero rational target coordinates with that pattern. By *Frobenius*, Section 2, for $h=\operatorname{rank}T_I$,
$$
 h\le1+kd=o(n),\qquad L=2^{n-h-1}+O(M)=2^{n-o(n)}.
$$
For a uniform start $c\in\mathcal C$ let $P_U$ be the law of $(Z_{\sigma^ic})_{i\in I}$. The reference $Q$ has independent Poisson counts. At shift $i$ the mean at $[u,v]$ is zero unless $u_0+v_0=(z_i)_0+\operatorname{Tr} A_2$. The positive means are $2/s^2$ for unequal labels and $1/s^2$ for equal labels. Thus the total count has mean $k/2$.

Let $\mathcal H,\mathcal V$ be the exact mean and variance of the information $J(X)=-\log_2 Q(X)$ under $X\sim Q$, as given by (5) of *Window*. Equivalently add, over the positive means $x$, the means and variances respectively of
$$
 x\log_2 e+V\log_2(1/x)+\log_2(V!),\qquad V\sim\operatorname{Pois}(x).
$$
The centering here includes repeated marks and factorial terms.

## Statement

**Theorem.** Before the completion at each step prescribe a nonempty family of $D$ settings, with $k\sim n/a$ uniformly and $\log_2 D=o(a\sqrt k)$. The same masks apply to the family. At least $2^{n^2/4-O(n^{1.96})}$ choices of $U$ extending the previous space retain the properties of *Window* and satisfy simultaneously
$$
 d_{\rm TV}(P_U,Q)=
 1-\Phi\left(\frac{\log_2 L-\mathcal H}{\sqrt{\mathcal V}}\right)
 +O\left(\frac{1}{\sqrt k}+
          \frac{\log_2 k+\log_2 D}{a\sqrt k}\right). \tag{1}
$$
Here $\Phi$ is the standard normal distribution function and the error tends to zero. All the parameters of the comparison other than $D$ and the common field and masks are read at the setting in question. In particular the conclusion holds for one prescribed sequence of settings. We do not assume that every shift subset and target pattern together fit this family size.

# Keeping only internally direct starts

Draw the uniform $m$-dimensional completion of the common seed $W$ from *Sharp*. Write $r=\dim W=O(n^{0.96})$ and $R=2^r$. All $2^{o(n)}$ factors below are uniform in the stated range. They absorb $\exp(O(k+r+a))$ and polynomial factors in $n$.

For a single setting remove short-orbit starts and lists hitting a target with a solution on $W^2$. There are at most $nM+2kR^2$ such starts, as in *Threshold*, Section 3. The fraction is at most $2^{-n/2+o(n)}$. Call the other starts regular. Every regular list has distinct targets. Two independent uniform starts in the original cell have overlapping lists with probability at most $k^2/L$, since an overlap determines the second start from the first and two indices.

For each regular list use one fixed order per orbit and map the representative to the binary span of its two classes in $F/W$. Thin each list separately, discarding rank-one points and keeping one representative for each distinct plane (rank-two span) with its shift and mark. Rank zero was already excluded. A plane is contained when it lies in $U/W$. A collection of planes is direct when its sum is direct. A regular start is **good** for $U$ if no discarded point is in $U^2$ and all contained retained planes on this one list are direct. The empty collection is direct.

We use three facts from *Frobenius*, Section 3. For a fixed $j$-space the containment probability $p_j$ satisfies
$$
 0\le M^{-j}-p_j\le 2^j(R/M)M^{-j}.
$$
The probability of a live deletion on one list is $O(kR/M+k^2R^2/q)$. The probability of a failure of directness is at most $2^{-n/2+o(n)}$, by (5) there, since a maximal direct subset then has an omitted plane meeting its sum. The one-list Poisson comparison has the same error by (3) there, with exponential factors $\exp(O(k))$.

Let $P'$ be the empirical subprobability counting only good starts, dividing by the original $L$. Thus $P'(v)\le P_U(v)$ for every vector $v$. The preceding bounds and the removed fraction give
$$
 \|\mathbb E_U P'-Q\|_1\le2^{-n/2+o(n)} . \tag{2}
$$
We never renormalize by the random number of good starts.

## The required two-list estimate

Fix two regular starts with disjoint target lists. Let $X,Y$ denote the counts of contained planes after thinning each list separately. We keep a plane occurring on both sides as two labelled elements. Such elements are dependent. Their targets are distinct. Define $b=\lceil0.45k\rceil$. For any set $\mathcal B$ of count vectors of total at least $b$ we prove
$$
 \Pr_U(\text{both starts good},\ X=Y\in\mathcal B)
 \le\sum_{v\in\mathcal B}Q(v)^2+2^{-(1+1/100)n} \tag{3}
$$
for all sufficiently large steps. An unconditional deletion of shared planes at cost of order $2^{-n+o(n)}$ would be too expensive here.

Recall the geometric facts of *Sharp*, Section 2. A target supplies at most $2q$ points and at most four on any line. An invertible binary two-by-two matrix followed by a field translation identifies the entire quartics only for identical targets with the unshifted identity or exchange. The leading form forces the permutation, the mixed term fixes the target and the linear terms fix the shift. Otherwise the integral quartics have at most 16 intersections. A fixed target and mark have at most $Cq/s^2$ representatives for an absolute constant $C$, by the uniform $O(M)$ cell estimate in *Conditioned*. These facts apply before any containment tests.

# Matching estimates with labelled planes

A match pairs a left and right representative at the same shift position with the same mark. For any list of occurrences use disjoint matches, so an occurrence contributes at most once. Let $N_l(t)$ count ordered lists of $l$ labelled elements permitting at least $t$ matches. Repetition is allowed. For any fixed $A\ge1$,
$$
 \sum_{l\ge0}\frac{A^l}{l!q^l}N_l(t)
 \le s^{-2t}\exp((2CA^2+4A)k)\le 2^{-2at+o(n)}
 \qquad(0\le t\le k). \tag{4}
$$
Indeed choose $t$ ordered left-right slot pairs, forgetting the ordering among pairs, in $l!/(t!(l-2t)!)$ ways when $l\ge2t$. There are at most $2Ckq^2/s^2$ options per pair and $4kq$ per remaining slot. This proves (4) by the exponential series. For direct unordered prefixes the same estimate applies since they have $l!$ orderings.

## Moment comparison on the direct event

Let $G$ be the event that the contained family across **both** thinned lists is direct. For a vector $\nu$ of multiplicities by side, shift and mark, put $l=|\nu|$ and let $J_\nu$ count direct contained subsets with those multiplicities. Put $\rho_j$ equal to the number of retained representatives of coordinate $j$ divided by $q$. Write $\mathcal M_t$ for the multiplicities permitting $t$ matches.

The deficits $\rho^\nu/\nu!-\mathbb E J_\nu$ are nonnegative by $p_{2l}\le q^{-l}$. We have
$$
 \sum_{\nu\in\mathcal M_b} 2^l
 \left(\rho^\nu/\nu!-\mathbb E J_\nu\right)
 \le 2^{-n/2-2ab+o(n)}+2^{-n-2a(b-1)+o(n)}. \tag{5}
$$
As in *Sharp*, expand the Poisson moments as ordered lists weighted by $q^{-l}/l!$ across all label orders. The loss of direct lists from the containment probability is at most $4^l R/M$ times their Poisson weight, giving the first term by (4). For a failing list designate the first failure of directness. There are at most $l$ choices of the slot. Removing it leaves at least $b-1$ matches. Given the other slots, a coordinate or the sum of the two coordinates of the removed representative lies in the preimage of the preceding span, of size at most $R4^l$. The line bound gives at most $24kR4^l$ choices. Thus the second contribution is at most
$$
 \sum_{l\ge1}\frac{2^l l\,24kR4^l}{q^l l!}N_{l-1}(b-1)
 \le 2^{-n-2a(b-1)+o(n)}
$$
by (4). Repetitions and equal planes on different sides are included in this estimate.

## A direct prefix and a dependent addition

For direct unordered contained prefixes of length $l$ with at least $t$ matches, count an additional distinct labelled element meeting the prefix span. Weight each such configuration by $3^l$. Write $E_j(t)$ for the sum of expected weighted counts over $l$ when the extra element increases dimension by $j$, $j=0,1$. We claim
$$
 E_1(t)\le2^{-n/2-2at+o(n)},\qquad
 E_0(t)\le2^{-n-2a(t-1)_++o(n)} . \tag{6}
$$
Here $u_+=\max(0,u)$. For increment one the extra point has at most $24kR4^l$ choices and the total containment probability is at most $M^{-2l-1}$. Apply (4) with $A=12$.

For increment zero, write the extra representative as
$$
 w+\sum_{i=1}^l D_i P_i,\qquad
 w\in W^2,\quad D_i\in\operatorname{Mat}_{2\times2}(\mathbb F_2),
$$
with $P_i$ the prefix representatives. There are at most $R^2 16^l$ patterns. The matrices cannot all vanish. Designate a nonzero $D_i$ and fix all the other prefix elements, retaining at least $(t-1)_+$ matches. Choose the targets for slot $i$ and the extra element in at most $(2k)^2$ ways. If $D_i$ has rank one, the output lies on a line, and each of its at most four values confines the input to a line. If $D_i$ is invertible, there are at most 16 possible inputs by quartic intersection unless the two quartics coincide. Coincidence contributes no valid configurations because the representative would repeat an identical target orbit, which appears only once. In particular an actual cross-list duplicate plane has **distinct** targets and is covered by the proper intersection bound even with a single nonzero invertible matrix.

The extra representative is determined by the input. Dividing by $l!$ for ordered prefixes gives
$$
 E_0(t)\le
 \sum_{l\ge1}\frac{3^l R^2 16^l l(2k)^2\,16}{l!\,q^l}
 N_{l-1}((t-1)_+) .
$$
Equation (4) proves the claim. We also use the bound
$$
 \Pr(\text{a direct contained prefix with }t\text{ matches followed by two increments of one})
 \le 2^{-n-2at+o(n)} . \tag{7}
$$
The increments are successive. The line bounds give $24kR4^l$ choices at the first addition and $48kR4^l$ at the second. Multiply by $M^{-2l-2}$ for containment and sum by (4). None of these estimates conditions on maximality of the prefix.

## Inversion

On $G$, the $J_\nu$ are products of binomial coefficients of the contained counts. Invert the binomial moments restricted to $G$, for the event $X=Y\in\mathcal B$. As in *Sharp*, Section 5, the column coefficient at $\nu$ has absolute value at most $2^{|\nu|}$ and vanishes off $\mathcal M_b$. This follows by summing the signed products of binomial coefficients over $(v,v)\le\nu$ for $v\in\mathcal B$. For the independent Poisson moments the absolute convergence follows from $\exp(2\sum_j\rho_j)<\infty$.

On $G^c$, every direct subset permitting $b$ matches extends to an inclusion-maximal direct subset with at least $b$ matches and some omitted element. That element has increment zero or one. The summed weights of all subsets of an $l$-set are $3^l$. Hence
$$
 \sum_{\nu\in\mathcal M_b}2^{|\nu|}\mathbb E(1_{G^c}J_\nu)
 \le E_0(b)+E_1(b).
$$
By (5) and (6) the probability of the matched event on $G$ differs from the independent comparison at means $\rho$ by at most $2^{-n/2-2ab+o(n)}$.

On each side the sum of absolute mean changes to reach $Q$ is $2^{-n/2+o(n)}$ by the ambient cell errors $O(M^{-1})$ per mark and the deterministic deletion counts divided by $q$. Each side has at most $k s(s+1)/2$ coordinates. Poisson coupling bounds total variation by this sum. On $\mathcal B$ the largest atom of either reference law is at most $(C/s^2)^b\le2^{-2ab+o(n)}$. Changing one factor at a time in the matched probability therefore gives
$$
 \Pr_U(G,\ X=Y\in\mathcal B)
 \le \sum_{v\in\mathcal B}Q(v)^2+2^{-n/2-2ab+o(n)}. \tag{8}
$$
This is an upper bound for the good matched mass on $G$ even if some starts failed the deletion test.

# Collisions of two internally direct lists

Suppose both starts are good, $X=Y\in\mathcal B$ and $G$ fails. Choose a bijection between the contained left and right elements matching their positions and marks. There are at least $b$ pairs. Choose an inclusion-maximal subcollection of these pairs whose union of planes is direct. Set $t=\lfloor k/64\rfloor$. We split according to the size of the subcollection. No bound on the number of possible bijections is needed. We count the short witnesses guaranteed by any such choice.

## Fewer than $t$ direct pairs

Write $V$ for the span of the chosen pairs. Its dimension is less than $4t$. Every remaining pair adds at most three dimensions to $V$, and this continues to hold on enlarging $V$. We can successively choose three more pairs such that each time both constituent planes project to dimension two modulo the current span.

Indeed each side separately is direct, so at most $\dim V$ of its planes meet a given $V$ nontrivially: pick a nonzero vector in each intersection and use independence. At each choice the current dimension is at most $4t+6$. Hence at most $8t+12<b$ matched pairs have either plane meeting the current span, for large $k$. This includes already chosen pairs. The joint increment of each new pair is two or three.

Count from an unordered direct prefix of $l<2t$ planes by forgetting its pairing. When the current span has dimension $z\le 4t+6$, consider one new pair, with targets chosen on the two sides. In the upper count we may ignore equality of the marks.

- For increment three, choose the left representative freely in at most $2q$ ways. A coordinate or sum of the right representative is in the preimage of the enlarged span of dimension $z+2$. There are at most $12R2^{z+2}$ choices on that target. The incremental factor after multiplying by $M^{-3}$ is at most $2^{-n/2+o(n)}$, including at most $k^2$ pairs of targets.
- For increment two the projected planes coincide. Hence the right representative is an invertible binary transformation of the left one plus two elements of the preimage of the current span. There are at most $6(R2^z)^2$ such maps. The targets are distinct, so each map has at most 16 possible inputs. The incremental factor after multiplying by $M^{-2}$ is at most $2^{-n+o(n)}$, including the target choices.

These factors use the upper bound $M^{-\text{total rank}}$ on the complete configuration. They require no conditional independence. The prefix costs at most
$\sum_{l<2t}(4kq)^l M^{-2l}/l!\le e^{4k}$.
Multiplying three incremental bounds gives probability at most $2^{-3n/2+o(n)}$ for this case. The prefix can be taken unordered because the tests on the three further pairs depend only on its span.

## At least $t$ direct pairs

Extend the union of $t$ direct matched pairs to a maximal direct subset by adding individual planes. Call it the prefix. It has at least $t$ matches. Outside probability
$$
 E_0(t-1)+2^{-n-2at+o(n)}\le 2^{-n-2at+o(n)}, \tag{9}
$$
no direct prefix with at least $t-1$ matches admits a zero increment and no direct prefix with $t$ matches admits two successive increments of one, by (6) and (7). This includes a prefix obtained by exchanging one plane, since at most one of the original matches is lost. In particular labelled duplicates cannot cause a zero increment over such a prefix.

Here are the exchange and intersection details needed to apply *Sharp*, Section 4, with this restriction. Write the prefix span as $V=\bigoplus_{i=1}^l V_i$. Every omitted plane adds one dimension and all omitted planes have the same image modulo $V$, since otherwise two would add one dimension each. Choose a common outside vector $w$ and write
$$
 P=\langle a_P,w+b_P\rangle,\qquad 0\ne a_P\in V,\quad b_P\in V
$$
for each omitted plane. Call $P$ active at $i$ if $a_{P,i}$, the component in $V_i$, is nonzero.

Project modulo the sum of the other prefix planes. In the resulting three-dimensional space an active image is a plane different from $V_i$ and can replace $V_i$ in a direct prefix. It cannot contain another omitted image by the zero-increment exclusion after exchange. Thus there are at most six active omissions at an index, as a binary three-space has seven planes.

If there are more than six omissions, choose $P$ active at some $i$ and $P'$ inactive there. The image of $P'$ is a line outside the projected plane of $P$. Thus $a_{P',i}=0$ and the vectors $a_{P,i}, b_{P,i}+b_{P',i}$ in $V_i$ are independent. The probability of such a configuration is at most $2^{-3n/2+o(n)}$ even without requiring any matches. To verify this, choose bases of the omitted planes in the displayed form by two binary invertible matrices. Express $a_P,a_{P'}$ and $b_P+b_{P'}$ in the prefix bases and lift the relations to $F$ with three shifts in $W$. The outside vector cancels. Including the choice of $i$, there are at most $36l R^3 2^{6l}$ patterns.

Fix all targets and all prefix representatives except the $i$th. The first vector of $P'$ is specified independently of this missing slot, so gives at most four possibilities for the representative of $P'$ by the line bound. The two remaining relations now express the representative of $P$ as an invertible binary map of the missing slot plus a translation. There are at most 16 choices by quartic intersection. Coincidence would repeat the same orbit at the same target, which is absent from the labelled list. The rank is $2l+1$, giving the bound
$$
 \sum_{l\ge1}\frac{(2k)^{l+2}}{l!}
 36l R^3 2^{6l}\,64(2q)^{l-1}M^{-2l-1}
 \le 2^{-3n/2+o(n)} .
$$
The divisor $l!$ counts permutations of the prefix with the corresponding relabeling of the index and relations.

With at most six omissions the prefix retains at least $b-6$ of the matches of the original bijection. Since $G$ fails there is an extra plane of increment one. This costs at most $E_1(b-6)\le 2^{-n/2-2ab+o(n)}$ for large $k$.

Combining both cases with (8) and (9) proves (3). Indeed $2at=n/32+o(n)$ and $2ab=0.9n+o(n)$, so every error has exponent strictly below $-(1+1/100)n$ for sufficiently large steps, including their sum.

# The Gaussian profile

Choose
$$
 w=\log_2 D+6\log_2 k,\qquad
 \mathcal B=\{v: |v|\ge b,\quad -\log_2 Q(v)\le\log_2 L-w\},
$$
with zero-mass atoms assigned infinite information. Thus $|\mathcal B|\le L2^{-w}$. Overlaps of shifted lists occur with probability at most $k^2/L$ among two independent uniform starts. From (3), bounding overlaps by one and counting irregular starts as zero, we obtain
$$
 \mathbb E_U\sum_{v\in\mathcal B} P'(v)^2
 \le \sum_{v\in\mathcal B}Q(v)^2+2^{-(1+1/100)n}+k^2/L .
$$
Here two starts drawn independently given $U$ contribute only when both are good. The mixed term is controlled by (2), since
$\max_{v\in\mathcal B}Q(v)\le(2/s^2)^b\le2^{-2ab}$.
Expanding the square therefore gives, eventually,
$$
 \mathbb E_U\sum_{v\in\mathcal B}(P'(v)-Q(v))^2
 \le 2\cdot 2^{-(1+1/100)n}+k^2/L.
$$
Cauchy–Schwarz and $L\le2^n$ imply
$$
 \mathbb E_U\left(\sum_{v\in\mathcal B}|P'(v)-Q(v)|\right)^2
 \le (k^2+2)2^{-w}.
$$
By Markov's inequality the probability this sum of absolute errors exceeds $1/k$ is at most $(k^2+2)/(D k^4)$. Summing over settings gives $o(1)$ since their minimum size tends to infinity. No union bound on the reference tails is needed.

For a completion satisfying these bounds, test total variation by the mass deficit. Since $P_U\ge P'$ pointwise,
$$
 \begin{aligned}
 d_{\rm TV}(P_U,Q)
 &=\sum_v(Q(v)-P_U(v))_+\\
 &\le 1/k+Q(\mathcal B^c)\\
 &\le 1/k+\Pr_Q\{J(X)>\log_2 L-w\}+\Pr_Q\{|X|<b\}.
 \end{aligned}
$$
The last probability is $\exp(-\Omega(k))$ by the lower tail of a Poisson variable with mean $k/2$. By *Window*, (7), $J(X)$ has a uniform normal approximation with error $O(k^{-1/2})$ and $\sqrt{\mathcal V}\sim a\sqrt{2k}$. The bounded normal density gives the upper estimate in (1).

Conversely, for any empirical measure from $L$ samples its support captures at most $1/k$ of the reference mass on atoms with $J>\log_2 L+\log_2 k$. Using that event outside the support gives the lower estimate with error $O(k^{-1/2}+(\log_2 k)/(a\sqrt k))$. This establishes (1) on the high-probability event.

## Selecting a common space

Intersect the event with the earlier high-probability selections of *Window*. The probability of preserving the prescribed unrestricted solution orbit is $e^{-1/2}+o(1)$ by *Masks*, Section 6. The intersection still has that asymptotic fraction. Counting graphs in $F/W$ gives at least $2^{(m-r)m}$ possible completions before selection. The resulting abundance follows from $r=O(n^{0.96})$. Each selection can serve as the old space for the next step.

The retained degree dichotomy of *Conditioned* concerns each individual system at nonzero coefficients $b_*,c$ and arbitrary offsets. Specialize the target and intersect the allowed input labels with $u_0+v_0=\operatorname{Tr}(b_*/c^2)$. If the intersection is empty, the unit is derivable through degree $2(a+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on that intersection. Obtaining a reduced basis requires iterative Boolean degree $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. These statements use the same seed and simultaneous span conditions. $\square$

# Interpretation and limits

In the trace-only target case $h=1$. For a fixed trace class, let $\mathcal H=kH_*$ and $\mathcal V=kV_*$. With $k_*=(n-2)/H_*$, consider integer shift counts
$$
 k=k_*+u\sqrt{k_* V_*}/H_*+o(\sqrt{k_*})
$$
for fixed real $u$. Since $\log_2 L=n-2+o(1)$, the distance tends to $\Phi(u)$ on the selected spaces. The shift scale $\sqrt{k_*V_*}/H_*$ is asymptotic to $\sqrt{2k_*}$. In (1), varying label ranks enter through the actual cell size $L$.

The family must be specified before completing $U$. One may, for example, choose polynomially many settings through this window. The result does not settle uniform attainment in the window over all possible shift subsets. It concerns the full vector of unordered off-diagonal counts. Applying a Boolean rule can reduce total variation, so its own error need not have the same profile. The degree conclusions rely on the preceding filtered-algebra arguments on a sparse tower and await independent review.

# Reproducible checks

Run `python3 verify_geometric.py | diff - geometric-checks.txt` in the manuscript directory with Python 3.10 or newer and assertions enabled.

- Synthetic binary planes test all eight paths of three joint increments in $\{2,3\}$, including coincidences. The checker verifies directness within each side, maximality of the initial direct pair, and the lower bound on eligible pairs after each addition.
- All 5,461 words of length at most six over two sides and two marks test the effect of a deletion on match counts. The checker verifies 16 slot designation identities with repeated elements.
- Over the field of order 256 with modulus 0x11b use $A_2=0$, $b_0=1$, input and target coefficient lists $(1,16)$ and $(1,2)$ and conjugate rational coordinates 3 and 5. With zero seed and with the span of 1 the thinned lists share four and fourteen planes respectively. Each shared plane keeps its two side labels. For all 200,787 and 11,811 respective completions, the matched incidence totals grouped by rank agree with counts using Gaussian binomial coefficients. There are 660 and 102 nonempty good collisions of rank two. These test the case where each side is direct and the union is dependent.
- The checker tests the deficit bound after discarding observations without renormalizing on 6,138 finite examples, using exact rational arithmetic.

The two censuses overlap as sets of spaces. They check finite identities in the proof. They do not certify asymptotic convergence or establish the earlier degree results.
