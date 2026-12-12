# Fixed frequencies at the critical scale

Use *Finite part of the two-phase variance* (abbreviated *Finite part*) with the same uniform translations $\eta,\xi$ across blocks and thresholds. For $s>0$ put
$$
 a_s=\epsilon^{-3}\Pr_U(X_{\eta,\xi}(U)\le L_b+s\epsilon),\qquad
 S_s(z)=W_iW_j[s-\alpha z]_+[s+\gamma z]_+ .
$$
Write $c_{p,h}(s)$ for the coefficient of $e(-p\eta+h\xi)$ in $a_s$. We keep the normalization $\epsilon^{-3}$ even when $s\ne1$. In this section $\epsilon\to0$, $\mu=\Lambda\epsilon^2\to\tau\in(0,\infty)$, and the threshold parameters belong to a fixed compact subset of $(0,\infty)$.

**Lemma.** For fixed integers $p,h$ with $h>0$,
$$
 \mu c_{p,h}(s)\overline{c_{p,h}(t)}
 \longrightarrow
 \begin{cases}
 0 & p\ne h\sigma,\\
 \tau\omega_b^2 J_s(h\tau)\overline{J_t(h\tau)} & p=h\sigma ,
 \end{cases}
 \quad
 J_s(x)=\int_{\mathbb R} S_s(z)e(xKz^2/2)\,dz .
$$
The convergence is uniform in the thresholds.

**Proof.** Use (1) of the preceding paper on a fixed chart containing all these supports with a margin. Its validity follows by scaling the single-threshold localization by $s$, using $z=(u-u_b)/\epsilon$ throughout. The rectangle lengths now have $s$ in place of 1 in the limiting positive parts. The amplitude therefore converges uniformly to $\omega_b S_s$ and is uniformly Lipschitz for fixed $p,h$. When $p\ne h\sigma$, the phase derivative in $z$ has size comparable to $\Lambda\epsilon |h\sigma-p|\to\infty$, with bounded second derivative. One integration by parts proves the first case.

Otherwise the linear term of the principal phase vanishes. With $\phi(u)=hg(u)-pf(u)$ the lift estimates give
$$
 \phi(u_b+\epsilon z)-\phi(u_b)
 =h\mu K z^2/2+O_{p,h}(\epsilon\ln\Lambda+\mu\epsilon)
$$
uniformly on the chart. The error tends to zero, and the common factor $e(\phi(u_b))$ cancels in the product. This proves the lemma. $\square$

At rational slope $P/Q$ the resulting correction to a stationary-phase calculation for the full covariance is
$$
 R_\tau(s,t)=2\omega_b^2\sum_{k\ge1}
 \left(\tau\operatorname{Re}\big(J_s(kQ\tau)\overline{J_t(kQ\tau)}\big)
             -\frac{S_s(0)S_t(0)}{KkQ}\right).
$$
This series converges absolutely and continuously for $\tau>0$ and extends continuously by zero at infinity. Indeed the quadratic stationary-phase estimate (9) of *Translated variance* gives
$$
 J_s(x)=e(1/8)S_s(0)/\sqrt{xK}+O(\ln(2+x)/x),\qquad x\ge1 ,
$$
uniformly in $s$. The summands for $kQ\tau\ge1$ are thus $O(\ln(2+kQ\tau)/(kQ\sqrt{kQ\tau}))$, summable uniformly on each $\tau\ge\tau_0>0$ using the boundedness of $\ln(2+x)/x^{1/4}$ for $x\ge1$. The remaining finite terms are continuous by integration. Identifying the full covariance requires separate control of frequencies growing with $1/\epsilon$.

# Joint expansion

Let $b=2,4$, $\Lambda=\lambda_0 b^N$, $\epsilon\to0$ and $\mu=\Lambda\epsilon^2\ge\mu_0>0$. Fix $r\ge1$ bounding all thresholds in the compact set. All error estimates below are uniform on this set and for this full range of $\mu$. The scale $U$ has density $\omega(u)=1/(u\ln b)$ on $[1,b]$. The covariance is over independent uniform $\eta,\xi$ on the circle added at levels $i,j$ respectively. All other translations are prescribed independently of the two shifts.

