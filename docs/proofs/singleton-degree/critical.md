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

# Passing the allocation through the limit

Let $r_v=\{Lq_v\}$ be the fractional part and put
$$
 p_k^*=\frac1L\sum_v r_v,\qquad g_v=\sqrt k\,r_v,\qquad \beta_k=B/\sqrt k .
$$
By *Rounding*, (2), $p_k^*=Q(J>\ell)+O(k^{-1/2})\to p$. The count bound from the same estimate gives an absolute $C_{\rm cnt}$ with
$$
 \frac1L\#\{v:H_v>x\}\le C_{\rm cnt}/x\qquad(x>0). \tag{4}
$$
Indeed use the threshold $z_0-\log_2 x$ there. For a weight vector $a_v'\in[0,1]$ define
$$
 U_k(a')=\min_{t\ge0}\left[p_k^*t+\frac1L\sum_v a'_v(g_v-t)_+\right].
$$
The series converges uniformly in $t$ for fixed $k$ by summability of $g_v$. The minimum can be restricted to $t\le\sqrt k$ since $g_v\le\sqrt k$. With $\alpha_v=1-e^{-\beta_k H_v}$, rescale the scalar optimization in *Occupancy*, Section 5, by $\sqrt k$. Its mean absolute estimate gives
$$
 \mathbb E\left|X_k-\left(U_k(\mathbf 1)-U_k(\alpha)\right)\right|\to0. \tag{5}
$$
This step uses $B\to\infty$ and $\log_2 B=o(k)$, both valid in the critical range.

## A common bound for minimizing thresholds

Choose $M$ so $C_{\rm cnt}/M<p/2$, enlarging $C_{\rm cnt}$ if necessary to have $C_{\rm cnt}\ge A$. For large $k$, $p_k^*>p/2$. Increasing $t$ above $M$ can decrease the summation term by at most $(t-M)C_{\rm cnt}/M$, since $g_v\le H_v$ and (4) holds. Thus the minimum lies in $[0,M]$. This argument holds for all weights and for any restriction of the atom set with the same budget.

## Cancellation of large gains

For $0<\epsilon<K$ let $U_k^{[\epsilon,K]}$ use only $\epsilon\le H_v\le K$. Removing $H_v<\epsilon$ changes the minimum by at most $p_k^*\epsilon$: evaluate the full objective at a truncated minimizer raised to at least $\epsilon$, eliminating those terms and increasing the linear part by at most this amount.

For $H_v>K$, the two gains need not individually be negligible. Subtract the **same** constant
$$
 D_k(K)=\frac1L\sum_{H_v>K}g_v
$$
from each objective. For $a'=\mathbf1$ or $\alpha$, on $0\le t\le M$ the remaining large-atom discrepancy in absolute value is at most
$$
 \frac1L\sum_{H_v>K}\left[M+H_v e^{-\beta_k H_v}\right]
 \le\frac{C_{\rm cnt}}K\left(M+\frac2{e\beta}\right) \tag{6}
$$
eventually, by (4) and $\beta_k\ge\beta/2$. This uses $0\le g_v-a_v'(g_v-t)_+\le t+(1-a_v')g_v$ and covers even an atom with large $H_v$ but tiny fractional part. Therefore replacing both minima in their difference by the compactly restricted minima costs at most $2p_k^*\epsilon+O(1/K)$.

## Compactly supported gains

Along a subsequence in (3) or its escaping case let $\nu$ be the limit measure, possibly zero. Choose $\epsilon,K$ off its atoms. For large $k$ we have $K<\sqrt k$ and hence $g_v=H_v$ on the chosen interval. The restricted objectives are
$$
 p_k^* t+\int_{[\epsilon,K]} a_k'(x)(1-t/x)_+\,d\nu_k(x),
 \qquad a_k'(x)=1\quad\text{or}\quad 1-e^{-\beta_k x}.
$$
The integrands converge uniformly for $t\in[0,M]$ to those with $\beta$ in place of $\beta_k$. By Section 3 the integrals converge for every fixed $t$. The measures have bounded mass on the interval and the functions are Lipschitz in $t$ with constant $1/\epsilon$, so a finite mesh gives uniform convergence on $[0,M]$. This controls moving minimizers and partial ties without assuming uniqueness of a threshold. In particular the truncated minima converge to the respective minima with $p,\nu,\beta$.

