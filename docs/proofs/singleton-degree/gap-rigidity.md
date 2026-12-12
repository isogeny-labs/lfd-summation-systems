# The cost of overlap above a suppressed interval

Use the notation of *Exact supremum of suppressed interval widths*. Let one prescribed first sequence suppress the entire interval $(h,H)$, where $0<h<H$. For now assume only that there is a phase $t$ such that for each $\epsilon>0$ the convergent denominators with
$$
 \|t_Q-t\|_{\mathbb R/\mathbb Z}<\epsilon,\qquad U>1/\epsilon
$$
have divergent total weight $w_Q=L(Q^{1/p})$. Say a bound holds locally at $t$ up to finite weight if for some such $\epsilon$ the exceptional denominators in this family have finite total weight. Limits in this sense require this property for each positive error tolerance. All phases of $\mathcal K$ in the preceding paper meet the divergence assumption there, by its first lemma.

In one scaled period of length $1/(Q l_Q)$ let $\nu_Q$ denote the distribution of the maximum $M_Q$ under Lebesgue length, and $\rho_Q$ the sum of the individual distributions of the translated profiles. Use only positive heights. For large $Q$ let $I_Q$ be a largest individual strict superlevel interval at $h$ and $B_Q$ the union of all strict superlevel intervals at $H$. Use the empty set if needed and interpret intervals on the period circle. Set
$$
 a_Q=|I_Q|,\qquad s_Q=\rho_Q((H,\infty)),\qquad
 c_Q=s_Q-|B_Q| .
$$

**Finite comparison.** On $(H,\infty)$ the measure $\rho_Q-\nu_Q$ is nonnegative and has total mass $c_Q$. Moreover
$$
 |I_Q\setminus B_Q|\le \nu_Q((h,H]),\qquad
 c_Q+|B_Q\setminus I_Q|=s_Q-a_Q+|I_Q\setminus B_Q|.
 \tag{1}
$$
Indeed at each point with maximum above $H$ remove a single maximizing value from the list of individual values above $H$. The remaining counting measure is nonnegative and integrating it gives the difference. On $I_Q\setminus B_Q$ the maximum is in $(h,H]$, and splitting $I_Q$ and $B_Q$ at their intersection gives the identity.

**Localization lemma.** In the indicated sense $\nu_Q((h,H])\to0$ locally at $t$ up to finite weight.

**Proof.** Otherwise for some fixed positive tolerance the violating denominators have divergent weight in every such family. Choose successive finite groups of them of weight at least one with $U\to\infty$ and $t_Q\to t$. By *Simultaneous height spectrum* their weighted averages of $\nu_Q$ admit a vaguely convergent subsequence. The limit is locally absolutely continuous and every height in its support has infinite local gauge measure for this first sequence. Thus it gives zero mass to $(h,H)$ by suppression and zero mass to the two endpoints by absolute continuity. The compact-set inequality applied to $[h,H]$ contradicts the tolerance on every denominator chosen. $\square$

With $T_j=T_h e^{(j+t)\ell}$ put
$$
 a=\max_{j\in\mathbb Z} T_j^{-1}W_0(\ln(m_0 T_j^p/h)),\qquad
 s_H=\sum_{j\in\mathbb Z} T_j^{-1}W_0(\ln(m_0 T_j^p/H)).
$$
Along every ordinary sequence $Q\to\infty$, $U\to\infty$, $t_Q\to t$, we have $a_Q\to a$ and $s_Q\to s_H$ by the central-section convergence and uniform geometric tail estimate of *Sharp order of suppressed interval widths*. Reindex by a lift tending to $t$ at a phase wrap. This also gives convergence locally up to finite weight, since any fixed initial segment has finite weight. Consequently $s_H\ge a$ and for every $\delta>0$, locally at $t$ up to finite weight,
$$
 c_Q+|B_Q\setminus I_Q|\le s_H-a+\delta,\qquad
 |I_Q\setminus B_Q|<\delta .
 \tag{2}
$$
In particular at equality both the entire excess measure on $(H,\infty)$ and the symmetric difference of the two spatial sets tend to zero in this sense.

# The upper distribution and the spatial partition

For clarity, we work with $b=2,4$, $s>0$, irrational $\sigma$, $0<p=\tau-\beta\le\tau\le1/54$, $\ell=(\ln b)/(3-2\tau)$ and gauges $g(r)=r^pL(1/r)$ as in *Simultaneous height spectrum*. For $m/Q$ a convergent, $l_Q=Q^{-1/p}$, $U=l_Q/|\sigma-m/Q|$ and $T=R l_Q$ with $R=(\lambda_0 b^N)^{1/(3-2\tau)}$. The mesh phase is $t_Q=\ln(T/T_h)/\ell$ modulo one, $T_h=(h/m_0)^{1/p}$ and $m_0=\max J(0,\cdot)$. In the scaled coordinate, each selected in-band profile has the form $T^p J(z,T y)$ around its translated center, with $|z|=DT/U$. Here $W_0(u)$ is the length on which $J(0,\cdot)>m_0 e^{-u}$.

