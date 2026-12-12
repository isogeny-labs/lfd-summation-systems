# A sharp bound from both tangent lines

The two subsequential limits in *Resonant switches and a second gap limit* suggest asking which other limits are possible. We begin with an inequality that retains the curvature of the positive fractional power while permitting arbitrary additional concave terms.

Let $g(x)=(x_+)^{3/2}$ and write
$$
 R(a,b)=g(b)-g(a)-g'(a)(b-a).
$$
For $a<b$, $L=b-a$, one has
$$
 \min\{R(a,b),R(b,a)\}\le \frac{3\sqrt3}{8}\,L^{3/2},
 \tag{1}
$$
with equality precisely at $b=3L/4$.

**Proof.** Scale by $L$ and put $u=b/L$. For $u\le0$ both remainders vanish. For $0<u\le1$ their normalized values are
$$
 u^{3/2},\qquad \sqrt u(3/2-u).
$$
The smaller increases up to $u=3/4$ and decreases thereafter, since the second expression is strictly decreasing above $1/2$. For $u>1$ the normalized second remainder is
$$
 R(u,u-1)=\int_0^1 \frac{3v}{4\sqrt{u-1+v}}\,dv<1/2.
$$
This proves (1). $\square$

**Corollary.** Let $F$ have absolutely continuous first derivative on $[a,b]$, with equal values and zero derivatives at both endpoints. Suppose for some $K,C>0$ that $F''\le -K+C g''$ almost everywhere there. Then
$$
 b-a\le\frac{27C^2}{16K^2}.
 \tag{2}
$$
Indeed $F(x)+Kx^2/2-Cg(x)$ is concave by integration of its second derivative. Its supporting lines at the two ends give $KL^2/2\le C R(a,b)$ and $KL^2/2\le C R(b,a)$. Apply (1) and square. The constant is attained by $F(x)=-27x/64-x^2/2+g(x)$ at $a=-27/64$, $b=81/64$ with $K=C=1$, by direct substitution.