When $\nu=0$ the two limiting minima are zero. Otherwise take $\epsilon\downarrow0$ and $K\uparrow\infty$ through continuity endpoints. The limiting measure is finite and supported in $(0,2^\theta]$, so the tails of these integrals tend to zero uniformly in $t$. With (6), the difference on the right of (5) tends to the difference of the two minima
$$
 \min_{t\ge0}\left[pt+\sum_{j\ge0}D_j(h_j-t)_+\right],
 \qquad D=C\ \text{or}\ C^{(\beta)} . \tag{7}
$$
The bound $M$ can be used here too since $\sum_{h_j>M}D_j\le A/M$. This argument passes to the limit only after canceling potentially large common terms.

# Partial ties and the criterion for recovery

The total capacity $\sum_j C_j=A2^{-\theta}e^\lambda$ is finite, and $\sum_j h_j C_j=A$. For either vector $D$ the maximizer in Section 1 takes
$$
 y_j=\min\left(D_j,\left(p-\sum_{i<j}D_i\right)_+\right).
$$
If a first group $j$ reaches the budget, take all earlier groups, the required part of group $j$, and nothing later. If none does, take every group, possibly exhausting the budget only in the limit. For any feasible allocation and $t\ge0$,
$$
 \sum_j h_j y_j\le pt+\sum_j D_j(h_j-t)_+.
$$
The displayed allocation attains equality at $t=h_j$ in the first case and at $t=0$ in the second. Thus (7) equals $V(D)$ including partial and exact ties.

For every finite parameter pair, $C_0^{(\beta)}<C_0$ for the top group. If $C_0^{(\beta)}\ge p$ then both gains equal $p h_0$. Otherwise the pooled maximizer uses the entire pooled top group. The unrestricted capacities allow increasing that group by
$$
 \delta=\min(C_0-C_0^{(\beta)},\,p-C_0^{(\beta)})>0
$$
while removing at most $\delta$ from lower groups, using any budget slack first. This improves the gain by at least $\delta(h_0-h_1)>0$. Thus $\Gamma=0$ exactly under (2). Equivalently, at a finite point recovery is impossible for any finite $\beta$ if $C_0\le p$. If $C_0>p$, the critical value is
$$
 \beta_{\rm crit}=-\frac1{h_0}\ln(1-p/C_0)
$$
and recovery holds precisely for $\beta\ge\beta_{\rm crit}$.

For $\lambda=0$ only the top group has positive mass, giving
$$
 \Gamma(0,\theta)=\min(A,p h_0)-\min(A(1-e^{-\beta h_0}),p h_0).
$$
At $w_0=1$ this recovers the tuned example of *Occupancy*. Positive $\lambda$ gives infinitely many smaller groups, and these can affect the size of a nonzero gap.

## All subsequences

The map $(\lambda,\theta)\mapsto\Gamma$ is continuous at all finite points. For a fixed finite number of groups the greedy formula uses only continuous operations. Omitting groups $j>m$ changes either value by at most $A\Pr(\operatorname{Pois}(\lambda)>m)$, uniformly small on bounded $\lambda$ for large $m$.

Also $\Gamma\to0$ when $\lambda+|\theta|\to\infty$. To see this, start with the unrestricted maximizer $y$ and retain $(1-e^{-\beta h_j})y_j$ at each group. This is feasible for the pool and gives
$$
 0\le\Gamma\le\sum_{j\ge0} e^{-\beta h_j} h_j y_j .
$$
Groups with $h_j<\epsilon$ cost at most $\epsilon p$, and those with $h_j>K$ cost at most $A e^{-\beta K}$. On $[\epsilon,K]$ the cost is at most $A$ times the probability that a Poisson variable of mean $\lambda$ lies in
$[\theta-\log_2 K,\theta-\log_2\epsilon]$.
This fixed-length interval captures vanishing mass for $\lambda\to\infty$ by the $O(1/\sqrt\lambda)$ maximum atom bound from Stirling's formula. For bounded $\lambda$ and $|\theta|\to\infty$ the same follows by tightness. The two cases cover every escaping sequence by extraction. Now let $\epsilon\downarrow0$ and $K\uparrow\infty$.

