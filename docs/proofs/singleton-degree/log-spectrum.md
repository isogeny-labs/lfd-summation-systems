# A counting criterion for a logarithmic measure lower bound

For $s>0$ use the Hausdorff gauge $g_s(t)=(\log(1/t))^{-s}$ near zero, with $g_s(0)=0$. We first isolate the counting estimates needed to detect a set that is small even among sets of Hausdorff dimension zero.

**Lemma.** Let $P_0$ be a nondegenerate compact interval and $E_m$ a sequence of subsets of $P_0$. Suppose for each $m$ there are constants $a_m,B_m,C_m>0$ with the following property. In each nondegenerate closed interval $P\subset P_0$, for all sufficiently large integers $N$ depending on $P,m$, there are at least $a_m |P|N^2$ closed intervals of length $e^{-C_m N}$ contained in $P\cap E_m$. Their centers have mutual distances at least $N^{-6}$ and each interval of length $t$ contains at most $B_m(N^2 t+N)$ centers of this family. Then
$$
 \mathcal H^{g_s}\left(\bigcap_{m\ge1}E_m\right)=\infty
 \qquad (0<s\le2).
$$

**Proof.** It suffices to prove infinite measure for $g=g_2$. Shorten $P_0$ so $t/g(t)$ is increasing on the relevant range. We construct a nested probability measure $\mu$, starting with mass one on $P_0$. The endpoint requires using many index ranges inside each parent. Set $D_m=\max(1,8B_m/a_m)$ and $\xi_m=2^{-m}/D_{m+1}$.

Given a generation $m-1$ parent $P$, abbreviate $a_m,B_m,C_m$ by $a,B,C$. First choose a positive integer $M$ so large that
$$
 \frac{4 C^2\mu(P)}{M a|P|}\le\xi_m.
 \tag{1}
$$
Next take $N$ sufficiently large and use the families at $N_i=2^i N$, $0\le i<M$. Let $\Delta=N_{M-1}^{-6}/4$. Select in increasing order of $i$ exactly $\lfloor a |P|N_i^2/2\rfloor$ intervals of each family, avoiding centers within $\Delta$ of previously selected centers. This is possible since each previous center rules out at most one current center, and the total previously selected is at most $a |P|N_i^2/6$ by the geometric series. We may take every selected count at least $a|P|N_i^2/4$. All selected centers have spacing at least $\Delta$. As $M$ is already fixed we can require $e^{-CN}<\min(\Delta/4,|P|/2)$.

These selections are the children of $P$. Assign mass $\mu(P)/M$ to each family and divide equally within it. Each child $Q$ in family $i$ has
$$
 \mu(Q)\le\frac{4\mu(P)}{M a |P|N_i^2}
          \le \xi_m\,g(|Q|),
$$
by (1). The tree gives a probability on infinite paths and hence a probability on the nested compact limit, contained in every $E_m$.

To check all scales, take an interval of length $0<t<|P_0|$ meeting the limit. Descend from the root while it meets only one child carrying the limit in that interval and this child has length greater than $t$. This terminates since lengths at least halve. At the stopping parent $P$ in generation $m-1$ we have $t<|P|$. If just one child carries the intersection, its mass is at most $\xi_m g(t)$. Otherwise $t\ge\Delta/2$ and the centers of the children meeting the interval lie in a segment of length at most $2t$. Summing the local counts times the individual masses gives
$$
 \mu(\text{interval})\le
 \frac{4 B\mu(P)}{M a |P|}\sum_{i=0}^{M-1}(2t+1/N_i)
 \le D_m\frac{\mu(P)}{|P|}(t+1/N).
$$
For $t\ge1/N$ and $m\ge2$ this is at most $2D_m\xi_{m-1}g(t)$ by monotonicity of $t/g(t)$. For $\Delta/2\le t<1/N$ require at construction that
$$
 2D_m\mu(P)/(|P|N)\le 2^{-m}g(\Delta/2).
$$
This is possible because $M$ was fixed before $N$, so $g(\Delta/2)$ decays only logarithmically in $N$. The stopping generation tends uniformly to infinity as $t\downarrow0$ by finiteness, positive child lengths and positive gaps at each finite stage. Since $D_m\xi_{m-1}=2^{1-m}$, the mass of each such interval is $o(g(t))$ uniformly. Singletons have zero mass. Summing over interval hulls in any sufficiently fine cover gives infinite $g$-measure. The smaller exponents have larger gauges. $\square$

# The full-spectrum set

