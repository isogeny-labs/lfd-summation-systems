# Two criteria for unique minima

Use $I(\rho)=1-\rho+\rho\ln\rho$ and the optimization of *Recursion*,
$$
 L_b=\min_{1\le u\le b} E_b(u),\qquad
 E_b(u)=\max\left(C_{\rm mid},\sup_{I(\rho)=ub^{-i}} h(\rho)\right),
 \qquad
 h(\rho)=\min_{y>0}\max_{n\in\mathbb Z}G(\rho/2,y\rho^n).
$$
Here $i$ is integral, $0<\rho<2$, and the phase represented by $y$ is $\ln y/\ln\rho$ modulo one. The endpoints $1,b$ in slow scale are identified. We give two criteria that reduce uniqueness on the two circles to strict inequalities on ordinary intervals.

## The grid phase

Fix $\rho>1$ and $q=\rho/2$. Suppose
$$
 G(q,y)=G(q,\rho y)=V,\qquad
 G(q,y\rho^n)<V\quad(n\notin\{0,1\}).
$$
If $G(q,x)>V$ on $(y,\rho y)$, the given phase uniquely minimizes the grid maximum, with value $V$. Indeed every different grid contains a representative in this open interval.

For the strict inequality it suffices to choose prices $F_j,F_k$ from (2) of *Endpoints* attaining equality at the left and right endpoints respectively and a point $z\in(y,\rho y)$ at which both exceed $V$. Require concavity in $x$ for $F_j$ on $[y,z]$ and for $F_k$ on $[z,\rho y]$. The two chords give the result, even when the maximizing price changes in the interior. More generally a finite chain of such chords suffices.

Suppose the two endpoint groups are strictly partial at their respective prices and $G_x(q,y)>0>G_x(q,\rho y)$. The smooth equation $G(q,y)=G(q,\rho y)$ then determines $y$ locally as a function of $\rho$. Whenever the grid criterion holds throughout this neighborhood, the derivative of $h$ can be evaluated without differentiating an extremum over phases. Set
$$
 f(\rho,y)=F_j(\rho/2,y),\qquad g(\rho,y)=F_k(\rho/2,\rho y).
$$
By implicit differentiation,
$$
 h'(\rho)=\frac{f_y g_\rho-g_y f_\rho}{f_y-g_y}.
$$
Here $g_\rho$ includes $y(F_k)_x$ from the changing grid spacing.

## The slow scale

Suppose $1<r<s<2$, $I(s)=bI(r)$ and
$$
 h(r)=h(s)=V,\qquad h(\rho)>V\quad(r<\rho<s).
$$
Let $u_0$ be the representative of $I(r)b^{\mathbb Z}$ in $[1,b)$. Assume $C_{\rm mid}<V$ and that every other root at $u_0$ has value uniformly below $V$. Then $L_b=V$ and only $u_0$ minimizes on the slow circle. At $u_0$ the two specified roots occur at consecutive indices. For any other $u$, choose the largest $i$ with $ub^{-i}\ge I(r)$. Equality would give $u=u_0$ on the circle, so $I(r)<ub^{-i}<I(s)$. The corresponding positive root lies strictly between $r$ and $s$, proving $E_b(u)>V$. Thus a lower certificate only needs the open band between the two active roots. It does not need to locate all local extrema of $h$.

# The two minimizing scales

**Theorem.** For each ratio $b=2,4$ there is a unique minimizing slow scale $u_b$ in $[1,b)$. The following decimal centers give strict bounds $|u_b-u^0|<10^{-13}$ and $|L_b-V^0|<10^{-14}$.

| $b$ | $u^0$ | $V^0$ |
|---:|---:|---:|
| 2 | 1.22274178107907726 | 0.21715063413839743758 |
| 4 | 3.18648384375256814 | 0.21689642181962552176 |