Every subsequence of the original parameters has a further subsequence converging to a finite pair or escaping. The local convergence and allocation arguments give the corresponding constant limit of $X_k$ in mean absolute error. The continuity and decay just proved give the same limit for $\Gamma(\lambda_k,\theta_k)$. This proves (1) along the full sequence. The complete set of limits consists of the values at finite cluster points, with zero added if there is an escaping subsequence. In particular, a single finite cluster point violating (2) prevents recovery even in probability. If none violates it, the scaled gap vanishes in mean absolute error.

# Selected spaces and scope

Take the conditioning event from *Occupancy*, including the earlier selections of *Geometric* and preservation of the prescribed unrestricted solution orbit. Its probability for a single completion is $e^{-1/2}+o(1)$. Conditioning each draw separately makes every member satisfy those conditions, even though the number of lists grows. The seed of dimension $r_0=O(n^{0.96})$ is common to the tuple. Counting graphs in the quotient gives at least $2^{m(m-r_0)}$ completions before conditioning and hence $N_{\mathcal S}\ge 2^{n^2/4-O(n^{1.96})}$ accepted choices, with $N_{\mathcal S}$ denoting their number. The chance that two spaces coincide is at most $\binom B2/N_{\mathcal S}=o(1)$. By (1) and Markov's inequality, $(1-o(1))N_{\mathcal S}^B$ ordered tuples have distinct members and satisfy the profile with vanishing scaled error. Every member extends the preceding space and may be used as the parent at the next step.

The degree dichotomy of *Conditioned* holds for every member individually. For arbitrary offsets and nonzero coefficients $b_*,c'$, specialize the target and intersect the allowed labels with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives a unit through degree $2(a+1)+1$. Otherwise the prior affine consequence description through the cap and iterative Boolean degree lower bound $\Omega((n/\log n)^{1/3})$ for a reduced basis apply for every binary basis and monomial order. Sampling uses zero offsets and the fixed curve. $\square$

The classification concerns typical independent selections in one prescribed setting. It leaves open the performance of exceptional tuples, and it gives no estimate for the cost of inspecting the lists. It relies on the preceding geometric arguments, which await independent review.

# Reproducible checks

Use Python 3.10 or newer with assertions enabled. Run the following command in the manuscript directory.

    python3 verify_critical.py | diff - critical-checks.txt

- For rewards $(8,4,2,1)$, capacities zero through three and budgets one through ten, exhaustive integer maximization, greedy filling and minimization at the dual breakpoints agree in 2,560 cases, including 767 partial groups. A second exact grid reduces each positive capacity by one and checks the recovery criterion, including 192 top-group equalities.
- For both trace classes let $u$ and $m_e$ count unequal and equal marks, $x=2/s^2$. Then $\Pr(R_i=0)=e^{-1/2}(1+x)^u$. Relative to this probability, the two ways to get $R_i=1$ have weights $m_e/s^2$ for one equal occurrence and $ux^2/(2(1+x))$ for one unequal double. Given $j$ shifts with remainder one and all others zero, with $l$ of the $j$ due to doubles, the total count has law $j+l+\operatorname{Bin}(ku-l,x/(1+x))$. The checker sums this mixture at total $k/2$ for $0\le j\le4$ and compares the scaled joint probabilities to $e^{-1}/(\sqrt\pi j!)$. For this check $k=s$ in trace class zero and $k=2s^2$ in class one, giving $\lambda_k\to1$. Six numerical examples check the exceptional probability and these local masses.
- In 180 combinations of $w_0,\theta,\lambda,\beta$ the checker compares greedy and dual values truncated to 48 groups. It checks the single-group formula when $\lambda=0$. Positive gaps can be smaller than $10^{-13}$, so it recomputes the allocations with 60-digit decimal arithmetic from the same normal inputs to test the sign and the improvement bound.

The numerical comparisons test finite formulas. They do not verify convergence rates for actual geometric samples.
