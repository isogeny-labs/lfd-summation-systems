# Strict information tails and geometric total variation

A unit difference of the positive-part expectation in *Periodic* averages the information tail across one bit. At a jump this average can differ from the strict tail by order $1/\sqrt k$. We recover that difference using a conditional binomial law. The same conditioning determines when total variation on a selected space agrees with the strict tail to smaller error.

## Laws

Use the tower of *Geometric*, with $F=\mathbb F_{2^n}$, $n=2m$, $\sigma(c)=c^{2^f}$ for fixed $f\mid n$, and curve $Y^2+cY=c^3+A_2c^2+b_0$ over $\mathbb F_{2^f}$ with $b_0\ne0$. Prescribe the trace lists $H,T$ of lengths $a+1,d+1$, with first coefficients one and binary independent coefficients within each list. Throughout
$$
 a\to\infty,\qquad a\le n^{0.03},\qquad d=o(a),\qquad k\sim n/a .
$$
A setting specifies $k$ distinct shifts $I$ modulo $n/f$ and an attainable pattern $\mathbf z$ of $(T(\sigma^ic))_{i\in I}$. Choose uniformly among the $L=2^{n-o(n)}$ nonzero rational target coordinates $c$ with this pattern. For each $c'=\sigma^ic$ count unordered pairs of distinct inputs in a common binary $m$-space $U$ satisfying
$$
 x^2y^2+c'xy+(c')^2(x+y)^2+b_0=0
$$
by their unordered marks $[H(x),H(y)]$. Let $P_U$ be the resulting law across shifts.

In the reference law $Q$ the counts are independent Poisson variables. With $s=2^{a+1}$, the means at unequal and equal marks are $2/s^2$ and $1/s^2$ respectively, subject to the first bits summing to $\tau=(z_i)_0+\operatorname{Tr}A_2$. Trace invariance makes $\tau$ common to the shifts. Other entries vanish identically for both laws.

Write $J=-\log_2 Q$ on the reference support, $\mathcal H=\mathbb E_Q J$, $\sigma_J^2=\operatorname{Var}_Q J$, and $\lambda_j=\kappa_j(J)/\sigma_J^j$ for the standardized cumulants of orders three and four. Put $c_0=(\log_2 e)/2$ and $b=2a+1$. At one shift the information is $Y=c_0+bN+R$, where $N\sim\operatorname{Pois}(1/2)$ is the total count and $R$ is the number of occurrences at equal marks plus the sum of log-factorials of individual counts.

## Results

For real $\ell$ write $w=(\ell-\mathcal H)/\sigma_J$, $r=\{(J-\ell)/b\}$ with braces denoting fractional part, and
$$
 S(x)=\begin{cases}x-1/2&0<x<1,\\1/2&x=0.\end{cases}
$$
Let $\varphi,\Phi$ be the standard normal density and distribution function.

**Theorem 1.** Uniformly for all real thresholds, including atoms,
$$
 Q(J>\ell)=1-\Phi(w)+\varphi(w)\left[
 \frac{\lambda_3}{6}(w^2-1)-\frac b{\sigma_J}\mathbb E_Q S(r)\right]
 +o(k^{-1/2}). \tag{1}
$$
For the weak tail $Q(J\ge\ell)$ the same formula holds with $S(0)=-1/2$.

**Theorem 2.** At $\ell=\log_2 L$ define
$$
 \eta=\mathbb E_Q 2^{-\operatorname{dist}(J-\ell,b\mathbb Z)/2}.
$$
Prescribe $D\ge1$ settings with common masks and uniform $k\sim n/a$ before completing $U$. Suppose $\sum_{\rm settings}\eta=o(1)$. At each sufficiently large step at least $2^{n^2/4-O(n^{1.96})}$ choices extending the preceding space retain the earlier geometric conclusions and satisfy simultaneously
$$
 \begin{aligned}
 d_{\rm TV}(P_U,Q)&=Q(J>\ell)+o(k^{-1/2}),\\
 \mathcal H-H(P_U)&=F_{\rm per}(w)+o(k^{-1/2}),\\
 D_{\rm KL}(P_U\Vert Q)&=F_{\rm per}(w)+o(k^{-1/2}).
 \end{aligned} \tag{2}
