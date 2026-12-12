At an exceptional exponent, at least two phases maximize the scalar objective. We use the curvature from lower levels that remain active at the greatest maximizing position to rescale their offsets. On this scale, the extreme positions can coalesce only at $9/16$. Away from that threshold the gap formula has relative error $O_r(p)$ on each fixed separated range.

# Localization on the smaller scale

Use the scalar problem and notation of *Positive gap profiles* at fixed $1\le r<\infty$. Along any exceptional sequence $p\downarrow0$, put $x_-=\min E_p$, $x_+=\max E_p$. These subscripts refer to the extreme maximizing offsets in the variable $x=(y-z)/\rho$. Write $h=9/16$ and define
$$
 \mathcal A_p=\{q:Z_q<Y,\ b_{q,p}>x_+\},\qquad
 D_p=1+\sum_{q\in\mathcal A_p}\frac{3\lambda_{q,p}}{4\sqrt{b_{q,p}}}.
 \tag{1}
$$
We first show $x_+>0$, making (1) well defined. A contact at $x_+$ is excluded from $\mathcal A_p$. The normalization uses an actual maximizer, so it describes the geometry after the maximizing positions are known.

**Localization lemma.** For every such sequence, eventually $x_+>0$ and
$$
 -h-o(1)\ \le\ D_p^2 x_- < D_p^2 x_+\ \le\ 9/4+o(1).
 \tag{2}
$$
No bound on the growth of $D_p$ is required.

**Proof.** The original $x$ coordinates are uniformly bounded by *Positive gap profiles*. On a fixed compact interval containing them and zero let $P_p(x)=B_p'(z+\rho x)/(\kappa\rho)$. This function is absolutely continuous. By (7) of that paper and the chain rule there is a number $\xi=\xi_p\downarrow0$ (or a decreasing majorant tending to zero) such that almost everywhere
$$
 P_p'(x)\le -(1-\xi)+(1+\xi)g_0''(x)
 -(1-\xi)\sum_{Z_q<Y}\lambda_{q,p}g_0''(b_{q,p}-x).
 \tag{3}
$$
Here $g_0''(s)=3/(4\sqrt{s})$ for $s>0$ and zero for $s<0$. Indeed the regular curvature of the composition is $-1+o(1)$ after division by $\kappa$. The coefficient of the positive singularity tends uniformly to one. Each negative singularity in the sum has the additional exact factor $G_p'(S_p(z+\rho x))/J_p=1+o(1)$ uniformly, giving the one-sided bound even for unbounded coefficients. We dropped the nonpositive singular terms from coincidence and higher levels.

Stationarity at both extremes rules out $x_+\le0$ by integration. Now write $D=D_p$. On $0<x<x_+$ every term of $\mathcal A_p$ has curvature magnitude at least its value at zero before the factor $1-\xi$. Consequently
$$
 P_p'(x)\le -(1-\xi)D+(1+\xi)\frac{3}{4\sqrt x}.
$$
On the negative axis (3) is strictly negative. Integrate between the extremes and write $s=\sqrt{\max(0,x_-)}$, $t=\sqrt{x_+}$. This gives
$$
 (1-\xi)D(t^2-s^2)\le(1+\xi)\tfrac32(t-s).
$$
Since $t>s$, division yields the upper bound in (2).

For each $q\in\mathcal A_p$,
$$
 D^2 b_{q,p}\ge 9\lambda_{q,p}^2/16\longrightarrow\infty
 \tag{4}
$$
uniformly over the selected indices, since every fixed lower level has $\lambda_{q,p}\to\infty$. Thus on $[-1/D^2,0]$ its inverse square root curvature relative to that at zero is $1+o(1)$ uniformly. Using (3) there yields $P_p'\le-(1-o(1))D$, also valid if the selection is empty. When $x_-<0$ integrate again, using just the last part of the negative interval. Then
$$
 (1-o(1))D\min(-x_-,D^{-2})
 \le \tfrac32(1+\xi)t-(1-\xi)Dt^2
 \le \frac{9(1+\xi)^2}{16(1-\xi)D}.
