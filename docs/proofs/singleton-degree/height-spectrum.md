# Distribution of maxima in one period

Use *Worst-case gauge law for exact heights* with irrational $\sigma$, $b=2,4$, $\Lambda=\lambda_0 b^N$, $R=\Lambda^{1/(3-2\tau)}$, $0\le\beta<\tau\le1/54$, $p=\tau-\beta$ and fixed $s>0$. Fix one sequence of first translations $\eta_N$ for the entire discussion. We ask which heights have large exact level sets in the variable $\xi$, the second translation held fixed across blocks. For each convergent $m/Q$ put
$$
 l_Q=Q^{-1/p},\qquad u_Q=Q|\sigma-m/Q|^p,\qquad
 U=u_Q^{-1/p},\qquad T=R l_Q .
$$
Write $M_Q$ for the maximum of the normalized corrections on all blocks selecting this convergent in the band, zero for an empty group. In the coordinate $y=\xi/l_Q$ this is periodic with period $D_Q=1/(Q l_Q)$. Use the locally finite measure on positive heights
$$
 \nu_Q(B)=|\{0\le y<D_Q:M_Q(l_Q y)\in B\}|,
$$
where $|\cdot|$ is Lebesgue length. The measure is unnormalized. The expanding period includes long regions at very small heights.

**Tail lemma.** There are constants $0<c_0<C_0<\infty$ depending only on the geometry and exponents such that for each fixed $H>0$, along any sequence with $Q\to\infty$ and $u_Q\to0$,
$$
 c_0 H^{-1/p}\le \nu_Q((H,\infty))\le C_0 H^{-1/p}
 \tag{1}
$$
eventually. The upper bound applies for all large $Q$ without the condition on $u_Q$. Among the contributing blocks those with $T>A H^{1/p}$ cost a total length $O(H^{-1/p} A^{-(1-2p)})$ for $A\ge1$.

**Proof.** Up to translation the individual profiles are $T^p J(z,Ty)$ with $|z|=DT/U$ and $J(z,x)\le C(1+|x|)^{-1/2}$. Thus exceeding $H$ requires $T\ge c_1 H^{1/p}$ and gives a length at most
$$
 2C^2 H^{-2} T^{-1+2p}
   =2C^2 H^{-1/p}(T/H^{1/p})^{-1+2p}
$$
per period. The $T$ values belong to a geometric progression of ratio $\lambda=b^{1/(3-2\tau)}>1$. Geometric summation proves both upper bounds.

For the lower bound choose $j_0,r_0>0$ with $J(z,x)\ge j_0$ for $|x|,|z|\le r_0$ by the interior rectangle of *Exceptional fixed translations*. Fix $A_0>0$ with $A_0^p j_0>1$. There is a block with $A_0 H^{1/p}\le T<\lambda A_0 H^{1/p}$ for all large $Q$. Along the indicated sequence $T/U\to0$, so this block lies in the band and selects the convergent by the integer determinant argument in *Worst-case gauge law*. It exceeds $H$ on a translated interval of length $2r_0/T$, contained within one cell for large $Q$. This proves (1). $\square$

In particular for any fixed $K$ large enough that $C_0K^{-1/p}<c_0/2$,
$$
 \nu_Q((H,KH])\ge (c_0/2)H^{-1/p}
$$
eventually on every such sequence. The bound is independent of the placements of the translated copies.

# A closed set of heights for a single sequence

Let $g(r)=r^p L(1/r)$ be a gauge of *Hausdorff measures of exceptional translations*, abbreviated *Gauges*. Thus $L$ is positive, eventually nonincreasing and slowly varying at infinity, and $g(r)/r$ is eventually monotone. Write $w_Q=L(Q^{1/p})$. Let $E_\eta(h)$ be the set of fixed second translations $\xi$ for which the limsup of
$$
 Y_N(\xi)=R^{-\beta}\left(R^3\Pr(X_{\eta_N,\xi}\le L_b+s/R)-c_b s^3\right)
$$
equals $h$. The translated phase model samples the outer scale logarithmically in the block. The absolute vanishing error of *Dual sums* and the finite grouping into convergents in *Exact positive heights* give, for $h>0$,
$$
 \xi\in E_\eta(h)\quad\Longleftrightarrow\quad\limsup_Q M_Q(\xi)=h.
$$
Indeed each group is finite for irrational $\sigma$, and for every fixed positive cutoff only convergents contribute above it on sufficiently late blocks.