$$
Here $H(P_U)$ is Shannon entropy. With $G(w)=\varphi(w)-w(1-\Phi(w))$ and $B_2(x)=x^2-x+1/6$, the expression from *Periodic* is
$$
 \begin{aligned}
 F_{\rm per}(w)={}&\sigma_JG(w)-\frac{b^2}{2\sigma_J}\varphi(w)\mathbb E_Q B_2(r)\\
 &+\sigma_J\varphi(w)\left[\frac{\lambda_3 w}6+
 \frac{\lambda_4(w^2-1)}{24}+\frac{\lambda_3^2(w^4-6w^2+3)}{72}\right].
 \end{aligned}
$$
All moments in these formulas are exact. Since $\eta\ge 2^{-b/4}$ the family assumption already implies $\log_2 D=o(k)$. For a single setting we show
$$
 \eta\longrightarrow0\quad\Longleftrightarrow\quad
 k\operatorname{Var}(R)+\operatorname{dist}(kc_0-\ell,b\mathbb Z)\longrightarrow\infty .
 \tag{3}
$$

# Conditioning on the nonzero remainders

Reveal which shifts have $R>0$ and all counts at those shifts. Write $\mathcal A$ for this information and $m_0$ for the number of unrevealed shifts. The conditional law at a remaining shift is explicit. The event $R=0$ forces all equal marks to be empty and each unequal count to be zero or one. Since this is a product of coordinate restrictions, the unequal counts remain independent with probability $p=x/(1+x)$ of one, where $x=2/s^2$ and $s=2^{a+1}$.

Let $u=s^2/4$ in trace class one and $u=s^2/4-s/2$ in class zero. Thus conditional on $\mathcal A$ we have
$$
 J=C_{\mathcal A}+b B,\qquad B\sim\operatorname{Bin}(m_0 u,p),\qquad
 C_{\mathcal A}=kc_0+\sum_{i:R_i>0}(bN_i+R_i).
$$
In particular the residue $r=\{(J-\ell)/b\}$ is already determined. Put $M_{\mathcal A}=\mathbb E(J\mid\mathcal A)$ and $S_{\mathcal A}^2=\operatorname{Var}(J\mid\mathcal A)$. Since $\Pr(R>0)=O(1/s)$, $m_0/k\to1$ in probability and $\Pr(m_0<k/2)\le e^{-\Omega(k)}$ by the binomial tail. Now
$$
 S_{\mathcal A}^2=b^2m_0 u p(1-p),\qquad
 up(1-p)\to1/2,\qquad \sigma_J^2\sim b^2k/2.
$$
Consequently $S_{\mathcal A}^2/\sigma_J^2\to1$ in probability and in mean by boundedness. The law of total variance gives $\mathbb E(M_{\mathcal A}-\mathcal H)^2=o(\sigma_J^2)$.

On $m_0\ge k/2$ the conditional maximum atom is $O(k^{-1/2})$ uniformly. Indeed Fourier inversion bounds every binomial mass by
$$
 \frac1{2\pi}\int_{-\pi}^{\pi}
 \exp\big(-2m_0 u p(1-p)\sin^2(t/2)\big)\,dt=O(k^{-1/2})
$$
using $\sin(|t|/2)\ge |t|/\pi$. This bound also controls the mass of any interval of length strictly less than $b$ once the residue is known.

## A uniform local estimate

For $m_0\ge k/2$ put $h=m_0u$ and $t=\sqrt{hp(1-p)}=S_{\mathcal A}/b\asymp\sqrt k$. Uniformly for all such conditional laws and all integers $j$,
$$
 t\Pr(B=j\mid\mathcal A)=\varphi((j-hp)/t)+o(1). \tag{4}
$$
Indeed let $X$ be a Bernoulli variable of parameter $p$. At fixed real $v$,
$$
 \left(\mathbb E e^{iv(X-p)/t}\right)^h\longrightarrow e^{-v^2/2}
$$
uniformly in $m_0$ by Taylor expansion. The total third-order remainder is bounded by $|v|^3 hp(1-p)/(6t^3)=O_v(1/t)$, since $|X-p|\le1$. The quadratic term per factor is $-v^2/(2h)$. After rescaling the inversion integral, the preceding sine bound dominates the centered characteristic function by $e^{-2v^2/\pi^2}$ on $|v|\le\pi t$. Extend by zero elsewhere. The convergence holds in $L^1$ by domination, uniformly by taking arbitrary sequences of $m_0$. Fourier inversion against the unit phases for the integers $j$ proves (4) even for indices outside the binomial support.

