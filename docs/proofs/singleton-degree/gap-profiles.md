For each fixed rectangle, a positive limiting phase gap determines two limiting maximizing positions once the nearby breakpoint locations are fixed on the relevant scales. We derive the two positions, account for the extra curvature or lower boundary imposed by each contact, and give an exact criterion for reaching the largest gap.

# Two tied maxima on a half-line

For $d\ge0$ use the constants of *Sharp limsup at the coincident aspect*. With $v\ge\sqrt3$ the unique solution of $d=v(v^2-3)/(3v^2-1)$, put
$$
 g_d(u)=(u_+)^{3/2}-d((-u)_+)^{3/2},\quad
 S(d)=\frac{3v}{3v^2-1},\quad T(d)=v S(d),\quad
 \Gamma(d)=S(d)^2+T(d)^2 .
$$
For $d\ge0$, $K\ge1$ and a lower endpoint $b\in\mathbb R\cup\{-\infty\}$ consider
$$
 a x-K x^2/2+g_d(x),\qquad x\ge b.
$$
Write $u=K^2x$, $B=K^2b$ and $\alpha=Ka$. Multiplication by $K^3$ gives
$$
 \Phi_\alpha(u)=\alpha u-u^2/2+g_d(u),\qquad u\ge B.
$$
Put $H(u)=u-g_d'(u)$, $h=9/16$, $L_0=-S(d)^2$ and $R_0=T(d)^2$.

**Lemma.** For $B\ge h$ the maximum is unique for every slope. For $B<h$ exactly one slope gives multiple global maxima. At that slope the maximizers are exactly $L<h<R$ with $\alpha=H(R)$.

* If $B\le L_0$, then $(L,R)=(L_0,R_0)$.
* If $L_0<B<h$, then $L=B$ and $R$ is the unique root above $h$ of
$$
 g_d(B)-g_d(R)-g_d'(R)(B-R)=(R-B)^2/2. \tag{1}
$$
  For $B=-s^2<0$ take $s>0$. Then $t=\sqrt R$ satisfies
$$
 t^4-t^3+2s^2(t^2-3t/2)+s^4+2ds^3=0.
$$
  For $B=s^2\ge0$ take $s\ge0$ and
$$
 \sqrt R=(1-2s+\sqrt{1+4s})/2 .
$$

The gap in $x$ is $(R-L)/K^2$. It equals $\Gamma(d)/K^2$ up to $B=L_0$ and thereafter decreases continuously and strictly to zero at $h$.

**Proof.** On the negative half-axis $H$ increases strictly. On $[0,h]$ it decreases strictly and on $[h,\infty)$ increases strictly, since there $H(u)=u-3\sqrt u/2$. As $\Phi_\alpha'=\alpha-H$, strict concavity proves the first assertion. For $B<h$, $h$ cannot be a maximum. Even when $\alpha=H(h)$, the derivative is strictly negative just to its left.

Compare the maxima over $[B,h]$ and $[h,\infty)$, allowing $B=-\infty$. Both values are continuous in $\alpha$ by coercivity uniform on compact slope intervals. For sufficiently negative slopes the right maximum is at $h$ and loses to the left. For sufficiently positive slopes the left maximum is at $h$ and loses to the right. At a tie choose maximizers $L<h<R$. Increasing the slope then makes $R$ beat every point on the left since their slopes in $\alpha$ are at most $h$. Decreasing it makes $L$ beat every point on the right. Hence the tie slope is unique. Strict concavity on the right gives just one $R$. On the left strict convexity on $[0,h]$ rules out all points interior to that interval unless they are the domain boundary. When $B<0$ strict concavity on $[B,0]$ gives uniqueness there. Zero cannot be an interior maximum since stationarity would imply $\alpha=0$ and the function would increase immediately to its right.

