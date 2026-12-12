# Analyticity and singularities of the two upper tails

Write $p_b(z)=\Pr(Y_b>z)$ for the limiting laws of *Distribution*, $T=0.217388$, and $I(r)=1-r+r\ln r$. Throughout take $T<z<C_*$. We use (3) and (4) of *Comparison*. All contributing points lie inside $\mathcal R=[0.553,0.579]\times[0.29,0.33]$ in coordinates $(q,x)$, where $G$ is the maximum of prices five through eight, each with Hessian bounded above by $-\mathrm{Id}$.

## Weighted area and the overlap correction

**Lemma.** At a given level and phase at most one grid point can exceed $z$.

**Proof.** For $j=5,6,7,8$ take $q_j=0.55875,0.56527,0.56900,0.57113$, respectively. At both $y=0.296$ and $0.326$ the directed checks give
$$
 F_j(q_j,y)+\tfrac12 F_{j,q}(q_j,y)^2<T.
$$
The vertical derivative is positive at the lower edge and negative at the upper. Strong concavity gives the same upper bound on the price anywhere in $\mathcal R$ beyond the corresponding edge, by dropping the nonpositive linear term in $x-y$ and maximizing the quadratic in $q-q_j$. Thus every contributing point lies in $(0.296,0.326)$. Two distinct points on one grid have larger-to-smaller ratio at least $2q>1.106>0.326/0.296$. $\square$

For $t$ in the rate interval $(I(1.106),I(1.158))$ let $r=I^{-1}(t)>1$ and set
$$
 W(t,z)=\int_{\{x:G(r/2,x)>z\}}\frac{dx}{x\ln r}.
$$
Set $W=0$ outside that interval. This is exactly the conditional probability of a level exceedance. Indeed the logarithmic grid maps a uniform phase onto one period, and by the lemma the sum of indicators over grid points equals the indicator of the union. Integration unfolds the periods and gives $W$.

**Proposition.** The tail formulas on the whole stated range are
$$
 \begin{aligned}
 p_4(z)&=\frac{2}{\ln4}\iint_{G(q,x)>z}\frac{dq\,dx}{xI(2q)},\\
 p_2(z)&=2p_4(z)-\frac1{\ln2}\int_0^\infty W(t,z)W(2t,z)\,\frac{dt}{t}.
 \end{aligned}
 \tag{1}
$$

**Proof.** Since $I(1.158)<4I(1.106)$, ratio four has at most one contributing level. Summing its probabilities and setting $t=ub^{-i}$ unfolds the scale intervals to $(0,\infty)$ up to endpoints of measure zero. The sum is $\int W(t,z)\,dt/(t\ln b)$. With $t=I(2q)$ the Jacobian cancels $\ln(2q)$, giving the first formula. For ratio two the sum is twice as large. There can be at most two contributing levels and these must be adjacent. Each unordered pair has a unique smaller rate $t$ and larger rate $2t$. Conditional independence and the same unfolding for the smaller rate give the correction in (1). $\square$

# The only price transition

**Theorem.** Let $z_c$ be the maximum of $F_6$ on the equality curve $F_6=F_7$ in $\mathcal R$. It is attained at a unique interior point $(q_c,x_c)$ and
$$
 0.2174705905134744<z_c<0.2174705905134745 .
$$
Throughout $(T,C_*)$, $p_4$ is real analytic except at $z_c$. If $A(z)$ denotes the weighted area in (1) using $F_6$ alone on $\mathcal R$, then $A$ is analytic throughout this interval and
$$
 p_4(z)=
 \begin{cases}
 A(z),&z\ge z_c,\\
 A(z)+(z_c-z)^{3/2}E(z_c-z),&z<z_c\ \text{near }z_c,
 \end{cases} \tag{2}
$$
where $E$ is analytic near zero and $212951.13752<E(0)<212951.13754$.

## Removing the outer prices

Use the residual after subtracting the first $h$ capacities, divided by $1-q$,
$$
 R_h=\sum_{i=-h}^\infty q^i(e^{-x2^i}-\mathbf 1_{i<0}).
$$
Then $F_{h+1}-F_h=2^{-h-1}x(1-q)R_h$ by the price formula in *Maximizer*. Each $R_h$ increases strictly in $q$ and decreases strictly in $x$ by termwise differentiation. These series and the prices are real analytic locally by normal convergence for complex arguments with positive real part of $x$ and $q$ bounded away from zero.

For price five the value plus half the squared gradient norm at $(0.55875328,0.31639858)$ is strictly below $T$. Strong concavity therefore excludes it. For price eight to contribute we need $R_7\ge0$ and $x>0.296$. The residual is negative at $(0.577,0.296)$ and $(0.579,0.299)$, so $q>0.577$ and $x<0.299$. At the corner $(0.577,0.299)$ the eighth price is below $T$, with negative $q$ derivative and positive $x$ derivative. The tangent plane bounds the price from above in the required corner. Thus the region of integration is precisely the union of the two superlevel sets for prices six and seven in $\mathcal R$. Both stay away from the boundary because each price is at most $G$.

