# Optimal rounding and the geometric total variation gap

Let $Q$ be the product law of *Tails*, $J=-\log_2 Q$, $\ell=\log_2 L$ and $w=(\ell-\mathcal H)/\sigma_J$. For a positive integer $L$ let $d_*$ be the minimum total variation distance to $Q$ over all empirical distributions of $L$ equally weighted observations, allowing repetitions. We work with $|w|\le W$ for fixed $W$.

# An exact one-dimensional optimization

Write $q_v=Q(v)$, $r_v=Lq_v-\lfloor Lq_v\rfloor$ and $R=\sum_v r_v=L-\sum_v\lfloor Lq_v\rfloor$. The number $R$ is a positive integer since $Q$ has infinite support. Then
$$
 d_*=\max_{0\le t\le1}
 \left(\frac1L\sum_v\min(r_v,t)-t\frac R L\right). \tag{1}
$$
To see this, maximize the overlap with $Q$. Measured in units of $1/L$, each atom admits $\lfloor Lq_v\rfloor$ increments of gain one, then one of gain $r_v$, then only zeros. After taking the full gains, take the $R$ largest fractions, breaking ties arbitrarily. The fractions are summable so these largest entries exist. If their sum is $S_R$, then $Ld_*=R-S_R$. For every $t$, $S_R\le Rt+\sum_v(r_v-t)_+$ with equality at the $R$th largest fraction. This proves (1) including ties.

## Locating a maximizer

By the unit interval estimate of *Entropy*, (2), there is a constant $C_0$ such that for every $z$
$$
 2^{-z}\#\{v:J(v)\le z\}
 =\mathbb E_Q[2^{J-z}1_{\{J\le z\}}]\le C_0/\sqrt k . \tag{2}
$$
Indeed sum the interval probabilities for $j\le z-J<j+1$ with weights $2^{-j}$ over $j\ge0$. At $z=\ell$ this gives
$$
 0\le R/L-Q(J>\ell)\le C_0/\sqrt k .
$$
The reference tail is bounded below by a constant $c_W>0$ for large $k$ by *Window*, (7). At $t=C/\sqrt k$ the number of fractions at least $t$ is bounded by the number of atoms with $Lq_v\ge t$. By (2) this is at most $LC_0/C$. Choose $C>C_0/c_W$. The $R$th fraction is then below $C/\sqrt k$.

For $0<t\le C/\sqrt k$, replacing $\min(r_v,t)$ by $\min(Lq_v,t)$ changes the objective by at most $t C_0/\sqrt k$, since only atoms with $J\le\ell$ can contribute to the change. Replacing $R/L$ by $Q(J>\ell)$ has the same error bound after multiplication by $t$. Thus with $z=\ell-\log_2 t$,
$$
 d_*=\sup_{0<t\le C/\sqrt k}
 \left[Q(J>z)+\mathbb E_Q(2^{J-z}1_{\{J\le z\}})-tQ(J>\ell)\right]
 +O_W(k^{-1}). \tag{3}
$$
The contribution of atoms at $z$ is in the middle term. The omitted value $t=0$ is attained as a limit by dominated convergence.
