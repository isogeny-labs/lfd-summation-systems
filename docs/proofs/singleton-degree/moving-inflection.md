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

## Uniform control through the third derivative

For clarity first continue all nearest terms, removing even the contributions that will be restored in $\widetilde S_p$. Put
$$
 V_p(y)=S_p(y)+\sum_{Z_q\ne Y}E_q(y)
 -\frac{p e^{-j\ell_p}}{k(0)}g(y-z)L_c\!\left(\sqrt{p(y-z)}\right).
$$
This is smooth on our neighborhood. In derivatives with respect to $y$ one has
$$
 V_p^{(i)}(y)=S_0^{(i)}(y_2)+O_r(p)\quad(0\le i\le 2),\qquad
 V_p'''(y)=O_r(1). \tag{7}
$$
Indeed $j\asymp_r1/p$. For $n\le\theta j$, with sufficiently small fixed $\theta>0$, all terms use the peak expansion $T_p(s)=\sqrt s\,V(ps)$ with analytic $V$, $V(0)=1$. All selected terms are beyond this cutoff. Since $y$ stays bounded away from zero, three offset derivatives and one exponent derivative at intermediate exponents cost at most a polynomial in $n$ times $e^{-n\ell_0}$. This gives (7) for the retained sum by $y=y_2+O_r(p)$ and the exponentially small limiting tails. Analytic inversion on the compact positive input range also gives $G_p=G_0+O_r(p)$ through three derivatives.

In the discarded tail deficits are bounded below by a positive constant. On compact deficit ranges every unselected index stays at distance at least $p\ell_p/3$ from all breakpoints by nearest-index choice. The inverse expansions bound derivatives through order three by $O_r(1+p^{-3/2})$ there. Distinct selected levels have index differences of order $1/p$ and their fully continued terms have bounded deficit derivatives. For large $v$, derivatives of the width through order three are $O_r(e^{2v})$. To extend (5) of *Switching* to order three, use the integral representation of $f$ there, giving $f'''(x)=O_r(x^{-7/2})$ at infinity. The large inverse $x\asymp_r e^{2v}$ has $x',x''=O_r(x)$ and $|f'(x)|\asymp_r x^{-3/2}$. Differentiating $f(x)=m_f e^{-v}$ a third time gives $x'''=O_r(x)$ as well. The small inverse is eventually $(m_f e^{-v})^{2/3}$. Thus the weighted tail through order three costs only a polynomial in $1/p$ times the tail of $e^{-(1-2p)n\ell_p}$. This proves (7). Restoring any subset of the selected terms preserves the estimates through order one, since each correction and its first offset derivative are exponentially small. In particular they hold for $S_p$ and $\widetilde S_p$.

Now put $R_p=\widetilde S_p-V_p$ and differentiate in $u$ the function $M_p(u)=N J_p R_p(z+\omega u)$. Its terms are
$$
 \begin{aligned}
 &A_p\,g(u)\,L_c(\sqrt{p\omega u})/C_c,\qquad
 A_p=\frac{J_p e^z C_c}{\kappa k(0)\sqrt X}=1+O_r(p),\\
 &-\lambda_{q,p}\,g(\gamma_q-u)
 L_q\!\left(\sqrt{p\omega(\gamma_q-u)_+}\right)/C_q,
 \qquad q\in\mathcal A_p\ \text{or}\ Z_q>Y .
 \end{aligned}\tag{8}
$$
For $s>0$ each normalized factor $g(s)L(\sqrt{p\omega s})/L(0)$ has second and third derivatives
$$
 \frac{3}{4\sqrt s}\left(1+O_r(\sqrt{p\omega s})\right),
 \qquad
 -\frac{3}{8s^{3/2}}\left(1+O_r(\sqrt{p\omega s})\right),
$$
respectively, by analytic expansion. Here $p\omega s=O_r(p)$ for every argument used. Higher contacts are either inactive or have $\gamma_q-u\ge\eta/2$, so both derivatives of their terms are exponentially small. Any fixed inverse powers of $\eta$ are absorbed by exponential decay for sufficiently small $p$. For the first term $p\omega u$ is exponentially small.

For $q\in\mathcal A_p$ one has $\gamma_q\ge 9\lambda_{q,p}^2/16$ by (4) of *Adaptive scaling*. Put $a_q=3\lambda_{q,p}/(4\sqrt{\gamma_q})$, so $\sum a_q=1-1/D$. Its term in (8) has second derivative
$$
 -a_q+O_r(a_q/\gamma_q+a_q\sqrt{p\omega\gamma_q})
$$
and third derivative $O_r(a_q/\gamma_q)$. The second error in the curvature is exponentially small because
$$
 a_q\sqrt{p\omega\gamma_q}=\tfrac34\lambda_{q,p}\sqrt{p\omega}
 =O_r(p^{3/2}e^{-Z_q/p}/D).
$$
This weighted estimate is needed to obtain order $p$ even when the original mesh displacement stays away from zero. We have proved
$$
 M_p''(u)=\frac{3}{4\sqrt u}-(1-1/D)+O_r(p),\qquad
 M_p'''(u)=-\frac{3}{8u^{3/2}}+O_r(p). \tag{9}