## Restriction to the equality curve

The portion of $R_6=0$ inside $\mathcal R$ is the increasing analytic graph $x=X(q)$ on a closed interval. Indeed the two horizontal edge tests for existence are monotone in $q$, and $R_{6,x}<0$. The graph is nonempty by the interior bracket below. Put $M(q)=F_6(q,X(q))=F_7(q,X(q))$. The directed checks give $M''<-1$ throughout the graph and an interior stationary point with
$$
 \begin{aligned}
 |q_c-0.56992647597792125386467393|&<10^{-18},\\
 |x_c-0.30642670171959529201694729|&<2\cdot10^{-18}.
 \end{aligned}
$$
At this unique maximum set $K=-M''(q_c)$, $a_6=F_{6,x}(q_c,x_c)$ and $a_7=F_{7,x}(q_c,x_c)$. The checks give
$$
 5.39609099<K<5.39609100,\quad
 0.00722023<a_6<0.00722024,\quad
 0.00151594<a_7<0.00151595 .
$$
In particular both gradients are positive multiples of $(-X'(q_c),1)$. The ends of the graph are on the boundary and hence have value below $T$. Every horizontal level between $T$ and $z_c$ cuts the graph of $M$ twice with nonzero derivative. Equivalently the two price level curves intersect transversely at precisely two points, since the gradient of the price difference is nonzero and normal to the equality graph.

There is no point where $F_7>F_6$ and $F_7\ge z_c$. To see this, raising $x$ slightly at the contact makes $F_6>F_7>z_c$ by $a_6>a_7>0$. The segment from there to any such point would meet the equality curve with $F_7>z_c$ by concavity. This proves the first line of (2). It also shows that among points with $F_7\ge F_6$ only the contact can have $F_7\ge z_c$.

## Analytic area formulas

Write $w(q,x)=1/(x I(2q)\ln2)$ for the weight in (1). For a fixed center $P$ and $e_\theta=(\cos\theta,\sin\theta)$ put
$$
 J(P,\theta,R)=\int_0^R w(P+s e_\theta)s\,ds .
$$
Take $P$ first to be the unique global maximizer of the sixth price from *Maximizer*. The superlevel set is convex and compactly contained in the rectangle up to closure. On every ray from $P$ the radius $\rho_6(\theta,z)$ to its boundary is positive and analytic because the radial derivative is strictly negative by concavity. Then
$$
 A(z)=\int_0^{2\pi} J(P,\theta,\rho_6(\theta,z))\,d\theta .
$$
This is analytic by analytic dependence under integration over a compact parameter set. Explicitly, rescale the inner interval to $[0,1]$ and locally use a common complex neighborhood in $z$ by compactness.

For $T<z<z_c$ take $P=(q_c,x_c)$ instead. It lies strictly inside both superlevel sets. With both radii measured from this center, the formula is
$$
 p_4(z)=\int_0^{2\pi} J(P,\theta,\max(\rho_6(\theta,z),\rho_7(\theta,z)))\,d\theta .
 \tag{3}
$$
Locally choose the angular origin away from the two intersections. Their angles depend analytically on $z$ by transversality, and each intervening arc uses just one analytic radius. Splitting there and rescaling to fixed intervals proves analyticity at every such $z$. In particular a critical point of the seventh price inside the sixth superlevel set causes no change in (2).

## The one-sided term

For $z=z_c-\delta$ with $\delta>0$ small, compactness and the segment argument localize all extra area beyond the sixth price to the contact. Both prices increase in $x$ there. At fixed $q$ write $s=M(q)-z$ and let $x_j(q,s)$ solve $F_j(q,x_j)=M(q)-s$ near $X(q)$. These inverse functions are analytic and $\partial_s x_j(q,0)=-1/F_{j,x}(q,X(q))$. Extra area is present exactly when $s>0$, from $x_7$ to $x_6$, up to endpoints. Its vertical integral is
$$
 \int_{x_7(q,s)}^{x_6(q,s)} w(q,x)\,dx=s\,B(q,s),\qquad
 B(q_c,0)=w(q_c,x_c)(1/a_7-1/a_6),
$$
with $B$ analytic. Set $v=(q-q_c)\sqrt{(z_c-M(q))/(q-q_c)^2}$, extending the quotient analytically. The inverse $q=Q(v)$ satisfies $Q'(0)=\sqrt{2/K}$. Now $s=\delta-v^2$. Substitution $v=\sqrt\delta\,y$ gives the second line of (2) with
$$
 E(\delta)=\int_{-1}^1 (1-y^2) B(Q(\sqrt\delta\,y),\delta(1-y^2)) Q'(\sqrt\delta\,y)\,dy .
$$
The integrand is analytic in $\sqrt\delta$ uniformly for $|y|\le1$. The integral is even in this parameter, so $E$ extends analytically through zero with
$$
 E(0)=\frac43\sqrt{\frac2K}\,\frac{1/a_7-1/a_6}{x_c I(2q_c)\ln2}>0 .
 \tag{4}
$$
Thus $p_4$ has a continuous first derivative and no finite second derivative at the transition. $\square$
