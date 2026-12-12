# A continuous representative for the exponent

Use *Global stability of near-maximal suppressed intervals*, abbreviated *Stability*. Fix $b=2,4$, $s>0$, irrational $\sigma$, $0<p=\tau-\beta\le\tau\le1/54$ sufficiently small, the gauge and lower height $h>0$. Assume both tests (7) of *Stability*. Let $\mathcal K$ be the nonempty compact set of divergent phases, $\ell=(\ln b)/(3-2\tau)$, $T_h=(h/m_0)^{1/p}$ and $T_j(t)=T_h\exp((j+t)\ell)$ for $j\in\mathbb Z$. Write $H_*$ for the maximum possible upper endpoint at $h$.

For $0<e<\ln(H_*/h)$ put $H=H_*\exp(-e)$ and
$$
 E(e)=\sup_{\eta:\,(h,H)\subset\mathcal S_\eta}
      |\ln(\mathcal S_\eta\setminus(h,H))|^* .
$$
Here $\mathcal S_\eta$ denotes the positive heights suppressed by a prescribed sequence, $|\cdot|^*$ is Lebesgue outer measure, and $\ln$ applied to a set takes its pointwise image. With $S_t$ the sum and $A_t$ the maximum of the central superlevel lengths on this absolute mesh, set
$$
 B(t)=S_t(H_*)-A_t(h),\qquad
 D(e)=\min_{t\in\mathcal K}\big(S_t(H_*\exp(-e))-A_t(h)\big).
$$
The nonnegative continuous function $B$ on $\mathcal K$ has minimum zero. The zeros are precisely the phases minimizing the scalar root at $h$. For fixed $H_*$ there is exactly one phase on the full circle with a peak at $H_*$, since $\ln(m_0T_j(t)^p/h)=p(j+t)\ell$.

**Lemma.** The cluster set of $\ln E(e)/\ln e$ at zero is a nonempty closed interval in $[1/2,1]$, allowing a singleton. If any minimizing phase has no peak at $H_*$, it is $\{1\}$ and $E(e)\asymp e$.

**Proof.** By (8) and (10) of *Stability*,
$$
 E(e)\asymp D(e),\qquad e\ll D(e)\ll\sqrt e.
$$
The first comparison is uniform in $e$ at fixed data. Thus the logarithmic quotient changes by $O(1/|\ln e|)$ when replacing $E$ by $D$. The latter is continuous by joint continuity of the mesh sum and maximum and compactness of the fixed phase set. It is positive for $e>0$ by strict increase of every sum as $e$ increases. On intervals $0<e<\epsilon<1$ sufficiently small, the continuous quotient for $D$ has bounded connected image. Intersecting the nested closures gives the asserted interval and the two bounds locate it. This argument needs no continuity of the supremum $E$ itself. At a nonpeak minimizing phase the nearest signed displacement from $H_*$ is fixed and nonzero, so (10) there gives $D(e)\ll e$. $\square$

The remaining case has exactly one minimizing phase, at a peak. To classify it one needs to know how the regular terms of $B$ change under a small shift of this phase.
