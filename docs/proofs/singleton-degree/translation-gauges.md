# Grouping the block covers by denominator

Use *Exceptional fixed translations of the sharp lower tail* with $b=2,4$, $\Lambda=\lambda_0 b^N$, $0<\tau\le1/54$, $R=\Lambda^{1/(3-2\tau)}$ and $s>0$. The first translation $\eta_N$ is any prescribed sequence independent of the second translation $\xi$, which is fixed across blocks. Write
$$
 A_N(\xi)=R^3\Pr_U(X_{\eta_N,\xi}(U)\le L_b+s/R),\qquad
 V=c_b s^3,\qquad 0\le\beta<\tau,\quad p=\tau-\beta .
$$
Here the phase model uses logarithmic sampling of the scale within each block. On the circle of $\xi$ define
$$
 E_+=\left\{\limsup_N (A_N-V)/R^\beta>0\right\},\qquad
 E_\infty=\left\{\limsup_N (A_N-V)/R^\beta=+\infty\right\}.
$$
Consider the Hausdorff gauge $g(r)=r^p L(1/r)$ for small $r>0$. Take $L$ positive and eventually nonincreasing, slowly varying in the sense that $L(cx)/L(x)\to1$ for every fixed $c>0$, with $g(r)/r$ eventually monotone. In particular changing any radius by a fixed factor changes its gauge by at most a constant factor. Here $L$ denotes the gauge factor, separate from the stationary action of the earlier papers.

For irrational $\sigma$ use its continued fraction convergents $m_n/q_n$ and set
$$
 u_n=q_n|\sigma-m_n/q_n|^p,\qquad
 S(C)=\sum_{n:\,u_n\le C} L(q_n^{1/p}).
$$

**Convergence lemma.** If $S(C)<\infty$ for every $C>0$, then $\mathcal H^g(E_+)=0$. If $S(C)<\infty$ for some $C>0$, then $\mathcal H^g(E_\infty)=0$.

**Proof.** For each fixed $h>0$, the event $A_N-V\ge h R^\beta$ requires, on sufficiently late blocks, an in-band direction $m/d$ with
$$
 d\le K R^p/h,\qquad |\sigma-m/d|\le K/R ,
$$
where $K$ is independent of $h$. Indeed the absolute remainder from *Dual sums* is eventually below $hR^\beta/2$ and the section integral is uniformly bounded. Thus $d|\sigma-m/d|^p\le K^{1+p}/h$. These denominators tend to infinity, and the approximations are eventually better than $1/(2d^2)$ since $1/p>2$. They are convergents by Legendre's theorem.

The covering lemma of *Exceptional fixed translations* gives $d$ arcs of radius at most $C_h R^{-1+2p}d^{-2}$. With $T=R/d^{1/p}$ this radius is
$$
 C_h d^{-1/p}T^{-(1-2p)},\qquad T\ge(h/K)^{1/p}.
$$
For a given $d$ the allowed $T$ form a subset of a geometric progression of common ratio $b^{1/(3-2\tau)}>1$. The sum of the gauges of the diameters on one block is at most
$$
 \ll_h T^{-p(1-2p)} L(d^{1/p}).
$$
Indeed $d$ cancels the power of $d^{-1/p}$ and the argument of $L$ is at least a fixed positive multiple of $d^{1/p}$, so monotonicity and slow variation apply. Geometric summation over the blocks costs only a constant depending on the fixed parameters. Consequently $S(K^{1+p}/h)<\infty$ gives a summable cover and zero Hausdorff gauge measure for the limsup of these events. For $E_+$ take the union over $h=1/j$. For $E_\infty$ take any one sufficiently large $h$ with $K^{1+p}/h\le C$. $\square$

# A countable form of interval mass transference

We give the argument for countably many systems because separate infinite-measure statements need not imply an intersection statement. Write $|I|$ for length. Enlarge a closed interval $I$ concentrically to $I^g$ of length $g(|I|)$. Near zero, $g$ is increasing, $g(r)\to0$ and $g(r)/r$ increases as $r$ decreases to zero, tending to infinity. Indeed $L(x)\gg_\epsilon x^{-\epsilon}$ for every $\epsilon>0$ by iterating $L(2x)/L(x)\ge2^{-\epsilon}$ for large $x$ and using monotonicity. Take $\epsilon<1-p$ and use the assumed monotonicity of the ratio.

**Transfer lemma.** For each member of a countable family take a sequence of closed intervals with lengths tending to zero. Suppose that for each sequence almost every point of the circle belongs to infinitely many enlarged intervals. Then in every open arc the intersection of the original limsup sets has infinite $\mathcal H^g$ measure.

