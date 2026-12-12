The adaptive normalization in *Adaptive scaling of collapsing phase gaps* isolates a single possible position of coalescence, $h=9/16$. To measure much smaller gaps we center at the inflection of a smooth continuation for the current exponent. The following local argument uses the exact slope at the boundary, so it does not require a comparison between the gap and a predetermined error scale.

# A local tie near an inflection

Consider a sequence of $C^1$ objectives $\Psi$ on a fixed neighborhood of $h$ with a boundary $b\to h$. Let $F$ be a $C^3$ function on the neighborhood, varying with the sequence, such that

* $\Psi=F$ for $u\ge b$ and $\Psi$ is strictly concave for $u\le b$ there.
* $F''$ vanishes at $a\to h$, and $F'''$ is strictly negative with $F'''(u)\to-c$ whenever $u\to h$, for a constant $c>0$.
* There is a finite nonempty collection of locations $\gamma_i\le b$ of maximum $b$ and positive weights $\lambda_i$. Choose any weight $\Lambda\to\infty$ at $b$. Whenever $u<b$ tends to $h$,
$$
 \Psi'(u)-F'(u)=(1+o(1))\tfrac32
 \sum_i \lambda_i\sqrt{(\gamma_i-u)_+}.
 \tag{1}
$$

**Lemma.** Suppose there are at least two distinct global maximizers and all global maximizers lie arbitrarily close to $h$ eventually. Then eventually there are exactly two, say $l<t$, and
$$
 \begin{aligned}
 l&<b<a<t,\qquad \delta=a-b>0,\qquad t-b\sim 3\delta/2,\\
 -F'(b)&\sim 3c\delta^2/8,\qquad
 \sum_i \lambda_i\sqrt{(\gamma_i-l)_+}\sim c\delta^2/4,\\
 b-l&=O(\delta^4/\Lambda^2).
 \end{aligned}\tag{2}
$$
If only the chosen term contributes at $l$, then $b-l\sim c^2\delta^4/(16\Lambda^2)$.

**Proof.** If $b\ge a$, the two pieces are strictly concave and their first derivatives match, precluding a tie. Otherwise $F$ is strictly convex on $[b,a]$. No point of $[b,a)$ can maximize since an interior maximum of $\Psi$ is stationary and $F$ would increase immediately to the right. At $a$ a stationary point would have strictly negative derivative just to its left. Strict concavity on either outer interval leaves at most one maximizer in each. Hence the two positions and their ordering are forced. In particular $m=-F'(b)>0$ by strict concavity on the left and stationarity at $l$.

Write $w=t-b$ and $e=b-l$. We have $0<\delta<w\to0$. Uniformly on $[l,t]$,
$$
 F''(v)=(c+o(1))(a-v)
