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

## Explicit constants and stability

Put $v=\sqrt{u_d/(1-u_d)}$. Then $v\ge\sqrt3$ and
$$
 d=\frac{v(v^2-3)}{3v^2-1},\qquad
 m_d=\frac{3v\sqrt{1+v^2}}{2(3v^2-1)},\qquad
 \Gamma(d)=4m_d^2=\frac{9v^2(1+v^2)}{(3v^2-1)^2}.
 \tag{2}
$$
The first two identities follow from (1) and $m_d=Q_d(u_d)$. In particular $d'(v)=3(v^2+1)^2/(3v^2-1)^2$ and $\Gamma$ is analytic at every finite $d\ge0$, decreasing from $27/16$ to the limiting value $1$. Define
$$
 S(d)=\frac{3v}{3v^2-1},\qquad T(d)=\frac{3v^2}{3v^2-1}.
 \tag{3}
$$
Then $(1-u_d)\Gamma(d)=S(d)^2$ and $u_d\Gamma(d)=T(d)^2$.

For every finite $D_0\ge0$ there is $c_0>0$ such that
$$
 m_d-M_d(u)\ge c_0\min(1,|u-u_d|)
 \qquad(0\le d\le D_0,\ u\in\mathbb R).
 \tag{4}
$$
In fact on $[1/2,u_d]$ use $M_d\le P_d$ and $P_d'\ge3/(2\sqrt2)$, since the derivative of $\sqrt{1-u}(1/2+u)$ is nonpositive there. On $[u_d,1]$ use $M_d\le Q_d$ and $Q_d'\le Q_d'(u_d)\le-1/4$. Outside $[1/2,1]$ the deficit is at least $m_{D_0}-1/2>0$. This proves (4) with $c_0=\min(1/4,m_{D_0}-1/2)$.

## A sharp curvature bound

**Proposition.** Suppose $F'$ is absolutely continuous on $[a,b]$, $a<b$, and $F(a)=F(b)$ with $F'(a)=F'(b)=0$. Assume that for $K,C>0$,
$$
 F''(x)\le -K+C g_d''(x)
 \quad\text{almost everywhere on }[a,b].
$$
Then
$$
 \frac{K^2}{C^2}(b-a)\le \Gamma(d).
 \tag{5}
$$
Equality holds precisely when the endpoints in units of $C^2/K^2$ are $-S(d)^2,T(d)^2$ and $F(x)+Kx^2/2-Cg_d(x)$ is affine on the segment. If $d$ remains in $[0,D_0]$ and the deficit in (5) is $\Delta$, then for $\Delta$ sufficiently small the scaled endpoints differ from these two numbers by $O_{D_0}(\Delta)$.

**Proof.** The function $F+Kx^2/2-Cg_d$ is concave by absolute continuity of its first derivative and the curvature hypothesis. Both supporting line inequalities yield
$$
 \frac{K L^2}{2}\le C\min\{R_d(a,b),R_d(b,a)\},
 \qquad L=b-a .
$$
Consequently $0<K\sqrt L/(2C)\le M_d(u)\le m_d$, giving (5). Equality forces $u=u_d$. Both tangents then give equality at the other endpoint, so concavity forces affinity throughout the segment. Formula (3) gives the two positions. Conversely, choose precisely those endpoints and take $F=-Kx^2/2+Cg_d(x)$ plus a linear term making $F'(a)=0$ and an arbitrary constant. Both tangent remainders of this $F$ vanish between the endpoints by (1)–(3). Thus $F(b)=F(a)$ and $F'(b)=0$, establishing sharpness.

For stability put $\ell=K^2 L/C^2$. Then
$$
 0\le m_d-M_d(u)\le m_d-\sqrt\ell/2
   =\frac{\Delta}{2(\sqrt{\Gamma(d)}+\sqrt\ell)}\le \Delta/2 .
$$
By (4), $|u-u_d|\le\Delta/(2c_0)$ for $\Delta<2c_0$. The two scaled endpoints are $\ell(u-1)$ and $\ell u$, giving the stated estimate by $\ell\le27/16$. $\square$

The sharp pair for $C=K=1$ also gives the two global maxima of the affine perturbation on the whole real line. Indeed with $S=S(d),T=T(d)$,
$$
 \alpha=T^2-3T/2=-S^2-3dS/2,\qquad
 T^4-T^3=S^4+dS^3 .
 \tag{6}
$$
These are the stationary and equal-value equations for $\alpha x-x^2/2+g_d(x)$ at $-S^2,T^2$. On the negative axis strict concavity gives a unique maximum. On the positive axis the only possible local maximum is the larger stationary root in $\sqrt x$, here $T>1$. The negative maximum strictly beats zero. Hence equality in (5) is possible even when global maximizing endpoints are required.
