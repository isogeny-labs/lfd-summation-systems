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

# Joint expansion

Let $b=2,4$, $\Lambda=\lambda_0 b^N$, $\epsilon\to0$ and $\mu=\Lambda\epsilon^2\ge\mu_0>0$. Fix $r\ge1$ bounding all thresholds in the compact set. All error estimates below are uniform on this set and for this full range of $\mu$. The scale $U$ has density $\omega(u)=1/(u\ln b)$ on $[1,b]$. The covariance is over independent uniform $\eta,\xi$ on the circle added at levels $i,j$ respectively. All other translations are prescribed independently of the two shifts.

Write $D=V_i/K$, $B_0=2\omega_b^2/K$ as in *Finite part*. The limiting section $P_s(z)$ is empty outside $I_s=[-s/\gamma,s/\alpha]$. On $I_s$ it is the product of the intervals
$$
 V_s(z)=(s-\alpha z)[-1/B_i,1/A_i],\qquad
 W_s(z)=(s+\gamma z)[-1/B_j,1/A_j].
$$
Here the argument distinguishes these intervals from the constants $V_i,W_i,W_j$. Define
$$
 \begin{aligned}
 H_s(x,z)&=\int_{P_s(z)} e(x(\sigma v-w))\,dv\,dw,\\
 F_{st}(x,z)&=\operatorname{Re}(H_s(x,z)\overline{H_t(x,z)}),\qquad
 G_{st}(z)=S_s(z)S_t(z).
 \end{aligned}
$$
The interval centers matter when $s\ne t$. The product of absolute values would discard their relative phase. Uniformly, $F_{st}=G_{st}+O(x^2)$ near zero by the cosine expansion, and $F_{st}\ll\min(1,x^{-4})$ by the interval transforms.

Use the exceptional fraction of *Finite part* at gap $r\epsilon$, equivalently the unique reduced $P/Q$ if present with
$$
 Q<1/(16\sqrt{r\epsilon}),\qquad
 P/Q\in\operatorname{range}_{|z|\le20000r}(g'/f')+[-r\epsilon,r\epsilon].
$$
The range including the enlargement has length at most $226r\epsilon$ eventually, by the same strict curvature margins since $\ln\Lambda/\Lambda=o(\epsilon)$ here. Put
$$
 z_{p,h}=D(p/h-\sigma)/\epsilon,\qquad
 E_{st}=B_0 G_{st}(z_{P,Q})\frac{\ln(1/(Q\epsilon))}{Q}
$$
with zero term if absent. The logarithm uses the common reference gap $\epsilon$. Enlarging $r$ by a fixed factor changes $E_{st}$ by $o(1)$ at most. Indeed any direction with nonzero product is in both enlarged ranges by the derivative expansion below. A changed cutoff can only affect a contributing denominator of order $\epsilon^{-1/2}$.

**Theorem 1.** For irrational $\sigma$, including arbitrarily good rational approximations,
$$
 \mu\operatorname{Cov}(a_s,a_t)=E_{st}+C_\infty(s,t)+o(1),\qquad
 C_\infty(s,t)=\frac{B_0}{D}\int_0^\infty\int_{\mathbb R}F_{st}(x,z)\,dz\,dx . \tag{1}
$$
For rational $\sigma=P/Q$ in lowest terms,
$$
 \mu\operatorname{Cov}(a_s,a_t)=E_{st}+C_Q(s,t)+R_\mu(s,t)+o(1), \tag{2}
$$
where $R$ is the series of Section 1 and
$$
 \begin{aligned}
 C_Q(s,t)=\frac{B_0}{Q}\bigg(&\gamma_{\rm E}G_{st}(0)
 +\int_0^\infty(F_{st}(x,0)-G_{st}(0)\mathbf1_{x\le1})\frac{dx}{x}\\
 &+\int_0^\infty\sum_{m\ne0}F_{st}\left(x,\frac{Dm}{Qx}\right)\frac{dx}{x}\bigg).
 \end{aligned} \tag{3}
$$
Here $\gamma_{\rm E}$ is Euler's constant. All integrals are absolutely convergent. If $\mu\to\tau\in(0,\infty]$, the finite part tends uniformly to the stated continuous kernel with $R_\tau$ in (2), including $R_\infty=0$. For the raw joint moment, add $\mathbb E a_s\,\mathbb E a_t$ to the covariance. The exact means are the zero modes and satisfy $\mathbb E a_s=c_b s^3+O(\epsilon)$ by integrating the exact sections, with $c_b=\omega_b\int S_1(z)\,dz$. When scaling by unbounded $\mu$ the exact centering should be retained.

## Proof of the frequency reduction

The modes at $h=0$, excluding the constant, contribute $O(1/\Lambda)$ after scaling by $\mu$. Those with $|h|>T/\epsilon$, $T$ sufficiently large, contribute $O(T^{-2})$. These are the Section 1 bounds of *Finite part* applied by Cauchy–Schwarz. For clarity on their uniformity, the exact high frequency estimate of *Translated variance* uses monotonicity of the endpoint maps, curvature comparable to $1/\Lambda$, and $O(1+\Lambda s\epsilon)$ crossings. Each persists for $\mu\ge\mu_0$ because $\Lambda\epsilon\to\infty$ uniformly. With $M=\Lambda\epsilon$, integration by parts at the endpoints and the second derivative bound there still give
$$
 M|\widehat a_s(h;\eta)|\ll (h\epsilon)^{-2}
 (1+M\sqrt{h/\Lambda}+\sqrt{\Lambda/h})
