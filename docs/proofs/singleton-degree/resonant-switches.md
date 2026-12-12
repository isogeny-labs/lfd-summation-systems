# A switch on a moving half-line

The determinant bound in *Sparse exclusions for every rectangle* leaves open the behavior of the maximizing phases at excluded indices. We investigate the effect of aligning an increasing breakpoint and the far breakpoint in different summands. First we solve the proposed limiting problem.

Let $A,\kappa,Y>0$, $0<Z<Y$, and put $d=Y-Z$, $X=A^2/\kappa^2$. Consider
$$
 \Psi_h(x)=\left(-\frac{A^2}{2\kappa}+\kappa Y h\right)x
              -\frac{\kappa}{2}x^2+A(x_+)^{3/2},
 \qquad x\ge d h .
 \tag{1}
$$

**Lemma.** At $h=0$ the only global maxima are $0$ and $X$. For all sufficiently small negative $h$ there is a unique maximum at $d h$. For all sufficiently small positive $h$ there is a unique maximum near $X$, converging to $X$ as $h\downarrow0$.

**Proof.** For $x\ge0$ the exact identity
$$
 \Psi_h(x)=-\frac{\kappa}{2}x(\sqrt x-\sqrt X)^2+\kappa Y h x
$$
proves the assertion at zero. For $h<0$ all nonnegative arguments give nonpositive values, while on $[d h,0]$ the derivative is bounded above by $-A^2/(2\kappa)+\kappa Z h<0$. Thus the left endpoint strictly wins. For $0<h<X/d$, the point $X$ is feasible and gives $\kappa Y h X$. Every feasible point below $X$ has strictly smaller value by the identity. On $[X,\infty)$ the curvature is at most $-\kappa/4$, and the derivative at $X$ is $\kappa Y h>0$. The unique maximizing point therefore lies between $X$ and $X+4Yh$. $\square$

The resulting separation in the scaled offset at the tie is $X$. The corresponding unconstrained model in *Generic law of the base-two switches* gives $27X/16$. A transfer to the scalar width problem must account for the origin of the half-line constraint and for the global maximizing offsets.