For each conditional law, the unique point of $C_{\mathcal A}+b\mathbb Z$ in $[\ell,\ell+b)$ is $\ell+br$. Let $\pi_{\mathcal A}$ be its conditional probability, possibly zero. Then
$$
 \mathbb E\left|\pi_{\mathcal A}-\frac b{\sigma_J}\varphi(w)\right|
 =o(k^{-1/2}) \tag{5}
$$
uniformly in $\ell$. On $m_0\ge k/2$, (4) approximates this probability by
$$
 \frac b{S_{\mathcal A}}\varphi\left(\frac{\ell+br-M_{\mathcal A}}{S_{\mathcal A}}\right)
$$
to uniform error $o(k^{-1/2})$. Divide by $b/\sigma_J$. The random scale $S_{\mathcal A}/\sigma_J$ stays in a fixed compact subinterval of $(0,\infty)$ there and converges to one in mean. The translation $(br+\mathcal H-M_{\mathcal A})/\sigma_J$ tends to zero in mean absolute value. The map $(x,y)\mapsto y^{-1}\varphi((w+x)/y)$ has bounded derivatives in both variables on this scale range uniformly in $w,x$, since a polynomial times a Gaussian is bounded. This proves (5) after including the exponentially unlikely event $m_0<k/2$.

# Recovering the strict tail

Write $K(\ell)=\mathbb E_Q(J-\ell)_+$. Exactly,
$$
 Q(J>\ell)=K(\ell)-K(\ell+1)+
 \mathbb E_Q[(1-J+\ell)1_{\{0<J-\ell<1\}}].
$$
Since $b>1$, the last term is $\mathbb E[\pi_{\mathcal A}(1-br)1_{\{0<r<1/b\}}]$. By (5) it equals
$$
 \frac b{\sigma_J}\varphi(w)
 \mathbb E_Q[(1-br)1_{\{0<r<1/b\}}]+o(k^{-1/2}). \tag{6}
$$
There is no contribution at $r=0$ for a strict tail.

By *Periodic*, (5), $K(\ell)=F_{\rm per}(w)+o(k^{-1/2})$ uniformly for real $\ell$. Take the difference at $\ell$ and $\ell+1$, updating both $w$ and $r$. The terms without $B_2$ give
$$
 1-\Phi(w)+\frac{\lambda_3}{6}(w^2-1)\varphi(w)+o(k^{-1/2}).
$$
Indeed $G'(w)=-(1-\Phi(w))$, $(w\varphi(w))'=(1-w^2)\varphi(w)$ and the change in $w$ is $1/\sigma_J$. The Taylor errors are $O(1/\sigma_J)=o(k^{-1/2})$ by bounded second derivatives and $a\to\infty$. The fourth cumulant and squared skewness terms contribute $O(k^{-1})$ by bounded first derivatives and $\lambda_4,\lambda_3^2=O(k^{-1})$.

For the periodic term replacing $\varphi(w+1/\sigma_J)$ by $\varphi(w)$ costs $O(b^2/\sigma_J^2)=O(k^{-1})$. Its remaining difference is
$$
 \frac{b^2}{2\sigma_J}\varphi(w)\mathbb E_Q
 \left[B_2(\{r-1/b\})-B_2(r)\right].
$$
For $0\le r<1$ the bracket is exactly
$$
 -\frac2b(r-1/2)+\frac1{b^2}
 +2(r-1/b)1_{\{r<1/b\}} .
$$
The constant $1/b^2$ costs $O(1/\sigma_J)$. After multiplication by the prefactor, the last term cancels (6) for $0<r<1/b$. At $r=0$ it leaves $-b\varphi(w)/\sigma_J$ times the probability of that residue, changing the value of the sawtooth from $-1/2$ to $1/2$. This proves (1). By (5),
$$
 Q(J=\ell)=\frac b{\sigma_J}\varphi(w)Q(r=0)+o(k^{-1/2}).
$$
Adding this mass proves the weak-tail assertion. $\square$