The unrestricted tie from (6) of *Sharp limsup at the coincident aspect* persists for $B\le L_0$. For $B>L_0$ an interior left maximizer would be negative and stationary, thus strictly beating every deleted point by strict concavity. That would restore the unrestricted tie, which is impossible. Hence $L=B$. Equality of values at $\alpha=H(R)$ gives (1). The derivative in $R$ of $\Phi_{H(R)}(R)-\Phi_{H(R)}(B)$ is $(R-B)H'(R)>0$ for $R>h$, proving uniqueness. Substitution gives the polynomial with $s=\sqrt{-B}$ in the negative case. In the nonnegative case cancellation of $(\sqrt R-s)^2$ gives $(\sqrt R+s)^2=\sqrt R+2s$, yielding the displayed root.

In the active range $\Phi_\alpha'(B)<0$. Equality at negative $B$ would again restore the unrestricted tie, while at nonnegative $B$ it would force increase to the right. Implicit differentiation gives
$$
 \frac{dR}{dB}=\frac{H(R)-H(B)}{(R-B)H'(R)}<0 .
$$
Continuity at $L_0$ follows from the same implicit equation there, with nonzero derivative in $R$. At $B\uparrow h$ the explicit root tends to $\sqrt h$ in the variable $\sqrt R$. This proves the gap assertions. $\square$

# Geometry along exceptional sequences

We now work at any one fixed $1\le r<\infty$. In the notation of *Sharp limsup at the coincident aspect* let
$$
 \begin{aligned}
 c&=1+r,\quad f(t)=g_0(t)-g_0(t-1)-g_0(t-r)+g_0(t-c),\quad m_f=\max f,\\
 Y&=\ln(m_f/f(c)),\quad Z_q=\ln(m_f/f(q))\quad(q\in\{1,r\}),\\
 \ell_p&=\ln(2)/(3-2p),\quad F_p(s)=W_0(ps)/(k(0)\sqrt p),\qquad F_0(s)=\sqrt{s_+},\\
 S_p(y)&=\sum_{l\ge0}e^{-l\ell_p}F_p(y+l\ell_p),\quad G_p(s)=F_p^{-1}(e^{-8\ell_p}s),\\
 B_p(y)&=G_p(S_p(y))+8\ell_p-y .
 \end{aligned}
$$
Here $W_0(v)$ is the width at height $m_f e^{-v}$ and $k(0)$ its leading square root coefficient at zero. We index by the **distinct** increasing endpoint locations $q$. Write $m_q=2$ for the square and $m_q=1$ otherwise. Put
$$
 C_q=\frac{m_q f(q)^{3/2}}{f'(q)^{5/2}},\qquad C_c=\frac{f(c)^{3/2}}{(-f'(c))^{5/2}},\qquad
 d=\sum_{Z_q=Y} C_q/C_c .
$$
Thus $d=d_*$ at the coincident aspect $r_0$ and vanishes elsewhere. Here $Z_r<Y$ always. When $r>1$, $Z_1$ passes from below to above $Y$ at $r_0$. The square has a single increasing level below $Y$.

Use the limiting optimum $y_2$ and set
$$
 \begin{aligned}
 \kappa&=-B_0''(y_2)>0,\quad J=G_0'(S_0(y_2))>0,\quad
 A=J e^{y_2} C_c/k(0),\\
 X&=A^2/\kappa^2,\qquad \varepsilon_p=p e^{-Y/p},\qquad \rho=X\varepsilon_p^2 .
 \end{aligned}
$$
Take any sequence of exceptional $p\downarrow0$. By *Switching of the maximizing phase in base two*, Section 3, and the uniform bounds in *Sharp limsup*, all maximizing offsets lie in the interior of the same short interval $I$ around $y_2$. There is a unique $j$ with $z=Y/p-j\ell_p\in I$, and $z=y_2+O_r(p)$. The compact set
$$
 E_p=\{(y-z)/\rho:y\text{ maximizes } B_p\text{ on }I\}
$$
is uniformly bounded. Since the phase is $(B_p(y)+y)/\ell_p\bmod 1$ on $I$ and the values at all maximizers agree, the normalized phase diameter is $\mathcal D(r,p)=(\ell_0/\ell_p)\operatorname{diam} E_p$.

