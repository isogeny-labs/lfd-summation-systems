For each fixed finite rectangle aspect $r\ge1$, all sufficiently small positive exponents have at most four maximizing phases. Four would require $1<r<r_0$ and three successively smaller gap scales. Two limiting boundary values require particular attention. At $9/16$ a pair can coalesce at the inflection. At zero a group of positions can approach the positive fractional singularity.

# Curvature between positive contacts

Use the notation of *Adaptive scaling of collapsing phase gaps* and *The moving inflection and fine phase gap*. An exponent is exceptional when at least two phases maximize the objective. Along a sequence of exceptional $p\downarrow0$ set
$$
 \omega=\rho/D^2,\quad y=z_0+\omega u,\quad
 N=1/(\kappa D\omega^2),\quad
 \Psi(u)=N B_p(y),\qquad B_p(y)=G_p(S_p(y))+8\ell_p-y ,
$$
where $z_0=Y/p-j\ell_p$ is the center. Recall $\rho=Xp^2e^{-2Y/p}$, $D\ge1$. For each increasing level $Z_q\ne Y$ use the nearest contact $\gamma_q=(Z_q/p-n_q\ell_p-z_0)/\omega$ and weight $\lambda_q=\lambda_{q,p}\asymp_r e^{(Y-Z_q)/p}$. Here $n_q$ is the nearest mesh index so $|\omega\gamma_q|\le\ell_p/2$ and $\lambda_q=G_p'(S_p(z_0))C_q p e^{-n_q\ell_p}/(\kappa k(0)\sqrt\rho)$ in the notation of *The moving inflection*. Count distinct levels, with the doubled coefficient at the square. There are at most two such contacts. At $Z_q=Y$ the increasing correction is supported on $u\le0$.

