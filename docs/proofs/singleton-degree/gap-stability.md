# Both inverse edges at large scale

Use *Rigidity outside a maximal suppressed interval* with $b=2,4$, $s>0$, $0<p=\tau-\beta\le1/54$, $0\le\beta<\tau$, irrational $\sigma$, a fixed lower height $h>0$ and $\alpha=1-2p$. Fix $0<u<h$. In a compact neighborhood of nondegenerate sections around $z=0$, let $a_T(z,w),b_T(z,w)$ be the left and right endpoints of the superlevel at $w$ of $T^p J(z,T y)$ on the line.

**Lemma.** For sufficiently large $T$ the two inverse branches on $u\le w\le h$ are differentiable, and uniformly in the indicated sections,
$$
 \begin{aligned}
 b_T(z,h)-a_T(z,h)&\ge c T^{-\alpha},\\
 |\partial_w a_T(z,w)|&\le C T^{-\alpha},\\
 |\partial_w b_T(z,w)|&\le C T^{-1-2p/3}.
 \end{aligned}
 \tag{1}
$$

**Proof.** The length bound follows from the two endpoint expansions in *Worst-case gauge law*, since the area is bounded below. At the left endpoint put $t=T a_T(z,w)$. Those expansions give $-t\asymp T^{2p}$ uniformly. The rectangle integral has kernel $(y'-\sigma x-t)^{-1/2}$ times a positive constant on this whole section for large $T$. Differentiating in $t$ gives one half the same prefactor times the integral of $(y'-\sigma x-t)^{-3/2}$. As $y'-\sigma x$ stays bounded, $J_t(z,t)\asymp T^{-3p}$. The inverse derivative has magnitude $T^{-1-p}/|J_t(z,t)|$, as claimed.

At the other end put $t_+=w_+-\sigma v_-$ in the rectangle notation of *Worst-case gauge law*. On a fixed interval $0<t_+-t<r_0$ the positive-part formula reduces exactly to $J(z,t)=C_0(t_+-t)^{3/2}$, since both rescaled side lengths stay bounded below. Thus for large $T$,
$$
 b_T(z,w)=T^{-1}\left(t_+-(w/C_0)^{2/3}T^{-2p/3}\right),
$$
and differentiation gives the last bound since $u>0$. $\square$

## A pointwise consequence

Let $I$ be an individual strict $h$-interval and $G$ a truncated maximum including its profile. Suppose this profile, clipped below at $u/2$, has Lipschitz constant $K_0$ independent of the truncation scale. Take a point $y$ outside $\overline I$ with $u\le G(y)<h$. For $r=\operatorname{dist}(y,I)$ one has $h-G(y)\le K_0r$ from the nearest endpoint. If a translated profile of scale $T$ covered by (1) exceeds $G(y)$, its own strict $h$-interval $J_T$ satisfies
$$
 d=\operatorname{dist}(y,J_T)\le C T^{-\alpha}(h-G(y))
     \le C K_0 T^{-\alpha}r .
 \tag{2}
$$
Indeed (1) bounds the displacement of either endpoint between the two levels. This also holds in a period circle by lifting the profile around its center. Take the scale cutoff so large that $d\le r/2$. For $d>0$, at least $\min(d,c T^{-\alpha})$ of $J_T$ immediately beyond the nearest endpoint lies outside $I$, up to endpoints. This is at least a fixed positive multiple of $d$ by (2) and $h-G(y)\le h$. Hence $y$ is covered by enlarging the corresponding component of the exterior union of strict $h$-intervals by a fixed multiple of its length. For $d=0$ the closure of that union suffices. This argument will allow the height range to reach $h$ without discarding a fixed neighborhood of the spatial endpoints.

# The full lower range

We recall the framework of *Rigidity outside a maximal suppressed interval*, abbreviated *Rigidity*. For prescribed first shifts $\eta=(\eta_N)$ let $\mathcal S_\eta$ consist of those positive heights $w$ for which the set of fixed second shifts $\xi$ with
$$
 \limsup_N R^{-\beta}\big(R^3\Pr(X_{\eta_N,\xi}\le L_b+s/R)-c_b s^3\big)=w,
 \qquad R=(\lambda_0 b^N)^{1/(3-2\tau)}
$$
has finite Hausdorff $g$-measure in some nonempty open arc. The probability uses logarithmic sampling of the outer scale in the translated model. Take $g(r)=r^p L(1/r)$ as in *Simultaneous height spectrum*, with $L$ positive, slowly varying and eventually nonincreasing, and $g(r)/r$ eventually monotone.

