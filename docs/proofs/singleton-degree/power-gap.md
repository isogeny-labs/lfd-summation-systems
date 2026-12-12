# Quantitative cancellation away from a single line

Use *Deterministic cube-root lower tail* with a changed gap. Set
$$
 \tau=1/1000,\quad \epsilon=\Lambda^{-500/1499},\quad
 R=1/\epsilon,\quad \Lambda=R^{3-2\tau}.
$$
Use the same smooth compactly supported real test $P$, exact action $L$, weight $W$ and lattice $\mathcal L_R$ as there. Write
$$
 x=h/R,\quad y=p-\sigma h,\qquad
 \Phi(x,y)=RxL(\sigma+y/(Rx)).
$$
Choose a primitive lattice vector $(d/R,m-\sigma d)=\lambda(u,v)$ with $1\le d\le\sqrt R$, $u^2+v^2=1$ and $\lambda\le 3/\sqrt R$. Dirichlet approximation and division by the common factor suffice, whether or not $\sigma$ is rational. In this section $u,v$ denote direction components. Put $Z_0=vx-uy$. The single line $Z_0=0$ consists of multiples of the primitive vector.

**Lemma.** Uniformly in both translations, the sum
$$
 R^{\tau-1}\!\!\!
 \sum_{\substack{R^{-1/100}<x\le R^{1/100}\\
                  |y|\le Cx,\ Z_0\ne0}}
 W(x,y)e(\Phi(x,y)+h\xi-p\eta+1/8)
$$
over the lattice is $O_{P,C}(R^{-3/1000})$ for fixed $C>0$.

**Proof.** Take a dyadic piece $t<x\le2t$ truncated to the indicated range, starting at $t=R^{-1/100}$. On a line parallel to the primitive step the interval length in step units is $O_C(N_0)$ with $N_0=t/\lambda$. Along such a segment the supremum plus total variation of $W$ is
$$
 \ll_{P,C} t^{-1/2}(1+t)^{-4}.
$$
Indeed $y/x$ has bounded variation by monotonicity, and the section transform and its first derivatives decay rapidly in $x$, uniformly in the section. The nonzero line parameters are nonzero integer multiples of $1/(R\lambda)$ by primitivity and the lattice area. Thus there are $O_C(t R\lambda)$ noncentral lines meeting the piece, and at most $2\kappa tR\lambda$ with $0<|Z_0|<\kappa t$, where $\kappa=R^{-1/100}$. In particular no additive constant is needed for these counts. Discarding the latter lines costs at most
$$
 O_{P,C}(R^\tau \kappa t^{3/2}(1+t)^{-4}).
$$

On every remaining noncentral line the exact fifth derivative formula of *Deterministic cube-root lower tail* gives a fifth derivative in step units comparable in absolute value to
$$
 B=(\Lambda/R)\lambda^5 u^3(Z_0/t)^2 t^{-4}.
$$
Indeed the terms after the leading one have relative size $O_C(1/(Ru))=O_C(\lambda/d)$ since $|Z_0|/x$ stays bounded. Translations do not contribute. Hence
$$
 \begin{aligned}
 B&\ll_C R^{2-2\tau-5/2+4/100},\\
 N_0^5 B&\gg R^{2-2\tau} (R\lambda)^{-3}\kappa^2 t
      \gg R^{1/2-2\tau-3/100},\\
 N_0&\gg R^{1/2-1/100}.
 \end{aligned}
$$
Use the differencing lemma in *One-shift covariance beyond polynomial growth* with derivative order five, scale $B$ and logarithmic parameter $M_0=(3/10)\ln R$. The bounds give $N_0^{-5}e^{M_0}\le B\le e^{-M_0}$ and $M_0\le\ln N_0$ for large $R$. The comparison constants lie within the allowed factors $\exp(\pm M_0/16)$. The final induction in that proof gives the explicit saving $\exp(-M_0/64)=R^{-3/640}$ for three differences. Thus every partial sum on a line is $O_C(N_0 R^{-3/640})$.

Partial summation and the line count bound the remaining piece by
$$
 O_{P,C}\big(R^{\tau-3/640} t^{3/2}(1+t)^{-4}\big).
$$
The dyadic weights are summable in both directions, and $3/640-\tau>3/1000$. Adding the discarded contribution proves the lemma. $\square$

