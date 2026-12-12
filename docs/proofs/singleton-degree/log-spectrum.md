# A counting criterion for a logarithmic measure lower bound

We show that the full-spectrum aspects above the coincident aspect have infinite local logarithmic Hausdorff measure up to and including exponent two, and zero measure above two. For $s>0$ use the Hausdorff gauge $g_s(t)=(\log(1/t))^{-s}$ near zero, with $g_s(0)=0$. We first isolate the counting estimates needed to detect a set that is small even among sets of Hausdorff dimension zero.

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

# Exponential stability of prescribed gaps

Fix $0<L<27/16$ and $\eta>0$. Write $d=Y-Z$. We prove that for all large $j$ and any $\rho\in P_0$ there is an aspect $r_j$ within $K/j$ of $\rho$ such that
$$
 |r-r_j|\le e^{-B j}
 \quad\Longrightarrow\quad
 \exists\ p\in J_j(r)\ \text{exceptional with }|\mathcal D(r,p)-L|<\eta .
 \tag{5}
$$
The constants $B,K$ and onset can be chosen independently of $\rho$.

## Tuning at the center

For $\phi_\alpha(u)=\alpha u-u^2/2+g_+(u)$ use the boundary $b$ and slope $\alpha$ from *Full spectrum*, Section 3, giving exactly two maxima on $u\ge b$, at $b$ and $b+L$. They have $\phi_\alpha'(b)<0$ and $\phi_\alpha''(b+L)<0$. Under the changes
$$
 \alpha\mapsto\alpha+Y\lambda/X,\qquad b\mapsto b+d\lambda/X
 \tag{6}
