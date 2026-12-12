# Separating two sequences of thresholds

We extend the full phase diameter spectrum and its Hausdorff measure test to every open interval of aspects greater than one. Use the base-two rectangle notation of *A gauge test for full-spectrum aspects*, now on $1<r<r_0$. In this range $0<Z_2<Z_1<Y$ since $f(r)>1>f(1+r)$ and the peak lies above $f(r)$. We use the two coordinates
$$
 x(r)=1-Z_2/Y,\qquad y(r)=1-Z_1/Y.
$$
Thus $0<y<x<1$. Here $y$ denotes a ratio, separate from the offset in the scalar objective.

**Lemma.** In every nonempty open subinterval of $(1,r_0)$ one can choose a nondegenerate compact interval with a slightly larger neighborhood on which both first derivatives are bounded away from zero and $y=H(x)$ with $|H''|$ bounded away from zero.

**Proof.** Both ratios are real analytic on $(1,\infty)$ by *Generic law of the base-two switches*, Section 5. There $x\to1$ and $y\to-\infty$ as $r\to\infty$, and $x$ is nonconstant since $Z_2>0$. Consequently no identity $y=A x+B$ holds on any open interval, by analytic continuation. In particular $x'y''-y'x''$ cannot vanish identically, since otherwise $y'/x'$ would be constant on an interval with $x'\ne0$. Remove the discrete zero sets of this expression and of the two first derivatives. The claim follows from $H''=(x'y''-y'x'')/(x')^3$. $\square$

## A count on a curved grid

On such a neighborhood let $V$ be a fixed nondegenerate closed interval of the $x$ coordinate. For $J=j+q_0$ with fixed $q_0$ and integers $j\to\infty$, and for each fixed $0<\delta<1/2$, we have
$$
 \#\{k\in\mathbb Z:k/J\in V,\ \|JH(k/J)\|_{\mathbb R/\mathbb Z}<\delta\}
       =2\delta J|V|+o(J).
 \tag{1}
$$

**Proof.** Fix an integer frequency $h\ne0$ and put $F(t)=hJH(t/J)$. The derivative is bounded and monotone, with $|F''|\asymp_h J^{-1}$ on $JV$. Divide the consecutive integers in $JV$ into blocks of length $B=\lfloor J^{1/3}\rfloor$, allowing a short final block. At any block start $a$, replacing $F(k)$ by its affine Taylor polynomial costs $O_h(B^2/J)$ per exponential $e^{2\pi i F(k)}$.

Take $\xi=J^{-1/6}$. The set of real arguments where $F'$ lies within $\xi$ of an integer consists of $O_h(1)$ intervals of total length $O_h(J\xi)$ by the derivative bounds. Blocks starting there contain $O_h(J\xi+B)$ indices. For each other block the affine sum has absolute value $O(1/\xi)$ by the geometric series formula. Thus the whole sum is
$$
 O_h(J\xi+B+(J/B+1)/\xi+B^2)=O_h(J^{5/6}).
$$
Dividing by the number of indices and using the Fourier criterion for uniform distribution of these finite arrays proves (1), by approximating the arc indicator from above and below by continuous functions and then by trigonometric polynomials. This argument averages over grid labels at each fixed $j$. It makes no distribution assumption on any admissible orbit of arithmetic blocks. $\square$

# Statement and scalar notation

For a finite aspect $r>1$ let
$$
 \begin{aligned}
 c&=1+r,\qquad f(v)=v_+^{3/2}-(v-1)_+^{3/2}-(v-r)_+^{3/2}+(v-c)_+^{3/2},\\
 m_f&=\max f,\quad Y=\ln(m_f/f(c)),\quad Z_1=\ln m_f,\quad Z_2=\ln(m_f/f(r)).
 \end{aligned}
