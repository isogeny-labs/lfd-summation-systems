# The modulus and its lower bound

Use the continuous densities $f_b$ of *Density* on $[L_b,C_*]$, assigning the one-sided limits at both endpoints. Define
$$
 \omega_b(\delta)=\sup_{\substack{s,t\in[L_b,C_*]\\ |t-s|\le\delta}}|f_b(t)-f_b(s)|.
$$

## The lower bound

Let $z_c$ be the sixth and seventh price contact of *Regularity*. From its analytic factors, differentiation on the lower side gives
$$
 f_b(z_c-\delta)-f_b(z_c)=\kappa_b\sqrt{\delta}+O(\delta),
 \qquad
 \kappa_4=\tfrac32 E(0),\quad \kappa_2=3E(0).
$$
Here $212951.13752<E(0)<212951.13754$. The analytic background changes by $O(\delta)$, and the overlap correction is absent in this neighborhood. Thus $\liminf_{\delta\downarrow0}\omega_b(\delta)/\sqrt\delta\ge\kappa_b>0$. Neither density admits an exponent larger than one half.

## Short intervals for a single phase

Let $P_i(u,V_i)$ be a clipped level in *Distribution*, with $V_i$ uniform on the phase circle. For every interval $J\subset(a,\infty)$ of length $\delta$, where $a=0.21688$, we have uniformly in the scale and level
$$
 \Pr(P_i(u,V_i)\in J)\le \frac{32\sqrt{\delta}}{0.278\ln(1.07)} .
 \tag{1}
$$
Indeed by *Density* a contributing grid point lies in $\mathcal B$, with $0.278\le x\le0.345$, $1.07\le r=2q\le1.19$, and a winning price among $5,\ldots,12$. At fixed $q$ each such price has second vertical derivative at most $-1/2$. On either monotone side of its maximum, a segment of length $d$ changes the price by at least $d^2/4$, by integrating the derivative from the end nearer the maximum. Hence the preimage of $J$ in $x$ has total length at most $4\sqrt\delta$ for that price.

For $x=r^{v-\ell}$ the phase length element is $dx/(x\ln r)$. Summing over all integer $\ell$ unfolds the phase interval $[0,1)$ into a partition of the positive axis in $x$. Counting hits with multiplicity gives an upper bound even when the same phase has several hits. Summing the eight price bounds gives (1). Absent roots contribute zero because the clipping atom lies outside $J$.

In particular the conditional distribution function above $a$ varies by $O(\sqrt\delta)$ when both its threshold and its scale vary by at most $\delta$ on compact threshold intervals in $(a,\infty)$. Couple by the same phase at both scales. The uniform Lipschitz bound of *Density* for clipped coordinates confines any change of indicator to a value band of length $O(\delta)$, and (1) applies for sufficiently small $\delta$. Products over the independent other levels inherit the bound by telescoping.

# Contact within a level

Work in the rectangle $\mathcal B=[0.535,0.595]\times[0.278,0.345]$ of *Density*. At a winning value in $[L_b,C_*)$, every active candidate is a price $F_h(q,x)$, $5\le h\le12$, in the interior of this rectangle with nonzero gradient. We use the same letter for the price in different local coordinates when the arguments are specified. Call a contact at most quadratic if the difference of the two candidates restricted to a regular contour of either one has nonzero first or second derivative in a regular curve parameter. This property is invariant under smooth local changes of coordinates.

**Lemma.** For every pair of winning candidates in one level at these values, the contact is at most quadratic.

## Different grid points

First we prove a slope separation. Suppose the two points are $x<y=(2q)^m x$ with $m\ge1$ an integer, and $F_h(q,x)=F_j(q,y)$ is their common winning value. Then
$$
 F_{h,x}(q,x)>0,\qquad F_{j,x}(q,y)<0 .
 \tag{2}
$$
Here are the directed bounds used in the proof. Divide the $q$ range into 12 intervals of length $0.005$ and write $r_0$ for twice the left endpoint of the interval in use. There are numbers $l<p$ with $r_0 l>p$ such that every possible active price $F$ on the interval satisfies
$$
 \begin{aligned}
 F_x(q,l)&>0>F_x(q,p),\\
 F(q,l)&>F(q,r_0 l),\\
 F(q,p)&>F(q,p/r_0).
 \end{aligned} \tag{3}
$$
The last two tests are needed only when the argument on the right is in the vertical range of $\mathcal B$. Details of their certificate appear below.

