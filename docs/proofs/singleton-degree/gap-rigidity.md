# The cost of overlap above a suppressed interval

Use the notation of *Exact supremum of suppressed interval widths*. Let one prescribed first sequence suppress the entire interval $(h,H)$, where $0<h<H$. For now assume only that there is a phase $t$ such that for each $\epsilon>0$ the convergent denominators with
$$
 \|t_Q-t\|_{\mathbb R/\mathbb Z}<\epsilon,\qquad U>1/\epsilon
$$
have divergent total weight $w_Q=L(Q^{1/p})$. Say a bound holds locally at $t$ up to finite weight if for some such $\epsilon$ the exceptional denominators in this family have finite total weight. Limits in this sense require this property for each positive error tolerance. All phases of $\mathcal K$ in the preceding paper meet the divergence assumption there, by its first lemma.

In one scaled period of length $1/(Q l_Q)$ let $\nu_Q$ denote the distribution of the maximum $M_Q$ under Lebesgue length, and $\rho_Q$ the sum of the individual distributions of the translated profiles. Use only positive heights. For large $Q$ let $I_Q$ be a largest individual strict superlevel interval at $h$ and $B_Q$ the union of all strict superlevel intervals at $H$. Use the empty set if needed and interpret intervals on the period circle. Set
$$
 a_Q=|I_Q|,\qquad s_Q=\rho_Q((H,\infty)),\qquad
 c_Q=s_Q-|B_Q| .
$$

**Finite comparison.** On $(H,\infty)$ the measure $\rho_Q-\nu_Q$ is nonnegative and has total mass $c_Q$. Moreover
$$
 |I_Q\setminus B_Q|\le \nu_Q((h,H]),\qquad
 c_Q+|B_Q\setminus I_Q|=s_Q-a_Q+|I_Q\setminus B_Q|.
 \tag{1}
$$
Indeed at each point with maximum above $H$ remove a single maximizing value from the list of individual values above $H$. The remaining counting measure is nonnegative and integrating it gives the difference. On $I_Q\setminus B_Q$ the maximum is in $(h,H]$, and splitting $I_Q$ and $B_Q$ at their intersection gives the identity.

**Localization lemma.** In the indicated sense $\nu_Q((h,H])\to0$ locally at $t$ up to finite weight.

**Proof.** Otherwise for some fixed positive tolerance the violating denominators have divergent weight in every such family. Choose successive finite groups of them of weight at least one with $U\to\infty$ and $t_Q\to t$. By *Simultaneous height spectrum* their weighted averages of $\nu_Q$ admit a vaguely convergent subsequence. The limit is locally absolutely continuous and every height in its support has infinite local gauge measure for this first sequence. Thus it gives zero mass to $(h,H)$ by suppression and zero mass to the two endpoints by absolute continuity. The compact-set inequality applied to $[h,H]$ contradicts the tolerance on every denominator chosen. $\square$

With $T_j=T_h e^{(j+t)\ell}$ put
$$
 a=\max_{j\in\mathbb Z} T_j^{-1}W_0(\ln(m_0 T_j^p/h)),\qquad
 s_H=\sum_{j\in\mathbb Z} T_j^{-1}W_0(\ln(m_0 T_j^p/H)).
$$
Along every ordinary sequence $Q\to\infty$, $U\to\infty$, $t_Q\to t$, we have $a_Q\to a$ and $s_Q\to s_H$ by the central-section convergence and uniform geometric tail estimate of *Sharp order of suppressed interval widths*. Reindex by a lift tending to $t$ at a phase wrap. This also gives convergence locally up to finite weight, since any fixed initial segment has finite weight. Consequently $s_H\ge a$ and for every $\delta>0$, locally at $t$ up to finite weight,
$$
 c_Q+|B_Q\setminus I_Q|\le s_H-a+\delta,\qquad
 |I_Q\setminus B_Q|<\delta .
 \tag{2}
$$
In particular at equality both the entire excess measure on $(H,\infty)$ and the symmetric difference of the two spatial sets tend to zero in this sense.

# The upper distribution and the spatial partition

For clarity, we work with $b=2,4$, $s>0$, irrational $\sigma$, $0<p=\tau-\beta\le\tau\le1/54$, $\ell=(\ln b)/(3-2\tau)$ and gauges $g(r)=r^pL(1/r)$ as in *Simultaneous height spectrum*. For $m/Q$ a convergent, $l_Q=Q^{-1/p}$, $U=l_Q/|\sigma-m/Q|$ and $T=R l_Q$ with $R=(\lambda_0 b^N)^{1/(3-2\tau)}$. The mesh phase is $t_Q=\ln(T/T_h)/\ell$ modulo one, $T_h=(h/m_0)^{1/p}$ and $m_0=\max J(0,\cdot)$. In the scaled coordinate, each selected in-band profile has the form $T^p J(z,T y)$ around its translated center, with $|z|=DT/U$. Here $W_0(u)$ is the length on which $J(0,\cdot)>m_0 e^{-u}$.

