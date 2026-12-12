# Contour formula for the density

We use the continuous densities of *Density* and the one-sided coefficients $A_\pm(z)$ of *Modulus*. Write $a=0.21688$. At rate $t=I(2q)$ let $D(t,z)$ be the distribution function of the clipped maximum on the single phase grid of ratio $2q$, with $D=1$ for $z>a$ outside the rate strip of *Density*. Put
$$
 B_b(q,z)=\prod_{k\in\mathbb Z\setminus\{0\}}D(b^k I(2q),z).
$$
Only finitely many factors can differ from one, uniformly over the rectangle $\mathcal B$ of *Density*. Let $S_h$ consist of the points $(q,x)$ in this rectangle where $F_h(q,x)$ attains the maximum over all prices at all points $(2q)^m x$ of that grid, including $m=0$.

## Removing the scale boundaries

For every $L_b<z<C_*$ the density admits the representation
$$
 f_b(z)=\sum_{h=5}^{12}
 \int_{\{F_h=z\}\cap S_h}
 \frac{2B_b(q,z)}{x I(2q)\ln b}\,
 \frac{d\ell}{|\nabla F_h|},
 \tag{1}
$$
where $d\ell$ denotes arc length in $(q,x)$. Only winning points are used in the integrals. Their gradients are nonzero.

Indeed decompose by winning level, grid point and price as in (5) of *Density*. At fixed $u$ the other levels independently lie below $z$ with joint probability $B_b(q,z)$ since their rates run through the other geometric multiples. Ties with another level have probability zero at fixed $u$ for $z>a$. The winning grid point $x=(2q)^{v-\ell}$ has phase element $dx/(x\ln(2q))$. Summing over the integer shifts of the phase interval partitions the positive axis. The constraint $S_h$ counts a repeated hit only at the highest point. Ties within a level give zero arc length by *Density*. Summing the scale intervals $t=ub^{-i}$ unfolds them to the positive rate axis, with measure $dt/(t\ln b)$. Their endpoints give zero arc length since a fixed $q$ cuts a price contour at most twice. Using $dt=2\ln(2q)\,dq$ and slicing by $F_h=z$ gives (1). Equivalently apply these changes on each regular contour chart of *Density*. They give the formula at each interior value even at a tangency.

## Other levels enter only through their values at contact

Fix an interior $z_0$. On any compact chart of a contributing price contour, take smooth coordinates $(z,w)$ with $F_h=z$, writing $q=q(z,w)$. In computing $A_\pm(z_0)$ in (1), we may replace
$$
 B_b(q(z,w),z)\quad\text{by}\quad B_b(q(z_0,w),z_0).
 \tag{2}
$$
To prove this, the change divided by $\sqrt{|z-z_0|}$ is uniformly bounded by the single-phase estimate of *Modulus* and smoothness of the rate maps, with clipping at the strip edges. At almost every $w$ it tends to zero. In fact, for any other rate a price hitting $z_0$ can have zero vertical derivative only at a vertical tangency of its price contour or at a stationary maximum. Each such price has at most two possible horizontal coordinates by strict concavity and the boundary exclusion of *Density*. For a nondegenerate oval these are the extrema of its horizontal projection, and a singleton maximum contributes just one. Each of the finitely many other rates therefore excludes only finitely many $q$ values, hence finitely many points of the original contour. At any remaining point all other phase hits at $z_0$ are simple. A band of width $\eta$ around $z_0$ then has phase measure $O_w(\eta)$ by the inverse function theorem and compactness, allowing all finite grid hits. Coupling by the same phase as in *Modulus* now gives a change $O_w(|z-z_0|)$. Dominated convergence proves (2) even in the presence of the moving indicator of $S_h$.

Consequently a transverse switch within $S_h$ contributes zero at square-root order, since it moves the boundary by $O(|z-z_0|)$. At a quadratic contact the changing set is confined to $O(\sqrt{|z-z_0|})$ of that point along the contour by Taylor expansion. Continuity then allows evaluation of the frozen weight at the contact itself when taking the difference of the indicators. This also applies to multiple simultaneous switches by taking the union of their changing sets. Smooth chart weights can be treated in the same way.

# Classification

**Theorem.** The following table lists every nonzero square-root coefficient of either density. Each occurs on the lower side of the indicated value $z_0$. In other words,
$$
 f_b(z_0-t)-f_b(z_0)=A_{b,-}(z_0)\sqrt t+o(\sqrt t)
 \qquad(t\downarrow0).
