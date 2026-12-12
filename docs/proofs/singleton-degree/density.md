# Global regularity of the two limiting densities

Let $Y_b=P(U,\mathbf V)$ be the limiting law from *Distribution* for $b=2,4$, with cumulative distribution $D_b$ and support $[L_b,C_*]$. We use the ten clipped coordinates there, with clipping level $a=0.21688$, root strip $1.07<r<1.20$ and $|\ell|\le220$ for the grid points $x=r^{v_i-\ell}$. This retains the original maximum for every input. We regard the phases as points in $[0,1]$ and keep the interval endpoints, which have probability zero.

## Positivity without a choice of winning phase

**Proposition.** Every compact subinterval of $(L_b,C_*)$ has a constant $c>0$ such that
$$
 D_b(t)-D_b(s)\ge c(t-s)
$$
whenever $s<t$ lie in that subinterval. Consequently any continuous density on the interior must be strictly positive everywhere there, and a density is bounded below almost everywhere on each such compact interval.

**Proof.** First $P$ is Lipschitz on the input box. Indeed in the strip $q=r/2$ lies in $[0.535,0.600]$ and all grid arguments range over a compact subinterval of $(0,\infty)$. The price representation of *Distribution* gives $G=\sup_{h\ge1}F_h$, including the slack case by passage to the limit $F_\infty$. The functions $F_h$ have a common Lipschitz bound here. The nonnegative-index series for $L,D$ and their first derivatives converge uniformly by exponential decay. For the remaining terms,
$$
 C_j=(1-q)q^{-j}(1-e^{-x2^{-j}}),\qquad
 |C_j|+|\partial_q C_j|+|\partial_x C_j|
 \le C(j+1)(2q)^{-j}
$$
with a constant uniform on the compact set. The coefficients $2^{-j}-2^{-h}$ for $j<h$ are bounded by $2^{-j}$. These estimates bound both derivatives including the outside factor $x$. A supremum preserves the common Lipschitz bound. The root maps have bounded derivative since $I'(r)=\ln r$ stays positive on the strip, and the finitely many grid maps have bounded derivatives. Clipping matches the constant exterior value continuously at strip endpoints by *Distribution*. Splitting line segments at these finitely many boundaries proves the claim.

Let $K>0$ be a Lipschitz constant, and fix a closed interval $[c_0,c_1]$ in the interior of the support. Choose two interior inputs with values respectively below $c_0$ and above $c_1$, using continuity and full support. Join them by a segment. Translate that segment through a small transverse disk perpendicular to it, preserving both endpoint inequalities and containment in the input box. For each translate take the first occurrence of $t$ and the last occurrence of $s$ before it. Between those occurrences the values lie in $(s,t)$, and the distance is at least $(t-s)/K$. Fubini's theorem on this cylinder gives the assertion with $c$ the disk's transverse volume times the minimum input density $1/(b\ln b)$ divided by $K$. Absolute continuity from *Distribution* gives the almost everywhere statement by differentiation. $\square$

# A finite family of analytic functions

Use the rectangle
$$
 \mathcal B=[0.535,0.595]\times[0.278,0.345]
$$
in coordinates $(q,x)=(r/2,r^{v_i-\ell})$. The following directed inequalities are verified in the last section. On the domain of *Large Pool*,
$$
 G(q,x)\ge a\quad\Longrightarrow\quad
 (q,x)\in\operatorname{int}\mathcal B .
 \tag{1}
$$
On $\mathcal B$ the residuals $R_h$ of *Regularity* satisfy $R_3>0>R_{12}$. Hence the greedy rule always reaches the missing budget by the twelfth group here. The price formula is
$$
 F_h=(1-q)x\sum_{j=1-h}^\infty q^j(2^j-2^{-h})
              (e^{-x2^j}-\mathbf 1_{j<0}).