**Proof.** Work inside a closed interval $P_0$ of positive length in the given arc, small enough for the stated gauge properties. Fix any $K_0>1$. We build a probability measure $\nu$ on a nested compact set with
$$
 \nu(I)\ll g(|I|)/K_0 \tag{1}
$$
for every sufficiently short interval, with an absolute implied constant. Assign one sequence to each generation in a schedule revisiting every sequence infinitely often. Use only indices at least the generation number. The root has mass one.

In a parent $P$ of length $l$ choose a finite number $M$ of layers, with
$$
 M\ge 12\max\{g(l),K_0\nu(P)\}/l,\qquad M\ge1 .
$$
Each layer consists of finitely many children $J$ from the assigned sequence. Choose them so that

* the enlarged intervals within a layer are disjoint and contained in the interior of $P$, with sum of lengths at least $l/12$,
* $g(|J|)\ge 100M|J|$ and $|J|<l/2$,
* in each later layer all enlarged lengths are smaller than the least original length in the preceding layer, and enlarged intervals avoid the closed concentric triples of all earlier children.

For existence, the triples of one completed layer have total length at most $3l/(100M)$. Thus the open region remaining after any number of layers below $M$ has length at least $0.97l$. A sufficiently late tail has all the size properties. Its enlarged intervals lying wholly in this open region cover almost all of it by the limsup hypothesis and shrinking lengths. Choose a finite subfamily covering length at least $l/2$. Greedily take a longest remaining interval and discard those meeting it, then repeat. The triples of the chosen intervals cover the subfamily, proving the required length bound. In particular the original triples are disjoint across all layers.

Writing $S_P=\sum_{J\subset P}g(|J|)$ over all children, put $\nu(J)=\nu(P)g(|J|)/S_P$. These consistent masses define a probability on the nested limit since diameters shrink. Every nonroot interval satisfies $\nu(J)\le g(|J|)/K_0$ by the choice of $M$ and $S_P\ge Ml/12$. The measure has no atoms, and the schedule places its support in every specified limsup.

For (1) let $I$ have length $r$ and take the first generation at which $I$ meets at least two construction intervals. If none exists then $\nu(I)=0$. The intervals met are children of a common parent $P$. If $r\ge l$ the nonroot parent estimate suffices, taking $r<|P_0|$. Otherwise disjoint triples imply that every child met has length at most $r$. In any layer the enlarged intervals with lengths at most $r$ whose originals meet $I$ have total length at most $3r$ by disjointness. Enlarged lengths exceeding $r$ can occur among children met only in the **first** layer met, since later enlarged lengths are below the shortest original length in that layer. Their centers lie within distance $r/2$ of $I$, so only a bounded number are possible by disjointness. Each costs at most $g(r)$. Therefore
$$
 \nu(I)\ll\frac{\nu(P)}{S_P}(g(r)+Mr)
 \ll \frac{g(r)}{K_0}+\frac{\nu(P)}l r .
$$
For nonroot $P$ the last term is at most $g(r)/K_0$ by the monotone ratio. For $P_0$ the same holds for all sufficiently small $r$ since $g(r)/r\to\infty$. This proves (1). Covering the support with sufficiently short intervals gives a lower bound proportional to $K_0$ for its Hausdorff gauge measure. Arbitrary sets in a fine cover can be enclosed in intervals at bounded gauge cost since $g(2r)\asymp g(r)$. Letting $K_0$ grow proves the lemma. $\square$

## Full measure for enlarged grids

Write $q_j$ for any increasing subsequence of convergent denominators, reindexed and ignoring initial repetitions. On each grid of $q_j$ equally spaced points use the same original interval length $l_j\asymp q_j^{-1/p}$, with arbitrary common translation. If
$$
 \sum_j L(q_j^{1/p})=\infty ,
$$
then the enlarged intervals have limsup of full Lebesgue measure.

Indeed let $B_j$ be the enlarged union, of measure $m_j=\min(1,q_j g(l_j))$. By monotonicity and slow variation $q_j g(l_j)\asymp L(q_j^{1/p})$, so $\sum_j m_j=\infty$. On any interval $I$, periodicity gives
$$
 \big||I\cap B_j|-m_j|I|\big|\le 2m_j/q_j
$$
by removing full periods and bounding the remainder by one period's mass and expected mass. Thus for $i<j$ the absolute covariance of the indicators is at most $2m_j q_i/q_j$, using the at most $q_i$ components of $B_i$. Convergent denominators at least double every two steps, so $\sum_{i<j}q_i\ll q_j$. On any finite consecutive range the count of visits has variance at most a constant times its mean. For any fixed starting index, the probability of no visit up to index $J$ tends to zero by Chebyshev's inequality as $J\to\infty$. Intersect over all starting indices. This proof uses no randomness of the translations.