$$
All upper-side coefficients vanish. Write P$h$ for the equality of prices $h,h+1$ at one point, and G$hj$ for the equality of price $h$ at $x$ with price $j$ at $2qx$. The columns $B_b$ give the probabilities from (1) evaluated at contact.

| Contact | $z_0$ | $B_2$ | $B_4$ | $A_{2,-}$ | $A_{4,-}$ |
|:--|--:|--:|--:|--:|--:|
| P5 | 0.2173830929406 | 1 | 1 | 577211.390 | 288605.695 |
| P6 | 0.2174705905135 | 1 | 1 | 638853.412578 | 319426.706289 |
| P7 | 0.2172976716546 | 0.19359016 | 1 | 2720.580 | 7026.649 |
| P8 | 0.2170438653202 | 0 | 0.29464683 | outside | 377.449 |
| G65 | 0.2172383354622 | 0.79807933 | 1 | $-166718.033$ | $-104449.537$ |
| G75 | 0.2172329506978 | 1 | 1 | $-192729.915$ | $-96364.958$ |

The entries are centers with strict error bounds $10^{-13}$ for locations and $10^{-7}$ for probabilities, with zero and one exact. Coefficient errors are below $0.005$, sharpened to $0.00001$ for P6. P8 lies below $L_2$. All other rows are interior to both supports by *Minima* and *Maximizer*.

In particular, with $\omega_b$ the modulus on the closed support,
$$
 \lim_{\delta\downarrow0}\frac{\omega_4(\delta)}{\sqrt{\delta}}
 =\frac32 E(0),\qquad
 \lim_{\delta\downarrow0}\frac{\omega_2(\delta)}{\sqrt{\delta}}
 =3 E(0),
 \tag{3}
$$
where $E(0)$ is given by (4) of *Regularity*. For each law P6 uniquely attains the maximum in (6) of *Modulus*. This classification concerns the square-root terms only. For example, the additional singularity $z^\dagger$ for ratio two in *Regularity* has zero coefficient on both sides.

## Exhaustion of the contacts

For the proof, use (1) and (2) together with the contact lemma of *Modulus*. At any $z_0$ in the open support, the contributing sets are compact and active contours are regular by *Density*. At fixed $z_0$ only finitely many points of a price contour tie with another candidate of its level, by the analytic curve argument in *Density*. The cuts of $\mathcal B$ have strictly smaller values than $a$. Thus the only possible square-root contributions are tangencies between active prices on the same grid. We enumerate them before multiplying by other-level probabilities.

**One point.** Prices at the same point can tie for the maximum only at an exact fill $R_h=0$ for $5\le h\le11$. Here $R_h$ is the residual of *Modulus*, strictly increasing in $q$ and strictly decreasing in $x$. The tie is a graph $x=X(q)$ over an interval in $\mathcal B$. The common value $M(q)=F_h(q,X(q))$ has $M''<-1$ by (4) of *Modulus*. Since the difference of the prices has nonzero vertical derivative at a tie, tangency is equivalent to $M'=0$.

For each $h=5,\ldots,10$ the directed tests below isolate a stationary point, necessarily unique. For $h=9,10$ its value is below $a$. For $h=11$, the residual is negative at $(0.59,0.278)$ and $(0.595,0.287)$, forcing a tie into $q>0.59$, $x<0.287$. The tangent plane to $F_{11}$ at $(0.59,0.287)$ is below $a$ there by its value and derivative signs. This excludes the last case by concavity. The surviving four exact fills have no competing translated point at their value.

**Different points.** Only consecutive points can tie for the win. Indeed suppose $x<y$ are tied and $w$ is an intervening grid point. In the notation of (3) of *Modulus*, if $w\le l$, price $h$ strictly improves from $x$ to $w$. If $w\ge p$, price $j$ strictly improves from $y$ to $w$. Otherwise $x\le w/r_0<p/r_0<l$. The vertical chord argument of *Modulus* gives
$$
 F_h(q,w)-F_h(q,w/r_0)
 \ge (w/p)\big(F_h(q,p)-F_h(q,p/r_0)\big)>0.
$$
The chord test applies since $p/r_0>x\ge0.278$. Monotonicity up to $l$ again gives $F_h(q,w)>F_h(q,x)$.

Consequently $y=2qx$. An active price $j$ there cannot exceed the active index $h$ at $x$, because $R_h(q,y)<R_h(q,x)\le0$. This gives exactly 36 pairs $5\le j\le h\le12$ to test. Consider
$$
 F=F_h(q,x),\qquad G=F_j(q,2qx)
