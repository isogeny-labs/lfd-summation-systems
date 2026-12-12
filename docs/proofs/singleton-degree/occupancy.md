# Occupancy and rounding in pooled geometric samples

Use the sampling model of *Pooling*, with $B\to\infty$ and $\log_2 B=o(k)$. Write $q_v=Q(v)$, $n_v=\lfloor Lq_v\rfloor$, $r_v=Lq_v-n_v$ and $R=\sum_v r_v$. Let $M_v$ count the available indices of outcome $v$ among all $BL$ observations. The optimum $d_B$ allows $L$ distinct indices from this pool.

# Exact optimization with limited availability

Define $F_v=\min(n_v,M_v)$ and $I_v=1_{\{M_v>n_v\}}$. Then
$$
 d_B=\max_{0\le t\le1}
 \left[(1-t)\left(1-\frac1L\sum_v F_v\right)
 -\frac1L\sum_v I_v(r_v-t)_+\right]. \tag{1}
$$
Indeed at each atom the available gains in units of $1/L$ consist of $F_v$ full gains, one gain $r_v$ if $I_v=1$, and possibly further zeros. Take all full gains and then the largest $L-\sum_v F_v$ remaining gains, using zeros as needed. There are enough entries since $BL\ge L$. For any finite list of numbers in $[0,1]$ the largest $m$ have sum $\min_{0\le t\le1}(mt+\sum_i(x_i-t)_+)$. The right side bounds the sum from above and equality holds at the $m$th largest entry, or at one for $m=0$. Subtracting the resulting overlap from one gives (1), also when the final gain is tied.

## Heavy atoms can be treated as fully available

Write $\bar p_v$ for the pool average of the good-start subprobabilities, with conditional mean $\mu_v$ as in *Pooling*. On $H=\{v:Lq_v\ge1\}$ let
$$
 D_H=\sum_{v\in H}q_v1_{\{M_v\le n_v\}} .
$$
For a heavy atom outside this event the exact full and fractional gains are available. On the event the sum of their possible losses in (1) is at most $q_v$. We claim
$$
 \mathbb E D_H=O(1/(B\sqrt k))+e^{-\Omega(k)}. \tag{2}
$$

Use the band $C$ of *Pooling*. The contribution from $C^c$ is at most $Q(C^c)=e^{-\Omega(k)}$. On the shortage event $\bar p_v\le M_v/(BL)\le q_v/B$. For $B\ge4$ this gives
$$
 q_v1_{\{M_v\le n_v\}}\le 4|\mu_v-q_v|+
 \frac{4}{q_v}(\bar p_v-\mu_v)^2 .
$$
Indeed if the first term is less than $q_v$, the distance to $\mu_v$ on the event is at least $q_v/2$. The summed bias is exponentially small by *Pooling*, (1). For $A_j=C\cap\{2^j\le Lq_v<2^{j+1}\}$, $j\ge0$, (2) of that paper gives
$$
 \mathbb E\sum_{A_j}\frac{(\bar p_v-\mu_v)^2}{q_v}
 \le \frac{2^{-j}}{cB}(Q(A_j)+e^{-\Omega(k)}),
$$
where $c$ is the fixed lower bound on the selection probability. Each strip has mass $O(1/\sqrt k)$ by the unit interval estimate of *Entropy*. Summing proves (2). Consequently in (1) we may replace $\sum F_v$ by $L-R$ and set $I_v=1$ for heavy atoms at a cost $o(1/\sqrt k)$ in expected uniform error.
