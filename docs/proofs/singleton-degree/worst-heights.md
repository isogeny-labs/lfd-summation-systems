# Geometry of the two profile edges

Use *Exact positive heights of the normalized excess* with $b=2,4$, $0\le\beta<\tau\le1/54$, $p=\tau-\beta$ and fixed $s>0$. For a block with selected convergent $m/Q$ put
$$
 l_Q=Q^{-1/p},\quad T=R l_Q,\quad U=|\sigma-m/Q|^{-1} l_Q,\quad
 z=DR(m/Q-\sigma).
$$
In a cell centered at $m\eta_N/Q-\mathcal A_N(m/Q)+j/Q$ modulo one the profile in the scaled coordinate $y$ (signed distance from the center divided by $l_Q$) is
$$
 T^p J(z,Ty),\qquad |z|=DT/U .
$$
Here $\mathcal A_N$ is the exact action. All component intervals below refer to a single copy of this profile on the real line. For a positive fixed lower threshold all relevant copies fit strictly inside their cells for large $Q$: the scaled cell length is $1/(Q l_Q)\to\infty$, while the decay estimate of *Exact positive heights* confines superlevels to $|y|\ll T^{-1+2p}$ and requires $T$ bounded below.

**Profile lemma.** For every nondegenerate section the function $J(z,t)$ on its positive support strictly increases up to a single maximum and then strictly decreases. For $z$ in a compact set of nondegenerate sections, put $A(z)=\omega(u_b)\sqrt{2/K}$ times the section area. Let $[a_T(z,w),b_T(z,w)]$ be the closed superlevel interval of $T^p J(z,Ty)$ at height $w>0$. Uniformly for $w$ in a compact positive range, as $T\to\infty$,
$$
 a_T(z,w)=-\frac{A(z)^2}{w^2}T^{-1+2p}+O(T^{-1}),\qquad
 b_T(z,w)=O(T^{-1}).
 \tag{1}
$$
For all bounded sections including degeneracies, the superlevel length, zero if empty, satisfies
$$
 b_T-a_T\ll_w T^{-1}+A(z)^2 T^{-1+2p}.
 \tag{2}
$$

**Proof.** On the rectangle $[v_-,v_+]\times[w_-,w_+]$ let $a,b'$ be the two lengths $\sigma(v_+-v_-)$ and $w_+-w_-$ in increasing order. Set $x=w_+-\sigma v_- -t$. The rectangle integral from *Exact positive heights* is a positive constant times
$$
 x_+^{3/2}-(x-a)_+^{3/2}-(x-b')_+^{3/2}+(x-a-b')_+^{3/2}.
$$
Its derivative in $x$ is positive for $0<x\le b'$. On $(b',a+b')$ the derivative divided by $3/2$ equals $\sqrt x-\sqrt{x-a}-\sqrt{x-b'}$, strictly decreasing and negative at the right endpoint. Beyond $a+b'$ the derivative is negative by strict concavity of the square root. Reversing the coordinate proves the assertion in $t$. Both endpoints vary continuously when the level is strictly between zero and the maximum, by strict monotonicity and joint continuity. As a level approaches the maximum the interval collapses to the unique maximizer.

Choose a common $M>0$ bounding $|w'-\sigma v|$ throughout the sections, where $w'$ is the second section coordinate. For $t<-M$ the kernel bounds give
$$
 \frac{A(z)}{\sqrt{-t+M}}\le J(z,t)\le\frac{A(z)}{\sqrt{-t-M}} .
$$
There is no support for $t\ge M$. Thus every superlevel lies in
$[-M/T-A(z)^2T^{-1+2p}/w^2,M/T]$, proving (2). When $A(z)$ stays bounded below the level is exceeded at $t=-2M$ for large $T$. At the left endpoint the same kernel bounds give $-Ta_T=A(z)^2 T^{2p}/w^2+O(M)$, proving (1). $\square$

# The criterion for all prescribed first shifts

Let $\sigma$ be irrational, $\Lambda=\lambda_0 b^N$ on the prescribed progression and $R=\Lambda^{1/(3-2\tau)}$. For a first translation sequence $\eta=(\eta_N)$ and a fixed second translation $\xi$ write
$$
 Y_N(\xi)=R^{-\beta}\left(R^3\Pr(X_{\eta_N,\xi}\le L_b+s/R)-c_b s^3\right),
 \qquad E_\eta(h)=\{\xi:\limsup_N Y_N(\xi)=h\}.
