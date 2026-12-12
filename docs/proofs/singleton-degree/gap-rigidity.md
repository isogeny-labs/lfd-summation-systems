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
