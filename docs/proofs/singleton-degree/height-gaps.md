# Two gaps in one limiting profile

Use *Simultaneous height spectrum for one translation sequence*. Fix $b=2,4$, $0\le\beta<\tau\le1/54$, $p=\tau-\beta$, $s>0$, irrational $\sigma$, one prescribed first sequence $\eta$ and a gauge $g(r)=r^pL(1/r)$ as there. Assume divergence of the continued fraction sums at every positive cutoff. We say a positive height is suppressed if its exact level set $E_\eta$ has less than infinite Hausdorff $g$-measure on some nonempty open arc. Write
$$
 \lambda=b^{1/(3-2\tau)},\qquad \alpha=1-2p,\qquad r=\lambda^{-\alpha}.
$$
Here $r$ denotes the contraction factor, independent of the radius argument of the gauge.

**Lemma.** Given two suppressed heights $h<H$, there exist open bounded intervals $I_h,I_H$ around them with closures in $(0,\infty)$, a scale $T_0>0$ and a subset $\mathcal N\subset\mathbb Z$ containing zero, with real centers $y_n$ for $n\in\mathcal N$, such that
$$
 F(y)=\sup_{n\in\mathcal N} T_n^p J(0,T_n(y-y_n)),\qquad
 T_n=T_0\lambda^n ,
$$
satisfies $|\{y:F(y)\in I_h\cup I_H\}|=0$ on the real line. The set $\{F>H\}$ contains a nonempty interval and every positive superlevel has finite length.

**Proof.** By the proof of the preceding paper, the support of the weighted vague limit $\mu$ consists entirely of heights of infinite local measure. Choose disjoint windows around the suppressed heights whose compact closures miss that support. On the divergent subsequence with $u_Q=Q|\sigma-m/Q|^p\to0$ used there, the weighted averages of $\nu_Q(\overline I_h\cup\overline I_H)$ tend to zero along the extraction of $\mu$, by the compact-set inequality. Here $\nu_Q$ is the unnormalized distribution of the grouped maximum $M_Q$ in one scaled period. Nonnegativity and divergence of the weights let us select individual increasing denominators with this quantity tending to zero for both windows together.

Write $l_Q=Q^{-1/p}$ and $U=u_Q^{-1/p}$. Each block selecting $m/Q$ in band gives a translated copy of $T^p J(z,T y)$ in the scaled coordinate $y=\xi/l_Q$, with $T=R l_Q$, $|z|=DT/U$ and period $1/(Q l_Q)\to\infty$. The center includes the exact stationary action and the prescribed first translation. Anchor the coordinate by moving one center to zero: take the block with $T\in[A,\lambda A)$, where $A$ is fixed with $A^pJ(0,0)>\sup I_H$. This block is selected eventually by the determinant argument in *Worst-case gauge law*. For each fixed integer $n$ the block $n$ steps from it also exists and is selected eventually since its scale stays bounded above and away from zero and $U\to\infty$.

Pass to a diagonal subsequence on which the anchor scale tends to $T_0\in[A,\lambda A]$ and the centers relative to the anchor, represented in the symmetric period, converge in the extended real line for each $n$. Retain exactly the finite limits as $\mathcal N$, so $0\in\mathcal N$ and $y_0=0$. On every compact interval the individual profiles at each fixed index converge uniformly to the displayed copies or to zero for escaping centers. Indeed the section parameters tend to zero, the rectangle formula gives joint continuity, and at diverging distance even the nearer periodic copy tends uniformly to zero by decay.

For any fixed positive cutoff $a$, all sufficiently negative indices are below $a$ by boundedness of $J$. The union above $a$ for indices $n>N$ has length $O_a(r^N)$ per period uniformly in the denominators by the tail lemma. This also holds on the line for the limiting copies by geometric summation. It follows that the grouped maxima converge in measure on each compact interval to $F$: discard the two tails with cutoff smaller than any given error tolerance, use uniform convergence on the finite middle range, then send $N$ to infinity. In particular $F$ is finite almost everywhere and has finite superlevel lengths at positive thresholds. On a further subsequence there is almost everywhere convergence on the line. Fatou's lemma for the open windows on each compact interval gives their null preimages since that interval eventually fits within one period. The anchor alone exceeds $H$ in a neighborhood of zero, proving the assertion. $\square$
