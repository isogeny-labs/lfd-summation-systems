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
