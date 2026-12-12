# Two criteria for unique minima

Use $I(\rho)=1-\rho+\rho\ln\rho$ and the optimization of *Recursion*,
$$
 L_b=\min_{1\le u\le b} E_b(u),\qquad
 E_b(u)=\max\left(C_{\rm mid},\sup_{I(\rho)=ub^{-i}} h(\rho)\right),
 \qquad
 h(\rho)=\min_{y>0}\max_{n\in\mathbb Z}G(\rho/2,y\rho^n).
$$
Here $i$ is integral, $0<\rho<2$, and the phase represented by $y$ is $\ln y/\ln\rho$ modulo one. The endpoints $1,b$ in slow scale are identified. We give two criteria that reduce uniqueness on the two circles to strict inequalities on ordinary intervals.

## The grid phase

Fix $\rho>1$ and $q=\rho/2$. Suppose
$$
 G(q,y)=G(q,\rho y)=V,\qquad
 G(q,y\rho^n)<V\quad(n\notin\{0,1\}).
$$
If $G(q,x)>V$ on $(y,\rho y)$, the given phase uniquely minimizes the grid maximum, with value $V$. Indeed every different grid contains a representative in this open interval.

For the strict inequality it suffices to choose prices $F_j,F_k$ from (2) of *Endpoints* attaining equality at the left and right endpoints respectively and a point $z\in(y,\rho y)$ at which both exceed $V$. Require concavity in $x$ for $F_j$ on $[y,z]$ and for $F_k$ on $[z,\rho y]$. The two chords give the result, even when the maximizing price changes in the interior. More generally a finite chain of such chords suffices.

Suppose the two endpoint groups are strictly partial at their respective prices and $G_x(q,y)>0>G_x(q,\rho y)$. The smooth equation $G(q,y)=G(q,\rho y)$ then determines $y$ locally as a function of $\rho$. Whenever the grid criterion holds throughout this neighborhood, the derivative of $h$ can be evaluated without differentiating an extremum over phases. Set
$$
 f(\rho,y)=F_j(\rho/2,y),\qquad g(\rho,y)=F_k(\rho/2,\rho y).
$$
By implicit differentiation,
$$
 h'(\rho)=\frac{f_y g_\rho-g_y f_\rho}{f_y-g_y}.
$$
Here $g_\rho$ includes $y(F_k)_x$ from the changing grid spacing.

## The slow scale

Suppose $1<r<s<2$, $I(s)=bI(r)$ and
$$
 h(r)=h(s)=V,\qquad h(\rho)>V\quad(r<\rho<s).
$$
Let $u_0$ be the representative of $I(r)b^{\mathbb Z}$ in $[1,b)$. Assume $C_{\rm mid}<V$ and that every other root at $u_0$ has value uniformly below $V$. Then $L_b=V$ and only $u_0$ minimizes on the slow circle. At $u_0$ the two specified roots occur at consecutive indices. For any other $u$, choose the largest $i$ with $ub^{-i}\ge I(r)$. Equality would give $u=u_0$ on the circle, so $I(r)<ub^{-i}<I(s)$. The corresponding positive root lies strictly between $r$ and $s$, proving $E_b(u)>V$. Thus a lower certificate only needs the open band between the two active roots. It does not need to locate all local extrema of $h$.