For example let $\tau=1$, $a=\lfloor n^{0.03}\rfloor$ and take the real threshold $\ell=kc_0+b\lfloor k/2\rfloor$. Then $w\to0$ and $Q(r=0)\to1$, since $k\mathbb ER=O(k/s^2)=o(1)$ and a positive remainder is at least one. The strict and weak tails differ by asymptotically $1/\sqrt{\pi k}$. This example concerns a real reference threshold, without requiring it to be the logarithm of a geometric sample size.

# How close is the cutoff to the conditional lattice?

Let $v_R=\operatorname{Var}R$ and $\Delta=\operatorname{dist}(kc_0-\ell,b\mathbb Z)$. The estimates in *Periodic*, Section 5, give
$$
 v_R\sim\begin{cases}1/s&(\tau=0),\\1/(2s^2)&(\tau=1),\end{cases}
 \qquad \mathbb ER=O(v_R).
$$
We first compare the probabilities of $R=0$ and $R=1$. Since $R$ when positive is at least one, $\Pr(R>0)\le\mathbb ER$. In class zero exactly one occurrence at an equal mark with all other counts zero gives $R=1$ with event probability $e^{-1/2}/s$. In class one exactly two occurrences at one mark and zero elsewhere has probability $e^{-1/2}/(2s^2)$ and also gives $R=1$. Thus $\Pr(R=1)\asymp v_R$ uniformly.

## Many shifts with residual information

Reveal the shifts with $R\notin\{0,1\}$ and their remainders. The number $h$ of remaining shifts is at least $k/2$ except with probability $e^{-\Omega(k)}$. Conditional on this information, $J-\ell$ modulo $b$ is a fixed real translate of a binomial variable of parameters $h$ and $p_*=\Pr(R=1\mid R\in\{0,1\})\asymp v_R$. Here the terms $bN$ vanish modulo $b$ even when $N$ and $R$ are dependent.

For $h\ge k/2$ each residue probability is at most
$$
 \frac1b\sum_{j=0}^{b-1}\exp\left(-2hp_*(1-p_*)\sin^2(\pi j/b)\right)
 \le C\left(\frac1b+\frac1{\sqrt{k v_R}}\right).
$$
The first inequality is cyclic Fourier inversion with the modulus bound for a Bernoulli variable. For the second, use symmetry, $\sin(\pi j/b)\ge2j/b$ for $0\le j\le b/2$ and bound the decreasing Gaussian sum by its integral. For every real translate the sum of $2^{-\operatorname{dist}(x,b\mathbb Z)/2}$ over the $b$ consecutive unit-spaced residues is bounded by an absolute constant, by geometric summation on the two sides of a nearest residue. Consequently
$$
 \eta\le C\left(b^{-1}+(kv_R)^{-1/2}\right)+e^{-\Omega(k)}. \tag{7}
$$

## Few shifts with residual information

The distance to $b\mathbb Z$ is 1-Lipschitz and $J-\ell$ modulo $b$ equals $kc_0-\ell+\sum_i R_i$ modulo $b$. For $\Delta>0$, on $\sum_iR_i\le\Delta/2$ the distance is at least $\Delta/2$. By Markov's inequality,
$$
 \eta\le 2^{-\Delta/4}+2k\mathbb ER/\Delta.
$$
In the other direction the event that every remainder vanishes gives
$$
 \eta\ge 2^{-\Delta/2}\Pr(R=0)^k
 \ge 2^{-\Delta/2}\exp(-C k v_R)
$$
eventually. If $k v_R+\Delta$ fails to tend to infinity, the last display bounds $\eta$ away from zero on a subsequence. If the sum tends to infinity, every subsequence has a further subsequence with $kv_R\to\infty$, or one with $kv_R$ bounded and $\Delta\to\infty$. Both give $\eta\to0$ by the two upper bounds. This proves (3).

## Mass within a bounded number of bits

We shall use
$$
 W_\ell:=\mathbb E_Q 2^{-|J-\ell|/2}
 \le C\eta/\sqrt k+e^{-\Omega(k)}. \tag{8}
$$
Condition as in Section 2. When $m_0\ge k/2$ bound each conditional atom by $C/\sqrt k$. Over the entire lattice $C_{\mathcal A}+b\mathbb Z$ the weights sum to at most
$$
 \frac{2}{1-2^{-b/2}}\,2^{-\operatorname{dist}(C_{\mathcal A}-\ell,b\mathbb Z)/2}.
