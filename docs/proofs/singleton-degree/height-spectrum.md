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
