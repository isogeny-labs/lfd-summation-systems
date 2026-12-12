# Optimal subsampling from pooled geometric spaces

Use the setting of *Rounding*. At one step of the tower draw $B$ independent completions of the same seed, each conditioned on the same selection event $\mathcal S$ of probability at least a fixed $c>0$. A pool contains every pair of a list index and a start in its cell, giving $BL$ observations. The optimization allows choosing $L$ distinct indices from the pool, with repetitions of outcome values permitted. The set of choices can depend on the observed counts.

## Sampling model

Use the sparse tower of *Geometric* over $F=\mathbb F_{2^n}$, $n=2m$, with $\sigma(c)=c^{2^f}$ for fixed $f\mid n$. Use the curve $Y^2+cY=c^3+A_2c^2+b_0$ over $\mathbb F_{2^f}$ with $b_0\ne0$. The input and target trace lists $H,T$ have lengths $a+1,d+1$, first coefficients one and binary independent coefficients within each list. Assume
$$
 k\sim n/a,\qquad a\to\infty,\qquad a\le n^{0.03},\qquad d=o(a).
$$
A setting specifies $k$ shifts $I$ modulo $n/f$, all distinct, and an attainable pattern $\mathbf z$ for $(T(\sigma^ic))_{i\in I}$. The $L$ starts are the nonzero rational target coordinates with this pattern. For a completion $U$ of binary dimension $m$ and a start $c$, at each $c'=\sigma^ic$ count the unordered pairs of distinct $x,y\in U$ satisfying
$$
 x^2y^2+c'xy+(c')^2(x+y)^2+b_0=0
$$
by their unordered marks $[H(x),H(y)]$. An observation is the entire vector across shifts. The lists share the same set of starts. An index $(i,c)$ can be used at most once, but $(i,c)$ and $(j,c)$ are distinct when $i\ne j$.

In the reference law $Q$ the entries are independent Poisson counts. With $s=2^{a+1}$ the positive means are $2/s^2$ on unequal marks and $1/s^2$ on equal marks, subject to the first bits summing to $\tau=(z_i)_0+\operatorname{Tr} A_2$. Other entries vanish. Put
$$
 \begin{aligned}
 J&=-\log_2 Q,\qquad \mathcal H=\mathbb E_Q J,\qquad
 \sigma_J^2=\operatorname{Var}_Q J,\qquad w=(\ell-\mathcal H)/\sigma_J,\\
 \ell&=\log_2 L,\quad z=\log_2(BL),\quad z_0=\ell+\tfrac12\log_2 k,\quad
 b=2a+1,\quad \eta(t)=\mathbb E_Q 2^{-\operatorname{dist}(J-t,b\mathbb Z)/2}.
 \end{aligned}
$$
The information is evaluated on the support of $Q$. Trace compatibility ensures every geometric observation lies there. Let $d_B$ be the smallest total variation distance from $Q$ of a uniform sample on $L$ distinct pool indices. Write $d_*$ for the unrestricted optimum with $L$ observations in *Rounding*. In particular $d_*\le d_B$ even though the pool contains more observations when $B>1$.

## Result

**Theorem.** Prescribe a nonempty family of $D$ settings and a common positive integer $B$ before sampling the spaces. Suppose uniformly that $k\sim n/a$, $|w|\le W$ for a fixed $W$, and $B\le C_1\sqrt k$ for a fixed $C_1$. If
$$
 \sum_{\rm settings}\eta(z)=o(1),
$$
then with probability $1-o(1)$ over the independent conditional draws,
$$
 d_B=Q(J>z)+o(k^{-1/2})
$$
simultaneously for the family. Each setting may choose its own $L$ indices from the common tuple of spaces. The scaled errors converge to zero in mean as well. The selection event $\mathcal S$ may enforce the earlier degree conclusions, nesting and preservation of the prescribed orbit in every space.

For $a=o(\log k)$ and a single setting the weight condition holds automatically. In this regime, with $\varphi$ the standard normal density,
$$
 d_B-d_*=\frac{\varphi(w)}{\sigma_J}
 \log_2\left(\frac{\sqrt k}{B}\right)+o(k^{-1/2}).