Define the central sum of distributions on positive heights by
$$
 \rho_t(E)=\sum_{j\in\mathbb Z}
     T_j^{-1}|\{x:T_j^p J(0,x)\in E\}|.
$$
Write $\Delta=s_H-a\ge0$. For a finite signed measure write $\|\cdot\|_{\rm TV}$ for its full variation mass, without a factor of one half. When the domain is shown as a subscript, restrict the measure to that domain first.

**Upper law.** For every $\delta>0$, locally at $t$ up to finite weight,
$$
 \|\nu_Q-\rho_t\|_{{\rm TV},(H,\infty)}
       + |B_Q\setminus I_Q|\le\Delta+\delta .
 \tag{3}
$$
In particular at $\Delta=0$ the entire upper distribution tends in total variation to $\rho_t$ restricted to $(H,\infty)$. Its tail at $v\ge H$ is
$$
 \rho_t((v,\infty))=\sum_j T_j^{-1}W_0(\ln(m_0 T_j^p/v)).
$$

**Proof.** For each fixed $w>0$ we have
$$
 \|\rho_Q-\rho_t\|_{{\rm TV},(w,\infty)}\to0
 \tag{4}
$$
along every $Q\to\infty$, $U\to\infty$, $t_Q\to t$. Indeed sufficiently negative indices cannot reach $w$ by boundedness of $J$. At large positive indices the masses are $O_w(T^{-\alpha})$ uniformly, where $\alpha=1-2p>0$, by decay. This is a summable geometric bound, and the same bounds hold for the central sum. For each remaining fixed index, the scale tends to $T_j$, selection holds eventually by the determinant argument in *Worst-case gauge law*, and the section tends to zero. The superlevel above $w$ fits in one cell after recentering. At a height $v>w$ below the profile maximum its density is
$$
 T^{-(1+p)}\sum_{x:\,J(z,x)=v/T^p} |J_x(z,x)|^{-1}.
$$
This follows by change of variable on the two monotone branches. On the positive support the derivative is continuous and nonzero except at the unique peak by the rectangle calculation in *Worst-case gauge law*. The inverse points and derivatives therefore converge at each $v$ strictly below the central limiting peak, and above that peak the densities eventually vanish. The peak contributes no atom. Thus the densities converge almost everywhere. Their integrals converge by continuity of the superlevel length, even when the limiting peak equals $w$. Integrating their minima with the limiting density by dominated convergence gives convergence in $L^1$. This proves (4) after summing the tails. Now (3) follows from (1), (2) and the triangle inequality. $\square$

## Equality forces an interval partition

Assume $\Delta=0$. Consider any sequence with $Q,U\to\infty$, $t_Q\to t$ and $\nu_Q((h,H])\to0$. Such sequences can be taken with divergent weight by the localization lemma, selecting successive groups of weight at least one with tolerance tending to zero and phase neighborhoods shrinking to $t$. Translate each scaled period so that the left endpoint of $I_Q$ is zero. Then $I_Q=(0,a_Q)$ in a centered lift for all large $Q$, with $a_Q\to a>0$.

Along a subsequence, for every $j$ with $m_0 T_j^p>h$ the profile centers in this lift converge to finite limits. In fact each such individual $h$-interval has a positive limiting length, and its portion outside $I_Q$ is bounded in length by
$$
 |B_Q\setminus I_Q|+\nu_Q((h,H])\longrightarrow0
$$
by (1). It must intersect $I_Q$ eventually. For a fixed index, the superlevel endpoints relative to the center remain bounded by decay, so the center has a bounded representative. Use diagonal extraction. All limiting $h$-intervals lie in $[0,a]$ by the same estimate. At least one equals $(0,a)$ since the maximizing scale remains in a fixed compact positive range and one may pass to a fixed maximizing index.

The limiting strict $H$-intervals have disjoint interiors. For any two fixed indices their overlap before passage to the limit is bounded by $c_Q\to0$ since the multiplicity above $H$ counts at least one excess copy wherever both occur. Positive limiting lengths have convergent endpoints. Their sum is $s_H=a$, and they all lie in $[0,a]$. They thus partition this interval up to a null set. The assertion concerns subsequential limiting positions and does not impose a unique ordering. Profiles with limiting peak at most $h$ may escape the lift.

# A lower estimate outside the largest interval

**Two crossings.** Fix a compact height range $[u,v]\subset(0,h)$ with $u<v$. There exist $c,C>0$ such that for every $\delta>0$, locally at $t$ up to finite weight,
$$
 \nu_Q(E)\ge c|E|-C\Delta-\delta
 \qquad\text{for every Borel } E\subset[u,v].
 \tag{5}
