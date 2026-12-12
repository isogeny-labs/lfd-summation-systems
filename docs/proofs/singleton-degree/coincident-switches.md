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

# An explicit aspect with one coincident pair

Retain the symbols of *Generic law*. For side lengths $1,r$ the rectangle function is
$$
 f(x)=x_+^{3/2}-(x-1)_+^{3/2}-(x-r)_+^{3/2}+(x-1-r)_+^{3/2}.
$$
The far value $f(c)=(1+r)^{3/2}-1-r^{3/2}$ at $c=1+r$ increases strictly from $2\sqrt2-2$ to infinity for $r>1$. Take the unique $r=r_0>1$ where it is $1=f(1)$. Then $Z_1=Y=\ln m$ for $m=\max f$. The value $b=f(r)=r^{3/2}-(r-1)^{3/2}$ increases strictly from one and is below $m$ since $f'(r)>0$. Hence
$$
 R=Z_2/Y=1-\frac{\ln b}{\ln m}\in(0,1).
$$

**Lemma.** At this aspect $R$ is irrational.

**Proof.** Put $q=\sqrt r$. Squaring $(1+r)^{3/2}=2+r^{3/2}$ gives
$$
 P(q)=3q^4-4q^3+3q^2-3=0.
$$
The polynomial is irreducible over the rationals. Modulo 11 the remainder of $X^{121}-X$ upon division by $P(X)$ is $4X^3+3X^2+X-2$, coprime to $P$ by the Euclidean algorithm. This excludes every linear or quadratic factor, since all their irreducible roots lie in the field with 121 elements.

Write $x_0\in(r,c)$ for the maximum point. Stationarity gives $\sqrt{x_0}=\sqrt{x_0-1}+\sqrt{x_0-r}$, so
$$
 c-x_0=2\sqrt{(x_0-1)(x_0-r)},\qquad
 x_0=(c+2\sqrt{r^2-r+1})/3.
$$
The difference of cubes gives $m=3\sqrt{x_0}\sqrt{x_0-1}\sqrt{x_0-r}$. Thus $m^2=9x_0(c-x_0)^2/4$ belongs to $K=\mathbb Q(q,\sqrt{r^2-r+1})$.

There is a real embedding of $K$ sending $q$ to a root of $P$ in $(-1,0)$. Indeed the endpoint signs are opposite and irreducibility gives the embedding of $\mathbb Q(q)$. The radicand $r^2-r+1$ stays strictly positive, so the embedding extends into the reals. Under it $r-1$ is negative. Consequently $r-1$ is not a square in $K$. The involution of $K(\sqrt{r-1})$ over $K$ sends $b=q^3-(r-1)\sqrt{r-1}$ to a strictly larger positive number. A rational log ratio would give $b^{2n}=m^{2k}$ for positive integers $n,k$. Applying the involution fixes the right side and increases the left, a contradiction. $\square$

**Corollary.** For any fixed $M>0$ the indices satisfying
$$
 \left\|\frac{Z_2-Y}{\widehat p_j\ell_{\widehat p_j}}\right\|_{\mathbb R/\mathbb Z}
 \ge j^{-M}
 \tag{3}
$$
have natural density one.

**Proof.** The finite-sum center equation of *Generic law* gives the expression inside the norm as
$$
 (R-1)\left(j+\widehat y_j(\widehat p_j)/\ell_{\widehat p_j}\right)
 = (R-1)j+(R-1)y_2/\ell_0+o(1).
$$
For every nonzero integer frequency the normalized exponential sum of the affine part tends to zero by the geometric sum formula. The vanishing perturbation changes its average by $o(1)$ at each fixed frequency. By Weyl's criterion the sequence is uniformly distributed modulo one, so the upper density of failures is at most $2\delta$ for any fixed $0<\delta<1/2$, by eventual containment in the arc of radius $\delta$. Let $\delta$ tend to zero. This concerns consecutive integer switch indices $j$ only. It uses no distribution hypothesis on any admissible orbit of arithmetic blocks. $\square$
