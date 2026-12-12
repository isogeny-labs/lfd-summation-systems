# The corrected densities

Let $R_b$ be the Lipschitz function in (2) of *Expansions*. Define
$$
 J_b(c)=R_b'(c+)-R_b'(c-)
$$
at each interior point of the support. We use interior derivatives at the endpoints.

## Removing all derivative jumps

**Proposition.** Both one-sided derivatives exist and are finite. Only finitely many $J_b(c)$ can be nonzero, and
$$
 T_b(z)=R_b(z)-\sum_{c:J_b(c)\ne0} J_b(c)(z-c)_+
$$
belongs to $C^{1,1/2}([L_b,C_*])$.

**Proof.** Away from the finite exceptional set of *Density* and the finite subtraction list of *Constants*, $R_b$ is analytic. On either available side of every point, *Expansions* gives a convergent series in $\sqrt t$, where $t$ is distance from the point. The subtractions remove all terms of degree one in $\sqrt t$ and leave no logarithms. Consequently the derivative on each side is also analytic in $\sqrt t$ up to zero, with finite limiting value equal to the one-sided derivative. The linear correction at $c$ changes the derivative on its right by $-J_b(c)$, so the corrected derivatives agree. Each analytic function of $\sqrt t$ is locally half-Hölder in $t$ by the mean value theorem. Across a common center use $\sqrt s+\sqrt t\le\sqrt{2(s+t)}$. Compactness gives the global bound. $\square$

## Sign convention at the doubling threshold

As a check, at the threshold $z^\dagger$ of *Comparison* the excess of the ratio-two distribution function over its analytic continuation from above is
$$
 (z^\dagger-z)^2 H(z^\dagger-z)
$$
on the left, where $H$ is analytic and $10123664.81162<H(0)<10123664.81164$ by *Regularity*. The square-root corrections are analytic near this point. Thus
$$
 -20247329.62328<J_2(z^\dagger)=-2H(0)<-20247329.62324,\qquad
 J_4(z^\dagger)=0 .
$$
This uses the right derivative minus the left derivative of the density remainder, hence the negative sign for a positive quadratic correction to the distribution function on the left.

# Complete list of jumps

**Theorem.** There are four nonzero derivative jumps for ratio two and six for ratio four. The table gives centers with strict absolute errors below $10^{-11}$ for $c$ and below one for each nonzero jump. A dash means that the event does not contribute to that law. In particular a location outside the corresponding support does not define a derivative jump for that law.

| Event | $c$ | $J_2(c)$ | $J_4(c)$ |
|:--|--:|--:|--:|
| L5 | 0.217031631765 | — | $-1073745$ |
| L6 | 0.217232920830 | $300750687$ | $150375343$ |
| L7 | 0.217132861398 | — | $-376364$ |
| L8 | 0.216928914911 | — | $-9775$ |
| U5 | 0.217202030550 | $-4266818$ | $-3577723$ |
| M57 | 0.217374708303 | $-52704578$ | — |
| M67 | 0.217388522030 | $-20247330$ | — |
| M58 | 0.217135984261 | — | $-8882858$ |

In L$h$ or U$h$ the lower or upper of two consecutive grid points is an exact fill after group $h$, respectively. A third price at the other point ties the two adjacent prices of that fill. In M$hj$ two distinct levels have equal active vertical maxima of prices $h,j$ in order of increasing rate. M67 is the threshold $z^\dagger$. The jumps are changes of the derivative of the remainder, after removing the exact square-root terms. The list need not exhaust failures of higher smoothness.

## Contour representation and localization

Use the notation of *Constants*. Set $r=2q$, $t=I(r)$, and let $D(t,z)$ be the conditional distribution function on one phase circle at rate $t$. The other levels supply the factor
$$
 B_b(q,z)=\prod_{k\ne0}D(b^k t,z).
$$
On any winning price contour only finitely many factors are nontrivial. By (1) of *Constants* the density is the sum over prices $5\le h\le12$ of
$$
 \int_{\{F_h=z\}\cap S_h}
 \frac{2 B_b(q,z)}{x I(2q)\ln b}\frac{d\ell}{|\nabla F_h|},
 \tag{1}
