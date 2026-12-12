# The two tangent remainders

For $d\ge0$ put
$$
 g_d(x)=(x_+)^{3/2}-d((-x)_+)^{3/2},\qquad
 R_d(a,b)=g_d(b)-g_d(a)-g_d'(a)(b-a).
$$
Given $a<b$ define $L=b-a$ and $u=b/L$. The largest possible value of
$$
 M_d(u)=L^{-3/2}\min\{R_d(a,b),R_d(b,a)\}
$$
depends only on $d$ by homogeneity. We identify its optimizer even when the negative fractional power has a large coefficient.

**Lemma.** The unique maximum is at $u_d\in[3/4,1)$ determined by
$$
 d=\sqrt{\frac{u_d}{1-u_d}}\frac{2u_d-3/2}{2u_d-1/2}.
 \tag{1}
$$
Its value $m_d$ is strictly greater than $1/2$, strictly decreasing in $d$, with $m_0=3\sqrt3/8$ and $m_d\to1/2$ as $d\to\infty$.

**Proof.** For $u\le0$ concavity gives $M_d(u)\le0$. For $u\ge1$ the normalized remainder from the right endpoint equals
$$
 \int_0^1 \frac{3v}{4\sqrt{u-1+v}}\,dv\le1/2 .
$$
For $0\le u\le1$ the normalized remainders from left and right respectively are
$$
 P_d(u)=u^{3/2}-d\sqrt{1-u}(1/2+u),\qquad
 Q_d(u)=\sqrt u(3/2-u)-d(1-u)^{3/2}.
$$
For $u\le1/2$ in this range $P_d(u)\le 2^{-3/2}$. On $[1/2,1)$ it increases strictly. On $[3/4,1)$ the equation $P_d=Q_d$ is exactly (1), whose right side increases continuously from zero to infinity as both factors increase. At the unique solution substitution gives
$$
 Q_d'(u_d)=-\frac{3}{8\sqrt{u_d}(2u_d-1/2)}<0 .
$$
Since $Q_d'(u)=3/(4\sqrt u)-3\sqrt u/2+3d\sqrt{1-u}/2$ decreases strictly, $Q_d$ decreases from there to $Q_d(1)=1/2$. Thus the common value is above $1/2$. To the left of the crossing use the bound by $P_d$, and to the right the bound by $Q_d$. This proves uniqueness.

At every $u\in[3/4,1)$ both functions decrease strictly as $d$ increases. Comparing at the optimizer for the larger parameter proves strict decrease of $m_d$. Equation (1) gives $u_d\to1$, and the bound $m_d\le Q_0(u_d)$ proves the limit. Substitution gives the stated initial value. $\square$

## Explicit constants and stability

Put $v=\sqrt{u_d/(1-u_d)}$. Then $v\ge\sqrt3$ and
$$
 d=\frac{v(v^2-3)}{3v^2-1},\qquad
 m_d=\frac{3v\sqrt{1+v^2}}{2(3v^2-1)},\qquad
 \Gamma(d)=4m_d^2=\frac{9v^2(1+v^2)}{(3v^2-1)^2}.
 \tag{2}
$$
The first two identities follow from (1) and $m_d=Q_d(u_d)$. In particular $d'(v)=3(v^2+1)^2/(3v^2-1)^2$ and $\Gamma$ is analytic at every finite $d\ge0$, decreasing from $27/16$ to the limiting value $1$. Define
$$
 S(d)=\frac{3v}{3v^2-1},\qquad T(d)=\frac{3v^2}{3v^2-1}.
 \tag{3}
$$
Then $(1-u_d)\Gamma(d)=S(d)^2$ and $u_d\Gamma(d)=T(d)^2$.

For every finite $D_0\ge0$ there is $c_0>0$ such that
$$
 m_d-M_d(u)\ge c_0\min(1,|u-u_d|)
 \qquad(0\le d\le D_0,\ u\in\mathbb R).
 \tag{4}