Write $D=V_i/K$, $B_0=2\omega_b^2/K$ as in *Finite part*. The limiting section $P_s(z)$ is empty outside $I_s=[-s/\gamma,s/\alpha]$. On $I_s$ it is the product of the intervals
$$
 V_s(z)=(s-\alpha z)[-1/B_i,1/A_i],\qquad
 W_s(z)=(s+\gamma z)[-1/B_j,1/A_j].
$$
Here the argument distinguishes these intervals from the constants $V_i,W_i,W_j$. Define
$$
 \begin{aligned}
 H_s(x,z)&=\int_{P_s(z)} e(x(\sigma v-w))\,dv\,dw,\\
 F_{st}(x,z)&=\operatorname{Re}(H_s(x,z)\overline{H_t(x,z)}),\qquad
 G_{st}(z)=S_s(z)S_t(z).
 \end{aligned}
$$
The interval centers matter when $s\ne t$. The product of absolute values would discard their relative phase. Uniformly, $F_{st}=G_{st}+O(x^2)$ near zero by the cosine expansion, and $F_{st}\ll\min(1,x^{-4})$ by the interval transforms.

Use the exceptional fraction of *Finite part* at gap $r\epsilon$, equivalently the unique reduced $P/Q$ if present with
$$
 Q<1/(16\sqrt{r\epsilon}),\qquad
 P/Q\in\operatorname{range}_{|z|\le20000r}(g'/f')+[-r\epsilon,r\epsilon].
$$
The range including the enlargement has length at most $226r\epsilon$ eventually, by the same strict curvature margins since $\ln\Lambda/\Lambda=o(\epsilon)$ here. Put
$$
 z_{p,h}=D(p/h-\sigma)/\epsilon,\qquad
 E_{st}=B_0 G_{st}(z_{P,Q})\frac{\ln(1/(Q\epsilon))}{Q}
$$
with zero term if absent. The logarithm uses the common reference gap $\epsilon$. Enlarging $r$ by a fixed factor changes $E_{st}$ by $o(1)$ at most. Indeed any direction with nonzero product is in both enlarged ranges by the derivative expansion below. A changed cutoff can only affect a contributing denominator of order $\epsilon^{-1/2}$.

**Theorem 1.** For irrational $\sigma$, including arbitrarily good rational approximations,
$$
 \mu\operatorname{Cov}(a_s,a_t)=E_{st}+C_\infty(s,t)+o(1),\qquad
 C_\infty(s,t)=\frac{B_0}{D}\int_0^\infty\int_{\mathbb R}F_{st}(x,z)\,dz\,dx . \tag{1}
$$
For rational $\sigma=P/Q$ in lowest terms,
$$
 \mu\operatorname{Cov}(a_s,a_t)=E_{st}+C_Q(s,t)+R_\mu(s,t)+o(1), \tag{2}
$$
where $R$ is the series of Section 1 and
$$
 \begin{aligned}
 C_Q(s,t)=\frac{B_0}{Q}\bigg(&\gamma_{\rm E}G_{st}(0)
 +\int_0^\infty(F_{st}(x,0)-G_{st}(0)\mathbf1_{x\le1})\frac{dx}{x}\\
 &+\int_0^\infty\sum_{m\ne0}F_{st}\left(x,\frac{Dm}{Qx}\right)\frac{dx}{x}\bigg).
 \end{aligned} \tag{3}
$$
Here $\gamma_{\rm E}$ is Euler's constant. All integrals are absolutely convergent. If $\mu\to\tau\in(0,\infty]$, the finite part tends uniformly to the stated continuous kernel with $R_\tau$ in (2), including $R_\infty=0$. For the raw joint moment, add $\mathbb E a_s\,\mathbb E a_t$ to the covariance. The exact means are the zero modes and satisfy $\mathbb E a_s=c_b s^3+O(\epsilon)$ by integrating the exact sections, with $c_b=\omega_b\int S_1(z)\,dz$. When scaling by unbounded $\mu$ the exact centering should be retained.

## Proof of the frequency reduction