$$
The exceptional set here is common to all such $E$. In fact the loss $C\Delta+\delta$ can be replaced by the mass on $E$ of a single nonnegative measure with total mass at most $C\Delta+\delta$.

**Proof.** Work with large $Q,U$ and $t_Q$ close to $t$, so $a_Q>a/2$. The scale of the profile producing $I_Q$ is in a fixed compact positive interval by boundedness and decay. Its value at each endpoint is $h$. The uniform Lipschitz estimate in *Exact positive heights* gives a bound on its slope in the scaled variable, since a profile at scale $T$ has Lipschitz constant at most $C_0 T^{1+p}$ in its cell. The same bound applies around the circle after clipping from below at $u/2$, since the profile is below this cutoff on both sides of the cell boundary for large $Q$. Consequently at distance $r$ outside each endpoint this profile is still above $v$, for a sufficiently small fixed $r>0$.

Choose a fixed large cutoff $M$ including the scale of this profile. Let $G_Q$ be the maximum of $u/2$ and the profiles with $T\le M$. The maximum is Lipschitz on the period circle with constant $K=C_0 M^{1+p}$, increasing $C_0$ if needed. Let $D_Q$ be the part of the circle at distance at least $r$ from $I_Q$. This is a closed arc whose two endpoints have $G_Q>v$. Its length tends to infinity, while $|\{G_Q>u/2\}|=O_u(1)$ by the geometric superlevel bound. Thus the arc has an interior point with $G_Q=u/2$. The two subarcs from this point to the endpoints each map onto a set containing $[u,v]$. Since a $K$-Lipschitz map multiplies length by at most $K$, the distribution $\gamma_Q$ of $G_Q$ on $D_Q$ satisfies
$$
 \gamma_Q(E)\ge 2|E|/K\qquad(E\subset[u,v]\text{ Borel}).
 \tag{6}
$$
The crossing argument works in the full period and does not require the positions of the lower peaks to converge.

We bound the cost of passing from this truncated maximum to the full maximum. Increase $M$ once and for all so that each strict $u$-interval at $T>M$ has length less than $r$, by decay. If such an interval meets $D_Q$, it misses $I_Q$, so its entire $H$-interval also misses $I_Q$. For $T\le\kappa U$ with $\kappa>0$ sufficiently small, $|z|\le D\kappa$ lies in a fixed compact neighborhood of nondegenerate central sections. By the two endpoint estimates of *Worst-case gauge law*, on this neighborhood the length at level $w=u,H$ is
$$
 A(z)^2 w^{-2} T^{-\alpha}+O_w(T^{-1}),
$$
where $A(z)$ is the section area times a fixed positive factor. As $p>0$ and $A(z)$ stays bounded below, we may choose $M$ large enough that the length at $H$ is positive and the ratio of lengths at $u,H$ is at most $C=2(H/u)^2$ for $M<T\le\kappa U$. All uses of (6) take the final value of $M$.

The sum of the lengths at $H$ outside $I_Q$, counted with multiplicity, is at most $|B_Q\setminus I_Q|+c_Q$. For $T>\kappa U$ even degenerating sections contribute a total length at $u$ of $O_u((\kappa U)^{-\alpha})$ by geometric summation. Thus the subset $Z_Q$ of $D_Q$ where any profile with $T>M$ exceeds $u$ satisfies
$$
 |Z_Q|\le C\big(|B_Q\setminus I_Q|+c_Q\big)
                +O_u((\kappa U)^{-\alpha}).
 \tag{7}
$$
Outside $Z_Q$ every value of $G_Q$ in $[u,v]$ remains unchanged in the full maximum. The lost measure is bounded by the distribution of $G_Q$ on $Z_Q$, of mass $|Z_Q|$. Equations (2), (6) and (7) give the stated result with $c=2/K$. $\square$

# Rigidity of the surviving heights

Let $E_\eta(w)$ denote the set of fixed second translations $\xi$ for which the limsup over blocks of
$$
 R^{-\beta}\big(R^3\Pr(X_{\eta_N,\xi}\le L_b+s/R)-c_b s^3\big)
$$
is $w$. A height is suppressed if this set has finite Hausdorff $g$-measure on some nonempty open arc. The probability uses logarithmic sampling of the outer scale in the translated model. The first sequence $\eta$ is prescribed once for all heights.

**Rigidity theorem.** Under the divergent phase hypothesis of Section 1, if $\eta$ suppresses $(h,H)$ and $\Delta=0$, then its suppressed set of positive heights is exactly $(h,H)$. In particular, for every $w\in(0,h]\cup[H,\infty)$ and every nonempty open arc $J$,
$$
 \mathcal H^g(E_\eta(w)\cap J)=\infty.
 \tag{8}
$$

