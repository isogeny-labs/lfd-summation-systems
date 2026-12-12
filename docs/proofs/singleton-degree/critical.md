# Critical pool sizes and the recovery criterion

At the critical scale $B\sim\beta\sqrt k$, the gap between a typical geometric pool and unrestricted empirical sampling depends on the information near the rounding threshold. We show that two real parameters determine all its subsequential limits. When these parameters stay bounded, the limiting optimization allocates slots among groups of equal gain with Poisson weights. Whether the best group alone supplies the budget decides recovery.

## Setting

Use the tower of *Occupancy* over $F=\mathbb F_{2^n}$, $n=2m$, with $\sigma(c)=c^{2^f}$ for fixed $f\mid n$. Fix the curve $Y^2+cY=c^3+A_2c^2+b_0$ over $\mathbb F_{2^f}$ with $b_0\ne0$. Prescribe binary trace lists $H,T$ of lengths $a+1,d+1$ with first coefficient one and independent coefficients within each list. Assume
$$
 k\sim n/a,\qquad a\to\infty,\qquad a\le n^{0.03},\qquad d=o(a).
$$
For $k$ distinct shifts $I$ modulo $n/f$ take an attainable pattern $\mathbf z$ of $(T(\sigma^ic))_{i\in I}$. There are $L$ nonzero rational target coordinates $c$ with this pattern. In a binary $m$-space $U$, count at each $c'=\sigma^ic$ the unordered pairs of distinct $x,y\in U$ satisfying
$$
 x^2y^2+c'xy+(c')^2(x+y)^2+b_0=0
$$
by their unordered marks $[H(x),H(y)]$. Each start $c$ gives one vector across the shifts.

Draw $B$ independent uniform completions of a common seed, each conditioned on the same event of probability bounded below by a fixed positive constant. The pool contains $BL$ indices, one per list and start. Let $d_B$ be the minimum total variation distance to the reference $Q$ among empirical laws obtained by choosing $L$ distinct indices after inspecting the pool. The unrestricted minimum $d_*$ allows arbitrary $L$ observations, with repetitions.

In $Q$ the counts are independent Poisson variables with means $2/s^2$ and $1/s^2$ at unequal and equal marks respectively, $s=2^{a+1}$, subject to the first bits summing to $\tau=(z_i)_0+\operatorname{Tr} A_2$. Other entries vanish. With $b=2a+1$, $c_0=(\log_2 e)/2$ and $J=-\log_2 Q$ on its support, write
$$
 J=kc_0+bN_{\rm tot}+T_k,\qquad T_k=\sum_{i=1}^k R_i .
$$
Here $N_{\rm tot}$ counts all occurrences and $R_i$ counts occurrences at equal marks plus the sum of log-factorials of the counts at shift $i$. Trace invariance makes the $R_i$ identically distributed, and they are independent under $Q$. However, $T_k$ and $N_{\rm tot}$ can be dependent.

Put $\mathcal H=\mathbb E_Q J$, $\sigma_J^2=\operatorname{Var}_Q J$, $\ell=\log_2 L$, $z_0=\ell+\tfrac12\log_2 k$. Throughout
$$
 B/\sqrt k\to\beta\in(0,\infty),\qquad
 w=(\ell-\mathcal H)/\sigma_J\to w_0\in\mathbb R.
$$
Let $\lambda_k=k\operatorname{Var}R_1$ and let $\theta_k\in[-b/2,b/2)$ represent $z_0-kc_0$ modulo $b$. Write $A=\sqrt2\,\varphi(w_0)$ and $p=1-\Phi(w_0)$ for the standard normal density $\varphi$ and distribution function $\Phi$ evaluated as indicated.

## The limiting allocation

For finite $\lambda\ge0$ and $\theta\in\mathbb R$ set
$$
 h_j=2^{\theta-j},\qquad \pi_j=\Pr(\operatorname{Pois}(\lambda)=j),\qquad
 C_j=\frac{A\pi_j}{h_j},\qquad
 C_j^{(\beta)}=C_j(1-e^{-\beta h_j}),\quad j\ge0 .
$$
For either capacity vector $D$ let
$$
 V(D)=\max\left\{\sum_{j\ge0} h_j y_j:
        0\le y_j\le D_j,\ \sum_{j\ge0}y_j\le p\right\},
 \qquad \Gamma(\lambda,\theta)=V(C)-V(C^{(\beta)}).
$$

**Theorem.** With $X_k=\sqrt k(d_B-d_*)$, we have
$$
 \mathbb E|X_k-\Gamma(\lambda_k,\theta_k)|\longrightarrow0 . \tag{1}
$$
Every finite cluster point $(\lambda,\theta)$ of the parameter pair gives the limit $\Gamma(\lambda,\theta)$ along that subsequence in mean absolute error. Along any subsequence with $\lambda_k+|\theta_k|\to\infty$ the limit is zero. These describe all subsequential limits.

Recovery, meaning $X_k\to0$ in mean absolute error or equivalently here in probability, holds exactly when at **every finite cluster point**
$$
 A e^{-\lambda}\frac{1-e^{-\beta 2^\theta}}{2^\theta}\ \ge\ p . \tag{2}
$$
The inequality includes equality. If there are no finite cluster points, recovery is automatic. This classifies sequences under the stated sampling model without asserting that every parameter pair occurs on a given tower.

# The remainder in the bounded regime

