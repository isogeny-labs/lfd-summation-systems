# A covering bound for fixed translations

Use *Dual sums for the deterministic minimum gap* on the prescribed blocks $\Lambda=\lambda_0 b^N$, $b=2,4$. Fix $0<\tau\le1/54$, $R=\Lambda^{1/(3-2\tau)}$, $s>0$ and the first shift $\eta$. Let
$$
 A_N(\xi)=R^3\Pr_U(X_{\eta,\xi}(U)\le L_b+s/R),\qquad V=c_b s^3 ,
$$
where $X_{\eta,\xi}$ is the translated phase model with second translation $\xi\in\mathbb R/\mathbb Z$ and $U$ has logarithmic density on $[1,b]$. The following bounds also allow $\eta$ to be any prescribed sequence independent of $\xi$.

For each block choose the primitive direction of *Dual sums*, independently of $\xi$. With $a=m/d$ in its band $R|a-\sigma|\le C$, put
$$
 z_0=DR(a-\sigma),\quad
 \zeta=\frac R d\langle d(L(a)+\xi-a\eta)\rangle ,
$$
using the exact action $L$ there and signed representatives modulo one. Its theorem gives
$$
 A_N(\xi)= V+\frac{R^\tau}d J(z_0,\zeta)+O(R^{-1/10000}),
$$
with the middle term taken as zero outside the band. Here
$$
 J(z,t)=\omega(u_b)\sqrt{2/K}
 \int_{(v,w):\,(z,v,w)\in s\mathcal K}
           (w-\sigma v-t)_+^{-1/2}\,dv\,dw.
$$
The kernel vanishes at nonpositive arguments. Uniformly in $z$,
$$
 0\le J(z,t)\ll (1+|t|)^{-1/2}.
 \tag{1}
$$
For bounded $t$ integrate first in $w$ over the common bounded box, and for large $|t|$ use the boundedness of $w-\sigma v$. Also $J(z,t)\gg1$ for $|z|,|t|\le c$ with a sufficiently small fixed $c>0$. Indeed the interior of the section at zero contains a rectangle on which $w-\sigma v$ is bounded away from zero on the positive side. This persists for $z$ near zero.

**Covering lemma.** For fixed $h>0$ and $0\le\gamma\le\tau$, on every sufficiently late block the event $|A_N(\xi)-V|\ge h R^\gamma$ is empty unless the step lies in the band with $d\ll_h R^{\tau-\gamma}$. Otherwise it is contained in $d$ arcs centered at
$$
 a\eta-L(a)+k/d\pmod1,\qquad 0\le k<d ,
$$
of radii $O_h(R^{-1+2(\tau-\gamma)}d^{-2})$. In the opposite direction, if the step is in the band and $|z_0|\le c$, the correction is $\gg R^\tau/d$ on all the arcs of radius $c/R$ around these centers.

**Proof.** The absolute remainder is eventually below $hR^\gamma/2$. Therefore the correction must exceed that quantity in the event. By (1) this requires
$$
 1+|\zeta|\ll_h R^{2(\tau-\gamma)}d^{-2}.
$$
The distance to the nearest center is exactly $|\zeta|/R$. This proves the upper bound, and the lower bound follows from the positive rectangle. $\square$

Put $\ell(\xi)=\limsup_N\log^+ A_N(\xi)/\ln R$, where $\log^+ x=\max(0,\ln x)$ for $x>0$. The mass is eventually positive by the expansion. For $0<\beta\le\tau$ we have
$$
 \dim_{\rm H}\{\xi:\ell(\xi)\ge\beta\}\le\tau-\beta .
$$
Indeed for $0<\gamma<\beta$ each such shift is in the covering event with $h=1$ infinitely often. Put $p=\tau-\gamma$. For $p<\theta<1/2$ the sum of the $\theta$ powers of the diameters in one block is
$$
 \ll R^{-(1-2p)\theta}d^{1-2\theta}\ll R^{p-\theta}.
$$
This is summable in $N$ because $R$ grows geometrically. Cover by all blocks after an arbitrary cutoff and let it increase, giving zero $\theta$-dimensional Hausdorff measure. Let $\theta\downarrow p$ and $\gamma\uparrow\beta$. For $\beta>\tau$ the set is empty by (1). The same calculation at $\gamma=0$ followed by a countable union over $h=1/j$ shows that the set where $A_N$ fails to converge to $V$ has dimension at most $\tau$. In particular almost every fixed second shift gives convergence.