$$
The coefficient $9/16<1$ first rules out $-x_-\ge D^{-2}$ and then gives the asserted lower bound. $\square$

# The objective on the adaptive scale

We recall the quantities that determine the normalization. With $g_d(u)=(u_+)^{3/2}-d((-u)_+)^{3/2}$ let
$$
 \begin{aligned}
 c&=1+r,\quad f(t)=g_0(t)-g_0(t-1)-g_0(t-r)+g_0(t-c),\quad m_f=\max f,\\
 Y&=\ln(m_f/f(c)),\quad Z_q=\ln(m_f/f(q))\quad(q\in\{1,r\}),\\
 C_c&=f(c)^{3/2}/(-f'(c))^{5/2},\qquad C_q=m_q f(q)^{3/2}/f'(q)^{5/2},\qquad
 d=\sum_{Z_q=Y}C_q/C_c .
 \end{aligned}
$$
Index by distinct $q$, with $m_q=2$ for the square and one otherwise. This retains the negative term at the coincident aspect in $g_d$ itself. The width $W_0(v)$ at height $m_f e^{-v}$ has leading coefficient $k(0)$ in $\sqrt v$. Set
$$
 \begin{aligned}
 \ell_p&=\ln(2)/(3-2p),\quad F_p(s)=W_0(ps)/(k(0)\sqrt p),\qquad F_0(s)=\sqrt{s_+},\\
 S_p(y)&=\sum_{l\ge0}e^{-l\ell_p}F_p(y+l\ell_p),\qquad G_p(s)=F_p^{-1}(e^{-8\ell_p}s),\\
 B_p(y)&=G_p(S_p(y))+8\ell_p-y .
 \end{aligned}
$$
At the limiting optimum $y_2$ let $\kappa=-B_0''(y_2)>0$, $J=G_0'(S_0(y_2))$ and put
$$
 X=\left(\frac{J e^{y_2} C_c}{\kappa k(0)}\right)^2,\qquad
 \rho=X p^2 e^{-2Y/p}.
$$
For small exceptional $p$, the unique $j$ giving $z=Y/p-j\ell_p$ in the fixed short interval $I$ around $y_2$ has $z=y_2+O_r(p)$. The set $E_p$ consists of all $(y-z)/\rho$ for maximizers of $B_p$ on $I$, which are interior. For $Z_q\ne Y$ use the nearest mesh index $n_q$, either one in a tie, so that
$$
 \begin{aligned}
 \delta_q&=Z_q/p-n_q\ell_p-z,\qquad |\delta_q|\le\ell_p/2,\qquad b_{q,p}=\delta_q/\rho,\\
 J_p&=G_p'(S_p(z)),\qquad
 \lambda_{q,p}=\frac{J_p C_q\, p e^{-n_q\ell_p}}{\kappa k(0)\sqrt\rho}
 \asymp_r e^{(Y-Z_q)/p}.
 \end{aligned}
$$

## Uniform expansion

Keep $D=D_p$ from (1). To avoid confusion with the objective $B_p(y)$, write $\beta_p$ for the adaptive lower boundary. Define
$$
 \begin{aligned}
 u&=D^2 x,\qquad u_\pm=D^2x_\pm,\qquad \gamma_q=D^2 b_{q,p},\\
 \mathcal C_p&=\{q:Z_q<Y,\ b_{q,p}\le x_+\},\quad
 \beta_p=\max_{q\in\mathcal C_p}\gamma_q,\quad \max\varnothing=-\infty,\\
 U_q(u)&=\tfrac32\lambda_{q,p}\sqrt{(\gamma_q-u)_+},\qquad
 Q_p(u)=D P_p(u/D^2),\qquad
 \alpha_p=Q_p(0)-\sum_{q\in\mathcal C_p} U_q(0).
 \end{aligned}
$$
Let $\Phi_\alpha(u)=\alpha u-u^2/2+g_d(u)$ and $H(u)=u-g_d'(u)$. Uniformly on $|u|\le M$ for every fixed $M$,
$$
 \begin{aligned}
 Q_p(u)&=\alpha_p-H(u)+\sum_{q\in\mathcal C_p}U_q(u)+O_{r,M}(p),\\
 \frac{D^3 B_p(z+\rho u/D^2)}{\kappa\rho^2}
 &=c_p+\Phi_{\alpha_p}(u)
 -\sum_{q\in\mathcal C_p}\lambda_{q,p}(\gamma_q-u)_+^{3/2}+O_{r,M}(p).
 \end{aligned}\tag{5}
$$
The constant $c_p$ gives equality at zero in the second line. These are absolute errors, even when $D$ and individual penalties grow.

**Proof.** We estimate the derivative change before multiplying by $D$. Put $w=\rho u/D^2$ and subtract from $S_p(z+w)$ the expression
$$
 \frac{p e^{-j\ell_p}C_c}{k(0)}g_d(w)
 -\sum_{Z_q\ne Y}\frac{p e^{-n_q\ell_p}C_q}{k(0)}g_0(\delta_q-w).
 \tag{6}
$$
By the proof of (7) in *Positive gap profiles*, the remainder has absolutely continuous derivative. Its second derivative equals $S_0''(y_2)+O_{r,M}(p)$ almost everywhere. To see the error order, retain $l\le\lfloor\theta j\rfloor$ with $\theta>0$ small as there. Through two offset derivatives the retained peak expansion has one exponent derivative bounded by a polynomial in $l$ times $e^{-l\ell_0}$ for intermediate exponents, as in *Sharp limsup at the coincident aspect*. This gives $O_r(p)$ after summation and $z+w=y_2+O_{r,M}(p)$. The remaining terms after (6) cost only a polynomial in $1/p$ times an exponentially decaying tail, by the nearest-index argument in *Positive gap profiles*. The same $O_{r,M}(p)$ comparison holds for the full $S_p$ and its first derivative and for $G_p$ through order two on the relevant compact positive range.

In the change of $G_p'(S_p)S_p'$ multiply the change in $S_p'$ by the exact $J_p$ and the change in $G_p'$ by $S_p'(z+w)$. The latter product equals $w(G_0''(S_0(y_2))S_0'(y_2)^2+O_{r,M}(p))$ by integration. Thus the total regular change is $(-\kappa+O_{r,M}(p))w$. Multiplying by $D/(\kappa\rho)$ and using homogeneity in (6) yields
$$
 Q_p(u)-Q_p(0)=
 -u/D+\frac{J_p e^z C_c}{\kappa k(0)\sqrt X}g_d'(u)
 +\sum_{Z_q\ne Y}(U_q(u)-U_q(0))+O_{r,M}(p/D).
