# A sharp bound from both tangent lines

The two subsequential limits in *Resonant switches and a second gap limit* suggest asking which other limits are possible. We begin with an inequality that retains the curvature of the positive fractional power while permitting arbitrary additional concave terms.

Let $g(x)=(x_+)^{3/2}$ and write
$$
 R(a,b)=g(b)-g(a)-g'(a)(b-a).
$$
For $a<b$, $L=b-a$, one has
$$
 \min\{R(a,b),R(b,a)\}\le \frac{3\sqrt3}{8}\,L^{3/2},
 \tag{1}
$$
with equality precisely at $b=3L/4$.

**Proof.** Scale by $L$ and put $u=b/L$. For $u\le0$ both remainders vanish. For $0<u\le1$ their normalized values are
$$
 u^{3/2},\qquad \sqrt u(3/2-u).
$$
The smaller increases up to $u=3/4$ and decreases thereafter, since the second expression is strictly decreasing above $1/2$. For $u>1$ the normalized second remainder is
$$
 R(u,u-1)=\int_0^1 \frac{3v}{4\sqrt{u-1+v}}\,dv<1/2.
$$
This proves (1). $\square$

**Corollary.** Let $F$ have absolutely continuous first derivative on $[a,b]$, with equal values and zero derivatives at both endpoints. Suppose for some $K,C>0$ that $F''\le -K+C g''$ almost everywhere there. Then
$$
 b-a\le\frac{27C^2}{16K^2}.
 \tag{2}
$$
Indeed $F(x)+Kx^2/2-Cg(x)$ is concave by integration of its second derivative. Its supporting lines at the two ends give $KL^2/2\le C R(a,b)$ and $KL^2/2\le C R(b,a)$. Apply (1) and square. The constant is attained by $F(x)=-27x/64-x^2/2+g(x)$ at $a=-27/64$, $b=81/64$ with $K=C=1$, by direct substitution.

# An upper bound at every exceptional exponent in the limit

Use the base-two scalar problem with a fixed finite rectangle aspect $1\le r<\infty$. Set
$$
 \begin{aligned}
 c&=1+r,\quad f(x)=g(x)-g(x-1)-g(x-r)+g(x-c),\\
 m&=\max f,\quad Y=\ln(m/f(c)),\quad Z=\ln(m/f(r)),\quad Z_1=\ln m .
 \end{aligned}
$$
Let $W_0(v)$ be the width at level $m e^{-v}$ and $k(0)$ its leading square root coefficient at zero. Recall the branch from *Switching of the maximizing phase in base two*,
$$
 \begin{aligned}
 \ell_p&=\ln(2)/(3-2p),\quad F_p(u)=W_0(pu)/(k(0)\sqrt p),\quad F_0(u)=\sqrt{u_+},\\
 S_p(y)&=\sum_{l\ge0}e^{-l\ell_p}F_p(y+l\ell_p),\qquad G_p(s)=F_p^{-1}(e^{-8\ell_p}s),\\
 B_p(y)&=G_p(S_p(y))+8\ell_p-y,\qquad t(y)=(B_p(y)+y)/\ell_p\bmod 1 .
 \end{aligned}