$$
The probability uses the translated phase model with the outer scale sampled logarithmically within the block. Choose the primitive step independently of the shifts on each block as in *Exact positive heights*. The normalized correction $B_N$ is the profile of Section 1 for a selected convergent in the band $R|m/Q-\sigma|\le C$. The same formula uses the selected fraction for any other in-band step. Off band $B_N=0$. By *Dual sums*,
$$
 Y_N(\xi)=B_N(\xi)+O(R^{-\beta-1/10000})
$$
uniformly. At every fixed positive level, only convergents can contribute eventually by Section 1 of *Exact positive heights*.

For each convergent $m/Q$, let $M_Q$ be the maximum of the corrections on the blocks selecting that fraction in band, or zero for an empty family. The family is finite since $\sigma$ is irrational. Put $P_Q=\sup_\xi M_Q(\xi)$, independent of the shifts. Let
$$
 \alpha=1-2p,\quad u_Q=Q|\sigma-m/Q|^p=U^{-p},\qquad
 d_Q=l_Q\min(1,U^{-\alpha})=l_Q\min(1,u_Q^{1/p-2}).
$$
Use the gauges $g(r)=r^p L(1/r)$ of *Hausdorff measures of exceptional translations*, with $L$ positive, eventually nonincreasing and slowly varying at infinity, and $g(r)/r$ eventually monotone.

**Theorem.** For any fixed $h>0$, the following are equivalent:

* For every prescribed first sequence $\eta$, the set $E_\eta(h)$ has infinite Hausdorff $g$-measure in every nonempty open arc.
* For every $0<\epsilon<h$,
$$
 \sum_{Q:\,P_Q>h-\epsilon} Q g(d_Q)=\infty .
 \tag{3}
$$

If a sum converges, a sequence $\eta$ can be chosen for which $\mathcal H^g(E_\eta(h))=0$. The construction may depend on the height. The quantifier over first sequences does not require any one second shift to work for all first sequences.

## Available blocks and translated copies

For each $Q$ work modulo one period in the scaled coordinate, of length $1/(Q l_Q)$. The $T$ values form a geometric progression with ratio $\lambda=b^{1/(3-2\tau)}>1$, restricted by selection and the band $T\le CU$. In any range $T\ge T_0>0$, $T\le CU$, every block of this progression selects $m/Q$ for sufficiently large $Q$. Indeed $R\ge T_0 Q^{1/p}$, and the absolute determinant with any primitive choice is at most $(C+3)Q/\sqrt R=o(1)$ by the step bounds of *Exact positive heights*. This integer vanishes and the two reduced fractions agree. We can translate the copy on each block to any location in its period independently by choosing $\eta_N$, since $m\eta_N$ can attain any residue modulo one for $m\ne0$. The center always includes the exact action from Section 1.

# A surviving interval for every placement

Fix $0<w<v$. We prove that whenever $P_Q>v$ and $Q$ is large, the set $w<M_Q<v$ contains a translated grid of $Q$ closed intervals of length at least $c_{w,v}d_Q$, for a constant independent of the first sequence. For bounded $U$ this follows directly from the deterministic crossing argument in *Exact positive heights* since $u_Q$ is then bounded below. We prove the remaining assertion by contradiction along any sequence of alleged failures with $U\to\infty$, $Q\to\infty$ and largest available length divided by $d_Q$ tending to zero.

In scaled coordinates write $W=U^{-\alpha}$ and $k=(w+v)/2$. Pick $0<\delta<C$ so small that $|z|\le D\delta$ gives a compact set of nondegenerate sections. At $T\le\delta U$ call the copies early. The remaining copies have $\delta U<T\le CU$, so their number is bounded by a fixed constant. Passing to a subsequence, keep that number fixed and let the corresponding section areas converge, ordering these copies by $T$. Discard from this latter list exactly those with area tending to zero. By (2) their combined superlevel length at $k$ in one period is $o(W)$, since $U^{-1}=o(W)$. All remaining sections, including the early ones, have area bounded below on this subsequence.

Consider the union of closed superlevel intervals at $k$ of the remaining copies. It is nonempty for large $U$: take $T$ between $T_1$ and $\lambda T_1$ with $T_1$ a large fixed number. Its scaled section tends to the central section and the peak exceeds $k$ by positivity and the factor $T^p$. The union has length $O(1)$ per period by (2) and geometric summation, since a nonempty interval requires $T$ bounded below. Its number of components is $O(1+\ln U)$ by strict unimodality. The period length tends to infinity, whereas $(1+\ln U)W\to0$. Consequently there is a complementary gap of length at least $W$ ending at the left endpoint of some retained superlevel interval.

