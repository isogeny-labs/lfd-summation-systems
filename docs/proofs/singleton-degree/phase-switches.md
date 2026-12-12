# The far edge of the central rectangle

Use *Maximum width over all phases* in base two with fixed nondegenerate central rectangle. In the reversed coordinate of *Worst-case gauge law* divide out the positive prefactor and put
$$
 f(x)=x_+^{3/2}-(x-a)_+^{3/2}-(x-b')_+^{3/2}+(x-c)_+^{3/2},
 \qquad 0<a\le b',\quad c=a+b'.
$$
Write $m=\max f$. The maximum lies strictly between $b'$ and $c$, with $f$ strictly increasing and then strictly decreasing on its positive support. For $v>0$ the two solutions of $f(x)=m\exp(-v)$ are $x_-(v)<x_+(v)$, and the central width $W_0(v)$ is their difference $x_+(v)-x_-(v)$. This is unchanged by the coordinate reversal or by cancellation of the prefactor. Define
$$
 Y=\ln(m/f(c)),\qquad
 s_c=-f'(c)>0,\qquad A_c=f(c)/s_c .
$$
The number $Y$ is finite and positive since $f(c)>0$ lies strictly below the peak.

**Lemma.** At the far breakpoint, as $u\downarrow0$,
$$
 W_0(Y+u)=W_0(Y)+W_0'(Y)u+
             \frac{A_c^{3/2}}{s_c}\,u^{3/2}+O(u^2).
 \tag{1}
$$
At every other fixed $v>0$ the right-hand expansion after the linear term has remainder $O_v(u^2)$. Both statements include rectangles with equal sides and coincidences of the two inverse branches' breakpoint levels.

**Proof.** The positive-support slopes away from the peak are nonzero on both branches. The implicit inverses are continuously differentiable there. At the right endpoint $x_+(Y)=c$, for $w>0$ small,
$$
 f(c+w)=f(c)-s_c w+w^{3/2}+O(w^2).
$$
Putting $w=x_+(Y+u)-c>0$ gives $w=A_c u+o(u)$ by the inverse derivative. Substitution first gives $w=A_c u+O(u^{3/2})$ and then $w=A_c u+(A_c^{3/2}/s_c)u^{3/2}+O(u^2)$. At any other fixed positive level parameter the right endpoint is on an analytic portion of the decreasing branch.

The left endpoint moves to smaller $x$ when $v$ increases. Even if it starts exactly at $a$ or $b'$, every fractional power turning on at that point vanishes on the side traversed. The remaining formula extends analytically through the endpoint with positive derivative, giving a right-hand expansion of $x_-(v+u)$ with quadratic remainder after the linear term. Thus there is no competing fractional power from this branch on the right, proving (1). $\square$

# A switch at every sufficiently large index

Put $\ell_p=\ln(2)/(3-2p)$, $\ell_0=\ln(2)/3$, and
$$
 F_p(x)=\frac{W_0(px)}{k(0)\sqrt p},\qquad
 S_p(y)=\sum_{n\ge0}\exp(-n\ell_p)F_p(y+n\ell_p),
$$
where $k(0)$ is the leading square root coefficient of $W_0$ at zero. We take $F_p$ zero for nonpositive arguments. By *Maximum width over all phases*, the global maximizing spacing for sufficiently small $p>0$ is $\ell_p$. All maximizing offsets lie in the interior of a fixed closed interval $I=[l,r]\subset(0,\ell_0)$ around the unique limiting offset
$$
 0.03272418363763<y_2<0.03272418363764 .
$$
Shrink $I$ so that $r-l<\ell_0/4$ and on $I$ the only active branch is $-8$ for all small $p$. Thus the objective on this interval is
$$
 B_p(y)=G_p(S_p(y))+8\ell_p-y,\qquad
 G_p(s)=F_p^{-1}(\exp(-8\ell_p)s).
 \tag{2}
$$
The phase is $(B_p(y)+y)/\ell_p$ modulo one. In particular two distinct maximizing offsets in $I$ yield distinct maximizing phases. These are global statements about the scalar roots $D_p$ in the preceding paper.

**Switch theorem.** For every fixed nondegenerate central rectangle, for every sufficiently large integer $j$ there exists $p_j>0$ with two global maximizing offsets $y_j^-,y_j^+$ satisfying
$$
 y_j^-<Y/p_j-j\ell_{p_j}<y_j^+ .
 \tag{3}
$$
The $p_j$ can be chosen in disjoint intervals tending to zero. In particular there is no positive threshold below which the base-two maximizing phase is always unique.

## A forbidden maximizing offset

For fixed small $p>0$ put $z_j(p)=Y/p-j\ell_p$. If $z_j(p)\in I$, then the right-hand expansion of $S_p$ there has the strictly positive coefficient
$$
 \exp(-j\ell_p)\,\frac{p A_c^{3/2}}{s_c k(0)}
 \tag{4}
$$
on the $3/2$ power of the offset increment. This follows for the $j$th term by (1). The other arguments are distinct, so any finite number of other terms have only a quadratic remainder on the right after the linear term. The assertion includes any simultaneous contact with $a$ or $b'$.

To justify the infinite sum, for $v$ large one has
$$
 |W_0(v)|+|W_0'(v)|+|W_0''(v)|\ll\exp(2v).
 \tag{5}
$$
Indeed the large solution $x_+(v)$ is comparable to $\exp(2v)$ by the rectangle kernel bounds. For large $x$ the function $f$ is a positive multiple of the integral of $(x-s-t)^{-1/2}$ on $[0,a]\times[0,b']$. Thus $-f'(x)\asymp x^{-3/2}$ and $f''(x)=O(x^{-5/2})$. Differentiating $f(x_+(v))=m\exp(-v)$ twice gives $x_+'(v),x_+''(v)=O(\exp(2v))$. The small solution is $(m\exp(-v))^{2/3}$ eventually. This proves (5). For fixed $p$ the far tail and its first two derivatives are therefore bounded termwise on $I$ by a constant depending on $p$ times $\exp(-(1-2p)n\ell_p)$. The remaining terms are continuously differentiable by the inverse formulas.

On a compact neighborhood of the sum values in (2), $G_p$ is smooth with positive derivative for small $p$. In fact the sums tend uniformly to the positive continuous limiting sum, and $F_p$ tends with two derivatives on compact positive arguments to $\sqrt x$ by the analytic peak expansion of *Minimum width over all phases*. Hence $G_p$ tends there with two derivatives to $s\mapsto\exp(-16\ell_0)s^2$. In particular the $3/2$ coefficient in (2) is (4) times a strictly positive factor. At an interior maximum the first derivative would vanish and this term would force larger values immediately on the right. Thus $z_j(p)$ is never a global maximizing offset. This uses a one-sided expansion at each fixed exponent. No uniform radius of dominance of (4) is required.

## Compactness in the exponent

For large $j$, $z_j(p)$ is strictly decreasing from $+\infty$ to below $l$ on the small positive exponent range. Let $J_j$ be the closed interval on which $l\le z_j(p)\le r$. Its endpoints satisfy $p\sim Y/(j\ell_0)$. The intervals are disjoint since adjacent offsets at the same $p$ differ by $\ell_p>r-l$.

On $J_j\times I$ the graph of the global maximizers over $I$ is compact by joint continuity and compactness of $I$. Its intersection with $y\le z_j(p)$ and its intersection with $y\ge z_j(p)$ have closed projections to $J_j$. The projections cover $J_j$ and each is nonempty, since at the left end all maximizers lie strictly to the left of the threshold and at the right end they all lie strictly to its right. Connectedness forces an intersection. At such a $p_j$ the forbidden-offset argument rules out equality, giving (3). This argument does not assume any continuous choice of maximizing offsets. $\square$

# Exponentially small separation

The small positive term in (4) also controls the distance between any two maximizers. Set
$$
 \varepsilon_p=p\exp(-Y/p).
$$

**Localization theorem.** For all sufficiently small $p$, if there is more than one maximizing offset, there is a unique index $j$ with $z_j(p)\in I$, and every maximizing offset is within $O(\varepsilon_p^2)$ of $z_j(p)$. The circular distance between any two maximizing phases is therefore
$$
 O\big(p^2\exp(-2Y/p)\big).
 \tag{6}
$$
The constants here may depend on the fixed rectangle. The theorem does not presuppose that the maximizers lie on opposite sides.

## An upper bound on curvature

At every positive $v$ away from the finitely many breakpoint levels, an inverse branch $x=x_\pm(v)$ satisfies
$$
 x''(v)=\frac{f(x)}{f'(x)}-\frac{f''(x) f(x)^2}{f'(x)^3}.
 \tag{7}
$$
For each fixed $\delta>0$ and $v\ge\delta$ away from these levels,
$$
 W_0''(v)\le C_\delta\left(\exp(2v)+
                 \frac{\mathbf 1_{\{v>Y\}}}{\sqrt{|v-Y|}}\right).
 \tag{8}
$$
To prove this, (5) handles large $v$, so consider a compact positive range. At $a$ and $b'$ the only unbounded contributions to $f''$ are negative and on the increasing branch. Consequently $-x_-''$ is bounded above there. At $c$ the unbounded part of $f''$ is positive and equals $(3/4)(x-c)^{-1/2}$ on the right. The decreasing branch has $f'$ bounded away from zero near $c$, and $x_+(v)-c\asymp v-Y$ on this side. This gives (8), including coincidences. All the singularities in (7) have locally integrable absolute value since the slopes at the breakpoints are nonzero. First derivatives are continuous across them and locally absolutely continuous, as follows by integrating separately up to each endpoint.

Choose a small fixed $\delta>0$ with $2\delta<Y$ such that $W_0(v)/(k(0)\sqrt v)$ extends analytically to a neighborhood of $[0,2\delta]$. In $S_p$ take a partial sum $P_p$ over $n$ satisfying $p(r+n\ell_p)\le\delta$, using the fixed right end $r$ of $I$. Write $T_p=S_p-P_p$. Uniformly on $I$, $P_p$ tends in $C^2$ to
$$
 S_0(y)=\sum_{n\ge0}\exp(-n\ell_0)\sqrt{y+n\ell_0}.
$$
Indeed the terms present have the form $\exp(-n\ell_p)\sqrt{x}$ times a fixed analytic factor at $px$ with $x=y+n\ell_p\ge l>0$. Their first two derivatives admit a polynomial times a summable geometric majorant, and each fixed index is eventually present. The tail $T_p$ tends to zero in $C^1$ by the estimates of *Maximum width*.

All terms of $T_p$ have $p(y+n\ell_p)\ge\delta/2$ once $p$ is small. Apply (8) to their second derivatives, each with factor $p^{3/2}\exp(-n\ell_p)/k(0)$. The exponential part sums to $o(1)$ uniformly. Each remaining positive contribution is bounded by
$$
 C p\exp(-n\ell_p)(y-z_n(p))^{-1/2}\quad\text{when }y>z_n(p).
$$
Fix $\rho>0$ with $r-l+\rho<\ell_0$. Contributions with $z_n(p)<l-\rho$ sum to $O(p)$ using the geometric bound. There is at most one threshold $z=z_j(p)$ in $[l-\rho,r]$, and for this term $p\exp(-j\ell_p)=\varepsilon_p\exp(z)$. Thresholds above $r$ do not contribute.

Combining these facts with (2), for some $\kappa,C>0$ independent of small $p$,
$$
 B_p''(y)\le-\kappa+C\varepsilon_p
               \frac{\mathbf 1_{\{y>z\}}}{\sqrt{|y-z|}}
 \quad\text{almost everywhere on } I ,
 \tag{9}
$$
omitting the second term if there is no such threshold. Indeed
$$
 G_p''(S_p)(S_p')^2+G_p'(S_p)P_p''
 \ \longrightarrow\ \exp(-16\ell_0)(S_0^2)''
$$
uniformly, and this limiting function is strictly negative throughout $I$ by the off-diagonal calculation of *Minimum width*. The omitted derivative term is $G_p'(S_p)T_p''$, with the multiplier positive and uniformly bounded. The first derivative of $B_p$ is absolutely continuous on $I$ at each fixed small $p$ by (7) and the smooth summable far tail. Thus (9) can be integrated without adding a jump term.

## Applying the estimate

Take the least and greatest maximizing offsets $u<v$ and write $d=v-u$. Both derivatives vanish. Hence (9) requires a threshold $z<v$ and gives
$$
 0\le-\kappa d+2C\varepsilon_p\sqrt d,
 \qquad d\le (2C/\kappa)^2\varepsilon_p^2 .
$$
If $z<u$, the sharper bound on the integral by $d/\sqrt{u-z}$ gives $u-z\le(C/\kappa)^2\varepsilon_p^2$. If $u\le z<v$, the diameter already suffices. Thus every maximizing offset is within $O(\varepsilon_p^2)$ of $z$. As all maximizing offsets tend to $y_2$ in the interior of $I$, this forces $z\in I$ for sufficiently small $p$. The phase formula after (2) converts the offset separation to phase separation by division by $\ell_p$, since the maximizing values agree. This proves the theorem. $\square$

# Locating the exceptional exponents

Call $p$ exceptional if there are at least two global maximizing phases. Every sufficiently small exceptional exponent lies in some $J_j$ and every sufficiently large $j$ has at least one such exponent. Let
$$
 t=Y/\ell_0,\qquad u_0=y_2/\ell_0,\qquad
 u_1=y_1/\ell_0,\qquad \lambda=2/3 ,
$$
where $y_1=-g_{-8}'(y_2)/f_{-8,yy}(\ell_0,y_2)$ in the notation of *Maximum width*. All exceptional $p$ in $J_j$ have
$$
 p=\frac{t}{j+u_0+\lambda t}
     +\frac{(\lambda u_0-u_1)t^2}{(j+u_0+\lambda t)^3}
     +O(j^{-4}).
 \tag{10}
$$
Indeed (6) and the offset expansion in *Maximum width* yield $Y/p-j\ell_p=y_2+p y_1+O(p^2)$. Multiplying by $(1-\lambda p)/\ell_0$ gives
$$
 j=t/p-u_0-\lambda t+(\lambda u_0-u_1)p+O(p^2).
$$
Since $p\sim t/j$, inversion gives (10).

## A common exponentially short window

There exist $\gamma,C>0$ such that for every sufficiently large $j$ the exceptional exponents in $J_j$ lie within $C j^{-2}\exp(-\gamma j)$ of a single center determined by a finite sum, defined as follows. Use the analytic cutoff $\delta$ from Section 3. Fix $0<\theta<\delta/(2Y)$ and replace $S_p$ by the sum through $n=\lfloor\theta j\rfloor$ in (2), for the entire parameter interval $J_j$. Denote this objective by $\widehat B_{p,j}$. All retained arguments $p(y+n\ell_p)$ are below $\delta$ for large $j$, uniformly for $y\in I$ and $p\in J_j$. The truncated objectives converge uniformly in $C^2(I)$ to the limiting active branch by the argument for $P_p$. Their unique stationary points $\widehat y_j(p)$ are interior for large $j$ by the strict derivative signs at $l$ and $r$ and the strictly negative limiting curvature.

Moreover $|\widehat y_j'(p)|=O(1)$ uniformly on $J_j$. In fact the retained terms and their mixed $p,y$ derivatives are bounded by a common geometric factor times a polynomial in $n$, by the analytic width factor and bounded $\ell_p'$. The fixed index cutoff within $J_j$ avoids any change of terms. The inverse in (2) also has bounded mixed derivatives on the compact sum range by its analytic inverse near $p=0$. Implicit differentiation of the stationarity equation proves the derivative estimate. Meanwhile $B_p-\widehat B_{p,j}=O(\exp(-\gamma j))$ in $C^1(I)$ for some $\gamma>0$ by the uniform geometric tails, decreasing $\gamma$ if needed. Strict negative curvature of the truncated branch puts each true maximizer within $O(\exp(-\gamma j))$ of $\widehat y_j(p)$.

The center is the unique solution in $J_j$ of
$$
 z_j(p)=\widehat y_j(p).
$$
Indeed the difference has opposite signs at the endpoints and derivative $-Y/p^2-j\ell_p'-\widehat y_j'(p)$ bounded above by a negative constant times $j^2$. At each exceptional exponent the difference is $O(\exp(-\gamma j))$ by the localization theorem, reducing $\gamma$ further if necessary. This proves the asserted window by the mean value theorem. In particular the exceptional set has outer Lebesgue density zero at the origin by summing these lengths for $j$ at least a constant times the reciprocal of the tested radius.

# Scope and checks

These results concern the scalar maximum, at spacing $\ell_p$ with $\tau=p$ and $\beta=0$. The smallness thresholds depend on the fixed nondegenerate rectangle and are existential. Base four has a unique maximizing phase for sufficiently small positive $p$ by *Maximum width over all phases*. In base two, (3) proves at least two maximizing phases for some exponent per large index. It does not give the exact number of maximizing phases or exceptional exponents in each interval. The upper bound (6) alone supplies no matching lower bound on phase separation.

For the translated model assume irrational $\sigma$, fixed $s>0$, $h>0$, the gauges $g(r)=r^p L(1/r)$ of *Exact supremum of suppressed interval widths* and both of its arithmetic tests. For convergents $m'/Q$, set $l_Q=Q^{-1/p}$, $U=l_Q/|\sigma-m'/Q|$ and let $P_Q$ be the peak of the grouped maximum. The tests are
$$
 \sum_{Q:\,U^{-p}\le a_0} L(1/l_Q)=\infty\quad(a_0>0),\qquad
 \sum_{Q:P_Q>h/2} Qg(l_Q\min(1,U^{-(1-2p)}))<\infty .
$$
A positive height is suppressed for a fixed first sequence $\eta$ if the exact level set in fixed second shifts $\xi$ for the limsup of
$$
 R^{-\beta}\left(R^3\Pr(X_{\eta_N,\xi}\le L_b+s/R)-c_b s^3\right),
 \qquad R=(\lambda_0 b^N)^{1/(3-2\tau)}
$$
has finite Hausdorff $g$-measure on some nonempty open arc. The probability uses logarithmic sampling of the outer scale in the block. The greatest normalized width $\ln(H/h)/p$ for which some one first sequence suppresses the entire interval $(h,H)$ is the minimum of $D_p(\ell_p,t)$ over the compact divergent phase set. Thus at a switch even a phase set consisting of the two different maximizing phases gives the scalar maximum. This describes a choice of phase data, distinct from counting first sequences or second shifts.

For $L=1$ one can prescribe those two classes as an abstract limit set by the continued fraction construction of *Stability rates*. In the phase coordinate $c_0-\ln Q/(p\ell_p)$ modulo one, alternate targets $t$ and round the next partial quotient to put $Q'$ within $Q/2$ of $\exp(p\ell_p(k+c_0-t))$ for an integer $k$ large enough that this target exceeds $2Q^{Q+1}$. The phase errors tend to zero, and the growth implies both tests. This illustration is conditional at each fixed exponent and rotation. It does not establish the arithmetic type of either actual optimizer or independent control over slope and geometry.

Independent uniform first shifts almost surely have no suppressed heights under the divergence test by *Exact positive heights*. Infinite local gauge measure does not specify membership for an individual shift. The original recursion uses both shifts zero and shares the corresponding normalized limsup by *Dual sums*. No equidistribution on the prescribed orbit is assumed.

## Reproducibility

With Python 3.10 or later and assertions enabled, run

    python3 verify_phase_maximum.py | diff - phase-maximum-checks.txt
    python3 verify_phase_switches.py | diff - phase-switches-checks.txt

For each rectangle with sides $1,i$ for $1\le i\le64$ and $u=10^{-16},10^{-20},10^{-24}$, the second checker brackets the decreasing inverse $x_+(Y+u)-c$ by evaluating $f$ at displacements using lower and upper enclosures of $A_c u$ plus respectively $0.999$ and $1.001$ times the corresponding enclosures of the fractional term in (1). It uses integer square roots and $1-u\le\exp(-u)\le1-u+u^2/2$. It also tests the two integral bounds from (9) on 3,632 intervals and the algebra of the inversion in (10) on 720 rational parameter choices. The infinite switching result and localization follow from the proofs, independently of resolving exponentially close phases numerically.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ and the approximation parameter $U$ are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
