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