The modes at $h=0$, excluding the constant, contribute $O(1/\Lambda)$ after scaling by $\mu$. Those with $|h|>T/\epsilon$, $T$ sufficiently large, contribute $O(T^{-2})$. These are the Section 1 bounds of *Finite part* applied by Cauchy–Schwarz. For clarity on their uniformity, the exact high frequency estimate of *Translated variance* uses monotonicity of the endpoint maps, curvature comparable to $1/\Lambda$, and $O(1+\Lambda s\epsilon)$ crossings. Each persists for $\mu\ge\mu_0$ because $\Lambda\epsilon\to\infty$ uniformly. With $M=\Lambda\epsilon$, integration by parts at the endpoints and the second derivative bound there still give
$$
 M|\widehat a_s(h;\eta)|\ll (h\epsilon)^{-2}
 (1+M\sqrt{h/\Lambda}+\sqrt{\Lambda/h})
$$
for the coefficient in $\xi$ alone, absorbing bounded powers of $s$ and $1/s$. Squaring, applying Parseval in $\eta$ and summing gives the asserted tail. The $h=0$ estimate uses the same bounded variation argument as before. It also shows that replacing covariance by the average over $\eta$ of the conditional covariances changes the scaled result by $o(1)$.

We claim the scaled covariance equals
$$
 B_0\sum_{h\ge1}\frac1h\sum_{p\in\mathbb Z} F_{st}(\epsilon h,z_{p,h})
 +\mathbf1_{\sigma\ \mathrm{rational}}R_\mu(s,t)+o(1), \tag{4}
$$
where the correction is omitted entirely in the irrational case. The sum above $T/\epsilon$ is $O(T^{-3})$ since at most $O(1+\epsilon h)$ indices contribute. For $h\le T/\epsilon$ use the near band $|p-\sigma h|\le C\epsilon h$ of *Finite part* with $C$ enlarged to cover the common chart with room. There
$$
 g'/f'=\sigma+\epsilon z/D+O(\epsilon^2+\ln\Lambda/\Lambda).
$$
Outside the band integration by parts gives $|c_{p,h}(s)|\ll1/(M|p-\sigma h|)$. For $h>L$ its scaled squared sum through $T/\epsilon$ is
$$
 \ll T/M+1/(\mu L),
$$
by summing the inverse squared distances. For each fixed $h\le L$, the off-band distances stay bounded away from zero for small $\epsilon$, since an exact resonance is inside the band. Their scaled contribution is $O_L(1/\Lambda)$. Thus the outer modes disappear as $\epsilon\to0$ and then $L\to\infty$. This split avoids an error of order $1/\mu$ at critical scaling.

In the band, use the same stationary phase for both thresholds at frequency $h\mu\ge1$. The stationary point depends only on $(p,h)$ and the lifts. It is $z_{p,h}+O(\epsilon\ln(2/\epsilon))$ in an extended chart, with normalized curvature $K+O(\epsilon)$. The estimates of *Finite part*, Section 3, hold since $\ln\Lambda/(\Lambda\epsilon)=O_{\mu_0}(\epsilon\ln(2/\epsilon))$. The two amplitudes have uniformly Lipschitz zero extensions with values $\omega_b H_s(\epsilon h,z_{p,h})+O_T(\epsilon\ln(2/\epsilon))$ and the corresponding expression for $t$. The oscillatory factors cancel. Consequently
$$
 2\mu\operatorname{Re}(c_{p,h}(s)\overline{c_{p,h}(t)})
 =\frac{B_0}{h} F_{st}(\epsilon h,z_{p,h})
 +O_T\left(\frac{\epsilon\ln(2/\epsilon)}h+
             \frac{\ln(2+h\mu)}{h\sqrt{h\mu}}\right).
$$
There are $O_T(1)$ pairs per $h$. For $h>L\ge1/\mu_0$ the first error sums to $o_T(1)$ and the second to $O_{T,\mu_0}(L^{-1/4})$. For fixed $h\le L$ only exact resonances eventually lie in the band. On bounded $\mu$ intervals the proof in Section 1 applies uniformly with $\tau$ replaced by $\mu$ in the approximation. Subtracting the corresponding lattice term gives precisely the summand of $R_\mu$ up to $o(1)$. For $\mu\to\infty$ the difference and that summand both vanish by stationary phase. Together these bounds are uniform for $\mu\ge\mu_0$ by subsequence extraction. Use the uniform series tail from Section 1, then let $L$ and finally $T$ grow. This proves (4).