Exactly two roots attain the outer maximum at each minimizing scale. Both are above one. Write $r$ for the smaller and $s$ for the larger, so $I(r)=u_b b^{-i}$ and $I(s)=u_b b^{-(i-1)}$. The smaller root has strictly increasing value as a function of $u$ near $u_b$, and the larger has strictly decreasing value. Each of the four active roots has a unique minimizing grid modulo translation by an integer in the exponent. On that grid precisely the two neighboring points $y,\rho y$ attain the maximum.

The table gives the minimizing phase $v=\ln y/\ln\rho\bmod 1$ to absolute error less than $10^{-11}$. The last two columns give the **strictly partial** replacement groups at the lower and upper grid points respectively. All earlier replacement groups fill completely and all later ones receive zero.

| Ratio | Root | Level | Phase center | At $y$ | At $\rho y$ |
|---:|:---:|---:|---:|---:|---:|
| 2 | $r$ | 8 | 0.278062604598 | 6 | 5 |
| 2 | $s$ | 7 | 0.609756543015 | 7 | 6 |
| 4 | $r$ | 5 | 0.514722470413 | 5 | 5 |
| 4 | $s$ | 4 | 0.624602651426 | 9 | 6 |

These claims concern the optimization of *Recursion*. In particular they identify the active phases. They do not require unique phase choices for the inactive levels.

## The interval data

The proof uses the rational centers below. Both the actual $\rho$ and the actual $y$ at the optimum are within $10^{-14}$ of the displayed coordinates.

| $b$ | Level | $\rho^0$ | $y^0$ |
|---:|---:|---:|---:|
| 2 | 8 | 1.0993172330364898066367 | 0.2998025410541764314984 |
| 2 | 7 | 1.1413709031987576336511 | 0.2889005679992890799375 |
| 4 | 5 | 1.0799203917677072656215 | 0.3040322193326326917376 |
| 4 | 4 | 1.1618762965457307097168 | 0.2846164617896573432442 |

In each row put $\epsilon=5\cdot10^{-6}$ and take the closed box of coordinate radii $\epsilon$ about $(\rho^0,y^0)$. Use the price indices $j,k$ in the last two columns of the phase table and the functions $f,g$ of Section 1. The directed certificate proves the following on the entire box.

1. Groups $j,k$ are strictly partial at the respective points $y,\rho y$, so the actual values are $f,g$. We have $0<f_y<1$, $g_y<0$, $f_y-g_y>0.03$ and $2|f_\rho-g_\rho|<f_y-g_y$.
2. The slope expression of Section 1 lies in $(0.005,0.025)$ in each smaller-root box and in $(-0.025,-0.005)$ in each larger-root box.
3. At the rational center, $|f-g|<10^{-21}$ and $|f-V^0|<10^{-20}$. Throughout the box $f>V^0-0.00005$. Every grid point except $y,\rho y$ has value strictly below $V^0-0.00005$.
4. The fixed point $z=y^0(1+\rho^0)/2$ lies strictly between $y$ and $\rho y$. Both $F_j(\rho/2,z)$ and $F_k(\rho/2,z)$ are strictly greater than $f(\rho,y)$. The two prices are concave in $x$ on the required intervals.

Indeed at $\rho^0$ the first and third tests give a unique tie within $10^{-19}$ of $y^0$ by the intermediate value theorem. The implicit derivative of the tie coordinate has magnitude $|f_\rho-g_\rho|/(f_y-g_y)<1/2$. The tie therefore extends to the full root interval. It cannot reach a horizontal boundary of the box, and at any interior continuation endpoint the nonzero derivative in $y$ gives further continuation. Strict monotonicity in $y$ excludes a second tie inside the box.

The two-chord argument now gives the unique minimizing phase at every root in this interval and identifies $h$ with the smooth tie value. In particular
$$
 |h(\rho^0)-V^0|<2\cdot10^{-19}.
$$
The second test is consequently a bound on the actual derivative of $h$, including the change of the optimal anchor.

## Crossing the two levels