For convergents $m/Q$ set $l_Q=Q^{-1/p}$, $U=l_Q/|\sigma-m/Q|$ and $w_Q=L(1/l_Q)$. Put $m_0=\max J(0,\cdot)$, $T_h=(h/m_0)^{1/p}$ and $\ell=(\ln b)/(3-2\tau)$. The mesh phase is $t_Q=\ln(Rl_Q/T_h)/\ell$ modulo one. Say $t$ is divergent if for every $\epsilon>0$ the denominators satisfying $\|t_Q-t\|<\epsilon$ on the circle and $U>1/\epsilon$ have divergent total weight $w_Q$. An estimate holds locally at $t$ up to finite weight if for some such neighborhood the exceptions have finite total weight.

Write $T_j=T_h e^{(j+t)\ell}$ for $j\in\mathbb Z$. On this fixed mesh define
$$
 \begin{aligned}
 F(T,w)&=T^{-1}|\{x:J(0,x)>w/T^p\}|,\\
 A_t(w)&=\max_j F(T_j,w),\qquad S_t(w)=\sum_j F(T_j,w),\\
 \Delta_t(H)&=S_t(H)-A_t(h).
 \end{aligned}
$$
Both mesh functions are continuous in phase and positive height by the uniform geometric bound on compact height ranges. The mesh always refers to $h$, even when the argument $w$ changes.

**Lower estimate.** Suppose $t$ is divergent and $(h,H)\subset\mathcal S_\eta$. Then $\Delta_t(H)\ge0$. Let $\mu$ be any weighted vague limit of the grouped distributions as in *Rigidity* along a divergent-weight subsequence with $U\to\infty$ and $t_Q\to t$. For each $0<u<h$ there exist $c,C>0$, independent of $H,t,\eta$, such that
$$
 (c\,dy-\mu)_+([u,h))\le C\Delta_t(H).
 \tag{3}
$$
Here $dy$ denotes length in height and the positive part is that of a signed measure. All constants can depend on the fixed geometry, exponents and $h$. We do not claim uniformity as $p\downarrow0$.

**Proof.** In the variable $\xi/l_Q$ the period has length $1/(Q l_Q)$. Let $\nu_Q$ be the distribution under length in this period of the maximum $M_Q$ of the in-band corrections selecting the given fraction. The individual profiles are translates of $T^p J(z,T y)$, $T=Rl_Q$, $|z|=DT/U$. Let $I_Q$ be a longest individual strict $h$-interval. The convergence of the individual lengths in *Rigidity* gives $|I_Q|\to A_t(h)$ along the indicated phase and large $U$. The continuous positive function $A_t(h)$ has positive minimum over the phase circle. Hence the scale realizing $I_Q$ lies in a common compact positive range, by boundedness and the decay estimate $O_h(T^{-\alpha})$ for lengths. After clipping below at $u/2$, its Lipschitz constant is bounded by one $K_0$ for all phases. Indeed the individual bound is $C_1 T^{1+p}$ by *Exact positive heights*, and the wrap values lie below the clipping level for large $Q$.

Let $V_Q=\{M_Q>h\}\setminus\overline I_Q$ in the scaled period. By (1) and the localization lemma of *Rigidity*, for every $\delta>0$ locally at $t$ up to finite weight,
$$
 |V_Q|\le\Delta_t(H)+\delta .
 \tag{4}
$$
In fact the total length above $h$ is at most the sum of the individual lengths above $H$ plus $\nu_Q((h,H])$. The two terms tend to $S_t(H)$ and zero respectively in this sense. Subtract $|I_Q|$. This proves nonnegativity of $\Delta_t(H)$ as well.

Let $M$ be a fixed large scale cutoff including the maximizing profile, large enough for (1) and (2) above. Set $G_Q$ equal to the maximum of $u/2$ and all copies of scale at most $M$. Its Lipschitz constant is at most $K=C_1 M^{1+p}$. The closed complementary arc of $I_Q$ has both endpoint values at least $h$ for $G_Q$. It contains an interior point where $G_Q=u/2$ since its length diverges and the entire superlevel above $u/2$ has bounded length by summing the geometric tail. On each side of this point the image of the arc contains $[u,h)$. Thus for each Borel set $E\subset[u,h)$, length of the preimage in this arc is at least $2|E|/K$ by the Lipschitz bound.