$$
Here $r_0$ is the unique aspect with $f(c)=1$. Let $W_0(v)$ be the width at level $m_f e^{-v}$ with leading square root coefficient $k(0)$ at zero. Use $s$ for the offset in this paper. At the smallest admissible spacing in base two put
$$
 \begin{aligned}
 \ell_p&=\ln(2)/(3-2p),\quad F_p(v)=W_0(pv)/(k(0)\sqrt p),\quad F_0(v)=\sqrt{v_+},\\
 S_p(s)&=\sum_{l\ge0} e^{-l\ell_p}F_p(s+l\ell_p),\qquad
 G_p(v)=F_p^{-1}(e^{-8\ell_p}v),\\
 B_p(s)&=G_p(S_p(s))+8\ell_p-s,\qquad
 t(s)=(B_p(s)+s)/\ell_p\bmod 1.
 \end{aligned}
$$
For small $p>0$ all global maxima have this spacing and offsets interior to a short fixed closed interval $I\subset(0,\ell_0)$ about the limiting optimum $y_2$, with $|I|<\ell_0/10$ and $B_0''<0$ there. The active objective and phase on $I$ are $B_p$ and $t$. Write
$$
 \begin{aligned}
 q_0&=y_2/\ell_0,\quad \kappa=-B_0''(y_2)>0,\quad
 A=G_0'(S_0(y_2))\frac{e^{y_2} f(c)^{3/2}}{k(0)(-f'(c))^{5/2}},\\
 X&=A^2/\kappa^2,\qquad \varepsilon_p=p e^{-Y/p},\qquad
 \mathcal D(r,p)=\frac{\ell_0\operatorname{diam}\mathcal M(r,p)}{X\varepsilon_p^2}.
 \end{aligned}
$$
Here $\mathcal M(r,p)$ denotes the globally maximizing phases, using shortest circular distance. An exponent is exceptional when this diameter is positive. Define $\mathcal F$ on all $r>1$ by requiring that the set of limits of $\mathcal D(r,p)$ along sequences of exceptional $p\to0$ be $[0,27/16]$.

**Theorem.** In every nonempty open $U\subset(1,\infty)$, $\mathcal F\cap U$ contains a dense $G_\delta$ subset of $U$ in its relative topology and has Hausdorff dimension zero. For every continuous nondecreasing gauge $g$ near zero with $g(0)=0$ and $g(t)>0$ for small positive $t$, put
$$
 g_*(t)=t\inf_{0<u\le t}g(u)/u .
$$
Then
$$
 \mathcal H^g(\mathcal F\cap U)=
 \begin{cases}
 0 &\displaystyle\sum_{j\ge1}j\,g_*(e^{-j})<\infty,\\[3pt]
 \infty &\displaystyle\sum_{j\ge1}j\,g_*(e^{-j})=\infty .
 \end{cases}
 \tag{2}
$$
Only the series tail is relevant. When $t/g(t)$ is nondecreasing near zero, $g_*=g$ there. These assertions do not classify the spectrum at $r_0$ or at the square.

The new range is $(1,r_0)$. Both increasing endpoint levels now have larger exponential weights than the far level. Our construction aligns $Z_2$ with $Y$ while keeping every term away from contact with $Z_1$ near the relevant offsets.

# Selecting grid points with the other level separated

Choose a compact interval $P_0$ as in Section 1 inside $(1,r_0)$ and work on a slightly larger compact neighborhood with the same properties. In particular $H$ is analytic by local inversion, $0<c_1\le |x'|\le c_2$, and $x,y,x-y,1-x$ have positive lower bounds. Fix any nondegenerate closed parent interval $P\subset P_0$. Let $V$ be the $x$ image of its middle half. Set $\delta=1/2000$.

**Selection lemma.** For all sufficiently large integers $N$ there is a set of seeds $\rho$ in the middle half of $P$ of length at least $c_1|P|/(8c_2)$, each with integers $N\le j\le2N$ and $k$ satisfying, for $J=j+q_0$,
$$
 |Jx(\rho)-k|\le9/N,\qquad
 \|JH(k/J)\|_{\mathbb R/\mathbb Z}\ge\delta .
 \tag{3}