$$
This also holds simultaneously under the stated family condition. For $1\le B\le\lceil\sqrt k\rceil$ recovery to $o(k^{-1/2})$ in probability is equivalent to $\log_2(\sqrt k/B)=o(a)$. In particular $B=\lceil\sqrt k\rceil$ suffices. The result concerns prescribed pool sizes and typical tuples. It imposes no lower bound on the performance of every possible exceptional tuple.

# Conditioning and averaging

Write $P_U$ for one empirical law with all starts and $P'_U$ for the good-start subprobability with denominator $L$ from *Entropy*. Set $q_v=Q(v)$, $p_v=P'_U(v)$ and $C=\{v:q_v>0,\ \lceil0.45k\rceil\le |v|\le k\}$. Write $\mathbb E_{\mathcal S}$ for expectation under the conditional law of a completion. Uniformly over such selection events,
$$
 \|\mathbb E_{\mathcal S}P_U-Q\|_1+
 \|\mathbb E_{\mathcal S}P'_U-Q\|_1\le e^{-\Omega(k)}. \tag{1}
$$

Indeed, for every deterministic function $f$ supported on $C$ with $|f|\le1$, *Entropy*, (6), and Cauchy–Schwarz give
$$
 \left|\mathbb E_{\mathcal S}\left[\int f\,d(P_U-Q)\right]\right|
 \le c^{-1/2}\left(\mathbb E_U\left|\int f\,d(P_U-Q)\right|^2\right)^{1/2}
 \le c^{-1/2}2^{-n/4+o(n)}.
$$
Take $f$ to be the sign of the conditional mean difference on $C$. It is fixed once $\mathcal S$ is specified and does not depend on the sampled completion. Outside $C$ the reference mass and the unconditional expected empirical mass are exponentially small in $k$, and conditioning increases the latter by at most $1/c$. The same factor applies to the expected deleted mass, proving (1).

Let $\bar p_v$ average $p_v$ over the $B$ independent conditional draws and put $\mu_v=\mathbb E_{\mathcal S}p_v$. For each deterministic $A\subseteq C$,
$$
 BL\,\mathbb E_{\mathcal S}^{\otimes B}\sum_{v\in A}(\bar p_v-\mu_v)^2
 \le c^{-1}\left(Q(A)+e^{-\Omega(k)}\right). \tag{2}
$$
Independence makes the left side $L$ times the sum of single-draw conditional variances. Each is at most the conditional second moment about $q_v$. Dropping the selection indicator in this nonnegative bound costs at most $1/c$, and *Entropy*, (1), gives (2). Keeping the conditional mean in the centered average permits the bias in (1) to be paid once in total absolute error, without a factor $BL$.

# A finite selection bound

For a finite pool write $M_v$ for the number of available indices with outcome $v$, so $\sum_v M_v=BL$. Let $A$ be a finite subset of the reference support for which
$$
 \sum_{v\in A}\lceil Lq_v\rceil\le L . \tag{3}
$$
Then
$$
 Q(A^c)-\sum_{v\notin A}q_v1_{\{M_v>0\}}
 \le d_B\le Q(A^c)+\sum_{v\in A}\left(q_v-\frac{M_v}{BL}\right)_+ . \tag{4}
$$
The lower bound counts missing reference mass. For the upper bound choose $\min(M_v,\lceil Lq_v\rceil)$ distinct indices at each $v\in A$. Condition (3) leaves enough slots, and $BL\ge L$ permits filling the rest arbitrarily with unused indices. Total variation equals the sum of the positive deficits. At a fully supplied atom there is no deficit, and at an undersupplied atom the deficit is $(q_v-M_v/L)_+\le(q_v-M_v/(BL))_+$. The deficit elsewhere is at most $Q(A^c)$. This gives (4) with an explicit feasible selection.

There is also an exact rule for a given pool. For each $v$ form the list of gains
$$
 \min(j,Lq_v)-\min(j-1,Lq_v),\qquad 1\le j\le M_v .
