# Localizing the necessary inequality in phase

Use *Sharp order of suppressed interval widths*, abbreviated *Widths*, with $b=2,4$, $s>0$, irrational $\sigma$, $0<p=\tau-\beta\le\tau\le1/54$, $g(r)=r^p L(1/r)$ as there and fixed $h>0$. Assume both (3) and (7) of *Widths*. With $l_Q=Q^{-1/p}$, $w_Q=L(1/l_Q)$, $U=l_Q/|\sigma-m/Q|$, $\alpha=1-2p$ and $d_Q=l_Q\min(1,U^{-\alpha})$, these read
$$
 \sum_{Q:\,U^{-p}\le a}w_Q=\infty\quad(a>0),\qquad
 \sum_{Q\in\mathcal A} Qg(d_Q)<\infty,\qquad
 \mathcal A=\{Q:P_Q>h/2\}.
 \tag{1}
$$
All sums are over convergent denominators. The peak $P_Q$ of the grouped maximum $M_Q$ is independent of placements. Put $\ell=(\ln b)/(3-2\tau)$, $T_h=(h/m_0)^{1/p}$ and define
$$
 t_Q=\frac{\ln(Rl_Q/T_h)}{\ell}\pmod1,\qquad
 R=(\lambda_0 b^N)^{1/(3-2\tau)}.
$$
This class is independent of $N$. Let $\mathcal K$ be the set of phases $t$ in the circle such that for every open neighborhood $V$ of $t$,
$$
 \sum_{Q\in\mathcal A:\,t_Q\in V}w_Q=\infty .
$$

**Lemma.** The set $\mathcal K$ is compact and nonempty. Any closed subset of its complement has finite weight on $\mathcal A$. At every $t\in\mathcal K$ there is a subsequence in $\mathcal A$ with $t_Q\to t$, $U\to\infty$ and divergent total weight.

**Proof.** For $Q,U$ sufficiently large the peak exceeds $h/2$. Indeed choose a large fixed $B$ with $B^p J(0,0)>h$ and take a scale $T=Rl_Q\in[B,e^\ell B)$. The determinant argument in *Worst-case gauge law* gives selection for this convergent and the section parameter has magnitude $DT/U\to0$. Thus the first condition in (1) gives infinite weight on $\mathcal A$. Its subfamily with $U\le A$ for any fixed $A$ has finite weight by the second condition, since $d_Q\asymp_A l_Q$ and $Qg(l_Q)=w_Q$. The complement of $\mathcal K$ is open and any compact subset of it has a finite cover by neighborhoods of finite weight. This proves the first two claims. For the third concatenate increasing finite groups each of weight at least one, at stage $j$ requiring $U>j$ and phase distance less than $1/j$. $\square$

## The scalar roots

For $x_j=(j+t)\ell$ with $0\le t\le1$, put $F_p(x)=W_0(px)/(k(0)\sqrt p)$ for $p>0$ and $F_0(x)=\sqrt{x_+}$. Define $D_p(\ell,t)$ by the equality
$$
 \max_{j\ge0} e^{-x_j}F_p(x_j)=
 \sum_{j\ge0} e^{-x_j}F_p(x_j-D_p(\ell,t)).
 \tag{2}
$$
The endpoints $t=0,1$ agree since $F_p$ vanishes for nonpositive arguments. For $p\in[0,1/54]$ and $\ell\in I_b$ the root is positive, unique and jointly continuous. Indeed the right side at argument zero strictly exceeds the left side and decreases strictly to zero by strict increase of $F_p$ on the positive axis. The estimate (1) of *Widths* bounds the summands for every nonnegative argument by a constant times $e^{-26x_j/27}\sqrt{x_j}$. The same estimate and the expansion there give continuity at $p=0$ locally uniformly in $x$. Thus the sum and maximum are continuous, and the strict inequalities on either side of the root persist under perturbation. In particular $D_p\to D_0$ uniformly on the compact parameter range.

**Upper bound.** If a single first sequence suppresses all heights in $(h,h e^{pd})$, then
$$
 d\le\min_{t\in\mathcal K} D_p(\ell,t).
 \tag{3}
$$
Fix any phase in $\mathcal K$ and apply the weighted vague limit argument of *Simultaneous height spectrum* to the subsequence supplied by the lemma. That argument only needs $U\to\infty$ and divergent total weight, and its support consists of surviving heights for this sequence. Hence the proof of (4) of *Widths* applies with this limiting phase. Even if representatives approach opposite ends of $[0,1]$, either limit gives the same inequality. It says the right side of (2) at $d$ dominates the left side. Strict decrease gives the claim for this phase and then for their minimum. $\square$