Set $u_\pm=u^0\pm10^{-13}$. For every row of level $a$, exact rational bounds give
$$
 \begin{aligned}
 I(\rho^0-10^{-14})&<u_- b^{-a}<I(\rho^0-10^{-16}),\\
 I(\rho^0+10^{-16})&<u_+ b^{-a}<I(\rho^0+10^{-14}).
 \end{aligned}
$$
These are checked using the alternating series for $I(1+w)$ of *Endpoints*, through degrees 39 and 40. Since $I'(\rho)=\ln\rho>0$ on the relevant range, both roots increase with $u$. At $u_-$ the smaller root's tie value is below $V^0$ and the larger root's is above it. Indeed the change in either value from its center exceeds $0.005\cdot10^{-16}$, larger than the center error. At $u_+$ the signs reverse. The opposite strict derivatives prove existence and uniqueness of a crossing throughout this interval. Call its scale $u_b$ and the two roots $r,s$.

The common value $V$ differs from $V^0$ by at most $2\cdot10^{-19}+0.025\cdot10^{-14}<10^{-14}$. The bound on the anchor derivative gives the stated accuracy of $y^0$ as well. Evaluating $\ln y/\ln\rho$ on the coordinate boxes of radius $10^{-14}$ gives the phase intervals in the theorem. The integer parts before reduction, in table order, are $-13,-10,-16,-9$.

## The entire open interval between the roots

Write $r^0,s^0$ for the centers. The slope bounds already give $h(\rho)>V$ on $(r,r^0+\epsilon]$ and $[s^0-\epsilon,s)$. The checker proves the stronger inequality $h(\rho)>V^0+10^{-14}$ on $[r^0+\epsilon,s^0-\epsilon]$. We give details of this global step because testing only the crossing would leave open other minimizing scales.

Every grid contains a point $y$ in $[0.30,0.30\rho]$. Cover the middle interval in $\rho$ times $[0.30,0.30(s^0-\epsilon)]$ by closed rectangles. On each test the three grid representatives $y,y/\rho,y\rho$ using the product interval rule of *Endpoints*. For each candidate take a rectangular enclosure in $(q,x)$, $q=\rho/2$. Skip that candidate if the enclosure leaves
$$
 [0.539,0.582]\times[0.260,0.380].
$$
Accept the rectangle if one candidate has a common price index in $\{4,\ldots,9\}$ whose values at all four corners exceed $V^0+10^{-14}$. The price is a lower bound for $G$ even at group transitions or with slack budget. The prices are separately concave on this larger domain by the certificate below, so the corner test suffices. Otherwise bisect both axes and require success on all four children. Including parents, the checks take 153 rectangles for ratio two and 185 for ratio four. The maximum depth is 14 in each. This proves the strict inequality on the full open band.

## Remaining levels and edges

The exterior certificate from *Endpoints* gives $G(\rho/2,x)<0.21688$ outside $1.05<\rho<1.22$, uniformly in $x$. This also covers the central baseline, all roots below one and the limiting edges. For every $u$ in $[u_-,u_+]$ the only possible levels within this strip are 6 through 9 for ratio two and 4 through 5 for ratio four. At the index before each indicated list the rate $ub^{-a}$ exceeds $I(1.22)$ even at $u_-$, and at the index after the list it is below $I(1.05)$ even at $u_+$. Monotonicity of the rates in the level covers infinitely many indices.

For ratio two the two inactive levels need an additional upper bound. The roots at levels 6 and 9 lie respectively within $10^{-10}$ of $1.20174528792928$ and $1.06990258806158$ for the full scale bracket. Both enclosures use the same rational rate comparisons. Take the respective grid anchors $0.33265$ and $0.30522$. Checking all grid points as described below gives strict upper bounds below $V^0-10^{-14}$, sufficient since $h$ takes a minimum over grids. All inactive levels therefore have a uniform strict margin. The two active root values determine $E_b$ locally and have derivatives of opposite sign with respect to $u$, since $d\rho/du=b^{-a}/\ln\rho$.

