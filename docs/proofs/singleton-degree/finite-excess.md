# Quantifying the cost of excluding high values

Use *Hausdorff measures of exceptional translations* with irrational $\sigma$, $b=2,4$, $\Lambda=\lambda_0 b^N$, $0<\tau\le1/54$, $R=\Lambda^{1/(3-2\tau)}$, $0\le\beta<\tau$ and $p=\tau-\beta$. Fix the geometry, progression and exponents. Enumerate countably many pairs $(s_i,\eta_{i,N})$ of positive thresholds and prescribed first shift sequences. The second translation $\xi$ is common to all blocks and requirements. Put
$$
 Y_{i,N}(\xi)=R^{-\beta}\left(R^3\Pr_U(X_{\eta_{i,N},\xi}(U)
                 \le L_b+s_i/R)-c_b s_i^3\right).
$$
Here $X$ is the translated phase model and $U$ has logarithmic density on $[1,b]$. For a convergent $m/d$ of $\sigma$ write $u(d)=d|\sigma-m/d|^p$, dropping any repeated initial denominator. Set $l_d=d^{-1/p}$.

**Lemma.** For any $\varepsilon>0$ one can choose finite $H_i\ge1$ and open forbidden sets $F_d$ indexed by convergent denominators with $u(d)\le1$, with these properties:

* For each $i$, every sufficiently late event $Y_{i,N}>H_i$ is covered by $F_d$ at the selected primitive denominator of that block.
* The set $F_d$ is periodic with period $1/d$. Its measure per period is at most $\varepsilon l_d$. In particular every interval of length $l_d$ loses at most $2\varepsilon l_d$.
* For each larger convergent denominator $Q$ the total number of arcs used in $F_d$ for $d<Q$ is $O(Q^{3p/(1-p)}\ln(2Q))$.

**Proof.** By the sharp expansion in *Dual sums* and (1) of *Exceptional fixed translations*, there are constants $K_i\ge1$ such that on late blocks an event $Y_{i,N}>H$ with $H\ge1$ requires a reduced direction $m/d$ satisfying
$$
 R|\sigma-m/d|\le K_i,\qquad
 \frac{K_i R^p}d(1+|\zeta|)^{-1/2}>H .
$$
The absolute error is absorbed by doubling the coefficient. The signed parameter $\zeta$ has $|\zeta|/R$ equal to the distance to the nearest point of a translated grid of spacing $1/d$. Hence $u(d)\le K_i^{1+p}/H$. Choose $H=H_i$ so large that $u(d)\le1$ is necessary, which forces a convergent for large $d$ by Legendre's theorem. The event is covered by open arcs centered at this grid of radii
$$
 (K_i/H_i)^2 R^{-1+2p}d^{-2}
 = (K_i/H_i)^2 l_d T^{-1+2p},
 \qquad T=R/d^{1/p}\ge (H_i/K_i)^{1/p}.
$$
For a fixed $d,i$, include these covers only for eligible blocks satisfying the two necessary scale bounds $R|\sigma-m/d|\le K_i$ and $T\ge(H_i/K_i)^{1/p}$ with the selected direction $m/d$. Sum the lengths per period over blocks. Geometric summation bounds the result by
$$
 C_{b,\tau,p}\,l_d (K_i/H_i)^{1/p}.
$$
Choose $H_i$ large enough that this is at most $2^{-i}\varepsilon l_d$ for $i\ge1$, with $H_i\ge K_i$. Include requirement $i$ only at $d\ge\max(i,K_i)$ and beyond its initial block cutoff. This affects only finitely many relevant blocks for each $i$, since irrationality forces the in-band denominators to infinity. The unions give the first two properties.

