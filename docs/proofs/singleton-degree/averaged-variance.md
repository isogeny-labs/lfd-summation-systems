# Exact modes and conditional means

Use *Translated variance* with $b=2,4$, $\Lambda=\lambda_0 b^N$, $\epsilon\to0$, $\mu=\Lambda\epsilon^2\to\infty$ and $M=\Lambda\epsilon$. Give the two active levels $i,j=i-1$ independent uniform circle translations $\eta,\xi$, sampled once across blocks. Write $a(\eta,\xi)$ for the probability over logarithmic scale $U$ of the translated event at $L_b+\epsilon$, divided by $\epsilon^3$. Other shifts are fixed independently of $(\eta,\xi)$. On the active chart let $f,g$ denote the offsets from the moving minimizing phases **before** adding $\eta,\xi$. Use $\omega(u)=1/(u\ln b)$ and $e(t)=\exp(2\pi\mathrm i t)$.

Let $c_{p,h}$ be the coefficient of $e(-p\eta+h\xi)$ for integers $p,h$. With $u=u_b+\epsilon z$ and the exact moving rectangle $P_\epsilon(z)$ of *Translated variance*, we have
$$
 c_{p,h}=\int \omega(u)e(hg(u)-pf(u))
     \int_{P_\epsilon(z)}e(\epsilon(pv-hw))\,dv\,dw\,dz. \tag{1}
$$
Indeed the two phase integrations use $\eta=\epsilon v-f(u)$ and $\xi=\epsilon w-g(u)$ modulo one. Their Jacobian together with $du=\epsilon\,dz$ cancels the normalization.

**Lemma.** The variance of the conditional means satisfies
$$
 \mu\operatorname{Var}_\eta(\mathbb E_\xi a)
 =\mu\sum_{p\ne0}|c_{p,0}|^2\ll 1/\Lambda .
$$
Also for $T\ge1$,
$$
 \mu\sum_{|h|>T/\epsilon}\sum_p|c_{p,h}|^2\ll T^{-2}.
$$

**Proof.** For $h=0$, the section integral is uniformly bounded with bounded variation in $z$ independently of $p$. The integrand inside the section has modulus one and is independent of $z$, so this follows from the uniformly Lipschitz endpoints and bounded support. The phase derivative in $z$ has magnitude comparable to $|p|M$, with reciprocal of variation $O(1/(|p|M))$ by the derivative bounds on $f$. Integration by parts gives $|c_{p,0}|\ll1/(|p|M)$, and $\mu/M^2=1/\Lambda$ proves the claim.

For the other estimate apply Parseval in $\eta$ to the $h$-th coefficient in $\xi$. The pointwise high frequency bound of *Translated variance*, Section 2, holds uniformly in the first shift. With the same $M$ as there this gives
$$
 \mu\sum_{|h|>T/\epsilon}\sum_p|c_{p,h}|^2
 \ll\frac1\Lambda\sum_{h>T/\epsilon}(h\epsilon)^{-4}
              (1+M^2h/\Lambda+\Lambda/h)
 \ll \frac1{MT^3}+\frac1{T^2}+\frac1{T^4}.
$$
This proves the lemma. $\square$

Consequently the two-shift scaled variance differs from the average over $\eta$ of the scaled conditional variance in $\xi$ by $o(1)$. It remains to analyze the contribution of $1\le h\le T/\epsilon$ and its complex conjugate before sending $T$ to infinity.

# The finite part

Write $\omega_b=\omega(u_b)$ and retain $K,V_i,\sigma=V_j/V_i,\alpha,\gamma,W_i,W_j$ of *Translated variance*. Define
$$
 D=V_i/K,\quad B_0=2\omega_b^2/K,\quad
 A(z)=W_i[1-\alpha z]_+,\quad B(z)=W_j[1+\gamma z]_+ .
