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

# Growth spectrum for fixed shifts

**Theorem 2.** For irrational $\sigma$ put $g=\max(0,\tau-1/\mu)$. Then
$$
 \limsup_N\frac{\log^+(\sup_\xi A_N(\xi))}{\ln R}
   =\max_\xi\ell(\xi)=g .
 \tag{3}
$$
For every $0<\beta\le g$,
$$
 \dim_{\rm H}\{\ell\ge\beta\}
   =\dim_{\rm H}\{\ell=\beta\}=\tau-\beta.
 \tag{4}
$$
Both sets are empty for $\beta>g$. When $\mu=\infty$, the endpoint $\ell=\tau$ is attained by uncountably many fixed translations despite its zero dimension.

**Proof.** The upper bound for the blockwise supremum follows directly from (1) when $\mu=\infty$. Otherwise fix $\nu>\mu$. On late blocks in-band directions have $d^{-\nu}\le E\le C/R$, so the correction is $O_\nu(R^{\tau-1/\nu})$. Let $\nu\downarrow\mu$. This bounds each fixed translation as well, and gives (3) when $g=0$.

Suppose $0<\beta\le g$ and put $p=\tau-\beta$. Choose reduced approximations with $d_j\to\infty$ and $\ln(1/E_j)/\ln d_j\to\mu$, writing $E_j=E(m_j,d_j)$. Round down to prescribed blocks from
$$
 Y_j=\min\left(d_j^{1/p},\,1/(E_j\ln d_j)\right),
$$
omitting the first term for $p=0$. Since $\mu\ge1/p$ for $p>0$, we have $\ln d_j/\ln R_j\to p$ even at equality. For $p=0$ this holds since $\mu=\infty$. Pass to increasing blocks. Then $R_j E_j\to0$ and $d_j=R_j^{p+o(1)}=o(R_j^\tau)$. The determinant argument forces these directions. Thus on the inner grid arcs from Section 1,
$$
 A_{N_j}(\xi)\gg R_j^\tau/d_j=R_j^{\beta+o(1)} .
$$
The grid lemma supplies a compact set in $\{\ell\ge\beta\}$ of dimension at least $p$, matching the upper bound. For $p>0$, the measure from that lemma gives zero mass to each $\{\ell\ge\beta+1/k\}$, since its dimension is strictly smaller or it is empty. Removing their countable union leaves a full measure subset where $\ell=\beta$, proving the second equality by (2). At $p=0$ larger exponents are impossible and the lemma gives uncountability. Taking $\beta=g$ proves attainment and the remaining part of (3). $\square$

## Failure of convergence with zero growth exponent

If $\mathcal L<\infty$, the set of $\xi$ with $\ell(\xi)=0$ for which $A_N(\xi)$ does not converge to $V$ has dimension exactly $\tau$. In the case $\mathcal L=0$ this dimension is attained even with $\limsup_N A_N(\xi)=\infty$ required. Thus a zero growth exponent by itself does not give convergence. If $\mathcal L=\infty$ there are no failures by Theorem 1.

Indeed for $d_j E_j^\tau$ bounded, choose the blocks by rounding down from $Y_j=k_1 d_j^{1/\tau}$ with $k_1>0$ sufficiently small to ensure $D R_j E_j\le c$ and $R_j E_j\le C$. The ratios $R_j^\tau/d_j$ stay bounded below and $\ln d_j/\ln R_j\to\tau$. This gives a fixed positive excess on the inner arcs for all large $j$. When $d_j E_j^\tau\to0$, instead take
$$
 Y_j=d_j^{1/\tau}\min\left(\ln d_j,\ (d_j^{1/\tau}E_j)^{-1/2}\right).
$$
The multiplier tends to infinity subpolynomially, $R_j E_j\to0$, and $R_j^\tau/d_j\to\infty$. In either construction the directions are forced. Apply the grid lemma with $p=\tau$ and remove $\bigcup_{k\ge1}\{\ell\ge1/k\}$, a null set for the constructed measure by Section 1. This proves the lower bounds, and Section 1 gives the matching upper bound.

## A common subsequence without enhancement

For every irrational $\sigma$ there is a subsequence on which $A_N\to V$ uniformly in both shifts. Let $P/Q$ run over convergents with $Q\to\infty$ and round $Y=Q^2$ down to a block. Each in-band direction distinct from $P/Q$ satisfies
$$
 \frac1{dQ}\le |m/d-P/Q|
 \le C/R+1/Q^2\le (CB+1)/Q^2 .
$$
Hence $d\gg Q$, also true for the convergent itself. Since $2\tau<1$, the correction is $O(Q^{2\tau-1})=o(1)$. Off band it vanishes. Nonnegativity then gives $\liminf_N A_N(\xi)=V$ even for arbitrary sequences of the two translations. In particular the exceptional fixed shifts just constructed exhibit actual nonconvergence.

# Rational slope and the original lower limit

Suppose $\sigma=P_0/Q$ in lowest terms. Eventually the selected step is exactly $(Q/R,0)$ since every nonzero $|m-\sigma d|$ is at least $1/Q$. Thus $z_0=0$, and the supremum over translations on each block grows as $R^\tau$ up to constant factors. This follows from (1) and the ability to set $\zeta=0$ afresh. By contrast all fixed second shifts failing convergence to $V$ lie in a set of Hausdorff dimension zero. Indeed for fixed $h>0$ the cover in Section 1 uses only $Q$ arcs of radius $O_h(R^{-1+2\tau})$, summable to every positive power. Take the countable union over $h=1/j$.

