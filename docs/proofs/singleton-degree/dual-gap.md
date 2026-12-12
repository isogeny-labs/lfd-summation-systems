# Curvature after three differences and duality

Use *Sharp lower events below the cube-root scale* with $0\le\tau\le1/54$, $\Lambda=R^{3-2\tau}$. Fix a noncentral line in a dyadic strip $t<x\le 2t$, $|y|\le Cx$, $R^{-3/50}\le t\le R^{3/50}$. Parameterize by real step units $n$ with
$$
 (x',y')=\lambda(U_1,U_2),\quad U_1>0,\qquad
 Z_*=U_2x-U_1y\ne0,\qquad N_0=t/\lambda .
$$
Here the step is primitive as in *Sharp lower events*, with $\lambda\le 3R^{-1/2}$ and $R\lambda U_1=d\ge1$. Set
$$
 F(n)=Rx L(\sigma+y/(Rx))+\text{an affine function of } n,\qquad
 B=(\Lambda/R)\lambda^5 U_1^3(Z_*/t)^2 t^{-4}.
$$
The action $L$ is the exact stationary value from *Power gap*. For $1\le h_i\le R^{1/5}$ let $G=\Delta_{h_1}\Delta_{h_2}\Delta_{h_3}F$ on the overlap interval with $\Delta_h F(n)=F(n+h)-F(n)$. Write $c=B h_1h_2h_3$ and $l=\lambda U_1/x$.

**Lemma.** On any nonempty overlap,
$$
 |G''|\asymp c,\qquad
 G'''/G''=(-6+o(1))l,\qquad
 G''''/G''=(42+o(1))l^2 .
$$
The dual action $V(s)=G(n_s)-sn_s$ with $G'(n_s)=s$ on the derivative image satisfies
$$
 V^{(4)}(s)=(-66+o(1))\frac{l(n_s)^2}{G''(n_s)^3},\qquad
 |V^{(4)}|\asymp \frac{U_1^2}{c^3 N_0^2}.
$$
All errors are uniform, including for small $U_1$.

**Proof.** With $a=\sigma+y/(Rx)$ the argument of $L$ at step displacement $w$ is exactly
$$
 a+\frac{\lambda Z_* w}{Rx^2(1+lw)} .
$$
For $k=5,6,7$ this gives
$$
 F^{(k)}=k!Rx\sum_{j=2}^k \frac{L^{(j)}(a)}{j!}
       \left(\frac{\lambda Z_*}{Rx^2}\right)^j
       \binom{1-j}{k-j} l^{k-j}.
$$
The first term is $k!Rx(L''(a)/2)(\lambda Z_*/(Rx^2))^2(-l)^{k-2}$. The uniform inverse estimates of *One-shift covariance at growing scales* give $|L''|\asymp\Lambda$ and $L^{(j)}=O_j(\Lambda)$ for the higher terms. Thus their relative sizes are $O_j((1/(RU_1))^{j-2})$ since $|Z_*|/x$ is bounded. Here $1/(RU_1)=\lambda/d=o(1)$. Taking ratios gives the displayed coefficients for $F^{(6)},F^{(7)}$ relative to $F^{(5)}$, whose magnitude is comparable to $B$ with fixed sign.

The corresponding derivatives of $G$ integrate these derivatives over a shift box with sides $h_i$. Throughout the box $l$ changes by a relative $O(R^{1/5}/N_0)=o(1)$ since $N_0\gg R^{11/25}$. Integrating with the fixed sign of $F^{(5)}$ gives the first assertions. Now $V'=-n_s$ and $n_s'=1/G''(n_s)$, so
$$
 V^{(4)}=\frac{G''''/G''-3(G'''/G'')^2}{(G'')^3}
$$
at $n_s$. Substitution gives $42-3\cdot36=-66$ and proves the lemma. $\square$