**Theorem.** Suppose
$$
 \sum_{Q:\,u_Q\le C} w_Q=\infty\qquad\text{for every }C>0 .
 \tag{2}
$$
For every prescribed first sequence $\eta$ there exists a relatively closed set $S\subset(0,\infty)$ such that
$$
 \begin{aligned}
 |S\cap[H,KH]|&\ge cH \qquad(H>0),\\
 \mathcal H^g(E_\eta(h)\cap I)&=\infty
   \qquad(h\in S,\ I\text{ any nonempty open arc}).
 \end{aligned} \tag{3}
$$
The constants $c>0$, $K>1$ depend only on the fixed geometry and exponents. The same $\eta$ is used at all heights. The witnessing second translations necessarily differ for distinct heights. Conversely if (2) fails, beyond a finite height every level has zero $\mathcal H^g$ measure for every $\eta$.

**Necessity.** Suppose the sum in (2) converges at $C=C_*>0$. Put $P_Q=\sup_\xi M_Q(\xi)$. Since $T\le C_{\rm band} U$ on each selected block, the boundedness of $J$ gives $P_Q\le C_2/u_Q$. Thus for $h>2C_2/C_*$ the series of $w_Q$ over $P_Q>h/2$ converges. The necessary condition in *Exact positive heights* gives the zero assertion.

## Uniform absolute continuity on a multiplicative height range

Keep $K$ as chosen after (1). For every $\gamma>0$ there is $\delta>0$, independent of $H$ and the translations, such that for each fixed $H>0$, along $Q\to\infty$, $u_Q\to0$, eventually
$$
 H^{1/p}\nu_Q(HB)\le\gamma
 \quad\text{for all Borel } B\subset [1/2,2K]\text{ with }|B|<\delta .
 \tag{4}
$$
Here $HB$ denotes dilation in height. Take $A$ sufficiently large that the contribution of all profiles with $T>A H^{1/p}$ for heights at least $H/2$ costs at most $\gamma/3$ after scaling, using the tail bound at $H/3$. A maximum in $HB$ is attained by an individual profile. Thus we may bound preimages by a sum over the remaining profiles with $a\le t=T/H^{1/p}\le A$ for some fixed $a>0$. There are at most $n_A$ of them, independent of $H$ and $Q$.

In coordinates $x=H^{1/p}(y-y_{\rm center})$ and height divided by $H$ their functions are
$$
 f_{t,z}(x)=t^p J(z,tx).
$$
The relevant $x$ lie in a common compact interval by decay, and $|z|\le DAH^{1/p}/U\to0$ for fixed $H$. The function $J$ and its first derivative in the second variable are jointly continuous near the central section by the positive-part powers $3/2$ in the rectangle formula. From the derivative computation in Section 1 of *Worst-case gauge law*, on the positive support of $J(0,\cdot)$ the derivative vanishes only at the maximizer $x_0$. Exclude $|tx-x_0|<r$ with $r>0$ so small that the total excluded length is at most $2n_A r/a<\gamma/3$. On the remaining points with $f_{t,z}\ge1/2$, the absolute derivative is bounded below by some $m>0$ for all sufficiently small $|z|$, by compactness and the central derivative assertion. The two monotone branches on the positive support therefore give preimage length at most $2|B|/m$ on these points by change of variables. This applies to arbitrary Borel sets, including disconnected ones. Taking $2n_A\delta/m<\gamma/3$ proves (4).

## Weighted limits

Condition (2) is equivalent to the existence of an increasing subsequence $\mathcal Q$ with $u_Q\to0$ and divergent sum of $w_Q$. For the forward direction concatenate successive finite groups of weight at least one with $u_Q\le1/j$ at stage $j$. The reverse follows by taking tails. Use the weighted averages
$$
 \mu_X=\frac{\sum_{Q\in\mathcal Q,\ Q\le X}w_Q\nu_Q}
             {\sum_{Q\in\mathcal Q,\ Q\le X}w_Q}.
$$
They are uniformly bounded on compact subsets of $(0,\infty)$ by (1), so a subsequence converges vaguely to a locally finite positive measure $\mu$. For example extract on a countable dense collection of continuous tests on compact subintervals, and use the local bounds and representation of positive linear functionals. The compact-set upper limit inequality for vague convergence gives
$$
 \mu([H,KH])\ge(c_0/2)H^{-1/p}
$$
for every $H>0$, since the bound after (1) holds on a tail and the initial weights become negligible. For a relatively compact open $B\subset(1/2,2K)$ of length below $\delta$, the open-set lower limit inequality and (4) give $\mu(HB)\le\gamma H^{-1/p}$. In particular $\mu$ is absolutely continuous locally, by outer approximation on this collection of height ranges.

