# The full singularity list

Let $f_b$ be the continuous density of the original limiting law of *Distribution* on $[L_b,C_*]$. At an endpoint we ask for a real analytic extension of the interior germ. At an interior point we require a single analytic germ for both sides.

**Theorem.** The ratio-two density has exactly **20** interior failures of real analyticity and the ratio-four density has exactly **19**. Both endpoints admit analytic extension for both laws. All interior failures are in the following disjoint lists.

| Source | Ratio two | Ratio four | First power | Local regularity |
|:--|--:|--:|:--:|:--|
| *Constants*, tangencies | 5 | 6 | $1/2$ | $C^{0,1/2}$ |
| *Corners*, derivative jumps | 4 | 6 | $1$ | $C^{0,1}$ |
| *Derivative Modulus*, switch and peak | 6 | 4 | $3/2$ | $C^{1,1/2}$ |
| Two switches, table below | 5 | 3 | $2$ | $C^{1,1}$ |

The Hölder exponents $1/2$ are optimal. At powers one and two the first and second derivatives, respectively, have distinct finite one-sided values. There are no further failures at which more derivatives agree.

## Reading the lists

Write $t=z-c$, $t_+=\max(t,0)$. After subtracting a polynomial the first nonanalytic term is $a(\sigma t)_+^\gamma$, with error $o(|t|^\gamma)$ and $\sigma=\pm1$. The polynomial uses the common lower-order derivatives, plus the left coefficient at the indicated order for integer $\gamma$. Use the following conventions to recover every signed coefficient.

* Use $A_{b,-}(c)$ of *Constants* for $\sigma=-1$ and $\gamma=1/2$.
* Use $J_b(c)$ of *Corners* for $\sigma=+1$ and $\gamma=1$. These jump centers are disjoint from the square-root centers, so the earlier subtractions are analytic there.
* Use **only the second table** of *Derivative Modulus* for $\gamma=3/2$, with its side $\sigma$ and $a=2\sigma a_{b,\sigma}(c)/3$. Its first table refines the already listed tangencies. The corrections to the original density are locally analytic at every center in its second table.
* Use $J/2$ in the new table for $\sigma=+1$ and $\gamma=2$, with $J=f_b''(c+)-f_b''(c-)$.

The companion file `analyticity-checks.txt` lists the centers in increasing order for each ratio with exact rational error radii, exponents, sides and coefficients. The radii come from directed bounds in the cited tables and the new check below. Each location interval has width below $10^{-8}$ and each signed coefficient interval has width below $10^{-3}$ times its minimum absolute value.

## Additional interior locations

P$h$ means the exact fill tying prices $h,h+1$ at one grid point. G$hj$ means price $h$ at $x$ ties price $j$ at $2qx$. The two columns of labels are in order of increasing rate. Their rate ratio is $b$. The location errors below are less than $10^{-12}$. The errors in $J$ are below two except for the higher G65 and P7 crossing, where the error is below 6000.

| $b$ | First | Second | $c$ | $J$ |
|--:|:--|:--|--:|--:|
| 2 | G65 | P7 | 0.217178479328 | $-790456807$ |
| 2 | P5 | G76 | 0.217181840418 | $-139346514974$ |
| 2 | G65 | P6 | 0.217230542467 | $-121419726113$ |
| 2 | G65 | P7 | 0.217238235356 | $-194295650711746$ |
| 2 | P5 | P6 | 0.217355534634 | $-264231319549$ |
| 4 | G55 | P6 | 0.216942612796 | $-5069122699$ |
| 4 | G55 | P7 | 0.217006291714 | $-15510505830$ |
| 4 | G55 | P8 | 0.217007819221 | $-6351512821$ |

In particular G65 and P7 meet twice for ratio two. The higher crossing lies between the G65 switch and peak at $0.217238174698$ and the G65 tangency at $0.2172383354622$. Their leading powers are $3/2$, $2$ and $1/2$ in increasing order of location.

# Crossing of two switches on different levels

Use a common scale coordinate $q$ at the smaller rate $I(2q)$, with $I(r)=1-r+r\ln r$. A second level has rate $b^k I(2q)$ for a positive integer $k$. Express both switch heights $M_1,M_2$ as functions of $q$, including this rate change in all derivatives. Let
$$
 M_1(q_0)=M_2(q_0)=c,\qquad A_i=M_i'(q_0).
$$
Consider an interior height and assume each switch is a two-way tie with nonzero vertical derivatives and with $A_1 A_2(A_1-A_2)\ne0$. Assume the remaining levels have analytic conditional probabilities near the crossing, with product $B(q,z)$. Write $C_i$ for the signed phase coefficient in (4) of *Derivative Modulus* at the corresponding tie, evaluated in its own grid coordinates. The common scale density is $\lambda_b(q)=2\ln(2q)/(I(2q)\ln b)$.

