# Smooth local statistics with both translations fixed

Use *Shrinking lower tail* with $\Lambda=\lambda_0 b^N$, $b=2,4$, and put
$$
 \epsilon=\Lambda^{-1/3},\quad R=1/\epsilon,\quad
 M=\Lambda\epsilon=R^2,\quad \mu=\Lambda\epsilon^2=R .
$$
Use unshifted lifts $f,g$ at the two active levels and add prescribed translations $\eta,\xi$, which may vary with the block. With signed circle representatives write
$$
 Z(u)=\epsilon^{-1}(u-u_b,\langle f(u)+\eta\rangle,
                         \langle g(u)+\xi\rangle).
$$
For a real smooth compactly supported test function $P(z,v,w)$ define
$$
 I(P)=\epsilon^{-3}\int_1^b P(Z(u))\,\omega(u)\,du,\qquad
 \omega(u)=1/(u\ln b).
$$
Only the local chart near $u_b$ is needed. Let $e(t)=\exp(2\pi\mathrm i t)$, $\sigma=V_j/V_i$ and
$$
 L(a)=g(u_a)-a f(u_a),\qquad g'(u_a)/f'(u_a)=a
$$
for $a$ near $\sigma$. This is the exact action in *One-shift covariance at growing scales*.

**Lemma.** Put $D=V_i/K$, $\omega_b=\omega(u_b)$ with $K=h_j''(u_b)-\sigma h_i''(u_b)>0$ as in *Critical covariance*. For $x>0$ set
$$
 W(x,y)=\frac{\omega_b}{\sqrt{Kx}}
 \int_{\mathbb R^2}P(Dy/x,v,w)e(x(\sigma v-w))\,dv\,dw .
$$
For fixed $0<\delta<1<T$ and sufficiently large fixed $C$ depending on the support,
$$
 \begin{aligned}
 I(P)={}&\omega_b\int_{\mathbb R^3}P+
 \frac{2}{R}\operatorname{Re}
 \sum_{\substack{\delta R<h\le TR\\ |p-\sigma h|\le Ch/R}}
 W(h/R,p-\sigma h)\\
 &\hspace{16mm}\cdot e\big(h L(p/h)+h\xi-p\eta+1/8\big)
 +O_P(\sqrt\delta+T^{-2})+o_{P,\delta,T}(1).
 \end{aligned} \tag{1}
$$
The errors are uniform in both translations.

**Proof.** In the local scale variable $z=(u-u_b)/\epsilon$, periodize the test in its two phase coordinates. For large $R$ only the signed representatives can meet the support. After cancelling the Jacobians the contribution of $(p,h)$ is
$$
 e(h\xi-p\eta)\int e(hg(u)-pf(u))A_{p,h}(z)\,dz,\qquad
 A_{p,h}(z)=\omega(u)\int P(z,v,w)e((pv-hw)/R)\,dv\,dw.
$$
This expansion converges absolutely for each block, and the amplitude with any fixed number of $z$ derivatives is $O_{P,n}((1+(|p|+|h|)/R)^{-n})$ for every fixed $n$ by integration by parts. The zero mode gives the stated volume up to $O_P(1/R)$. Use conjugacy for $h<0$.

Outside the indicated slope band for $h\ge1$, $d=|p-\sigma h|>Ch/R$. The derivative in $z$ of $hg-pf$ has magnitude $\gg Md$ since $g'/f'=\sigma+O(1/R)$ on the chart. The next two derivatives are $O(Md)$ by $h/R<d/C$ and the lift estimates. Integrating twice by parts gives $O_P((Md)^{-2})$. The sum over $p$ of $d^{-2}$ outside the band is $O(1+(R/h)^2)$, and we retain an additional amplitude factor $(1+h/R)^{-2}$. Hence the full cost is $O_P(R^2/M^2)=o(1)$. For $h=0$, $p\ne0$ the same argument gives $O_P(M^{-2})$ in total.

Inside the band the second derivative in $z$ is comparable to $h\mu$ by the positive curvature. The integral second derivative bound gives $O_{P,n}((hR)^{-1/2}(1+h/R)^{-n})$ by splitting at first derivative of magnitude $\sqrt{hR}$ and integrating by parts outside. There are $O(1+h/R)$ terms per $h$. Thus the two tails cost $O_P(\sqrt\delta+T^{-2})$ using $n=4$.