$$
where $S_h$ imposes victory over all prices at the given grid point and all its translates. This formula unfolds both the logarithmic scale and the phase. No ends of scale blocks remain. In particular the same interaction of two levels is represented at a unique smaller rate, even if a standard block would split its neighborhood.

Fix an interior value $c$. Every contributing price contour is regular by *Density*. Work in finitely many smooth local charts $(z,w)$ along these contours using compactly supported smooth weights. As in *Density*, charts centered at winning points of value $c$ suffice by compactness, with the strict losers discarded locally. The boundary of $\mathcal B$ is excluded by the exterior bound. All local integrands consist of a smooth factor times $B_b$ and the indicator of the winning inequalities.

We give details of when a fixed-domain integral can have different derivatives from the two sides. In comparing an integral at $z$ and $c$, first keep its winning domain at $c$ and vary the integrand. Then use the new integrand on the signed change of domain. The factor $B_b$ is continuous by *Modulus*. On a compact chart it has the following local structure, obtained by applying the arc construction of *Expansions* to each other level.

* Simple phase endpoints are analytic functions of $(q,z)$. Their ordered lengths are locally Lipschitz, even when the order changes. Indeed displacing a finite collection of interval ends changes the union length by at most the sum of their displacements.
* At a vertical maximum the corresponding excluded interval has endpoints given by (4) of *Expansions*. Extend its half-width using $\sqrt{(m(q)-z)_+}$, where $m$ is the peak value at the other rate as a function of $q$. The interval is empty when the half-width is zero, up to a null set. Its center and the multiplier of its half-width are analytic. Thus changes in $B_b$ are bounded by a constant times the changes in the smooth variables and in these finitely many square roots. This bound also holds for overlapping intervals by the same union argument. At a relevant peak $m'(q)\ne0$ by *Density* and the strictly increasing rate maps.
* At fixed $z=c$ only finitely many $q$ values in the chart can be exceptions to smooth dependence. Exact ties on one grid at this value are finite on price contours by *Density*. A vertical maximum at height $c$ projects to an extremal horizontal coordinate of an oval or a singleton peak, hence again gives finitely many $q$ values. Strict inequalities persist off these sets. These observations apply also after changing to a different geometric rate.

If $F_{h,x}\ne0$ at the chart center, use $w=q$. The integral on the fixed winning domain has the same derivative from both sides. Away from the finitely many exceptional $q$ values this follows by ordinary differentiation. To justify passage to the integral, the difference quotient for each radical is bounded almost everywhere by $1/\sqrt{|m(q)-c|}$. This follows by rationalization when both arguments are nonnegative and by the same bound across zero. The bound is integrable near a simple zero of $m(q)-c$. The Lipschitz parts and smooth weights have bounded difference quotients, so dominated convergence applies.

If $F_{h,x}=0$, use $w=x$, with $q=q(z,x)$ smooth. Unless a different level has a simultaneous active vertical maximum, all other phase hits near the center are simple. Then $B_b$ is locally Lipschitz. The finitely many exceptional horizontal coordinates at $c$ again give a null set of $x$, by strict vertical concavity. Dominated convergence proves equality of the two fixed-domain derivatives in this case too. Simultaneous maxima are treated below.

## Changes of winning domain

A transverse two-way tie gives one smooth moving endpoint in the contour parameter. Its contribution to the derivative from either side is its signed velocity times the same continuous weight. Several such ties at different points can be treated separately. The only remaining domain events are multiple ties and quadratic contacts, by *Modulus*.

The six quadratic contacts of *Constants* each have just two candidates, with nonzero vertical derivatives. Near each one, the other-level weight is analytic. Indeed the full or empty phase tests in *Constants* have strict margins. For the three partial factors there, the inner interval is covered strictly and the outer complement is excluded strictly. The new checker verifies a unique strictly partial price and a nonzero vertical derivative on each narrow endpoint bracket. This gives analytic outer endpoints, with no change of overlap pattern since the projected interval has length strictly below one. Therefore the local weight along either contour is smooth. The changing domain for $z=c-\epsilon$ is the interval cut out by a nondegenerate maximum, with no change above $c$. In the signed square-root coordinate for the loss from that maximum the interval is $[-\sqrt\epsilon,\sqrt\epsilon]$. Its smooth integrand has a constant term giving the square-root correction, an odd term integrating to zero and remaining integral $O(\epsilon^{3/2})$, including the $O(\epsilon)$ change of the integrand in $z$. Removing the exact correction therefore leaves no derivative jump. The eight heights in the table are disjoint from all six contact heights by the checks below.

