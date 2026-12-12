# Curvature and the finite Poisson correction

Use the limiting allocation $G(q,x)$ of *Large Pool*. At a finite unrestricted breakpoint take $q=m/(2\lambda)$ and $x=T s_m/2^m$, where $T=\beta A/p$. Denote the scaled loss in (2) of that paper by $G_m(q,x)$. The following local expansion treats $q,x$ as independent variables. Imposing the relation with $T$ for integer $m$ is a separate step.

## A fixed partial group

Suppose the first $h-1$ replacement groups are filled and group $h$ is strictly partial. On this open region let
$$
 \begin{aligned}
 A_i(x)&=x(2^i-2^{-h})e^{-x2^i},\\
 B_l(x)&=x(2^{-l}-2^{-h})(1-e^{-x2^{-l}}),\\
 N(q,x)&=\sum_{i\ge0} q^i A_i(x)-\sum_{l=1}^{h-1}q^{-l}B_l(x),\\
 Z(q)&=\sum_{i\ge0}q^i=(1-q)^{-1}.
 \end{aligned}
$$
Then $G=N/Z$. Indeed every unit of missing budget earns the replacement price $x2^{-h}$ and the earlier groups earn their full excess above that price. For $0<q<1$, $x>0$ the displayed series and their first two derivatives converge uniformly on compact subsets.

**Local expansion.** Uniformly on any compact subset of this open region in $(0,1)\times(0,\infty)$,
$$
 G_m=G+\frac{H}{m}+O(m^{-2}),\qquad
 H=-\frac{q^2}{2}\left(G_{qq}+\frac{2G_q}{1-q}\right). \tag{1}
$$

**Proof.** At a finite cutoff multiply each $q^i$ in $N,Z$ by
$$
 a_m(i)=
 \begin{cases}
 \prod_{j=0}^{i-1}(1-j/m),&0\le i\le m,\\
 0,&i>m,\\
 \prod_{j=1}^l(1+j/m)^{-1},&i=-l<0.
 \end{cases}
$$
These are exactly the backward and forward ratios of the budget weights relative to group $m$, after removing $q^i$. Denote the modified sums by $N_m,Z_m$. The strict inequalities defining the partial group persist for large $m$ by uniform convergence of the missing budget and the first $h$ capacities. This follows from geometric domination on the compact set and convergence of each fixed ratio. Thus $G_m=N_m/Z_m$ there.

For all $i\ge0$ we have
$$
 a_m(i)=1-\frac{i(i-1)}{2m}+O(i^4/m^2).
$$
For $i\le m$ the union bound and the first two inclusion-exclusion bounds for independent events of probabilities $j/m$ bound the error by half the square of their sum. For $i>m$ the stated error dominates both terms. The finitely many negative indices have the same expansion with error $O_h(m^{-2})$ by Taylor's theorem. Summing against the powers of $q$ is uniform since $q$ stays away from zero and one and $A_i$ are bounded. Thus for $F=N,Z$ we have $F_m=F-q^2 F_{qq}/(2m)+O(m^{-2})$. Taking the quotient and differentiating $N=ZG$ proves (1). $\square$

At any interior stationary point with negative definite Hessian the correction $H$ is strictly positive. This sign depends on accounting for the change in normalization as well as the ratios.