If $\lambda_k\to\lambda<\infty$, then the law of $T_k$ converges in total variation to $\operatorname{Pois}(\lambda)$, treating both laws as measures on the real line. In particular even nonintegral values of the log-factorials outside the leading two counts cause no residual mass in this limit.

Indeed write $v=\operatorname{Var}R_1$. By the raw moment calculation in *Periodic*, Section 5,
$$
 \mathbb E R_1\sim v,\qquad
 v\sim\begin{cases}
 1/s&(\tau=0),\\
 1/(2s^2)&(\tau=1).
 \end{cases}
$$
For clarity, a single unequal mark of mean $x$ contributes first and second raw moments $x^2/2+O(x^3)$ apiece, and an equal mark contributes $x+O(x^2)$ apiece. Summing the means and the individual variances, which have the same respective leading terms, proves the estimates.

The support of $R_1$ lies in $\{0,1\}\cup[2,\infty)$. For an unequal mark the first positive contribution is $\log_2(2!)=1$ and the next is $\log_2(3!)>2$. For an equal mark one occurrence contributes one and two occurrences contribute three. Therefore
$$
 0\le\mathbb E[R_1 1_{\{R_1\ge2\}}]\le
 \mathbb E[R_1(R_1-1)]=v+(\mathbb E R_1)^2-\mathbb E R_1=o(v).
$$
It follows that $\Pr(R_1=1)\sim v$ and $k\Pr(R_1\ge2)=o(1)$. Except with probability $o(1)$, $T_k$ equals the number of shifts with $R_i=1$. That count is binomial with $k$ trials and parameter $p_k\sim v$. The Poisson approximation error is $O(kp_k^2)=o(1)$ in total variation by Le Cam's inequality. Since $kp_k\to\lambda$, coupling Poisson variables by adding an independent increment proves the claim, also when $\lambda=0$.

# The reference mass near the cutoff

For an outcome $v$ with $q_v=Q(v)>0$ put $H_v=\sqrt k Lq_v$. On the open positive half-line define the measures
$$
 \nu_k=\sqrt k\sum_v q_v\delta_{H_v},\qquad
 \nu_{\lambda,\theta}=A\sum_{j\ge0}\pi_j\delta_{h_j}.
$$
The first has total mass $\sqrt k$, but every interval $[x,2x]$ with $x>0$ has mass bounded by a common constant, by the unit interval estimate of *Entropy*, (2). We show convergence against continuous compactly supported test functions. If $(\lambda_k,\theta_k)\to(\lambda,\theta)$ is finite then
$$
 \nu_k\longrightarrow \nu_{\lambda,\theta}. \tag{3}
$$
If $\lambda_k+|\theta_k|\to\infty$ then $\nu_k\to0$ in the same sense.

For the latter case use *Tails*, (3) and (8), at the real threshold $z_0$. The distance of $z_0-kc_0$ to $b\mathbb Z$ is $|\theta_k|$. Thus $\sqrt k\,\mathbb E_Q 2^{-|J-z_0|/2}\to0$. Each compact interval in $(0,\infty)$ corresponds via $\log_2 H_v=z_0-J(v)$ to a bounded interval about the cutoff, which proves the assertion.

## A conditional calculation for bounded parameters

Let $f$ be continuous with compact support in $(0,\infty)$ and write $g(x)=f(2^x)$. Its support lies in a fixed bounded interval. As in *Tails*, Section 2, reveal the shifts with $R_i>0$ and all counts at those shifts. Write $\mathcal A$ for this information. The unrevealed counts are independent Bernoulli variables at unequal marks and zero elsewhere. The conditional information is therefore supported on the lattice $kc_0+T_k+b\mathbb Z$, with $T_k$ known under $\mathcal A$.

There is one lattice point in $[z_0-b/2,z_0+b/2)$, whose conditional probability we denote by $\rho_{\mathcal A}$, allowing zero outside the support. Let $u_{\mathcal A}$ be $z_0$ minus this point, so it represents $\theta_k-T_k$ in $(-b/2,b/2]$. The conditional local estimate *Tails*, (5), applied at $z_0-b/2$, yields
$$
 \mathbb E_Q|\sqrt k\,\rho_{\mathcal A}-A|\to0 .
$$
Indeed $(z_0-b/2-\mathcal H)/\sigma_J\to w_0$, and $\sqrt k\, b/\sigma_J\to\sqrt2$. For large $k$ no other point of the conditional lattice can contribute to $g(z_0-J)$. Hence
$$
 \int f\,d\nu_k
 =\mathbb E_Q[\sqrt k\,\rho_{\mathcal A}\,g(u_{\mathcal A})]
 =A\mathbb E_Q g(u_{\mathcal A})+o(1).
$$
Only now do we replace $T_k$ by a Poisson variable of mean $\lambda$, using Section 2 on the bounded function of the residue. This order avoids multiplying the Poisson approximation error by $\sqrt k$. For every fixed integer $j\ge0$, the representative of $\theta_k-j$ eventually equals $\theta_k-j$, which tends to $\theta-j$. Dominated convergence over $j$ proves (3). The two choices of half-open interval at a centered residue boundary cannot affect this limit since both boundary representatives leave the support of $g$.

In particular the integrals converge on compact intervals with limit-null boundaries, also for continuous bounded integrands there. This follows by sandwiching the interval indicator between continuous cutoffs. The same argument works for moving endpoints converging to such boundaries. At an atom of the limit measure, cutting exactly at the limiting location can lose information. We choose truncations away from these atoms and use continuous positive parts at optimization thresholds.