$$
The coefficient of $g_d'$ equals $1+O_r(p)$. For $Z_q>Y$ the change in $U_q$ is at most $3\lambda_{q,p}\sqrt{|u|}/2$ in absolute value, exponentially small even across a contact. For $q\in\mathcal A_p$ put $a_q=3\lambda_{q,p}/(4\sqrt{\gamma_q})$. By (4),
$$
 U_q'(u)=-a_q(1+O_M(1/\gamma_q)),\qquad
 \sum_{q\in\mathcal A_p}a_q=1-1/D .
$$
The errors here sum to an exponentially small quantity by (4) and the growth of the lower-level coefficients. Integration combines these changes with $-u/D$ to give $-u$ up to that error. This proves the first line of (5). The second follows by integration since its left side has derivative $Q_p$. $\square$

# The limiting positions

For $-\infty\le B<h$ use the tied maxima $L(B)<h<R(B)$ of $\Phi_\alpha$ on $u\ge B$ from the lemma in *Positive gap profiles*. Here are explicit formulas. Take the unique $v\ge\sqrt3$ with $d=v(v^2-3)/(3v^2-1)$ and put
$$
 L_0=-\left(\frac{3v}{3v^2-1}\right)^2,\qquad R_0=-v^2 L_0 .
$$
If $B\le L_0$, the pair is $L_0,R_0$. Otherwise $L(B)=B$ and $R=R(B)$ is the unique root above $h$ of
$$
 g_d(B)-g_d(R)-g_d'(R)(B-R)=(R-B)^2/2.
