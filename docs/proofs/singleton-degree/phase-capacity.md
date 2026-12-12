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

# Covering the margins with later intervals

Write $\ell_b^-=(\ln b)/3$, $\ell_b^+=27(\ln b)/80$, $I_b=[\ell_b^-,\ell_b^+]$. The root bounds of *Widths* and uniform convergence give, for sufficiently small $p$,
$$
 D_p(\ell,t)<B_b,\qquad B_2=2.22,\quad B_4=1.59 .
$$
For $0\le d\le B_b$ put $v=h e^{pd}$ and $T_v=(v/m_0)^{1/p}$. For a profile $T^p J(z,T y)$ write $X=\ln(T/T_v)$. Call the closed superlevel intervals at $v,h$ respectively inner and outer. When the inner interval is nonempty, its left and right margins are the two lengths by which the outer interval extends it. Set
$$
 q(z)=\ln(m(z)/m_0),\qquad
 L(T,z)=T^{-1}W_z(pX+q(z)).
$$
This is the inner length, with zero also allowed for an empty interval. The outer length is given by adding $pd$ to the argument of $W_z$.

**Margin lemma.** For sufficiently small $p>0$, for every $\epsilon>0$ there is a $\zeta>0$ such that if $X\ge\epsilon$ and $|z_j|\le\zeta$ for $0\le j\le12$, then all thirteen inner intervals at $T_j=T e^{j\ell}$ have positive length. Each margin at $(T,z_0)$ is strictly smaller than **both** sums
$$
 \sum_{j\in P} L(T_j,z_j),\qquad
 P=\{1,3,\ldots,11\}\ \text{or}\ \{2,4,\ldots,12\}.
 \tag{4}
$$
Smallness of $p$ depends only on the fixed geometry. The neighborhood size $\zeta$ may depend on $p,\epsilon$.

**Proof.** First take all sections central and allow $X=0$, with the peak counted as a point. Suppose there are failures along $p\downarrow0$. If $X$ stays bounded along a subsequence, multiply all lengths by $T/(k(0)\sqrt p)$. By the two separate endpoint expansions in Section 1 of *Widths*, each scaled margin is
$$
 \tfrac12(\sqrt{X+d}-\sqrt X)+o(1)\le \sqrt{B_b}/2+o(1).
$$
The scaled sum for either parity is
$$
 \sum_{j\in P} e^{-j\ell}\sqrt{X+j\ell}+o(1)
 \ \ge\ \sum_{j\in P} e^{-j\ell_b^+}\sqrt{j\ell_b^-}+o(1).
$$
For base two each last sum without its error exceeds $1.54$ and for base four each exceeds $0.75$. The integer checks below certify these inequalities. Both bounds strictly exceed $\sqrt{B_b}/2$ for the corresponding base.

Otherwise pass to $X\to\infty$. The ratio of outer to inner length tends to one. In fact the arguments of $W_0$ are $pX+pd$ and $pX$ with difference tending to zero and ratio tending to one. For $pX$ tending to zero, a finite positive limit or infinity use respectively the square root expansion, continuity or exponential asymptotic of *Widths*, passing to subsequences as needed. Each margin is at most the excess of the lengths. Each parity sum is at least $e^{-2\ell_b^+}$ times the inner length by monotonicity of $W_0$ and its first contributing term. This excludes all central failures for sufficiently small $p$.

Now fix such a $p$ and $\epsilon>0$, taking $p$ also small enough that
$$
 e^{2pB_b}-1<e^{-2\ell_b^+}.
$$
Take $|q(z_j)|<p\epsilon/2$ to guarantee positive lengths. If failures persist as all sections tend to zero with $X\ge\epsilon$, bounded $X$ gives a contradiction by compactness in $(X,\ell,d)$ and continuity of the endpoints after multiplying lengths by $T$. If $X\to\infty$, take limits $\ell\to\ell_*$ and $d\to d_*$. By the uniform tail formula of *Widths*, the outer to inner ratio at the first copy tends to $e^{2pd_*}$, while the ratios of the next two inner lengths to the first tend to $e^{-\alpha j\ell_*}$ for $j=1,2$. The section coefficients converge to the same positive value. The displayed strict bound again excludes failure. $\square$