$$
in the common logarithmic coordinates $(\ln q,\ln x)$. In this local notation $G$ denotes the second price only. Their common domain, requiring both points in $\mathcal B$, is convex in those coordinates. Both Hessians are negative definite by *Modulus*. By the opposite vertical signs of (2) there, any active tangency has opposing gradients. At such a point some strict convex combination of $F,G$ has zero gradient. This combination is strictly concave and bounds $\min(F,G)$ from above with equality at that point. The point therefore uniquely maximizes the minimum. In particular even an **inactive** tangency with opposing slopes rules out every other such tangency for that pair.

For all 36 pairs the checker constructs a tangency with opposing slopes. Only G65 and G75 pass the activity tests for both prices. For these two, both groups are strictly partial, and all other translated points have strictly smaller value. For all six surviving contacts the translated-point tests only require shifts $-3$ through $3$ because $1.07^4\cdot0.278>0.345$. In particular no third candidate interferes at any listed contact. Multiple ties with only transverse pairwise intersections change lengths by $O(|z-z_0|)$ by taking a finite union.


## The signed coefficient

For a row P$h$ take $(F,G)=(F_h,F_{h+1})$ at the same point. For a grid pair use the two functions above. Use ordinary coordinates $(q,x)$ in both cases. The contact $(q_0,x_0)$ is uniquely specified by
$$
 F=G,\qquad F_qG_x-F_xG_q=0
$$
on the indicated tie graph, requiring $F_x>0>G_x$ for a grid pair. Write $x=X(q)$ for the local graph and $M(q)=F(q,X(q))$. Set
$$
 z_0=M(q_0),\qquad K=-M''(q_0),\qquad
 \alpha=F_x(q_0,x_0),\qquad \beta=G_x(q_0,x_0).
$$
At each surviving contact the checks give $K>0$, $\alpha>\beta$ and $\alpha\beta\ne0$. For each interior row the exact formula is
$$
 \boxed{\displaystyle
 A_{b,-}(z_0)=
 \frac{4 B_b(q_0,z_0)}{x_0 I(2q_0)\ln b}\,
 \sqrt{\frac{2}{K}}\left(\frac1\beta-\frac1\alpha\right).}
 \tag{4}
$$

Indeed in a neighborhood of the contact $F$ wins on $x>X(q)$ and $G$ on $x<X(q)$. For the translated point in (1), first substitute $y=2qx$ at fixed $q$, preserving $dy/y=dx/x$. Thus both price charts use the common weight $2B_b/(xI(2q)\ln b)$, and slicing at fixed $q$ divides this by the absolute vertical derivative of the appropriate function, including the factor $2q$ in $G_x$ for a grid pair.

As $z$ decreases from $z_0$ to $z_0-t$, assignment changes where $M(q)>z_0-t$. The local interval has length $2\sqrt{2t/K}+O(t)$ by the nondegenerate maximum. The $F$ branch loses its indicator there for $\alpha>0$ and gains it for $\alpha<0$, giving signed inverse derivative $-1/\alpha$. The $G$ branch gives $1/\beta$ by the opposite side condition. Equation (2) and continuity permit evaluation of the remaining weights at the contact. Multiplying proves (4). Above $z_0$ the assignment does not change locally, so there is no upper-side term. For P5 both derivatives are negative, for P6 through P8 both are positive, and the translated pairs have opposite signs. This explains the signs in the table. The locations are distinct, so (6) of *Modulus* reduces to the maximum absolute entry per column, proving (3) with the enclosures below. $\square$

# Reproducing the enclosures

Run with Python 3.10 or newer and assertions enabled in the directory of the preceding scripts.

    python3 verify_density.py | diff - density-checks.txt
    python3 verify_modulus.py | diff - modulus-checks.txt
    python3 verify_constants.py | diff - constants-checks.txt

All numerical inputs to the new checker are rational. It uses the interval arithmetic, exponential ladders and derivative tails of *Density*, the rate and square root routines of *Comparison* and the logarithm bounds of *Switches*.

## Isolating tangencies

The list of rational centers in the checker covers six exact fills and the 36 grid pairs, with the last exact fill excluded separately. At each center $(u,v)$ take horizontal radius $\eta=10^{-19}$ and vertical radius $2000\eta$, increased to $20000\eta$ for exact fills nine and ten. The script checks containment in the price domains. With $H=F-G$ it verifies $H_x>0$ throughout the box and opposite signs on its bottom and top edges. Thus the equality graph exists across the horizontal interval. Use
$$
 X'=-H_q/H_x,\qquad
 X''=-(H_{qq}+2H_{qx}X'+H_{xx}(X')^2)/H_x