## Passage from the sum to the kernels

For irrational $\sigma$ restrict first to $\delta<\epsilon h\le T$. The continuous periodic functions
$$
 (x,y)\longmapsto x^{-1}\sum_p F_{st}(x,D(p-y)/x)
$$
on this strip form a compact family in the uniform norm by joint continuity and compact threshold ranges. Averaging at $(\epsilon h,\sigma h)$ with weight $\epsilon$ therefore gives the integral over $x$ and one period in $y$, uniformly by a finite net and the geometric-sum argument of *Finite part*. Unfolding yields (1) restricted to the strip. This averages frequency indices within each block.

For $\epsilon h\le\delta$, reduced denominators in $[A,2A)$ with $A\ge1/(16\sqrt{r\epsilon})$ give at most $O(\epsilon A^2)$ relevant fractions by separation. Each costs $O((1+\ln(\delta/(\epsilon A)))/A)$ from multiples for $A\le\delta/\epsilon$. Dyadic summation gives $O(\delta)$. For the one smaller direction the expansion at zero and harmonic summation give its contribution including $B_0$ as
$$
 E_{st}+\frac{B_0G_{st}(z_{P,Q})}{Q}(\ln\delta+\gamma_{\rm E})
             +O(\delta^2/Q+\epsilon/\delta).
$$
Here $Q\epsilon\to0$, and $Q\to\infty$ along occurrences by irrationality. This proves (1) after $\delta\downarrow0$ and $T\to\infty$.

For rational $\sigma$, eventually the selected direction is $\sigma$ itself. Write $m=Qp-Ph$. On $m=0$ subtract the constant $G_{st}(0)$ for $x\le1$ before summing on mesh $Q\epsilon$. The removed harmonic sum gives $E_{st}$ and the Euler term. The remaining integrand is $O(x)$ at zero after division by $x$. Each $m\ne0$ determines one residue class of $h$ modulo $Q$, and contributes only for $x\ge D|m|/(Q\max_{z\in I_r}|z|)$. There are finitely many classes counted with their $m$ on a bounded strip and $O_Q(1+x)$ terms at large $x$, each $O(x^{-4})$. The Riemann sums thus give (3) with uniform tails as in (4), using joint continuity away from the fixed cutoff at 1. This also proves continuity of the integral formulas. $\square$

# Evaluation and positivity

For $s>0$ and $z\in I_s$ let $P_s^*(y,z)$ be the density of $\sigma v-w$ under ordinary area on $P_s(z)$, extended by zero. This is the convolution of the indicators of $\sigma V_s$ and $-W_s$ divided by $\sigma$. Parseval on the real line and symmetry of the real part give
$$
 C_\infty(s,t)=\frac{\omega_b^2}{V_i}
 \iint P_s^*(y,z)P_t^*(y,z)\,dy\,dz. \tag{5}
$$
In particular the kernel is strictly positive definite on every finite list of distinct positive thresholds. For any nonzero real combination, take the largest threshold with nonzero coefficient. On a positive-length strip near the right end of its scale interval only that term survives, with nonzero density on an open set. Equation (5) also gives positive entries since the two sections have overlapping interior near $z=y=0$.

## A finite formula

Restrict to $I_{\min(s,t)}$ and form four intervals
$$
 \sigma V_s,\quad -W_s,\quad -\sigma V_t,\quad W_t
$$
with ordered endpoints $a_{j,0}(z),a_{j,1}(z)$ for $1\le j\le4$. Let $L_\delta(z)=-\sum_j a_{j,\delta_j}(z)$ for $\delta\in\{0,1\}^4$. Then
$$
 C_\infty(s,t)=\frac{\omega_b^2}{6V_i\sigma^2}
 \sum_\delta(-1)^{|\delta|}
 \int_{I_{\min(s,t)}}[L_\delta(z)]_+^3\,dz. \tag{6}