$$
The threshold for $N$ may depend on $P$.

**Proof.** First remove from $V$ the intervals $|x-a/q|\le1/(qN)$ for integers $1\le q<N/16$ and $a\in\mathbb Z$. For each $q$ at most $q|V|+3$ meet $V$, so the cost is at most $|V|/8+O(\log N/N)$. For each surviving $x$ Dirichlet approximation gives a reduced $a/q$ with $N/16\le q\le N$ and $|qx-a|\le1/N$. This follows by putting the fractional parts of $0,x,\ldots,Nx$ into $N$ equal cells, then reducing the resulting fraction. Choose $0\le l<q$ so $la/q$ is within $1/(2q)$ modulo one of $-(N+q_0)x$. Then $j=N+l$ satisfies the first bound for a nearest integer $k$ since $l|x-a/q|\le1/N$. The seed is within $9/N^2$ of $k/J$ in the $x$ coordinate.

For each $N\le j\le2N$ delete the intervals of radius $9/N^2$ about $k/J$ failing the second bound in (3). Only grid points within $9/N^2$ of $V$ matter and they lie inside the larger coordinate neighborhood eventually. At most $O(1)$ per $j$ are outside $V$. By (1) the total length lost is at most
$$
 \frac{18}{N^2}\sum_{j=N}^{2N}
       (2\delta (j+q_0)|V|+o(j)+O(1))
 =54\delta |V|+o(1).
$$
The error is for this fixed $V$, which suffices as $P$ is chosen before $N$. In particular more than $|V|/4$ survives for large $N$. Every remaining seed has the required pair and the inverse change of variable gives the claimed lower bound. $\square$

# Tuning and transferring the switches

For $z_j(p)=Y/p-j\ell_p$ write $J_j(r)=\{p:z_j(p)\in I\}$ in the small positive exponent range. Fix $0<L<27/16$ and $\eta>0$. We will obtain, at every seed selected in (3), a center $r_j$ with
$$
 |r_j-\rho|\le C/N^2,\qquad
 |r-r_j|\le e^{-B j}\ \Longrightarrow\
 \exists\ p\in J_j(r)\ \text{exceptional with }|\mathcal D(r,p)-L|<\eta .
 \tag{4}
$$
The constants and the lower bound on $N$ for this implication are uniform over all selected pairs in the ambient compact interval.

## Estimates that do not depend on the ordering of the levels

We detail the applicability of the earlier scalar estimates. On our compact neighborhood the three levels and their pairwise distances are bounded away from zero. The peak is nondegenerate and stays away from the breakpoints. By inversion in the signed square root of the logarithmic deficit, $F_p(v)=\sqrt v\,V_0(pv,r)$ for small positive $pv$, with $V_0(0,r)=1$ and uniform analytic bounds. On compact positive deficit ranges both endpoints have spatial slopes bounded away from zero, and their first inverse derivatives and aspect derivatives are continuous and bounded including at the breakpoints. For large deficits $v$ the width and its first two deficit derivatives and first aspect derivative are $O(e^{2v})$ uniformly. This follows from the smaller endpoint $(m_f e^{-v})^{2/3}$ and, for the larger endpoint, the integral of $(3/4)(u-s'-t')^{-1/2}$ over $[0,1]\times[0,r]$ giving $f(u)$ for $u>1+r$. There $f(u)\asymp u^{-1/2}$ at large $u$, $-f'(u)\asymp u^{-3/2}$, $f''(u)=O(u^{-5/2})$ and $\partial_r f(u)=O(u^{-1/2})$.

