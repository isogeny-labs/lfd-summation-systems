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