$$
Take the largest $L$ gains over all lists, resolving ties within a list in favor of earlier positions. This maximizes overlap because each list is nonincreasing, so the chosen entries form a prefix at each atom. The optimum distance is one minus the sum of the chosen gains divided by $L$. Neither argument requires independence among starts on one space.

# Controlling the two sides of the cutoff

Put $A=\{v:q_v\ge1/(BL)\}=\{J\le z\}$ on the reference support. We call its atoms heavy and the remaining positive atoms rare. From *Tails*, (8), we have
$$
 W_z:=\mathbb E_Q 2^{-|J-z|/2}
 \le C_2\eta(z)/\sqrt k+e^{-\Omega(k)} . \tag{5}
$$
The bound follows there by conditioning on the shifts with positive information remainder. The conditional lattice has spacing $b$ and maximum atom $O(1/\sqrt k)$ except with exponentially small probability. We use (5) at the pool threshold $z$, even if the weight at $\ell$ does not vanish.

## The total budget

The cost of rounding every heavy requirement up is bounded by
$$
 \begin{aligned}
 \frac1L\sum_A\lceil Lq_v\rceil
 &\le Q(A)+\frac{|A|}L\\
 &=Q(A)+B\mathbb E_Q[2^{J-z}1_{\{J\le z\}}]
 \le Q(A)+B W_z .
 \end{aligned}
$$
Since $B\le C_1\sqrt k$ and $\max\eta(z)\to0$, the extra term is $o(1)$ uniformly. On the other hand $Q(A^c)$ is bounded below by a positive constant depending on $W$ for all sufficiently large steps. Indeed $(z-\mathcal H)/\sigma_J=w+o(1)$ since $\sigma_J\sim b\sqrt{k/2}$ and $\log_2 B=O(\log k)$. Apply the uniform normal approximation of *Window*, (7). Hence (3) holds simultaneously before consulting the pool.

## Missing rare outcomes

Hereafter $\mathbb E$ and $\Pr$ on pool quantities refer to the independent conditional draws. By the first moment bound on occupancy and (1),
$$
 \begin{aligned}
 \mathbb E\sum_{v\notin A}q_v1_{\{M_v>0\}}
 &\le BL\sum_{v\notin A}q_v\mathbb E_{\mathcal S}P_U(v)\\
 &\le BL\sum_{v\notin A}q_v^2+e^{-\Omega(k)}
 \le W_z+e^{-\Omega(k)}.
 \end{aligned} \tag{6}
$$
Indeed $BLq_v<1$ on rare atoms, so the coefficient of the absolute bias is bounded by one. Also $BLq_v=2^{z-J(v)}$ there, which is at most $2^{-|J(v)-z|/2}$.

## Availability of heavy outcomes

The pooled proportions $M_v/(BL)$ dominate $\bar p_v$ coordinate by coordinate, since $\bar p_v$ counts only good starts. The heavy deficit in (4) outside $C$ is at most $Q(C^c)=e^{-\Omega(k)}$. For integers $j\ge0$ put
$$
 A_j=\{v\in C:2^j\le BLq_v<2^{j+1}\},\qquad u_j=Q(A_j).
$$
Then $|A_j|\le BL2^{-j}u_j$. Cauchy–Schwarz and (2) with a uniform $\delta=e^{-\Omega(k)}$ give
$$
 \mathbb E\sum_{A_j}|\bar p_v-\mu_v|
 \le c^{-1/2}2^{-j/2}\sqrt{u_j(u_j+\delta)}
 \le c^{-1/2}2^{-j/2}(u_j+\delta).
$$
Summing uses $\sum_j2^{-j/2}u_j\le\sqrt2 W_z$. The remaining bias $\sum_{A\cap C}|\mu_v-q_v|$ is covered by (1). We obtain
$$
 \mathbb E\sum_A(q_v-M_v/(BL))_+\le O_c(W_z)+e^{-\Omega(k)} .
$$
Together with (4)–(6) this proves
$$
 \mathbb E|d_B-Q(J>z)|\le O_c(\eta(z)/\sqrt k)+e^{-\Omega(k)} . \tag{7}
$$
The particular selection implementing the upper bound of (4) satisfies the same estimate since the lower bound applies to every selection.
