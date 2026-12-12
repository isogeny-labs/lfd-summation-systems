# Critical pool sizes and the recovery criterion

Use the setting of *Occupancy*, now with $B/\sqrt k\to\beta\in(0,\infty)$ and $w\to w_0$ finite. Write $b=2a+1$, $c_0=(\log_2 e)/2$, $s=2^{a+1}$ and $z_0=\log_2 L+\tfrac12\log_2 k$. Under the product law $Q$ write the information as
$$
 J=kc_0+bN_{\rm tot}+T_k,\qquad T_k=\sum_{i=1}^k R_i .
$$
Here $N_{\rm tot}$ counts all occurrences and $R_i$ counts occurrences at equal marks plus the sum of the log-factorials at shift $i$. The $R_i$ are independent and identically distributed, but $T_k$ and $N_{\rm tot}$ can be dependent. Set $\lambda_k=k\operatorname{Var}R_1$ and let $\theta_k\in[-b/2,b/2)$ represent $z_0-kc_0$ modulo $b$.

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
