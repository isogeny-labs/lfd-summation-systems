# A fifth derivative estimate with three averaging lengths

Write $e(x)=\exp(2\pi\mathrm i x)$. Our first step strengthens the exponential sum estimate used in *A power improvement for the deterministic minimum gap*. The lengths here are chosen to control three successive diagonal costs and still allow the use of the second derivative estimate.

**Lemma.** Let $R$ tend to infinity. Suppose a real $C^5$ phase $F$ on an interval of length $O(N_0)$ has $|F^{(5)}|\asymp B$ there, with
$$
 N_0\gg R^{47/100},\qquad B\ll R^{-38/100},\qquad
 N_0^5 B\gg R^{40/100}.
$$
Then on any subinterval, with constants depending only on the comparison constants,
$$
 \frac1{N_0}\left|\sum_n e(F(n))\right|\ll R^{-1/80}.
 \tag{1}
$$

**Proof.** Put $r=1/80$. Choose three real lengths between $R^{2r},R^{4r},R^{8r}$ respectively and $N_0$ such that their product $H$ satisfies
$$
 R^{16r} N_0^{-2}\le BH\le R^{-16r}.
$$
Indeed $N_0\ge R^{16r}$ eventually, $B R^{14r}\le R^{-16r}$ since $30r<38/100$, and $BN_0^3\ge R^{16r}N_0^{-2}$. The possible products fill the whole interval by continuity. Round each length down to an integer $H_i$, losing at most a constant factor in the lower bounds.

For a sequence supported on the given interval with values of modulus at most one, write $S$ for the absolute sum divided by $N_0$. Write $S_h$ for the corresponding quantity for its product with the conjugate of its translate by $h$, using zero extension. For $1\le J\le N_0$, averaging $J$ translates, applying Cauchy–Schwarz on their combined support and expanding the square gives
$$
 S^2\ll J^{-1}+J^{-1}\sum_{1\le h<J} S_h .
$$
Apply this with $J=H_1,H_2,H_3$ in order. Squaring subsequent averages by Cauchy–Schwarz gives
$$
 S^8\ll H_1^{-4}+H_2^{-2}+H_3^{-1}
   +\frac1{H_1H_2H_3}\sum_{1\le h_i<H_i}S_{h_1,h_2,h_3}.
$$
Each final support is an interval or empty. The second derivative of the threefold difference phase is, up to sign, the integral of $F^{(5)}$ over the box with sides $h_i$ translated to the evaluation point, using the sum of its coordinates as displacement. It has magnitude comparable to $B h_1 h_2 h_3$ since the derivative has constant sign. Thus the second derivative estimate of *Shrinking lower tail* bounds the last normalized sums by
$$
 \ll \sqrt{B h_1h_2h_3}+\frac{1}{N_0\sqrt{B h_1h_2h_3}} .
$$
The average is $O(\sqrt{BH}+1/(N_0\sqrt{BH}))$ since $\sum_{1\le h<J}h^{-1/2}\le2\sqrt J$. This is $O(R^{-8r})$, as are all three diagonal terms. Taking eighth roots proves (1). $\square$

# The lower mass with prescribed translations

Follow *A power improvement for the deterministic minimum gap*, abbreviated *Power gap*, allowing the exponent to vary. For $b=2,4$ use the prescribed progression
$$
 \Lambda=\lambda_0 b^N,\qquad 0\le\tau\le1/100,\qquad
 R=\Lambda^{1/(3-2\tau)},\qquad \epsilon=R^{-1}.
$$
Write $X(u)$ for the phase model of *Distribution* with any prescribed translations, or for $F_b(\Lambda u)$ of the original recursion with zero translations. The active translations are $\eta,\xi$ in order of the levels $i,j=i-1$ with $i=8,5$ for $b=2,4$ respectively. Write $f,g$ for the unshifted lifts relative to their moving ties, and $U$ for the logarithmically sampled scale in $[1,b]$ with density $\omega(u)=1/(u\ln b)$. Let
$$
 Z(u)=R(u-u_b,\langle f(u)+\eta\rangle,\langle g(u)+\xi\rangle)
$$
near the minimizing scale $u_b$, using signed representatives in $[-1/2,1/2)$. The scale coordinate alone suffices to exclude the rest of the block from bounded tests for large $R$.