Now $I(s)=bI(r)$ and $h(r)=h(s)=V$, with strict improvement throughout the open band and all other levels at $u_b$ strictly lower. The slow scale criterion proves the theorem. $\square$

# Reproducing the certificates

Run with Python 3.10 or newer and assertions enabled, in the directory with the checkers for *Endpoints*, *Maximizer*, *Switches* and *Large Pool*.

    python3 verify_minima.py | diff - minima-checks.txt

All certificates use exact rational comparisons or directed integer bounds. In particular the decimal centers are inputs to inequalities, not assumed solutions.

* For the smooth prices we use the $2^{-240}$ interval operations and exponential bounds of *Maximizer* on the enlarged domain above. The derivative tails are bounded as in *Endpoints* since $x\ge0.26$, $q<1$ and the omitted indices start at ten. The two pure second derivatives for six prices are tested on four subrectangles split at $q=0.561$ and $x=0.320$.
* The normalized budget left after group $h$ is the sum of $q^i(e^{-x2^i}-\mathbf1_{i<0})$ over $i\ge-h$. The same tail bound applies. Strict positivity after group $h-1$ and negativity after $h$ give the partial group test. For group nine the extra term uses the exponential at index $-8$ evaluated with $x/2$, multiplying the corresponding power of $q$ by $1/q$. The exponential ladder remains valid there since it starts with the bounds $1-z\le e^{-z}\le1-z+z^2$ for nonnegative $z$. For phase reduction we use the logarithm bounds of *Switches* on $4y$, $2$ and $\rho$.
* For the upper grid checks, enclose $q$ in half the root interval. Start at the anchor interval and multiply or divide by the root interval, rounding outwards in units of $2^{-96}$. Only exponents zero and one are omitted on active grids, none on inactive grids. Test the upper bound from *Large Pool* on the resulting rectangles intersected with $2^{-15}\le x\le4$. The tails give $G<0.2$ beyond this range. Since $\rho>1$, each direction ends when the full next interval lies past the corresponding boundary. This gives 123, 87, 151 and 76 other grid points on the four active grids and 64 and 175 on the inactive grids. The global exterior cover checks 21,725 boxes including parents.

# Scope

The results apply to the endpoint formula for the original field recursion, with $b=2^{1+\tau}$ at trace class $\tau$. As in *Recursion*, the critical limit at fixed pool multiplier $\beta$ precedes the limit $\ln(\beta A/p)\to\infty$, with $A=\sqrt2\varphi(w_0)$ and $p=1-\Phi(w_0)$ for fixed finite standardized offset $w_0$. No simultaneous growth estimate is asserted. The minimizing scales and phases describe a limiting optimization. Simultaneous approximation in *Recursion* supplies sequences approaching them. Exact coincidence of all phases at a finite multiplier is not required. On adjustable towers the normalized worst gap has a single limiting constant.

The underlying settings have $k\sim n/a$, $a\to\infty$, $a\le\lfloor n^{0.03}\rfloor$ and target mask parameter $d=0$. The common seed gives at least $2^{n^2/4-O(n^{1.96})}$ accepted choices. Every sibling extends the preceding space, preserves the prescribed unrestricted solution orbit and may be the next parent. The critical profile holds in mean absolute error for typical independent selected tuples. A fraction tending to one of ordered tuples have distinct members and vanishing scaled approximation error. Arbitrary exceptional tuples are outside this conclusion.

Every sibling has the degree dichotomy of *Conditioned*. For arbitrary offsets and nonzero coefficients $b_*,c$ intersect the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/c^2)$. An empty intersection gives the unit through degree $2(a+1)+1$. Otherwise the affine consequences through the earlier cap are exactly the pullbacks of affine forms vanishing on the compatible labels, and the iterative Boolean degree for a reduced basis is $\Omega((n/\log n)^{1/3})$ in every binary basis and monomial order. Sampling uses zero offsets and the fixed curve. The proof and its mathematical dependencies await independent review.
