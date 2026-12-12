# Smooth local statistics with both translations fixed

Use *Shrinking lower tail* with $\Lambda=\lambda_0 b^N$, $b=2,4$, and put
$$
 \epsilon=\Lambda^{-1/3},\quad R=1/\epsilon,\quad
 M=\Lambda\epsilon=R^2,\quad \mu=\Lambda\epsilon^2=R .
$$
Use unshifted lifts $f,g$ at the two active levels and add prescribed translations $\eta,\xi$, which may vary with the block. With signed circle representatives write
$$
 Z(u)=\epsilon^{-1}(u-u_b,\langle f(u)+\eta\rangle,
                         \langle g(u)+\xi\rangle).
$$
For a real smooth compactly supported test function $P(z,v,w)$ define
$$
 I(P)=\epsilon^{-3}\int_1^b P(Z(u))\,\omega(u)\,du,\qquad
 \omega(u)=1/(u\ln b).
$$
Only the local chart near $u_b$ is needed. Let $e(t)=\exp(2\pi\mathrm i t)$, $\sigma=V_j/V_i$ and
$$
 L(a)=g(u_a)-a f(u_a),\qquad g'(u_a)/f'(u_a)=a
$$
for $a$ near $\sigma$. This is the exact action in *One-shift covariance at growing scales*.

**Lemma.** Put $D=V_i/K$, $\omega_b=\omega(u_b)$ with $K=h_j''(u_b)-\sigma h_i''(u_b)>0$ as in *Critical covariance*. For $x>0$ set
$$
 W(x,y)=\frac{\omega_b}{\sqrt{Kx}}
 \int_{\mathbb R^2}P(Dy/x,v,w)e(x(\sigma v-w))\,dv\,dw .
$$
For fixed $0<\delta<1<T$ and sufficiently large fixed $C$ depending on the support,
$$
 \begin{aligned}
 I(P)={}&\omega_b\int_{\mathbb R^3}P+
 \frac{2}{R}\operatorname{Re}
 \sum_{\substack{\delta R<h\le TR\\ |p-\sigma h|\le Ch/R}}
 W(h/R,p-\sigma h)\\
 &\hspace{16mm}\cdot e\big(h L(p/h)+h\xi-p\eta+1/8\big)
 +O_P(\sqrt\delta+T^{-2})+o_{P,\delta,T}(1).
 \end{aligned} \tag{1}
$$
The errors are uniform in both translations.

**Proof.** In the local scale variable $z=(u-u_b)/\epsilon$, periodize the test in its two phase coordinates. For large $R$ only the signed representatives can meet the support. After cancelling the Jacobians the contribution of $(p,h)$ is
$$
 e(h\xi-p\eta)\int e(hg(u)-pf(u))A_{p,h}(z)\,dz,\qquad
 A_{p,h}(z)=\omega(u)\int P(z,v,w)e((pv-hw)/R)\,dv\,dw.
$$
This expansion converges absolutely for each block, and the amplitude with any fixed number of $z$ derivatives is $O_{P,n}((1+(|p|+|h|)/R)^{-n})$ for every fixed $n$ by integration by parts. The zero mode gives the stated volume up to $O_P(1/R)$. Use conjugacy for $h<0$.

Outside the indicated slope band for $h\ge1$, $d=|p-\sigma h|>Ch/R$. The derivative in $z$ of $hg-pf$ has magnitude $\gg Md$ since $g'/f'=\sigma+O(1/R)$ on the chart. The next two derivatives are $O(Md)$ by $h/R<d/C$ and the lift estimates. Integrating twice by parts gives $O_P((Md)^{-2})$. The sum over $p$ of $d^{-2}$ outside the band is $O(1+(R/h)^2)$, and we retain an additional amplitude factor $(1+h/R)^{-2}$. Hence the full cost is $O_P(R^2/M^2)=o(1)$. For $h=0$, $p\ne0$ the same argument gives $O_P(M^{-2})$ in total.

