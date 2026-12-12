# Quantitative outer-scale convergence

Use $F_b$ and $P$ of *Distribution*, $\Lambda=\lambda_0 b^N$, $U$ with density $1/(u\ln b)$ on $[1,b]$, and uniform independent phases $V_i$ independent of $U$. Put $Y_b=P(U,V)$. The discrepancy in question is
$$
 \Delta_b(\Lambda)=\sup_{J,z}
 \left|\Pr(U\in J,F_b(\Lambda U)\le z)-\Pr(U\in J,Y_b\le z)\right|,
$$
where $J$ ranges over intervals in $[1,b]$. These are joint probabilities, without division by $\Pr(U\in J)$.

**Theorem.** For both $b=2,4$, as $N$ tends to infinity with $\lambda_0>0$ fixed,
$$
 \Delta_b(\Lambda)=\Theta(\Lambda^{-1/2}).
$$
For the lower bound it suffices to use one fixed interior threshold per law and scale intervals of length $O(\Lambda^{-1/2})$. For the ordinary Kolmogorov distance we obtain the upper bound only. The lower bound is local in the scale variable and does not control cancellation over the entire block.

The phase model has a deterministic uniform error of order at most $(\ln\Lambda)^2/\Lambda$. The larger joint error comes from integrating over scale. We give the oscillatory estimate first, then control the finite Poisson cutoffs and prove upper and lower bounds for the probabilities.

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

# Uniform Poisson approximation

Set $T=e^{\Lambda u}$ and let $Z_\Lambda(u)=P(u,\boldsymbol\phi(u))$, using the ten levels of *Distribution* and arbitrary phases at absent coordinates. The phases used on the strip are
$$
 \phi_i=\lambda\rho_i+
 \frac{-\tfrac12\ln(2\pi\lambda\rho_i)-\ln(1-\rho_i/2)}{\ln\rho_i},
 \qquad \lambda=\Lambda b^i .
$$
By the exterior bound in *Density* we may clip to $a=0.21688$ outside the strip $1.07<\rho_i<1.19$ without changing the maximum. We claim
$$
 \sup_{1\le u\le b}|F_b(\Lambda u)-Z_\Lambda(u)|
 =O((\ln\Lambda)^2/\Lambda). \tag{2}
$$

## Accuracy at a single cutoff

Let $m$ be a finite breakpoint for mean $\lambda$, $s_m=\sum_{j=0}^m 2^j\pi_j$ with $\pi_j$ the Poisson probabilities, $x=Ts_m/2^m$ and $q=m/(2\lambda)$. For $q$ on a compact subinterval of $(1/2,1)$ and $x$ on a compact subinterval of $(0,\infty)$, the scaled gap in (2) of *Large Pool* is
$$
 G(q,x)+O(1/m)
$$
uniformly. Here are details controlling the infinite lists. Before normalization the backward weights relative to the last group are
$$
 q^j\prod_{h=0}^{j-1}(1-h/m),\qquad 0\le j\le m .
$$
Their differences from $q^j$ are bounded by $q^j j(j-1)/(2m)$, also for $j>m$ with zero extension. Thus normalization changes the geometric approximation by $O(1/m)$ in absolute sum, and $2^m\pi_m/s_m=1-q+O(1/m)$. For the forward capacities the corresponding product multiplying $q^{-l}$ is $\prod_{h=1}^l(1+h/m)^{-1}$. Its loss from one is at most $l(l+1)/(2m)$. The extra factor $1-e^{-x2^{-l}}\le x2^{-l}$ makes the absolute errors summable with sum $O(1/m)$ since $2q$ stays above one by a fixed margin.

The initial loss and residual budget are bounded linear functionals of the backward weights at fixed $x$. Changing the residual budget and the capacity list by total absolute error $\epsilon$ changes the optimal replacement value by at most $\epsilon$, by clipping feasible allocations in both directions. This proves the claim including exact fills. The same summability, with an extra polynomial factor for derivatives, makes $G$ Lipschitz on these compact boxes, as in *Density*.

For a strip root $\rho=\rho_i(u)$ and $m=\lambda\rho+O(\ln\lambda)$, Stirling's formula with remainder now gives
$$
 \begin{aligned}
 \ln x
 &=\Lambda u-\lambda I(m/\lambda)-\tfrac12\ln(2\pi m)
       -\ln(1-q)+O(1/m)\\
 &=(\phi_i-m)\ln\rho+O((\ln\lambda)^2/\lambda).
 \end{aligned}
$$
The second line uses $I'(\rho)=\ln\rho$ and bounded second derivative. In particular for bounded $m-\phi_i$ the scaled gap differs from $G(\rho/2,\rho^{\phi_i-m})$ by $O((\ln\Lambda)^2/\Lambda)$.

## Passing to maxima

The deterministic phase maximum is at least $L_b>a$ for every $u$ by *Distribution*. Its realizing grid point has bounded integer offset from $\phi_i$ by the fixed strip and vertical range. Thus the preceding estimate gives the lower bound in (2), using admissibility of the mean $\Lambda b^i$ for the original recursion.

For the reverse inequality fix any threshold strictly between $a$ and $L_b$. Eventually it suffices to inspect breakpoints above this threshold. Uniformly for those breakpoints the mean is $\Lambda b^i$ with $1\le i\le10$, the root is present in the strip, $m/\lambda$ lies in a fixed compact subinterval of $(1,2)$, and $x$ stays in a fixed compact subinterval of $(0,\infty)$. To see this, any violating sequence has a subsequence with converging $u$, extended ratio and extended $x$ (or an infinite cutoff). The escape cases of *Large Pool* and *Recursion* exclude bounded means, infinite cutoffs, limiting ratios zero or at least two, and $x$ tending to zero or infinity. The remaining limiting value is $G$ and exceeds $a$, so *Density* places its arguments strictly inside the rectangle $[0.535,0.595]\times[0.278,0.345]$. Stirling then forces $\Lambda u/\lambda$ to converge to the positive rate at this ratio. The exponent $i$ stabilizes after extraction and the corresponding positive-side root is interior, as in *Recursion*. These conclusions contradict a violation, taking compact bounds slightly larger than the rectangle in the indicated variables.

The first line for $\ln x$ and the lower bound for $I'$ on the intervening compact strip now give $|m-\lambda\rho_i|=O(\ln\lambda)$ uniformly. The second line then gives bounded $m-\phi_i$. Each such breakpoint is bounded by the deterministic maximum plus the error in (2). Taking the supremum proves (2) without requiring a rate for the preliminary compactness exclusion.
