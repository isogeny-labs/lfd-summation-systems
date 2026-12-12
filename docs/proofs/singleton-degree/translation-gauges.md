# Grouping the block covers by denominator

Use *Exceptional fixed translations of the sharp lower tail* with $b=2,4$, $\Lambda=\lambda_0 b^N$, $0<\tau\le1/54$, $R=\Lambda^{1/(3-2\tau)}$ and $s>0$. The first translation $\eta_N$ is any prescribed sequence independent of the second translation $\xi$, which is fixed across blocks. Write
$$
 A_N(\xi)=R^3\Pr_U(X_{\eta_N,\xi}(U)\le L_b+s/R),\qquad
 V=c_b s^3,\qquad 0\le\beta<\tau,\quad p=\tau-\beta .
$$
Here the phase model uses logarithmic sampling of the scale within each block. On the circle of $\xi$ define
$$
 E_+=\left\{\limsup_N (A_N-V)/R^\beta>0\right\},\qquad
 E_\infty=\left\{\limsup_N (A_N-V)/R^\beta=+\infty\right\}.
$$
Consider the Hausdorff gauge $g(r)=r^p L(1/r)$ for small $r>0$. Take $L$ positive and eventually nonincreasing, slowly varying in the sense that $L(cx)/L(x)\to1$ for every fixed $c>0$, with $g(r)/r$ eventually monotone. In particular changing any radius by a fixed factor changes its gauge by at most a constant factor. Here $L$ denotes the gauge factor, separate from the stationary action of the earlier papers.

For irrational $\sigma$ use its continued fraction convergents $m_n/q_n$ and set
$$
 u_n=q_n|\sigma-m_n/q_n|^p,\qquad
 S(C)=\sum_{n:\,u_n\le C} L(q_n^{1/p}).
$$

**Convergence lemma.** If $S(C)<\infty$ for every $C>0$, then $\mathcal H^g(E_+)=0$. If $S(C)<\infty$ for some $C>0$, then $\mathcal H^g(E_\infty)=0$.

**Proof.** For each fixed $h>0$, the event $A_N-V\ge h R^\beta$ requires, on sufficiently late blocks, an in-band direction $m/d$ with
$$
 d\le K R^p/h,\qquad |\sigma-m/d|\le K/R ,
$$
where $K$ is independent of $h$. Indeed the absolute remainder from *Dual sums* is eventually below $hR^\beta/2$ and the section integral is uniformly bounded. Thus $d|\sigma-m/d|^p\le K^{1+p}/h$. These denominators tend to infinity, and the approximations are eventually better than $1/(2d^2)$ since $1/p>2$. They are convergents by Legendre's theorem.

The covering lemma of *Exceptional fixed translations* gives $d$ arcs of radius at most $C_h R^{-1+2p}d^{-2}$. With $T=R/d^{1/p}$ this radius is
$$
 C_h d^{-1/p}T^{-(1-2p)},\qquad T\ge(h/K)^{1/p}.
$$
For a given $d$ the allowed $T$ form a subset of a geometric progression of common ratio $b^{1/(3-2\tau)}>1$. The sum of the gauges of the diameters on one block is at most
$$
 \ll_h T^{-p(1-2p)} L(d^{1/p}).
$$
Indeed $d$ cancels the power of $d^{-1/p}$ and the argument of $L$ is at least a fixed positive multiple of $d^{1/p}$, so monotonicity and slow variation apply. Geometric summation over the blocks costs only a constant depending on the fixed parameters. Consequently $S(K^{1+p}/h)<\infty$ gives a summable cover and zero Hausdorff gauge measure for the limsup of these events. For $E_+$ take the union over $h=1/j$. For $E_\infty$ take any one sufficiently large $h$ with $K^{1+p}/h\le C$. $\square$