# The smooth expansion below the cube-root scale

Write $\Lambda=\lambda_0 b^N$ for $b=2,4$. Recall the unshifted phase lifts $f,g$ at the two active levels $i,j=i-1$ near the minimizing scale $u_b$ from *Shrinking lower tail*. The translations $\eta,\xi$ are arbitrary constants on each block. Write $\langle t\rangle\in[-1/2,1/2)$ for the signed representative modulo one. With $\omega(u)=1/(u\ln b)$, $\omega_b=\omega(u_b)$, let
$$
 \begin{aligned}
 Z(u)&=R(u-u_b,\langle f(u)+\eta\rangle,\langle g(u)+\xi\rangle),\\
 I(P)&=R^3\int_1^b P(Z(u))\omega(u)\,du .
 \end{aligned}
$$
Here $u$ again denotes the scale. The test is fixed and smooth with compact support, so the chart near $u_b$ suffices. Use
$$
 \sigma=V_j/V_i,\quad K=h_j''(u_b)-\sigma h_i''(u_b)>0,\quad D=V_i/K
$$
with $h_l=b^l\rho_l$, $V_l=h_l'(u_b)>0$. Recall
$$
 \begin{aligned}
 L(a)&=g(u_a)-a f(u_a),\qquad g'(u_a)/f'(u_a)=a,\\
 W(x,y)&=\frac{\omega_b}{\sqrt{Kx}}
       \int_{\mathbb R^2}P(Dy/x,v,w)e(x(\sigma v-w))\,dv\,dw ,
 \end{aligned}
$$
where $e(t)=\exp(2\pi\mathrm i t)$.

**Theorem.** Take any primitive step as in Section 1. Put $a=m/d$ and choose a sufficiently large fixed $C$ depending on the support. If $R|a-\sigma|>C$ put $\mathcal R(P)=0$. Otherwise set
$$
 z_0=DR(a-\sigma),\qquad
 \zeta=\frac R d\langle d(L(a)+\xi-a\eta)\rangle ,
$$
and define
$$
 \mathcal R(P)=\frac{R^\tau}{d}\,\omega_b\sqrt{2/K}
 \int_{\mathbb R^2}P(z_0,v,w)(w-\sigma v-\zeta)_+^{-1/2}\,dv\,dw .
 \tag{1}
$$
The kernel is zero for nonpositive argument. Uniformly in both translations and the choice of step,
$$
 I(P)=\omega_b\int_{\mathbb R^3}P+\mathcal R(P)+O_P(R^{-3/1000}).
 \tag{2}
$$
The additional term is nonnegative for $P\ge0$. The coefficient in the kernel is the limiting slope $\sigma$ while the phase in $\zeta$ uses the exact action at $a$. Changing integer lifts does not affect (1), since $da=m$.

## Frequency reduction

Put $M=\Lambda/R=R^{2-2\tau}$, $\mu=\Lambda/R^2=R^{1-2\tau}$,
$\delta=R^{-1/100}$ and $T=R^{1/100}$. As in Section 1 of *Deterministic cube-root lower tail*, double periodization in the phase coordinates gives the absolutely convergent expansion with individual modes
$$
 e(h\xi-p\eta)\int e(hg(u)-pf(u)) A_{p,h}(z)\,dz,\qquad
 A_{p,h}(z)=\omega(u)\int P(z,v,w)e((pv-hw)/R)\,dv\,dw ,
$$
where $u=u_b+z/R$. The zero mode contributes the volume term up to $O_P(R^{-1})$. Use conjugacy to retain $h>0$ with twice the real part. The nonconstant $h=0$ modes together cost $O_P(M^{-2})$.

For $h>0$ outside $|y|\le Cx$, the first phase derivative in $z$ has magnitude $\gg M|y|$ and the next two derivatives are $O(M|y|)$ by the lift bounds. Two integrations by parts give a cost per mode $\ll_P(M|y|)^{-2}(1+x)^{-2}$, retaining decay in $x$ by integrating the amplitude in $w$. Summing first over $p$ using $\sum_{|y|>Cx}|y|^{-2}\ll_C1+x^{-2}$ gives $O_P(R^2/M^2)$ overall.