Choose $\kappa>0$ so that $T\le\kappa U$ ensures a section in the neighborhood of Section 1. Consider the points of the complementary arc with $G_Q\in[u,h)$ where some profile with $M<T\le\kappa U$ exceeds $G_Q$. Equation (2) places all these points in the union of the closed components of $V_Q$ enlarged at both ends by $B$ times their lengths, with $B$ fixed. More precisely use the closures of the component intervals. One may take $B=\max(1,Ch/c)$ with the constants of (1) and (2). Each denominator has only finitely many copies, since $\sigma$ is irrational, so taking closures adds no length. Overlap only reduces the total cost, bounded by $(1+2B)|V_Q|$. All scales above $\kappa U$ together exceed $u$ on length $O_u((\kappa U)^{-\alpha})$ even for degenerating sections. These two sets cover every possible loss from the truncated preimage.

Consequently for every $\delta>0$, locally at $t$ up to finite weight,
$$
 \nu_Q(E)\ge 2|E|/K-\theta_Q(E),\qquad
 \theta_Q([u,h))\le (1+2B)\Delta_t(H)+\delta ,
 \tag{5}
$$
where $\theta_Q$ is the distribution of $G_Q$ restricted to the covered part of the arc. Use (4) with a smaller tolerance to absorb the tail. This single loss measure suffices for all Borel subsets. Test against continuous functions between zero and one supported in $(u,h)$, average with weights $w_Q$ and take the vague limit. Finite exceptional weight disappears after normalization, since the masses on this height range are uniformly bounded on the tail. Taking the supremum over tests and sending $\delta$ to zero gives (3) by regularity, since $c\,dy-\mu$ has no positive atom at $u$. $\square$

# A global bound and matching order

Use outer logarithmic measure $\mathcal L^*_{\log}(E)=|\ln E|^*$, where the right side is Lebesgue outer measure. This avoids any measurability requirement on the suppressed set. Write
$$
 \mathcal E_\eta(h,H)=\mathcal L^*_{\log}(\mathcal S_\eta\setminus(h,H)).
$$

**Global bound.** If $(h,H)\subset\mathcal S_\eta$, then at every divergent phase $t$,
$$
 \mathcal E_\eta(h,H)\le C_h\Delta_t(H)
 \tag{6}
$$
with a common constant for all such $H,t,\eta$.

**Proof.** A divergent phase implies divergence of the weight sums at every positive cutoff on $U^{-p}$. Thus *A universal ratio bound for suppressed heights* applies. Put
$$
 r=e^{-\alpha\ell},\qquad R_*=\sqrt{1+r^2/(1-r)}.
$$
By comparison with heights tending to $h$ from above, every suppressed height lies in $[h/R_*,R_*h]$. In particular $H\le R_*h$.

Choose a weighted limit $\mu$ as in (3). Such a limit exists by the divergent phase hypothesis and *Rigidity*. Its support is disjoint from $\mathcal S_\eta$, since all support heights have infinite local gauge measure. On $[h/R_*,h)$ the length of the open complement of the support restricted to this range is $O_h(\Delta_t(H))$ by (3). On $(H,\infty)$ the central sum of individual distributions $\rho_t$ satisfies
$$
 0\le \rho_t-\mu,\qquad
 (\rho_t-\mu)((H,\infty))\le\Delta_t(H)
$$
by (9) of *Rigidity*. On $[h,R_*h]$ this central sum dominates a fixed positive multiple of length. Indeed choose $A$ with $A^p m_0>R_*h$. Every mesh contains a scale in $[A,e^\ell A]$. One monotone branch of this central profile covers the whole height range with a uniform Lipschitz bound. Thus the portion outside the support in $(H,R_*h]$ also has length $O_h(\Delta_t(H))$. Endpoints have zero logarithmic length and the logarithm is Lipschitz on the confining range. This proves (6). $\square$

## What can be attained by choosing the sequence

Assume now the two arithmetic tests of *Exact supremum of suppressed interval widths*, abbreviated *Capacity*. With $P_Q=\sup M_Q$ independent of placements, these are
$$
 \sum_{Q:\,U^{-p}\le a}w_Q=\infty\quad(a>0),\qquad
 \sum_{Q\in\mathcal A} Qg(l_Q\min(1,U^{-\alpha}))<\infty,
 \qquad \mathcal A=\{Q:P_Q>h/2\}.
 \tag{7}
$$
Assume also that $p$ is sufficiently small as in *Capacity*. Let $\mathcal K$ be the compact nonempty set of divergent phases. This agrees with the phase set there. Indeed denominators in $\mathcal A$ with bounded $U$ have finite weight by the second test, while sufficiently large $Q,U$ force membership in $\mathcal A$. Denote the greatest possible upper endpoint at lower height $h$ by $H_*$, so
$$
 \ln(H_*/h)=p\min_{t\in\mathcal K} D_p(\ell,t),\qquad
 \Delta(H)=\min_{t\in\mathcal K}\Delta_t(H).