Immediately to the left of that endpoint, the corresponding copy stays above $w$ for length at least $cW$ with some $0<c<1$ fixed on this subsequence. For bounded $T$ this follows from the uniform continuity estimate for $J$ in *Exact positive heights* and the fixed margin $k-w$, even at a point maximum. For sufficiently large $T$ subtract the left endpoints in (1) at levels $w,k$. The difference is
$$
 A(z)^2(w^{-2}-k^{-2})T^{-\alpha}+O(T^{-1})\gg W,
$$
using the lower area bound and $T\le CU$. We can take a smaller closed subinterval in the gap. All retained copies there are below $k$. Deleting the discarded superlevel intervals costs $o(W)$ and splits this subinterval into boundedly many pieces. A closed interval of length comparable to $W$ survives with $w<M_Q<v$, contradicting failure. Repeating in each period proves the grid assertion.

## From the grid to exact heights

Assume (3). Choose countably many windows $0<w_j<v_j<h$ with $w_j\to h$. For window $j$ take all sufficiently large $Q$ with $P_Q>v_j$ and intervals of length $c_j d_Q$ as above. On each interval the maximum at its own denominator is strictly below $h$. Their enlargements to length $g(c_j d_Q)$ cover almost every point infinitely often by the periodic grid argument in *Hausdorff measures of exceptional translations*. Indeed $g(c_j d_Q)\asymp_j g(d_Q)$, and (3) gives divergence of the sum of enlarged union lengths $\min(1,Qg(c_jd_Q))$.

We check the exclusion estimates for applying the relative interval construction of *Exact positive heights*, Section 4. The earlier excluded sets $\{M_d>h\}$ for $d<Q$, after omitting a fixed initial segment, use $O_h(Q^{2p/(1-p)}\ln(2Q))$ arcs by Section 2 there. The enlarged lengths are $O_j(1/Q)$ since $d_Q\le l_Q$. Thus deleting original targets meeting earlier exclusions loses enlarged coverage on the allowed set only in summable neighborhoods of the earlier endpoints. At the same denominator there is no loss. For later denominators put $a_0=1/p$ and let $Q'$ be the next convergent denominator. Since $P_Q>v_j$, we have
$$
 Q'\gg_j Q^{a_0-1},\qquad U\le (Q'+Q)Q^{1-a_0}