$$
For small $p>0$ the global maximizing spacing is $\ell_p$ and all maximizing offsets are interior to a fixed short interval $I\subset(0,\ell_0)$ around the limiting optimum $y_2$, with $|I|<\ell_0/10$. On $I$ the objective and phase are $B_p$ and $t$. Define
$$
 \begin{aligned}
 \kappa&=-B_0''(y_2)>0,\quad C_c=\frac{f(c)^{3/2}}{(-f'(c))^{5/2}},\qquad
 A=G_0'(S_0(y_2))e^{y_2}C_c/k(0)>0,\\
 X&=A^2/\kappa^2,\qquad \varepsilon_p=p e^{-Y/p},\qquad
 \mathcal D(r,p)=\frac{\ell_0\,\operatorname{diam}\mathcal M(r,p)}{X\varepsilon_p^2}.
 \end{aligned}
$$
Here $\mathcal M$ is the set of globally maximizing phases, diameter is taken in shortest circular distance, and an exponent is exceptional if the diameter is positive. Let $\mathcal L(r)$ be the set of limits of $\mathcal D(r,p)$ along sequences of exceptional $p\to0$.

**Theorem.** For every fixed finite $r\ge1$,
$$
 \limsup_{\substack{p\downarrow0\\p\ {\rm exceptional}}}\mathcal D(r,p)\le 27/16 .
 \tag{3}
$$
There is a dense $G_\delta$ subset of $(r_0,\infty)$ of Hausdorff dimension zero on which
$$
 \mathcal L(r)=[0,27/16],
 \tag{4}
$$
where $r_0$ is the unique aspect with $f(1+r_0)=1$. In particular a single fixed aspect can realize every limit in the interval. The upper bound needs no separation hypothesis on the inverse breakpoints.

## Proof of (3)

At any sufficiently small exceptional $p$, *Switching*, Section 3, provides a unique $j$ such that $z=z_j(p)=Y/p-j\ell_p\in I$. Every maximizing offset satisfies $|y-z|=O_r(\varepsilon_p^2)$, and $z\to y_2$ by localization. On the segment from the least to the greatest maximizing offset set $w=y-z$. We claim that $B_p'$ is absolutely continuous there and, almost everywhere,
$$
 B_p''(z+w)\le -\kappa+o(1)+(A+o(1))\varepsilon_p g''(w),
 \tag{5}
$$
where the errors can be taken uniform on the segment.

For any fixed small $\delta>0$ and $v\ge\delta$ away from the breakpoints we have
$$
 W_0''(v)\le C_c g''(v-Y)+O_{r,\delta}(e^{2v}).
 \tag{6}
$$
Indeed near $Y$ the decreasing endpoint is its analytic continuation from the left plus $g(v-Y)L(\sqrt{(v-Y)_+})$, where $L$ is analytic near zero and $L(0)=C_c$ by *Generic law*, Section 3. After subtracting $C_c g(v-Y)$ the remaining correction is $(v-Y)_+^2$ times an analytic function of the square root, with bounded second derivative off the breakpoint. For the increasing endpoint $x_-(v)$, which is subtracted, the only unbounded second derivatives on compact positive deficit ranges come from negative terms in $f''$ at $1,r$. Since $f'(x_-)>0$, the formula
$$
 x_-''=f(x_-)/f'(x_-)-f''(x_-) f(x_-)^2/f'(x_-)^3
$$
bounds $-x_-''$ above there. This includes the doubled term for the square and simultaneous contact with the far level at $r_0$. For large $v$ use *Switching*, (5). The endpoint derivatives are continuous with locally integrable inverse square root singularities in their derivatives, so they are locally absolutely continuous on positive deficit ranges.

Split the sum at $\lfloor\theta j\rfloor$ with fixed small $\theta>0$. Up to the cutoff the analytic expansion $F_p(u)=\sqrt u\,V(pu)$, $V(0)=1$, applies and twice differentiated summands are bounded by a polynomial in $l$ times $e^{-l\ell_0}$. Thus the retained second derivative tends to $S_0''(y_2)$ uniformly. Beyond the cutoff the deficits $v_l=p(y+l\ell_p)$ are bounded away from zero. For $l\ne j$, $|v_l-Y|=p|w+(l-j)\ell_p|\gg p$, so (6) bounds these terms from above after two derivatives by polynomial factors in $j,l$ times $e^{-(1-2p)l\ell_p}$. Their sum has an exponentially small upper bound. At $l=j$ the same estimate applies to the regular upper bound in (6), leaving precisely
$$
 \frac{e^{-j\ell_p}p^{3/2}}{k(0)}C_c g''(pw)
    =\varepsilon_p \frac{e^z C_c}{k(0)}g''(w).
$$
For each fixed $p$ only finitely many summands meet compact deficit ranges. At large deficits the absolute derivative bounds in *Switching* give summable tails through order two. This justifies the differentiations almost everywhere and absolute continuity of $S_p'$ on the segment.

Now $S_p,S_p'$ converge uniformly there to their limiting values at $y_2$, and $G_p$ converges through order two on the relevant compact positive input range by analytic inversion at the peak. In
$$
 B_p''=G_p''(S_p)(S_p')^2+G_p'(S_p)S_p''
$$
the multiplier of $S_p''$ is positive. Using its upper estimate gives (5) and the chain rule gives the asserted absolute continuity.

At both extremes the objective values agree and the first derivatives vanish. Apply (2) in $w$ with $K=\kappa-o(1)$ and $C=(A+o(1))\varepsilon_p$. The offset diameter is at most $(27/16+o(1))X\varepsilon_p^2$. The phase diameter is exactly this offset diameter divided by $\ell_p$ since all maximizing values agree and $I$ is short. This proves (3). In fact along any sequence attaining $27/16$ the two extreme $w$ coordinates divided by $X\varepsilon_p^2$ tend to $-27/64,81/64$. Indeed the normalized minimum in (1) must approach its unique maximum, and outside $0<u<1$ it is at most $1/2$. $\square$

# All ties between a boundary and an interior maximum

Normalize the moving half-line problem of *Resonant switches* to
$$
 \phi_\alpha(u)=\alpha u-\tfrac12 u^2+g(u),\qquad u\ge b.
$$
We classify the pairs $(b,\alpha)$ for which the boundary and a distinct interior point both maximize. The interior point must be $t^2$ where
$$
 t>3/4,\qquad \alpha=t^2-3t/2 .
 \tag{7}
$$
Indeed a negative interior maximum strictly beats all points further left by strict concavity on the negative axis. Zero cannot be an interior maximum since a zero derivative there leaves a positive right increment. On the positive axis the derivative at $u=v^2$ is $\alpha-v^2+3v/2$. Only the larger simple root can give a maximum. Write $L=t^2-b>0$. Equal values and $\phi_\alpha'(b)\le0$ are necessary.

**Nonpositive boundary.** For $b\le0$ these two requirements are
$$
 L^2-3tL+2t^3=0,\qquad L-3t/2\le0 .
$$
The allowed parameters are exactly
$$
 1\le t\le9/8,\qquad L=\tfrac t2(3-\sqrt{9-8t}),\qquad b=t^2-L .
 \tag{8}
$$
The discriminant forces $t\le9/8$, the derivative selects the smaller root and $L\ge t^2$ then gives $t\ge1$ by squaring. The gap is strictly increasing from $1$ to $27/16$. The boundary derivative is strictly negative except at $t=9/8$.

**Positive boundary.** For $b=s^2$, $0<s<t$, the value difference $\phi_\alpha(s^2)-\phi_\alpha(t^2)$ is
$$
 \tfrac12(t-s)^2\left(2s+t-(t+s)^2\right).
$$
With $v=t+s$, equality is equivalent to
$$
 1<v<3/2,\quad s=v^2-v,\quad t=2v-v^2,\quad
 L=v^2(3-2v).
 \tag{9}
$$
Indeed $s>0$ and $s<t$ give the indicated range. There $t>3/4$ and the boundary derivative is $(t-s)(v-3/2)<0$. The gap decreases strictly from $1$ to $0$ in the endpoint limits.

Conversely all the displayed parameters give exactly the two global maxima $b,t^2$. In both families $\alpha<0$. On a feasible negative interval the objective decreases from the boundary by the derivative condition and strict concavity. On the positive side the only interior maximum is the larger root in (7), and the objective tends to minus infinity at infinity. These observations and the equal values prove sufficiency.

For every $0<L<27/16$ the selected pair therefore has $\phi_\alpha'(b)<0$ and $\phi_\alpha''(t^2)<0$. For fixed positive $X,Y,d$ vary the slope and the boundary together as
$$
 \alpha(\lambda)=\alpha+Y\lambda/X,\qquad b(\lambda)=b+d\lambda/X .
 \tag{10}
$$
In a short closed interval about zero, the only candidates for a global maximum are the moving boundary and the continuation of the interior stationary maximum. Indeed the strict signs persist, with $\alpha(\lambda)<0$, so the preceding monotonicity argument applies. The interior value minus the boundary value has derivative at zero
$$
 \frac{Y L-d\phi_\alpha'(b)}{X}>0 .
 \tag{11}
$$
This follows by stationarity at $t^2$ and holds also at $b=0$ since $g$ is continuously differentiable. Thus for small negative $\lambda$ only the boundary wins, for small positive $\lambda$ only the interior point wins, and throughout a sufficiently short interval the two candidates stay in disjoint neighborhoods of $b,t^2$.

# Obtaining the gaps at a fixed aspect

We prove a density assertion for each fixed $L\in(0,27/16)$, with the parameters $(b,\alpha)$ of Section 3. For any tolerance $\eta>0$ and any integer $m_0\ge1$, every nonempty open subinterval of $(r_0,\infty)$ contains an open interval of aspects such that each aspect there admits an exceptional exponent in some $J_j$, $j\ge m_0$, with $|\mathcal D-L|<\eta$. Here $J_j=\{p:z_j(p)\in I\}$ in the small exponent range. The same short $I$ may be fixed from the limiting branch throughout.

## Changing the slope at coincidence

On this aspect range $0<Z<Y<Z_1$. Put $d=Y-Z$. Choose $\rho$ in the prescribed open subinterval with $(Z/Y)'(\rho)\ne0$, possible by *Generic law*, Section 5. Work in a compact neighborhood of $\rho$ where the absolute derivative is bounded below. The uniform reduction and first derivative convergence of *Resonant switches*, Section 2, apply. Use the continuous target
$$
 a(r)=\kappa X\left(\alpha-\frac{Y b}{d}\right)
 \tag{12}
$$
with the rectangle constants evaluated at $r$. It is bounded on this neighborhood.

For every sufficiently large $j$ choose $j-n$ nearest to $(1-Z(\rho)/Y(\rho))(j+y_2/\ell_0)$ and solve $p\ell_p=d/(j-n)$ as a function of $r$. Then $z_j(p)=Z/p-n\ell_p$. As shown in *Resonant switches*, Section 3, the common offset passes through a fixed interval about $y_2$ within $O(1/j)$ of $\rho$. Indeed it is $\ell_p((j-n)/(1-Z/Y)-j)$, whose aspect derivative has fixed sign and size comparable to $j$. At the ends of this sweep $B_p'(z_j(p))-a(r)\varepsilon_p^2$ has opposite signs, since the second term tends uniformly to zero and $B_0'$ has opposite strict signs. Thus for aspects $r_j\to\rho$ and exponents $p_*\asymp j^{-1}$, putting $\epsilon=\varepsilon_{p_*}$ at $r_j$, we have
$$
 z_j(p_*)=Z/p_*-n\ell_{p_*}\to y_2,\qquad
 B_{p_*}'(z_j(p_*))=a(r_j)\epsilon^2.
 \tag{13}
$$
The desired tie need not occur at this coincidence.

## The translated parameter window

For the limiting formulas below take constants at $\rho$ and set $h_0=Xb/d$. At aspect $r_j$ write
$$
 p=p_*+h p_*^2\epsilon^2,\qquad h=h_0+\lambda,\qquad
 w=y-z_j(p),\qquad \delta=Z/p-n\ell_p-z_j(p).
$$
Restrict $\lambda$ to a sufficiently short fixed closed interval $[-\gamma,\gamma]$ as in (10)–(11), so $h$ stays bounded. The $Z$ in $\delta$ is evaluated at $r_j$. We have $\varepsilon_p/\epsilon\to1$ and $\delta/\epsilon^2=dh+o(1)$ uniformly by direct differentiation.

We detail why the transfer in *Resonant switches*, Section 4, still applies. Its estimates (5)–(9) use only coincidence, convergence to the limiting offset, a compact aspect neighborhood with positive level separations, and bounded $h$. In particular they allow a third threshold from $Z_1$ anywhere in the offset segment. Removing its fractional contribution and then restoring it changes the first offset derivative over displacement $w$ by an additional $O(P_k\sqrt{|w|})$, where $P_k=o(\epsilon)$ is the coefficient of that term. At $w=0$ the change of this contribution to the slope between $p_*$ and $p$ is $o(\epsilon^2)$. Its initial slope is included in (13). The regular mixed derivative at fixed $w=0$ is $(\kappa Y+o(1))/p^2$. The two coincident fractional terms have zero first derivatives at $(p_*,0)$. Thus the slope of the objective with just these two terms omitted, at $w=0$, is
$$
 (a(\rho)+\kappa Y h+o(1))\epsilon^2 .
$$
The proof of (11) there needs only boundedness of the coefficient of $\epsilon^2$. Relative to the value at zero of this modified objective, the full objective is bounded above by
$C\epsilon^2|w|-c_1w^2+C\epsilon|w|^{3/2}$ with $c_1>0$, and the competitor $w=\delta$ has value at least $-C'\epsilon^4$. Uniform global localization first puts all maximizers in this neighborhood, so all have $w=O(\epsilon^2)$.

With $x=w/\epsilon^2$ bounded, subtract the same reference and divide by $\epsilon^4$. Formula (12) there now reads
$$
 (a(\rho)+\kappa Y h)x-\kappa x^2/2+A g(x)+o(1)
 - C_j(p,x)\frac{P_n}{\epsilon}\,g(\delta/\epsilon^2-x)
$$
where $P_n=p e^{-n\ell_p}/k(0)$ at $r_j$, $P_n/\epsilon\to\infty$, and $C_j$ is bounded above and away from zero. The additive error is uniform and the penalty is kept exact. Along any sequence with $\lambda\to\lambda_*$ every limiting maximizing $x$ satisfies $x\ge d(h_0+\lambda_*)$ by the diverging penalty. Comparing to $\max(x',\delta/\epsilon^2)$ for each feasible limiting competitor $x'$ shows that the limit maximizes the polynomial and fractional terms on this half-line.

Finally put $x=Xu$ and divide by $\kappa X^2$. We have $A=\kappa\sqrt X$ and
$$
 \frac{a(\rho)+\kappa Y(h_0+\lambda_*)}{\kappa X}
   =\alpha+Y\lambda_*/X,\qquad
 d(h_0+\lambda_*)/X=b+d\lambda_*/X .
$$
Thus every limiting maximizing $u$ solves precisely (10) at $\lambda_*$. This translation of the parameter window permits both signs of $b$.