Use the constants of *Power gap* with $K>0$, $D=V_i/K>0$, $\sigma=V_j/V_i>0$ and $\omega_b=\omega(u_b)$. Recall
$$
 \begin{aligned}
 T_l(v)&=\max(A_l v,-B_l v),\qquad A_l,B_l>0,\\
 H(z,v,w)&=\max(\alpha z+T_i(v),-\gamma z+T_j(w)),\qquad \alpha,\gamma>0,\\
 \mathcal K&=\{H\le1\},\qquad c_b=\omega_b\operatorname{vol}(\mathcal K).
 \end{aligned}
$$
Choose any primitive step $(d/R,m-\sigma d)$ of length $\lambda\le3/\sqrt R$ with integers $1\le d\le\sqrt R$, $m$ coprime to $d$, as in *Power gap*. Put $a=m/d$, $z_0=DR(a-\sigma)$. For a sufficiently large fixed $C$ use $\mathcal R(P)=0$ if $R|a-\sigma|>C$. Otherwise set
$$
 \begin{aligned}
 L(a)&=g(u_a)-a f(u_a),\qquad g'(u_a)/f'(u_a)=a,\\
 \zeta&=(R/d)\langle d(L(a)+\xi-a\eta)\rangle,\\
 \mathcal R(P)&=\frac{R^\tau}d\,\omega_b\sqrt{2/K}
 \int_{\mathbb R^2} P(z_0,v,w)(w-\sigma v-\zeta)_+^{-1/2}\,dv\,dw .
 \end{aligned} \tag{2}
$$
The kernel is zero at nonpositive arguments. This retains the exact stationary action, also for a varying rational approximation to an irrational $\sigma$.

**Theorem.** For $s$ in a compact subset of $(0,\infty)$,
$$
 R^3\Pr_U(X(U)\le L_b+s/R)
 =c_b s^3+\mathcal R(\mathbf1_{s\mathcal K})+O(R^{-1/1000}).
 \tag{3}
$$
The absolute error is uniform in $s,\tau$, the translations and the allowed choice of primitive step. In particular the estimate applies when $R^\tau/d$ grows. The constant $C$ may be chosen using only the compact range and the two fixed geometries.

## Smoothed tests and the frequency band