$$
Only their product $S=AB$ and the sections on $I=[-1/\gamma,1/\alpha]$ enter. Put
$$
 F(t,z)=S(z)^2\operatorname{sinc}^2(t\sigma A(z))
                       \operatorname{sinc}^2(tB(z)),\qquad
 \operatorname{sinc}(x)=\frac{\sin(\pi x)}{\pi x}
$$
with continuous extension at zero. Then $F$ is continuous and $F\ll\min(1,t^{-4})$.

Use the same exceptional direction as in Theorem 1 of *Translated variance*. Take the range of $g'/f'$ on $|z|\le20000$ enlarged by $\epsilon$ at both ends. Its length is at most $226\epsilon$, so at most one reduced $P/Q$ lies there with $Q<1/(16\sqrt\epsilon)$ by fraction separation. Set
$$
 z_{p,h}=D\frac{p/h-\sigma}{\epsilon},\qquad
 E_\epsilon=B_0 S(z_{P,Q})^2\frac{\ln(1/(Q\epsilon))}{Q},
$$
taking $E_\epsilon=0$ if there is no such direction.

**Theorem.** For every sequence in Section 1,
$$
 \mu\operatorname{Var}_{\eta,\xi} a-E_\epsilon
 \longrightarrow
 \begin{cases}
 C_\infty &\text{if $\sigma$ is irrational},\\
 C_Q &\text{if $\sigma=P/Q$ in lowest terms}.
 \end{cases} \tag{2}
$$
The same limits hold for the average of the scaled conditional variances after this subtraction. Define
$$
 \ell=1/\alpha+1/\gamma,\quad U_*=\sigma W_i\alpha\ell,\quad
 W_*=W_j\gamma\ell,\quad B_*=\frac{U_*^2 W_*^2}{\sigma^2}.
$$
The irrational value is
$$
 \boxed{C_\infty=\frac{\omega_b^2\ell B_*}{12 V_i(U_*+W_*)}.} \tag{3}
$$
For rational slope the value, with Euler's constant $\gamma_{\rm E}$, is
$$
 \begin{aligned}
 C_Q=\frac{B_0}{Q}\bigg(&\gamma_{\rm E}S(0)^2+
 \int_0^\infty \left(F(t,0)-S(0)^2\mathbf 1_{t\le1}\right)\frac{dt}{t}\\
 &+\int_0^\infty\sum_{m\ne0}F\left(t,\frac{Dm}{Qt}\right)\frac{dt}{t}\bigg).
 \end{aligned} \tag{4}
$$
Both integrals converge absolutely. No Diophantine hypothesis accompanies (3). Even a very large exceptional logarithm can be subtracted with precisely the coefficient in (2).

# Reduction to a lattice sum

We first prove
$$
 \mu\operatorname{Var}_{\eta,\xi}a
 = B_0\sum_{h\ge1}\frac1h\sum_{p\in\mathbb Z}
          F(\epsilon h,z_{p,h})+o(1). \tag{5}
$$
For $h>T/\epsilon$ the proposed sum costs $O(T^{-3})$, since only $O(1+\epsilon h)$ indices can contribute for each $h$. By Section 1 and conjugacy we may fix $T\ge1$ and analyze positive $h\le T/\epsilon$, then let $T$ grow.

Call a pair near if $|p-\sigma h|\le C\epsilon h$, choosing $C$ large enough for both the support of $F$ and twice the maximum deviation of $g'/f'$ from $\sigma$ in units of $\epsilon$. Indeed, uniformly on the chart,
$$
 g'/f'=\sigma+\epsilon z/D+O(\epsilon^2+\ln\Lambda/\Lambda).
$$
This also shows that every direction contributing to (5) lies in the enlarged range used for $E_\epsilon$.

For a pair outside this band the derivative of $hg-pf$ in $z$ has magnitude $\gg M|p-\sigma h|$. Its reciprocal has sup norm and variation $O(1/(M|p-\sigma h|))$ by monotonicity of $g'/f'$ and the smooth bounds on $f'/\Lambda$. The amplitude in (1) is uniformly Lipschitz by the symmetric difference estimate of Section 1. Integration by parts and summation over the integers outside the band bound their total scaled energy by
$$
 \ll\frac1\Lambda\sum_{h\le T/\epsilon}
       \left(1+(\epsilon h)^{-2}\right)
 \ll_T 1/M+1/\mu=o(1).
