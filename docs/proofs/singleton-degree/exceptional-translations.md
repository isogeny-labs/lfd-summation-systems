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

# Arbitrarily translated grids

**Grid lemma.** Suppose $d_j\to\infty$ are positive integers, $R_j\to\infty$, and
$$
 \ln d_j/\ln R_j\longrightarrow p,\qquad 0\le p<1 .
$$
At stage $j$ take the full grid of spacing $1/d_j$ on the circle with any common translation, and arcs of radius $c/R_j$ around its points, for a fixed $c>0$. Their limsup contains an uncountable compact set supporting a probability measure $\nu$ with
$$
 \nu(I)\ll_\theta |I|^\theta
 \quad\text{for every arc }I\text{ and every }0<\theta<p .
 \tag{2}
$$
In particular it has dimension at least $p$. At $p=0$ only uncountability is claimed.

**Proof.** Work inside a fixed closed interval of length $l_0<1/4$. Thin and relabel the sequence so that with $l_j=2c/R_j$,
$$
 d_j l_{j-1}\ge 16,\qquad
 d_j l_j<1/10,\qquad
 j+\sum_{i=0}^{j-1}|\ln l_i|=o(\ln d_j).
$$
For the last condition require at each step that the left side be at most $\ln d_j/j$. This is possible regardless of the translations. Each parent contains at least $M_j=\lfloor d_j l_{j-1}/2\rfloor$ whole closed arcs of length $l_j$ from the next grid, by counting points after trimming $l_j/2$ from both ends. Keep exactly $M_j$ per parent. They are separated by gaps exceeding $l_j$. The nested limit is compact and uncountable since every branch has at least two choices at every step. Give children equal conditional mass. The resulting product measure gives each stage $j$ interval mass $P_j^{-1}$ with $P_j=\prod_{i=1}^j M_i$.

For $p>0$, $\ln P_j\ge\ln d_j+\ln l_{j-1}-\ln4=(p+o(1))\ln(1/l_j)$ as a lower bound. Hence $P_j^{-1}\ll_\theta l_j^\theta$ for each $\theta<p$ with the same measure. For $l_j\le |I|<l_{j-1}$ the arc meets at most $O(1+d_j|I|)$ children by the grid spacing. If $d_j|I|\le1$, use $P_j^{-1}\ll_\theta l_j^\theta$. Otherwise
$$
 \nu(I)\ll d_j|I|/P_j
 \ll (|I|/l_{j-1})P_{j-1}^{-1}\ll_\theta |I|^\theta ,
$$
since $\theta<1$. This proves (2). In particular every set of Hausdorff dimension below $p$ is null for this measure, by covering with arbitrarily small total $\theta$ power for some $\theta<p$. $\square$

# Irrational slopes and uniformity at the critical exponent

Let $\sigma$ be irrational. For reduced $m/d$, $d>0$, put
$$
 E(m,d)=|\sigma-m/d|,\qquad
 \mu=\limsup_{d\to\infty,\,(m,d)=1}\frac{\ln(1/E(m,d))}{\ln d},\qquad
 \mathcal L=\liminf_{d\to\infty,\,(m,d)=1} d E(m,d)^\tau .
$$
The limits range over all reduced fractions. Here $\mu$ is the irrationality exponent, with $1/\infty=0$. Write $B=b^{1/(3-2\tau)}>1$ for the ratio of successive $R$ values. For any large real $Y$, choosing the last block with $R\le Y$ gives $Y/B<R\le Y$.

A reduced fraction with $d=O(R^\tau)$ and $RE(m,d)\le C$ must be the selected direction on that block for all sufficiently large $R$. Indeed for any admissible selected pair $(m',d')$ the primitive step satisfies $d'\le\sqrt R$ and $|m'-\sigma d'|\le3/\sqrt R$. Consequently
$$
 |md'-m'd|\le Cdd'/R+3d/\sqrt R=o(1).
$$
This integer vanishes, giving equality by reduction. Also, every in-band direction has $d\to\infty$ along increasing blocks since no fixed fraction equals $\sigma$.

**Theorem 1.** The following trichotomy holds for every prescribed first shift.

* If $\mathcal L=\infty$, then $A_N\to V$ uniformly in $\xi$.
* If $0<\mathcal L<\infty$, the masses are uniformly bounded for all late blocks but fail to converge uniformly to $V$.
* If $\mathcal L=0$, then $\limsup_N\sup_\xi A_N(\xi)=\infty$.

The bounds and the failures of uniformity are uniform in $\eta$. For $\mu<1/\tau$ the first case holds and for $\mu>1/\tau$ the last holds. At equality the stated test using $\mathcal L$ applies without any further hypothesis.

**Proof.** In the band $R^\tau/d\le C^\tau/(d E(m,d)^\tau)$, giving the upper bounds by (1). In the finite $\mathcal L$ cases take fractions with $d\to\infty$ and $dE^\tau\to\mathcal L$. Fix $k>0$ sufficiently small that $k<C$ and $Dk<c$. Round $Y=k/E$ down to a block. Then $|z_0|\le c$ and
$$
 R^\tau/d\ge (k/B)^\tau/(d E^\tau).
$$
The lower bound stays positive, so the direction is forced by the determinant estimate. By choosing the second translation at a grid center on this block the correction is bounded below by a positive constant in the middle case and becomes arbitrarily large in the last. Finally, an upper bound on the approximation exponent strictly below $1/\tau$ eventually gives $dE^\tau\to\infty$, and approximations with exponents exceeding $1/\tau$ by a fixed positive margin along a subsequence give $\mathcal L=0$. $\square$

At $\mu=1/\tau$ one may equivalently use the convergent denominators $q_n$ of $\sigma$. The three cases $\mathcal L=\infty$, $0<\mathcal L<\infty$, $\mathcal L=0$ correspond respectively to the limsup of $q_{n+1}/q_n^{1/\tau-1}$ being zero, finite positive, or infinite. Indeed any subsequence with bounded $dE^\tau$ has $E=O(d^{-1/\tau})<1/(2d^2)$ eventually and hence consists of convergents by Legendre's continued fraction theorem. For convergents one has $1/(q_n(q_{n+1}+q_n))< E<1/(q_n q_{n+1})$, which gives the classification.