Inside the band the second derivative in $z$ is comparable to $h\mu$ by the positive curvature. The integral second derivative bound gives $O_{P,n}((hR)^{-1/2}(1+h/R)^{-n})$ by splitting at first derivative of magnitude $\sqrt{hR}$ and integrating by parts outside. There are $O(1+h/R)$ terms per $h$. Thus the two tails cost $O_P(\sqrt\delta+T^{-2})$ using $n=4$.

On the remaining strip the stationary point in an extended chart lies at $z=D(p-\sigma h)/(h/R)+O_P(\epsilon\ln(2/\epsilon))$ with curvature after division by $h\mu$ equal to $K+O_P(\epsilon)$. Apply the stationary estimate (9) of *Translated variance* with parameter $h\mu\asymp_{\delta,T}R^2$. Inside the amplitude we can replace $p/R$ by $\sigma h/R$ with error $O_{P,T}(1/R)$. The resulting term is the one in (1) with additive error $o_{P,\delta,T}(1/R)$, including stationary points outside the support by smooth zero extension. Summing $O_{\delta,T,P}(R)$ terms proves the lemma. $\square$

# Removing the noncentral frequencies

Consider the compact strip in (1). Put $x=h/R$, $y=p-\sigma h$ and
$$
 \mathcal L_R=\{(h/R,p-\sigma h):h,p\in\mathbb Z\},\qquad
 \Phi(x,y)=R xL(\sigma+y/(Rx)).
$$
The translation part $h\xi-p\eta$ is affine in these coordinates. The weight $W$ is continuous and vanishes outside $|y|\le Cx$ on this strip, increasing $C$ if necessary. We may take a full fixed rectangle and approximate the weight by constants on subrectangles. The normalized count is bounded since there are only $O_T(1)$ possible $p$ per $h$.

**Claim.** For irrational $\sigma$ the entire sum in (1) with its prefactor tends uniformly to zero at fixed cutoffs. For rational $\sigma$ this holds after removing the points with $y=0$.

**Proof.** Take a primitive step $(d/R,m-\sigma d)=\lambda(u,v)$, where $d\ge1$, $u^2+v^2=1$ and
$$
 R^{-1}\le\lambda\ll R^{-1/2}.
$$
For irrational slope use Dirichlet approximation up to $\lfloor\sqrt R\rfloor$ and remove common factors. For rational slope $\sigma=P_0/Q$ in lowest terms use the horizontal step $(Q/R,0)$. On each line in this direction $Z_0=vx-uy$ is constant. In the irrational case remove lines with $|Z_0|<\kappa$ for a small fixed $\kappa>0$. Since the covolume is $1/R$, adjacent lines have spacing $1/(R\lambda)$ by primitivity. Thus $O(1+\kappa R\lambda)$ removed lines each have $O(1/\lambda)$ points, at a normalized cost $O(1/(R\lambda)+\kappa)$. We have $R\lambda\to\infty$ since otherwise a bounded positive denominator $d$ would give $\|d\sigma\|\to0$ along a subsequence. In the rational case retain all lines except $y=0$. On the retained ones $|Z_0|\ge1/Q$.

Write $\partial=u\partial_x+v\partial_y$. By the local inverse bounds of *One-shift covariance at growing scales*, $L^{(j)}(a)=O_j(\Lambda)$ for $2\le j\le5$ on a fixed neighborhood of $\sigma$, and
$$
 L''(a)/\Lambda\to -1/A,\qquad A=K/V_i^2>0
$$
uniformly for $a=\sigma+O(1/R)$. Indeed $L'(a)=-f(u_a)$ and the second derivative is the negative reciprocal curvature of $g\circ f^{-1}$ at $f(u_a)$. The phase itself must be retained because its absolute Taylor remainder need not be small.

We compute derivatives along a line exactly. For $a=\sigma+y/(Rx)$ the argument of $L$ at $(x+ut,y+vt)$ is
$$
 a+\frac{Z_0 t}{Rx^2(1+ut/x)} .
$$
Multiplication by $R(x+ut)$ makes the constant and first Taylor terms affine in $t$. Extracting the fifth coefficient gives
$$
 \partial^5\Phi
 =5! R x\sum_{j=2}^5\frac{L^{(j)}(a)}{j!}
 \left(\frac{Z_0}{Rx^2}\right)^j
 \binom{1-j}{5-j}(u/x)^{5-j}.
