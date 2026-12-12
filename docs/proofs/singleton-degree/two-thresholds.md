# Separating two sequences of thresholds

Use the base-two rectangle notation of *A gauge test for full-spectrum aspects*, now on $1<r<r_0$. In this range $0<Z_2<Z_1<Y$ since $f(r)>1>f(1+r)$ and the peak lies above $f(r)$. We use the two coordinates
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

**Theorem.** In every nonempty open $U\subset(1,\infty)$, $\mathcal F\cap U$ contains a relatively dense $G_\delta$ set and has Hausdorff dimension zero. For every continuous nondecreasing gauge $g$ near zero with $g(0)=0$ and $g(t)>0$ for small positive $t$, put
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

These are the bounds used in *Resonant switches*, Section 2. They give uniform geometric tails for values and for first derivatives in spacing and interior offset, with the weights absorbing polynomial factors and the extra $e^{2v}$. Thus the strict limiting branch gap and negative spacing derivative near the unique limiting maximizing pair persist as in *Maximum width over all phases*. The reduction of Section 2 here holds uniformly, all maximizing offsets tend to $y_2$ and $\partial_r B_p(s)=O(1)$ at fixed $p,s\in I$ with $p$ small, where only $s$ is restricted to $I$. Indeed the normalized peak formula also controls the aspect derivative and $p^{-1/2}\ll\sqrt u$ when $pu$ is bounded below. The inverse in $G_p$ has uniformly bounded derivatives on the needed compact positive input range.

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
