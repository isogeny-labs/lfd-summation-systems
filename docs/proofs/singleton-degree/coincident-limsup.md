# The two tangent remainders

For $d\ge0$ put
$$
 g_d(x)=(x_+)^{3/2}-d((-x)_+)^{3/2},\qquad
 R_d(a,b)=g_d(b)-g_d(a)-g_d'(a)(b-a).
$$
Given $a<b$ define $L=b-a$ and $u=b/L$. The largest possible value of
$$
 M_d(u)=L^{-3/2}\min\{R_d(a,b),R_d(b,a)\}
$$
depends only on $d$ by homogeneity. We identify its optimizer even when the negative fractional power has a large coefficient.

**Lemma.** The unique maximum is at $u_d\in[3/4,1)$ determined by
$$
 d=\sqrt{\frac{u_d}{1-u_d}}\frac{2u_d-3/2}{2u_d-1/2}.
 \tag{1}
$$
Its value $m_d$ is strictly greater than $1/2$, strictly decreasing in $d$, with $m_0=3\sqrt3/8$ and $m_d\to1/2$ as $d\to\infty$.

**Proof.** For $u\le0$ concavity gives $M_d(u)\le0$. For $u\ge1$ the normalized remainder from the right endpoint equals
$$
 \int_0^1 \frac{3v}{4\sqrt{u-1+v}}\,dv\le1/2 .
$$
For $0\le u\le1$ the normalized remainders from left and right respectively are
$$
 P_d(u)=u^{3/2}-d\sqrt{1-u}(1/2+u),\qquad
 Q_d(u)=\sqrt u(3/2-u)-d(1-u)^{3/2}.
$$
For $u\le1/2$ in this range $P_d(u)\le 2^{-3/2}$. On $[1/2,1)$ it increases strictly. On $[3/4,1)$ the equation $P_d=Q_d$ is exactly (1), whose right side increases continuously from zero to infinity as both factors increase. At the unique solution substitution gives
$$
 Q_d'(u_d)=-\frac{3}{8\sqrt{u_d}(2u_d-1/2)}<0 .
$$
Since $Q_d'(u)=3/(4\sqrt u)-3\sqrt u/2+3d\sqrt{1-u}/2$ decreases strictly, $Q_d$ decreases from there to $Q_d(1)=1/2$. Thus the common value is above $1/2$. To the left of the crossing use the bound by $P_d$, and to the right the bound by $Q_d$. This proves uniqueness.

At every $u\in[3/4,1)$ both functions decrease strictly as $d$ increases. Comparing at the optimizer for the larger parameter proves strict decrease of $m_d$. Equation (1) gives $u_d\to1$, and the bound $m_d\le Q_0(u_d)$ proves the limit. Substitution gives the stated initial value. $\square$