On the remaining strip the stationary point in an extended chart lies at $z=D(p-\sigma h)/(h/R)+O_P(\epsilon\ln(2/\epsilon))$ with curvature after division by $h\mu$ equal to $K+O_P(\epsilon)$. Apply the stationary estimate (9) of *Translated variance* with parameter $h\mu\asymp_{\delta,T}R^2$. Inside the amplitude we can replace $p/R$ by $\sigma h/R$ with error $O_{P,T}(1/R)$. The resulting term is the one in (1) with additive error $o_{P,\delta,T}(1/R)$, including stationary points outside the support by smooth zero extension. Summing $O_{\delta,T,P}(R)$ terms proves the lemma. $\square$

# Removing the noncentral frequencies

Consider the compact strip in (1). Put $x=h/R$, $y=p-\sigma h$ and
$$
 \mathcal L_R=\{(h/R,p-\sigma h):h,p\in\mathbb Z\},\qquad
 \Phi(x,y)=R xL(\sigma+y/(Rx)).
$$
The translation part $h\xi-p\eta$ is affine in these coordinates. The weight $W$ is continuous and vanishes outside $|y|\le Cx$ on this strip, increasing $C$ if necessary. We may take a full fixed rectangle and approximate the weight by constants on subrectangles. The normalized count is bounded since there are only $O_T(1)$ possible $p$ per $h$.

**Claim.** For irrational $\sigma$ the entire sum in (1) with its prefactor tends uniformly to zero at fixed cutoffs. For rational $\sigma$ this holds after removing the points with $y=0$.

**Proof.** Take a primitive step $(d/R,m-\sigma d)=\lambda(u,v)$, where $d\ge1$, $u^2+v^2=1$ and
$$
 R^{-1}\le\lambda\ll R^{-1/2}.
$$
For irrational slope use Dirichlet approximation up to $\lfloor\sqrt R\rfloor$ and remove common factors. For rational slope $\sigma=P_0/Q$ in lowest terms use the horizontal step $(Q/R,0)$. On each line in this direction $Z_0=vx-uy$ is constant. In the irrational case remove lines with $|Z_0|<\kappa$ for a small fixed $\kappa>0$. Since the covolume is $1/R$, adjacent lines have spacing $1/(R\lambda)$ by primitivity. Thus $O(1+\kappa R\lambda)$ removed lines each have $O(1/\lambda)$ points, at a normalized cost $O(1/(R\lambda)+\kappa)$. We have $R\lambda\to\infty$ since otherwise a bounded positive denominator $d$ would give $\|d\sigma\|\to0$ along a subsequence. In the rational case retain all lines except $y=0$. On the retained ones $|Z_0|\ge1/Q$.

Write $\partial=u\partial_x+v\partial_y$. By the local inverse bounds of *One-shift covariance at growing scales*, $L^{(j)}(a)=O_j(\Lambda)$ for $2\le j\le5$ on a fixed neighborhood of $\sigma$, and
$$
 L''(a)/\Lambda\to -1/A,\qquad A=K/V_i^2>0
$$
uniformly for $a=\sigma+O(1/R)$. Indeed $L'(a)=-f(u_a)$ and the second derivative is the negative reciprocal curvature of $g\circ f^{-1}$ at $f(u_a)$. The phase itself must be retained because its absolute Taylor remainder need not be small.

We compute derivatives along a line exactly. For $a=\sigma+y/(Rx)$ the argument of $L$ at $(x+ut,y+vt)$ is
$$
 a+\frac{Z_0 t}{Rx^2(1+ut/x)} .
$$
Multiplication by $R(x+ut)$ makes the constant and first Taylor terms affine in $t$. Extracting the fifth coefficient gives
$$
 \partial^5\Phi
 =5! R x\sum_{j=2}^5\frac{L^{(j)}(a)}{j!}
 \left(\frac{Z_0}{Rx^2}\right)^j
 \binom{1-j}{5-j}(u/x)^{5-j}.
$$
The $j=2$ term is $-60 L''(a)Z_0^2 u^3/(R x^6)$. Relative to it the other terms are $O((Ru)^{2-j})$, uniformly on the retained lines. Here $1/(Ru)=\lambda/d\le\lambda$ even for nearly vertical steps. Therefore the absolute fifth derivative in integer step units, including the affine translation, is comparable to
$$
 B_R=R^2\lambda^5 u^3
$$
on each retained line. On intervals of length $O(N_0)$ with $N_0=1/\lambda$, we have
$$
 B_R\ll R^{-1/2},\qquad N_0^5 B_R=R^2 u^3
 \ge 1/(R\lambda^3)\gg R^{1/2}.