$$
This follows by summing each half-line from its nearest lattice point. The distance equals the distance defined with $J$ for every outcome of that conditional law. Average this estimate and include the exceptional probability to obtain (8).

# Geometric comparison near the sampling threshold

Set $\ell=\log_2 L$. Draw a uniform completion of the common seed as in *Entropy*. Write $q_v=Q(v)$, $P_v=P_U(v)$ and $p_v=P'(v)$ for the empirical subprobability retaining only good starts with denominator $L$. Such starts have full orbit, avoid solutions in the seed, have no live deletions in the separate thinning and have internally direct contained planes. Then $p_v\le P_v$ and $Lp_v$ is an integer. By *Geometric*, (2), and the bound for deleted mass,
$$
 \|\mathbb E_U P'-Q\|_1+\mathbb E_U\sum_v(P_v-p_v)
 \le 2^{-n/2+o(n)}.
$$
This also bounds $\|\mathbb E_U P_U-Q\|_1$ by the triangle inequality. On the reference support put $C=\{\lceil0.45k\rceil\le |v|\le k\}$, where $|v|$ is the total count. Both $Q(C^c)$ and $\mathbb E_U P_U(C^c)$ are $e^{-\Omega(k)}$ by the Poisson tails and marginal estimate. By *Entropy*, (1), uniformly over deterministic subsets $A\subseteq C$ with a common $\delta=e^{-\Omega(k)}$,
$$
 \begin{aligned}
 \mathbb E_U\sum_A p_v(Lp_v-1)&\le L\sum_A q_v^2+\delta,\\
 L\mathbb E_U\sum_A (p_v-q_v)^2&\le Q(A)+\delta .
 \end{aligned} \tag{9}
$$

## Heavy atoms

For integers $j\ge0$ let $C_j=\{v\in C:2^j\le Lq_v<2^{j+1}\}$ and $u_j=Q(C_j)$. Since $|C_j|\le L2^{-j}u_j$, (9) and Cauchy–Schwarz give
$$
 \mathbb E_U\sum_{C_j}|p_v-q_v|\le 2^{-j/2}\sqrt{u_j(u_j+\delta)},
 \qquad
 \mathbb E_U\sum_{C_j}\frac{(p_v-q_v)^2}{q_v}\le 2^{-j}(u_j+\delta).
$$
Use $\sqrt{u_j(u_j+\delta)}\le u_j+\delta$ and retain the actual masses in the sum. Indeed $\sum_j2^{-j/2}u_j\le\sqrt2 W_\ell$. Thus both expected sums over all heavy atoms in $C$ are $O(W_\ell+\delta)$. This controls the expected total deficit $\sum(q_v-P_v)_+$ there since $P_v\ge p_v$. It also controls the expected weighted information error on these atoms by
$$
 p_v|\log_2(p_v/q_v)|\le(\log_2 e)\left(|p_v-q_v|+(p_v-q_v)^2/q_v\right),
$$
with zero on the left at $p_v=0$.

## Rare atoms

Let $A=\{v\in C:Lq_v<1\}$. The deficit there equals $Q(A)$ minus the reference mass of occupied atoms, since $P_v>0$ implies $P_v\ge1/L>q_v$. The expected occupied reference mass is bounded by
$$
 \sum_A q_v L\mathbb E_U P_v
 \le L\sum_A q_v^2+\|\mathbb E_U P_U-Q\|_1
 \le W_\ell+2^{-n/2+o(n)} .
$$
The last inequality uses $Lq_v=2^{\ell-J(v)}<1$ on $A$. The information error for the subprobability at a positive atom in $A$ is $\log_2(Lp_v)$. By the first line of (9) its expected weighted sum is at most $(\log_2 e)(W_\ell+\delta)$.

## Full laws

Since $d_{\rm TV}(P_U,Q)=\sum_v(q_v-P_v)_+$, combining the heavy and rare estimates with $Q(C^c)$ gives
$$
 \mathbb E_U|d_{\rm TV}(P_U,Q)-Q(J>\ell)|
 \le O(\eta/\sqrt k)+e^{-\Omega(k)}