If $x\ge l$, then $y\ge r_0 x\ge r_0 l>p$. For price $F_j$, the increment over the segment from $x$ to $y$ is negative. Indeed the segment starting at $x$ of length $(r_0-1)l$ has increment at most that from $l$ to $r_0 l$ by concavity, and any remaining part lies past $p$. Thus $F_j(q,y)<F_j(q,x)$, contradicting the win at $y$. If $y\le p$, then $x\le y/r_0\le p/r_0<l$. For price $F_h$, concavity gives
$$
 F_h(q,y)-F_h(q,y/r_0)
  =y\int_{1/r_0}^1 F_{h,x}(q,ty)\,dt
  \ \ge\ \frac{y}{p}\big(F_h(q,p)-F_h(q,p/r_0)\big)>0 .
$$
The portion from $x$ to $y/r_0$ is increasing as well, again contradicting the tie. Thus $x<l$ and $y>p$, proving (2).

Both prices are strictly concave in the coordinates $(\ln q,\ln x)$ with negative definite Hessian. In fact in these coordinates the Hessian of a price at its own grid point is
$$
 \operatorname{diag}(q,x)
 \left[\nabla^2 F+\operatorname{diag}(F_q/q,F_x/x)\right]
 \operatorname{diag}(q,x).
$$
By *Density* the original Hessian is bounded above by $-\tfrac12\mathrm{Id}$, and the two diagonal corrections are strictly below $1/2$ by the checker. Moving to the other grid point is an invertible affine map in these coordinates, since $\ln y=\ln x+m(\ln 2+\ln q)$.

Denote the two candidates in common coordinates by $f,g$. If their gradients are independent the contact is transverse. Otherwise $\nabla g=\lambda\nabla f$ with $\lambda<0$ by (2). Along a regular $f$ contour with tangent vector $v$ the second derivative of $g-f$ at the tie is
$$
 v^\top(\nabla^2 g-\lambda\nabla^2 f)v<0.
$$
This follows by eliminating the curve acceleration using the second derivative of the constant $f$. Interchanging the candidates gives the same conclusion.

## The same grid point

At one point only adjacent prices can tie for the win by *Density*. For such a pair,
$$
 F_{h+1}-F_h=2^{-h-1}x(1-q)R_h,\qquad
 R_h=\sum_{i=-h}^\infty q^i(e^{-x2^i}-\mathbf1_{i<0}).
$$
Since $R_{h,x}<0$ the equality locus is locally a smooth graph $x=X(q)$. Our second curvature certificate gives
$$
 \frac{d^2}{dq^2} F_h(q,X(q))<-1
 \qquad (5\le h\le11)
 \tag{4}
$$
at every such equality in the rectangle. Both prices agree along the graph. If the first derivative there is nonzero, the price contour crosses the graph transversely. Otherwise use local coordinates $(q,w)$ with $w=R_h$. Either price, denoted by $f$, has $f_q=0$ in these coordinates and $f_w\ne0$ by regularity. Its contour $w=W(q)$ therefore satisfies $W'=0$ and $W''=-f_{qq}/f_w\ne0$ at the contact. Multiplying $w$ by the smooth nonzero prefactor in the price difference preserves this order. This finishes the lemma. $\square$

# Uniform control of changes in the winning candidate

**Theorem.** With endpoint values as above, $f_b$ is Hölder continuous of exponent $1/2$ on the closed support and
$$
 0<\kappa_b\le\liminf_{\delta\downarrow0}
 \frac{\omega_b(\delta)}{\sqrt\delta}
 \le\limsup_{\delta\downarrow0}
 \frac{\omega_b(\delta)}{\sqrt\delta}<\infty .
 \tag{5}
$$

**Proof.** We first record an elementary length estimate. On a bounded interval, if a real function has first derivative of absolute value at least $c>0$ throughout, the set where its absolute value is at most $\eta$ has length at most $2\eta/c$. If instead the second derivative has absolute value at least $c$, the length is at most $4\sqrt{\eta/c}$. Indeed split into at most two monotone parts. On either one a change over distance $d$ is at least $cd^2/2$ in absolute value, and the value band has width $2\eta$. We apply this to smooth functions, with constants uniform over auxiliary parameters.

Fix a value $z_0$ in $(L_b,C_*)$. Use the chart construction of *Density*, (5), centered at points where $P=z_0$. In one such chart take a candidate $f$ from level $i$ and use coordinates
$$
 (s,w,\widehat{\mathbf v}),\qquad s=f,\qquad
 \widehat{\mathbf v}=(v_j)_{j\ne i}.