These are the bounds used in *Resonant switches*, Section 2. They give uniform geometric tails for values and for first derivatives in spacing and interior offset, with the weights absorbing polynomial factors and the extra $e^{2v}$. Thus the strict limiting branch gap and negative spacing derivative near the unique limiting maximizing pair persist as in *Maximum width over all phases*. The reduction of Section 2 here holds uniformly, all maximizing offsets tend to $y_2$ and $\partial_r B_p(s)=O(1)$ at each fixed small $p$ and fixed offset $s\in I$. Indeed the normalized peak formula also controls the aspect derivative and $p^{-1/2}\ll\sqrt u$ when $pu$ is bounded below. The inverse in $G_p$ has uniformly bounded derivatives on the needed compact positive input range.

When $p\asymp j^{-1}$ cut the sum after $\lfloor\theta j\rfloor$ for a fixed sufficiently small $\theta>0$. The retained terms use only the peak formula. Derivatives of any fixed order in $p,s,r$ cost polynomial factors in the index times $e^{-l\ell_0}$. The discarded value and first offset derivative are exponentially small in $j$. In particular
$$
 B_p'=B_0'+O(j^{-1})\quad\text{uniformly on } I
 \tag{5}
$$
by integrating the retained mixed derivative from $p=0$ and using the limiting geometric tails.

## Alignment with controlled displacement

Use the boundary $b$ and slope $\alpha$ of *Full spectrum*, Section 3, for which
$$
 \phi_\alpha(u)=\alpha u-u^2/2+(u_+)^{3/2},\qquad u\ge b
$$
has just the global maxima $b,b+L$. The derivative at $b$ and the curvature at $b+L$ are strictly negative. Put $d=Y-Z_2$ and $a(r)=\kappa X(\alpha-Yb/d)$. This is bounded uniformly on the compact neighborhood.

Set $n=j-k$, so $0<n<j$ for large $N$ by (3). For each aspect near $\rho$ solve $p\ell_p=d/k$ and note that $p\asymp j^{-1}$ and $p'(r)=O(1/j)$. The aligned offset is
$$
 z=z_j(p)=Z_2/p-n\ell_p=\ell_p(k/x(r)-j).
$$
At $r=\rho$ the grid estimate (3) gives $z=y_2+O(1/j)$. Over the neighborhood, $z'$ has constant sign and size comparable to $j$ by $|x'|\ge c_1$ and $k\asymp j$. Hence within $O(j^{-2})$ of the seed we can sweep $[y_2-M/j,y_2+M/j]$ for any sufficiently large fixed $M$. By (5) and $B_0''(y_2)<0$, choose $M$ so the continuous expression $B_p'(z)-a(r)\varepsilon_p^2$ has opposite strict signs at these endpoints. Choose a zero $r_j,p_*$ and write $\epsilon=\varepsilon_{p_*}(r_j)$. At this center
$$
 B_{p_*}'(z_j(p_*))=a(r_j)\epsilon^2,\qquad
 Y/(p_*\ell_{p_*})=J+O(1/j),\qquad
 \epsilon\asymp j^{-1} e^{-j\ell_0}.
 \tag{6}
$$
The second relation follows from $z_j(p_*)=y_2+O(1/j)$, and the last from $Y/p_*=j\ell_0+O(1)$.

The inverse square displacement is essential. Since $x(r_j)=k/J+O(N^{-2})$ and $H'$ is bounded, we have
$$
 \frac{Y-Z_1}{p_*\ell_{p_*}}
   =(J+O(1/j))H(x(r_j))=JH(k/J)+O(1/j).
$$
Its distance from integers is at least $\delta/2$ by (3) for large $N$.

## The strongly weighted but separated term

At $r_j$ set
$$
 p=p_*+h p_*^2\epsilon^2,\qquad
 h=Xb/d+\lambda,\quad |\lambda|\le\gamma,\qquad
 w=s-z_j(p),\quad \Delta=Z_2/p-n\ell_p-z_j(p).
 \tag{7}
