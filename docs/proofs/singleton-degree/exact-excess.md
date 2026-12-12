# Peaks grouped by convergent denominator

Use *Finite positive excess for fixed translations* with irrational $\sigma$, $b=2,4$, $\Lambda=\lambda_0 b^N$, $0<\tau\le1/54$, $R=\Lambda^{1/(3-2\tau)}$, $s>0$, $0\le\beta<\tau$, $p=\tau-\beta$. Write
$$
 Y_N(\xi)=\frac{R^3\Pr_U(X_{\eta_N,\xi}(U)\le L_b+s/R)-c_b s^3}{R^\beta}
$$
for the translated phase model with first translation sequence $\eta_N$ and fixed second translation $\xi$. Here $U$ has logarithmic density in the block. Select the primitive direction of *Dual sums* on each block independently of both shifts. For $a=m/d$ inside the band $R|a-\sigma|\le C$ define
$$
 \begin{aligned}
 z_N&=DR(a-\sigma),\qquad
 t_N(\xi)=\frac R d\langle d(\mathcal A_N(a)+\xi-a\eta_N)\rangle,\\
 B_N(\xi)&=\frac{R^p}{d} J(z_N,t_N(\xi)).
 \end{aligned}
$$
Here $\mathcal A_N(a)$ is the exact stationary action, the brackets give signed representatives in $[-1/2,1/2)$, and $J$ is the section integral from *Exceptional fixed translations*. Put $B_N=0$ outside the band. We have
$$
 Y_N=B_N+O(R^{-\beta-1/10000}),\qquad
 0\le J(z,t)\ll (1+|t|)^{-1/2}.
$$
Thus the limsup is unchanged if we use $B_N$. For each convergent $m/Q$ define $u(Q)=Q|\sigma-m/Q|^p$, $l_Q=Q^{-1/p}$ and
$$
 P_Q=\sup\{B_N(\xi):\ \xi\in\mathbb R/\mathbb Z,
             m/Q\text{ selected in band on block }N\}.
$$
Use zero for an empty family. Irrationality makes each such block family finite, and translation in $\xi$ removes the dependence of $P_Q$ on $\eta_N$.

**Necessary condition.** For $h>0$ and a gauge $g(r)=r^p L(1/r)$ of *Hausdorff measures of exceptional translations*, abbreviated *Gauges*, put
$$
 S_h(\epsilon)=\sum_{Q:\,P_Q>h-\epsilon} L(Q^{1/p})
 \qquad(0<\epsilon<h).
$$
If any one of these sums converges, the set $\{\xi:\limsup_N Y_N(\xi)=h\}$ has zero $\mathcal H^g$ measure for every prescribed first sequence. If only finitely many denominators qualify for some $\epsilon$, the set is empty.

**Proof.** Fix $w=h-\epsilon>0$. A point in the set has $B_N>w$ infinitely often. Such blocks require $d\ll_w R^p$ in the band and hence $d|\sigma-m/d|^p\ll_w1$. Their denominators tend to infinity by irrationality and the directions are eventually convergents by Legendre's theorem. Necessarily $P_d>w$. For each such denominator $Q$ and block put $T=R/Q^{1/p}$. The inequality $B_N>w$ gives $T\gg_w1$ and
$$
 |t_N|\ll_w T^{2p}.
$$
It follows that $\xi$ lies on the grid of $Q$ arcs centered at $a\eta_N-\mathcal A_N(a)+j/Q$ with radius $O_w(l_Q T^{-1+2p})$. Summing the gauges of their diameters over the blocks of one denominator costs $O_w(L(Q^{1/p}))$ by geometric summation as in Section 1 of *Gauges*. The convergent series therefore gives a summable limsup cover. $\square$