$$
The fixed fifth derivative test in Section 2 of *One-shift covariance at growing scales* gives $o(N_0)$ uniformly, including shorter intersections with any fixed subrectangle. The number of lines meeting the rectangle is $O(1+R\lambda)$. Summation and division by $R$ give $o(1)$ on the retained lines. Send $\kappa\downarrow0$ in the irrational case. This proves the claim without any condition on the quality of rational approximation. $\square$

# The central line and its sign

For $\sigma=P_0/Q$ define the exact phase and its scaled signed distance by
$$
 \theta=L(\sigma)+\xi-\sigma\eta,\qquad
 \zeta=\frac{R}{Q}\langle Q\theta\rangle ,
 \qquad \langle t\rangle\in[-1/2,1/2).
 \tag{2}
$$
Integer choices of lifts do not change $\zeta$. Write $t_+^{-1/2}$ for $t^{-1/2}$ when $t>0$ and zero otherwise.

**Theorem 1.** For every fixed real smooth compactly supported $P$,
$$
 I(P)=\omega_b\int_{\mathbb R^3}P+
 \begin{cases}
 0&\sigma\ \text{irrational},\\
 \displaystyle\frac{\omega_b}{Q}\sqrt{\frac2K}
  \int_{\mathbb R^2} P(0,v,w)(w-\sigma v-\zeta)_+^{-1/2}\,dv\,dw
     &\sigma=P_0/Q
 \end{cases}
 +o(1) . \tag{3}
$$
The error is uniform in both translations. In particular the additional measure is positive and supported on $z=0$.

**Proof.** The irrational case follows by taking the two cutoffs to their limits in (1) after the claim. In the rational case $y=0$ means $Q\mid h$ and $p=\sigma h$. On this progression $e(h\theta)=e((h/R)\zeta)$. At fixed cutoffs the central part in (1) is
$$
 \frac2Q\operatorname{Re}\int_\delta^T
 W(x,0)e(x\zeta+1/8)\,dx+o(1)
$$
uniformly in $\zeta$. For bounded $\zeta$ this is Riemann summation with mesh $Q/R$. For $|\zeta|\to\infty$ the integral vanishes by integration by parts. The normalized sum also vanishes by partial summation, since the geometric sums have magnitude $O(R/(Q|\zeta|))$ for $0<|Q\zeta/R|\le1/2$. These two cases prove uniformity by subsequences. The integral extends to the full half-line with uniformly small tails by the rapid decay of the section transform and integrability of $x^{-1/2}$ at zero.

To evaluate the real part, insert a factor $\exp(-2\pi a x)$ for $a>0$. For $t=w-\sigma v-\zeta$ the scalar integral is
$$
 2\operatorname{Re}\int_0^\infty x^{-1/2}
 e(1/8-xt)\exp(-2\pi a x)\,dx
 =\sqrt2\operatorname{Re}\left(e(1/8)(a+\mathrm i t)^{-1/2}\right)
$$
by the gamma integral with the principal square root. At $t>0$ it tends to $\sqrt2\,t^{-1/2}$, at $t<0$ to zero. Its absolute value is at most $\sqrt2\,|t|^{-1/2}$ off zero, locally integrable in the section variables. Fubini for $a>0$ and dominated convergence as $a\downarrow0$ now give (3), since the undamped integral with the section transform already converges absolutely. This calculation is an identity at each $\zeta$, so the uniform error above is unchanged. $\square$

# The actual lower event

Use $X(u)$ either for the phase model of *Distribution* with arbitrary prescribed shifts on all levels, or for $F_b(\Lambda u)$ of the original recursion with all shifts zero. Let $U$ have density $\omega$ on $[1,b]$. Use the two active levels $i,j=i-1$ of *Shrinking lower tail*, with $i=8,5$ for $b=2,4$ respectively. Recall the positive scale slope magnitudes $\alpha,\gamma$, the phase slope magnitudes $A_l,B_l$ and
$$
 \begin{aligned}
 T_l(v)&=\max(A_l v,-B_l v),\qquad W_l=1/A_l+1/B_l,\\
 \mathcal K&=\{(z,v,w):\alpha z+T_i(v)\le1,\ -\gamma z+T_j(w)\le1\},\\
 c_b&=\omega_b\operatorname{vol}(\mathcal K)
     =\omega_b W_i W_j\frac{(\alpha+\gamma)^3}{6\alpha^2\gamma^2}.
 \end{aligned}