$$
Here $\gamma$ is a small fixed constant. Uniformly, $\Delta/\epsilon^2=dh+o(1)$, $z_j(p)-z_j(p_*)=(-Yh+o(1))\epsilon^2$ and $\varepsilon_p/\epsilon\to1$. The quotient just tested for $Z_1$ changes by $O(\epsilon^2)$ since its $p$ derivative is $O(j^2)$. For $|w|\le a_0$ with fixed sufficiently small $a_0<\delta\ell_0/10$, all deficits
$$
 v_l=Y+p(w+(l-j)\ell_p)
$$
therefore satisfy $|v_l-Z_1|\gg p$. Also $|v_l-Y|\gg p$ for $l\ne j$ and $|v_l-Z_2|\gg p$ for $l\ne n$. We can take the offset neighborhood interior to $I$.

Continue the decreasing inverse in term $j$ from deficits below $Y$ and the increasing inverse in term $n$ from above $Z_2$, deleting the fractional powers at $c$ and $r_j$ locally as in *Resonant switches*, Section 4. Denote the modified sum by $S^0$ and the resulting objective at $z_j(p)+w$ by $B^0(p,w)$. No third continuation is needed. In particular a term with exponent weight about $e^{-Z_1/p}$, though much larger than $e^{-Y/p}$, enters the regular sum with bounded total derivative cost. On compact positive ranges inverse second derivatives grow at most as the inverse square root of distance to a breakpoint. After the two continuations the cost there is at most $O(p^{-1/2})$ in the deficit derivatives. Thus beyond the cutoff of (5) the tail through order two at fixed original offset is bounded by a sum of polynomial factors in $l,j$ times $e^{-(1-2p)l\ell_p}$, exponentially small in $j$. With the retained estimates this gives
$$
 B^0_{ww}=B_0''(z_j(p)+w)+o(1),\qquad
 \partial_p B^0_w(p,0)=(\kappa Y+o(1))/p^2
$$
in the moving coordinate. The second formula uses $z_j'=-Y/p^2-j\ell_p'$ and an $O(1)$ mixed derivative in the original coordinate. The two deleted corrections have zero first derivatives at $(p_*,0)$, so (6) yields
$$
 B^0_w(p,0)=\epsilon^2(a(r_j)+\kappa Y h+o(1)).
 \tag{8}
$$

## Global comparison and stability

Put $g_+(u)=(u_+)^{3/2}$. The exact sum equals
$$
 S^0+\frac{p e^{-j\ell_p}}{k(0)}g_+(w)L_c(\sqrt{p w_+})
     -\frac{p e^{-n\ell_p}}{k(0)}g_+(\Delta-w)L_2(\sqrt{p(\Delta-w)_+}).
$$
Both factors $L_i$ are analytic near zero and start at $f(v)^{3/2}/|f'(v)|^{5/2}$ for $v=c,r_j$ respectively. This is the local inverse calculation of *Coincident breakpoints*, Section 3, applied at the two separate terms. Each true endpoint increases relative to its continuation on the active side. The increasing endpoint is subtracted in the width. The ratio $p e^{-j\ell_p}/\epsilon$ tends to $e^{y_2}$, while $p e^{-n\ell_p}/\epsilon$ diverges uniformly since $d$ is bounded below. Passing the increment through $G_p$ multiplies it by the mean of $G_p'$ along the input segment, bounded above and away from zero.

Relative to $B^0(p,0)$ the full objective on the offset neighborhood is at most
$$
 C\epsilon^2|w|-c_3 w^2+C\epsilon |w|^{3/2}
$$
for some $c_3>0$, by (8), negative regular curvature and omission of the negative correction. At $w=\Delta=O(\epsilon^2)$ the negative term vanishes and the relative value is at least $-C'\epsilon^4$. Every maximizing offset is in the neighborhood by uniform localization. These estimates force $|w|=O(\epsilon^2)$ even for offsets within $o(\epsilon^4)$ of the maximum in value, since such offsets must also approach $y_2$ by uniform convergence.

