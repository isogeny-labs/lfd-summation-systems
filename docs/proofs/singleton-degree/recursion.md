# The discrete means prevent convergence

Use the original field recursion of *Masks*. Fix trace class $\tau\in\{0,1\}$ and finite offset $w_0$. By *Attainable*, (1), the allowable limiting Poisson means form
$$
 \{0\}\cup\{\lambda_0 b^n:n\in\mathbb Z\},\qquad
 b=2^{1+\tau},
$$
where $\lambda_0$ is any positive member of the progression. The letter $b$ here denotes the progression ratio. Every real phase is allowed. Write $A=\sqrt2\varphi(w_0)$, $p=1-\Phi(w_0)$, $T=\beta A/p=e^t$. Let
$$
 F_b(t)=\beta M_\tau/p
$$
for the worst limiting scaled gap at this multiplier, with the critical limit taken first.

**Proposition.** The cluster set as $t\to\infty$ is a closed interval with upper endpoint $C_*$ from *Maximizer* and strictly smaller lower endpoint.

**Proof.** By *Large Pool* the quantity is the supremum of $T(U(s)-P_T(s))$ over the indicated means and unrestricted breakpoints $s=s_m$. The function is continuous in $t$. Indeed for fixed mean and budget the change of the pooled value is at most the sum of absolute changes in the caps, by clipping an optimal allocation. The caps $\pi_i(1-\exp(-e^ts/2^i))$ have derivatives bounded by $\pi_i/e$ in absolute value. Since the unscaled gap is in $[0,1]$, multiplication by $e^t$ preserves a common Lipschitz bound on compact intervals, which passes to the supremum. Also $0\le F_b\le1/e$ by the retained allocation bound in *Attainable*. The intersection of the closures of the continuous images of successive half-lines is therefore a compact interval.

Let $(q_*,x_*)$ be the unique maximizer of $G$ and put $\rho_*=2q_*>1$. Take $\lambda=\lambda_0 b^N$ with $N\to\infty$, $m$ nearest to $\rho_*\lambda$ and $T=x_*2^m/s_m$. Then $q=m/(2\lambda)\to q_*$ and $Ts_m/2^m=x_*$. The budget fraction $2^m\pi_m/s_m$ tends to $1-q_*$ by *Large Pool*. Since $\pi_m\to0$, $T\to\infty$. The moving cutoff result gives a scaled gap tending to $C_*$. The adjustable upper bound proves equality of the upper endpoints.

Conversely, suppose $F_b(t)\to C_*$ on a sequence tending to infinity. Choose maximizing breakpoints there. The escape analysis of *Large Pool* and uniqueness from *Maximizer* force $\lambda\to\infty$, $m/\lambda\to\rho_*$ and $Ts_m/2^m\to x_*$. Indeed every subsequence admits a further one with those limits. From $2^m\pi_m/s_m\to1-q_*$ and Stirling's formula,
$$
 t/\lambda\to I(\rho_*),\qquad I(\rho)=1-\rho+\rho\ln\rho .
$$
Choose instead $t=\lambda_0 b^N u$ for fixed $1<u<b$ with $u\notin I(\rho_*)b^{\mathbb Z}$. For every admissible positive mean, $t/\lambda$ lies in $u b^{\mathbb Z}$, which has no positive accumulation point and excludes $I(\rho_*)>0$. No subsequence on this scale can attain $C_*$. This proves strict separation. $\square$
