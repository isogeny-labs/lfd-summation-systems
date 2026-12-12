When a second breakpoint approaches the moving inflection, a negative fractional term can create another local maximum. We first determine exactly when three positions tie in the local cubic problem. Realization by the original mesh is a separate question.

# A cubic with a single fractional term

Let $L>0$, $B,G,A\in\mathbb R$ and consider
$$
 P(y)=A y-y^3/6-L(G-y)_+^{3/2},\qquad y\ge B .
$$

**Proposition.** There are at most three global maximizers. All cases with three are obtained by the following construction and positive rescaling of the variable and value. Normalize the middle maximizer to $-1$ and choose
$$
 \sqrt2-1<x<1/2,\qquad
 z=\frac{(1-2x)(1+x)}{2(1-x)},\qquad
 G=-1+z,\quad A=x^2/2,\quad L=\frac{1-x^2}{3\sqrt z}.
 \tag{1}
$$
There is a unique $B<-1$ with $P(B)=P(-1)$. The three maximizing positions are $B,-1,x$.

**Proof.** On each side of $G$ the second derivative is strictly decreasing. To the left it is
$$
 -y-\frac{3L}{4\sqrt{G-y}},
$$
and to the right it is $-y$. Thus on each open piece there is at most one interior local maximum, necessarily of strictly negative second derivative. Indeed at a stationary inflection the derivative is negative on both sides. If $G$ is interior and a maximum, stationarity and the right-hand cubic require $G\ge0$. The right branch is then decreasing and the left derivative falls strictly to zero just before $G$. An earlier interior maximum on the left is impossible by strict decrease of the second derivative. This gives the bound including the possible domain endpoint.

A triple must therefore consist of $B$, an interior maximum $-m<G$ and another interior maximum $t>G$. We have $m>0$ by negative curvature on the left and $t>0$ by negative curvature on the right. Also $G<0$, since for $G\ge0$ the derivative would be negative from just after the first interior maximum through $G$ and decreasing thereafter. Replace $P(y)$ by $P(my)/m^3$ and use the same letters for its coefficients and boundary. Put $x=t/m$, $z=1+G$. Then $0<z<1$ and stationarity and equality of values give
$$
 A=x^2/2,\qquad
 3L\sqrt z=1-x^2,\qquad
 L z^{3/2}=(1-2x)(1+x)^2/6 .
$$
These imply (1) except for the lower bound on $x$. Strictly negative curvature at $-1$ gives $4z<1-x^2$, equivalent after substitution to $x^2+2x-1>0$.

Conversely (1) gives $0<z<1$ and all the displayed stationary and tie equations with negative curvature at both positions. There is just one earlier critical point on $(-\infty,-1)$, a strict minimum. Indeed $P'$ tends to $-\infty$ at the far left, is positive immediately before $-1$, and is strictly concave on $(-\infty,G)$. As $P$ tends to $+\infty$ at the far left, there is just one earlier crossing $B$ at the prescribed value. The function decreases strictly from $-1$ up to $G$ and the cubic on $[G,\infty)$ can attain its maximum only at $G$ or $x$. This proves the claim. $\square$