# The two jump formulas

## Three-way ties

At a single point at most two prices can be active and they must be adjacent. *Constants* proves that two winning points on the same grid must be consecutive. Thus a multiple tie requires an exact fill at one of these two points. Write $x$ for the point of exact fill and
$$
 y=\begin{cases}2qx&\text{in L},\\ x/(2q)&\text{in U}.\end{cases}
$$
The three functions in the common coordinates $(q,x)$ are
$$
 P_1=F_h(q,x),\qquad P_2=F_{h+1}(q,x),\qquad P_3=F_j(q,y),
$$
where $j$ is respectively $5,5,6,6,7$ for L5, L6, L7, L8, U5. In this display the left subscripts label the three functions locally. Let $(q_0,x_0)$ be the unique solution for the indicated event with all three prices winning above $a=0.21688$. The certificate proves this list exhaustive and verifies strict partiality at $y$, excluding four-way ties.

At the tie write $p_i=\partial_q P_i$, $r_i=\partial_x P_i$, including differentiation through $y$. For distinct $i,j$ set
$$
 d_{ij}=p_j-r_jp_i/r_i,\qquad
 s_{ij}=\frac{1-r_j/r_i}{d_{ij}}.
$$
All vertical derivatives and $d_{ij}$ are nonzero by the checks. The exact signed jump is
$$
 J_b(c)=\frac{2B_b(q_0,c)}{x_0 I(2q_0)\ln b}
 \sum_{i=1}^3
 \frac{-\operatorname{sgn}(d_{ij}d_{ik})\,|s_{ij}-s_{ik}|}{|r_i|},
 \qquad \{j,k\}=\{1,2,3\}\setminus\{i\}.
 \tag{2}
$$

To see this, solve $P_i(q,x)=z$ for $x=x_i(q,z)$. The inequality against candidate $j$ is $P_j(q,x_i(q,z))-z\le0$. Its horizontal derivative at the tie is $d_{ij}$ and its moving root has velocity $s_{ij}$. If the two inequalities point the same way, the winner interval ends at a minimum of two upper cuts or starts at a maximum of two lower cuts. Its length derivative jumps by $-|s_{ij}-s_{ik}|$. With opposite directions the interval has length the positive part of the gap, giving $+|s_{ij}-s_{ik}|$. Multiplying by the limiting weights suffices since the intervals change over length $O(|z-c|)$. For the translated point the measure $dy/y$ at fixed $q$ equals $dx/x$, which explains the common factor in (2). Slicing divides by $|r_i|$. All fixed-domain derivatives agree across the event by the previous section.

## Simultaneous vertical maxima

Use the smaller rate $t$, and denote the two horizontal coordinates by $q,s$, with $I(2q)=t$, $I(2s)=dt$. The rows M57, M67 have $d=2$ and M58 has $d=4$. By *Expansions* these are the only possible price pairs, with opposite scale derivatives, and there cannot be a third simultaneous level. Below we certify one solution per pair, with both prices strictly partial and their vertical maxima winning strictly against other grid points. The heights are distinct. Thus in a neighborhood of each of these two phases the excluded interval comes from a single smooth price. No additional phase of either level has a vertical maximum at this common height and scale, since it would give another pair on the list or the very same strict vertical maximum.

Let $m_1(t),m_2(t)$ be the two vertical maximum values, equal to $c$ at $t_0$. Write $x,y$ for their vertical coordinates at this rate. For prices $h,j$, put
$$
 \begin{aligned}
 \alpha&=m_1'(t_0)=\frac{F_{h,q}(q,x)}{2\ln(2q)},&
 \gamma&=-m_2'(t_0)=-\frac{d F_{j,q}(s,y)}{2\ln(2s)},\\
 K_1&=-F_{h,xx}(q,x)(x\ln(2q))^2,&
 K_2&=-F_{j,xx}(s,y)(y\ln(2s))^2 .
 \end{aligned}