$$
Here $w$ parametrizes the contour in the $(u,v_i)$ plane. We may take $w$ to be one of those two variables because the gradient in that plane is nonzero. The inverse map for $(u,v_i)$ depends only on $(s,w)$. Use local lifts of the phases. Only candidates tying at the center are retained, as all others lose strictly in a neighborhood.

For a competitor $g$ from the same level, the function $g-s$ in these coordinates has either first or second $w$ derivative nonzero at the center, by the contact lemma. The relevant derivative stays bounded away from zero throughout a small box. For a scale boundary through the center the same assertion holds for $u-1$ or $u-b$. Indeed $u$ is a regular function of $q$, and if $q$ is stationary on the price contour then $F_x=0$, $F_q\ne0$. Parametrizing the contour by $x$ gives $q''=-F_{xx}/F_q\ne0$. This order is unchanged in any regular contour parameter. A boundary away from the center needs no test after shrinking.

Use boxes small enough for these properties simultaneously, taking a common smaller neighborhood for all choices of winning candidate in the chart. The compactly supported weights of a smooth partition of unity may then be placed inside these neighborhoods. For each candidate its weight times the smooth density and Jacobian is extended by zero in its own coordinate box. Finitely many charts cover the preimage of a band around $z_0$ by compactness.

Compare the two slice integrals for $s,s'$ in a sufficiently small band, with $|s-s'|\le\delta$. On any one coordinate box the smooth compactly supported factor varies by $O(\delta)$, so it suffices to bound the measure of the set where the assignment indicator changes. The fixed tie-breaking rule has no effect on the estimates. For same-level comparisons or scale boundaries a switch requires a test function of absolute value $O(\delta)$ at $s$, by bounded first derivatives in $s$. By the length estimate this occupies $O(\sqrt\delta)$ in $w$, uniformly in the other variables.