Keep the exponent interval and coordinate of (7) fixed at the tuned center when perturbing the aspect. For $B>4\ell_0$ and $|r-r_j|\le e^{-Bj}$ the change of the full objective throughout $I$ is $O(e^{-Bj})=o(\epsilon^4)$ by the aspect derivative bound. Thus each perturbed maximizing offset is within the preceding error of the tuned maximum in value. The change in the true $z_j$ is $O(j e^{-Bj})$ so the interval stays in $J_j(r)$. Moreover the new normalization satisfies
$$
 X(r)\varepsilon_p(r)^2/(X(r_j)\epsilon^2)\to1
$$
by smooth dependence and the $O(j e^{-Bj})$ change in $Y/p$ due to the perturbation.

For bounded $v=w/\epsilon^2$ subtract $B^0(p,0)$ and divide by $\epsilon^4$. At the tuned aspect we obtain
$$
 (a(r_j)+\kappa Y h)v-\kappa v^2/2 +A g_+(v)+o(1)
 -C_j(p,v)\frac{p e^{-n\ell_p}}{\epsilon}
             g_+(\Delta/\epsilon^2-v).
 \tag{9}
$$
Here $C_j$ stays bounded above and away from zero and the additive error tends uniformly to zero. This follows by integrating (8) with the regular curvature estimate and using that the mean derivative of $G_p$ tends to $G_0'(S_0(y_2))$ there. The final term is kept exact.