Fix a nonnegative smooth probability density supported in the unit ball in three dimensions. Scale it to radius $\rho=R^{-1/40}$ and denote the result by $\chi_\rho$. Consider
$$
 P=\mathbf1_{s'\mathcal K}*\chi_\rho,\qquad
 I(P)=R^3\int_1^b P(Z(u))\omega(u)\,du ,
$$
for $s'$ in a fixed slightly enlarged compact positive range. We prove
$$
 I(P)=c_b(s')^3+\mathcal R(P)+O(R^{-1/400}).
 \tag{4}
$$
All supports fit in a fixed box. For the sharp test before convolution, the section at $z$ is empty outside $[-s'/\gamma,s'/\alpha]$ and otherwise is
$$
 \begin{aligned}
 [v_-(z),v_+(z)]&=(s'-\alpha z)[-1/B_i,1/A_i],\\
 [w_-(z),w_+(z)]&=(s'+\gamma z)[-1/B_j,1/A_j],
 \end{aligned} \tag{5}
$$
taking the product of the two intervals. The area of the symmetric difference of sections is $O(|z-z'|)$ by the bounded affine endpoint slopes, including across the ends where the area vanishes. This bound in $L^1(dv\,dw)$ persists under convolution.

Use integer frequencies $(p,h)$ and write
$$
 x=h/R,\quad y=p-\sigma h,\quad
 M=\Lambda/R,\quad \mu=\Lambda/R^2,\quad
 \delta=R^{-3/100},\quad T=R^{3/100}.
$$
By the periodization in *Power gap*, each mode contributes
$$
 e(h\xi-p\eta)\int e(hg(u)-pf(u)) A_{p,h}(z)\,dz,\qquad
 A_{p,h}(z)=\omega(u)\int P(z,v,w)e((pv-hw)/R)\,dv\,dw ,
$$
with $u=u_b+z/R$. The Fourier expansion is absolutely convergent on each block by smoothness. The zero mode gives the volume in (4) up to $O(1/R)$ since convolution preserves volume. Use conjugacy for $h<0$.

For $h\ge0$ the amplitudes have uniformly bounded Lipschitz norm by (5). More precisely this norm is $O_n((1+\rho x)^{-n})$ for fixed $n$ because integration of the scaled kernel in its last coordinate against $e(-xw)$ gives this decay in the remaining $L^1$ norm by integration by parts. Convolving with that transformed kernel preserves the section bounds with the stated factor. Also the first two $z$ derivatives of the amplitudes are bounded by $O(\rho^{-2}(1+\rho x)^{-2})$ by differentiating the scaled kernel.

Outside $|y|\le Cx$ the first phase derivative in $z$ has magnitude $\gg M|y|$ and the next two are $O(M|y|)$ as in *Power gap*. Two integrations by parts cost
$$
 \ll \rho^{-2}M^{-2}\left(1+\sum_{h\ge1}
        (1+\rho x)^{-2}(1+x^{-2})\right)
 \ll \rho^{-2}M^{-2}(R/\rho+R^2)
$$
in total, including $h=0$, $p\ne0$. Here $\sum_{|y|>Cx}|y|^{-2}\ll 1+x^{-2}$ for $x>0$.

Inside the band with $h>0$ the second derivative integral estimate gives $O_n((h\mu)^{-1/2}(1+\rho x)^{-n})$ per mode. There are $O(1+x)$ modes per $h$ and $(h\mu)^{-1/2}=R^{\tau-1}x^{-1/2}$. Thus the two tails $x\le\delta$ and $x>T$ cost
$$
 \ll R^\tau\big(\sqrt\delta+T^{3/2}(\rho T)^{-20}\big)
 \ll R^{-1/200}.
$$
On $\delta<x\le T$ use the stationary calculation of *Power gap*. Its error only requires the fixed support and uniform Lipschitz bound, since changing $p/R$ to $\sigma x$ in the amplitude costs $O(T/R)$ by the bounded first moments. With
$$
 \Phi(x,y)=RxL(\sigma+y/(Rx)),\qquad
 W(x,y)=\frac{\omega_b}{\sqrt{Kx}}
    \int P(Dy/x,v,w)e(x(\sigma v-w))\,dv\,dw ,
$$
the resulting mode equals
$$
 R^{\tau-1} W(x,y)e(\Phi(x,y)+h\xi-p\eta+1/8)
 +O\left(\frac{\ln R}{h\mu}+\frac{T+\ln R}{R\sqrt{h\mu}}\right).
$$
Since $h\mu\ge R^{1.95}$ and there are $O(RT^2)$ modes, the total stationary error is $O(R^{-4/5})$. We must sum the leading terms with twice the real part.

# Noncentral lines and affine corner phases

Write $(d/R,m-\sigma d)=\lambda(U_1,U_2)$ with unit direction $(U_1,U_2)$, $U_1>0$. Split the strip into pieces $t<x\le2t$ with $\delta\le t\le T$, truncating at $T$. Put $Z_*=U_2 x-U_1 y$. The line $Z_*=0$ will be treated separately. Each other line parallel to the step has $Z_*$ a nonzero integer multiple of $1/(R\lambda)$ by primitivity. In the piece there are $O(tR\lambda)$ such lines with $O(N_0)$ points each, $N_0=t/\lambda$. Among them at most $2\kappa tR\lambda$ have $|Z_*|<\kappa t$, where $\kappa=R^{-1/50}$.

For $|Z_*|\ge\kappa t$, Section 1 of *Power gap* gives a fifth derivative in integer step units comparable in absolute value to
$$
 B=(\Lambda/R)\lambda^5 U_1^3 (Z_*/t)^2 t^{-4}.
$$
Indeed the formula for the exact action uses $|Z_*|\ll t$ and $1/(RU_1)=\lambda/d=o(1)$, with the smaller terms bounded relatively by $O(\lambda/d)$ independently of $\tau$. Since $\lambda\le3/\sqrt R$ and $U_1\ge1/(R\lambda)$,
$$
 \begin{aligned}
 N_0&\gg R^{1/2-3/100},\\
 B&\ll R^{2-2\tau-5/2+12/100}\le R^{-38/100},\\
 N_0^5 B&\gg R^{2-2\tau}(R\lambda)^{-3}\kappa^2 t
          \gg R^{1/2-2/100-4/100-3/100}=R^{41/100}.
 \end{aligned}
$$
Thus (1) applies on every subinterval even after adding any affine function of $x,y$.

We claim the weighted sum on one such line before multiplication by $R^{\tau-1}$ costs
$$
 \ll N_0 R^{-1/80} t^{-1/2}\min(1,t^{-2}).
 \tag{6}
$$
For $t<1$ the supremum plus variation of $W$ on the line is $O(t^{-1/2})$. In fact $y/x$ is monotone and bounded, (5) gives the uniform Lipschitz estimate in the section coordinate, and first moments bound the derivative of the section transform in frequency. Apply partial summation with (1).

For $t\ge1$ express the convolution as an average over translates $(q_1,q_2,q_3)$ of the sharp tetrahedron. For each translate the section coordinate is $z'=Dy/x-q_1$. Its admissibility $-s'/\gamma\le z'\le s'/\alpha$ cuts the line down to an interval because $x>0$. On that interval integrate first in $v,w$ using (5). The section transform is
$$
 \frac{\displaystyle\sum_{\nu,\nu'\in\{-,+\}} \nu\nu'\,
 e\big(x\{\sigma(q_2+v_\nu(z'))-(q_3+w_{\nu'}(z'))\}\big)}
 {(2\pi\mathrm i \sigma x)(-2\pi\mathrm i x)} ,
$$
where the signs denote $-1,+1$. Each corner phase is affine in $x,y$ since $xz'=Dy-q_1 x$. Absorb it into the exponential sum together with $h\xi-p\eta$. The remaining weight is a constant times $x^{-5/2}$ with supremum plus variation $O(t^{-5/2})$. This yields (6) by (1) and partial summation, uniformly before averaging. In particular no factor growing with the frequency or the inverse smoothing radius is lost.

For the discarded noncentral lines use (6) without $R^{-1/80}$ by the same weight bounds and trivial summation. Summing all noncentral lines and restoring the normalization costs
$$
 \ll R^\tau(R^{-1/80}+\kappa)
       \sum_t t^{3/2}\min(1,t^{-2})\ll R^{-1/400},
$$
since the dyadic weights are summable at both ends.

# The central line and removal of smoothing

Only points $(h,p)=k(d,m)$ with $k>0$ remain. The line is absent if $R|a-\sigma|>C$. Otherwise $Dy/x=z_0$ and the exact phase without $1/8$ equals $x\zeta$ modulo one. Put $B_0(x)=W(x,x R(a-\sigma))$ and $\Delta=d/R$. The contribution is
$$
 \frac{2R^\tau}{d}\operatorname{Re}
 \left(e(1/8)\Delta\!\sum_{\delta<k\Delta\le T}
       B_0(k\Delta)e(k\Delta\zeta)\right).
$$
Uniformly,
$$
 |B_0(x)|\ll x^{-1/2}\min(1,x^{-2}),\qquad
 \sup_{[\delta,T]}|B_0|+\operatorname{Var}_{[\delta,T]}B_0
       \ll\delta^{-1/2}.
$$
The first estimate follows from the section areas and the corner formula. For the second use bounded moments up to $x=1$. Beyond one the section coordinate is constant, and the four exponentials have bounded frequencies for each translate, so the derivatives are $O(x^{-5/2})$ before averaging.

For $|\zeta|\le R^{1/10}$ the mesh error in replacing the sum with its mesh factor by the integral is $O(\Delta(\delta^{-1/2}+R^{1/10}))$ by variation. For larger $|\zeta|$ the integral and weighted sum are each $O(\delta^{-1/2}R^{-1/10})$ by integration by parts and partial summation, using $|\Delta\zeta|\le1/2$ for the geometric sums. The errors after the prefactor are $O(R^{-7/100})$ since $\Delta\le R^{-1/2}$. Extending the integral to $(0,\infty)$ costs $O(R^\tau(\sqrt\delta+T^{-3/2}))=O(R^{-1/200})$. The Abel integral of *Power gap* now gives (2) exactly. In detail, twice the real part of the kernel $x^{-1/2}e(1/8-xt)$ integrated over the half-line with damping $\exp(-2\pi qx)$ tends to $\sqrt2\, t_+^{-1/2}$ off zero as $q\downarrow0$. The bound $\sqrt2\,|t|^{-1/2}$ is integrable on the bounded section for $t=w-\sigma v-\zeta$. The integral against $B_0$ already converges absolutely. This proves (4).

## Transfer to the sharp event

By localization and the two transverse ties of *Shrinking lower tail*, the lower event lies in a common bounded set of scaled coordinates. Indeed the linear gap first confines $u$ to $|u-u_b|=O(1/R)$ and then the ties force both offsets to be $O(1/R)$. The inactive margin is uniform in the other translations. For the original recursion the same localization follows from the uniform error $O((\ln\Lambda)^2/\Lambda)=o(R^{-2})$ of *Quantitative outer-scale convergence*. On the bounded set, enlarged to contain the test supports,
$$
 X(u)=L_b+R^{-1}H(Z(u))+O(R^{-2})
$$
for both observables. All constants can be chosen uniformly since $\Lambda\ge R^{2.98}$.

As $H$ is Lipschitz, take a sufficiently large fixed $C_1$ and use the smoothed tests with $s'=s\pm C_1\rho$. The smaller test lies below the event indicator and the larger above it, since $R^{-1}=o(\rho)$. Both tests agree with the sharp indicator $\mathbf1_{s\mathcal K}$ outside $|H-s|\le C_2\rho$ for a fixed $C_2$. The volume term changes by $O(\rho)$. At every $z_0$ the layer has section area $O(\rho)$, because it lies in a bounded box in the union of four slabs of thickness $O(\rho)$ whose defining forms have nonzero $v$ or $w$ coefficient. Where $0<w-\sigma v-\zeta<\rho$, integrate the kernel in $w$ to bound its integral by $O(\sqrt\rho)$. Elsewhere on the layer the kernel is bounded by $\rho^{-1/2}$, giving the same bound by area. Thus the correction changes by at most
$$
 O(R^\tau\sqrt\rho)=O(R^{-1/400}).
$$
Applying (4) on each side proves (3), in fact with the stronger absolute error $O(R^{-1/400})$. $\square$

# Consequences for the original minimum

The correction is nonnegative at every choice of translations. For each fixed $s>0$ the normalized probability is at least $c_b s^3-O(R^{-1/400})$ and hence eventually positive on **every** prescribed block. Choose $\tau=1/100$, so $R=\Lambda^{50/149}$. For both observables the lower bound is $L_b-O((\ln\Lambda)^2/\Lambda)$ by the phase envelope and uniform approximation, with no error needed for the phase model. Multiply the minimum gap by $R$, take the upper limit, and then send $s$ to zero. This gives
$$
 \boxed{\min_{1\le u\le b} F_b(\Lambda u)-L_b=o(\Lambda^{-50/149})}.
$$
The phase model satisfies the same estimate uniformly over the translations. The power gain over $1/3$ is $1/447$.

At rational $\sigma=P_0/Q$ the primitive step eventually has $a=\sigma$ and $d=Q$, since every nonzero $|m-\sigma d|$ is at least $1/Q$. Translations with $\zeta=0$ then produce a positive section integral at $z_0=0$ for each $s>0$ and a correction growing like $R^\tau/Q$ for fixed $\tau>0$. An irrational ratio can also have a nearby rational direction on particular blocks. Formula (3) uses the actual direction and signed phase without any hypothesis on rational approximation. We do not determine either optimizer's arithmetic type or whether the unshifted correction grows on a subsequence. The positive lower bound at order $1/\Lambda$ in *Finite lower edge* for the original recursion leaves a gap between known powers. Neither a sharp exponent nor a general sharp-event expansion for $\tau>1/100$ is proved here.

# Reproducible checks and scope

Use Python 3.10 or later with assertions enabled.

    python3 verify_cube_root_tail.py | diff - cube-root-tail-checks.txt
    python3 verify_power_gap.py | diff - power-gap-checks.txt
    python3 verify_sharp_gap.py | diff - sharp-gap-checks.txt

The earlier checks enclose the geometric constants and test the lattice identities. The last checker verifies the exponent inequalities with rational arithmetic at the adverse parameter endpoints. The tightest two savings are $1/80-1/100=1/400$ on the noncentral lines and $1/80-1/100=1/400$ in removing the smoothing. It also tests the affine corner identity and its vanishing second differences on 192 rational examples. These computations check arithmetic and do not supply an effective first block.

The probability concerns logarithmic sampling of the outer scale inside a block. There is no averaging over translations and no equidistribution assumption on the prescribed block orbit. The local exponent $\tau$ and denominator $d$ are unrelated to the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