After the scale tests, consider inputs valid at both scales. A change in whether $f$ beats a competing level $j$ requires that $P_j(u(s,w),v_j)$ be within $O(\delta)$ of $s$. This follows from the Lipschitz bound for $P_j$ and $|u(s,w)-u(s',w)|=O(\delta)$. For fixed $w$ the coordinate $v_j$ is free, so (1) bounds its measure by $O(\sqrt\delta)$. This argument uses the maximum of all points on level $j$, and equalities can be included in the band. All tests can be made on slightly larger boxes containing the supports, so chart edges introduce no discontinuity of the smooth factor. Taking a finite union covers simultaneous switches, including multiple tied prices or levels. Fubini and summation over the partition give the local Hölder bound for the density.

At $L_b$ and $C_*$ use the convergent expansions (6) and bounds (7) of *Density*. The first nonconstant exponent at the lower endpoint is two. At the upper endpoint it is at least one if present, with no logarithmic factor at exponent one. Differentiating the convergent series on either punctured side therefore gives bounded first derivatives up to the endpoints. This gives local Lipschitz bounds there. Finally a finite cover of the closed support has a positive Lebesgue number, giving a common Hölder bound for all sufficiently short pairs. Boundedness handles the remaining pairs. Together with the lower bound this proves (5). $\square$

# The normalized modulus has a limit

At an interior point $z$ the convergent expansions of *Density* can now be written
$$
 f_b(z\pm t)=f_b(z)+A_\pm(z)\sqrt t+R_\pm(t).
$$
In fact no nonconstant term with exponent below $1/2$ can occur, and at exponent $1/2$ the polynomial in $\ln t$ must be constant. Either violation would contradict (5) after collecting terms of like degree. All remaining nonconstant exponents exceed $1/2$. In particular $R_\pm(t)=o(\sqrt t)$ and $R_\pm'(t)=o(t^{-1/2})$ by convergence in fractional powers with finitely many logarithms. The argument does not exclude logarithms at higher orders.

Let $S_b$ be the finite set of interior nonanalytic points. For real $a,d$ set
$$
 N(a,d)=
 \begin{cases}
 \sqrt{a^2+d^2},&ad<0,\\
 \max(|a|,|d|),&ad\ge0.
 \end{cases}
$$
Then
$$
 \lim_{\delta\downarrow0}\frac{\omega_b(\delta)}{\sqrt\delta}
   =\max_{z\in S_b}N(A_-(z),A_+(z)).
 \tag{6}
$$

**Proof.** The model on each side of $z$ is a constant plus a multiple of the square root of the distance. For pairs on the same side use $|\sqrt s-\sqrt t|\le\sqrt{|s-t|}$. On opposite sides, if the coefficients have the same sign, using the larger absolute coefficient against the center is optimal. For opposite signs the maximum of $|a|\sqrt s+|d|\sqrt t$ with $s+t\le\delta$ is $\sqrt{a^2+d^2}\sqrt\delta$, attained by splitting the distance in proportion to $a^2,d^2$. This proves both the model formula and a lower bound for (6) by the remainder estimates.

For the upper bound take a sequence of maximizing pairs with $\delta\downarrow0$ and a common subsequential limit in the compact support. At a regular point or endpoint local Lipschitz continuity makes the normalized difference tend to zero. Near an interior singularity, for every $\epsilon>0$ we have $|R_\pm'(t)|\le\epsilon/\sqrt t$ for all sufficiently small $t>0$. Integration bounds the normalized remainder difference by $2\epsilon$ on one side or $2\sqrt2\epsilon$ across the center. Letting $\epsilon$ decrease to zero proves (6). $\square$

The known price transition contributes $N=\kappa_b$. The quadratic overlap at $z^\dagger$ for ratio two contributes zero by *Regularity*. Formula (6) does not evaluate the other coefficients or decide whether the known transition attains the maximum.

# Reproducible checks

Run with Python 3.10 or later, assertions enabled, in the directory of the preceding certificates.

    python3 verify_density.py | diff - density-checks.txt
    python3 verify_modulus.py | diff - modulus-checks.txt

The checker uses the outward-rounded arithmetic and derivative tails of *Density*. Here are the details for the three tests.

1. On each interval $[q_0,q_0+0.005]$ find the first $H$ from 5 through 12 with $R_H(q_0+0.005,0.278)<0$. Monotonicity of the residual in each argument excludes larger indices everywhere in this strip. Use $p=0.317$ and set $l$ to $0.3085,0.305,0.304,0.303$ for $H=6,7,8,9$ respectively and $0.300$ otherwise. For (3) use $r_0=2q_0$ and evaluate at the central $q$. Enclose the variation of a vertical derivative by $0.0025\sup|F_{qx}|$ over the strip at this height. For a difference of values at heights $x,y$ the error is bounded by $0.0025|x-y|\sup|F_{qx}|$ over the intervening rectangle, by integrating the mixed derivative twice. There are 102 derivative tests and 46 chord tests.
2. On the 12 by 14 boxes of *Density* with sides at most $0.005$, verify $2F_q<q$ and $2F_x<x$ for all eight prices. These 1,344 pairs of bounds give strict concavity in the logarithmic coordinates.
3. Tile $\mathcal B$ by 30 by 34 boxes of sides at most $0.002$. For each $5\le h\le11$ keep every box whose enclosure of $R_h$ contains zero. For $R=R_h$ use $X'=R_q/(-R_x)$ and $X''=(R_{qq}+2R_{qx}X'+R_{xx}(X')^2)/(-R_x)$. The checker verifies (4) by substituting in $F_{qq}+2F_{qx}X'+F_{xx}(X')^2+F_xX''$. The counts for successive indices are $50,54,37,24,15,8,2$, totaling 190. The omitted series terms satisfy the same derivative majorants as in *Density*.

# Scope

These statements concern the original recursion in the iterated limit of *Distribution*. At each fixed multiplier $\beta$ take the critical field limit first. Then let $N\to\infty$ with $t=\ln(\beta A/p)=\lambda_0 b^N U$ and density $1/(u\ln b)$ for $U$ on $[1,b]$. Only then take the modulus at small distances. There is no simultaneous growth estimate for the multiplier and field degree, or density convergence claim at finite $N$. The adjustable recursion has a point mass at $C_*$ in the corresponding limit. Extending the densities by zero outside the closed supports would destroy continuity at $C_*$.

As in *Critical*, independent sampling of accepted spaces at fixed multiplier with zero offsets on the fixed curve gives vanishing mean absolute scaled error for each prescribed profile. A proportion tending to one of ordered tuples have distinct members and vanishing error. The logarithmic scale law gives no distribution for exceptional selections. Each step has at least $2^{n^2/4-O(n^{1.96})}$ accepted choices. Every sibling extends its parent, contains the common seed, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and the sampling construction takes $d=0=o(a_{\rm in})$.

For arbitrary offsets and nonzero $b_*,c$ the conclusions of *Conditioned* hold in each sibling. Intersect the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/c^2)$. An empty intersection gives the unit by degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are exactly the pullbacks of affine forms vanishing on compatible labels, and the iterative Boolean degree for a reduced basis is $\Omega((n/\log n)^{1/3})$ in every binary basis and monomial order. Independent mathematical review is pending.