$$
In particular for $0\le B<h$ one has $\sqrt R=(1-2\sqrt B+\sqrt{1+4\sqrt B})/2$. The two functions extend continuously by $L(h)=R(h)=h$. Write $G(B)=R(B)-L(B)$ and $\alpha(B)=H(R(B))$.

**Theorem.** Along any exceptional sequence with $\beta_p\to B$ in the extended reals, one has $B\le h$ and
$$
 D_p^2 E_p\ \longrightarrow\ \{L(B),R(B)\},
 \qquad \alpha_p\longrightarrow\alpha(B). \tag{7}
$$
The set convergence is in Hausdorff distance and both extremes converge to the corresponding displayed positions. The limit is a singleton exactly for $B=h$.

**Proof.** By (2), $\beta_p\le u_+$ is bounded above. At $u_+$ every $U_q$ for $q\in\mathcal C_p$ vanishes, also in case of equality. Thus stationarity and (5) give
$$
 \alpha_p=H(u_+)+O_r(p).
 \tag{8}
$$
In particular the slope is bounded. At any maximizing position $u\in D^2 E_p$ stationarity in (5) now bounds the sum of the nonnegative $U_q(u)$ by a fixed constant. For some $\nu>0$ depending only on $r$ we have
$$
 (\beta_p-u)_+=O_r(e^{-\nu/p}),\qquad
 \sum_{q\in\mathcal C_p}\lambda_{q,p}(\gamma_q-u)_+^{3/2}=O_r(e^{-\nu/p}).
 \tag{9}
$$
Indeed every $(\gamma_q-u)_+$ is $O_r(\lambda_{q,p}^{-2})$, and there are at most two terms. The first left side is taken as zero for the empty set.

Pass further so $u_-\to l$ and $u_+\to t$. Every cluster point of maximizing positions lies in $[l,t]$ and is at least $B$. For any fixed real $u\ge B$ the positions $\max(u,\beta_p)$ converge to $u$ and have zero penalty in (5). Their original offsets are interior to $I$ eventually. Comparing with these competitors in (5) and using (8)–(9) proves that every cluster point maximizes $\Phi_{H(t)}$ on $[B,\infty)$, understood as the full line if $B=-\infty$. In particular $l,t$ are both global maxima there.

If $l<t$, the half-line lemma gives $B<h$, $l=L(B)$, $t=R(B)$ and excludes other cluster points. If $l=t$, then $0\le t\le h$. Indeed the proof of (2) gives
$$
 \sqrt{u_+}+\sqrt{\max(0,u_-)}
 \le \tfrac32(1+\xi)/(1-\xi).
$$
The limit objective has zero derivative at $t$ by (8), even if $t=B$. For $t=0$ this forces slope zero and gives strictly larger values just to its right. For $0<t<h$ strict convexity gives the same contradiction. At $t=h$ the derivative $H(h)-H(u)$ is strictly negative just to the left, so $h$ can maximize only for $B=h$. This proves (7), since the limits were forced on every further extraction and both extrema belong to the sets. $\square$

## A formula at each exceptional exponent

Set $\widehat\beta_p=\min(\beta_p,h)$ and let $d_{\rm H}$ denote Hausdorff distance. Compactness and continuity in (7) give, without selecting a subsequence,
$$
 \begin{aligned}
 (\beta_p-h)_+&=o(1),\\
 d_{\rm H}\bigl(D_p^2 E_p,\{L(\widehat\beta_p),R(\widehat\beta_p)\}\bigr)
 +|\alpha_p-\alpha(\widehat\beta_p)|&=o(1),\\
 D_p^2\mathcal D(r,p)&=G(\widehat\beta_p)+o(1).
 \end{aligned}\tag{10}
