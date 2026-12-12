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
