# Optimal rounding and the geometric total variation gap

Let $Q$ be the product law of *Tails*, $J=-\log_2 Q$, $\ell=\log_2 L$ and $w=(\ell-\mathcal H)/\sigma_J$. For a positive integer $L$ let $d_*$ be the minimum total variation distance to $Q$ over all empirical distributions of $L$ equally weighted observations, allowing repetitions. We work with $|w|\le W$ for fixed $W$.

The reference information is typically close to $\ell$ on its natural scale. A rarer atom may still be worth one observation when it is among the best remaining choices. We show that the relevant second threshold is $z_0=\ell+\tfrac12\log_2 k$. We give a continuous scalar optimization accounting for ties and construct two regimes in which the gap from the selected geometric samples can be calculated.

## Laws and notation

Use the tower and common masks of *Tails*. Let $F=\mathbb F_{2^n}$, $n=2m$, and $\sigma(c)=c^{2^f}$ with $f$ fixed dividing $n$. Take the curve $Y^2+cY=c^3+A_2c^2+b_0$ defined over $\mathbb F_{2^f}$ with $b_0\ne0$. The input and target lists $H,T$ of binary trace forms have lengths $a+1,d+1$ and independent coefficients within each list, starting with one. Assume
$$
 k\sim n/a,\qquad a\to\infty,\qquad a\le n^{0.03},\qquad d=o(a).
$$
For the geometric comparison, specify $k$ distinct shifts $I$ modulo $n/f$ and an attainable pattern $\mathbf z$ for $(T(\sigma^ic))_{i\in I}$. Here $L$ is the number of nonzero rational target coordinates $c$ with this pattern. For a uniform start among them, at each $c'=\sigma^ic$ count unordered pairs of distinct inputs in the same binary $m$-space $U$ satisfying
$$
 x^2y^2+c'xy+(c')^2(x+y)^2+b_0=0
$$
by unordered marks $[H(x),H(y)]$. Write $P_U$ for the resulting law across shifts.

In $Q$ all counts are independent Poisson. Write $s=2^{a+1}$. The positive means are $2/s^2$ at unequal marks and $1/s^2$ at equal marks, subject to the first bits summing to $\tau=(z_i)_0+\operatorname{Tr}A_2$, common across shifts. Other entries vanish. Use the exact mean $\mathcal H$, standard deviation $\sigma_J$ and standardized third cumulant $\lambda_3$ of $J$ under $Q$. With $b=2a+1$, $c_0=(\log_2 e)/2$, the one-shift information is $c_0+bN+R_i$, where $N$ is the total count and $R_i$ counts occurrences at equal marks plus the sum of log-factorials. In particular $\sigma_J\sim b\sqrt{k/2}$.

## Result

Let $\varphi,\Phi$ be the standard normal density and distribution function. Put $w_z=(z-\mathcal H)/\sigma_J$ and define
$$
 \begin{aligned}
 K_b(u)&=u-\tfrac12+\frac{2^{-bu}}{1-2^{-b}},\qquad 0\le u\le1,\\
 A(z)&=1-\Phi(w_z)+\varphi(w_z)\left[
 \frac{\lambda_3}{6}(w_z^2-1)+\frac b{\sigma_J}
 \mathbb E_Q K_b(\{(z-J)/b\})\right],\\
 \eta(z)&=\mathbb E_Q 2^{-\operatorname{dist}(J-z,b\mathbb Z)/2}.
 \end{aligned}
$$
Here braces denote fractional part. The equal values $K_b(0)=K_b(1)$ make the periodic extension continuous.

**Theorem.** Uniformly for $|w|\le W$ and any sufficiently large fixed $C=C(W)$,
$$
 d_*=\sup_{z\ge z_0-\log_2 C}
 \left[A(z)-2^{\ell-z}(1-\Phi(w))\right]+o(k^{-1/2}).