$$

For near pairs take $\theta=p/h$ and $\Psi=(g-\theta f)/\mu$ in the variable $z$. Equations (8) and (9) of *Translated variance* only require $\theta=\sigma+O(\epsilon)$ and a uniformly Lipschitz amplitude of bounded support. We can therefore use them at parameter $h\mu$ throughout this band. On a fixed extended chart the stationary point is $z_s=z_{p,h}+O(\epsilon\ln(2/\epsilon))$ with $\Psi''(z_s)=K+O(\epsilon)$. The squared modulus of the amplitude at $z_s$ is
$$
 \omega_b^2 F(\epsilon h,z_{p,h})+O_T(\epsilon\ln(2/\epsilon)).
$$
In fact the exact scaled endpoints differ by $O(\epsilon)$ from the affine endpoints in (3) of *Translated variance*. Replacing $\theta$ by $\sigma$ inside the rectangle costs $O_T(\epsilon)$, and the squared modulus of the resulting integral is the product of the squared interval transforms. The Lipschitz estimate after zero extension also covers collapsed intervals. We get
$$
 \mu |c_{p,h}|^2
 =\frac{\omega_b^2}{Kh}F(\epsilon h,z_{p,h})
 +O_T\left(\frac{\epsilon\ln(2/\epsilon)}h+
                \frac{\ln(2+h\mu)}{h\sqrt{h\mu}}\right).
$$
There are $O_T(1)$ such pairs per $h$. The summed error is $O_T(\epsilon\ln^2(2/\epsilon)+\ln(2+\mu)/\sqrt\mu)=o(1)$. Including conjugates proves (5).

# Irrational slope

Fix $0<\delta<1<T$. For $\delta<\epsilon h\le T$ the sum in (5), without $B_0$, tends to
$$
 \int_\delta^T\frac{dt}{t}\int_{\mathbb R}F(t,Dx/t)\,dx
 =\frac1D\int_\delta^T\!\int_I F(t,z)\,dz\,dt. \tag{6}
$$
Indeed $t^{-1}\sum_p F(t,D(p-y)/t)$ is continuous and periodic in $y$ on this strip, with a locally finite sum. Freeze $t$ on short subintervals and average in $y=\sigma h\bmod1$ there. Each nonconstant Fourier character has bounded partial sums by the geometric formula. Trigonometric approximation, the mesh $\epsilon$ and uniform continuity then give (6), unfolding the period. This argument averages the frequency index $h$ within each block.

At $\epsilon h\le\delta$ first omit the exceptional direction, including all its multiples. Group the remaining reduced fractions into dyadic denominator intervals $[R,2R)$ starting at $1/(16\sqrt\epsilon)$. All contributing fractions lie in an interval of length $O(\epsilon)$, so spacing at least $1/(4R^2)$ allows $O(1+\epsilon R^2)=O(\epsilon R^2)$ of them. Each contributes at most a constant times
$$
 \frac{1+\ln(\delta/(\epsilon R))}{R},\qquad R\le\delta/\epsilon ,
$$
by summing multiples. Thus the total is $O(\delta)$ by the convergent series $\sum_{k\ge0}2^{-k}(1+k)$.

If present, the omitted terms here have $h=mQ$ and common $z=z_{P,Q}$. Since $F(t,z)=S(z)^2+O(t^2)$ uniformly for small $t$, their sum is
$$
 \frac{S(z)^2}{Q}
 \left(\ln\frac1{Q\epsilon}+\ln\delta+\gamma_{\rm E}\right)
 + O\left(\frac{\delta^2}{Q}+\frac{\epsilon}{\delta}\right).
