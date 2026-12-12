# Quantitative outer-scale convergence

Use $F_b$ and $P$ of *Distribution*, $\Lambda=\lambda_0 b^N$, $U$ with density $1/(u\ln b)$ on $[1,b]$, and uniform independent phases $V_i$ independent of $U$. Put $Y_b=P(U,V)$. The discrepancy in question is
$$
 \Delta_b(\Lambda)=\sup_{J,z}
 \left|\Pr(U\in J,F_b(\Lambda U)\le z)-\Pr(U\in J,Y_b\le z)\right|,
$$
where $J$ ranges over intervals in $[1,b]$. These are joint probabilities, without division by $\Pr(U\in J)$.

## Uniform cancellation for two deterministic phases

Let $\rho_i$ solve $I(\rho_i)=ub^{-i}$ on $1.07\le\rho_i\le1.19$, for one or two distinct indices from *Distribution*. Write $\phi_i$ for the real lift in (3) of *Recursion*. On each common interval,
$$
 \phi_i=\Lambda h_i+O_{C^2}(\ln\Lambda),\qquad h_i=b^i\rho_i.
$$
This follows directly from the phase formula since all logarithmic denominators are bounded away from zero. Differentiating the rate relation gives
$$
 h_i'=\frac1{\ln\rho_i},\qquad
 \frac{h_i''}{h_i'}=-\frac{D(\ln\rho_i)}{u},\qquad
 D(s)=\frac{e^{-s}-1+s}{s^2}=\int_0^1(1-v)e^{-sv}\,dv .
$$
Thus $D$ is strictly decreasing. The matrix with rows $(h_i')_i$ and $(h_i'')_i$ is nonsingular for two indices, since their roots differ. Compactness over the finitely many closed intervals gives a uniform lower bound on its least singular value. With one index the first derivative alone suffices.

**Lemma.** There are constants $\eta,C>0$ such that for all sufficiently large $\Lambda$, on any subinterval $J$ of the common interval, let $\psi_i$ be twice continuously differentiable with $|\psi_i'|+|\psi_i''|\le\eta\Lambda$. For every nonzero integral frequency vector $m$ in these one or two coordinates,
$$
 \left|\int_J\exp\left(2\pi\mathrm i\sum_i m_i(\phi_i-\psi_i)\right)\frac{du}{u\ln b}\right|
 \le C(\Lambda\|m\|_\infty)^{-1/2}. \tag{1}
$$

**Proof.** Normalize the phase by $\Lambda\|m\|_\infty$. For its leading part one of the first two derivatives is bounded away from zero at each point, uniformly in the normalized frequency. By uniform continuity of the finitely many leading derivatives a fixed fine partition suffices for this choice to hold throughout each piece, with half the lower bound. Small enough $\eta$ and large enough $\Lambda$ preserve it. The normalized second derivative is uniformly bounded above in magnitude. On first derivative pieces integration by parts gives $O((\Lambda\|m\|_\infty)^{-1})$ without monotonicity. On second derivative pieces the second derivative test gives (1), also with the smooth weight by partial summation. Summing over the bounded number of pieces proves the lemma. $\square$

For two nonzero frequencies the associated interval Fourier coefficients supply the factors $1/|m_i|$. The bound in (1) is then absolutely summable, since the sum of $(|m_1m_2|)^{-1}$ on $\|m\|_\infty=k$ is $O(\log(2k)/k)$. Applications to moving intervals still require control of endpoint derivatives, the active levels and the terms with a zero frequency.