Along any sequence, take a subsequence on which $r_j$ and $\lambda$ converge. Read coefficients in the next limit at their limiting arguments. By the diverging penalty any limit of scaled maximizing offsets satisfies $v\ge dh$, including for perturbed maximizers by the value comparison. Comparing to $\max(v',\Delta/\epsilon^2)$ for each feasible limiting competitor $v'$ proves optimality on that half-line, since these competitors have zero penalty. Put $u=v/X$ and divide by $\kappa X^2$. The resulting objective and constraint are
$$
 \phi_{\alpha+Y\lambda/X}(u),\qquad u\ge b+d\lambda/X.
 \tag{10}
$$
Indeed $A=\kappa\sqrt X$ and $a/(\kappa X)=\alpha-Yb/d$.

At $\lambda=0$ the two candidates in (10) are the boundary and $b+L$. The derivative of the interior value minus the boundary value is
$$
 (YL-d\phi_\alpha'(b))/X>0 .
$$
By *Full spectrum*, Section 3, for $\gamma>0$ sufficiently small the only candidates are the continuing boundary and the stationary maximum. Their strict derivative and curvature signs and the strict value derivative persist uniformly by compactness. The two candidates stay in the interiors of fixed disjoint small closed neighborhoods of $b,b+L$, and only the left wins for $\lambda<0$, only the right for $\lambda>0$.

By the subsequence comparison, for all sufficiently large $N$ every perturbed global maximizer lies in one of these neighborhoods in coordinate $w/(X(r_j)\epsilon^2)$. At the parameter endpoints only the corresponding side occurs. Projecting the compact graph of maximizers restricted to each neighborhood onto $[-\gamma,\gamma]$ gives two nonempty closed sets covering the interval. They intersect by connectedness. At every such crossing the parameter tends to zero as $N\to\infty$, since no other limiting parameter admits both sides. The extreme maximizing points in the scaled coordinate therefore approach $b,b+L$. Their phase distance is exactly the difference of their offsets divided by $\ell_p$, by equality of objective values and the shortness of $I$. They realize the diameter. The normalization comparison proves $\mathcal D\to L$ at all these crossings, uniformly by the subsequence argument. This proves (4), without assuming uniqueness of the crossing or of a maximum within either region. $\square$

# Measure and category on the whole aspect range

## Lower bound and category

For fixed $P,L,\eta$ as above, choose a maximal $N^{-2}$-separated subfamily of the centers in (4), finite by boundedness. Intervals of radius $(C+1)/N^2$ about them cover all seeds from (3). There are therefore at least
$$
 \frac{c_1}{16c_2(C+1)}|P|N^2
$$
selected centers. They lie within $C/N^2$ of the middle half of $P$. For large $N$ the closed intervals of length $e^{-2BN}$ centered there are inside $P$ and have the prescribed switch property by (4) since $j\le2N$. This is exactly the spacing lemma in *A gauge test*, Section 3, with constants independent of the parent $P$ and an onset allowed to depend on it. Above $r_0$ that paper proves the same lemma.

Choose targets $L_m$ dense in every tail in $(0,27/16)$ and use switch tolerance $1/m$ with index at least $m$. In any regular compact interval $P_0$ from either range let $E_m$ be the aspects realizing this requirement. If $t/g(t)$ is nondecreasing near zero and $\sum j g(e^{-j})$ diverges, the weighted construction of *A gauge test*, Sections 1 and 4, gives infinite Hausdorff $g$-measure to $\bigcap_m E_m$. Its only geometric inputs are the families just obtained, with inverse square spacing, exponentially small lengths and at least $a_m|P|N^2$ members for each fixed parent and all sufficiently large $N$. In particular it permits the onset in (1) to depend on $V$. Any member of the intersection attains every target limit by subsequences, including both endpoints. Indeed $j\ge m$ forces $p\to0$ at each fixed aspect. The universal upper bound of *Full spectrum*, Section 2, rules out other limits. Every nonempty open $U$ contains a regular compact subinterval on one side of $r_0$, which suffices for this lower bound.

For each $m$ the interior in $U$ of the set satisfying the same switch requirement is dense in $U$, by applying the interval construction inside any open subinterval away from $r_0$. Use the common $I$ from the limiting scalar problem and restrict to small positive $p$. The Baire intersection of these open dense sets lies in $\mathcal F\cap U$ by the same subsequence argument.

## Upper bound and general gauges

We spell out why the cover of *Logarithmic Hausdorff measure*, Section 3, is available below $r_0$. Use the same finite-sum center $\widehat p_j$, defined by $z_j(p)=\widehat s_j(p)$ where the maximizing offset $\widehat s_j$ uses the cutoff of (5). On compact regular intervals,
$$
 T_{i,j}=\frac{Z_i-Y}{\widehat p_j\ell_{\widehat p_j}}
     =(Z_i/Y-1)(j+\widehat s_j(\widehat p_j)/\ell_{\widehat p_j}),\qquad
 T_{i,j}'=j(Z_i/Y)'+O(1).
$$
The retained mixed derivatives are bounded and the truncated curvature stays negative, so the first derivatives of $\widehat s_j$ are bounded. The center equation has $p$ derivative of order $j^2$ in magnitude and aspect derivative $O(j)$, giving $\widehat p_j'=O(1/j)$. This proves the displayed estimates without an ordering condition.

For each fixed aspect other than $r_0$, *Switching*, Sections 3–4, puts every sufficiently small exceptional exponent in a window $J_j$ with $|p-\widehat p_j|\ll j^{-2}e^{-\gamma' j}$ for some $\gamma'>0$ and every maximizing offset within $O(\varepsilon_p^2)$ of $z_j(p)$. If both tests $\|T_{i,j}\|\ge e^{-\tau j}$ hold for $0<\tau<\min(\gamma',\ell_0,\theta\ell_0/2)$, then throughout $|w|\le e^{-2\tau j}$ at that exponent the deficits stay at distance $\gg j^{-1}e^{-\tau j}$ from both increasing breakpoints. The parameter change costs only $O(e^{-\gamma' j})$ in each quotient. After continuation of the far endpoint the cost from inverse second derivatives is at most a polynomial in $j$ times $e^{\tau j/2}$ on compact positive deficit ranges. The tail beyond $\theta j$ absorbs it by the bound with weights $e^{-l\ell_0/2}$ from (5). Thus the same regular curvature and rescaled objective in *Generic law*, Sections 3–4, apply. The limiting diameter along these exceptional exponents is $27/16$. Neither the sign of $Z_i-Y$ nor its ordering relative to the other increasing level enters this argument.

Hence a full-spectrum aspect in these compact intervals must fail one of the tests infinitely often for some $\tau=1/k$, $k$ a positive integer. The derivative bounds and monotonicity cover each failing set by $O(j)$ intervals of length $O(e^{-\tau j}/j)$. When $\sum jg(e^{-j})$ converges, so does $\sum jg(e^{-\tau j/2})$ by dyadic grouping as in *A gauge test*, Section 1. The tail covers give zero measure. The argument above $r_0$ is the same as in that paper. Countably many compact intervals suffice after omitting the countable critical sets and $r_0$, which cost zero for every gauge in the theorem. Taking $g(t)=t^s$ for each $0<s\le1$ proves the dimension assertion.

Finally $g_*\le g$ and $g_*(s)\le g_*(t)\le(t/s)g_*(s)$ for $0<s<t$, by splitting the infimum at $s$. Thus $g_*$ is continuous and either zero near zero or a positive gauge satisfying the ratio condition. On the line $\mathcal H^{g_*}\le\mathcal H^g\le2\mathcal H^{g_*}$ by splitting interval hulls of diameter $t$ into at most $2t/u$ pieces of length at most $u$ and taking the infimum with summable errors. This includes the zero case. Applying both estimates with $g_*$ proves (2). $\square$

# Verification and interpretation

## Reproduction

Use Python 3.10 or later with assertions enabled in the proof directory.

    python3 verify_diameter_spectrum.py | diff - diameter-spectrum-checks.txt
    python3 verify_spectrum_gauges.py | diff - spectrum-gauges-checks.txt
    python3 verify_two_thresholds.py | diff - two-thresholds-checks.txt

The last script uses the rational model $H(x)=x^2$, $q_0=1/7$ on $[1/4,3/4]$ to test the grid operations. It computes the exact union of deleted intervals at $N=128,256,512,1024$ and rounds down only for the reported fractions. It checks 1,413 Dirichlet witnesses satisfying both tests and 5,988 endpoint perturbations of the second quotient. These are model checks of the inequalities. For the actual rectangle curve the proof uses the nonvanishing analytic determinant in Section 1 and the uniform estimates of Section 4.

## Scope

Equation (2) concerns the aspect variable of the scalar problem at $\tau=p$, $\beta=0$. It gives a local measure law and a category conclusion without identifying the aspect or arithmetic type of either actual optimizer. Infinite local measure does not imply membership of any given aspect. We have not determined exact multiplicity at all excluded indices. The result uses no distribution assumption for the prescribed block orbit.

The arithmetic interpretation has a separate gauge on shifts. Retain the assumptions of *Generic law*, Section 6, including irrational $\sigma$, fixed positive $s$ and lower height $h$ in that setting, divergence at every positive cutoff and summability for the grouped peaks above $h/2$. For a prescribed first sequence, suppression means finite Hausdorff measure in the shift gauge on some open arc of fixed second shifts at the specified exact limsup height. By *Exact supremum of suppressed interval widths*, the supremal normalized width $\ln(H/h)/p$ obtainable by choosing the first sequence equals the minimum of the scalar phase width over the nonempty compact divergent phase set. Each nonempty compact subset of $\mathcal M(r,p)$ thus gives the scalar maximum. In particular either extreme singleton and the pair are possible abstract phase sets at the constructed switches. For the pure power gauge the continued fraction examples of *Generic law* allow each such finite prescription separately at fixed exponent, with arbitrarily rapid denominator growth.

Under the divergence test almost every sequence of independent uniform first shifts has no suppressed height by *Exact positive heights*. Infinite measure on every open arc does not imply membership of any particular second shift. By *Dual sums* the original recursion uses the pair of zero shifts. Neither the abstract examples nor the result on independent first shifts classifies that pair.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ above are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