$$
by integration of $F'''$. Consequently $m=\int_b^t F''(v)\,dv=O(w^2)$. At $l$, stationarity and (1) give
$$
 \Lambda\sqrt e\le -F'(l)=m+O(e)
$$
eventually. The error is absorbed into the left side since $\sqrt e/\Lambda\to0$. Thus $e=O(m^2/\Lambda^2)$ and $-F'(l)\sim m$. This estimate uses no separation between the locations.

Concavity bounds the value gain $\Psi(l)-\Psi(b)$ between zero and $me$. Since $\Psi(l)=F(t)$, the exact tangent remainder gives
$$
 -me\le F(b)-F(t)=\int_b^t (v-b)F''(v)\,dv
 =c\left(\frac{\delta w^2}{2}-\frac{w^3}{3}\right)+o(w^3)\le0.
$$
Here $me=O(w^6/\Lambda^2)=o(w^3)$. Dividing by $w^3$ yields $\delta/w\to2/3$. In turn $m=c(\delta w-w^2/2)+o(w^2)\sim3c\delta^2/8$. Equation (1) at $l$ proves the remaining claims. $\square$

# Application to the phase objective

Fix $1\le r<\infty$. We recall the definitions of *Adaptive scaling of collapsing phase gaps*, using $T_p$ for its width function $F_p$ to reserve $F_p$ for the smooth continuation. Put $g(x)=(x_+)^{3/2}$ and
$$
 \begin{aligned}
 c_*&=1+r,\quad f(x)=g(x)-g(x-1)-g(x-r)+g(x-c_*),\qquad m_f=\max f,\\
 Y&=\ln(m_f/f(c_*)),\qquad Z_q=\ln(m_f/f(q))\quad(q\in\{1,r\}),\\
 C_c&=f(c_*)^{3/2}/(-f'(c_*))^{5/2},\qquad C_q=m_q f(q)^{3/2}/f'(q)^{5/2}.
 \end{aligned}
$$
Count distinct $q$, with $m_q=2$ for the square and one otherwise. The width $W_0(v)$ at height $m_f e^{-v}$ has leading coefficient $k(0)$ in $\sqrt v$. Use
$$
 \begin{aligned}
 \ell_p&=\ln(2)/(3-2p),\quad T_p(s)=W_0(ps)/(k(0)\sqrt p),\qquad T_0(s)=\sqrt{s_+},\\
 S_p(y)&=\sum_{n\ge0}e^{-n\ell_p}T_p(y+n\ell_p),\qquad G_p(s)=T_p^{-1}(e^{-8\ell_p}s),\\
 B_p(y)&=G_p(S_p(y))+8\ell_p-y .
 \end{aligned}
$$
At the limiting optimum $y_2$ define $\kappa=-B_0''(y_2)>0$, $J=G_0'(S_0(y_2))$ and
$$
 X=\left(\frac{J e^{y_2} C_c}{\kappa k(0)}\right)^2,\qquad \rho=X p^2 e^{-2Y/p}.
$$
Take any sequence of exceptional $p\downarrow0$, meaning more than one global maximizing phase. For small $p$ all maximizing offsets lie in the short interval $I$ of *Switching of the maximizing phase in base two*. On it the phase is $(B_p(y)+y)/\ell_p$ modulo one. The unique $j$ with $z=Y/p-j\ell_p$ in $I$ has $z=y_2+O_r(p)$. Set $J_p=G_p'(S_p(z))$. For $Z_q\ne Y$ take a nearest mesh index $n_q$ as follows.
$$
 \delta_q=Z_q/p-n_q\ell_p-z,\qquad |\delta_q|\le\ell_p/2,\qquad
 b_{q,p}=\delta_q/\rho,\qquad
 \lambda_{q,p}=\frac{J_p C_q\,p e^{-n_q\ell_p}}{\kappa k(0)\sqrt\rho}.
$$
Thus $\lambda_{q,p}\asymp_r e^{(Y-Z_q)/p}$. Write $x_+$ for the greatest maximizing $(y-z)/\rho$, positive for small $p$ by *Adaptive scaling*. Define
$$
 \begin{aligned}
 \mathcal A_p&=\{q:Z_q<Y,\ b_{q,p}>x_+\},&
 \mathcal C_p&=\{q:Z_q<Y,\ b_{q,p}\le x_+\},\\
 D&=1+\sum_{q\in\mathcal A_p}\frac{3\lambda_{q,p}}{4\sqrt{b_{q,p}}},&
 \omega&=\rho/D^2,\qquad u=(y-z)/\omega,\\
 \gamma_q&=\delta_q/\omega,&
 \beta_p&=\max_{q\in\mathcal C_p}\gamma_q .
 \end{aligned}
$$
As before the empty maximum is $-\infty$. Write $u_-,u_+$ for the extreme maximizing $u$.

**Theorem.** Suppose $\beta_p\to h=9/16$ and, for a fixed $\eta>0$, every $Z_q>Y$ satisfies $|\gamma_q-h|\ge\eta$ eventually. The latter condition is automatic for $1\le r\le r_0$, where $f(c_*)=1$ at the coincident aspect $r_0$. No lower contacts need to be separated. On a fixed neighborhood of $h$ the smooth continuation $F_p$ defined below has a unique inflection $h_p=h+O_r(p)$ and satisfies uniformly
$$
 F_p''(u)=-1+\frac{3}{4\sqrt u}+O_r(p),\qquad
 F_p'''(u)=-\frac{3}{8u^{3/2}}+O_r(p).
 \tag{3}