For $d<Q$ let $d'$ be the next convergent denominator after $d$, so $d'\le Q$. Since $|\sigma-m/d|>1/(d(d'+d))$, eligibility gives $d^{1/p-1}\le 2Q$. All included blocks have $1\le R\le K_i d(d'+d)\le2Q^3$. Thus each $d$ uses at most $d$ requirements, each with $O(\ln(2Q))$ blocks and $d$ arcs per block. Summing $d^2$ up to $(2Q)^{p/(1-p)}$ gives the last assertion. $\square$

# Finite positive excess on a common set

Use the gauges of *Hausdorff measures of exceptional translations*, abbreviated *Gauges*:
$$
 g(r)=r^p L(1/r),\qquad
 S(C)=\sum_{\substack{Q\text{ convergent denominator}\\ u(Q)\le C}} L(Q^{1/p}).
$$
Here $L$ is positive, eventually nonincreasing and slowly varying at infinity, and $g(r)/r$ is eventually monotone. We use $g(r)/r\to\infty$ and $g(2r)\asymp g(r)$ as proved in *Gauges*. Let $Y_N(s,\eta,\xi)$ denote the expression of Section 1 at threshold $s$ for a prescribed sequence $\eta=(\eta_N)$.

**Theorem.** Fix any nonempty finite or countable family of prescribed first shift sequences. If $\sigma$ is irrational, the set of $\xi$ satisfying
$$
 0<\limsup_{N\to\infty}Y_N(s,\eta,\xi)<\infty
 \tag{1}
$$
for every sequence in the family and every $s>0$ has infinite Hausdorff $g$-measure in every nonempty open arc if $S(C)=\infty$ for some $C>0$. If $S(C)<\infty$ for all $C>0$, the set has zero measure even for one fixed pair $(s,\eta)$.

In the infinite case the lower and upper bounds on the limsup can be imposed by positive finite constants depending on the requirement and the enumeration, independently of the arc and of $\xi$ in the constructed set. For each fixed sequence these bounds can be taken uniform over each compact positive range of thresholds. Different requirements can use different witnessing subsequences. In particular no subtraction of infinite measures is needed when the unbounded excess set also has infinite measure.

**Proof.** The zero assertion follows from the inclusion in $E_+$ of *Gauges*. For the infinite assertion fix $C$ with $S(C)=\infty$. First take a countable list of pairs as in Section 1. Use that lemma with $\varepsilon=1/1000$, defining $F_d=\varnothing$ for all missing indices. In a given open arc fix a sufficiently small closed interval $P_0$ of positive length. We may discard all exclusions with $d<d_0$ so the closed set
$$
 G=(\mathbb R/\mathbb Z)\setminus\bigcup_{d\ge d_0} F_d
$$
satisfies $|G\cap P_0|\ge0.99|P_0|$. Indeed $|F_d|\le\varepsilon d^{1-1/p}$ is summable. For each fixed requirement the discarded denominators occur in the band only finitely often. Thus on $G$ the eventual upper bound $H_i$ holds uniformly in $\xi$ for each $i$, regardless of the chosen root interval.

## Intervals witnessing a positive excess

Take a target denominator $Q$ with $u(Q)\le C$ and corresponding convergent $m/Q$. For each $i$ round $k_i Q^{1/p}$ down to a block, so
$$
 (k_i/B)Q^{1/p}<R\le k_i Q^{1/p},\qquad B=b^{1/(3-2\tau)}.
$$
Choose the positive constant $k_i$ small enough that $R|\sigma-m/Q|\le k_i C^{1/p}$ puts the section in the interior range of the positive rectangle of *Exceptional fixed translations*. The selected direction must be $m/Q$ for late targets, since $Q=O_i(R^p)$ and the determinant bound with any primitive choice is $O_i(Q/\sqrt R)=o(1)$.

As in (3) of *Gauges*, there are $Q$ equally spaced centers, translated by the exact action and the prescribed first shift. At distance at most $c_i/R$ from these centers the section integral is bounded below by a constant $a_i>0$, independent of $Q$. These two constants come from a fixed neighborhood of the origin in the scaled section and phase coordinates. Decrease $k_i$ so that $k_i/2\le c_i$. Every closed interval $J$ of length $l_Q=Q^{-1/p}$ centered at a grid point now satisfies
$$
 Y_{i,N}(\xi)\ \ge\ a_i R^p/Q-O_i(R^{-\beta-1/10000})
 \ \ge\ \tfrac12 a_i(k_i/B)^p=:h_i>0\qquad(\xi\in J)
 \tag{2}
$$
for large $Q$. In particular the length of the target intervals does not depend on $i$.

## Keeping enough of each interval

For each requirement retain only those target intervals $J$ avoiding every $F_d$ with $d_0\le d<Q$. We prove two assertions:

1. Almost every point of $G$ lies in infinitely many concentric enlargements $J^g$ of retained intervals for each requirement, with $|J^g|=g(l_Q)$.
2. Every sufficiently late retained interval satisfies $|G\cap J|\ge0.99|J|$.

For the first assertion, before removing any intervals, the enlarged grids have full limsup measure by the periodic grid estimate in *Gauges*. It applies since their common lengths before enlargement are $l_Q$ and $S(C)=\infty$. If $x\in G$ belongs to the enlargement of a rejected interval, some point of the original interval lies inside an earlier forbidden arc and $x$ does not. Thus $x$ is within $O(g(l_Q))=O(1/Q)$ of an endpoint of one of the earlier arcs. By Section 1 the measure of this exceptional neighborhood for each $Q$ is at most
$$
 O\big(Q^{-1+3p/(1-p)}\ln(2Q)\big).
$$
The exponent is strictly negative and the convergent denominators at least double every two steps. The sum converges, so the limsup of these neighborhoods is null. This argument works even if an earlier exclusion is much shorter than an enlarged interval.

For the second assertion, earlier exclusions were removed in the selection. The exclusion $F_Q$ costs at most $2\varepsilon l_Q$ by periodicity. Write $Q'$ for the next convergent denominator. From the convergent error bounds and $u(Q)\le C$,
$$
 Q'+Q>C^{-1/p} Q^{1/p-1},
$$
so $Q'\gg_C Q^{1/p-1}$ eventually. All later exclusions together cost at most
$$
 \varepsilon\sum_{d\ge Q'} d^{1-1/p}
 \ll_p \varepsilon (Q')^{2-1/p}=o(l_Q).
$$
Indeed for $a=1/p\ge54$ one has $(a-1)(a-2)>a$. This proves the second assertion even by charging the entire later tail on the circle to a single target interval.

## Transferring measure inside the allowed set

The transfer lemma in *Gauges* assumes full coverage on the circle by enlarged limsups. Here the proof needs a modification because coverage is guaranteed only almost everywhere on $G$. We describe the modification and the resulting measure bound.

Fix $K_0>1$ and assign a requirement to each generation so that every requirement recurs infinitely often. Start with mass one on $P_0$. Each parent $P$ is the root or a retained interval, so $|P\cap G|\ge0.99|P|$. Take an integer
$$
 M\ge\max\{1,12g(|P|)/|P|,12K_0\nu(P)/|P|\}
$$
and choose $M$ layers of retained children of the assigned requirement. Use only sufficiently late denominators, increasing along branches. In each layer choose disjoint enlargements inside the parent interior, avoiding the closed triples of all earlier children of this parent. Require $|J|<|P|/2$, $g(|J|)\ge100M|J|$, and enlarged lengths in each new layer below the least original length of the preceding layer.

For existence, the triples in each completed layer take length at most $3|P|/(100M)$. Hence the remaining open region meets $G$ in measure at least $0.96|P|$. Almost all of this intersection is covered by enlargements of retained children lying wholly inside that region, by assertion 1 and shrinking diameters. All the size requirements hold on a sufficiently late tail. From a finite subfamily covering at least $|P|/2$, take a longest remaining enlargement and delete those meeting it, repeating until exhausted. The triples of the chosen enlargements cover that subfamily, so the disjoint chosen lengths sum to at least $|P|/6$.

Give a child mass $\nu(P)g(|J|)/S_P$ where $S_P$ is the sum of all enlarged child lengths. Since $S_P\ge M|P|/6$, one has $\nu(J)\le g(|J|)/K_0$. These consistent masses give a nonatomic probability on the nested compact limit. It lies in $G$: every retained interval meets the closed set $G$ and diameters shrink. By (2) and the schedule, every point of the limit has limsup at least $h_i$ for each pair, and by Section 1 at most $H_i$.

For clarity, the intermediate length estimate from *Gauges* still holds. For an interval $I$ of small length $r$, use the first generation with two or more intervals met, all children of a common $P$. If none exists the mass is zero. If $r\ge|P|$ the parent mass bound suffices since $r<|P_0|$. Otherwise the disjoint original triples force every child met to have length at most $r$. In each layer the enlargements of length at most $r$ among them have total length at most $3r$. Longer enlargements occur only in the first layer met, by the separation of layer scales. Their centers are within $r/2$ of $I$, so only boundedly many are possible there, each of length at most $g(r)$. It follows that
$$
 \nu(I)\ll \frac{\nu(P)}{S_P}\big(g(r)+Mr\big)
 \ll \frac{g(r)}{K_0}+\frac{\nu(P)r}{|P|}
 \ll \frac{g(r)}{K_0}.
$$
The last step uses monotonicity of $g(r)/r$ for nonroot parents and its divergence for the root when $r$ is sufficiently small. Thus the constructed limit has Hausdorff $g$-measure at least a constant times $K_0$ by summing over fine interval covers. The constants $h_i,H_i$ are independent of $K_0$. Since $K_0$ was arbitrary, the common set has infinite measure in the arc.

## All positive thresholds

For each first shift sequence include all pairs with $s_i=j$ and $s_i=1/j$ for positive integers $j$. To pass to intermediate thresholds one must account for the centering by $c_b s^3$. For a fixed compact range $[1/j,j]$, use one primitive step per block and one common band constant in the sharp expansion of *Dual sums*. This gives
$$
 Y_N(s,\eta,\xi)=\mathcal C_N(s,\eta,\xi)+O_j(R^{-\beta-1/10000}).
$$
Here $\mathcal C_N$ is zero outside the band and otherwise $R^p/d$ times the section integral at the same scaled point and signed phase for all $s$ in the range. Its kernel is nonnegative and the sections of the dilated tetrahedra are nested. Thus $\mathcal C_N$ is nondecreasing in $s$. The lower bound at $1/j$ and the upper bound at $j$ apply throughout the range up to vanishing errors, with the lower bound witnessed on a common subsequence for this range and sequence. Exhausting the positive half-line proves (1). $\square$

# Consequences, limits and checks

For every requirement in (1) the growth exponent of *Exceptional fixed translations* is exactly $\ell=\beta$. For $\beta>0$ this follows from the finite upper bound and the subsequential positive lower bound after division by $R^\beta$. At $\beta=0$ the masses are eventually bounded and have lower limit $c_b s^3$ by the common subsequence there. Thus for $\beta=0$ this gives bounded nonconvergence for all the specified requirements. The proof gives bounds on the limsup, not a prescribed exact real value.

For the unthinned gauge $g(r)=r^p$, the criterion is $\liminf_Q u(Q)<\infty$. If it fails, even positive normalized excess is impossible by the necessary condition in *Gauges*. If $\liminf_Q u(Q)=0$, both the finite positive and infinite normalized excess sets for a single requirement have infinite local $\mathcal H^p$ measure. With general $L$ the same coexistence holds whenever $S(C)$ diverges for every positive $C$. The two disjoint sets can therefore have identical zero-infinity behavior for many gauges.

For rational $\sigma$, positive normalized excess already has zero $\mathcal H^g$ measure for these gauges by the fixed denominator cover of *Gauges*. This gives no general nonemptiness conclusion for the finite positive subset. For the original recursion, the sharp expansion at zero shifts gives the same normalized limsup as in the phase model at zero shifts, since the error is $O(R^{-\beta-1/10000})$. Its lower limit before subtracting and rescaling is $c_b s^3$ in both arithmetic cases. No individual membership at zero follows from a measure classification alone. We do not determine the arithmetic type of either optimizer or assume equidistribution of the prescribed orbit.

With Python 3.10 or later and assertions enabled, run

    python3 verify_translation_gauges.py | diff - translation-gauges-checks.txt
    python3 verify_finite_excess.py | diff - finite-excess-checks.txt

The new checker verifies the exponents in Section 1, packing constants and interval losses on 715 rational periodic examples, including 585 with positive overlap. For $a=1/p\ge54$ the endpoint summability margin $1-3/(a-1)$ and the later tail margin $(a-1)(a-2)-a$ are increasing, with endpoint values $50/53$ and $2702$. The examples verify arithmetic. The infinite construction gives the simultaneous assertion.

The outer scale is sampled logarithmically inside each block. The exceptional sets are for one second translation held fixed over the entire progression. The local letters $\tau,\beta,d$ are unrelated to the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