**Lemma.** For any fixed $M>0$, eventually on $0<u<M$ except at the contacts,
$$
 \Psi'''(u)=-\tfrac38\left(u^{-3/2}
       +\sum_{\gamma_q>u}\lambda_q(\gamma_q-u)^{-3/2}\right)
       (1+o(1)) . \tag{1}
$$
The relative error is uniform, including arbitrarily small $u>0$ and arbitrarily close approaches from the left to any contact. In particular the curvature decreases strictly on every intervening open interval.

**Proof.** Write $S_p=V_p+R_p$ in the offset variable with $V_p$ the fully continued inner sum of (7) in *The moving inflection*. Restore **all** nearest corrections in $R_p$, including the positive correction at $Y$. The proof there bounds $V_p$ through three offset derivatives uniformly on $0<u<M$. Indeed it uses the analytic continuations at the selected indices, so the only needed distance bounds are for the unselected indices. These are at least $p\ell_p/3$ from all breakpoints in the compact positive deficit range outside the peak expansion. The full $S_p$ and its first offset derivative are bounded and $G_p'(S_p(y))/J_p=1+o(1)$ uniformly with $J_p=G_p'(S_p(z_0))\to J>0$.

In $N J_p R_p(y)$ the positive term is $(1+O_r(p))u^{3/2}$ times an analytic factor in $\sqrt{p\omega u}$ equal to one at zero, with the prefactor independent of $u$. Each negative active term is $-\lambda_q s^{3/2}$ times such a factor in $\sqrt{p\omega s}$, where $s=\gamma_q-u$. This is (8) of *The moving inflection* with all active terms restored. As $\omega s$ stays bounded by nearest-index selection, differentiation twice or three times gives the leading derivatives with uniform relative error $O_{r,M}(\sqrt p)$ by analytic expansion. In particular the third derivatives have the same negative sign.

The chain rule gives, with the primes on the right denoting offset derivatives on $S_p,V_p$ and argument derivatives on $G_p$,
$$
 \Psi'''(u)=\frac{G_p'(S_p)}{J_p}
 \frac{d^3}{du^3}(N J_p R_p(y))
 +\frac{\omega}{\kappa D}
 \bigl(G_p'''(S_p)(S_p')^3+3G_p''(S_p)S_p'S_p''+G_p'(S_p)V_p'''\bigr).
$$
The last part is bounded in magnitude by a constant times
$$
 \omega/D+\omega\left(u^{-1/2}+\sum_{\gamma_q>u}\lambda_q(\gamma_q-u)^{-1/2}\right).
$$
Relative to the positive parenthesis in (1), the $u$ term costs at most $\omega M$ and each $0<s\le1$ term costs at most $\omega$. For $s>1$ use the absolute bound $\omega\lambda_q\ll_r p^2 e^{-(Y+Z_q)/p}$ and $u^{-3/2}\ge M^{-3/2}$. This proves (1). $\square$

**Corollary.** For each fixed finite aspect, every sufficiently small positive exponent has at most four maximizing phases. For the square and the coincident aspect there are at most three.

Indeed all maximizing positions are eventually in a fixed compact subinterval of $(-M,M)$ by adaptive localization for sufficiently large $M$. The negative axis there is strictly concave by the upper curvature estimate (3) of *Adaptive scaling*. Zero cannot maximize by the positive right fractional expansion at $Y$ in *Switching of the maximizing phase in base two*. Each positive open interval between consecutive contacts, including the first and last, has at most one local maximum by (1). An interior stationary point with vanishing second derivative has negative derivative immediately to its left. A stationary local maximum in the open piece therefore has negative curvature and the derivative decreases strictly thereafter to its right endpoint. Thus a contact that maximizes can be counted with the piece immediately to its left, since the derivative is continuous and cannot vanish there after an interior maximum in that piece. This gives at most one negative and at most three positive maximizers. At the square and the coincident aspect there is at most one distinct noncoincident contact, giving the stronger count. The maximizing phases and offsets are in bijection on the short interval of *Switching*. Since every violating sequence would be exceptional, this proves the assertion.

# The global count

For clarity, write $g_d(v)=(v_+)^{3/2}-d((-v)_+)^{3/2}$ and $g=g_0$. The rectangle function and levels are
$$
 f(t)=g(t)-g(t-1)-g(t-r)+g(t-1-r),\qquad
 Y=\ln\frac{\max f}{f(1+r)},\qquad Z_q=\ln\frac{\max f}{f(q)}
 \quad(q\in\{1,r\}).
$$
Call a contact strong when $Z_q<Y$ and weak when $Z_q>Y$. The corresponding weights tend to infinity and zero respectively. We have $Z_r<Y$ always. The coincident aspect $r_0$ satisfies $f(1+r_0)=1$, with $Z_1<Y$ below $r_0$ and $Z_1>Y$ above. Thus there are two distinct strong levels exactly for $1<r<r_0$.

Recall the adaptive selection. With $u_+$ the greatest maximizing $u$, split the strong contacts into $\mathcal A_p$ with $\gamma_q>u_+$ and $\mathcal C_p$ with $\gamma_q\le u_+$. Equivalently compare $b_{q,p}=\gamma_q/D^2$ to the greatest maximizing $(y-z_0)/\rho$ before scaling. Then
$$
 D=1+\sum_{q\in\mathcal A_p}\frac{3\lambda_q}{4\sqrt{b_{q,p}}},
 \qquad \beta=\beta_p=\max_{q\in\mathcal C_p}\gamma_q,\qquad
 \max\varnothing=-\infty.
$$
In particular $u_+>0$ and every $\gamma_q$ in $\mathcal A_p$ is at least $9\lambda_q^2/16$ by *Adaptive scaling*.

**Theorem.** For each fixed finite $r\ge1$, the number of global maximizing phases for all sufficiently small positive exponents is at most
$$
 \begin{cases}
 4 &\text{if }1<r<r_0,\\
 3 &\text{if }r=1\text{ or }r\ge r_0 .
 \end{cases}
$$
Along any exceptional sequence with $\beta\to B$ in the extended reals and $B\notin\{0,h\}$, $h=9/16$, the number is eventually exactly two. Along a sequence with four phases, $\beta\to0$ and eventually $D=1$. Label the maximizing positions and contacts in order. Necessarily
$$
 u_1<0<u_2<\chi<u_3<\beta<u_4,\qquad u_4\to1,
 \tag{2}
$$
with both contacts strong. Let their weights at $\chi,\beta$ be $\mu,\Lambda$, respectively, and set
$$
 K=\frac{3\Lambda}{4\sqrt\beta},\qquad H=\frac{3\mu}{4\sqrt\chi}.
$$
Then
$$
 \begin{aligned}
 \Lambda^2\beta&\to1/9,& K^2 u_3&\to1,\\
 \mu^2 K^2\chi&\to1/9,& H^2(u_1,u_2)&\to(-27/64,81/64).
 \end{aligned}\tag{3}
$$
In particular $H/K\to\infty$ and $K\to\infty$. These are necessary conditions only.

## Two groups of positions

Pass to a subsequence on which $\beta\to B$. By *Adaptive scaling*, (5) and (7), $B\le h$ and, for bounded $u$,
$$
 \Psi'(u)=\alpha_p-u+g_d'(u)
 +\tfrac32\sum_{q\in\mathcal C_p}\lambda_q\sqrt{(\gamma_q-u)_+}+O_r(p).
 \tag{4}
$$
Here $d=0$ except at the coincident aspect, where it is the ratio of the increasing and decreasing leading inverse coefficients at $Y$. For $B<h$ the maximizing set tends in Hausdorff distance to the two tied positions $L<h<R$ of $\alpha u-u^2/2+g_d(u)$ on $u\ge B$, with $\alpha_p\to\alpha=R-g_d'(R)$. Thus both groups are nonempty for small $p$. If $B=h$, the eventual bound of three already follows from *Three maximizing phases near the inflection*.

There is exactly one maximizing position near $R$. Indeed on a fixed small neighborhood of $R$, the upper curvature estimate (3) of *Adaptive scaling* gives, almost everywhere,
$$
 \Psi''(u)\le -1+\frac{3}{4\sqrt u}+o(1).
 \tag{5}
$$
To see the constant term, the regular contribution is $(-1+o(1))/D$ and for $q\in\mathcal A_p$ the negative contribution is bounded above by $-(1-o(1))3\lambda_q/(4\sqrt{\gamma_q})$ since $0<u<\gamma_q$ there. These magnitudes without the error sum to $1-1/D$. Other singular terms can only lower the bound. As $R>h$, strict concavity follows by absolute continuity of the derivative.

If $B<0$, including $-\infty$, then $L<0$ by the half-line lemma of *Positive gap profiles at exceptional exponents*. Strict concavity on the negative axis gives uniqueness near $L$. If $0\le B<h$, that lemma gives $L=B$ and $\alpha-L+g_d'(L)<0$. Thus (4) places every maximizer near $L$ strictly below $\beta$. For $B>0$ the positive curvature term stays bounded there and the strong term at $\beta$ makes the curvature strictly negative up to $\beta$ on that neighborhood, proving uniqueness again. This proves the exact count for $B\notin\{0,h\}$.

## The boundary at zero

Any sequence with four maximizers must therefore have $\beta\to0$ by subsequence compactness. Now $L=0$, $R=1$ and $\alpha=-1/2$. All of the first three maximizers lie strictly below $\beta$ and tend to zero. Equality in the count from Section 1 requires one negative maximizer and three positive ones, one per positive piece. Both distinct contacts must separate the three positive positions strictly. Indeed a maximizing contact cannot be followed by a maximizing position in the very next piece, even at its right endpoint. The derivative at the contact is zero, and if the strictly decreasing curvature were positive anywhere in the next piece it would force an immediate increase to the right. Otherwise the derivative decreases strictly throughout the piece.

Thus the two contacts are positive and less than $u_4$. Since $u_3<\beta$, the greater contact must be $\beta$. There are no others, so $\mathcal A_p$ is empty and $D=1$. This proves the ordering (2), and excludes coincidence, hence $d=0$. For now allow the first contact $\chi$ to be weak. At $u_3$ and $u_1$ respectively, (4) gives
$$
 \Lambda\sqrt{\beta-u_3}=1/3+o(1),\qquad
 \Lambda\sqrt{\beta-u_1}+\mu\sqrt{\chi-u_1}=1/3+o(1).
$$
Since $u_1<0<u_3$, these squeeze $\Lambda\sqrt\beta$ to $1/3$. In particular $K\to\infty$.

# Resolving the smaller gaps

We require estimates valid when the change in the original derivative is much smaller than $p$. We derive them by integrating the curvature on the new scale.

## A rescaling argument

Let $(b,W)$ be either $(\beta,\Lambda)$ or, once $\mu\to\infty$ is established, $(\chi,\mu)$. Set $T=3W/(4\sqrt b)$. Consider any negative maximizing $l$ and positive maximizing $t<b$. For either choice we have $T\to\infty$, $T^2 b=9W^2/16\to\infty$ and
$$
 T^2 l\ge-9/16-o(1),\qquad 0<T^2t\le9/4+o(1).
 \tag{6}
$$
Indeed, with $D=1$ and $d=0$, twice differentiating the decomposition used for (1) yields, almost everywhere on bounded $u$ intervals,
$$
 \Psi''(u)=-1+o(1)+(1+o(1))g''(u)
 -\sum_{(s,w)\in\{(\chi,\mu),(\beta,\Lambda)\}}
 (1+o(1))w g''(s-u).
 \tag{7}
$$
Here $g''(v)=3/(4\sqrt v)$ on the positive axis and zero on the negative axis. The errors are uniform and each singular term has its own relative error. The regular part of the chain rule is $(G_p''(S_p)(S_p')^2+G_p'(S_p)V_p'')/\kappa=-1+o(1)$ by the regular bounds cited in Section 1, valid also on the negative side after full continuation. All singular terms are locally integrable and $\Psi'$ is absolutely continuous.

On $0<u<t$ the selected negative term has magnitude at least $(1-o(1))T$. On $u<0$ the curvature is negative, with the same lower bound on its magnitude for $-T^{-2}<u<0$ since $T^2 b\to\infty$. Integrating between the stationary extrema gives
$$
 (1-o(1))T\min(-l,T^{-2})
 \le(1+o(1))\tfrac32\sqrt t-(1-o(1))Tt
 \le\frac{9/16+o(1)}{T}.
$$
The nonnegativity of the middle expression and the strict inequality $9/16<1$ prove (6).

For $v=T^2u$ let $P_T(v)=T^3\Psi(v/T^2)$ and $v_t=T^2 t$. In $P_T''=\Psi''(v/T^2)/T$ the selected negative term becomes $-1+o(1)$ on every compact interval. The regular part is $O(1/T)$ and the positive term is $(1+o(1))g''(v)$. For the other contact $(s,w)$ its contribution is
$$
 -(1+o(1))w g''(T^2s-v).
 \tag{8}
$$
In particular if $T^2s\to\infty$ and $3w/(4T\sqrt s)\to0$, this last term vanishes uniformly on compact sets. If $w\to0$ its integral over any such interval tends to zero uniformly in the contact location, by the square root modulus. In either case, integrating from the stationary position $v_t$, uniformly on compact sets we have
$$
 P_T'(v)=A_T-v+g'(v)+o(1),\qquad
 A_T=v_t-g'(v_t).
 \tag{9}
$$
All these estimates use the curvature before integration. They avoid multiplying the absolute error of (4) by $T$.

**Consequence of (9).** In either case just described,
$$
 (T^2l,T^2 t)\longrightarrow(-27/64,81/64).
 \tag{10}
$$
Indeed pass to limits $l_*\le0\le t_*$ by (6). The normalized differences $P_T(v)-P_T(0)$ converge uniformly on compact sets to
$$
 \Phi(v)=(t_*-g'(t_*))v-v^2/2+g(v).
$$
Every fixed real competitor is eventually admissible since its original offset tends to the interior optimum. Therefore $l_*,t_*$ both maximize $\Phi$ on the whole line. If $t_*=0$, the slope is zero and $\Phi$ strictly increases immediately to the right of zero. Hence the two maxima are distinct, and the unrestricted tie in *Positive gap profiles* with $d=0$ gives exactly (10). The argument applies to every convergent extraction.

## The first inner scale

Take $T=K$, $l=u_1$, $t=u_3$ and write $v_i=K^2 u_i$, $\xi=K^2\chi$. We also have
$$
 0<v_2<\xi\le h+o(1).
 \tag{11}
$$
In fact the derivative immediately after $u_2$ decreases strictly up to $\chi$ by (1), so $\Psi'(\chi)<0$. It must increase somewhere in $(\chi,u_3)$ to return to zero. By (7) a point of positive curvature there satisfies $(1-o(1))K\le(1+o(1))3/(4\sqrt u)$. This proves (11).

If the contact at $\chi$ is weak along a subsequence, then $\mu\to0$ there, so (9) and (10) apply. Any cluster point of $v_2$ must also maximize the unrestricted limiting objective, by the same compact comparison. Neither maximum belongs to $[0,h]$, contradicting (11). Thus eventually both levels are strong and necessarily $1<r<r_0$, proving the claimed improved count by contradiction for every other aspect.

Now $\mu\to\infty$. In (8) the other term at scale $K$ has location $\xi<v_3$. Integrating from $v_3$ gives, uniformly on fixed compact sets,
$$
 P_K'(v)=A_K-v+g'(v)+(1+o(1))\tfrac32\mu\sqrt{(\xi-v)_+}+o(1).
 \tag{12}
$$
The relative estimate follows because the integrand of that term has one sign throughout, so the error is bounded by a vanishing fraction of its integral. The remaining absolute error tends to zero by the same argument as for (9). Since $v_1<0$ and $v_1,v_3$ are bounded, stationarity at $v_1$ implies $\xi-v_1=O(\mu^{-2})$. Thus $v_1,v_2,\xi\to0$.

Pass to a limit $v_3\to t_*\ge0$. On the interval between $v_1$ and $v_3$ the extra derivative term in (12) is bounded and supported on a segment of length $O(\mu^{-2})$. Its integral there tends to zero. Consequently equality of the values at $v_1,v_3$ gives
$$
 0=(t_*-g'(t_*))t_*-t_*^2/2+g(t_*)=(t_*^2-t_*^{3/2})/2 .
$$
If $t_*=0$, comparison with the fixed competitor $v=1$ by integration from $v_3>\xi$ would give $P_K(1)-P_K(v_3)\to1/2$, contradicting maximality. Therefore $v_3\to1$ and $A_K\to-1/2$. Equation (12) at $v_1$ and $v_2$ now gives
$$
 \mu\sqrt{\xi-v_1}\to1/3,\qquad \mu\sqrt{\xi-v_2}\to1/3 .
$$
Since $v_1<0<v_2$ we conclude $\mu^2\xi\to1/9$.

## The second inner scale

Now $H/K=3\mu/(4\sqrt{\xi})\sim9\mu^2/4\to\infty$. Apply (6)–(10) with $T=H$, $l=u_1$, $t=u_2$. The other contact at $\beta$ satisfies $H^2\beta\to\infty$ and $3\Lambda/(4H\sqrt\beta)=K/H\to0$. This gives the last pair in (3), completing the proof. $\square$

Write $\Delta_i$ for the circular phase distance between the maximizers with successive positions $u_i,u_{i+1}$. On a sequence of four-way ties the three distances thus satisfy
$$
 \Delta_1\sim\frac{\rho}{\ell_p}\frac{27}{16H^2},\qquad
 \Delta_2\sim\frac{\rho}{\ell_p K^2},\qquad
 \Delta_3\sim\frac{\rho}{\ell_p}.
$$
Here $\ell_p=\ln(2)/(3-2p)$. These follow from equality of objective values, the short phase interval and $D=1$.

# Checks and interpretation

Run with assertions enabled and Python 3.10 or later in the proof directory.

    python3 verify_triple_inflection.py | diff - triple-inflection-checks.txt
    python3 verify_global_multiplicity.py | diff - global-multiplicity-checks.txt

The weak-contact contradiction has a strict limiting deficit. For the unrestricted tie $\Phi(v)=-27v/64-v^2/2+g(v)$ the maximum equals $729/8192$. On $[0,h]$ convexity places the maximum at an endpoint, with value $27/1024$ at $h$. The difference is $513/8192$.

The second checker also takes 64 pairs of independently varying weights from $2^3$ to $2^{128}$ and sets the two leading relations $\Lambda^2\beta=\mu^2K^2\chi=1/9$ exactly. It checks the ordering and spacing identities at the predicted positions. To test the curvature replacement by a quadratic on scale $T$, it retains each distant contact at location $b$ with weight $W$ in the form
$$
 -W\left((T^2b-v)^{3/2}-(T^2b)^{3/2}+\tfrac32 T\sqrt b\,v\right).
$$
After adding the regular quadratic $-v^2/(2T)$, the linear term with limiting slope, and $g(v)$, it compares values and derivatives with those of the limiting objective. It uses the $\beta$ term at $T=K$, $v=1$, where the $\chi$ term is inactive, and both terms at $T=H$, $v=-27/64,81/64$. The grid tolerances are $4/K$ and $8K/H$ respectively. Integer square roots give rational enclosures of width $2^{-2048}$ before cancellation. These checks use the leading parameters separately at each scale. They do not construct a single objective attaining a four-way tie.

## Scope

The global counts concern the scalar problem at $\tau=p$, $\beta=0$ in the height notation, separate from the adaptive boundary $\beta$ used above. They apply at each fixed finite aspect with a possibly aspect-dependent onset. They neither prove optimality of the bounds nor realize a four-way tie on the mesh. The number of exceptional exponents at a fixed index and full spectrum for the square are separate questions. No aspect or arithmetic type is assigned to either actual optimizer. No equidistribution is assumed on an admissible block orbit.

The arithmetic interpretation has a separate gauge on shifts. Retain the assumptions of *Generic law*, Section 6, including irrational $\sigma$, fixed positive $s$ and lower height $h$ in that setting, divergence at every positive cutoff and summability for the grouped peaks above $h/2$. For a prescribed first sequence, suppression means finite Hausdorff measure in the shift gauge on some open arc of fixed second shifts at the specified exact limsup height. By *Exact supremum of suppressed interval widths*, the supremal normalized width $\ln(H/h)/p$ obtainable by choosing the first sequence equals the minimum of the scalar phase width over the nonempty compact divergent phase set. Write $\mathcal M(r,p)$ for the set of maximizing phases. Each nonempty compact subset of $\mathcal M(r,p)$ thus gives the scalar maximum. In particular either extreme singleton and the pair are possible abstract phase sets at any exceptional exponent. For the pure power gauge the continued fraction examples of *Generic law* allow each such finite prescription separately at fixed exponent, with arbitrarily rapid denominator growth.

Under the divergence test almost every sequence of independent uniform first shifts has no suppressed height by *Exact positive heights*. Infinite measure on every open arc does not imply membership of any particular second shift. By *Dual sums* the original recursion uses the pair of zero shifts. Neither the abstract examples nor the result on independent first shifts classifies that pair.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ above are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
