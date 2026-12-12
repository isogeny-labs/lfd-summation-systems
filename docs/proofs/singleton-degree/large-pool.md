# Reduction to exact fills

Use the profile of *Critical* and the adjustable towers of *Attainable*. Fix finite $w_0$, let $A=\sqrt2\varphi(w_0)$, $p=1-\Phi(w_0)$, $r=p/A$, and set $T=\beta/r$. We study $T M/A$ for large $T$, with $M$ the worst limiting gap at fixed $\beta$. The critical limit in the field degrees is taken first.

For each Poisson mean $\lambda\ge0$ put $\pi_j=e^{-\lambda}\lambda^j/j!$ with the usual point mass at zero if $\lambda=0$. Set $s=r2^\theta$ and divide the values by $A$. In the allocation for unrestricted observations change variables to $z_j=h_j y_j/A$. The normalized unrestricted and pooled values $U(s)$ and $P_T(s)$ both maximize
$$
 \sum_{j\ge0} z_j,\qquad \sum_{j\ge0}2^j z_j\le s,\qquad 0\le z_j\le c_j(s).
$$
The unrestricted caps are $\pi_j$ and the pooled caps are $\pi_j(1-e^{-Ts/2^j})$. Fill in increasing $j$ in either case, allowing unused budget or a partial final group.

**Lemma.** For each $\lambda$, the maximum of $U(s)-P_T(s)$ on $s>0$ is attained among
$$
 s_m=\sum_{j=0}^m 2^j\pi_j,\qquad m=0,1,\ldots,\infty,\qquad s_\infty=e^\lambda.
$$

**Proof.** Extend both values by zero at zero. The pooled value is concave in $s$. A convex combination of feasible allocations at two budgets is feasible at the combined budget by concavity of every pooled cap and linearity of the cost. Both values are continuous at zero since each is at most $s$, and concavity gives continuity on the positive axis. The unrestricted value is affine between successive listed budgets and on $[0,s_0]$ by greedy filling. Hence the difference is convex on each such interval, and its maximum there is at an endpoint. On $[s_\infty,\infty)$ the unrestricted value is one and the pooled value is nondecreasing. The listed points form a compact set, and zero budget adds no larger gap. This proves the claim, including coincident endpoints for $\lambda=0$. $\square$

## An exact lower bound at large multipliers

Take $\lambda=\ln T$ and $s=s_0=1/T$ for $T\ge1$. The unrestricted budget goes entirely to group zero. The pool buys $(1-e^{-1})/T$ there, leaving budget $1/(eT)$. Group one has pooled capacity $(\ln T)(1-e^{-1/2})/T$ at cost two per unit. As soon as $2(\ln T)(1-e^{-1/2})\ge e^{-1}$ it can absorb the remaining budget. Hence
$$
 T(U-P_T)=1/(2e),\qquad T M/A\ge 1/(2e).
$$
This uses the full parameter range for adjustable towers. The original recursion restricts the admissible positive means and need not admit this particular choice.