**Proof.** Take any increasing subsequence of denominators with divergent weight, $U\to\infty$ and $t_Q\to t$. Such a subsequence exists by choosing successive finite groups of weight at least one in shrinking neighborhoods with increasing lower bounds on $U$. Form the weighted averages of $\nu_Q$ as in *Simultaneous height spectrum* and take a vague limit $\mu$ along a further sequence of averaging cutoffs. The support of $\mu$ consists of heights satisfying (8). Estimates local at $t$ up to finite weight apply to this limit since on each positive compact height range the masses are uniformly bounded on the tail. The contribution of the exceptional denominators and any fixed initial segment therefore vanishes after normalization.

More explicitly, for a continuous compactly supported test on $(H,\infty)$, (3) gives an error bounded in the limit by $\Delta$ times its supremum norm, letting $\delta\downarrow0$. On nonnegative tests $\nu_Q\le\rho_Q$ and (4) holds. Hence even without equality,
$$
 0\le \rho_t-\mu\quad\text{on }(H,\infty),\qquad
 (\rho_t-\mu)((H,\infty))\le\Delta .
 \tag{9}
$$
The mass bound follows by exhaustion. Below $h$, (5) and its measure version applied to nonnegative continuous tests supported in $(u,v)$ and bounded by one give
$$
 (c\,dy-\mu)_+((u,v))\le C\Delta,
 \tag{10}
$$
where $dy$ denotes length in height and the positive part is that of a signed measure. This follows by regularity, taking the supremum over those tests. Using a slightly larger compact range gives the same form of bound on $[u,v]$.

At equality, $\mu$ is exactly $\rho_t$ above $H$. Every open interval there has positive mass since some central peak is above its upper endpoint for any bounded interval and the corresponding continuous profile crosses it. Below $h$, (10) gives a positive multiple of Lebesgue measure on every compact subinterval. Both boundary heights belong to the support by closedness in $(0,\infty)$. The assumed suppression excludes the interior, proving (8) and the claim. $\square$

**Maximizing sequences.** Assume the two arithmetic tests of *Exact supremum of suppressed interval widths* and its sufficiently small $p$ hypothesis. Every sequence attaining the maximal open interval starting at $h$ satisfies the theorem. Indeed choose a minimizing phase in $\mathcal K$ there. Its root equality is exactly $s_H=a$ and the phase has the required divergence. Thus the maximal open interval exhausts all suppressed heights for each attaining sequence. For the general rigidity theorem, neither smallness beyond the original exponent range nor the summability test is needed once the missing interval and saturation on a divergent phase are given.

## Scope of the stability estimates

Equations (9) and (10) control additional suppressed heights even if $\Delta>0$. On every fixed compact interval above $H$, $\rho_t$ dominates a positive multiple of length. For example, choose a single central profile with peak above the upper endpoint and use its finite Lipschitz bound on one branch. Thus within this compact interval the outer Lebesgue measure of all suppressed heights is $O(\Delta)$. Indeed they lie outside the closed support of $\mu$, where the entire central mass counts toward (9). The same conclusion on compact intervals below $h$ follows from (10). The constants in the lower estimate here can deteriorate as $v\uparrow h$.

The general theorem fixes a phase and a sequence, and its identification of the upper law holds near that phase up to finite weight. It need not describe averages over all other phases. The lower bound identifies the support below the interval without asserting uniqueness of that lower distribution.

For the maximizing application the tests over convergents are divergence of $\sum_{Q:U^{-p}\le z}w_Q$ for every $z>0$ and convergence of $\sum_{Q:P_Q>h/2} Qg(l_Q\min(1,U^{-\alpha}))$, with $P_Q$ the peak of $M_Q$. For $L=1$ and abstract continued fractions whose next denominator is at least $Q^{Q+1}$ eventually, both tests hold by *Exact supremum of suppressed interval widths*. This illustration does not assign an arithmetic type to either optimizer. Under the divergence hypothesis almost every sequence of independent uniform first shifts has no suppressed heights by *Exact positive heights*. Neither this almost sure statement nor (8) determines membership for a particular second shift. The original recursion keeps both shifts zero and shares the normalized limsup at that pair by *Dual sums*. No equidistribution of its prescribed orbit is used.

## Reproducibility

With Python 3.10 or later and assertions enabled, run

    python3 verify_phase_capacity.py | diff - phase-capacity-checks.txt
    python3 verify_gap_rigidity.py | diff - gap-rigidity-checks.txt

The second checker tests the finite comparison, the exterior multiplicity bound and the equality partition on a nine-cell circle. Its 171,700 triples include 63 saturated cases with at least two active inner sets. Zero-margin boundary cells model the limiting partition. It checks the two-crossing estimate under 2,800 choices of piecewise linear paths, height bins and deletions. These finite models test the counting and length inequalities. The analytic and limiting arguments rely on the proofs.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ and the approximation parameter $U$ are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