$$
Each price is at most $G$, with equality at the first group where the cumulative capacity reaches the budget. In particular $G=\max_{4\le h\le12}F_h$ on the rectangle. Slack allocations and later groups anywhere else cannot affect the clipped value by (1). The series are analytic in a neighborhood of the rectangle, by uniform convergence on compact complex neighborhoods with $\Re x>0$ and $q$ bounded away from zero.

For each of these nine prices the Hessian on $\mathcal B$ satisfies
$$
 \nabla^2 F_h\preceq-\tfrac12\mathrm{Id}.
 \tag{2}
$$
The fourth price stays below $a$. For each of the remaining prices except the sixth, any stationary point in the rectangle lies where another price is strictly larger. For the sixth, *Maximizer* gives the stationary point of value $C_*$, unique by (2). Finally, for $5\le h\le12$,
$$
 F_{h,x}(q,0.298)>0>F_{h,x}(q,0.318)
 \quad (0.535\le q\le0.595).
 \tag{3}
$$

**Finite reduction.** For each of the ten levels, use its root from *Distribution* only when $1.07\le r\le1.19$. For each allowed grid point inside $\mathcal B$ take all prices $5,\ldots,12$ and form their maximum together with $a$. The resulting maximum over levels is exactly $P$. This uses at most $10\cdot441\cdot8$ price evaluations. All phase dependences within a level use the same phase, so the rule includes repeated grid hits. Only at most three levels can matter at once by *Distribution*. The boundary values at the cuts are strictly below $a$ by (1).

# Ties on a prescribed level set

Fix $L_b<z<C_*$. Near a point with $P=z$ use local lifts of the phase circles. The maximum can be taken locally over just the analytic candidates attaining $z$ there. Indeed the list is finite, and entry or exit through a cut cannot change the winner locally. Lifts around phase zero simply relabel the grid indices by translation. Equivalently one can include one more index at each end in these charts, since *Distribution* excludes all such distant points. Each candidate $f$ is a price composed with
$$
 (u,v_i)\longmapsto(q,x),\quad
 I(2q)=ub^{-i},\qquad x=(2q)^{v_i-\ell}.
$$
This is a local analytic change of coordinates since $I'(2q)=\ln(2q)>0$ and $\partial_{v_i}x=x\ln(2q)>0$. The active stationary point test thus gives $\nabla f\ne0$ in the full input variables. Shrink the chart so that every retained candidate has nonvanishing gradient.

**Lemma.** On the smooth hypersurface $f=z$, the part where $P=f$ and another candidate ties for the maximum has surface measure zero. The same holds for intersection with the two scale boundaries.

**Proof.** Work in $(q,x)$ and the other nine phases. First consider the price $F_h$ defining $f$. Its level set at $z$ in $\mathcal B$ is a single connected compact analytic curve with nonvanishing gradient. Indeed the active point is regular, so there are larger values nearby. By (1) the boundary of the rectangle lies strictly below $z$. Strong concavity then gives a unique interior maximum of this price, and the level has a unique point on every ray from that maximum. The radial derivative is strictly negative there, giving an analytic parametrization over the circle. This argument uses the entire price level, including portions where the price does not win. At each fixed $q$ there are at most two points by strict vertical concavity. In particular the scale boundaries contribute zero surface measure.

At the same grid point two different active prices require an exact fill. In fact
$$
 F_{j+1}-F_j=2^{-j-1}x(1-q)R_j,\qquad
 R_j=\sum_{k=-j}^\infty q^k(e^{-x2^k}-\mathbf 1_{k<0}).
$$
The residuals decrease strictly with $j$, so a maximizing tie requires $R_j=0$ for the adjacent pair. This analytic function cannot vanish identically on the curve. It decreases strictly with $x$ and the vertical line through the price maximum cuts the curve in two distinct points. Its zeros on the compact analytic curve are therefore finite.

For two distinct grid points take the smaller as $x$ and write the larger as $y=(2q)^m x$ with integer $m\ge1$. Suppose initially that $f$ corresponds to the smaller point. A tie with price $F_j$ at the larger requires
$$
 F_j(q,(2q)^m x)=z
 \tag{4}