$$
the right stationary value minus the boundary value has strictly positive derivative $(Y L-d\phi_\alpha'(b))/X$ at zero. All coefficients range over compact sets with $Y,d,X$ bounded away from zero. Thus there are fixed disjoint small closed intervals about $b,b+L$ and a common $\gamma_0>0$ so that throughout $|\lambda|\le\gamma_0$ the two candidates lie in their respective interiors. Only the left wins at negative $\lambda$, only the right at positive $\lambda$. Indeed the slope and curvature signs persist and the value derivative remains positive by continuity uniformly on this compact family.

Choose $j-n$ nearest to $(1-R_2(\rho))(j+y_2/\ell_0)$. Along the equation $p\ell_p=d/(j-n)$ we have
$$
 z_j(p)=Z/p-n\ell_p=\ell_p\left((j-n)/(1-R_2)-j\right).
$$
The common offset starts a bounded distance from $y_2$ at $\rho$ and has aspect derivative of fixed sign with magnitude comparable to $j$ by the lower bound on $|R_2'|$ and $p'(r)=O(1/j)$. Within $K/j$ of $\rho$ it therefore sweeps a fixed interval about $y_2$ interior to $I$. Since $a(r)=\kappa X(\alpha-Yb/d)$ is uniformly bounded, the opposite signs of $B_p'(z_j(p))-a(r)\varepsilon_p^2$ at the two ends persist by the uniform convergence in Section 2. Choose a zero $r_j,p_*$ there. With $\epsilon=\varepsilon_{p_*}(r_j)$ this gives
$$
 B_{p_*}'(z_j(p_*))=a(r_j)\epsilon^2,\qquad
 z_j(p_*)\to y_2,\qquad
 \epsilon\asymp j^{-1}e^{-j\ell_0}.
 \tag{7}
$$
All bounds are uniform, the last because $p_*\asymp j^{-1}$ and $Y/p_*=j\ell_{p_*}+O(1)=j\ell_0+O(1)$.

## Perturbing the objective

With the aspect still at $r_j$ put
$$
 p=p_*+h p_*^2\epsilon^2,\qquad h=Xb/d+\lambda,\quad
 |\lambda|\le\gamma_0,\qquad u=\frac{y-z_j(p)}{X\epsilon^2}.
 \tag{8}
$$
In (8) evaluate the geometry at $r_j$. Keep this exponent interval and coordinate convention fixed as the aspect is perturbed. We show that any maximizing offset for the perturbed problem is within $o(\epsilon^4)$ of the unperturbed maximum **in objective value** at the same $p$.

At fixed offset $y\in I$ and fixed exponent $p$ as in (8), the aspect derivative of the branch is uniformly bounded. For small deficits the normalized peak formula gives the asserted summable derivative bounds. On compact positive deficit intervals the endpoints have bounded aspect derivatives by implicit differentiation, even at breakpoints since the original function is jointly $C^1$ with nonzero spatial slopes. At large $v$ the smaller endpoint is $(m_f e^{-v})^{2/3}$. For the larger one use
$$
 f(x)=\tfrac34\int_0^1\int_0^r (x-s-t)^{-1/2}\,dt\,ds\qquad(x>c).
$$
At large $x$ this gives $|\partial_r f(x)|=O(x^{-1/2})$, $-f'(x)\asymp x^{-3/2}$ and $x\asymp e^{2v}$ at the level in question. Hence the derivative of this endpoint at fixed $v$ is $O(e^{2v})$. With $v=p(y+l\ell_p)$ bounded below away from zero, $p^{-1/2}\ll\sqrt{y+l\ell_p}$, so the differentiated summands still have a common summable geometric majorant times a polynomial. The factor $k(0)$ and the inverse in $G_p$ have bounded aspect derivatives on the needed ranges. This proves the derivative bound.

Take $B>4\ell_0$. By (7) the change of $B_p$ under $|r-r_j|\le e^{-Bj}$ is $O(e^{-Bj})=o(\epsilon^4)$ uniformly on $I$. The claimed value comparison follows by applying this estimate at both maximizing arguments. The offset $z_j(p)$ changes by $O(j e^{-Bj})$, leaving it interior to $I$, and the true normalization $X(r)\varepsilon_p(r)^2/(X(r_j)\epsilon^2)$ tends uniformly to one by (8) and the bounded derivative of $Y$.

## Persistence of a global tie

We give the subsequence argument to include these approximate maximizing points. Along any sequence with $j\to\infty$, pass to a subsequence with $r_j\to\rho_*$ on the compact neighborhood and $\lambda\to\lambda_*$. The uniform estimates of *Resonant switches*, Section 4, as applied in *Full spectrum*, Section 4, hold at the tuned aspects. Their hypotheses here are (7), alignment of $n,j$, bounded $h$, and positive lower bounds on $Z,Y-Z,Z_1-Y$. In particular any third breakpoint near the offset has coefficient $O(p e^{-Z_1/p})=o(\epsilon)$, and after retaining its initial slope its remainder on the scaled region is $o(\epsilon^4)$.

For clarity, at $w=y-z_j(p)$ the unperturbed value relative to the reference of *Resonant switches*, (11), is bounded above locally by
$$
 C\epsilon^2|w|-c_1 w^2+C\epsilon |w|^{3/2},\qquad c_1>0.
$$
At $w=\delta=Z/p-n\ell_p-z_j(p)=O(\epsilon^2)$ it is at least $-C'\epsilon^4$. All perturbed maximizers first satisfy $w=o(1)$ by uniform localization. The value comparison then forces $w=O(\epsilon^2)$. On bounded $x=w/\epsilon^2$ the value relative to that reference divided by $\epsilon^4$ is
$$
 (a+\kappa Y h)x-\kappa x^2/2+A g_+(x)+o(1)
 -C_j(p,x)\frac{p e^{-n\ell_p}}{k(0)\epsilon}
               g_+(\delta/\epsilon^2-x),
$$
where $C_j$ is bounded above and away from zero, $\delta/\epsilon^2=dh+o(1)$ and the penalty coefficient tends uniformly to infinity. The $o(1)$ error in maximizing this expression still forces feasibility in the limit. Comparison with $\max(x',\delta/\epsilon^2)$ for each feasible limiting competitor $x'$ then gives limiting optimality. After $x=Xu$ the limit problem is exactly (6) at $\rho_*,\lambda_*$ by (8).

Consequently for all sufficiently large $j$, uniformly over the seeds $\rho$ and allowed perturbations, all global maximizing $u$ are interior to the two fixed candidate intervals. At $-\gamma_0$ only the left interval occurs and at $\gamma_0$ only the right. For each fixed perturbation the compact maximizing graph on this parameter interval projects from the two regions onto two closed nonempty sets covering the interval. They intersect by connectedness. At any such crossing $\lambda$ must tend to zero along the subsequences above, since otherwise the limiting problem has just one winner. The least and greatest rescaled maximizers therefore tend to $b,b+L$. As the phase diameter is the offset diameter divided by $\ell_p$ and the normalization ratio tends to one, the diameters at all these crossings tend to $L$ in normalized units. This proves (5) by contradiction along subsequences. It does not require uniqueness of the crossing.

# Counting separate intervals of switches

Fix a nondegenerate closed $P\subset P_0$ and keep $L,\eta$ fixed. For each $j\in[N,2N]$ choose seeds $\rho$ spaced by $(2K+2)/j$ in the middle half of $P$, taking a full grid there. For sufficiently large $N$ depending on $P$, (5) produces at least $c_2 |P|j$ centers at each index, each within $K/j$ of its seed. At that index they have spacing at least $2/j$. The constant $c_2>0$ is independent of $P$. All centers have room in $P$ for intervals of length $e^{-2BN}$ centered there, and every aspect in each such interval has the switch from (5). Before any thinning we have at least $c_2|P|N^2$ centers counting multiplicities. Each test interval of length $t$ meets at most $O(N^2 t+N)$ centers by summing the spacing estimate at each index.

## Uniform control of clustering across indices

At a tuned center $r_j$ equation (7) implies
$$
 |T_{2,j}(r_j)-(n-j)|\ll e^{-\nu' j}
 \tag{9}
$$
for some uniform $\nu'>0$. In fact $B_{p_*}'(z_j(p_*))=O(\epsilon^2)$ and the discarded first derivative is exponentially small by Section 2. The negative curvature bound of the truncated branch then places $z_j(p_*)$ within $O(e^{-\nu' j})$ of $\widehat y_j(p_*)$, reducing $\nu'$ as necessary. The derivative bound on $z_j-\widehat y_j$ gives $|p_*-\widehat p_j|=O(j^{-2}e^{-\nu' j})$. The derivative of $(Z-Y)/(p\ell_p)$ costs $O(j^2)$ and this quotient equals $n-j$ at alignment. This proves (9) without assuming $p_*$ itself is exceptional.

We need a uniform form of the determinant bound in *Sparse exclusions*. Write $T_j=T_{2,j}$. On the chosen compact interval we have
$$
 T_j(r)=\lambda(r)j+\mu(r)+\frac{b_1(r)}{j}
       +\frac{b_2(r)}{j^2}+\frac{b_3(r)}{j^3}+O(j^{-4}),
 \qquad
 b_1=\frac{(Z-Y)q_1}{\ell_0}.
 \tag{10}
$$
Here $q_1$ is the first correction in (2) of *Sparse exclusions*, strictly negative there. All coefficients are continuous, $|b_1|$ has a positive lower bound, and the remainder is uniform. To verify uniformity, the retained summand bounds in Section 2 through order five and the strictly negative curvature give four bounded derivatives of $\widehat y_j(p)/\ell_p$ for $0\le p\le C/j$. At zero its first three derivatives and value have exponentially small errors from their limiting coefficients by geometric tails and implicit differentiation. Thus its cubic Taylor polynomial with limiting coefficients approximates it with error $O(p^4+e^{-\nu''j})$ uniformly. The center equation $p\ell_p(1+(\widehat y_j(p)/\ell_p)/j)=Y/j$ has derivative bounded below by $\ell_0/2$ for large $j$. Replacing the ratio by that polynomial gives an analytic implicit solution in $1/j$ with uniform Taylor estimates by compactness. The replacement changes the root by $O(j^{-6})$. Substituting gives (10) as in *Sparse exclusions*, Section 2.

At any one aspect, the number of $j\in[N,2N]$ with $\|T_j\|<j^{-4}$ is bounded by a uniform constant. Indeed the smooth part in (10) as a function of a real index has half second derivative of fixed sign and magnitude between $c_3 N^{-3}$ and $c_4 N^{-3}$ on this range for large $N$, with $c_3,c_4>0$ independent of aspect. At any three hits the integer ordinates nearest $T_j$ have second divided difference differing from that for the smooth part by $O(N^{-4})$ since spacings are at least one. Thus the determinant with rows $(1,j,\operatorname{nint}(T_j))$ is nonzero. On a subinterval of length $\delta N$ it is at most $(c_4+o(1))\delta^3$ in absolute value, by the product of the three spacings and the mean value theorem for divided differences. Choose $\delta$ small enough that this is less than one. Integrality rules out triples in each such subinterval, giving the bound.

Now in any interval of length $2N^{-6}$ containing centers, evaluate all their tests at the aspect of one of those centers. By (3) and (9) the errors from integers there are $O(e^{-\nu' N}+N^{-5})<j^{-4}$ for large $N$. The determinant bound applies, and the fixed-index spacing permits at most one center per index in that interval. Greedily select a center and discard all remaining ones within $N^{-6}$, repeating until exhausted. Only a bounded number are removed per selection. The retained centers have mutual distances at least $N^{-6}$, count $\gg |P|N^2$ and the previous local upper count. All constants may depend on the target and tolerance and the ambient compact interval, independently of $P$.

## Completing (2)

Choose a sequence $L_m$ in $(0,27/16)$ dense in every tail, for example successive repetitions of growing finite lists of rationals. Let $E_m$ consist of aspects in $P_0$ having an exceptional exponent in some $J_j$, $j\ge m$, with normalized diameter within $1/m$ of $L_m$. The preceding count with $N\ge m$ supplies the families in Section 1, with $C_m=2B$. Every aspect in the intersection realizes every limit in the closed interval by taking subsequences of targets and using $j\ge m$, which forces $p\to0$. The universal upper bound of *Full spectrum*, Section 2, rules out any other limit. Therefore $\bigcap_m E_m\subset\mathcal F\cap U$ when $P_0\subset U$. The lemma proves infinite measure even for $g_2$, completing (2). $\square$

# Verification and interpretation

## Reproduction

Use Python 3.10 or later with assertions enabled in the proof directory.

    python3 verify_sparse_switches.py | diff - sparse-switches-checks.txt
    python3 verify_diameter_spectrum.py | diff - diameter-spectrum-checks.txt
    python3 verify_log_spectrum.py | diff - log-spectrum-checks.txt

The last checker uses exact rational arithmetic and base-two logarithms in the finite mass examples. This changes the gauge by a constant factor. It tests 45 nested grid configurations in which all earlier grids recur at finer scales, discarding 59,276 previously selected centers and selecting 183,918 centers over all the examples. It checks the mass and scale inequalities for 45 scenarios and 1,388 intermediate scales, representing very small lengths by their logarithms. It also checks greedy thinning of 16,680 perturbed model centers for $T_j(r)=jr+1/j$. The finite examples test the counting operations. The placement of actual switches and the infinite measure assertion use the analytic and measure arguments above.

## Scope

The gauge in (2) measures **aspects** of the scalar problem at $\tau=p$ and $\beta=0$. The critical exponent is two even though the usual Hausdorff dimension of $\mathcal F$ is zero by *Generic law*. Infinite local measure does not establish membership of a specified aspect. No arithmetic type or aspect is asserted for either actual optimizer, and the construction uses no distribution assumption on an admissible block orbit.

The arithmetic interpretation has a separate gauge on shifts. Retain the assumptions of *Generic law*, Section 6, including irrational $\sigma$, fixed positive $s$ and lower height $h$ in that setting, divergence at every positive cutoff and summability for the grouped peaks above $h/2$. For a prescribed first sequence, suppression means finite Hausdorff measure in the shift gauge on some open arc of fixed second shifts at the specified exact limsup height. By *Exact supremum of suppressed interval widths*, the supremal normalized width $\ln(H/h)/p$ obtainable by choosing the first sequence equals the minimum of the scalar phase width over the nonempty compact divergent phase set. Each nonempty compact subset of $\mathcal M(r,p)$ thus gives the scalar maximum. In particular either extreme singleton and the pair are possible abstract phase sets at the constructed switches. For the pure power gauge the continued fraction examples of *Generic law* allow each such finite prescription separately at fixed exponent, with arbitrarily rapid denominator growth.

Under the divergence test almost every sequence of independent uniform first shifts has no suppressed height by *Exact positive heights*. Infinite measure on every open arc does not imply membership of any particular second shift. By *Dual sums* the original recursion uses the pair of zero shifts. Neither the abstract examples nor the result on independent first shifts classifies that pair.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ above are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