**Proposition.** The interaction of the two selected arcs contributes
$$
 J=\lambda_b(q_0) B(q_0,c) C_1 C_2
     |A_1 A_2|\,|1/A_1-1/A_2|^3 \tag{1}
$$
to the right limit of $f_b''$ minus the left limit. Locally the density contribution is analytic plus $(z-c)_+^2$ times an analytic factor with value $J/2$ at $c$. When $B(q_0,c)>0$ this contribution is $C^{1,1}$ and fails to be twice differentiable at $c$.

**Proof.** Expand the product of the two phase lengths using the switch correction in *Derivative Modulus*. Terms with at most one switch correction integrate analytically in $z$ on a fixed short scale interval about $q_0$, since the individual moving cuts $l_i(z)=M_i^{-1}(z)$ are analytic. The double correction is the integral of
$$
 \lambda_b(q) B(q,z) \prod_{i=1}^2 (M_i(q)-z)_+ C_i(q,M_i(q)-z)
$$
where the two phase factors extend analytically. Factor $M_i(q)-z$ as $(q-l_i(z))$ times an analytic unit with value $A_i$. After extracting its absolute value, orient the positive part toward increasing $q$ by $(l_i-q)_+=(q-l_i)_+-(q-l_i)$. All extra terms have at most one moving cut and again integrate analytically. Thus we are reduced to the integral of
$$
 W(q,z)(q-l_1(z))_+(q-l_2(z))_+,\qquad
 W(q_0,c)=\lambda_b(q_0) B(q_0,c) C_1 C_2 |A_1 A_2|.
$$

Order the labels so $l_2'(c)>l_1'(c)$. The left germ integrates the ordinary product from $l_1$ to the fixed upper endpoint. The right germ starts at $l_2$. Subtract the analytic continuation of the left germ from the right and set $q=l_1+t(l_2-l_1)$. The result for the distribution function is
$$
 (l_2-l_1)^3\int_0^1 W(l_1+t(l_2-l_1),z)t(1-t)\,dt .
$$
The integral is analytic and equals $W(q_0,c)/6$ at the crossing. Since $l_i'(c)=1/A_i$, differentiation proves (1). $\square$

# Why there are no other singularities

The main point is to test independence of the active gradients in the **joint scale and phase variables**. This also deals with collisions that might appear to matter if every change of a phase endpoint were counted separately.

## From smoothness to analyticity

At an interior height $c$ it suffices to prove that the distribution function is $C^\infty$ near $c$. Indeed by *Expansions* the density on each side is analytic in $\sqrt{|z-c|}$. If there were a first nonintegral exponent, differentiating just beyond it on that side would contradict smoothness. The two remaining ordinary power series have matching derivatives of every order, hence agree as analytic germs. This step uses convergence. Smooth dependence alone would not imply analyticity in general.

By *Density* only finitely many levels, prices and translates are relevant near $c$. Take local coordinates consisting of the logarithmic scale $s$ and one phase $v_i$ for each such level. Boundary identifications of phase circles simply translate the grid index. The scale endpoints are identified by shifting the level indices. Equivalently integrate over a shifted fundamental domain, adjoining any missing inactive phases of total mass one. This is legitimate because the product of the conditional probabilities at all geometric rates is periodic in logarithmic scale. No artificial end of a block can contribute an active constraint.

At a boundary point of the event that all values are at most $c$, only the winning candidates equal to $c$ need be retained locally, since every strict inequality persists. These candidates are analytic in the interior strip of *Density*. Write their functions as $P_{ij}(s,v_i)$, with $j$ indexing the hits of level $i$ at its given phase. If all active differentials are linearly independent, include the $P_{ij}$ as coordinates in a local diffeomorphism. With a compactly supported smooth cutoff in this chart the sublevel integral is smooth in $z$ near $c$. For example, subtract $z$ in each of these coordinates and integrate over a fixed orthant against a translated smooth weight. A finite smooth partition on the compact parameter space, including the locally constant regions, gives smoothness if independence holds everywhere on the boundary.

## Testing independence

For a single hit on level $i$, a nonzero phase derivative gives a pivot unique to that level. A zero phase derivative is a vertical maximum, with nonzero scale derivative below $C_*$ by *Density*. A tied pair on one level has independent gradients in $(s,v_i)$ unless its contours are tangent. An independent pair spans the entire two-dimensional dual space including $ds$. Three or more hits on one level are necessarily dependent. Consequently the only ways independence can fail are the following.

