# The two-sided limiting problem

In *Generic law of the base-two switches*, formula (5) depends on separating the increasing and decreasing inverse breakpoints. We investigate an aspect ratio for which they coincide. First consider the proposed local model independently of the geometric argument.

**Lemma.** Let $\kappa,A,D>0$. The real function
$$
 \Phi_a(x)=a x-\frac{\kappa}{2}x^2+A(x_+)^{3/2}-D((-x)_+)^{3/2}
$$
has exactly one global maximizer except at a unique slope
$$
 -\frac{A^2}{2\kappa}< a_D <-\frac{27A^2}{64\kappa}.
$$
There the maximizers are $-s^2$ and $t^2$, where
$$
 \begin{aligned}
 a_D&=-\kappa s^2-\tfrac32 D s=\kappa t^2-\tfrac32 A t,\\
 \kappa s^4+D s^3&=\kappa t^4-A t^3,\qquad
 s>0,\quad A/\kappa<t<9A/(8\kappa).
 \end{aligned}
 \tag{1}
$$
Their separation satisfies
$$
 0<s^2+t^2<\frac{27 A^2}{16\kappa^2}.
 \tag{2}
$$
Every global maximizer for every slope is nonzero and has strictly negative second derivative.

**Proof.** The objective tends to minus infinity in both directions. Zero cannot maximize, by the derivative for $a\ne0$ and by the positive fractional term for $a=0$. For $a\ge0$ the negative side is increasing and the positive side has one stationary point, a strict maximum.

For $a<0$ the unique negative maximum occurs at $-s^2$ where $a=-\kappa s^2-3Ds/2$. A positive maximum must have $x=t^2$ with $a=\kappa t^2-3At/2$ and $t>3A/(4\kappa)$. The smaller root gives a minimum and a double root gives no extremum. The respective curvatures are $-\kappa-3D/(4s)$ and $-\kappa+3A/(4t)$. At the two stationary maxima the values are
$$
 \tfrac12(\kappa s^4+D s^3),\qquad
 \tfrac12(\kappa t^4-A t^3).
$$
Where both exist the second value minus the first has derivative $t^2+s^2>0$ in $a$ by stationarity. At $a=-A^2/(2\kappa)$ the positive maximum has $t=A/\kappa$ and value zero, below the negative maximum. At $a=-27A^2/(64\kappa)$ we have $t=9A/(8\kappa)$. The positive value equals the negative maximum for $D=0$ by (1) of *Generic law*. Introducing $D>0$ strictly lowers the value at the new negative maximizer compared with its value for $D=0$, which itself is at most the old negative maximum. Thus the difference changes sign exactly once. Finally
$$
 s^2+t^2<t^2-a_D/\kappa=\frac{3At}{2\kappa}
              <\frac{27A^2}{16\kappa^2}.
$$
This proves (1) and (2). $\square$