$$
Indeed $Q\epsilon\to0$ by the cutoff. Whenever the exceptional direction occurs, $Q$ tends to infinity along such occurrences, since bounded denominators could only approximate a rational limit. Subtracting $E_\epsilon/B_0$ therefore leaves $o(1)$ here at fixed $\delta$, regardless of the size of the logarithm. Now take $\delta\downarrow0$ and $T\to\infty$ in (6) using the uniform tail bound. This proves (2) with
$$
 C_\infty=\frac{B_0}{D}\int_0^\infty\!\int_I F(t,z)\,dz\,dt .
$$

To evaluate, set $s=(z+1/\gamma)/\ell$, $X=\sigma A=U_*(1-s)$ and $Y=B=W_*s$ on $0\le s\le1$. The transform of the centered interval of length $X$ is $\sin(\pi tX)/(\pi t)$. Hence $\sigma^2F$ is the squared absolute transform of the convolution of two centered interval indicators of lengths $X,Y$. Write $m=\min(X,Y)$ and $L=\max(X,Y)$. The convolution has a plateau of height $m$ and length $L-m$, with two linear ramps of length $m$. Parseval and evenness give
$$
 \int_0^\infty F(t,z)\,dt
 =\frac{m^2(L-m)+2m^3/3}{2\sigma^2}.
$$
Splitting at $s=U_* /(U_*+W_*)$ gives
$\int_0^1 (m^2L-m^3/3)\,ds=U_*^2W_*^2/(12(U_*+W_*))$.
Since $B_0/D=2\omega_b^2/V_i$, this proves (3).

# Rational slope

Now $\sigma=P/Q$ is fixed in lowest terms and eventually is the exceptional direction, since the derivative ratio at the origin differs from $\sigma$ by $o(\epsilon)$. In (5) write $m=Qp-Ph$. The line $m=0$ consists of $h=kQ$ with $k\ge1$. For $x=Q\epsilon$ its contribution after subtraction, in units of $B_0/Q$, is
$$
 S(0)^2\left(\sum_{1\le k\le1/x}\frac1k-\ln(1/x)\right)
 +x\sum_{k\ge1}\frac{F(kx,0)-S(0)^2\mathbf 1_{kx\le1}}{kx}.
$$
The first term tends to $\gamma_{\rm E}S(0)^2$. The second is a Riemann sum with integrand $O(t)$ at zero and $O(t^{-5})$ at infinity, giving the first integral of (4).

Each $m\ne0$ specifies one residue class of $h$ modulo $Q$. Its Riemann sum in $t=\epsilon h$ has mesh $Q\epsilon$ and argument $z=Dm/(Qt)$. Put $Z=\max(1/\gamma,1/\alpha)$. No such line contributes for $t<D/(QZ)$ and only finitely many enter on each bounded strip. At large $t$ there are $O_Q(1+t)$ terms in the integrand sum before weighting by $1/t$. This proves absolute convergence. The uniform tail estimate for (5) justifies passage to the full limit, proving (4).

# Enclosures independent of the arithmetic case

For both optimizers the checker gives
$$
 2000<U_*,W_*<5000,\quad 200<D<600,\quad
 4000<\ell<8000,\quad B_0B_*<26\cdot10^{15}.
$$
The continuum values are enclosed as follows.

| $b$ | lower endpoint of $C_\infty$ | upper endpoint of $C_\infty$ |
|---:|---:|---:|
| 2 | 2225284665195.708925 | 2225284665195.708928 |
| 4 | 151116261982.018361 | 151116261982.018364 |

If either slope is rational, its denominator exceeds $10^{16}$. For these parameters we have
$$
 |C_Q-C_\infty|\le B_0B_*\frac{3\ln Q+25}{Q}<440. \tag{7}
$$
Thus widening each interval by 440 at both ends encloses the corresponding limit unconditionally. This estimate concerns only the finite part, with no upper bound on the exceptional term asserted here.