Define the central sum of distributions on positive heights by
$$
 \rho_t(E)=\sum_{j\in\mathbb Z}
     T_j^{-1}|\{x:T_j^p J(0,x)\in E\}|.
$$
Write $\Delta=s_H-a\ge0$. For a finite signed measure write $\|\cdot\|_{\rm TV}$ for its full variation mass, without a factor of one half. When the domain is shown as a subscript, restrict the measure to that domain first.

**Upper law.** For every $\delta>0$, locally at $t$ up to finite weight,
$$
 \|\nu_Q-\rho_t\|_{{\rm TV},(H,\infty)}
       + |B_Q\setminus I_Q|\le\Delta+\delta .
 \tag{3}
$$
In particular at $\Delta=0$ the entire upper distribution tends in total variation to $\rho_t$ restricted to $(H,\infty)$. Its tail at $v\ge H$ is
$$
 \rho_t((v,\infty))=\sum_j T_j^{-1}W_0(\ln(m_0 T_j^p/v)).
$$

**Proof.** For each fixed $w>0$ we have
$$
 \|\rho_Q-\rho_t\|_{{\rm TV},(w,\infty)}\to0
 \tag{4}
$$
along every $Q\to\infty$, $U\to\infty$, $t_Q\to t$. Indeed sufficiently negative indices cannot reach $w$ by boundedness of $J$. At large positive indices the masses are $O_w(T^{-\alpha})$ uniformly, where $\alpha=1-2p>0$, by decay. This is a summable geometric bound, and the same bounds hold for the central sum. For each remaining fixed index, the scale tends to $T_j$, selection holds eventually by the determinant argument in *Worst-case gauge law*, and the section tends to zero. The superlevel above $w$ fits in one cell after recentering. At a height $v>w$ below the profile maximum its density is
$$
 T^{-(1+p)}\sum_{x:\,J(z,x)=v/T^p} |J_x(z,x)|^{-1}.
$$
This follows by change of variable on the two monotone branches. On the positive support the derivative is continuous and nonzero except at the unique peak by the rectangle calculation in *Worst-case gauge law*. The inverse points and derivatives therefore converge at each $v$ strictly below the central limiting peak, and above that peak the densities eventually vanish. The peak contributes no atom. Thus the densities converge almost everywhere. Their integrals converge by continuity of the superlevel length, even when the limiting peak equals $w$. Integrating their minima with the limiting density by dominated convergence gives convergence in $L^1$. This proves (4) after summing the tails. Now (3) follows from (1), (2) and the triangle inequality. $\square$

## Equality forces an interval partition

Assume $\Delta=0$. Consider any sequence with $Q,U\to\infty$, $t_Q\to t$ and $\nu_Q((h,H])\to0$. Such sequences can be taken with divergent weight by the localization lemma, selecting successive groups of weight at least one with tolerance tending to zero and phase neighborhoods shrinking to $t$. Translate each scaled period so that the left endpoint of $I_Q$ is zero. Then $I_Q=(0,a_Q)$ in a centered lift for all large $Q$, with $a_Q\to a>0$.

Along a subsequence, for every $j$ with $m_0 T_j^p>h$ the profile centers in this lift converge to finite limits. In fact each such individual $h$-interval has a positive limiting length, and its portion outside $I_Q$ is bounded in length by
$$
 |B_Q\setminus I_Q|+\nu_Q((h,H])\longrightarrow0
$$
by (1). It must intersect $I_Q$ eventually. For a fixed index, the superlevel endpoints relative to the center remain bounded by decay, so the center has a bounded representative. Use diagonal extraction. All limiting $h$-intervals lie in $[0,a]$ by the same estimate. At least one equals $(0,a)$ since the maximizing scale remains in a fixed compact positive range and one may pass to a fixed maximizing index.

The limiting strict $H$-intervals have disjoint interiors. For any two fixed indices their overlap before passage to the limit is bounded by $c_Q\to0$ since the multiplicity above $H$ counts at least one excess copy wherever both occur. Positive limiting lengths have convergent endpoints. Their sum is $s_H=a$, and they all lie in $[0,a]$. They thus partition this interval up to a null set. The assertion concerns subsequential limiting positions and does not impose a unique ordering. Profiles with limiting peak at most $h$ may escape the lift.