$$
by (8). For the information estimate, *Entropy*, Section 3, bounds the cost of restoring the deleted observations and including $C^c$ by
$$
 (\ell+\log_2 e)\sum_v(P_v-p_v)+\ell P_U(C^c)
$$
since both empirical and clipped information lie in $[0,\ell]$ on the empirical support. Its expectation is exponentially small in $k$. Therefore
$$
 \mathbb E_U\mathbb E_{P_U}|-\log_2 P_U-\min(J,\ell)|
 \le O(\eta/\sqrt k)+e^{-\Omega(k)} .
$$
By *Entropy*, (4), for $g=\min(J,\ell)$ and $g=(J-\ell)_+$, the expectation of $|\mathbb E_{P_U}g-\mathbb E_Qg|$ is $e^{-\Omega(k)}$. This uses the earlier second moment estimate for the unbounded information. Consequently the expected absolute errors of both entropy loss and forward relative entropy from $\mathbb E_Q(J-\ell)_+$ have the same bound as the displayed clipping error.

## Simultaneous selection

Sum the three absolute errors for total variation, entropy loss and forward relative entropy over settings, multiplying by the corresponding $\sqrt k$ before summing. The expected sum is $O(\sum\eta)+D e^{-\Omega(k_{\min})}=o(1)$, where $k_{\min}$ is the smallest shift count. Markov's inequality at the square root of this expectation gives a common event of probability $1-o(1)$ with all scaled errors $o(1)$, with the zero-expectation case immediate. The uniform reference estimate (5) of *Periodic* now gives (2).

Since $\log_2 D=O(a)$, the family meets the size hypothesis of *Geometric*. Intersecting the preceding geometric selections and preservation of the prescribed orbit leaves a fraction $e^{-1/2}+o(1)$ of completions. The graph count in the quotient by the seed of dimension $r_0=O(n^{0.96})$ gives at least $2^{m(m-r_0)}$ possible completions before selection. This proves abundance and permits nesting.

The degree dichotomy of *Conditioned* remains valid. For arbitrary offsets and nonzero coefficients $b_*,c$, specialize the target and intersect the allowed input labels with $u_0+v_0=\operatorname{Tr}(b_*/c^2)$. An empty intersection gives a unit through degree $2(a+1)+1$. Otherwise the prior affine consequence description through the cap and iterative Boolean degree lower bound $\Omega((n/\log n)^{1/3})$ for a reduced basis hold for every binary basis and monomial order. The sampling estimates use the fixed curve and zero offsets. $\square$

The condition (3) characterizes vanishing of the particular bound $\eta$. It does not prove that the geometric estimates fail when $\eta$ stays positive. The strict-tail result still holds there, but geometric errors from atoms near the cutoff are not determined to smaller order. Independent review of the geometric and degree arguments remains pending.

# Reproducible checks

With Python 3.10 or newer and assertions enabled, run `python3 verify_tails.py | diff - tails-checks.txt` from the manuscript directory.

- For odd $b$ from 3 through 33, 18,464 exact rational tests verify the positive-part difference and the cancellation of the Bernoulli polynomial correction with the triangular term. The tests cover both endpoint conventions.
- With $a=1$ and one through three unrevealed shifts, enumerate all 84 and 4,368 states respectively in trace classes zero and one with $R=0$ at every shift. Their normalized masses grouped by total agree with the binomial law by rational arithmetic.
- At 960 translated lattices the truncated geometric sum of the weights in (8) agrees numerically with the two half-line sums and satisfies their bound.
- In trace class one take $a=16$ and $k=512,2048,8192$. Compare strict and weak tails at five shifts of each of five thresholds, including equality and displacements by a quarter bit. The calculation uses $kc_0+bN_{\rm tot}$, with $N_{\rm tot}\sim\operatorname{Pois}(k/2)$, in the direct tail sum and the residue, retaining the original information cumulants from the scalar series. This replacement affects each probability and the sawtooth expectation by at most $k/(2s^2)$ because they agree unless some mark repeats within a shift. The script sums weights relative to the mode through count $k$, checks the geometric tail, and adds $10^{-10}$ for numerical error as well as the repetition allowances. In all 150 comparisons the resulting discrepancies are below $1/k$.

The last threshold is an empirical test of these finite examples. The asymptotic remainder claimed in (1) is $o(k^{-1/2})$. Numerical comparisons address the reference law only.