1. A single level has a tangency or a multiple tie of at least three hits.
2. Two different levels both need the scale direction. Each has a vertical maximum or a tied pair at its chosen phase.

Indeed all nonstationary single hits can first be eliminated by their individual phase coordinates. Among the remaining levels a single transverse pair or a single vertical maximum is independent. With two such levels, each spans $ds$, giving a dependence. The test concerns hits of the same maximum at a fixed tuple. Two different arcs of a single phase circle are alternatives and cannot create an additional dependence together.

The first case is exhausted by *Constants* and the triple cover of *Corners*. In the second case two peaks are covered by *Corners*, and a peak with a switch by *Derivative Modulus*. A peak tied with a simple hit on its own level is itself a transverse pair unless already in the first case. All remaining possibilities require two switches. The directed cover below includes all of their price choices, even before checking absence of a third winning hit. Its strict tests and height separations exclude any additional active coincidence. In particular no multiple-level event with three levels needing $ds$ is left over.

These lists only have to cover the height of a possible dependence. The earlier papers already prove the stated nonzero terms for the corresponding full densities. For each new interior crossing the cover and strict translate tests give just one pair of arcs up to relabeling, with all further levels strictly below threshold. Any other boundary hits there have independent gradients. Alternatively, separate the two conditional probabilities into the selected arc contributions and the other arcs. At the crossing a second nonsimple arc interacting with the other level would give another switch pair or a peak and switch at the same height, excluded by the lists. Thus (1) gives the full jump. The remaining terms are smooth by the coordinate argument, so cannot cancel it. The convergent side expansions then give the claimed local regularity. The same reasoning with the earlier nonzero coefficients proves sharpness for the first three rows of the classification. In particular no still higher power is the first obstruction anywhere.

## Endpoints

At the upper endpoint *Expansions* gives an ordinary one-sided analytic series by localization to the isolated sixth-price maximum and integration over an analytic disk chart. At $L_b$ the unique minimizing scale and the two unique active phases of *Minima* localize the probability to the crossing of two grid minima, by compactness as in *Distribution*. Remaining levels are strictly below. Near each active phase the accepted length is
$$
 (z-M_i(q))_+\,V_i(q,z)
$$
with $V_i$ analytic and positive, by the opposite slopes and analytic implicit endpoints. The two graphs meet with opposite nonzero scale derivatives. For $z>L_b$ close enough the product is integrated between two analytic cuts separating linearly in $z-L_b$. Rescaling this interval to $[0,1]$ gives a distribution function $(z-L_b)^3$ times an analytic factor of positive value at $L_b$. Differentiation proves analytic extendibility of the density from the interior.

With zero extension on the left, (1) gives $J=6c_b$ for the cubic coefficient $c_b$ of *Distribution*. In fact $C_i=w_i^*$ for each grid minimum, and changing from $q$ to the scale $u$ cancels the Jacobian in (1), giving exactly six times (4) there. The enclosures below independently give $|6c_2-96364395007|<2$ and $|6c_4-33452475060|<2$. These endpoint jumps of the zero extension do not enter the interior lists.

# Reproducing the directed cover

Use Python 3.10 or later with assertions enabled in the proof directory. The new script uses the previously certified tables, so rerun their checks when changing a dependency.

    python3 verify_constants.py | diff - constants-checks.txt
    python3 verify_corners.py | diff - corners-checks.txt
    python3 verify_derivative_modulus.py | diff - derivative-modulus-checks.txt
    python3 verify_analyticity.py | diff - analyticity-checks.txt

In the catalogue a colon separates two switches. A slash separates a switch, a rate exponent and a peak index in the notation of *Derivative Modulus*. Single labels use the conventions of *Constants* and *Corners*. The two radii are for the height and for the signed coefficient of the first nonanalytic term.

## All pairs of switches

Write $I(2p)=2^k I(2q)$, $p>q$. Since $I(1.19)<8I(1.07)$ we need only $k=1,2$. For $k=1$ use the cutoff $0.217150$ below $L_2$. For $k=2$ use $0.216896$ below both support minima. All candidates retained at $k=2$ have height below $L_2$, so only the ratio-four law can use them. For $k=1$ only ratio two has both levels. Thus the rate ratio of every surviving pair equals its law's ratio.

A search box contains $q$ and the two switch anchors $x,y$, with $p$ determined by $q$. Start with $0.535\le q\le0.595$ and $0.278\le x,y\le0.345$, restricting a grid anchor to at most $0.3085$ by *Modulus*. Use the four ordered choices of fill or grid at each end. By *Constants* an exact fill above cutoff has $5\le h\le8$, and only consecutive translated points with $5\le j\le h\le12$ can tie for a grid win.