$$
to compute
$$
 M'=F_q+F_x X',\qquad
 M''=F_{qq}+2F_{qx}X'+F_{xx}(X')^2+F_x X''.
$$
At $q=u$ use a tighter bracket of radius $10^{-25}$ around $v$ to verify $|M'(u)|<\eta$. Over the larger box $M''<-1$, forcing an interior stationary point. For a translated pair the script differentiates the composite price, including the mixed derivative of $2qx$. Residual tests require $R_{h-1}>0>R_h$ for a strictly partial group, or $R_{h-1}<0$ or $R_h>0$ for strict inactivity. No numerical decision depends on treating a small residual as zero.

## Probabilities at other levels

Since $I(1.19)<8I(1.07)$, for ratio two it suffices to check rates $2^k I(2q_0)$ with $k=-2,-1,1,2$. For ratio four retain just $k=-2,2$. When the rate is outside the strip the probability is one. Otherwise 40 directed bisections enclose the other horizontal coordinate $Q$ with $I(2Q)=2^k I(2q_0)$.

For a probability of one in the strip the checker bounds each price by its value plus its squared vertical derivative at a test point, using (2) of *Density*. For P8 at $k=-1$, the sixth price exceeds the threshold throughout $[0.29,0.33]$ by concavity and the endpoint tests. As $0.29\cdot 2Q<0.33$, every phase hits this interval. This gives probability zero.

For the three partial cases use the following endpoint centers. The last column lists the supporting price on the left and right portions, or the single price for the whole interval.

| Contact | $k$ | $l$ | $r$ | Prices |
|:--|--:|--:|--:|:--|
| P7 | $-1$ | 0.299424255471 | 0.325979463735 | 6, 5 |
| P8 | $-2$ | 0.307163552609 | 0.325314469439 | 5 |
| G65 | 1 | 0.301988850981 | 0.311524542707 | 8, 7 |

Set $\epsilon=10^{-10}$. Throughout the inner interval $[l+\epsilon,r-\epsilon]$ some price exceeds $z_0$. This follows by testing the endpoints of the stated portions and using concavity, splitting at $(l+r)/2$ for two prices. Outside $[l-\epsilon,r+\epsilon]$ every price is below $z_0$. At the left cut the one-sided concavity bound is $F+\max(0,-F_x)^2$ and at the right it is $F+\max(0,F_x)^2$. These tests enclose the full union, without adding measures of overlapping prices.

The outer interval has logarithmic length less than $\ln(2Q)$, so projection onto phase space is injective there. The resulting probability enclosure is
$$
 1-\frac{\ln([r-\epsilon,r+\epsilon]/[l-\epsilon,l+\epsilon])}{\ln(2Q)}
$$
using interval operations. This proves the stated probability bounds and, on substitution into (4), the coefficient enclosures.

# Scope and limitations

The result concerns the logarithmic scale law of the original recursion. First take the critical field limit at fixed multiplier, then sample the outer variable of *Distribution* as $\lambda_0 b^N U$ with density $1/(u\ln b)$ for $U$ on $[1,b]$ and take $N\to\infty$. Only afterwards take the small-distance limit. No estimate is claimed for simultaneous growth of multiplier and field degree, or for finite-block densities. The adjustable recursion has a point mass at $C_*$ in its corresponding limit. The parameter $\beta$ in (4) denotes a vertical derivative only.

At fixed multiplier, independent sampling on the fixed curve with zero offsets gives vanishing mean absolute scaled error for every prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The logarithmic scale law does not describe exceptional choices. Each step permits at least $2^{n^2/4-O(n^{1.96})}$ accepted choices. Every sibling extends its parent, contains the common seed, preserves the prescribed unrestricted solution orbit and can serve as the next parent. The parameters satisfy $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$, with $d=0=o(a_{\rm in})$ in the sampling construction.

For arbitrary offsets and nonzero $b_*,c$ the degree conclusions of *Conditioned* hold in every sibling. Intersect the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/c^2)$. An empty intersection gives the unit by degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are exactly the pullbacks of affine forms vanishing on compatible labels, and the iterative Boolean degree for a reduced basis is $\Omega((n/\log n)^{1/3})$ in every binary basis and monomial order. Independent mathematical review is pending.