$$
If $\eta(z_0)=o(1)$ then $d_*=Q(J>z_0)+o(k^{-1/2})$. If also $\eta(\ell)=o(1)$, the selected spaces of *Tails* satisfy
$$
 d_{\rm TV}(P_U,Q)-d_*=Q(\ell<J\le z_0)+o(k^{-1/2}).
$$
In particular when $a=o(\log k)$ the gap is
$$
 \frac{\varphi(w)\log_2 k}{2\sigma_J}+o(k^{-1/2}).
$$
For larger $a$ we give attainable examples in which a tie at the rounding cutoff changes $d_*$ from $Q(J>z_0)$ by a positive multiple of $1/\sqrt k$ to leading order. The unrestricted optimization allows any integer $L$ in the stated window. Only the comparison to $P_U$ requires a geometric cell.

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

# The contribution at the rounding cutoff

For any real $z$ define $u_z=\{(z-J)/b\}$ and
$$
 M(z)=\mathbb E_Q[2^{J-z}1_{\{J\le z\}}].
$$
We claim uniformly in $z$ that
$$
 M(z)=\frac b{\sigma_J}\varphi(w_z)
 \mathbb E_Q \frac{2^{-bu_z}}{1-2^{-b}}+o(k^{-1/2}). \tag{4}
$$

Reveal the shifts with $R_i>0$ and all their counts as in *Tails*, Section 2. Conditional on this information $\mathcal A$, $J$ is a fixed translate of $b$ times a binomial variable. Indeed on a remaining shift all equal marks vanish and each unequal mark is independently restricted to zero or one. In particular $u_z$ is determined, and the last point of the conditional lattice at or below $z$ is $z-bu_z$. Use the full lattice even when this point has conditional probability zero.

Write $\pi_{\mathcal A}$ for this conditional probability. The estimate of *Tails*, (5), applies with the point in $(z-b,z]$:
$$
 \mathbb E_Q\left|\pi_{\mathcal A}
       -\frac b{\sigma_J}\varphi(w_z)\right|=o(k^{-1/2}).
$$
To check the endpoint change, the local limit in (4) of that paper holds for every integer index. With conditional mean $M_{\mathcal A}$ and standard deviation $S_{\mathcal A}$ it approximates the probability by
$(b/S_{\mathcal A})\varphi((z-bu_z-M_{\mathcal A})/S_{\mathcal A})$
on the event of at least $k/2$ remaining shifts. As there, $S_{\mathcal A}/\sigma_J$ stays bounded above and away from zero on this event and tends to one in mean. The displacement $(\mathcal H-M_{\mathcal A}-bu_z)/\sigma_J$ tends to zero in mean absolute value since $b/\sigma_J=O(k^{-1/2})$. The Gaussian and its scaled first derivatives are bounded uniformly in $w_z$. The exceptional probability is exponentially small in $k$.

Weight this point by $2^{-bu_z}$. All lower points contribute in expectation at most $O(2^{-b}/\sqrt k)+e^{-\Omega(k)}$ by the conditional maximum atom bound of *Tails* and a geometric sum. Inserting the factor $(1-2^{-b})^{-1}$ in the leading term costs only $O(2^{-b}/\sqrt k)$. This proves (4).

The strict-tail correction from *Tails*, (1), uses $-S(\{(J-z)/b\})$, which equals $u_z-1/2$ even at $u_z=0$ because $S(0)=1/2$. Adding (4) gives
$$
 Q(J>z)+M(z)=A(z)+o(k^{-1/2}) \tag{5}
$$
uniformly across ties. The exact left side is also continuous since it equals $\mathbb E_Q\min(1,2^{J-z})$. Finally $Q(J>\ell)=1-\Phi(w)+O(k^{-1/2})$ by *Window*, (7). Multiplication by $t\le C/\sqrt k$ makes that error $O_W(k^{-1})$. Substituting (5) into (3) and taking the supremum proves the first assertion. The errors are uniform over the unbounded range of $z$, so no assertion about convergence of the maximizing threshold is required.

# The shifted threshold

Suppose $\eta(z_0)=o(1)$. The bound from *Tails*, (8), gives
$$
 \mathbb E_Q 2^{-|J-z_0|/2}=o(k^{-1/2}).