Inside the band the phase has second derivative comparable to $h\mu$. The integral second derivative estimate with amplitude gives $\ll_P (h\mu)^{-1/2}(1+x)^{-4}$ per mode. There are $O_C(1+x)$ admissible $p$ per $h$. Thus the ranges $x\le\delta$ and $x>T$ together cost
$$
 \ll_P R^\tau(\sqrt\delta+T^{-5/2})\ll_P R^{-4/1000}.
$$
Indeed $(h\mu)^{-1/2}=R^{\tau-1}x^{-1/2}$.

For $\delta<x\le T$ in the band, apply (8) and (9) of *Translated variance* with phase $(g-(p/h)f)/\mu$ in $z$ and parameter $h\mu$. The support and Lipschitz norm of $A_{p,h}$ are uniformly bounded. The phase has stationary point at $z=Dy/x+O_P(R^{-1}\ln R)$ on a fixed extended chart and second derivative there $K+O_P(1/R)$ after division by the parameter. Its full stationary value before division is $hL(p/h)$. Replacing $p/R$ by $\sigma x$ inside the amplitude costs $O_P(T/R)$ since $|y|\le Cx$. Thus the mode equals
$$
 R^{\tau-1}W(x,y)e(\Phi(x,y)+h\xi-p\eta+1/8)
 +O_P\left(\frac{\ln R}{h\mu}+
          \frac{T+\ln R}{R\sqrt{h\mu}}\right).
$$
This includes stationary points outside the support by smooth zero extension. There are $O_P(R T^2)$ terms and $h\mu\ge R^{2-2\tau}\delta$, so the errors total $O_P(R^{-9/10})$. The lemma removes all but the single line $Z_0=0$ within the error in (2).

## Summing the primitive line

The remaining points have $(h,p)=k(d,m)$ for positive integers $k$. They are all outside the band if $R|a-\sigma|>C$. Otherwise $Dy/x=z_0$ and $e(hL(a)+h\xi-p\eta)=e(x\zeta)$ exactly. Put
$$
 B_0(x)=\frac{\omega_b}{\sqrt{Kx}}
   \int P(z_0,v,w)e(x(\sigma v-w))\,dv\,dw,\qquad \Delta=d/R .
$$
The remaining contribution is
$$
 \frac{2R^\tau}d\operatorname{Re}\left(
 e(1/8)\Delta\sum_{\delta<k\Delta\le T}
 B_0(k\Delta)e(k\Delta\zeta)\right).
$$
Uniformly in $z_0$, the supremum plus variation of $B_0$ on $[\delta,T]$ is $O_P(\delta^{-1/2})$ and its integral in absolute value is bounded. These follow by differentiating and using rapid decay of the section transform.

For $|\zeta|\le R^{1/10}$, replacing the weighted sum inside parentheses by the corresponding integral costs
$$
 \ll_P\Delta(\delta^{-1/2}+R^{1/10})
$$
by total variation including endpoint terms. When $|\zeta|>R^{1/10}$, integration by parts bounds the integral by $O_P(\delta^{-1/2}/|\zeta|)$. The sum with its mesh factor has the same bound by partial summation, since $|\Delta\zeta|\le1/2$ and every geometric partial sum costs $O(1/|\Delta\zeta|)$. As $\Delta\le R^{-1/2}$, both replacement errors are $O_P(R^{-9/100})$ even after multiplying by $2R^\tau/d$. Extending the integral to $(0,\infty)$ costs $O_P(R^\tau(\sqrt\delta+T^{-5/2}))$ with the prefactor.

The Abel integral in Section 3 of *Deterministic cube-root lower tail* now gives (1). Indeed for $t=w-\sigma v-\zeta\ne0$,
$$
 2\operatorname{Re}\int_0^\infty x^{-1/2}e(1/8-xt)e^{-2\pi q x}\,dx
 =\sqrt2\operatorname{Re}\big(e(1/8)(q+\mathrm i t)^{-1/2}\big)
 \longrightarrow\sqrt2\, t_+^{-1/2}
$$
as $q\downarrow0$, using the principal branch. The absolute bound $\sqrt2\,|t|^{-1/2}$ is locally integrable in the section, and the integral with $B_0$ converges absolutely before damping. This is an exact identity for each $z_0,\zeta$. No error is amplified by the potentially growing coefficient. This proves (2). $\square$