$$
In fact on $[1/2,u_d]$ use $M_d\le P_d$ and $P_d'\ge3/(2\sqrt2)$, since the derivative of $\sqrt{1-u}(1/2+u)$ is nonpositive there. On $[u_d,1]$ use $M_d\le Q_d$ and $Q_d'\le Q_d'(u_d)\le-1/4$. Outside $[1/2,1]$ the deficit is at least $m_{D_0}-1/2>0$. This proves (4) with $c_0=\min(1/4,m_{D_0}-1/2)$.

## A sharp curvature bound

**Proposition.** Suppose $F'$ is absolutely continuous on $[a,b]$, $a<b$, and $F(a)=F(b)$ with $F'(a)=F'(b)=0$. Assume that for $K,C>0$,
$$
 F''(x)\le -K+C g_d''(x)
 \quad\text{almost everywhere on }[a,b].
$$
Then
$$
 \frac{K^2}{C^2}(b-a)\le \Gamma(d).
 \tag{5}
$$
Equality holds precisely when the endpoints in units of $C^2/K^2$ are $-S(d)^2,T(d)^2$ and $F(x)+Kx^2/2-Cg_d(x)$ is affine on the segment. If $d$ remains in $[0,D_0]$ and the deficit in (5) is $\Delta$, then for $\Delta$ sufficiently small the scaled endpoints differ from these two numbers by $O_{D_0}(\Delta)$.

**Proof.** The function $F+Kx^2/2-Cg_d$ is concave by absolute continuity of its first derivative and the curvature hypothesis. Both supporting line inequalities yield
$$
 \frac{K L^2}{2}\le C\min\{R_d(a,b),R_d(b,a)\},
 \qquad L=b-a .
$$
Consequently $0<K\sqrt L/(2C)\le M_d(u)\le m_d$, giving (5). Equality forces $u=u_d$. Both tangents then give equality at the other endpoint, so concavity forces affinity throughout the segment. Formula (3) gives the two positions. Conversely, choose precisely those endpoints and take $F=-Kx^2/2+Cg_d(x)$ plus a linear term making $F'(a)=0$ and an arbitrary constant. Both tangent remainders of this $F$ vanish between the endpoints by (1)–(3). Thus $F(b)=F(a)$ and $F'(b)=0$, establishing sharpness.

For stability put $\ell=K^2 L/C^2$. Then
$$
 0\le m_d-M_d(u)\le m_d-\sqrt\ell/2
   =\frac{\Delta}{2(\sqrt{\Gamma(d)}+\sqrt\ell)}\le \Delta/2 .
$$
By (4), $|u-u_d|\le\Delta/(2c_0)$ for $\Delta<2c_0$. The two scaled endpoints are $\ell(u-1)$ and $\ell u$, giving the stated estimate by $\ell\le27/16$. $\square$

The sharp pair for $C=K=1$ also gives the two global maxima of the affine perturbation on the whole real line. Indeed with $S=S(d),T=T(d)$,
$$
 \alpha=T^2-3T/2=-S^2-3dS/2,\qquad
 T^4-T^3=S^4+dS^3 .
 \tag{6}
$$
These are the stationary and equal-value equations for $\alpha x-x^2/2+g_d(x)$ at $-S^2,T^2$. On the negative axis strict concavity gives a unique maximum. On the positive axis the only possible local maximum is the larger stationary root in $\sqrt x$, here $T>1$. The negative maximum strictly beats zero. Hence equality in (5) is possible even when global maximizing endpoints are required.

# The largest limiting diameter at each aspect

Use the base-two scalar problem of *Full spectrum of phase diameters*. With fixed $1\le r<\infty$ take sides $1,r$ and define
$$
 \begin{aligned}
 c&=1+r,\qquad f(x)=g_0(x)-g_0(x-1)-g_0(x-r)+g_0(x-c),\\
 m_f&=\max f,\quad Y=\ln(m_f/f(c)),\quad Z_1=\ln m_f,\quad Z_2=\ln(m_f/f(r)).
 \end{aligned}