$$

In the chain rule for (6), writing $S=\widetilde S_p(y)$ and using offset derivatives on the right,
$$
 \begin{aligned}
 F_p''(u)
 &=\frac{G_p''(S)(S')^2+G_p'(S)V_p''}{\kappa D}
    +\frac{G_p'(S)}{J_p}M_p''(u),\\
 F_p'''(u)
 &=\frac{\omega}{\kappa D}
   \left(G_p'''(S)(S')^3+3G_p''(S)S'S''+G_p'(S)V_p'''\right)
   +\frac{G_p'(S)}{J_p}M_p'''(u).
 \end{aligned}
$$
By (7) the first fraction in the curvature equals $(-1+O_r(p))/D$. Also $G_p'(S)/J_p=1+O_r(p)$ and $S''=O_r(D)$ by (7) and (9). Hence the first term of the third derivative is $O_r(\omega)$. This proves (3) with no growth restriction on $D$. The limiting curvature changes sign at $h$ and the third derivative is bounded strictly below zero on the neighborhood. This gives existence and uniqueness of $h_p$ there and $|h_p-h|=O_r(p)$ by the mean value theorem.

## The exact force at the lower boundary

On the left of $\beta_p$ in the fixed neighborhood, $\Psi_p$ is strictly concave for sufficiently small $p$. In fact (3) of *Adaptive scaling*, divided by $D$ and evaluated at $x=u/D^2$, gives almost everywhere
$$
 \Psi_p''(u)\le O_r(1)-(1-o(1))\frac{3\Lambda}{4\sqrt{\beta_p-u}} .
$$
The other negative singularities can only lower the bound. Since $\Lambda\to\infty$ and the first derivative is absolutely continuous, strict concavity follows even across other lower contacts.

Put $E=\widetilde S_p-S_p$ and take $u<\beta_p$ in the neighborhood. Differentiation in $y$ gives
$$
 -E'(y)=(1+o(1))\frac32\sum_{q\in\mathcal C_p}
 \frac{p e^{-n_q\ell_p} C_q}{k(0)}\sqrt{\omega(\gamma_q-u)_+},
 \qquad 0\le E(y)\ll_r \omega(-E'(y)).
$$
The relative estimate is uniform because each active displacement lies in $(0,2a_0\omega]$ and all derivative contributions have the same sign. At a contact the corresponding summand and its derivative vanish. The exact difference of outer derivatives is
$$
 \frac{\Psi_p'(u)-F_p'(u)}{N\omega}
 =-G_p'(S_p(y))E'(y)
 +\bigl(G_p'(S_p(y))-G_p'(\widetilde S_p(y))\bigr)\widetilde S_p'(y).
$$
The second term is $O_r(E(y))$, while $G_p'(S_p(y))/J_p\to1$ uniformly and $J_p\to J>0$. Since $N\omega^{3/2}=1/(\kappa\sqrt\rho)$, this proves (1) with precisely the weights $\lambda_{q,p}$. In particular the error is relative to the force itself even at arbitrarily small positive distances from the boundary.

We can now apply the local lemma with $b=\beta_p$, $a=h_p$ and $c=3/(8h^{3/2})=8/9$. The localization of all maximizers comes from *Adaptive scaling* and exceptionality supplies at least two. This proves (4), including the single-contact formula and the exact count of offsets. Their equal objective values make the phase difference exactly the offset difference divided by $\ell_p$ modulo one. This distance is positive and less than $1/2$ for small $p$. Every maximizing phase arises from those offsets by *Switching*, proving the count and (5). $\square$

# Checks and scope

Run with Python 3.10 or later and assertions enabled in the proof directory.

    python3 verify_adaptive_gaps.py | diff - adaptive-gaps-checks.txt
    python3 verify_moving_inflection.py | diff - moving-inflection-checks.txt

The second checker translates the inflection to zero. On $[-1/8,1/8]$ it takes
$$
 F(x)=\tfrac c2(t^2x-x^3/3),\quad c=8/9,\quad s=2t+t^6,\quad l=-s,\qquad
 \Psi(x)=F(x)-\sum_i\lambda_i g(\gamma_i-x).
$$
Write $V=F(l)-F(t)>0$, $P=-F'(l)>0$ and $e=3V/(2P)$. For a single contact choose $\gamma_1-l=e$. For two choose depths $3e/2,e/2$. Divide $2P/3$ equally between the quantities $\lambda_i\sqrt{\gamma_i-l}$. These choices give $l,t$ equal values and zero derivatives for $\Psi$. The checker verifies the ordering and that the top penalty alone makes the left interval strictly concave. The cubic on the right has its maximum there at $t$, as $F(t)>F(\max_i\gamma_i)$ and $t$ is the only interior local maximum there. Thus the examples are global ties on the displayed interval.

The 200 exact examples include $t=2^{-1024}$. All 700 ratios for the gap from the boundary, slope magnitude, force sum and single-contact penetration differ from one by less than $20t^5$ on the tested grid. The checker uses rational weighted square roots and squared weights. These are tests of the local lemma, with no claim that a prescribed configuration is attained on the original mesh.

## Scope

The results concern the scalar problem at $\tau=p$, $\beta=0$. The multiplicity statement is eventual along the specified exceptional sequences. It gives no existence result for these sequences, and it leaves open the case of an approaching higher contact. It does not count exceptional exponents at any one index, or settle full spectrum for the square. As in *Adaptive scaling*, the normalization uses the greatest maximizing position. No aspect or arithmetic type is assigned to either actual optimizer. No equidistribution is assumed for an admissible block orbit.

The arithmetic interpretation has a separate gauge on shifts. Retain the assumptions of *Generic law*, Section 6, including irrational $\sigma$, fixed positive $s$ and lower height $h$ in that setting, divergence at every positive cutoff and summability for the grouped peaks above $h/2$. For a prescribed first sequence, suppression means finite Hausdorff measure in the shift gauge on some open arc of fixed second shifts at the specified exact limsup height. By *Exact supremum of suppressed interval widths*, the supremal normalized width $\ln(H/h)/p$ obtainable by choosing the first sequence equals the minimum of the scalar phase width over the nonempty compact divergent phase set. Write $\mathcal M(r,p)$ for the set of maximizing phases. Each nonempty compact subset of $\mathcal M(r,p)$ thus gives the scalar maximum. In particular either extreme singleton and the pair are possible abstract phase sets at any exceptional exponent. For the pure power gauge the continued fraction examples of *Generic law* allow each such finite prescription separately at fixed exponent, with arbitrarily rapid denominator growth.

Under the divergence test almost every sequence of independent uniform first shifts has no suppressed height by *Exact positive heights*. Infinite measure on every open arc does not imply membership of any particular second shift. By *Dual sums* the original recursion uses the pair of zero shifts. Neither the abstract examples nor the result on independent first shifts classifies that pair.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ above are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
