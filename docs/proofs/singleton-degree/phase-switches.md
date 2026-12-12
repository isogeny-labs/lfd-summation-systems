# The far edge of the central rectangle

Use *Maximum width over all phases* in base two with fixed nondegenerate central rectangle. In the reversed coordinate of *Worst-case gauge law* divide out the positive prefactor and put
$$
 f(x)=x_+^{3/2}-(x-a)_+^{3/2}-(x-b')_+^{3/2}+(x-c)_+^{3/2},
 \qquad 0<a\le b',\quad c=a+b'.
$$
Write $m=\max f$. The maximum lies strictly between $b'$ and $c$, with $f$ strictly increasing and then strictly decreasing on its positive support. For $v>0$ the two solutions of $f(x)=m\exp(-v)$ are $x_-(v)<x_+(v)$, and the central width $W_0(v)$ is their difference $x_+(v)-x_-(v)$. This is unchanged by the coordinate reversal or by cancellation of the prefactor. Define
$$
 Y=\ln(m/f(c)),\qquad
 s_c=-f'(c)>0,\qquad A_c=f(c)/s_c .
$$
The number $Y$ is finite and positive since $f(c)>0$ lies strictly below the peak.

**Lemma.** At the far breakpoint, as $u\downarrow0$,
$$
 W_0(Y+u)=W_0(Y)+W_0'(Y)u+
             \frac{A_c^{3/2}}{s_c}\,u^{3/2}+O(u^2).
 \tag{1}
$$
At every other fixed $v>0$ the right-hand expansion after the linear term has remainder $O_v(u^2)$. Both statements include rectangles with equal sides and coincidences of the two inverse branches' breakpoint levels.

**Proof.** The positive-support slopes away from the peak are nonzero on both branches. The implicit inverses are continuously differentiable there. At the right endpoint $x_+(Y)=c$, for $w>0$ small,
$$
 f(c+w)=f(c)-s_c w+w^{3/2}+O(w^2).
$$
Putting $w=x_+(Y+u)-c>0$ gives $w=A_c u+o(u)$ by the inverse derivative. Substitution first gives $w=A_c u+O(u^{3/2})$ and then $w=A_c u+(A_c^{3/2}/s_c)u^{3/2}+O(u^2)$. At any other fixed positive level parameter the right endpoint is on an analytic portion of the decreasing branch.

The left endpoint moves to smaller $x$ when $v$ increases. Even if it starts exactly at $a$ or $b'$, every fractional power turning on at that point vanishes on the side traversed. The remaining formula extends analytically through the endpoint with positive derivative, giving a right-hand expansion of $x_-(v+u)$ with quadratic remainder after the linear term. Thus there is no competing fractional power from this branch on the right, proving (1). $\square$

# A switch at every sufficiently large index

Put $\ell_p=\ln(2)/(3-2p)$, $\ell_0=\ln(2)/3$, and
$$
 F_p(x)=\frac{W_0(px)}{k(0)\sqrt p},\qquad
 S_p(y)=\sum_{n\ge0}\exp(-n\ell_p)F_p(y+n\ell_p),
$$
where $k(0)$ is the leading square root coefficient of $W_0$ at zero. We take $F_p$ zero for nonpositive arguments. By *Maximum width over all phases*, the global maximizing spacing for sufficiently small $p>0$ is $\ell_p$. All maximizing offsets lie in the interior of a fixed closed interval $I=[l,r]\subset(0,\ell_0)$ around the unique limiting offset
$$
 0.03272418363763<y_2<0.03272418363764 .
$$
Shrink $I$ so that $r-l<\ell_0/4$ and on $I$ the only active branch is $-8$ for all small $p$. Thus the objective on this interval is
$$
 B_p(y)=G_p(S_p(y))+8\ell_p-y,\qquad
 G_p(s)=F_p^{-1}(\exp(-8\ell_p)s).
 \tag{2}
$$
The phase is $(B_p(y)+y)/\ell_p$ modulo one. In particular two distinct maximizing offsets in $I$ yield distinct maximizing phases. These are global statements about the scalar roots $D_p$ in the preceding paper.

**Switch theorem.** For every fixed nondegenerate central rectangle, for every sufficiently large integer $j$ there exists $p_j>0$ with two global maximizing offsets $y_j^-,y_j^+$ satisfying
$$
 y_j^-<Y/p_j-j\ell_{p_j}<y_j^+ .
 \tag{3}
$$
The $p_j$ can be chosen in disjoint intervals tending to zero. In particular there is no positive threshold below which the base-two maximizing phase is always unique.

## A forbidden maximizing offset

For fixed small $p>0$ put $z_j(p)=Y/p-j\ell_p$. If $z_j(p)\in I$, then the right-hand expansion of $S_p$ there has the strictly positive coefficient
$$
 \exp(-j\ell_p)\,\frac{p A_c^{3/2}}{s_c k(0)}
 \tag{4}
$$
on the $3/2$ power of the offset increment. This follows for the $j$th term by (1). The other arguments are distinct, so any finite number of other terms have only a quadratic remainder on the right after the linear term. The assertion includes any simultaneous contact with $a$ or $b'$.

To justify the infinite sum, for $v$ large one has
$$
 |W_0(v)|+|W_0'(v)|+|W_0''(v)|\ll\exp(2v).
 \tag{5}
$$
Indeed the large solution $x_+(v)$ is comparable to $\exp(2v)$ by the rectangle kernel bounds. For large $x$ the function $f$ is a positive multiple of the integral of $(x-s-t)^{-1/2}$ on $[0,a]\times[0,b']$. Thus $-f'(x)\asymp x^{-3/2}$ and $f''(x)=O(x^{-5/2})$. Differentiating $f(x_+(v))=m\exp(-v)$ twice gives $x_+'(v),x_+''(v)=O(\exp(2v))$. The small solution is $(m\exp(-v))^{2/3}$ eventually. This proves (5). For fixed $p$ the far tail and its first two derivatives are therefore bounded termwise on $I$ by a constant depending on $p$ times $\exp(-(1-2p)n\ell_p)$. The remaining terms are continuously differentiable by the inverse formulas.

On a compact neighborhood of the sum values in (2), $G_p$ is smooth with positive derivative for small $p$. In fact the sums tend uniformly to the positive continuous limiting sum, and $F_p$ tends with two derivatives on compact positive arguments to $\sqrt x$ by the analytic peak expansion of *Minimum width over all phases*. Hence $G_p$ tends there with two derivatives to $s\mapsto\exp(-16\ell_0)s^2$. In particular the $3/2$ coefficient in (2) is (4) times a strictly positive factor. At an interior maximum the first derivative would vanish and this term would force larger values immediately on the right. Thus $z_j(p)$ is never a global maximizing offset. This uses a one-sided expansion at each fixed exponent. No uniform radius of dominance of (4) is required.

## Compactness in the exponent

For large $j$, $z_j(p)$ is strictly decreasing from $+\infty$ to below $l$ on the small positive exponent range. Let $J_j$ be the closed interval on which $l\le z_j(p)\le r$. Its endpoints satisfy $p\sim Y/(j\ell_0)$. The intervals are disjoint since adjacent offsets at the same $p$ differ by $\ell_p>r-l$.

On $J_j\times I$ the graph of the global maximizers over $I$ is compact by joint continuity and compactness of $I$. Its intersection with $y\le z_j(p)$ and its intersection with $y\ge z_j(p)$ have closed projections to $J_j$. The projections cover $J_j$ and each is nonempty, since at the left end all maximizers lie strictly to the left of the threshold and at the right end they all lie strictly to its right. Connectedness forces an intersection. At such a $p_j$ the forbidden-offset argument rules out equality, giving (3). This argument does not assume any continuous choice of maximizing offsets. $\square$
