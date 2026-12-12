# Fixed frequencies at the critical scale

Use *Finite part of the two-phase variance* with the same uniform translations $\eta,\xi$ across blocks and thresholds. For $s>0$ put
$$
 a_s=\epsilon^{-3}\Pr_U(X_{\eta,\xi}(U)\le L_b+s\epsilon),\qquad
 S_s(z)=W_iW_j[s-\alpha z]_+[s+\gamma z]_+ .
$$
Write $c_{p,h}(s)$ for the coefficient of $e(-p\eta+h\xi)$ in $a_s$. We keep the normalization $\epsilon^{-3}$ even when $s\ne1$. In this section $\epsilon\to0$, $\mu=\Lambda\epsilon^2\to\tau\in(0,\infty)$, and the threshold parameters belong to a fixed compact subset of $(0,\infty)$.

**Lemma.** For fixed integers $p,h$ with $h>0$,
$$
 \mu c_{p,h}(s)\overline{c_{p,h}(t)}
 \longrightarrow
 \begin{cases}
 0 & p\ne h\sigma,\\
 \tau\omega_b^2 J_s(h\tau)\overline{J_t(h\tau)} & p=h\sigma ,
 \end{cases}
 \quad
 J_s(x)=\int_{\mathbb R} S_s(z)e(xKz^2/2)\,dz .
$$
The convergence is uniform in the thresholds.

**Proof.** Use (1) of the preceding paper on a fixed chart containing all these supports with a margin. Its validity follows by scaling the single-threshold localization by $s$, using $z=(u-u_b)/\epsilon$ throughout. The rectangle lengths now have $s$ in place of 1 in the limiting positive parts. The amplitude therefore converges uniformly to $\omega_b S_s$ and is uniformly Lipschitz for fixed $p,h$. When $p\ne h\sigma$, the phase derivative in $z$ has size comparable to $\Lambda\epsilon |h\sigma-p|\to\infty$, with bounded second derivative. One integration by parts proves the first case.

Otherwise the linear term of the principal phase vanishes. With $\phi(u)=hg(u)-pf(u)$ the lift estimates give
$$
 \phi(u_b+\epsilon z)-\phi(u_b)
 =h\mu K z^2/2+O_{p,h}(\epsilon\ln\Lambda+\mu\epsilon)
$$
uniformly on the chart. The error tends to zero, and the common factor $e(\phi(u_b))$ cancels in the product. This proves the lemma. $\square$

At rational slope $P/Q$ the resulting candidate correction to a stationary-phase calculation for the full covariance is
$$
 R_\tau(s,t)=2\omega_b^2\sum_{k\ge1}
 \left(\tau\operatorname{Re}\big(J_s(kQ\tau)\overline{J_t(kQ\tau)}\big)
             -\frac{S_s(0)S_t(0)}{KkQ}\right).
$$
This series converges absolutely and continuously for $\tau>0$ and extends continuously by zero at infinity. Indeed the quadratic stationary-phase estimate (9) of *Translated variance* gives
$$
 J_s(x)=e(1/8)S_s(0)/\sqrt{xK}+O(\ln(2+x)/x),\qquad x\ge1 ,
$$
uniformly in $s$. The summands for $kQ\tau\ge1$ are thus $O(\ln(2+kQ\tau)/(kQ\sqrt{kQ\tau}))$, summable uniformly on each $\tau\ge\tau_0>0$ using the boundedness of $\ln(2+x)/x^{1/4}$ for $x\ge1$. The remaining finite terms are continuous by integration. Identifying the full covariance requires separate control of frequencies growing with $1/\epsilon$.