$$
on the price curve of $f$. This condition is analytic on the entire curve. If it holds identically, (1) and $F_j\le G$ force all image points into the interior of $\mathcal B$. At a point with extremal $q$ the tangent is vertical. There $F_{h,x}=0$ and differentiation of (4) along the vertical tangent gives $F_{j,x}(q,y)=0$ as well. Both coordinates would lie strictly between $0.298$ and $0.318$ by (2) and (3), impossible since
$$
 y\ge1.07x,\qquad 1.07\cdot0.298>0.318 .
$$
Thus there are only finitely many such points. If $f$ corresponds to the larger point, the same proof uses the inverse translation, or simply maps the finite set just obtained to the larger grid point. Both active prices are regular at any tie at this value.

Finally another level uses a separate phase. At fixed $(q,x)$ on the curve and fixed remaining phases other than that one, each of its finitely many price candidates attains $z$ at most twice by (2) and strict monotonicity of its grid point in the phase. Fubini's theorem in the product of the curve with the other phase coordinates finishes the proof, since the change of variables has smooth positive surface factors. $\square$

# Continuity of the density

**Theorem.** On the entire open interval $(L_b,C_*)$, $D_b$ is continuously differentiable with $D_b'(z)>0$.

**Proof.** Fix an interior value $z_0$. Work on $[1,b]$ times the ten phase circles, extending local coordinates across the scale boundary. Cover the compact level $P=z_0$ by finitely many charts as in the lemma. In each one the maximum is taken over a fixed finite list. By further shrinking about each chart center we can use each retained $f$ in turn as the first coordinate $s$, with ten remaining coordinates $y$, by the implicit function theorem. A finite subcover suffices. By compactness the union covers the preimage of a small open interval about $z_0$, which we take inside the support.

Use a smooth partition of unity on a smaller closed band, with weights supported compactly in these charts. Assign each point within a chart to its first maximizing candidate in a fixed order. For a chart weight $\psi$ and candidate $f$, denote by $Z_f(s,y)$ the inverse coordinate map and by $J_f$ its absolute Jacobian determinant. Its contribution to the density is
$$
 \int \frac{\psi(Z_f(s,y))J_f(s,y)}{u(Z_f(s,y))\ln b}
 \mathbf 1_{\{1\le u\le b,\ f\ \mathrm{assigned}\}}(Z_f(s,y))\,dy .
 \tag{5}
$$
Here the integrand is zero off the chart image. Change of variables and Fubini show that integrating the sum of (5) between any two values in the band gives the difference of their distribution functions. The assignment counts all inputs exactly once after summing chart weights, including when several grid points exceed a given threshold.

For each fixed $s$ inside the band the only possible discontinuities of the indicator as $s$ varies are on the scale boundary or at a tie for the maximum. A strictly losing candidate stays unassigned even if other candidates tie. Both exceptional sets have zero $y$-measure by the lemma. The smooth factor extended by zero has compact support and is bounded. Dominated convergence gives continuity of (5) at each $s$. The fundamental theorem of calculus now gives the continuous derivative everywhere near $z_0$, and the cylinder bound gives strict positivity. $\square$

# Finitely many singularities and convergent expansions

**Theorem.** The density $f_b=D_b'$ is real analytic in the interior except at a finite set. On either available side of every value $z_0$ in the closed support, for sufficiently small $t>0$, it has a convergent representation
$$
 f_b(z_0\pm t)=\sum_{j=0}^J (\ln t)^j A_j(t^{1/m})
 \tag{6}
$$
with integers $m\ge1$, $J\ge0$ and $A_j$ analytic at zero, $A_j(0)=0$ for $j>0$. Different sides may have different data. In particular
$$
 f_b(L_b+t)=3c_b t^2+O(t^3),\qquad
 f_b(C_*-t)=d_b+O(t).
 \tag{7}