## Parameters determined by the mesh

For every $Z_q\ne Y$ choose the nearest mesh index $n_q$ so that
$$
 \delta_q=Z_q/p-n_q\ell_p-z,\quad |\delta_q|\le\ell_p/2,\qquad
 b_{q,p}=\delta_q/\rho .
$$
Either choice at equality works. Define
$$
 J_p=G_p'(S_p(z)),\qquad
 \lambda_{q,p}=\frac{J_p C_q\,p e^{-n_q\ell_p}}{\kappa k(0)\sqrt\rho}.
 \tag{2}
$$
For every $Z_q<Y$ pass to a common subsequence on which $b_{q,p}$ has an extended real limit $b_q$. Denote the sets of these indices with finite, positive infinite and negative infinite limits by $\mathcal B,\mathcal P,\mathcal N$, respectively. Put $b=\max_{q\in\mathcal B} b_q$, taking the empty maximum to be $-\infty$. For each $q\in\mathcal P$ pass further so that
$$
 \eta_q=\lim \frac{3\lambda_{q,p}}{4\sqrt{b_{q,p}}}
 =\frac{3J C_q e^{y_2}}{4\kappa k(0)}
     \lim\frac{p e^{-Z_q/p}}{\sqrt{\delta_q}}\in[0,\infty],
 \qquad K=1+\sum_{q\in\mathcal P}\eta_q . \tag{3}
$$
Indeed $e^{-n_q\ell_p}=e^{-Z_q/p} e^{z+\delta_q}$. The factor $e^{\delta_q}$ tends to one whenever the displayed ratio stays away from zero. More generally removing that factor changes the unscaled ratio by $O_r(p e^{-Z_q/p}\sqrt{\delta_q})$.

**Theorem.** If $K=\infty$, or if $K<\infty$ and $B=K^2b\ge h$, the normalized diameter tends to zero. Otherwise its only possible **positive** limit point is
$$
 D=\frac{R-L}{K^2},\qquad
 E_p\longrightarrow\{L/K^2,R/K^2\} \quad\text{in Hausdorff distance} \tag{4}