$$
For the last line use $\mathcal D(r,p)=(\ell_0/\ell_p)\operatorname{diam}E_p$ from equality of maximizing values on the short phase interval, where $\ell_0/\ell_p=1-2p/3$. The actual circular phase diameter is $\rho\mathcal D(r,p)/\ell_0$.

In particular the adaptive diameter tends to zero exactly when $\beta_p\to h$. On the original normalized scale, pass to a common extraction with $D_p\to D_\infty\in[1,\infty]$ and $\beta_p\to B$. Collapse occurs exactly when $D_\infty=\infty$ or $B=h$, possibly both. A sequence can alternate between these mechanisms. Equivalently $\mathcal D(r,p)\to0$ precisely when every subsequence on which $D_p$ stays bounded has $\beta_p\to h$. These are implications for actual exceptional sequences, without an existence assertion for any specified combination of parameters.

## Error bound away from the inflection

For any fixed $\epsilon>0$, when $\beta_p\le h-\epsilon$ the second and third lines of (10) have errors $O_{r,\epsilon}(p)$. This includes every subsequence with adaptive diameter bounded away from zero, after choosing a suitable $\epsilon$. In particular
$$
 \mathcal D(r,p)=\frac{G(\beta_p)}{D_p^2}\left(1+O_{r,\epsilon}(p)\right).
 \tag{11}
$$
No lower bound on the original normalized diameter is required.

**Proof.** Write $B=\beta_p$, $L=L(B)$, $R=R(B)$ and $\alpha_*=\alpha(B)$. On this parameter range the gap and the distances of the two model positions from $h$ are bounded below by positive constants. By (10) the actual maximizing set has positions close to each, with no others outside these two neighborhoods. For any actual maximizer $u$,
$$
 \Phi_{\alpha_*}(u)\le\Phi_{\alpha_*}(L)+O_r(e^{-\nu/p}).
$$
Indeed projection to $\max(u,B)$ changes $u$ by at most (9) and the model has uniformly bounded derivative on the required compact set. The two model positions have zero penalty in (5). If $\alpha_p\ge\alpha_*$, comparison of $u_-$ with $R$ in (5) therefore gives
$$
 (\alpha_p-\alpha_*)(R-u_-)\le O_r(p).
$$
If $\alpha_p<\alpha_*$ compare $u_+$ with $L$ to obtain $(\alpha_*-\alpha_p)(u_+-L)\le O_r(p)$. This proves the claimed slope estimate. Near $R$ every penalty vanishes since $B\le L$, and $H'$ is bounded below by a positive constant there. Stationarity in (5) now gives $u=R+O_{r,\epsilon}(p)$ for every maximizing position in that neighborhood.

For the left positions first consider $B\le L_0$ or $B$ just above $L_0$, say $B\le L_0/2$. Then all such $u$ are negative eventually and $H'\ge1$ there. Write $\alpha_0=H(L_0)$. When $B\le L_0$, (5) gives $H(u)\ge\alpha_0-O_{r,\epsilon}(p)$, bounding $u$ from below by $L_0-O_{r,\epsilon}(p)$. If $u>L_0$ all penalties vanish and the reverse bound follows. When $L_0<B\le L_0/2$, (9) bounds $u$ below by $B-O_r(e^{-\nu/p})$. If $u>B$, stationarity implies $H(u)=\alpha_*+O_{r,\epsilon}(p)\le\alpha_0+O_{r,\epsilon}(p)$ since $R(B)$ decreases and $H$ increases on the right branch. Thus $u\le L_0+O_{r,\epsilon}(p)$ in this case, which suffices.

On the remaining compact range $L_0/2\le B\le h-\epsilon$, if nonempty, $\alpha_*-H(B)$ is strictly negative by the active boundary derivative in *Positive gap profiles* and bounded away from zero. No left maximizing position can be at or above $B$ for small $p$, since (10) places it close to $B$ and the sum of penalties in the derivative vanishes there. Now (9) gives the required estimate below $B$. This proves both position bounds and hence (11). $\square$