$$
by the convergent bounds. The entire later tail has length $O_h((Q')^{2-a_0})$, and
$$
 \frac{(Q')^{2-a_0}}{d_Q}
 \ll Q^{a_0}(Q')^{2-a_0}(1+Q' Q^{1-a_0})^\alpha
 \ll_j Q^{a_0-(a_0-1)(a_0-2)}=o(1).
$$
For the last bound use $Q'Q^{1-a_0}\gg_j1$ and $a_0\ge54$.

Thus in any root interval, after dropping a finite initial segment of exclusions, the closed allowed set fills at least $99$ percent of the root and of every sufficiently late retained child for each window. The layered construction there with a schedule revisiting every window gives infinite local $\mathcal H^g$ measure on this allowed set in the intersection of the retained limsups. Membership forces $M_Q>w_j$ infinitely often for every $j$ and $M_Q\le h$ eventually. Only finitely many nonconvergent blocks can exceed $h$, and the error between the correction and the normalized excess vanishes. This proves sufficiency.

# Concentrating the intermediate heights by a choice of shifts

For fixed $h>0$ we now construct placements for which, for all large $Q$ with $U$ sufficiently large, the set
$$
 h-e<M_Q<h+e
 \tag{4}
$$
lies in two intervals per period of scaled lengths $O(U^{-\alpha})$. Here $e$ is a sufficiently small fixed positive number which can be made arbitrarily small. The placements at different denominators are compatible since each block selects just one direction.

For each contributing copy call the closed superlevel at $h+e$ its inner interval, and that at $h-e$ its outer interval. We arrange for a single connected inner union and short portions of the outer union extending beyond its two ends. All placement details below refer to scaled coordinates within one period.

## Starting the connected interval

Put $m(z)=\max_t J(z,t)$ and $m_0=m(0)>0$. Continuity near zero follows from the rectangle formula and the uniform decay in $t$. Choose a small number $c>0$ and take as the first copy in the construction the earliest geometric value $T_0$ satisfying
$$
 m_0 T_0^p\ge (1+c)h .
$$
It satisfies $m_0T_0^p<\lambda^p(1+c)h$ and lies in a fixed compact positive range. This value and its immediate predecessors are available for large $Q,U$ by Section 2. We take $1+c<\lambda^p$ and $e$ sufficiently small relative to $c$. For large $U$ all copies before $T_0/\lambda$ have peak below $h-e$, since their central peak is at most $(1+c)h/\lambda^p$ and their $z$ tends uniformly to zero.

We specify why the predecessor's outer interval, if nonempty, can be hidden wholly inside the first inner interval. In the limit $c\downarrow0$, $0<e\le ch/4$, $U\to\infty$, a contributing predecessor has central peak tending to $h$: it is below $(1+c)h$ and its actual peak is at least $h-e$. Its outer interval length tends to zero by strict unimodality and continuity. In that case the first central peak tends to $\lambda^p h>h$, so its inner length stays bounded below. This compactness argument yields a sufficiently small fixed $c$, then allows all sufficiently small $e$ and sufficiently large $U$. We place any such predecessor inside the first inner interval. The first inner interval itself always has positive length bounded below for these fixed choices, since its actual peak is eventually at least $(1+c/2)h$. Denote this initial inner length by $L_0$.

## Continuing through the nondegenerate sections

Take $\delta>0$ small with $\delta<C$ so that all $T_0\le T\le\delta U$ have nondegenerate sections and
$$
 m(z)T^p\ge(1+c/2)h .
$$
This follows by taking $m(z)/m_0$ uniformly close to one for $|z|\le D\delta$. The copies in this range are consecutive in the geometric progression. Write $L_T$ for the inner length and $D_T$ for the outer length minus the inner length. Uniformly over this range and for sufficiently small $e$ there are constants $c_*,C_*>0$ independent of $e$ such that
$$
 c_* T^{-\alpha}\le L_T\le C_* T^{-\alpha},\qquad
 \lim_{e\downarrow0}\ \sup T^\alpha D_T=0 .
 \tag{5}
$$
For bounded $T$ use compactness and continuity of both endpoints away from a peak level. For large $T$, (1) gives the length at height $h\pm e$ after multiplication by $T^\alpha$ as $A(z)^2/(h\pm e)^2+O(T^{-2p})$. This proves (5) by first taking the large-$T$ cutoff high and then shrinking $e$. In particular we can require for all these copies
$$
 D_T\le \frac{c_*}{10}\lambda^{-2\alpha} T^{-\alpha}.
 \tag{6}
$$

Place the next inner intervals by alternating the right and left ends, starting on the right. For a right addition, put the left endpoint of its inner interval at the current right endpoint of the inner union. This touches the union and extends it by its full length $L_T$. Its own outer extension on the left is at most $D_T<L_0$ by (5) and (6), so does not change the opposite end. The old outer extension on the right is bounded by $D_{T'}$ from the last copy placed on that side, or from $T_0$ if it has not yet been revisited. Since $T/T'\le\lambda^2$, (6) gives $D_{T'}\le L_T/10$. Thus the old extension is covered by the new inner interval, and the new extension is at most $D_T$. At a left addition interchange left and right. The inner intervals are closed, so no gaps at touching endpoints can contribute to (4).

The whole union has bounded length since $\sum_{T\ge T_0}T^{-\alpha}$ over the geometric sequence is bounded. It fits without overlap with its translates for large $Q$. For $U$ sufficiently large there have been at least two additions, and the last two values of $T$ are comparable to $U$ by construction. Both outer extensions are then $O(U^{-\alpha})$. Finally for $T>\delta U$ all remaining outer lengths are $O(U^{-\alpha})$ by (2), even at degenerating sections. Place each remaining outer interval inside the original first inner interval. This proves the asserted cover of (4).

## Summing the cover

Suppose (3) fails for $\epsilon=\epsilon_0$. Take $0<e<\epsilon_0$ small enough for the construction. On denominators with $U$ above its fixed cutoff, use the constructed placements. For the other denominators choose translations arbitrarily. If $\xi\in E_\eta(h)$ then (4) holds for infinitely many $Q$. Indeed the limsup of the $M_Q$ is $h$ since $h>0$, each group is finite and positive levels eventually require convergents. All these $Q$ satisfy $P_Q>h-\epsilon_0$. The constructed cover uses at most $2Q$ arcs of lengths $O(d_Q)$ in the original variable per large-$U$ denominator. For bounded $U$ the superlevel cover in Section 1 of *Exact positive heights* costs $O(L(Q^{1/p}))=O(Q g(d_Q))$ per denominator since $d_Q\asymp l_Q$ there. Both costs are summable by the failed divergence test and slow variation. Hence $\mathcal H^g(E_\eta(h))=0$, completing the proof of the theorem. $\square$

# Consequences and limitations

## The minimum dimension over first sequences

For $0<h\le\limsup_Q P_Q$ finite, define
$$
 D_h=\lim_{\epsilon\downarrow0}
       \limsup_{Q:\,P_Q>h-\epsilon}\frac{\ln Q}{\ln(1/d_Q)} .
$$
The limit exists by nesting, and $0\le D_h\le p$. Then
$$
 \min_\eta\dim_{\rm H} E_\eta(h)=D_h .
 \tag{7}
$$
Here the choice of sequence for the minimum may depend on $h$.

For the lower bound let $0<t<D_h$. In every window of the proof of (3) we can thin the target denominators to infinitely many for which $Qd_Q^t\to\infty$. Use enlarged lengths $1/Q$ instead of the gauge enlargements. These cover the circle at each such denominator, are eventually at most the $t$ power of the original length in each fixed window, and exceed the original length by a factor tending to infinity. The same earlier endpoint and later tail estimates apply. As in the dimension proof of *Exact positive heights*, the layered construction with masses proportional to the chosen enlarged lengths yields infinite local $\mathcal H^t$ measure. In the intermediate interval estimate, children met at a branching have original lengths at most the test length $r$, so each enlargement in the first layer met costs at most $r^t$. This proves the lower bound. When $D_h=0$ nonemptiness still follows from *Exact positive heights*.

If $D_h=p$, the upper bound follows for every sequence from *Exceptional fixed translations*. Otherwise some threshold $h-\epsilon_0>0$ has inner limsup strictly below $p$. Along its qualifying denominators $U$ must tend to infinity, since any bounded subsequence would give ratio tending to $p$. Thus $P_Q\to\infty$ on that family by the central positivity argument at any sufficiently large fixed $T$. All narrower windows have the same qualifying tail, so their common inner limsup is $D_h$. For any $t>D_h$ the series of $Q d_Q^t$ on this family converges: choose $t'$ strictly between $D_h$ and $t$ to get $Qd_Q^t\le Q^{1-t/t'}$ eventually, and use geometric growth of the denominators. The single placement in Section 4 covers (4) with $e<\epsilon_0$ at summable $t$ cost for every such $t$. This proves (7).

## A conditional separation of the two laws

For an illustration of the arithmetic tests, put $a_0=1/p$ and fix $\nu>a_0$. Suppose the convergent denominators satisfy $Q'\asymp Q^{\nu-1}$ for all late $Q$. This growth can be realized for an abstract irrational number by taking the next partial quotient to be $\lfloor Q^{\nu-2}\rfloor$ after a finite prefix. The assumption gives
$$
 U\asymp Q^{\nu-a_0},\qquad d_Q\asymp Q^{-(2+(1-2p)\nu)},\qquad P_Q\to\infty.
$$
The minimum dimension for every fixed positive height is then $1/(2+(1-2p)\nu)<p$. Independent uniform first translations would instead give dimension $p$ and infinite local $\mathcal H^p$ measure by *Exact positive heights*. This describes what the laws imply under that arithmetic condition. The continued fraction example does not show that the velocity ratio of an actual optimizer satisfies it.

The series in (3) controls a statement universal over prescribed sequences. Convergence at one cutoff produces an adverse sequence for that height and does not decide the measure for every other sequence. We have not assigned an arithmetic type to either optimizer. For rational slope the fixed denominator cover of *Exceptional fixed translations* gives zero $\mathcal H^g$ measure for positive heights. The original recursion uses both shifts zero and shares the same normalized limsup as the translated model at that pair by the absolute vanishing error. Neither the adverse placements nor the almost sure law for independent first translations settle membership of that particular point. No equidistribution on the prescribed orbit is assumed.

## Reproducibility

With Python 3.10 or later and assertions enabled, run

    python3 verify_exact_excess.py | diff - exact-excess-checks.txt
    python3 verify_worst_heights.py | diff - worst-heights-checks.txt

The new checker verifies exponent identities, the polynomial for the derivative zero on 110 rectangular aspect examples, and the interval inequalities in 2,880 alternating additions with rational geometric factors. These test the algebra of the construction. Uniformity over geometric phases and the limiting measure bounds follow from the proofs.

The probability defining the normalized excess samples the outer scale logarithmically on a single block. The symbol $U$ in this paper denotes an approximation parameter. The exponents $\tau,\beta$ are independent of the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