$$
Its section at zero is a rectangle. Write
$$
 [a,c]=[-1/B_i,1/A_i],\quad [d,f_0]=[-1/B_j,1/A_j].
$$
For a real $t$ let $t_+=\max(0,t)$.

**Theorem 2.** Uniformly for $s$ in each compact subset of $(0,\infty)$ and for every choice of translations in the phase model, the normalized probability satisfies
$$
 \Lambda\Pr_U(X(U)\le L_b+s\Lambda^{-1/3})
 = c_b s^3+
 \begin{cases}
 0&\sigma\ \text{irrational},\\
 Q^{-1}s^{3/2}J_b(\zeta/s)&\sigma=P_0/Q
 \end{cases}
 +o(1), \tag{4}
$$
where the original recursion uses (2) at zero shifts and
$$
 \begin{aligned}
 J_b(t)&=\omega_b\sqrt{2/K}\int_a^c\int_d^{f_0}
                 (w-\sigma v-t)_+^{-1/2}\,dw\,dv\\
 &=\frac{4\omega_b}{3\sigma}\sqrt{2/K}
 \big((f_0-\sigma a-t)_+^{3/2}-(f_0-\sigma c-t)_+^{3/2}\\
 &\hspace{36mm}-(d-\sigma a-t)_+^{3/2}+(d-\sigma c-t)_+^{3/2}\big).
 \end{aligned} \tag{5}
$$
In particular $J_b(t)>0$ exactly for $t<f_0-\sigma a$. It is continuous and tends to zero at both infinities.

**Proof.** First take the test $\mathbf1_{s\mathcal K}$ in (3). For each fixed $s$ this is justified by smooth upper and lower approximations differing only in an arbitrarily thin boundary neighborhood. Their volume difference tends to zero. On the plane $z=0$ the boundary meets the plane only on the four section edges, so the planar area of that neighborhood also tends to zero. For any measurable planar set $E$ in a common bounded box and every $h>0$,
$$
 \int_E(w-\sigma v-\zeta)_+^{-1/2}\,dv\,dw
 \ll\sqrt h+h^{-1/2}|E| .
$$
Indeed integrate in $w$ on the part where the positive argument is below $h$ and use the supremum bound elsewhere. This proves uniform negligibility of the boundary error even when $\zeta$ varies. The resulting section integral at $z=0$ scales as $s^{3/2}J_b(\zeta/s)$ by substitution. Integrating twice gives (5). Its support and strict positivity follow from the maximum of $w-\sigma v$ on the rectangle and positivity in its interior. The limit at negative infinity follows directly from the bounded rectangle. Uniformity in $s$ follows by bracketing with a finite mesh of dilations since the limiting expressions are uniformly continuous in $s$ on compact positive ranges, uniformly in $\zeta$. For this continuity first restrict $\zeta$ to a compact range and then use the vanishing tails.

By the localization in *Shrinking lower tail*, the phase model is bounded below by $E_b(u)$, whose minimum $L_b$ occurs only at $u_b$, with a linear gap locally. The inactive levels have a uniform strict margin nearby. The two transverse ties then force the signed active offsets to be $O(\epsilon)$ on the lower event. For the original recursion one uses the same localization since
$$
 \sup_{1\le u\le b}|F_b(\Lambda u)-X_{\mathrm{phase},0}(u)|
     \ll(\ln\Lambda)^2/\Lambda=o(\epsilon^2)
$$
by *Quantitative outer-scale convergence*. Thus for either observable the event lies in a common bounded set of scaled coordinates. On that set,
$$
 X(u)=L_b+\epsilon\max(\alpha z+T_i(v),-\gamma z+T_j(w))+O(\epsilon^2).
$$
These local arguments use only smallness of the threshold, so apply equally to $s<1$. Increase the bounded set to include all slightly enlarged dilations under consideration. The event is now bracketed by membership of $Z$ in $(s\pm C\epsilon)\mathcal K$ in the chart, with the respective signs. The uniform estimate for dilations and continuity above prove (4). $\square$

## Consequences for the minimum and the unshifted sequence

For every fixed $s>0$ the positive lower term $c_b s^3$ in (4) ensures a nonempty lower event on **every** sufficiently late block. The original recursion is bounded below by $L_b-O((\ln\Lambda)^2/\Lambda)$. Hence
$$
 \boxed{\min_{1\le u\le b}F_b(\Lambda u)-L_b=o(\Lambda^{-1/3}).} \tag{6}