$$
The $j=2$ term is $-60 L''(a)Z_0^2 u^3/(R x^6)$. Relative to it the other terms are $O((Ru)^{2-j})$, uniformly on the retained lines. Here $1/(Ru)=\lambda/d\le\lambda$ even for nearly vertical steps. Therefore the absolute fifth derivative in integer step units, including the affine translation, is comparable to
$$
 B_R=R^2\lambda^5 u^3
$$
on each retained line. On intervals of length $O(N_0)$ with $N_0=1/\lambda$, we have
$$
 B_R\ll R^{-1/2},\qquad N_0^5 B_R=R^2 u^3
 \ge 1/(R\lambda^3)\gg R^{1/2}.
$$
The fixed fifth derivative test in Section 2 of *One-shift covariance at growing scales* gives $o(N_0)$ uniformly, including shorter intersections with any fixed subrectangle. The number of lines meeting the rectangle is $O(1+R\lambda)$. Summation and division by $R$ give $o(1)$ on the retained lines. Send $\kappa\downarrow0$ in the irrational case. This proves the claim without any condition on the quality of rational approximation. $\square$

# The central line and its sign

For $\sigma=P_0/Q$ define the exact phase and its scaled signed distance by
$$
 \theta=L(\sigma)+\xi-\sigma\eta,\qquad
 \zeta=\frac{R}{Q}\langle Q\theta\rangle ,
 \qquad \langle t\rangle\in[-1/2,1/2).
 \tag{2}
$$
Integer choices of lifts do not change $\zeta$. Write $t_+^{-1/2}$ for $t^{-1/2}$ when $t>0$ and zero otherwise.

**Theorem 1.** For every fixed real smooth compactly supported $P$,
$$
 I(P)=\omega_b\int_{\mathbb R^3}P+
 \begin{cases}
 0&\sigma\ \text{irrational},\\
 \displaystyle\frac{\omega_b}{Q}\sqrt{\frac2K}
  \int_{\mathbb R^2} P(0,v,w)(w-\sigma v-\zeta)_+^{-1/2}\,dv\,dw
     &\sigma=P_0/Q
 \end{cases}
 +o(1) . \tag{3}
$$
The error is uniform in both translations. In particular the additional measure is positive and supported on $z=0$.

**Proof.** The irrational case follows by taking the two cutoffs to their limits in (1) after the claim. In the rational case $y=0$ means $Q\mid h$ and $p=\sigma h$. On this progression $e(h\theta)=e((h/R)\zeta)$. At fixed cutoffs the central part in (1) is
$$
 \frac2Q\operatorname{Re}\int_\delta^T
 W(x,0)e(x\zeta+1/8)\,dx+o(1)
$$
uniformly in $\zeta$. For bounded $\zeta$ this is Riemann summation with mesh $Q/R$. For $|\zeta|\to\infty$ the integral vanishes by integration by parts. The normalized sum also vanishes by partial summation, since the geometric sums have magnitude $O(R/(Q|\zeta|))$ for $0<|Q\zeta/R|\le1/2$. These two cases prove uniformity by subsequences. The integral extends to the full half-line with uniformly small tails by the rapid decay of the section transform and integrability of $x^{-1/2}$ at zero.

To evaluate the real part, insert a factor $\exp(-2\pi a x)$ for $a>0$. For $t=w-\sigma v-\zeta$ the scalar integral is
$$
 2\operatorname{Re}\int_0^\infty x^{-1/2}
 e(1/8-xt)\exp(-2\pi a x)\,dx
 =\sqrt2\operatorname{Re}\left(e(1/8)(a+\mathrm i t)^{-1/2}\right)
$$
by the gamma integral with the principal square root. At $t>0$ it tends to $\sqrt2\,t^{-1/2}$, at $t<0$ to zero. Its absolute value is at most $\sqrt2\,|t|^{-1/2}$ off zero, locally integrable in the section variables. Fubini for $a>0$ and dominated convergence as $a\downarrow0$ now give (3), since the undamped integral with the section transform already converges absolutely. This calculation is an identity at each $\zeta$, so the uniform error above is unchanged. $\square$