$$
All four numbers are positive. Let $B$ denote the conditional probability at $(t_0,c)$ that all levels except these two are below the threshold. Then
$$
 J_b(c)=-\frac{2\pi B(\alpha+\gamma)^2}
 {t_0\ln b\,(\alpha\gamma)^{3/2}\sqrt{K_1K_2}}.
 \tag{3}
$$
Only $b=d$ contributes in the table. Ratio four has no pair of rate ratio two. M58 is below $L_2$. In all three contributing cases $B=1$ with strict margins by the certificate.

For the proof, the two local excluded phase lengths are
$$
 W_i(t,z)=\sqrt{(m_i(t)-z)_+}\,P_i(t,m_i(t)-z),
 \qquad P_i(t_0,0)=2\sqrt{2/K_i},
$$
with analytic multipliers by *Expansions*. In a density chart for the first peak, separate the second level's conditional distribution into its value with this excluded arc restored and the term $-W_2$. The restored part has only simple phase hits locally and hence has the fixed-domain differentiability just proved. Apply the same separation with the indices reversed. For the product term the two density contributions together are the derivative in $z$ of
$$
 \frac1{\ln b}\int W_1(t,z)W_2(t,z)\,\frac{dt}{t}
 \tag{4}
$$
locally, since the other levels are strictly below and the conditional density from arc $i$ is $-\partial_z W_i$. The integral uses a fixed small neighborhood of $t_0$ with the active product shrinking to its center. For $z<c$ the endpoint terms vanish and the inverse square-root derivatives are integrable. This differentiation can also be obtained by first integrating the product rule in $z$ and using Fubini, since the phase lengths are bounded, absolutely continuous and monotone in threshold. The two terms represent one unordered pair. The substitution from the larger rate to the smaller preserves the logarithmic measure.

Above $c$ the product vanishes. For $z=c-\epsilon$ its interval has ends $l=t_0-\epsilon/\alpha+O(\epsilon^2)$ and $r=t_0+\epsilon/\gamma+O(\epsilon^2)$. Factoring out $\sqrt{(t-l)(r-t)}$ gives an analytic multiplier with limiting value $8\sqrt{\alpha\gamma}/(t_0\ln b\sqrt{K_1K_2})$ including the measure. The integral of this square root is $\pi(r-l)^2/8$. After rescaling the interval the power series converges, giving (4) as a one-sided quadratic with analytic factor. Its second derivative has right-minus-left jump (3) with $B=1$. This also recovers the earlier sign at M67.

The isolated events account for every potential loss of equality of one-sided derivatives in (1). Additional transverse switches on independent levels do not give another jump, by the fixed-domain argument. With the following certified bounds this proves the theorem. $\square$

# Reproducible enclosures

Use Python 3.10 or newer with assertions enabled, in the directory containing the earlier scripts.

    python3 verify_constants.py | diff - constants-checks.txt
    python3 verify_expansions.py | diff - expansions-checks.txt
    python3 verify_corners.py | diff - corners-checks.txt

The checker uses the directed arithmetic and exponential tail bounds of *Density*, the residual derivatives of *Modulus* and the rate, logarithm, square root and $\pi$ enclosures of *Comparison* and *Distribution*. The printed centers are checked by interval inclusion. All absolute jump errors below one give relative widths at most $2/9774<10^{-3}$.

## Multiple ties

Use $x$ at the exact fill. By the grid tests of *Modulus*, a tied lower point is below $0.3085$ and a tied upper point above $0.317$. Start with $0.535\le q\le0.595$ and either $0.278\le x\le0.3085$ or $0.317\le x\le0.345$. Intersect the translated interval with the vertical range of $\mathcal B$. Retain an index $h$ only if the residual after $h$ groups can be zero at $x$. At $y$, retain only prices $j$ allowed by both residual signs. The two prices must have overlapping ranges above the cutoff $a$. For a rectangle centered at $P$ the range test uses the value there plus the interval gradient on the rectangle dotted with the displacement box.

Discard impossible cases and stop on boxes wholly inside the certified neighborhoods for the same fill and orientation. Otherwise halve both coordinates. The total count including parents is 674. The neighborhoods have both radii $10^{-4}$ about the five rational centers in the checker. In each, the opposite grid point has a single strictly partial group. The exact fill is a graph $x=X(q)$ with $X'=-\partial_q R_h/\partial_x R_h$ in residual notation. It meets the box over an interval by monotonicity. Along it the derivative of the difference between $P_1$ and $P_3$ has fixed sign and magnitude above $0.01$. Thus there is at most one zero per neighborhood.