$$
Indeed the inner product in (5) is the convolution of these four interval indicators at zero divided by $\sigma^2$. Translate their lower ends to zero and use inclusion-exclusion on the upper constraints in the volume below a given sum. The unrestricted simplex volume is the fourth power of the positive part divided by $24$. Differentiation gives (6). Each $L_\delta$ is affine. With endpoint values $a,c$, its average positive cube is $([c]_+^4-[a]_+^4)/(4(c-a))$ for $a\ne c$ and $[a]_+^3$ otherwise. This eliminates oscillatory quadrature.

## Rational slope

For real coefficients $d_j$ at distinct thresholds $s_j$ the divergent part of (2) has rank one, proportional to $(\sum_j d_j S_{s_j}(0))^2$. On the subspace
$$
 \sum_j d_j s_j^2=0
$$
the finite kernel $C_Q+R_\tau$ is strictly positive definite. In fact, in the quadratic form the Euler term, the integral subtraction and the subtraction in $R_\tau$ all vanish. The remaining central terms are nonnegative integrals or sums of squared moduli, since each product then combines into a square. At $\tau=\infty$ the entire $R$ term is zero. The off-center term alone is strictly positive on all nonzero combinations. Take $m=1$ and let $s_*$ be the largest threshold carrying a nonzero coefficient. Just above $x=D\alpha/(Qs_*)$, only this threshold contributes at $z=D/(Qx)$. The two scaled lengths $x\sigma W_i(s_*-\alpha z)$ and $x W_j(s_*+\gamma z)$ are affine in $x$ with nonzero slopes there. Thus the interval transforms have only isolated zeros and give strictly positive squared integral.

One should not require the rational finite part alone to be a covariance kernel on all thresholds. For $a>0$, dilation gives
$$
 \begin{aligned}
 C_\infty(as,at)&=a^4C_\infty(s,t),\\
 C_Q(as,at)&=a^4\left(C_Q(s,t)-B_0G_{st}(0)\ln(a)/Q\right),\\
 R_\tau(as,at)&=a^4R_{a^2\tau}(s,t).
 \end{aligned} \tag{7}
$$
Indeed $H_{as}(x,z)=a^2 H_s(ax,z/a)$ and $J_{as}(x)=a^3J_s(a^2 x)$. The cutoff in (3) changes from 1 to $a$ after substitution. Thus the rational finite diagonal is negative at sufficiently large dilations for each fixed $\tau>0$, including infinity. The full covariance retains its positive logarithm. At irrational slope the exceptional contribution is also positive semidefinite of rank at most one, now in the direction $(S_{s_j}(z_{P,Q}))_j$ which can vary between blocks.

# Checks

Run from the proof directory with Python 3.10 or later and assertions enabled.

    python3 verify_averaged_variance.py | diff - averaged-variance-checks.txt
    python3 verify_critical_covariance.py | diff - critical-covariance-checks.txt

The second checker uses the certified root refinement of *Finite part* and outward interval arithmetic in units of $2^{-240}$. In (6) it uses the polynomial average $(a+c)(a^2+c^2)/4$ when both inputs are nonnegative. For overlapping endpoint enclosures of uncertain sign it bounds the average between zero and the larger upper bound for the positive cubes. The differences tested for symmetry, dilation and agreement with the independent diagonal formula (3) of *Finite part* contain zero with absolute endpoints below $10^{-10}$. The checker also certifies strict positivity of the two-by-two determinant at thresholds 1 and 2.

| $b$ | $C_\infty(1,2)$ | $C_\infty(1,2)/(4C_\infty(1,1))$ |
|---:|:---:|:---:|
| 2 | $(6504518427802.685025,6504518427802.685028)$ | $(0.730751275278,0.730751275281)$ |
| 4 | $(444207890281.131511,444207890281.131514)$ | $(0.734877710139,0.734877710142)$ |

These are continuum quantities. They do not classify either optimizer or give the correlation of the full masses in blocks with a significant exceptional term.

# Concentration of the total mass