$$
for the coefficient in $\xi$ alone, absorbing bounded powers of $s$ and $1/s$. Squaring, applying Parseval in $\eta$ and summing gives the asserted tail. The $h=0$ estimate uses the same bounded variation argument as before. It also shows that replacing covariance by the average over $\eta$ of the conditional covariances changes the scaled result by $o(1)$.

We claim the scaled covariance equals
$$
 B_0\sum_{h\ge1}\frac1h\sum_{p\in\mathbb Z} F_{st}(\epsilon h,z_{p,h})
 +\mathbf1_{\sigma\ \mathrm{rational}}R_\mu(s,t)+o(1), \tag{4}
$$
where the correction is omitted entirely in the irrational case. The sum above $T/\epsilon$ is $O(T^{-3})$ since at most $O(1+\epsilon h)$ indices contribute. For $h\le T/\epsilon$ use the near band $|p-\sigma h|\le C\epsilon h$ of *Finite part* with $C$ enlarged to cover the common chart with room. There
$$
 g'/f'=\sigma+\epsilon z/D+O(\epsilon^2+\ln\Lambda/\Lambda).
$$
Outside the band integration by parts gives $|c_{p,h}(s)|\ll1/(M|p-\sigma h|)$. For $h>L$ its scaled squared sum through $T/\epsilon$ is
$$
 \ll T/M+1/(\mu L),
$$
by summing the inverse squared distances. For each fixed $h\le L$, the off-band distances stay bounded away from zero for small $\epsilon$, since an exact resonance is inside the band. Their scaled contribution is $O_L(1/\Lambda)$. Thus the outer modes disappear as $\epsilon\to0$ and then $L\to\infty$. This split avoids an error of order $1/\mu$ at critical scaling.

In the band, use the same stationary phase for both thresholds at frequency $h\mu\ge1$. The stationary point depends only on $(p,h)$ and the lifts. It is $z_{p,h}+O(\epsilon\ln(2/\epsilon))$ in an extended chart, with normalized curvature $K+O(\epsilon)$. The estimates of *Finite part*, Section 3, hold since $\ln\Lambda/(\Lambda\epsilon)=O_{\mu_0}(\epsilon\ln(2/\epsilon))$. The two amplitudes have uniformly Lipschitz zero extensions with values $\omega_b H_s(\epsilon h,z_{p,h})+O_T(\epsilon\ln(2/\epsilon))$ and the corresponding expression for $t$. The oscillatory factors cancel. Consequently
$$
 2\mu\operatorname{Re}(c_{p,h}(s)\overline{c_{p,h}(t)})
 =\frac{B_0}{h} F_{st}(\epsilon h,z_{p,h})
 +O_T\left(\frac{\epsilon\ln(2/\epsilon)}h+
             \frac{\ln(2+h\mu)}{h\sqrt{h\mu}}\right).
$$
There are $O_T(1)$ pairs per $h$. For $h>L\ge1/\mu_0$ the first error sums to $o_T(1)$ and the second to $O_{T,\mu_0}(L^{-1/4})$. For fixed $h\le L$ only exact resonances eventually lie in the band. On bounded $\mu$ intervals the proof in Section 1 applies uniformly with $\tau$ replaced by $\mu$ in the approximation. Subtracting the corresponding lattice term gives precisely the summand of $R_\mu$ up to $o(1)$. For $\mu\to\infty$ the difference and that summand both vanish by stationary phase. Together these bounds are uniform for $\mu\ge\mu_0$ by subsequence extraction. Use the uniform series tail from Section 1, then let $L$ and finally $T$ grow. This proves (4).

## Passage from the sum to the kernels

For irrational $\sigma$ restrict first to $\delta<\epsilon h\le T$. The continuous periodic functions
$$
 (x,y)\longmapsto x^{-1}\sum_p F_{st}(x,D(p-y)/x)
$$
on this strip form a compact family in the uniform norm by joint continuity and compact threshold ranges. Averaging at $(\epsilon h,\sigma h)$ with weight $\epsilon$ therefore gives the integral over $x$ and one period in $y$, uniformly by a finite net and the geometric-sum argument of *Finite part*. Unfolding yields (1) restricted to the strip. This averages frequency indices within each block.

For $\epsilon h\le\delta$, reduced denominators in $[A,2A)$ with $A\ge1/(16\sqrt{r\epsilon})$ give at most $O(\epsilon A^2)$ relevant fractions by separation. Each costs $O((1+\ln(\delta/(\epsilon A)))/A)$ from multiples for $A\le\delta/\epsilon$. Dyadic summation gives $O(\delta)$. For the one smaller direction the expansion at zero and harmonic summation give its contribution including $B_0$ as
$$
 E_{st}+\frac{B_0G_{st}(z_{P,Q})}{Q}(\ln\delta+\gamma_{\rm E})
             +O(\delta^2/Q+\epsilon/\delta).
$$
Here $Q\epsilon\to0$, and $Q\to\infty$ along occurrences by irrationality. This proves (1) after $\delta\downarrow0$ and $T\to\infty$.

For rational $\sigma$, eventually the selected direction is $\sigma$ itself. Write $m=Qp-Ph$. On $m=0$ subtract the constant $G_{st}(0)$ for $x\le1$ before summing on mesh $Q\epsilon$. The removed harmonic sum gives $E_{st}$ and the Euler term. The remaining integrand is $O(x)$ at zero after division by $x$. Each $m\ne0$ determines one residue class of $h$ modulo $Q$, and contributes only for $x\ge D|m|/(Q\max_{z\in I_r}|z|)$. There are finitely many classes counted with their $m$ on a bounded strip and $O_Q(1+x)$ terms at large $x$, each $O(x^{-4})$. The Riemann sums thus give (3) with uniform tails as in (4), using joint continuity away from the fixed cutoff at 1. This also proves continuity of the integral formulas. $\square$