Use the base-two scalar problem in *Full spectrum of phase diameters*. Normalize the sides to $1,r$, write $g_+(x)=(x_+)^{3/2}$ and put
$$
 \begin{aligned}
 c&=1+r,\qquad f(x)=g_+(x)-g_+(x-1)-g_+(x-r)+g_+(x-c),\qquad m_f=\max f,\\
 Y&=\ln(m_f/f(c)),\qquad Z_1=\ln m_f,\qquad Z=Z_2=\ln(m_f/f(r)).
 \end{aligned}
$$
Take $r>r_0$ where $r_0$ is the unique aspect with $f(c)=1$. Thus $0<Z<Y<Z_1$. With $W_0(v)$ the width at level $m_f e^{-v}$ and $k(0)$ its leading square root coefficient, set
$$
 \begin{aligned}
 \ell_p&=\ln(2)/(3-2p),\qquad F_p(u)=W_0(pu)/(k(0)\sqrt p),\qquad F_0(u)=\sqrt{u_+},\\
 S_p(y)&=\sum_{l\ge0}e^{-l\ell_p} F_p(y+l\ell_p),\qquad G_p(s)=F_p^{-1}(e^{-8\ell_p}s),\\
 B_p(y)&=G_p(S_p(y))+8\ell_p-y,\qquad t(y)=(B_p(y)+y)/\ell_p\bmod 1.
 \end{aligned}
$$
All global maxima for small positive $p$ have spacing $\ell_p$ and offsets interior to a fixed short closed interval $I\subset(0,\ell_0)$ about the limiting optimum $y_2$. There $B_p$ and $t$ are the objective and phase. This reduction and $C^1(I)$ convergence to $B_0$ are uniform on compact aspect intervals by *Resonant switches*, Section 2. Take $I$ small enough that $B_0''<0$ throughout and $|I|<\ell_0/10$.

Write $\mathcal M(r,p)$ for the set of maximizing phases and call $p$ exceptional when its circular diameter is positive. Define
$$
 \begin{aligned}
 \kappa&=-B_0''(y_2),\qquad
 A=G_0'(S_0(y_2))\frac{e^{y_2} f(c)^{3/2}}{k(0)(-f'(c))^{5/2}},\\
 X&=A^2/\kappa^2,\qquad \varepsilon_p=p e^{-Y/p},\qquad
 \mathcal D(r,p)=\frac{\ell_0\operatorname{diam}\mathcal M(r,p)}{X\varepsilon_p^2}.
 \end{aligned}
$$
Let $\mathcal F$ consist of the aspects $r>r_0$ at which the set of subsequential limits of $\mathcal D$ over exceptional $p\to0$ is the full interval $[0,27/16]$.

**Theorem.** In every nonempty open interval $U\subset(r_0,\infty)$,
$$
 \mathcal H^{g_s}(\mathcal F\cap U)=
 \begin{cases}
 \infty & 0<s\le 2,\\
 0 & s>2 .
 \end{cases}
 \tag{2}
$$

## Compact intervals and finite sums

Put $R_i=Z_i/Y$. By *Generic law of the base-two switches*, Section 5, both ratios are nonconstant real analytic on $(1,\infty)$. Omit the countable sets where either derivative vanishes. The rest is covered by countably many compact intervals on slightly larger neighborhoods of which both derivatives are bounded away from zero. Each open $U$ contains such a nondegenerate compact interval in its interior. Work on one of these neighborhoods with compact closure, writing $P_0$ for the inner interval.

Set $z_j(p)=Y/p-j\ell_p$ and $J_j=\{p:z_j(p)\in I\}$ for small $p>0$. Use a fixed sufficiently small $\theta>0$ and truncate $S_p$ after $l=\lfloor\theta j\rfloor$. Let $\widehat y_j(p)$ maximize the truncated objective on $I$ and $\widehat p_j$ solve $z_j(\widehat p_j)=\widehat y_j(\widehat p_j)$. Then
$$
 \begin{aligned}
 T_{i,j}(r)&=\frac{Z_i-Y}{\widehat p_j\ell_{\widehat p_j}}
    =(R_i-1)\left(j+\frac{\widehat y_j(\widehat p_j)}{\ell_{\widehat p_j}}\right),\\
 T_{i,j}'(r)&=jR_i'(r)+O(1).
 \end{aligned}
 \tag{3}
$$
On $J_j$, $p\asymp j^{-1}$ uniformly. We recall the uniform estimates justifying (3) and the counts below.