**Proof of (7).** Use $t_0=D/(QZ)$ and $t_1=1/5000$, so $0<t_0<t_1$ and $t_1/t_0<Q$. Below $t_0$ the off-center sum is absent. The continuum contribution in units of $B_0$ costs at most $\ell B_* t_0/D\le2B_*/Q$. For $t\ge t_0$ compare the mesh $D/(Qt)$ with the integral by bounding the error on each cell by its length times the variation there. Omitting zero then gives
$$
 \left|\frac1Q\sum_{m\ne0}F(t,Dm/(Qt))-\frac tD\int_I F(t,z)\,dz\right|
 \le\frac{\operatorname{Var}_z F(t,\cdot)+F(t,0)}{Q},
$$
where $\operatorname{Var}_z$ here denotes total variation.

On $I$, $F/B_*$ is the product of two factors bounded by one. The first is $\sin^2(\pi tX)/(\pi t U_*)^2$, with derivative in $X$ bounded by $\min(2X,1/(\pi t))/U_*^2$. Its variation is at most $\min(1,1/(\pi tU_*))$, as is its sup norm. The same argument applies to $Y,W_*$. Zero extension of the product adds no jump. Thus the last comparison costs at most
$$
 \frac{3B_*}Q\min(1,1/(2000\pi t)).
$$
Integrating with $dt/t$ up to $t_1$ and then to infinity costs at most $(3\ln Q+3)B_*/Q$.

The central finite part in parentheses in (4), excluding the off-center integral, has absolute value at most
$$
 B_*(1+\pi^2/3+\ln5000+1)<16B_*.
$$
Indeed $0\le\gamma_{\rm E}\le1$. Up to $t_1$, use $1-\operatorname{sinc}^2(x)\le\pi^2 x^2/3$, obtained by averaging $1-\cos(2\pi x(v-w))$ for independent uniforms $v,w$ on $[0,1]$. Integrating the sum of the two losses gives the $\pi^2/3$ bound. From $t_1$ to 1 use $S(0)^2\le B_*$ and above 1 use $F(t,0)/B_*\le1/(\pi t U_*)^2$. This proves the first inequality with slack. The second follows from monotonicity of $(3\ln Q+25)/Q$ and $\ln 10<3$.

**Certification.** Run the following in the proof directory with Python 3.10 or later and assertions enabled.

    python3 verify_averaged_variance.py | diff - averaged-variance-checks.txt

Start with the four coordinate boxes of radius $10^{-14}$ in *Minima*. For roots $r,s$ and anchors $y,x$, impose the two ties at $(y,ry)$ and $(x,sx)$ in the corresponding loss functions, equality of their tied values and $bI(r)=I(s)$ with $I(r)=1-r+r\ln r$. For the resulting map $H$, a box midpoint $c$ and the known root $v$, the mean Jacobian $J$ along their segment satisfies $J(c-v)=H(c)$. The checker encloses $J$ on the box, eliminates with interval pivots excluding zero and intersects the resulting root enclosure with the box three times. This uses the directed branch evaluations of *Minima* and outward rounding in units of $2^{-240}$. The refined boxes give the constants by the slope and curvature formulas of *Shrinking lower tail*.

For $\sigma=\ln r/\ln s$ the checker constructs two reduced fractions strictly enclosing the full interval. It verifies that the ordered cross difference is one and their denominator sum exceeds $10^{16}$. Any intermediate fraction has denominator at least this sum, since its numerator-denominator vector is a positive integral combination of the two endpoint vectors by unimodularity. These tests do not classify either slope.

# Scope

Both translations are drawn once and reused across blocks. The result is a marginal variance at each block, averaged over both translations. It also gives the finite part of the average conditional variance by Section 1. If $\eta$ is prescribed, terms with different $p$ at the same $h$ can interfere. The bounded remainder from *Translated variance* still applies, but convergence to (3) or (4) for a prescribed $\eta$ is open here. No distribution of the unshifted orbit is assumed. The probability over $U$ uses logarithmic sampling and is distinct from both translation averages.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The variance over translations gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