Write $\eta=10^{-15}$. At the center abscissa bracket the fill with vertical radius $10^{-20}$. The absolute height difference there is less than $\eta$ times the certified lower derivative magnitude. On horizontal radius $\eta$ the fill remains bracketed within vertical radius $5\eta$, proving existence by the intermediate value theorem. These boxes enclose all three gradients, certify nonzero denominators and distinct cut velocities in (2), and exclude any further translated point. Only shifts of magnitude at most three can stay in $\mathcal B$ by $1.07^4\cdot0.278>0.345$.

## Peak pairs

Take the six possible cell pairs of *Expansions*. For each price pair combine its cells into the following enclosing ranges in thousandths.

| Event | $1000q$ | $1000s$ | Rate ratio |
|:--|:--|:--|--:|
| M57 | $[554,556]$ | $[578,579]$ | 2 |
| M67 | $[554,555]$ | $[577,579]$ | 2 |
| M58 | $[542,543]$ | $[586,588]$ | 4 |

The vertical maximum heights have $q$ and $s$ derivatives respectively above $0.005$ and below $-0.005$ throughout the listed ranges. The rate relation makes $s$ strictly increasing in $q$. Hence their difference is strictly increasing with derivative above $0.005$ on a connected interval, giving uniqueness. At the center $q$ enclose $s$ to radius $10^{-22}$ and both vertical maximizers to radius $10^{-20}$ by the rate and derivative signs. The height difference has magnitude below $0.005\eta$. Over horizontal radius $\eta$ for $q$, use $100\eta$ for $s$ and $1000\eta$ for both maximizers. These brackets remain in the specified cells and imply existence and the enclosures in (3). Strict partiality and the absence of a competing translate at either point are checked directly. The independent M67 enclosures contain both tighter intervals from *Comparison* and *Regularity*.

## Other-level weights

Other rates are the finitely many possible geometric multiples in *Constants*. For pairs omit the two contributing rates. Enclose every remaining root in the strip by 40 bisections at each endpoint of the target rate interval. For rows inside the corresponding support, all other factors are one with strict margins except for the following two cases.

| Event | Law | Other rate | Strict probability bounds |
|:--|--:|:--|:--|
| L8 | 4 | $t/4$ | $(0.1972387,0.1972389)$ |
| U5 | 2 | $t/2$ | $(0.5963035,0.5963037)$ |

Here $t=I(2q_0)$. Both partial factors have only price five above the threshold. All exclusions use the upper bound by the value plus the square of the vertical derivative, from strong concavity. The price-five interval endpoints $l,r$ are bracketed by sign tests to radius $10^{-9}$. If $Q$ is the other horizontal coordinate, the probability is $1-\ln(r/l)/\ln(2Q)$, strictly between zero and one. This accounts for the full phase weight without double counting. The checker also revisits all three partial intervals of *Constants* to check simplicity at each of the six outer ends.

# Scope

These statements concern the original recursion under the iterated limit of *Distribution*. First take the field limit for every fixed multiplier $\beta$. Then sample $\ln(\beta A/p)=\lambda_0 b^N U$ with density $1/(u\ln b)$ on $[1,b]$ for $U$ and take $N\to\infty$. Only then consider one-sided derivatives. There is no density estimate at finite $N$ or simultaneous growth theorem for multiplier and field degree. The adjustable recursion has a point mass at $C_*$ in its corresponding limit.

At fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A proportion tending to one of ordered tuples have distinct members and vanishing error. These results do not describe the distribution of exceptional choices. Each step has at least $2^{n^2/4-O(n^{1.96})}$ accepted choices. Each sibling extends its parent, contains the common seed, preserves the prescribed unrestricted solution orbit and may be the next parent. The regime is $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

The degree statements of *Conditioned* apply to every sibling for arbitrary offsets and nonzero $b_*,c$. Intersect the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/c^2)$. An empty intersection gives the unit by degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are exactly the pullbacks of affine forms vanishing on compatible labels, and the iterative Boolean degree for a reduced basis is $\Omega((n/\log n)^{1/3})$ in every binary basis and monomial order. The proof and its dependencies await independent mathematical review.