Let $S$ be the support of $\mu$ in $(0,\infty)$. Choose $\gamma=c_0/4$. If $S\cap[H,KH]$ had length below $\delta H$, enclose it in $HB$ as above. This would contradict the lower mass bound since the complement of the support is null. This proves the first line of (3) with $c=\delta$. We use one vague limit for all heights. Only the required initial cutoffs in (4) vary with $H$.

# From recurrent windows to an exact limsup

Fix $h\in S$. We must realize this exact height even if the support approaches $h$ only from above. Take $\epsilon_j=h/(4j)$ and $W_j=(h-\epsilon_j,h+\epsilon_j)$. For each $j$ there is a constant $d_j>0$ with
$$
 \sum_{Q\in\mathcal Q:\,\nu_Q(W_j)>d_j} w_Q=\infty.
 \tag{5}
$$
In fact $\mu(W_j)>0$, so the lower limit of the averages along the chosen subsequence is positive. Take $d_j<\mu(W_j)/2$. If the sum were finite, the boundedness of $\nu_Q(W_j)$ from (1) would give upper limit at most $d_j$.

## Truncation before selecting an interval

Fix $j$ for the moment. In one scaled period of a denominator from (5), ignore profiles with $T>A$ for a large constant $A$. The set on which any ignored value exceeds $h/2$ has length $O_h(A^{-(1-2p)})$ by Section 1. Profiles with $T$ below a fixed positive number depending on $h$ cannot reach $h/2$ either. Thus membership of the truncated maximum in $W_j$ is decided by at most $O_h(1+\ln A)$ profiles. This truncated event has length at least $d_j/2$ for large $A$, since the full maximum was in the window on length exceeding $d_j$.

Each individual profile has interval superlevel sets at positive thresholds in one cell, by strict unimodality, with empty sets allowed. Consequently the truncated event is a union of $O_h(1+\ln A)$ intervals on the period circle: take the union of open superlevels at the lower endpoint and remove the union of closed superlevels at the upper endpoint. One can select a closed interval of length
$$
 c_j=\frac{d_j}{C_h(1+\ln A)}
$$
inside it with $C_h$ sufficiently large. Choose $A$ large enough that the ignored length is at most $c_j/1000$, possible since $(1+\ln A) A^{-(1-2p)}\to0$. Both $A$ and $c_j$ can depend on $j$ but are fixed over the family of denominators at this stage.

Returning to $\xi$, this gives a full translated grid of $Q$ intervals of length $c_j l_Q$. Throughout them $M_Q>h-\epsilon_j$. In each interval the fraction where $M_Q>h+\epsilon_j$ is at most $1/1000$ by periodicity. No uniform bound on the number of components of the full window event was used.

## A decreasing upper tolerance

Use window $j$ just at generation $j$ of the construction. The upper cutoff on $M_d$ for convergent denominators $d$ in that generation's range will be $h+\epsilon_j$. Its final denominator is chosen **after** the finitely many children of the generation, so no uniformity in $c_j$ or $d_j$ is needed. Here $d$ is a denominator and $d_j$ is the positive window mass threshold of (5).

Write $F_d(t)=\{\xi:M_d(\xi)>t\}$. We use the following estimates from Section 2 of *Exact positive heights* for $h\le t\le 2h$:
$$
 |F_d(t)|\ll_h d^{1-1/p},\qquad
 \sum_{d<Q}\#\{\text{component arcs of }F_d(t_d)\}
       \ll_h Q^{2p/(1-p)}\ln(2Q).
 \tag{6}
$$
The sum runs over sufficiently late convergent denominators, with $Q$ a convergent denominator and any $t_d\in[h,2h]$. Indeed all nonempty events must have bounded $u_d$ by the lower threshold $h$, and the component bound per block at every such threshold is uniform by the rectangle formula. The sets are open on this tail since both wrap values are uniformly below $h$ there.

In any specified open arc take a small closed root interval of positive length. Ignore an initial segment $d\le D_0$ so that the entire remaining union of $F_d(h)$ removes less than one percent of the root by (6). Inductively suppose the cutoffs $t_d$ are fixed up to $D_{j-1}$, and define a closed provisional set $G$ by avoiding the fixed exclusions for $D_0<d\le D_{j-1}$ and **all** $F_d(h)$ for $d>D_{j-1}$. We maintain that each current parent has at least $99$ percent of its length in $G$.