$$
along any subsequence with diameter bounded away from zero. Here $L,R$ use the lemma with $B=K^2 b$. On that subsequence the regularized slope
$$
 a_p=\frac{B_p'(z)}{\kappa\rho}
 -\frac32\sum_{q\in\mathcal B}\lambda_{q,p}\sqrt{(b_{q,p})_+}
 \quad\longrightarrow\quad H(R)/K . \tag{5}
$$
In particular (4) gives the least and greatest scaled offsets. The theorem classifies positive limits conditional on the mesh parameters. It does not require that every formal choice of those parameters occur.

## A derivative formula uniform through crossings

On each fixed compact $x$-interval we claim the following expansion with **absolute** error tending uniformly to zero. Write $P_p(x)=B_p'(z+\rho x)/(\kappa\rho)$. Then
$$
 \begin{aligned}
 P_p(x)-P_p(0)
  &=-x+g_d'(x)+\sum_{Z_q\ne Y}\bigl(U_{q,p}(x)-U_{q,p}(0)\bigr)+o(1),\\
 U_{q,p}(x)&=\tfrac32\lambda_{q,p}\sqrt{(b_{q,p}-x)_+}.
 \end{aligned}\tag{6}
$$
In particular to control the absolute error we retain in (2) the exact $J_p$.

To prove (6), write $w=y-z$. Near each increasing breakpoint the increasing inverse endpoint equals its analytic continuation from $v>Z_q$ plus
$$
 (Z_q-v)_+^{3/2} L_q(\sqrt{(Z_q-v)_+}),\qquad L_q(0)=C_q.
$$
Indeed on the active side substitute $q+(Z_q-v)u$ in the level equation, expand in $\sqrt{Z_q-v}$ and divide the difference from $f(q)$ by $Z_q-v$. The derivative in $u$ at zero parameter is $f'(q)>0$, the initial value is $f(q)/f'(q)$ and the first coefficient is $m_q$ times that value to the power $3/2$ divided by $f'(q)$. The analytic continuation has zero coefficient at this order. This gives the analytic factor and accounts for the doubled term at the square. The decreasing inverse at $Y$ has the analogous **positive** correction in $(v-Y)_+^{3/2}$ with coefficient $C_c$ by *Sharp limsup*, (9) and its proof.

Subtract the following leading terms from $S_p(z+w)$ to form a regular part $V_p(w)$ as follows.
$$
 \frac{p e^{-j\ell_p}C_c}{k(0)}g_d(w)
 -\sum_{Z_q\ne Y}\frac{p e^{-n_q\ell_p} C_q}{k(0)}g_0(\delta_q-w).
 \tag{7}
$$
The minus signs come from subtracting the increasing endpoint in the width. At coincidence both contributions use $j$. In each selected term the remainder after the analytic continuation and leading power is of order the squared distance in $v$ times an analytic function of its square root on the active side. Its first derivative is locally absolutely continuous, with second derivative bounded almost everywhere in $v$.

For $|w|\le M\rho$ we have
$$
 V_p''(w)=S_0''(y_2)+o(1)
 \quad\text{uniformly almost everywhere}.
$$
Here are details ensuring an absolute estimate. Retain $l\le\lfloor\theta j\rfloor$ with $\theta>0$ sufficiently small that the peak expansion $F_p(s)=\sqrt s\,V(ps)$ with analytic $V$ and $V(0)=1$ applies and all selected indices are larger. For these retained terms the first two offset derivatives and values converge after summation by a polynomial times geometric majorant, since $z\to y_2>0$. In the tail the deficits stay above a positive constant. On compact deficit ranges the unselected terms are at distance at least $p\ell_p/3$ from every breakpoint for small $p$, by nearest-index selection. Their second deficit derivatives are $O_r(1+p^{-1/2})$ from the expansions. Selected indices for distinct levels differ by order $1/p$ and their regularized terms have bounded second deficit derivatives. At large deficits use the bound $O_r(e^{2v})$ through order two from *Switching*, (5). Thus after weighting and differentiating in $w$ the tail is bounded by a polynomial in $1/p$ times the tail sum of $e^{-(1-2p)l\ell_p}$, which tends to zero. The derivatives can be integrated across all contacts by absolute continuity. Without any subtraction the same argument through order one gives $S_p(z+w)\to S_0(y_2)$ and $S_p'(z+w)\to S_0'(y_2)$ uniformly.

Now take the difference of the first derivatives of $B_p$. In the product $G_p'(S_p)S_p'$ multiply the change of $S_p'$ by $J_p$, and multiply the change of $G_p'$ by $S_p'(z+w)$. The latter product is
$$
 w\left(G_0''(S_0(y_2))S_0'(y_2)^2+o(1)\right)
$$
by the preceding first derivative control and $C^2$ convergence of $G_p$ on the relevant compact positive range by analytic inversion. Thus the regular contribution before normalization is $(-\kappa+o(1))w$. For the first term of (7) the normalized coefficient of $g_d'(x)$ is
$$
 J_p e^z C_c\,\varepsilon_p/(\kappa k(0)\sqrt\rho)\ \longrightarrow\ 1.
$$
The other terms give exactly the indicated differences of $U_{q,p}$. This proves (6) without any separation hypothesis.

## Selection of the two limiting positions

For $Z_q>Y$ we have $\lambda_{q,p}=O_r(e^{(Y-Z_q)/p})\to0$. The square root modulus bounds the corresponding difference in (6) by $3\lambda_{q,p}\sqrt{|x|}/2$ even if a crossing occurs. For $Z_q<Y$ we have $\lambda_{q,p}\to\infty$. Terms from $\mathcal N$ vanish on fixed compact sets eventually. For $q\in\mathcal P$,
$$
 U_{q,p}'(x)=-\frac{3\lambda_{q,p}}{4\sqrt{b_{q,p}}}(1+o(1))
$$
uniformly on such sets. Thus (3) gives the extra quadratic curvature, with a relative error also valid in the divergent case.

Suppose the diameters stay bounded away from zero. Pass to any further subsequence on which $\min E_p\to l$ and $\max E_p\to t$, so $l<t$. Both extreme offsets are stationary. Subtract (6) at the two points. All $U_{q,p}$ are nonincreasing and the terms outside their sum remain bounded. Therefore each individual drop is bounded. This rules out any infinite $\eta_q$. It also implies $l\ge b$, since for any $b_q>l$ with $q\in\mathcal B$ the square root drops by a strictly positive limiting amount multiplied by a divergent coefficient. This argument works also when several boundaries converge to the same point.

On compact sets we now have
$$
 P_p(x)=a_p-Kx+g_d'(x)+\sum_{q\in\mathcal B} U_{q,p}(x)+o(1).
 \tag{8}
$$
At the greatest maximizer the sum vanishes eventually since $t>b$. Hence $a_p\to a=Kt-g_d'(t)$. Integrate (8) on each compact interval containing zero. Up to an additive constant independent of $x$, the normalized value $B_p(z+\rho x)/(\kappa\rho^2)$ equals
$$
 a_p x-Kx^2/2+g_d(x)
 -\sum_{q\in\mathcal B}\lambda_{q,p}(b_{q,p}-x)_+^{3/2}+o(1).
 \tag{9}
$$
This is a uniform absolute error on that interval. For any fixed $x\ge b$ use competitors $x_p=\max(\{x\}\cup\{b_{q,p}:q\in\mathcal B\})$. They tend to $x$, incur zero penalty and satisfy $z+\rho x_p\in I$ eventually. Every cluster point of maximizing positions belongs to $[l,t]$, hence is feasible. At those maximizing positions the penalty can only decrease the objective. Comparing with $x_p$ and passing to the limit shows that every cluster point maximizes $a x-Kx^2/2+g_d(x)$ on $x\ge b$. In particular $l,t$ both maximize it.

By the lemma $K^2b<h$, $l=L/K^2$, $t=R/K^2$ and $a=H(R)/K$. There are no other limiting positions. Both extremes are present, so compactness gives Hausdorff convergence. All the conclusions are independent of the further extraction. This proves (4)–(5) and both obstructions to positive diameter. $\square$

## When the largest gap is attained

There is a useful exclusion of collapse. If $K<\infty$ and $b<0$ (including $-\infty$), then (4)–(5) hold along the whole extracted sequence. To see this, suppose a further subsequence collapses to a single position $x_*$, meaning both extrema tend to $x_*$. The upper curvature estimate in *Sharp limsup* gives, almost everywhere between the original extreme offsets and for some fixed $M$,
$$
 B_p''(z+w)\le -\kappa+Mp+(A+Mp)\varepsilon_p g_0''(w),
$$
after discarding the nonpositive coincident term. Since the extremes are distinct and stationary, integration shows that the segment in the $x$ coordinate must meet
$$
 0<x\le \frac{9(A+Mp)^2}{16X(\kappa-Mp)^2}.
$$
Consequently $x_*\in[0,h]$. For $b<0$ all finite boundaries are inactive near this point. By (8) and stationarity the slopes converge to $Kx_*-g_d'(x_*)$. Comparison in (9) as before implies $x_*$ maximizes the resulting constrained objective. At zero the slope would be zero and the function would increase just to the right. At a positive interior maximum one must have $x_*>h/K^2$ by the strict convexity and the inflection argument in the lemma.

But near such $x_*$ the limiting second derivative in the normalized variable is strictly negative even as an **upper** bound for the actual normalized curvature. Indeed differentiate the decomposition (7) twice almost everywhere and apply the chain rule. The regular part contributes $-1+o(1)$ to $B_p''(z+\rho x)/\kappa$ by the proof of (6). The term at $Y$ contributes $3/(4\sqrt x)+o(1)$ uniformly near $x_*>0$. Each term in $\mathcal P$ contributes $-\eta_q+o(1)$ since $G_p'(S_p(z+\rho x))/J_p\to1$ uniformly. Terms with $Z_q>Y$ have nonpositive singular contribution and can be discarded even at close approaches. The resulting upper bound $-K+3/(4\sqrt x)+o(1)$ contradicts stationarity at both extremes by integration. This proves the exclusion.

**Corollary.** For any exceptional sequence, $\mathcal D(r,p)\to\Gamma(d)$ if and only if on every extraction with the above extended limits,
$$
 K=1,\qquad b\le -S(d)^2 . \tag{10}
$$
Necessity follows from (4) and strict decrease of the constrained gap after the unrestricted left endpoint. Sufficiency follows by the exclusion of collapse, the unrestricted formula and subsequence compactness. Equivalently, for each $Z_q<Y$ every finite accumulation point of $\delta_q/\rho$ must be at most $-S(d)^2$, and whenever $\delta_q/\rho\to+\infty$ along a subsequence one must have $p e^{-Z_q/p}/\sqrt{\delta_q}\to0$ there. This tests an actual exceptional sequence. The existence of sequences realizing the largest gap follows independently from *Sparse exclusions for every rectangle* as in *Sharp limsup*.

# Checks and scope

Run with Python 3.10 or later and assertions enabled in the proof directory.

    python3 verify_coincident_limsup.py | diff - coincident-limsup-checks.txt
    python3 verify_gap_profiles.py | diff - gap-profiles-checks.txt

The second checker tests 75 nonnegative active boundaries by choosing rational $\sqrt{1+4s}$, including the case $B=0$. It also generates 288 negative boundaries by choosing rational $s,t$ and solving the quartic for $d$. It checks the sign of the boundary derivative, right stationarity, value equality and scaling for four curvatures. For the derivative estimate it takes $b_{q,p}=m^2$ with $m$ a growing power of two and chooses $x$ making $\sqrt{m^2-x}$ rational. The exact error in replacing $U(x)-U(0)$ by $-\eta x$, with $\eta=3\lambda/(4m)$, has magnitude $\eta(\sqrt{m^2-x}-m)^2$. The 480 comparisons cover vanishing, constant and diverging curvature. These choices test identities in the model. They make no assertion about the occurrence of those parameters on an actual mesh.

The results concern the scalar problem at $\tau=p$, $\beta=0$. They describe the geometry conditional on positive diameter and give (10) for the largest gap. There is no classification here of all vanishing gaps, of the realizable mesh limits for a specified aspect, or of exact multiplicity at a finite index. In particular the two limiting positions need not each represent a unique maximizing point before passage to the limit. The full-spectrum question for the square remains open here. No aspect or arithmetic type is assigned to either actual optimizer, and no equidistribution is assumed on an admissible block orbit.

The arithmetic interpretation has a separate gauge on shifts. Retain the assumptions of *Generic law*, Section 6, including irrational $\sigma$, fixed positive $s$ and lower height $h$ in that setting, divergence at every positive cutoff and summability for the grouped peaks above $h/2$. For a prescribed first sequence, suppression means finite Hausdorff measure in the shift gauge on some open arc of fixed second shifts at the specified exact limsup height. By *Exact supremum of suppressed interval widths*, the supremal normalized width $\ln(H/h)/p$ obtainable by choosing the first sequence equals the minimum of the scalar phase width over the nonempty compact divergent phase set. Each nonempty compact subset of $\mathcal M(r,p)$ thus gives the scalar maximum. In particular either extreme singleton and the pair are possible abstract phase sets at any exceptional exponent. For the pure power gauge the continued fraction examples of *Generic law* allow each such finite prescription separately at fixed exponent, with arbitrarily rapid denominator growth.

Under the divergence test almost every sequence of independent uniform first shifts has no suppressed height by *Exact positive heights*. Infinite measure on every open arc does not imply membership of any particular second shift. By *Dual sums* the original recursion uses the pair of zero shifts. Neither the abstract examples nor the result on independent first shifts classifies that pair.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ above are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