$$
In particular every fixed-width interval around $z_0$ has probability $o(k^{-1/2})$. For any fixed real $h$,
$$
 \begin{aligned}
 M(z_0+h)&\le 2^{|h|/2}\mathbb E_Q 2^{-|J-z_0|/2}=o(k^{-1/2}),\\
 Q(J>z_0+h)&=Q(J>z_0)+o(k^{-1/2}).
 \end{aligned}
$$
Take $C>1$ as in (3). Since the left side of (5) is nonincreasing, dropping the penalty and evaluating at $z_0-\log_2 C$ bounds $d_*$ from above by $Q(J>z_0)+o(k^{-1/2})$. For the lower bound evaluate (3) at $z_0+h$ for any fixed $h>0$. The penalty is at most $2^{-h}/\sqrt k$. Hence the lower limit of $\sqrt k(d_*-Q(J>z_0))$ is at least $-2^{-h}$ for every such $h$. Letting $h$ tend to infinity proves the assertion.

If $\eta(\ell)=o(1)$ as well, *Tails*, Theorem 2, gives $d_{\rm TV}(P_U,Q)=Q(J>\ell)+o(k^{-1/2})$ on the selected spaces. Subtraction proves the interval formula in the theorem.

## The gap for slowly growing masks

Let $v_R=\operatorname{Var}_Q R_i$. In fact the stated Gaussian gap holds whenever $k v_R/b^2\to\infty$. The two cutoff weights then vanish by *Tails*, (7). Moreover the fractional parts $\{(J-z)/b\}$ converge in distribution on the circle to the uniform law for any sequence $z$. To see this, for every fixed nonzero integer $j$ the corresponding Fourier coefficient has modulus
$$
 \left|\mathbb E_Q e^{2\pi i j R_i/b}\right|^k
 =\exp\left(-2\pi^2j^2 k v_R/b^2+O_j(k v_R/b^3)\right)
 \longrightarrow0
$$
by the third absolute moment estimate in *Periodic*, Section 5. Approximate continuous periodic functions by trigonometric polynomials to obtain weak convergence. The sawtooth $S$ is bounded and its one discontinuity has zero uniform measure, so its expectations converge to zero as well.

Apply *Tails*, (1), at $\ell$ and $z_0$. The sawtooth terms are $o(k^{-1/2})$. Put $\delta=(\log_2 k)/(2\sigma_J)$. The skewness terms differ by $O(\delta/\sqrt k)$ by the bounded derivative of $(w^2-1)\varphi(w)$, and the difference of the Gaussian tails is $\delta\varphi(w)+O(\delta^2)$. Since $\delta^2=o(k^{-1/2})$, the geometric gap is
$$
 d_{\rm TV}(P_U,Q)-d_*=\frac{\varphi(w)\log_2 k}{2\sigma_J}+o(k^{-1/2}).
$$
By *Periodic*, (6), $v_R\sim1/s$ in class zero and $v_R\sim1/(2s^2)$ in class one. If $a=o(\log k)$ then $s=k^{o(1)}$ and $k v_R/b^2\to\infty$ in both classes. For bounded $w$ in this regime the gap dominates $k^{-1/2}$, even though it tends to zero.

# A tied group at the optimal cutoff

We construct settings on the tower where a whole group of atoms has the same fractional weight and only a proper fraction of the group receives an observation. Their common information will approach $z_0$ from below. Equality of the atom weights is exact.

Take $d=0$ and trace class one. The repeated trace pattern is attainable for every choice of shifts and gives $\ell=n-2+o(1)$ independently of $k$ by *Window*, (1). We choose $a\asymp n^{0.03}$ and $k\sim n/a$ with $w\to1$. Put
$$
 p=1-\Phi(1),\qquad A_1=\sqrt2\,\varphi(1).