* The normalized peak expansion $F_p(u)=\sqrt u\,V(pu,r)$ is analytic in deficit and aspect locally at zero after removing $\sqrt u$, by inversion in the signed square root of the log deficit at the nondegenerate maximum. Compactness gives a common range for all retained terms and $0\le p\le C/j$ with $C$ fixed large enough to include $J_j$, by reducing $\theta$. Derivatives of any fixed order in $y,p,r$ on $I$ cost polynomial factors in $l$ times $e^{-l\ell_0}$. The inverse in $G_p$ has uniformly bounded derivatives on the compact positive input range.
* The truncated curvature stays strictly negative and the endpoint slope signs persist. Its unique stationary point has bounded first $p,r$ derivatives by implicit differentiation. The derivative in $p$ of $z_j-\widehat y_j$ is negative of size comparable to $j^2$, and the endpoint signs on $J_j$ are opposite. Thus the center is unique with $\widehat p_j'=O(1/j)$ by the $O(j)$ aspect derivative of this difference. This gives (3).
* The discarded tail in value and first offset derivative costs $O(e^{-\nu j})$ for some $\nu>0$. Its deficits are bounded away from zero for $p\in J_j$. On compact positive ranges the width and first derivative are uniformly bounded even at breakpoints, and at large $v$ they are $O(e^{2v})$ by *Resonant switches*, Section 2. Hence polynomial factors in $j,l$ times $e^{-(1-2p)l\ell_p}$ suffice.

# Upper estimate by exponentially short covers

Suppose on $P_0$ the inequalities
$$
 \|T_{i,j}(r)\|_{\mathbb R/\mathbb Z}\ge e^{-\tau j}
 \qquad (i=1,2)
 \tag{4}
$$
hold at a large index. We verify that for sufficiently small $\tau>0$ this weaker test still gives the limiting diameter $27/16$ along such indices. We need this implication separately for each fixed aspect. Hence $\tau$ may be chosen from a countable list decreasing to zero, with its choice depending on the aspect.

By *Switching of the maximizing phase in base two*, Sections 3–4, every sufficiently small exceptional exponent belongs to a window $J_j$. There all exceptional exponents are within $O(j^{-2} e^{-\gamma j})$ of $\widehat p_j$ for some $\gamma>0$ and all their maximizing offsets satisfy $|w|=|y-z_j(p)|=O(\varepsilon_p^2)$. Take $0<\gamma'<\min(\gamma,2\ell_0)$ and $0<\tau<\min(\gamma',\ell_0,\theta\ell_0/2)$. Replace the box in *Generic law*, (6), by
$$
 |p-\widehat p_j|\le j^{-2} e^{-\gamma' j},\qquad |w|\le e^{-2\tau j}.
$$
It still contains every exceptional parameter and every fixed bounded range of $w/\varepsilon_p^2$, since $Y/p=j\ell_p+O(1)$ there. The quotient in (4) changes by $O(e^{-\gamma' j})$ with $p$. Thus the deficits $Y+p(w+(l-j)\ell_p)$ stay at distance $\gg j^{-1}e^{-\tau j}$ from both increasing breakpoints and, for $l\ne j$, at distance $\gg j^{-1}$ from $Y$.

After continuing the decreasing endpoint in term $j$ as in *Generic law*, the only additional cost through two derivatives on compact positive deficit ranges is at most $O(j^{1/2}e^{\tau j/2})$ from the inverse square root singularities. For the discarded tail this factor times a polynomial in $j,l$ times $e^{-l\ell_0/2}$ is summable with exponentially small sum by the choice of $\tau$. The retained terms and the single far fractional power are unchanged. This gives the regular curvature estimate and the same rescaled objective as in (7)–(10) there. In particular stationarity at a maximizing point bounds the rescaled slope, and the two extreme maximizing points cannot coalesce in the limit by strict negative curvature in a neighborhood of every limiting maximum. The two-maxima calculation of *Generic law* gives $\mathcal D\to27/16$.

Every member of $\mathcal F\cap P_0$ must therefore fail (4) infinitely often for some $\tau=1/k$, $k$ a positive integer. By (3), for fixed $\tau$ the failing sets at index $j$ are covered by $O(j)$ intervals of length $O(e^{-\tau j}/j)$. Their total $g_s$ cost over all large $j$ is bounded by a constant times $\sum j^{1-s}$. For $s>2$ the tail cost tends to zero. The countable choices of $\tau$ and compact intervals, and restoration of the countable critical sets, prove the zero assertion of (2).