**Theorem 2.** For each fixed $s>0$, as $\epsilon\to0$ the actual normalized mass $a_s$ converges in probability over the two shifts to $c_b s^3$ if and only if $\mu\to\infty$. For $0<\mu_0\le\mu\le\mu_1<\infty$, there exist $\delta,p>0$ such that eventually
$$
 \Pr_{\eta,\xi}(|a_s-c_b s^3|>\delta)\ge p .
$$
At these critical scales Theorem 1 already rules out convergence in mean square. To rule out concentration in probability we give a separate argument, since rare high peaks could otherwise account for the second moment.

**Reduction.** We may use $s=1$, replacing $\epsilon$ by $s\epsilon$ and multiplying the resulting normalized mass by $s^3$. Sufficiency follows from (10) of *Translated tail*, uniformly in the first shift. If $\mu\to0$ then the outer crossing union of *Translated minimum* has probability $O(\mu+\epsilon)$, so the mass vanishes with probability tending to one. It remains to treat compact positive ranges of $\mu$.

**Rational case.** If a subsequence concentrated at $c_b$, take a further subsequence with $\mu\to\tau>0$. Since $a_1\ge0$ and $\mathbb E a_1\to c_b$, the identity
$\mathbb E|a_1-c_b|=\mathbb E a_1+c_b-2\mathbb E\min(a_1,c_b)$
would give convergence in $L^1$. All fixed nonconstant Fourier coefficients would tend to zero. But at $(p,h)=(kP,kQ)$ Section 1 gives limiting modulus $\omega_b|J_1(kQ\tau)|$, positive for every sufficiently large fixed $k$ by the nonzero leading stationary term. This contradiction gives the uniform assertion by subsequence extraction.

## Isolated changes of slope for irrational velocity ratio

Use $x=f(u)$ before adding $\eta$, $Y(x)=g(f^{-1}(x))$, $z(x)=(f^{-1}(x)-u_b)/\epsilon$. On a common chart containing $I_1$ we have
$$
 Y'=\sigma+O(\epsilon),\quad Y''\asymp1/\Lambda,\quad
 z'\asymp 1/M,\qquad M=\Lambda\epsilon\asymp1/\epsilon .
$$
For $x=k-\eta$ with $z(x)\in I_1$ define a periodic summand by
$$
 H(\eta,\xi)=\frac{\omega_b}{V_i\mu}
 \sum_k\int_{V_1(z(x))}
 \mathbf1_{W_1(z(x))}
 \left(\frac{\langle Y(x)+\xi+\sigma\epsilon v\rangle}{\epsilon}\right)\,dv ,
 \tag{8}
$$
summing only over the indicated crossings. Brackets denote the signed representative on the circle. We have $\mathbb E|a_1-H|=O(\epsilon)$. Indeed the comparison (5) of *Translated tail* with dilations $1\pm C\epsilon$ holds here too. The errors used there are $O(1/\Lambda)$ in $z$, $O(\epsilon)$ in the scaled second offset and relative $O(\epsilon)$ in the integration weight. Averaging the two bounding sums over $\xi$ gives their section areas times $\epsilon$ in each summand. Averaging also over $\eta$ replaces the sum by an exact integral in $x$, with $dx/dz=M(V_i+O(\epsilon))$. The difference of the bounding expectations is $O(\epsilon)$ by the volume of the dilation shell, and (8) is sandwiched by the same bounds.

Each summand is a periodic trapezoid, allowing a triangular peak, obtained by sliding one interval across another. Its four possible changes of slope are at
$$
 \xi=-Y(x)+\epsilon L_j(z(x))\pmod1,\qquad 1\le j\le4 ,
$$
where $L_j$ are the four affine differences of an endpoint of $W_1$ and $\sigma$ times an endpoint of $V_1$. Call these points knots. For the smallest difference $L_1$, the left edge, the slope jumps by $\omega_b/(V_i\mu\sigma\epsilon)$. On any fixed closed interior subinterval of $I_1$ this knot is separated from the other three of its own summand by at least $c\epsilon$, since both interval lengths there are bounded below.