$$
Then $0<p<A_1$ since $\int_1^\infty\varphi(v)\,dv<\int_1^\infty v\varphi(v)\,dv=\varphi(1)$. We will obtain
$$
 \begin{aligned}
 d_*&=Q(J>z_0)+(A_1-p)/\sqrt k+o(k^{-1/2}),\\
 d_{\rm TV}(P_U,Q)-d_*&=p/\sqrt k+o(k^{-1/2}).
 \end{aligned} \tag{6}
$$

## Tuning the phase on attainable settings

For each step choose an integer $a$ in $[n^{0.03}/2,n^{0.03}]$ such that the fractional part of $b/c_0$ tends to a fixed irrational $\beta\in(0,1)$. This is possible because $1/c_0=2\ln2$ is irrational. Indeed rationality would make a nonzero integer power of $e$ rational, contradicting transcendence. The fractional parts of $(2a+1)/c_0$ form an irrational rotation. Every long consecutive block becomes dense in the sense that its maximum circular gap tends to zero. This follows from density of the orbit and compactness applied to an initial segment, then translation of that segment.

Let $g_b$ be the maximum circular gap among the fractional parts of $j b/c_0$, $1\le j\le b$. Then $g_b\to0$. For any fixed accuracy a finite initial segment of the multiples of $\beta$ is dense to that accuracy. For large $b$ the corresponding segment with step $b/c_0$ is arbitrarily close.

Let $H_*,V_*$ denote the exact one-shift mean and variance. Put
$$
 k_*=(n-2)/H_*,\qquad
 k_0=\left\lfloor k_*-\sqrt{k_*V_*}/H_*+\tfrac12\right\rfloor .
$$
As in *Skewness*, $k_0\sim n/a$ and $w\to1$ at $k_0$. This remains true at $k=k_0+h$ for $0\le h=O(b^2)$, since $b^2=o(\sqrt{k_0})$. Each such $k$ eventually fits within $n/f$ and we use the first $k$ shifts.

Write $z_{00}=\ell+\tfrac12\log_2 k_0$ and $\epsilon_b=\sqrt{g_b+b^2/k_0}$. Reduce $z_{00}-\epsilon_b-k_0 c_0$ modulo $b$ to $x\in[0,b)$. Choose $1\le j\le b$ so $(x+jb)/c_0$ is within $g_b$ of an integer $h$, using the gap definition. This gives $h\ge0$, $h=O(b^2)$ and
$$
 |hc_0-x-jb|\le c_0 g_b .
$$
Consequently for $k=k_0+h$ some integer $m'$ gives
$$
 y=kc_0+b m'=z_{00}-\epsilon_b+O(g_b).
$$
Since $z_0-z_{00}=O(b^2/k_0)$ we have $z_0-y=\epsilon_b+o(\epsilon_b)>0$ eventually, tending to zero. The use of $L$ here is legitimate before completion because the target cell is determined solely by the curve and pattern.

## How many tied atoms receive an observation?

In this trace class the one-shift remainder is the sum of log-factorials alone. Write $E$ for the event that all these remainders vanish throughout the $k$ shifts. Then
$$
 Q(E^c)\le k/(2s^2)=o(k^{-M})