$$
The coincident aspect $r_0$ is the unique $r>1$ with $f(c)=1=f(1)$. Indeed $f(c)$ increases strictly from $2\sqrt2-2$ to infinity. Also $f(r)>f(c)$ for every $r\ge1$, since the difference is positive at one and has derivative $3(2\sqrt r-\sqrt{r-1}-\sqrt{r+1})/2>0$ for $r>1$. Hence $Z_2<Y$ always and $Z_1=Y$ precisely at $r_0$.

Let $W_0(v)$ be the width at level $m_f e^{-v}$ and $k(0)$ its leading square root coefficient at zero. Put
$$
 \begin{aligned}
 \ell_p&=\ln(2)/(3-2p),\quad F_p(x)=W_0(px)/(k(0)\sqrt p),\quad F_0(x)=\sqrt{x_+},\\
 S_p(y)&=\sum_{l\ge0}e^{-l\ell_p}F_p(y+l\ell_p),\qquad G_p(s)=F_p^{-1}(e^{-8\ell_p}s),\\
 B_p(y)&=G_p(S_p(y))+8\ell_p-y,\qquad t(y)=(B_p(y)+y)/\ell_p\bmod 1 .
 \end{aligned}
$$
For sufficiently small positive $p$ the maximizing spacing is $\ell_p$ and all maximizing offsets are interior to a fixed short closed interval $I\subset(0,\ell_0)$ around the limiting optimum $y_2$. On $I$ the objective and phase are $B_p,t$. We take $|I|<\ell_0/10$ and $B_0''$ strictly negative throughout. Write
$$
 \begin{aligned}
 \kappa&=-B_0''(y_2),\quad C_c=\frac{f(c)^{3/2}}{(-f'(c))^{5/2}},
 \qquad A=G_0'(S_0(y_2))e^{y_2} C_c/k(0),\\
 X&=A^2/\kappa^2,\qquad
 \varepsilon_p=p e^{-Y/p},\qquad
 \mathcal D(r,p)=\frac{\ell_0\,\operatorname{diam}\mathcal M(r,p)}{X\varepsilon_p^2}.
 \end{aligned}
$$
Here $\mathcal M$ is the set of global maximizing phases. Diameter uses shortest circular distance, and $p$ is exceptional when the diameter is positive. Set
$$
 d(r)=
 \begin{cases}
 d_*=(1+\sqrt{r_0}-\sqrt{1+r_0})^{5/2}, & r=r_0,\\
 0,& r\ne r_0 .
 \end{cases}
$$

**Theorem.** For every fixed finite $r\ge1$, at all sufficiently small exceptional exponents one has $\mathcal D(r,p)\le\Gamma(d(r))+O_r(p)$. Moreover
$$
 \limsup_{\substack{p\downarrow0\\ p\ {\rm exceptional}}}\mathcal D(r,p)
 =\Gamma(d(r))=
 \begin{cases}
 S(d_*)^2+T(d_*)^2,& r=r_0,\\
 27/16,& r\ne r_0 .
 \end{cases}
 \tag{7}
$$
The first value belongs to $(1.387204086059,1.387204086060)$. Thus $r_0$ is the unique finite aspect with smaller limsup, and it does not belong to the full-spectrum set.

For the corresponding least and greatest offsets $y^-,y^+$ put $z=z_j(p)=Y/p-j\ell_p$ with the unique $j$ giving $z\in I$. Along every sequence realizing the limsup, with $d=d(r)$,
$$
 \left(\frac{y^--z}{X\varepsilon_p^2},\frac{y^+-z}{X\varepsilon_p^2}\right)
 =(-S(d)^2,T(d)^2)+
   O_r\!\left(p+|\Gamma(d)-\mathcal D(r,p)|\right).
 \tag{8}
$$
In particular at every other aspect, including the square, the limiting pair is $(-27/64,81/64)$. No distance test for other breakpoints is imposed on these sequences.

## Keeping the negative curvature at coincidence

Write $C_1=d(r) C_c$. For any small fixed $\delta>0$ and $v\ge\delta$ away from the breakpoints we have
$$
 W_0''(v)\le C_c g_0''(v-Y)-C_1 g_0''(Y-v)+C_{r,\delta}e^{2v}.
 \tag{9}
$$
We explain in particular the sign of the second term. Near $Y$ the decreasing endpoint equals its analytic continuation from below plus
$$
 g_0(v-Y)L_c(\sqrt{(v-Y)_+}),\qquad L_c(0)=C_c.
$$
At $r_0$ the increasing endpoint equals its analytic continuation from above plus
$$
 g_0(Y-v)L_1(\sqrt{(Y-v)_+}),\qquad
 L_1(0)=f(1)^{3/2}/f'(1)^{5/2}.
$$
These are the analytic inverse expansions of *Coincident breakpoints*, Section 3. For either endpoint $b=c,1$ substitute $b+|v-Y|u$ on the active side of its fractional term and divide the level equation after subtraction of $f(b)$ by $|v-Y|$. The implicit solution starts at $f(b)/|f'(b)|$, and its coefficient of $\sqrt{|v-Y|}$ is that initial value to power $3/2$ divided by $|f'(b)|$. The continued solution has no such coefficient. The two true endpoints thus increase relative to their continuations. The width subtracts the increasing endpoint. Since $f'(1)=3/2$ and $-f'(c)=3(1+\sqrt r-\sqrt{1+r})/2$, the ratio $L_1(0)/C_c$ at $r_0$ is exactly $d_*$. Removing the two leading fractional terms leaves corrections of order $|v-Y|^2$ times analytic factors in the square root on their respective sides, with bounded second derivatives there.

For all other increasing contacts the negative of the second derivative of the increasing inverse $x_-(v)$ is bounded above. Indeed
$$
 x_-''=f(x_-)/f'(x_-)-f''(x_-)f(x_-)^2/f'(x_-)^3 ,
$$
and $f'(x_-)>0$ while the singular part of $f''$ at these points is negative. The doubled term at the square has the same sign. This proves the compact-range estimate even at arbitrarily close approaches to $Z_2$. The derivatives are continuous with locally integrable inverse square root singularities in their derivatives, hence locally absolutely continuous on positive deficit ranges. For large $v$ the absolute bound $O_r(e^{2v})$ through two derivatives follows from *Switching of the maximizing phase in base two*, (5). Enlarging the constant proves (9).

## Uniform bounds on the segment of maximizers

By *Switching*, Section 3, at every sufficiently small exceptional exponent the indicated $j$ exists and is unique. On the whole segment $[y^-,y^+]$ one has $w=y-z=O_r(\varepsilon_p^2)$. In particular $p\asymp_r1/j$.

We record the error in the smooth terms. On $I$ the sum and first offset derivative differ from their limits by $O_r(p)$. To verify this, retain $l\le\lfloor\theta j\rfloor$ with $\theta>0$ small enough for the peak formula $F_p(x)=\sqrt{x}\,V(px)$ with $V$ analytic near zero and $V(0)=1$. For every intermediate exponent between zero and $p$ the terms and derivatives through two offset derivatives and one exponent derivative are bounded by a polynomial in $l$ times $e^{-l\ell_0}$. The retained pure offset derivatives through order two thus differ from their values at zero by $O_r(p)$. The limiting geometric tails are exponentially small. In the discarded terms at exponent $p$ the deficits stay bounded away from zero, so the absolute estimates for values and first derivatives give polynomial factors in $j,l$ times $e^{-(1-2p)l\ell_p}$. This gives the claim for the full sum through order one. Analytic inversion gives $G_p=G_0+O_r(p)$ through two derivatives on the required compact positive input range.

Thus $B_p'=B_0'+O_r(p)$ uniformly on $I$. Stationarity at either extreme and the strictly negative curvature of $B_0$ give $y^\pm=y_2+O_r(p)$, so $z=y_2+O_r(p)$ as well. On this shrinking segment the retained second derivative of the sum is $S_0''(y_2)+O_r(p)$ since $S_0$ is smooth there.

For $l>\lfloor\theta j\rfloor$ use (9) with $v_l=p(y+l\ell_p)=Y+p(w+(l-j)\ell_p)$. If $l\ne j$, then $|v_l-Y|\gg p$, and the upper bound after differentiation costs only polynomial factors times the same geometric tail. No absolute second derivative estimate is needed near $Z_2$. For $l=j$, after discarding the exponentially small regular upper error, the signed terms in (9) give
$$
 \frac{p^{3/2}e^{-j\ell_p}}{k(0)}
   (C_c g_0''(pw)-C_1 g_0''(-pw))
 =\frac{\varepsilon_p e^z}{k(0)}
   (C_c g_0''(w)-C_1 g_0''(-w)).
$$
These estimates hold almost everywhere. For fixed positive $p$ only finitely many terms can meet the compact range of breakpoints and all have absolutely continuous first derivatives. At large deficits the absolute bounds ensure summable tails through order two. Thus $S_p'$ and $B_p'$ are absolutely continuous on the segment.

The chain rule gives $B_p''=G_p''(S_p)(S_p')^2+G_p'(S_p)S_p''$, with $G_p'(S_p)>0$. The smooth part of the upper estimate is $-\kappa+O_r(p)$. The common factor $G_p'(S_p)e^z C_c/k(0)$ in the signed terms equals $A+O_r(p)$ uniformly. Take a fixed sufficiently large $M=M(r)$ and put
$$
 K_p=\kappa-Mp,\qquad C_p=(A+Mp)\varepsilon_p,\qquad
 d_p=d\,\frac{A-Mp}{A+Mp}.
$$
For small $p$, $A-Mp$ and $K_p$ are positive. Bounding the common factor from above on the positive side and from below on the negative side yields
$$
 B_p''(z+w)\le -K_p+C_p g_{d_p}''(w)
 \quad\text{almost everywhere.}
 \tag{10}
$$
The separate choices of coefficient avoid treating a small relative error times an unbounded second derivative as an additive bounded error.

## Sharpness and limiting positions

Apply (5) to the translated segment with $a=y^--z$, $b=y^+-z$. Its endpoints have equal objective values and zero slopes. Because $I$ is short the circular phase diameter equals $(b-a)/\ell_p$. Thus
$$
 \mathcal D(r,p)\le
 \frac{\ell_0}{\ell_p}\frac{C_p^2}{K_p^2 X\varepsilon_p^2}\Gamma(d_p)
 =\Gamma(d)+O_r(p)
$$
by (2). Along a sequence with $\mathcal D\to\Gamma(d)$ the nonnegative deficit in (5) is
$$
 \Gamma(d_p)-\frac{K_p^2}{C_p^2}(b-a)
   =O_r\big(p+|\mathcal D-\Gamma(d)|\big).
$$
The stability estimate and smooth dependence of (3) on $d$, with $C_p^2/K_p^2=X\varepsilon_p^2(1+O_r(p))$, give (8).

For attainment, *Sparse exclusions for every rectangle*, Section 3, gives all but a bounded number of indices in each sufficiently large $[N,2N]$ with a unique exceptional exponent in their window and exactly two maximizing phases. Along these indices the normalized distance tends to $27/16$ if $r\ne r_0$, including $r=1$. At $r_0$ it tends to $S_*^2+T_*^2$ from the two-sided tie. Equation (6) at $d=d_*$ is precisely that tie with $S>0$ and $1<T<9/8$ by (3). Hence its value is $\Gamma(d_*)$. The corresponding exponents tend to zero since $Y/p=j\ell_p+O(1)$. This proves (7) and the attainment required in (8). The strict decrease from Section 1 rules out a subsequence with limit $27/16$ at $r_0$. $\square$
