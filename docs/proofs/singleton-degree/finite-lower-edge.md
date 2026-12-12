# The common logarithmic displacement

Use the original recursion for $b=2,4$, $\Lambda=\lambda_0 b^N$ with fixed admissible $\lambda_0$, and $t=\Lambda u$, $1\le u\le b$. Write $i=8,5$ respectively and $j=i-1$ for the two levels of *Minima*. For $l=i,j$ put $B_l=b^l$, $\lambda_l=B_l\Lambda$, and let $\rho_l>1$ and $y_l$ be the root and lower anchor at the minimizing scale $u_b$. Thus $B_l I(\rho_l)=u_b$, where $I(r)=1-r+r\ln r$. Put
$$
 t_0=\Lambda u_b+\tfrac12\ln\Lambda,\qquad
 d_l=\ln\rho_l,\qquad
 p_l=\ln y_l+\tfrac12\ln(2\pi B_l\rho_l)+\ln(1-\rho_l/2).
$$
At mean $\lambda_l$ write $\pi_m$ for the Poisson probability, $s_m=\sum_{n=0}^m2^n\pi_n$ and $x_m=e^t s_m/2^m$.

**Localization.** For every fixed $S>0$, uniformly on $F_b(t)\le L_b+S/\Lambda$ for all sufficiently large $\Lambda$, we have
$$
 t=t_0+O_S(1).
$$
At each level there is an integer $m_l$ with
$$
 n_l=m_l-\lambda_l\rho_l=O_S(1),\qquad
 x_{m_l}=y_l+O_S(1/\Lambda),\qquad
 t-t_0=p_l+d_l n_l+O_S(1/\Lambda).
 \tag{1}
$$
The only competing cutoffs there are $m_l,m_l-1$.

**Proof.** Put $e_\Lambda=(\ln\Lambda)^2/\Lambda$. By uniform Poisson approximation and the localization argument of *Shrinking lower tail*, both signed offsets from the moving minimizing phases and $u-u_b$ are $O_S(e_\Lambda)$. This step uses only the uniform approximation and the two nonzero slopes on each tie. For either level take the integer $m=m_l$ corresponding to the smaller anchor in this local chart. Thus $m=\phi_l(u)+O(1)$, with $\phi_l$ the deterministic lift in *Quantitative outer-scale convergence*. Its single-cutoff approximation gives $x_m=y_l+O_S(e_\Lambda)$ and $m-\lambda_l\rho_l=O_S((\ln\Lambda)^2)$. The larger anchor corresponds to $m-1$. The strict gaps to all other grid points and levels persist for the finite problem. Indeed the compactness reduction above any threshold strictly between $0.21688$ and $L_b$ in *Quantitative outer-scale convergence* leaves bounded offsets from the lifts with uniform approximation, and the other levels are excluded uniformly by *Distribution*.

Suppress $l$ and put $r=m/\lambda$, $q=r/2$. The exact relation $x_{m-1}/x_m=2(1-2^m\pi_m/s_m)$ and the normalizing series of *Maximizer* yield $x_{m-1}/x_m=r+O(1/\Lambda)$. Hence the two losses are
$$
 G(q,x_m)+O(1/\Lambda),\qquad G(q,r x_m)+O(1/\Lambda).
$$
Here the second horizontal argument changes by $1/(2\lambda)$ at the preceding cutoff, absorbed by smoothness. The two limiting branches cross at the smooth anchor $y(r)$ from *Minima* with common value $h(r)$ and have opposite slopes bounded away from zero. Thus for a fixed $c>0$,
$$
 F_b(t)\ge h(r)+c|x_m-y(r)|-O(1/\Lambda).
$$
Writing $n=m-\lambda\rho$, Taylor expansion gives $h(r)=L_b+h'(\rho)n/\lambda+O(n^2/\lambda^2)$. The preliminary bound on $n$ makes the quadratic term $o(1/\Lambda)$. Therefore $n_i$ is bounded above and $n_j$ is bounded below by the opposite derivative signs.

Finally Stirling and the normalization give
$$
 t=\lambda I(r)+\tfrac12\ln(2\pi m)+\ln(1-q)+\ln x_m+O(1/\Lambda).
$$
Consequently $t-t_0=p_l+d_l n_l+o(1)$ at each level, since $n_l^2/\lambda_l=o(1)$. Both $d_l$ are positive, so the one-sided bounds together force $t-t_0=O_S(1)$ and both $n_l=O_S(1)$. The preceding lower bound on $F_b$ now forces $|x_m-y(r)|=O_S(1/\Lambda)$. Using smoothness of $y$ and returning to Stirling proves (1). $\square$

# The two finite branches

Fix a level and omit $l$. In this section $q=\rho/2$ is fixed. Let the two anchors be $x_+=y$ and $x_-=\rho y$. Subscripts on derivatives indicate evaluation at $(q,x_\pm)$. Define
$$
 \begin{aligned}
 a&=x_+G_{x,+}>0,\qquad c=-x_-G_{x,-}>0,\qquad Z=(1-q)^{-1},\\
 H_\pm&=-\frac{q^2}{2}(G_{qq,\pm}+2ZG_{q,\pm}),\\
 E(v)&=\frac1B\left(\frac{v(v+1)/2+1/12+q^2 Z^2}{\rho}
                         -\frac{v Z}2\right),\\
 g_\pm(v)&=\frac1B\left(\frac{vG_{q,\pm}}2+\frac{H_\pm}{\rho}\right).
 \end{aligned}
$$
For an integer $m$ with bounded offset $n=m-\lambda\rho$ put
$$
 \begin{aligned}
 P(n)&=p+dn,\qquad
 f(n)=g_+(n)-aE(n),\qquad g(n)=g_-(n-1)+cE(n-1),\\
 T(n)&=\frac{g(n)-f(n)}{a+c},\qquad
 D(n)=\frac{cf(n)+ag(n)}{a+c}.
 \end{aligned} \tag{2}