Choose a fixed positive-length closed subinterval inside $I_1$. On its $x$ interval $Y'$ has range of length comparable to $\epsilon$. As in *Translated minimum*, enlarge that range by $\epsilon$ at each end. There is at most one reduced fraction of denominator below $\kappa/\sqrt\epsilon$ there for small fixed $\kappa>0$. Restrict to the preimage $J$ of the first or last quarter of the original range, choosing one at distance at least $c_0\epsilon$ from this fraction if present. Then $|J|\asymp1/\epsilon$, and every fraction of denominator below the cutoff has distance at least $c_0\epsilon$ from $Y'(J)$, decreasing $c_0$ if necessary.

We show that for some fixed $\rho>0$ the expected number over $\eta$ of left edges in $J$ with no other knot within $2\rho\epsilon$ is $\gg1/\epsilon$. For a different crossing $x+d$, $d$ a nonzero integer with $|d|\ll1/\epsilon$, proximity to its $j$-th knot requires
$$
 \left\|Y(x+d)-Y(x)-\epsilon(L_j(z(x+d))-L_1(z(x)))\right\|
 \le 2\rho\epsilon . \tag{9}
$$
Use $\rho\le1$ and restrict to $x\in J$, $z(x+d)\in I_1$, an interval. An integer $p$ realizing (9) must satisfy $|p/d-\sigma|\le C\epsilon$. Thus for irrational $\sigma$ all possible $|d|$ tend uniformly to infinity. By curvature the expression inside the norm has derivative of constant sign and magnitude $\gg |d|/\Lambda$ for small $\epsilon$, since the affine corrections have derivative $O(\epsilon/M)=O(1/\Lambda)$. For fixed $p,d,j$ the set in (9) therefore has length $O(\rho\epsilon\Lambda/|d|)$.

The sum of $1/|d|$ over possible $(p,d)$ is bounded uniformly. For $|d|\ge c_1/\epsilon$ there are $O(1)$ possible $p$ for each $d$, so this follows by harmonic summation. For $|d|<c_1/\epsilon$, the distance from $p/d$ to $Y'(J)$ is at most
$$
 C\left(\frac{|d|}{\Lambda}+\frac{\epsilon}{|d|}\right)<c_0\epsilon
$$
by (9), Taylor's theorem, small fixed $c_1$ and the uniform divergence of $|d|$. Thus the reduced denominator is at least $\kappa/\sqrt\epsilon$. The dyadic separation argument in the proof of (1), now with denominators up to $O(1/\epsilon)$, gives the claimed bound including multiples and both signs.

Finally $\int_0^1\sum_k \mathbf1_E(k-\eta)\,d\eta=|E|$ for every measurable bounded $E$. Thus the expected number of left edges spoiled by (9) is $O(\rho\epsilon\Lambda)=O(\rho/\epsilon)$, against $|J|\gg1/\epsilon$ candidates. Choose $\rho$ small enough also to exclude the other knots of the same summand. This proves the isolation claim.

For each $\eta$, the radius $\rho\epsilon$ intervals about these isolated knots are disjoint. On each interval $H$ is affine on either side of the knot and its slope changes by at least $c/\epsilon$. At least one half has absolute slope at least $c/(2\epsilon)$. For any fixed target value the portion of that half within $\delta$ of the target has length at most $4\delta\epsilon/c$. Choosing $\delta<c\rho/8$ leaves at least $\rho\epsilon/2$ of deviation per isolated knot. Taking expectations proves a positive uniform probability of deviation for $H$. The $L^1$ approximation transfers this to $a_1$ with half the tolerance. This proves Theorem 2. $\square$

For comparison, mean square convergence to $c_b s^3$ holds exactly when $\mu\to\infty$ and $E_{ss}=o(\mu)$, by the mean estimate and Theorems 1 and 2. The logarithm can therefore matter for the stronger mode of convergence even though no extra condition on $\mu\to\infty$ enters the probability result.



# Scope

The translations are sampled once and held across blocks. We use only their marginal law in each block. The scale probability inside $a_s$ is a different experiment with logarithmic sampling of $U$. Prescribing the first translation leaves interference between frequencies with the same $h$. The exact averaging identity used to count isolated knots also relies on that translation. Neither the full covariance formula nor the critical necessity argument here asserts the corresponding statement for every prescribed first shift. We make no equidistribution assumption on an admissible block orbit and no claim that the zero shifts behave typically.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The variance over translations gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