Consider the candidate grids from (5) with $Q>D_{j-1}$. Enlarge their intervals concentrically to length $g(c_j l_Q)$. Their limsup has full Lebesgue measure by the periodic grid bound of *Gauges* since $Q g(c_j l_Q)\asymp_j w_Q$. Discard original targets meeting any provisional exclusion at $d<Q$. Almost every point of $G$ remains covered infinitely often by the retained enlargements. Indeed a point of $G$ in a discarded enlargement is within $O_j(1/Q)$ of an earlier forbidden endpoint since $g(c_j l_Q)\ll_j1/Q$. These neighborhoods have summable lengths by (6) and the geometric growth every two convergents.

For each retained original target at $Q$ the eventual same-denominator loss at $h+\epsilon_j$ is at most $1/1000$ in proportion. The entire subsequent tail, even with thresholds $h$, takes at most another $1/1000$ for sufficiently large $Q$. To see this let $a=1/p$ and $Q'$ be the next convergent denominator. Here $u_Q\to0$, so $Q'\gg Q^{a-1}$ by the convergent error bound. Thus
$$
 \sum_{d>Q}|F_d(h)|\ll_h (Q')^{2-a}=o(c_j l_Q)
$$
for fixed $j$, using $(a-1)(a-2)>a$. These estimates hold for all children chosen sufficiently late, independently of the other choices.

## Constructing the measure

We spell out the finite selection at each generation. Fix any $K_0>1$ and assign mass one to the root. For each current parent $P$ choose an integer $M\ge1$ satisfying
$$
 M\ge 12\max\{g(|P|), K_0\nu(P)\}/|P| ,
$$
where $\nu(P)$ is its assigned mass. In each of $M$ layers select finitely many retained children $J$ from generation $j$ with disjoint enlargements inside the parent interior and sum of enlarged lengths at least $|P|/6$. Require $g(|J|)\ge100M |J|$, $|J|<|P|/2$, and each successive layer's enlarged lengths below the shortest original length of the preceding layer. Enlargements must avoid the concentric closed triples of all children in earlier layers of this parent.

Indeed the triples from completed layers occupy at most $3|P|/100$, leaving an open region meeting $G$ in at least $0.96|P|$ of length. Almost all this intersection is covered by retained enlargements wholly in the region on any sufficiently late tail by the relative coverage just proved. Choose a finite family covering length at least $|P|/2$, then greedily keep a longest remaining interval and discard those meeting it. Triples of the kept enlargements cover the finite family, proving the required bound. The size conditions are possible since $g(r)/r\to\infty$ and both lengths tend to zero.

Set $D_j$ to the largest denominator used in this generation and fix $t_d=h+\epsilon_j$ for $D_{j-1}<d\le D_j$. Each chosen child avoided all earlier exclusions even at the stricter provisional cutoffs, and the same and later denominator estimates apply. Thus at least $99$ percent of each child belongs to the next provisional set, closing the induction. In particular this construction does not require a single fixed window to provide targets at arbitrarily small upper tolerance.

Give each child mass $\nu(P)g(|J|)/S_P$ with $S_P$ the sum of enlarged lengths over the parent, at least $M|P|/6$. Each child has mass at most $g(|J|)/K_0$. As in *Gauges* the nested limit carries a nonatomic probability satisfying
$$
 \nu(A)\ll g(|A|)/K_0
$$
for all sufficiently short intervals $A$. Indeed at the first branching met by $A$, children met have length at most $|A|$ by disjoint triples. Only the first layer met can contribute enlarged lengths above $|A|$, with boundedly many of these by disjointness and each at most $g(|A|)$. Smaller enlargements cost at most $3M|A|$ together. Dividing by $S_P$ and multiplying by $\nu(P)$ gives the bound by monotonicity of $g(r)/r$ when $|A|<|P|$, using its divergence if $P$ is the root. Otherwise the parent mass suffices. If there is no branching the mass is zero.

Every limit point avoids every fixed exclusion: later intervals avoid the earlier exclusions and the constructed intervals are closed and nested along a branch. Since $t_d\to h$, the limsup is at most $h$. The witnessing child at generation $j$ ensures $M_Q>h-\epsilon_j$ at a strictly increasing sequence of denominators. Thus the limsup equals $h$. Summing the mass estimate over fine covers yields a lower bound proportional to $K_0$ for the Hausdorff gauge measure in the given arc. This proves (3) since $K_0$ is arbitrary. $\square$

# Simultaneous suppression and conditional examples

For comparison suppose the series (3) of *Worst-case gauge law* converges at a cutoff $0<\epsilon<h_0$. Namely, with $P_Q=\sup_\xi M_Q(\xi)$ and $\alpha=1-2p$, suppose
$$
 \sum_{P_Q>h_0-\epsilon} Q g(l_Q\min(1,U^{-\alpha}))<\infty .
 \tag{6a}
$$
Then **one** first sequence gives $\mathcal H^g(E_\eta(h))=0$ for every $h$ in some open interval about $h_0$. Indeed Section 4 there constructs a placement whose cover of $h_0-e<M_Q<h_0+e$ costs a summable amount for some $0<e<\epsilon$, using the two final edges of an alternating placement when $U$ is large. A single null limsup of covers contains all these level sets, since any limsup strictly in the interval requires infinitely many visits to it. No union bound over uncountably many heights is taken. In contrast (3) rules out suppressing all heights even on one full range $[H,KH]$ under (2).

Here are examples of how the arithmetic conditions separate. They describe conditional implications for the fixed geometries, without assigning a continued fraction expansion to either optimizer. Put $a=1/p$. If $Q'$ is the next convergent denominator, then
$$
 \frac{Q^{a-1}}{Q'+Q}<u_Q^{1/p}<\frac{Q^{a-1}}{Q'} .
$$

* For $L=1$ condition (2) is exactly $\liminf_Q u_Q=0$. If $Q'\asymp Q^{\nu-1}$ for fixed $\nu>a$, then $U\asymp Q^{\nu-a}$, so (2) holds but the terms in (6a) are $O(Q^{-p\alpha(\nu-a)})$, summable even without restricting the peaks. For each chosen $h_0$ an open interval around it can therefore be suppressed, possibly with different first sequences for different choices of $h_0$. At the same time every sequence has the closed set in (3). This denominator growth can be realized for an abstract slope by taking partial quotients $\lfloor Q^{\nu-2}\rfloor$ after a finite prefix.
* For a gauge refinement take $L(x)=(\ln\ln x)^{-\theta}$ near infinity with $\theta>0$ in the preceding example. Since $\ln Q'=(\nu-1)\ln Q+O(1)$ and $\nu-1>1$, the logarithms of the denominators are bounded above and below by positive multiples of $(\nu-1)^n$ at index $n$, by iteration after a sufficiently large prefix. Thus $w_Q\asymp n^{-\theta}$. Condition (2) holds exactly for $\theta\le1$. For larger $\theta$ the total series converges and all positive heights have zero gauge measure. The open interval construction remains applicable throughout the divergent range.
* In the other direction, for $L=1$ and $Q'\asymp n Q^{a-1}$ at index $n$, we have $U\asymp n$ and $u_Q\to0$. Every fixed height cutoff is eventually exceeded by the peaks, as follows also from (1). The terms of the worst-case series are comparable to $n^{-p\alpha}$ and their sum diverges. Thus *Worst-case gauge law* gives infinite local measure at **every** positive height for every first sequence. The arithmetic example uses partial quotients $\lfloor n Q^{a-2}\rfloor$.

Under (2) the independent uniform first shifts of *Exact positive heights* yield infinite local measure at all positive heights on a single probability-one event: on the divergent subsequence $P_Q\to\infty$, so every peak cutoff series in that result diverges. This is separate from (3), which applies to each prescribed sequence but allows the closed set to depend on it. The second shifts in the exact level sets are exceptional choices. No measure conclusion decides the limsup at the original pair of zero shifts. At that pair the original recursion and the translated model have the same normalized limsup by *Dual sums*. For rational slope every positive height has zero measure under these gauges by the fixed denominator cover in *Exceptional fixed translations*. No equidistribution assumption on the admissible orbit enters any of the assertions.

# Checks and scope

Run with Python 3.10 or later and assertions enabled.

    python3 verify_worst_heights.py | diff - worst-heights-checks.txt
    python3 verify_height_spectrum.py | diff - height-spectrum-checks.txt

The second checker uses exact rational arithmetic for 27 scaling identities, nine geometric truncations, 80 finite cutoff steps and the packing constants. The infinite schedule, absolute continuity and measure transfer are established by the proofs. We do not optimize $c$ or $K$, or assert that the closed set contains an interval.

The outer scale is sampled logarithmically inside each block. The symbol $U$ here denotes a rational approximation parameter. The exponents $\tau,\beta$ above are separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