$$
There is a local crossing of the cutoff losses for $m,m-1$ at time $\tau(n)$ with common height $V(n)$, with uniform expansions for bounded $n$,
$$
 \begin{aligned}
 \tau(n)&=t_0+P(n)+T(n)/\Lambda+O(\Lambda^{-2}),\\
 V(n)&=L_b+D(n)/\Lambda+O(\Lambda^{-2}).
 \end{aligned} \tag{3}
$$
This is a local minimum of the maximum at this level. The other level may dominate there.

**Proof.** Let $k=\lambda\rho+v$ be an integer with bounded offset $v$, and let $t_k(x)$ be the time at which $x_k=x$. Write $q_k=k/(2\lambda)$ and $Z_k=s_k/(2^k\pi_k)$. By the first correction to the normalizer from *Switches*,
$$
 \ln Z_k=-\ln(1-q_k)-\frac{q_k^2}{k(1-q_k)^2}+O(k^{-2}).
$$
Stirling's formula applied to $t_k(x)=\ln x-\ln\pi_k-\ln Z_k$ gives
$$
 t_k(x)=t_0+\ln(x/y)+p+dv+E(v)/\Lambda+O(\Lambda^{-2}).
$$
Here $\lambda I(k/\lambda)$ gives the quadratic term $v^2/(2\lambda\rho)$ in addition to $\Lambda u_b+dv$. The linear terms at order $1/\lambda$ are $v/(2\lambda\rho)$ from $\tfrac12\ln(2\pi k)$ and $-vZ/(2\lambda)$ from $\ln(1-q_k)$. The remaining terms come from $1/(12k)$ and the normalizer.

Take $(k,x)=(m,y),(m-1,\rho y)$. In the second case $\ln(x/y)=d$ cancels the change of offset in $dv$. Both times have the same leading part $t_0+P(n)$. Write $w=\Lambda(t-t_0-P(n))$. Since $x_k=x\exp(t-t_k(x))$, the two finite losses, after subtracting $L_b$ and multiplying by $\Lambda$, are respectively
$$
 aw+f(n)+O(\Lambda^{-1}),\qquad -cw+g(n)+O(\Lambda^{-1}). \tag{4}
$$
Indeed *Maximizer*, (1), applies at the strictly partial groups at either anchor, giving $H_\pm/k$ in the unscaled expansion. Taylor expansion in $q_k$ contributes $vG_{q,\pm}/(2\lambda)$, and the displacement in $\ln x$ gives the remaining terms. The errors hold for bounded $n,w$ with one $w$ derivative by the same smooth series expansion.

The two original branches are strictly increasing and strictly decreasing respectively in a fixed small time neighborhood of $t_0+P(n)$, by the limiting slopes. All other cutoffs at this level are strictly lower there by the isolated tie and uniform grid approximation. In fact at the central time the single-cutoff formula gives the limiting chart with smaller anchor $y$, and the gaps persist on a sufficiently small neighborhood. Equation (4) gives a unique crossing at $w=T(n)+O(1/\Lambda)$ by bracketing on either side, with scaled height $D(n)+O(1/\Lambda)$. This proves (3). $\square$

# The balanced height

Although $T$ is quadratic, $D$ is affine. More precisely, restoring the level indices,
$$
 D_l(n)=C_l+\beta_l P_l(n),\qquad
 \beta_l=\frac{h'(\rho_l)}{B_l d_l},\qquad C_l=D_l(0)-\beta_l p_l .
$$
Indeed $E(n-1)-E(n)=(Z/2-n/\rho)/B$. The coefficient of $n$ in $D$ is
$$
 \frac{cG_{q,+}/2+aG_{q,-}/2-ac/\rho}{B(a+c)}=\frac{h'(\rho)}B
$$
by differentiating the tie at $y(\rho),\rho y(\rho)$ as in *Minima*. Put $\alpha=\beta_i>0$, $\gamma=-\beta_j>0$, and define
$$
 z_*=\frac{C_j-C_i}{\alpha+\gamma},\qquad
 \kappa_b=\frac{\gamma C_i+\alpha C_j}{\alpha+\gamma}.
$$

**Theorem 1.** With $M_N=\min_{1\le u\le b}F_b(\Lambda u)$, for all sufficiently large admissible $\Lambda$,
$$
 M_N\ge L_b+\frac{\kappa_b}{\Lambda}-O(\Lambda^{-2}).
 \tag{5}
$$
In particular $M_N>L_b$ eventually. Directed bounds below give
$$
 0.0016266355<\kappa_2<0.0016266358,\qquad
 0.0004624932<\kappa_4<0.0004624935 .
$$

**Proof.** It suffices to consider points with $F_b(t)\le L_b+S/\Lambda$ for fixed $S>\kappa_b$. Write $z=t-t_0$. By (1), $P_l(n_l)=z+O_S(1/\Lambda)$ and the variable $w$ of (4) is bounded for both levels. Each maximum of the two lines in (4) is at least their common height at intersection. Hence
$$
 \begin{aligned}
 \Lambda(F_b(t)-L_b)
 &\ge\max(C_i+\alpha z,C_j-\gamma z)-O_S(1/\Lambda)\\
 &=\kappa_b+\max\{\alpha(z-z_*),-\gamma(z-z_*)\}-O_S(1/\Lambda).
 \end{aligned} \tag{6}
$$
The common logarithmic displacement therefore drops out of the height. The two lines were minimized over a real variable, and feasibility of simultaneous near-ties on the actual integer grids is a separate question. $\square$
