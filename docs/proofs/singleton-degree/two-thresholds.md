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