$$
The constants are those of *Distribution*. The right limit at the lower endpoint is zero, and the left limits at the upper endpoint are approximately $3659.205072509$ for $b=2$ and $1829.602536255$ for $b=4$. Extending by zero outside the support therefore introduces a jump at $C_*$.

**Proof.** Use the stability theorem (Theorem 1.3) of R. Cluckers and D. J. Miller, [*Stability under integration of sums of products of real globally subanalytic functions and their logarithms*](https://arxiv.org/abs/0911.4373), Duke Math. J. 156 (2011), 311–348. In the form needed here, let $\mathcal C(X)$ be the real algebra generated by globally subanalytic functions on $X$ and by logarithms of positive globally subanalytic functions there. If $g\in\mathcal C(X\times\mathbb R^n)$ has absolutely integrable fibers at every parameter in a globally subanalytic $X$, then $x\mapsto\int g(x,y)\,dy$ belongs to $\mathcal C(X)$.

Take $X=[L_b,C_*]$. In box coordinates the input density is $1/(u\ln b)$. Restrict it to the input box and to $P\le z$, and extend by zero outside the box. This bounded function of $(z,u,\mathbf v)$ with compact support is globally subanalytic. Indeed the finite reduction uses only restricted analytic maps on compact sets, finite comparisons and Boolean combinations. In particular the inverse of $I$ is analytic near the restricted rate interval, the exponential in the grid has bounded argument, and each infinite series for a price defines a single analytic function on a neighborhood of its compact argument box. No unbounded exponential is required. Thus the theorem gives $D_b\in\mathcal C(X)$.

Here is the one-variable argument for convergence and finiteness. Each globally subanalytic generator used in this finite expression has a convergent Laurent series in a fractional power of the distance on each side of any point. Indeed compactify its values by $y\mapsto y/\sqrt{1+y^2}$ and take a limiting graph point on the chosen side. The real analytic curve selection lemma for subanalytic sets gives an analytic arc into that one-sided graph. Its first coordinate distance is a positive constant times a positive integral power of the arc parameter times an analytic unit equal to one at zero. Taking that root and applying analytic inversion parametrizes the entire sufficiently short side. Undoing the compactification only requires a square root of a nonzero analytic germ, possibly vanishing at zero, and division, so at most a further doubling of the denominator is needed. For a positive generator its logarithm is a rational multiple of $\ln t$ plus an analytic function of the fractional power, by factoring out the first nonzero monomial.

A common denominator and finite products now give such expansions for $D_b$, initially allowing finitely many negative powers. They are analytic off the center on each sufficiently short side. The set of nonanalytic interior points cannot accumulate anywhere on the compact support, proving finiteness. Differentiation on a punctured side preserves the same class of expansions. For a nonzero expansion its smallest exponent has a nonzero polynomial in $\ln t$ as coefficient, so boundedness excludes negative exponents and nonconstant logarithmic terms at exponent zero. The interior conclusion follows from the continuity theorem.

At the endpoints use the tails $c_b t^3+O(t^4)$ and $d_b t+O(t^2)$ of *Distribution*. For either remainder of order $O(t^k)$ the first exponent is at least $k$, and if it equals $k$ the coefficient polynomial is constant. Termwise differentiation of the convergent expansion thus gives $O(t^{k-1})$. This proves (7) and removes negative powers and constant-order logarithms there too. $\square$

As a check, *Regularity* identifies every exceptional value above $0.217388$. At $z_c\approx0.21747059051347444$ the additional density term on the lower side is
$$
 \tfrac32 E(0)(z_c-z)^{1/2}+O((z_c-z)^{3/2})
$$
for ratio four and twice that for ratio two. For ratio two only, at $z^\dagger\approx0.21738852203007988$ the correction to twice the ratio-four density is $-2H(0)(z^\dagger-z)+O((z^\dagger-z)^2)$ from below. These follow by differentiating the analytic factors in (2) and (5) of *Regularity* and changing sign for the tail. Both corrections vanish continuously, as required. The global result neither enumerates the lower exceptional values nor asserts that logarithms actually occur.