# Exact checks and scope

Run with Python 3.10 or later and assertions enabled in the proof directory.

    python3 verify_gap_profiles.py | diff - gap-profiles-checks.txt
    python3 verify_adaptive_gaps.py | diff - adaptive-gaps-checks.txt

The new checker constructs 192 model examples with a finite penalty approaching the inflection regime. Take $0<s<3/4<t$, $l=s^2$, $t'=t^2$, $\alpha=t'-3t/2$, $d=0$. The code takes $t$ slightly below the square root of the model right position for boundary $l$. It verifies positivity of $F=H(l)-\alpha$ and $V=\Phi_\alpha(l)-\Phi_\alpha(t')$. Define
$$
 e=3V/(2F),\qquad B=l+e,\qquad \lambda^2=4F^2/(9e).
$$
Thus $\Psi(u)=\Phi_\alpha(u)-\lambda(B-u)_+^{3/2}$ with $\lambda>0$ has equal stationary values at $l,t'$. The checker verifies $l<B<h<t'$, $\Psi'(0)>0$, $\Psi''(l)<0$ and $\Psi'(B)<0$, the last using the tangent upper bound for $\sqrt B$ at $l$. These suffice for a global tie. On the negative axis $\Psi'$ is decreasing toward its positive value at zero. On $(0,B)$ the second derivative decreases strictly, forcing $\Psi'$ to be positive before $l$ and negative after it. On $[B,h]$ convexity leaves only endpoints as candidates. On $[h,\infty)$ the unique maximum is at $t'$, beating $h$, and $l$ beats $B$.

For 2,880 further comparisons the checker uses $\gamma=m^2$, $\sqrt{\gamma-u}=m+i/(4m)$ and $a=3\lambda/(4m)$ with $i=\pm1,\pm4$. It checks the derivative change against $-au$ and the value change after subtracting its affine part against $-au^2/2$, with respective errors at most $a/\gamma$ and $2a/\gamma$ on this grid. The synthetic scales include $D=2^{800}$. These checks use rational arithmetic, including squared identities with sign tests. The proof of (5) treats general offsets.

## Scope

The theorem is scalar at $\tau=p$, $\beta=0$. The branch selection in (1) uses the greatest maximizing position. The result describes the conditional geometry and gives no independent method to locate an exceptional exponent or predict which contacts are active. The synthetic checks do not show that any prescribed parameters occur for a fixed aspect. We give no finer rate at the inflection, no exact count of maximizing positions at finite indices and no decision about full spectrum for the square. No aspect or arithmetic type is assigned to either actual optimizer. No equidistribution is assumed for an admissible block orbit.

The arithmetic interpretation has a separate gauge on shifts. Retain the assumptions of *Generic law*, Section 6, including irrational $\sigma$, fixed positive $s$ and lower height $h$ in that setting, divergence at every positive cutoff and summability for the grouped peaks above $h/2$. For a prescribed first sequence, suppression means finite Hausdorff measure in the shift gauge on some open arc of fixed second shifts at the specified exact limsup height. By *Exact supremum of suppressed interval widths*, the supremal normalized width $\ln(H/h)/p$ obtainable by choosing the first sequence equals the minimum of the scalar phase width over the nonempty compact divergent phase set. Write $\mathcal M(r,p)$ for the set of maximizing phases. Each nonempty compact subset of $\mathcal M(r,p)$ thus gives the scalar maximum. In particular either extreme singleton and the pair are possible abstract phase sets at any exceptional exponent. For the pure power gauge the continued fraction examples of *Generic law* allow each such finite prescription separately at fixed exponent, with arbitrarily rapid denominator growth.

Under the divergence test almost every sequence of independent uniform first shifts has no suppressed height by *Exact positive heights*. Infinite measure on every open arc does not imply membership of any particular second shift. By *Dual sums* the original recursion uses the pair of zero shifts. Neither the abstract examples nor the result on independent first shifts classifies that pair.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ above are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