$$
The neighborhood and onset may depend on $\eta$. Eventually there are exactly two global maximizing offsets and two global maximizing phases. For $\delta=h_p-\beta_p$ and any $\Lambda=\lambda_{q,p}$ at $\gamma_q=\beta_p$ with $q\in\mathcal C_p$,
$$
 \begin{aligned}
 u_-&<\beta_p<h_p<u_+,\qquad u_+-\beta_p\sim 3\delta/2,\qquad
 F_p'(\beta_p)\sim-\delta^2/3,\\
 \sum_{q\in\mathcal C_p}\lambda_{q,p}\sqrt{(\gamma_q-u_-)_+}
 &\sim 2\delta^2/9,\qquad
 \beta_p-u_-=O(\delta^4/\Lambda^2).
 \end{aligned}\tag{4}
$$
For a single contributing contact at $u_-$ the last distance is asymptotic to $4\delta^4/(81\Lambda^2)$. The circular phase gap is
$$
 \frac{\rho}{D^2\ell_p}(u_+-u_-)\sim\frac{3\rho\delta}{2D^2\ell_p}.
 \tag{5}
$$
There is no prescribed lower bound on $\delta$. In particular $h_p$ in this statement is the exact inflection. Substitution of $h$ for $h_p$ in (4)–(5) need not be justified by (3).

## Removing the boundary corrections

Work on $|u-h|\le a_0$ for fixed $0<a_0<\min(h/2,\eta/2)$. All maximizers are in its interior eventually by (7) of *Adaptive scaling*. At an increasing breakpoint $Z_q$, the increasing inverse equals its analytic continuation from $v>Z_q$ plus
$$
 g(Z_q-v)L_q(\sqrt{(Z_q-v)_+}),\qquad L_q(0)=C_q.
$$
At $Y$ the decreasing inverse equals its continuation from below plus $g(v-Y)L_c(\sqrt{(v-Y)_+})$ with $L_c(0)=C_c$. These are the analytic inverse expansions in *Positive gap profiles*, proof of (7). They follow by dividing the level equation by the deficit increment after subtracting the breakpoint value and solving for the displacement divided by the absolute increment as an analytic function of its square root. Nonzero branch slopes give the implicit derivatives. The increasing correction is subtracted in the width. At $Z_q=Y$ it is identically zero here because $u>0$.

Let $y=z+\omega u$. For $Z_q\ne Y$ write the nonnegative correction in the sum as
$$
 E_q(y)=\frac{p e^{-n_q\ell_p}}{k(0)}
 g(\delta_q-(y-z))L_q\!\left(\sqrt{p(\delta_q-(y-z))_+}\right).
$$
Indeed the deficit at $n_q$ is $Z_q+p(y-z-\delta_q)$, so the local expansion applies on the whole neighborhood for small $p$. Use the exact inner continuation
$$
 \widetilde S_p(y)=S_p(y)+\sum_{q\in\mathcal C_p}E_q(y).
$$
With $N=1/(\kappa D\omega^2)=D^3/(\kappa\rho^2)$ set
$$
 \Psi_p(u)=N B_p(y),\qquad
 F_p(u)=N\left(G_p(\widetilde S_p(y))+8\ell_p-y\right).
 \tag{6}
$$
Then $\Psi_p=F_p$ for $u\ge\beta_p$. Keeping the full analytic factors in the continuation removes the entire one-sided contributions, including terms of order two and higher in the deficit increment.