For a precise test on an individual orbit, write the rectangle at $z=0$ as $[v_-,v_+]\times[w_-,w_+]$ and $t_*=w_+-\sigma v_-$. Define
$$
 W(t)=(1+|t|)^{-1/2}\min(1,(t_*-t)_+^{3/2}),\qquad
 t_N=\frac R Q\langle Q(L(\sigma)+\xi-\sigma\eta)\rangle .
$$
Then $J(0,t)\asymp W(t)$, including simultaneous vanishing. In fact for $t<t_*$ sufficiently close to $t_*$, set $x=\sigma(v-v_-)$, $y=w_+-w$ and integrate over $x,y\ge0$, $x+y<t_*-t$. Before the fixed prefactor the integral equals $4(t_*-t)^{3/2}/(3\sigma)$. For large negative $t$ the kernel is comparable to $|t|^{-1/2}$ throughout. In between, integration in $w$ gives continuity by the positive-part square root formula, and the integral is strictly positive. Thus
$$
 A_N(\xi)\to V\quad\Longleftrightarrow\quad R^\tau W(t_N)\to0,\qquad
 \ell(\xi)=\limsup_N\frac{\ln(1+R^\tau W(t_N))}{\ln R}.
$$
The logarithmic comparison uses $V>0$ and the absolute remainder. This tests either side of the resonance, including a target approaching the upper endpoint. It does not require density of the nearby grid centers. For instance, **if** their union is dense on every tail, the union of open inner arcs on every tail is dense and open, so a dense countable intersection gives $\ell=\tau$ by the Baire theorem. No such density is assumed or established for the actual constants. The zero-dimensional upper bound alone does not assert nonemptiness.

For every fixed pair of translations the rational case also has $\liminf_N A_N(\xi)=V$. By the stationary action expansion and irrationality proof in *Deterministic cube-root lower tail*,
$$
 L(\sigma)=\Lambda a_*+c_*+O((\ln\Lambda)^2/\Lambda),\qquad
 a_*=b^j\rho_j(u_b)-\sigma b^i\rho_i(u_b),\quad Q\lambda_0 a_*\notin\mathbb Q .
$$
Here $j=i-1$ is the other active level and $\lambda_0$ is the prescribed rational representative. In that proof $a_*$ is irrational because rationality would make the common base of the rationally related powers $\rho_i,\rho_j$ algebraic and its logarithm nonzero algebraic as well. The fixed translations add only a constant. If the signed distances in $t_N$ tended to zero before multiplication by $R/Q$, then $b^N Q\lambda_0 a_*$ would converge modulo one. Its limit must be fixed under multiplication by $b$, hence rational modulo one. Once all signed errors are smaller than $1/(2b)$ they are multiplied by $b$ at each step, so would have to vanish on a tail, impossible for the irrational start. On a subsequence therefore $|t_N|\gg R$ and the correction is $O(R^{\tau-1/2})$. This proves the lower limit.

Finally the expansion of *Dual sums* applies to the original recursion at zero shifts with the same main terms and absolute vanishing error. Combining the two cases without any assumption on the actual arithmetic type gives
$$
 \boxed{\liminf_{N\to\infty} R^3
 \Pr_U\big(F_b(\Lambda U)\le L_b+s/R\big)=c_b s^3 .}
$$
Almost-everywhere convergence in the translation variable does not imply convergence at zero. The upper limit for that particular orbit remains conditional on its signed approaches to resonance when uniform convergence is unavailable.

# Critical examples, checks and scope

For illustration the three critical behaviors can all occur for abstract irrational slopes. Starting after a finite continued fraction prefix, at step $n$ choose the next partial quotient to be
$$
 \left\lfloor q_n^{1/\tau-2} f_n\right\rfloor,\qquad
 f_n=1/n,\quad 1,\quad\text{or}\quad n
$$
using one of the three rules throughout and increasing the prefix if needed. Since the denominators grow at least exponentially, the recurrence gives $q_{n+1}/q_n^{1/\tau-1}\sim f_n$. The convergent error bounds give approximation exponents tending to $1/\tau$, and no other fractions can improve the limsup by Legendre's theorem. This illustrates the three alternatives at the same exponent. It does not identify the slope of either optimizer.

Run with Python 3.10 or later and assertions enabled.

    python3 verify_dual_gap.py | diff - dual-gap-checks.txt
    python3 verify_exceptional_translations.py |
        diff - exceptional-translations-checks.txt

The new checker tests the Hausdorff covering exponent in 90 rational examples, signed grid distances in 2,797 examples including endpoint ties, and 12 synthetic continued fraction steps at $\tau=1/54$. These check arithmetic. The dimension statements use the infinite constructions above.

The probabilities sample the outer scale logarithmically inside a block. The exceptional sets concern a single translation reused on all blocks for a prescribed first shift. The uniform supremum may choose a different translation for every block. No equidistribution on the admissible block orbit is assumed. The exponent $\tau$ and rational denominator $d$ above are independent of the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