$$
for every fixed $M>0$ by counting repeated marks. On $E$ the information is $kc_0+bN_{\rm tot}$, where $N_{\rm tot}$ has unconditional law $\operatorname{Pois}(k/2)$. Moreover $\mathcal H=kc_0+bk/2+O(k/s^2)$ by the bound on expected log-factorials. Since $w_y\to1$ and $\sigma_J\sim b\sqrt{k/2}$, we have $(m'-k/2)/\sqrt{k/2}\to1$. Stirling's formula for the Poisson mass therefore gives
$$
 Q(E,\ J=y)=Q(N_{\rm tot}=m')+O(Q(E^c))=(A_1+o(1))/\sqrt k .
$$
Every atom in this group has
$$
 t_y:=Lq_v=2^{\ell-y}=(1+o(1))/\sqrt k<1 .
$$
Hence the group contains $(A_1+o(1))L$ atoms, each with fractional part $t_y$.

Only $o(L)$ fractions can be strictly larger. Indeed a larger fraction requires $J<y$. On $E$ this forces $J\le y-b$, giving at most $2^{y-b}=o(L)$ atoms since $b/\log k\to\infty$. On $E^c$ the count with $J\le y$ is at most $2^y Q(E^c)=o(L)$. Meanwhile $R/L\to p$ by (2) and the normal approximation. Since $p<A_1$, the $R$th fraction is precisely $t_y$. The fraction of the displayed group selected tends to $p/A_1$ in any optimal rounding, as ties outside the group number $o(L)$.

For the value of the optimum, the preceding count of larger fractions is in fact $o(L/\sqrt k)$ by the same two bounds. Since all fractions are below one,
$$
 S_R/L=(R/L)t_y+o(k^{-1/2})=p/\sqrt k+o(k^{-1/2}).
$$
Also $\ell<y<z_0<y+b$ eventually, and $\#\{J\le\ell\}=o(L/\sqrt k)$ by the bound below $y$. Thus $R/L=Q(J>\ell)+o(k^{-1/2})$ and
$$
 Q(\ell<J\le z_0)=(A_1+o(1))/\sqrt k .
$$
This proves the first line of (6). Since $\operatorname{dist}(kc_0-\ell,b\mathbb Z)=y-\ell=\tfrac12\log_2 k+o(1)$, *Tails*, (3), gives $\eta(\ell)\to0$. The geometric comparison in *Tails* proves the second line. Here $\eta(z_0)\to1$ by $Q(E)\to1$ and $z_0-y\to0$.

# Selection and limits

Each geometric comparison above applies to one prescribed setting per step, or simultaneously to a family in the indicated regimes with uniform hypotheses and $\sum\eta(\ell)=o(1)$ as in *Tails*. That result gives at least $2^{n^2/4-O(n^{1.96})}$ choices at each sufficiently large step extending the preceding space while preserving the prescribed orbit. An unrestricted optimum in (1) need not arise from any such space. The calculated gaps concern spaces selected by the stated construction. They do not exclude other spaces with smaller distances.

The same choices retain the degree dichotomy of *Conditioned*. For arbitrary offsets and nonzero coefficients $b_*,c$, specialize the target and intersect the allowed input labels with $u_0+v_0=\operatorname{Tr}(b_*/c^2)$. An empty intersection gives a unit through degree $2(a+1)+1$. Otherwise the earlier affine consequence description through the cap and iterative Boolean degree lower bound $\Omega((n/\log n)^{1/3})$ for a reduced basis hold for every binary basis and monomial order. The sampling claims concern zero offsets and the fixed curve. These results and their dependencies await independent review. $\square$

# Reproducible checks

Run `python3 verify_rounding.py | diff - rounding-checks.txt` from the manuscript directory with Python 3.10 or newer and assertions enabled.

- At sample sizes one through seven the checker uses 249 rational laws, including three marked Poisson laws conditioned on total at most one. Across 163,431 allocations the minimum deficit agrees exactly with (1) and the largest-remainder construction. Of 1,743 law and size combinations, 783 require splitting a tied group. At all fractional breakpoints the script also checks the finite error bound for the replacements leading to (3).
- For odd $b$ between 3 and 33 the script checks $K_b(0)=K_b(1)$ and compares the kernel against the strict sawtooth and a 40-term geometric sum at 2,304 residues to tolerance $10^{-13}$.
- In trace class one take $a=30$ and $k=512,2048,8192,32768$. Set a diagnostic real threshold so that the group at total $k/2+\sqrt{k/2}$ falls $1/k$ bits below $z_0$. Sum the Poisson probabilities relative to the mode through count $k$, check the geometric tail and allow $k/(2s^2)$ for repeated marks. The checker compares group size with the available fraction, allowing for atoms below the group. It also compares the scaled excess and gap calculated without repeats to $A_1-p$ and $p$ respectively.

The last test checks finite reference calculations at a specified phase. It does not construct geometric spaces or certify the asymptotic tuning argument.