$$
For $h<H<H_*$ one has $\Delta(H)>0$ by strict decrease of $S_t$ and compactness. At $H_*$ the minimum is zero.

**Matching order.** There exist $c_h,C_h>0$ such that for every $h<H\le H_*$,
$$
 c_h\Delta(H)\ \le\
 \sup_{\eta:\,(h,H)\subset\mathcal S_\eta}\mathcal E_\eta(h,H)
 \ \le\ C_h\Delta(H).
 \tag{8}
$$
The left side is witnessed by an interval adjoining the lower endpoint. The sequence can depend on $H$. The estimate does not assert a positive lower bound for every sequence.

**Proof.** Minimize (6) over phases to get the upper bound. At $H_*$ use attainment in *Capacity*. For the remaining case, first observe that uniformly in phase
$$
 0\le A_t(h')-A_t(h)\le L_0(h-h')\qquad(h-\gamma\le h'\le h)
 \tag{9}
$$
for some $\gamma<h/2$ and $L_0>0$. To see this, any scale maximizing at $h'\in[h/2,h]$ has length at least $\min_t A_t(h)>0$. Such scales lie in a fixed compact positive range by decay and the positive threshold. Their peaks exceed $h'$ by a uniform positive amount, by compactness and continuity of the length down to zero at the peak. Shrink $\gamma$ to keep the whole range $[h',h]$ a uniform distance below the peak of the chosen maximizer. The inverse derivatives on both branches are then uniformly bounded by compactness and nonvanishing of the profile derivative. Compare the length of this same copy at $h'$ and $h$ to obtain (9).

Choose $c_0>0$ so small that $c_0 L_0\le1/2$ and $c_0\sup_t S_t(h)<\gamma$. Put $h'=h-c_0\Delta(H)>h/2$. On every phase in $\mathcal K$ we have
$$
 S_t(H)-A_t(h')\ge\Delta(H)/2>0.
$$
This is the strict comparison of *Capacity* for the enlarged interval. Indeed the phase relative to $h'$ is $t+\ln(T_h/T_{h'})/\ell$ modulo one, where $T_{h'}=(h'/m_0)^{1/p}$. This rotation preserves the absolute mesh and carries $\mathcal K$ to the divergent phases in the new coordinates.

For precision, the strict construction there uses only (7) with its **original** cutoff $h/2$. The positive margin persists on an open neighborhood of the rotated compact set. The normalized width $\ln(H/h')/p$ is below every corresponding root there, so the margin lemma and alternating placement apply. On that neighborhood at sufficiently large $Q,U$ they cover $h'<M_Q<H$ with two intervals of scaled length $O(U^{-\alpha})$ per period, summable at cost $O(Qg(l_Q U^{-\alpha}))$ by (7). Among denominators in $\mathcal A$, bounded $U$ and phases outside the neighborhood together have finite weight by the first lemma of *Capacity*. Covering all individual superlevels at $h'$ costs $O(w_Q)$ there by geometric summation as in that proof. Outside $\mathcal A$ the maximum is at most $h/2<h'$. Thus the construction gives one sequence making the union of exact level sets in $(h',H)$ null, without assuming convergence at $h'/2$.

This sequence has additional suppressed heights of logarithmic measure at least $\ln(h/h')\ge c_0\Delta(H)/h$. This proves (8). $\square$

# Scalar slack and loss of logarithmic width

The slack in (8) need not be proportional to the missing logarithmic width. Put $e=\ln(H_*/H)>0$ and let $x(t)$ be the signed displacement
$$
 x(t)=\ln(m_0 T_j^p/H_*)\in[-p\ell/2,p\ell/2)
$$
of a nearest mesh peak. The half-open convention resolves the tie. For fixed parameters, uniformly in $t\in\mathcal K$ as $e\downarrow0$,
$$
 \Delta_t(H)\asymp \Delta_t(H_*)+e+
  \sqrt{(x(t)+e)_+}-\sqrt{x(t)_+}.
 \tag{10}
$$
In particular the two-sided comparison remains valid after taking the infimum of the entire right side over $\mathcal K$. One cannot simply fix a minimizing phase at $H_*$ in the lower bound.

**Proof.** Compare the lengths at $H$ and $H_*$ on the same mesh. A central profile of scale $T$ contributes $T^{-1}W_0(\ln(m_0T^p/H_*))$ at $H_*$, with $e$ added to the argument at $H$. Near the peak, for $y>0$ small,
$$
 W_0'(y)\asymp y^{-1/2}.
$$
Indeed the deficit at level $m_0 e^{-y}$ is comparable to $y$, each distance to the maximizer is comparable to $\sqrt y$ by the quadratic expansion of *Sharp order of suppressed interval widths*, and the derivative of the profile there has magnitude comparable to $\sqrt y$ by its nonzero second derivative at the peak. Differentiate the two inverse branches. Away from zero on compact positive ranges the derivative of the width stays positive and bounded by strict monotonicity and nonvanishing of both profile slopes. Thus the comparison with $y^{-1/2}$ extends to $0<y\le p\ell$ for fixed parameters. The nearest scale is bounded above and below uniformly, so integrating from $x(t)$ to $x(t)+e$ on positive arguments gives a change comparable to the square root difference, also when both contributions vanish.

For $e<p\ell/4$ the other peaks stay a fixed logarithmic distance from both thresholds. The negative ones remain inactive. On a compact range of scales, each other active term has change $O(e)$ by bounded inverse derivatives. Beyond a fixed scale cutoff, (1) applied on $[H_*/2,H_*]$ bounds each change by $O(eT^{-\alpha})$, summable uniformly. At least one nonnearest term increases by a fixed positive multiple of $e$. For instance take a scale with logarithmic peak displacement in $[2p\ell,3p\ell]$, a compact range away from the peak level in the inverse formula. Summing the changes and adding the nonnegative $\Delta_t(H_*)$ proves (10). $\square$

It follows that
$$
 e\ll\Delta(H)\ll\sqrt e .
$$
If any minimizing phase at $H_*$ has $x(t)\ne0$, the upper bound improves to $O(e)$. For a singleton phase set, $\Delta(H)$ has order $\sqrt e$ when the upper endpoint is a mesh peak and order $e$ otherwise. More precisely, in the peak case the leading term is $k(0)\sqrt e/T_j$ with error $O(e)$ by the expansion in *Sharp order of suppressed interval widths*. For a general compact phase set (10) accounts for competition between different phases.

## Arithmetic scope

Both singleton behaviors are possible at the level of the conditional arithmetic tests. Fix $\ell$ and a sufficiently large integer $n$, and choose $p=1/(n\ell)$ in the admissible range. With $L=1$, assume the successive convergent denominators satisfy $Q'\ge Q^{Q+1}$ eventually and $\operatorname{dist}(\ln Q,\mathbb Z)\to0$. As shown in *Capacity*, both tests (7) hold, and the unique phase is $\log_b\lambda_0-n\ln(h/m_0)$ modulo one. For abstract continued fractions these conditions can be arranged by rounding the next partial quotient so that $Q'$ is within $Q/2$ of $e^k$ for an integer $k$ with $e^k>2Q^{Q+1}$. Varying $h$ allows any phase. The continuous function $t-D_p(\ell,t)/\ell$ on $[0,1]$ has endpoint difference one by periodicity of the scalar root. Its range therefore includes both integers and nonintegers. At a singleton phase the upper endpoint is a mesh peak exactly when this function is integral. This verifies both alternatives without assigning an arithmetic type to either actual optimizer.

The bounds concern the set of heights suppressed by a prescribed sequence and the supremum over choices satisfying the indicated interval constraint. Under divergence at every positive cutoff, independent uniform first shifts almost surely have no suppressed heights by *Exact positive heights*. Survival means infinite local gauge measure of the exact level set and does not determine membership for a particular second translation. The original recursion uses both shifts zero and shares the normalized limsup at that pair by *Dual sums*. No equidistribution of its prescribed orbit is used.

## Reproducibility

With Python 3.10 or later and assertions enabled, run

    python3 verify_phase_capacity.py | diff - phase-capacity-checks.txt
    python3 verify_gap_rigidity.py | diff - gap-rigidity-checks.txt
    python3 verify_gap_stability.py | diff - gap-stability-checks.txt

The new checker tests dilation on a circle with thirteen unit edges, allowing overlapping arcs and wraparound. For 146,952 configurations of an anchor and two other arcs it checks that every exterior vertex meeting the distance and length conditions with enlargement factor three is covered. It also tests 1,800 phase comparisons with competing affine length functions and a fixed slope bound. These are finite checks of the geometric and algebraic steps. The limiting arguments and the profile estimates rely on the proofs above.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ and the approximation parameter $U$ are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