$$
Indeed multiply by $\Lambda^{1/3}$ and let $s\downarrow0$ after taking the upper limit. The phase model satisfies the same upper estimate uniformly over all shifts, with exact lower bound $L_b$. This improves the big-oh bound of *Shrinking lower tail*. The positive lower bound at order $1/\Lambda$ of *Finite lower edge* for the original recursion is consistent with (6).

At rational slope the correction in (4) cannot be dropped uniformly in prescribed shifts. They can be chosen on each block to set $\zeta=0$, or to realize any fixed real $\zeta$ eventually. For the original zero shifts, (5) gives a precise condition for a positive upper limit of the correction at fixed $s$. There must exist a subsequence on which $\zeta$ tends to a finite value strictly below $s(f_0-\sigma a)$. The existence of such a subsequence is not asserted.

In fact for the original recursion the lower limit in (4) always equals $c_b s^3$. Only rational slope needs proof. Use $r=\rho_i(u_b)$, $q=\rho_j(u_b)$ and
$$
 a_*=b^j q-\sigma b^i r .
$$
From the lift formula of *Shrinking lower tail*,
$$
 L(\sigma)=\Lambda a_*+c_*+O((\ln\Lambda)^2/\Lambda)
$$
for a fixed $c_*$ after choosing consistent lifts. Indeed the $\ln\Lambda$ terms at $u_b$ cancel since $V_j=\sigma V_i$. Moving to the exact stationary point costs $O((\ln\Lambda)^2/\Lambda)$ by the displacement $O(\ln\Lambda/\Lambda)$ and the vanishing principal derivative there.

The number $a_*$ is irrational by the rational logarithm argument in *Recurrence of microscopic lower events*. For clarity write $r=x^{P_0}$, $q=x^Q$ with $x>1$. Rational $a_*$ would make $x$ algebraic because $P_0<Q$. But $I(q)=b I(r)$ for $I(t)=1-t+t\ln t$, and strict convexity gives $q<1+b(r-1)$. Hence
$$
 0<b(r-1)-(q-1)=(b P_0 r-Qq)\ln x.
$$
This would make $\ln x$ nonzero algebraic, contrary to Hermite–Lindemann. The admissible $\lambda_0$ is rational by *Attainable*, so $Q\lambda_0 a_*$ is irrational.

If $\|Q L(\sigma)\|\to0$, the sequence $b^N Q\lambda_0 a_*$ modulo one would converge to $-Qc_*$ modulo one. A limit must be fixed by multiplication by $b$, hence rational modulo one. Once the signed errors from that limit stay below $1/(2b)$, each is multiplied by $b$ at the next step with no wrap. They must vanish identically on the tail, contradicting irrationality. Thus the distances stay bounded below on a subsequence. There $|\zeta|\to\infty$ and the correction vanishes, proving the lower limit claim.

# Directed checks and limitations

Run with Python 3.10 or later and assertions enabled.

    python3 verify_shrinking_lower_tail.py |
        diff - shrinking-lower-tail-checks.txt
    python3 verify_cube_root_tail.py | diff - cube-root-tail-checks.txt

The checker reuses the certified refinements of *Finite part of the two-phase variance*, with directed integer intervals in units of $2^{-240}$. It encloses square roots by integer square roots of the rescaled endpoints, rounding the upper value outwards. Strict Farey brackets exclude denominators through $10^{16}$ at either optimizer. The checker evaluates (5) at zero and bounds the full profile by
$$
 J_b(t)\le U_b=2\omega_b W_i\sqrt{2W_j/K}
$$
by integrating the kernel over an interval of length $W_j$ in $w$. Rounded outwards, the results are

$$
\begin{array}{c|rrr}
 b & c_b & J_b(0) & U_b\\ \hline
 2 &(16060732501,16060732502)&(1087482,1087483)&(2087138,2087139)\\
 4 &(5575412510,5575412511)&(288075,288076)&(521581,521582)
\end{array}
$$

Thus at $s=1$ the possible rational term is less than $2.088\cdot10^{-10}$ for both ratios. This does not bound the remainder or determine either optimizer's arithmetic type. No first block is certified. The estimates do not cover $s$ shrinking with the block or establish a fixed power improvement in (6).

The probability in (4) samples the outer scale logarithmically inside a block. It imposes no law on the translations and assumes no equidistribution of the prescribed block orbit. It yields no assertion for exceptional tuples of selected spaces.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