Map the interval for $q$ to a bracket for $p$ using monotone endpoint comparisons as in *Derivative Modulus*. Discard cases outside the strip. For each anchor use the residual and price tests of that paper. A fill requires a residual interval containing zero. A grid pair requires both partiality sign tests allowing equality and overlap of its two price intervals. Each price interval uses a center value and an interval gradient times the displacement box. Only combinations whose height ranges overlap above cutoff survive. Halve all three coordinates unless every surviving combination is inside a listed neighborhood with matching indices. The neighborhood has radius $10^{-6}$ in all three coordinates around one of the thirteen rational centers in the script. The cover tests 12732 and 12660 boxes including parents for $k=1,2$ respectively.

## Uniqueness, existence and strict tests

Write $F,G$ for the two candidates at a switch, using the composite second price $F_j(q,2qx)$ at a grid tie. For a fill $F,G$ are the consecutive prices at $x$. The check verifies $F_x-G_x>0$ and uses
$$
 S=F_q-F_x(F_q-G_q)/(F_x-G_x)
$$
for the restricted slope. For the partner replace $(q,x)$ by $(p,y)$ and multiply its restricted slope by $p'=2^k\ln(2q)/\ln(2p)$.

For horizontal radius $r=10^{-6}$ the partner coordinate is enclosed to radius $4r$ about its supplied center by the two endpoint rate tests. The two slope intervals computed on the boxes are separated by more than $10^{-4}$. This proves uniqueness without assuming the switch graphs stay in the boxes between solutions. Indeed for two solutions apply the fundamental theorem of calculus on the joining segments in each coordinate pair. Subtracting the two candidate equations at the ends gives a relation for the displacement of each anchor. Eliminating it gives the same expression $S$ with segment-averaged partial derivatives, enclosed by the same interval. The ratio of the two horizontal displacements is an average of $p'$. The two height differences cannot agree unless both horizontal displacements vanish, which also forces both anchor displacements to vanish.

For existence set $r=10^{-17}$ with both anchor radii $20r$. On the lower and upper anchor faces the script verifies opposite signs of $F-G$ from the horizontal midpoint value and the horizontal derivative bound. Thus both switch graphs extend over the full narrow interval. At its center bracket $p$ within $10^{-23}$ and both anchors within $10^{-22}$. The resulting height discrepancy is smaller than $r$ times the lower derivative separation on the narrow box. The intermediate value theorem gives a crossing, and the narrow enclosures suffice for (1). All inversions use intervals excluding zero.

Grid pairs must be strictly partial at both points. Test every further translate up to shifts of magnitude three for strict loss, since $1.07^4\cdot0.278>0.345$. Three proposed pairs are hidden by a strictly higher translate, namely P6 with P7 at rate ratio two and P5 with P7 or P8 at rate ratio four. At every surviving pair the *Constants* vertical upper bounds at all remaining rates prove strict exclusion, so $B=1$ locally. The two grid-grid rows G65 with G76 and G55 with G96 are exactly the minima. Indeed the brackets of *Minima* lie in their respective uniqueness neighborhoods and specify the same two ties. The other eight rows are interior and distinct from all earlier centers in the corresponding law by strict separation of the stated height intervals. This completes the proof. $\square$

# Scope

These statements concern the original recursion under the iterated limit of *Distribution*. First take the field limit for every fixed multiplier $\beta$. Then sample $\ln(\beta A/p)=\lambda_0 b^N U$ with density $1/(u\ln b)$ on $[1,b]$ for $U$ and take $N\to\infty$. The classification concerns the resulting limiting densities. There is no density estimate at finite $N$ or simultaneous growth theorem for multiplier and field degree. The adjustable recursion has a point mass at $C_*$ in its corresponding limit.

At fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A proportion tending to one of ordered tuples have distinct members and vanishing error. These results do not describe the distribution of exceptional choices. Each step has at least $2^{n^2/4-O(n^{1.96})}$ accepted choices. Each sibling extends its parent, contains the common seed, preserves the prescribed unrestricted solution orbit and may be the next parent. The regime is $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

The degree statements of *Conditioned* apply to every sibling for arbitrary offsets and nonzero $b_*,c$. Intersect the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/c^2)$. An empty intersection gives the unit by degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are exactly the pullbacks of affine forms vanishing on compatible labels, and the iterative Boolean degree for a reduced basis is $\Omega((n/\log n)^{1/3})$ in every binary basis and monomial order. The proof and its dependencies await independent mathematical review.
