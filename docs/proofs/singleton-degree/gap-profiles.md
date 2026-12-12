At a near contact, a negative fractional term can constrain the maximizing offsets to a half-line. We first solve that constrained problem independently of the mesh.

# Two tied maxima on a half-line

Use $g_d,S(d),T(d),\Gamma(d)$ of *Sharp limsup at the coincident aspect*. For $d\ge0$, $K\ge1$ and a lower endpoint $b\in\mathbb R\cup\{-\infty\}$ consider
$$
 a x-K x^2/2+g_d(x),\qquad x\ge b.
$$
Write $u=K^2x$, $B=K^2b$ and $\alpha=Ka$. Multiplication by $K^3$ gives
$$
 \Phi_\alpha(u)=\alpha u-u^2/2+g_d(u),\qquad u\ge B.
$$
Put $H(u)=u-g_d'(u)$, $h=9/16$, $L_0=-S(d)^2$ and $R_0=T(d)^2$.

**Lemma.** For $B\ge h$ the maximum is unique for every slope. For $B<h$ exactly one slope gives multiple global maxima. At that slope the maximizers are exactly $L<h<R$ with $\alpha=H(R)$.

* If $B\le L_0$, then $(L,R)=(L_0,R_0)$.
* If $L_0<B<h$, then $L=B$ and $R$ is the unique root above $h$ of
$$
 g_d(B)-g_d(R)-g_d'(R)(B-R)=(R-B)^2/2. \tag{1}
$$
  For $B=-s^2<0$, $t=\sqrt R$ satisfies
$$
 t^4-t^3+2s^2(t^2-3t/2)+s^4+2ds^3=0.
$$
  For $B=s^2\ge0$ take $s\ge0$ and
$$
 \sqrt R=(1-2s+\sqrt{1+4s})/2 .
$$

The gap in $x$ is $(R-L)/K^2$. It equals $\Gamma(d)/K^2$ up to $B=L_0$ and thereafter decreases continuously and strictly to zero at $h$.

**Proof.** On the negative half-axis $H$ increases strictly. On $[0,h]$ it decreases strictly and on $[h,\infty)$ increases strictly, since there $H(u)=u-3\sqrt u/2$. As $\Phi_\alpha'=\alpha-H$, strict concavity proves the first assertion. For $B<h$, $h$ cannot be a maximum. Even when $\alpha=H(h)$, the derivative is strictly negative just to its left.

Compare the maxima over $[B,h]$ and $[h,\infty)$, allowing $B=-\infty$. Both values are continuous in $\alpha$ by coercivity uniform on compact slope intervals. For sufficiently negative slopes the right maximum is at $h$ and loses to the left. For sufficiently positive slopes the left maximum is at $h$ and loses to the right. At a tie choose maximizers $L<h<R$. Increasing the slope then makes $R$ beat every point on the left since their slopes in $\alpha$ are at most $h$. Decreasing it makes $L$ beat every point on the right. Hence the tie slope is unique. Strict concavity on the right gives just one $R$. On the left strict convexity on $[0,h]$ rules out all points interior to that interval unless they are the domain boundary. When $B<0$ strict concavity on $[B,0]$ gives uniqueness there. Zero cannot be an interior maximum since stationarity would imply $\alpha=0$ and the function would increase immediately to its right.

The unrestricted tie from (6) of *Sharp limsup at the coincident aspect* persists for $B\le L_0$. For $B>L_0$ an interior left maximizer would be negative and stationary, thus strictly beating every deleted point by strict concavity. That would restore the unrestricted tie, which is impossible. Hence $L=B$. Equality of values at $\alpha=H(R)$ gives (1). The derivative in $R$ of $\Phi_{H(R)}(R)-\Phi_{H(R)}(B)$ is $(R-B)H'(R)>0$ for $R>h$, proving uniqueness. Substitution gives the polynomial with $s=\sqrt{-B}$ in the negative case. In the nonnegative case cancellation of $(\sqrt R-s)^2$ gives $(\sqrt R+s)^2=\sqrt R+2s$, yielding the displayed root.

In the active range $\Phi_\alpha'(B)<0$. Equality at negative $B$ would again restore the unrestricted tie, while at nonnegative $B$ it would force increase to the right. Implicit differentiation gives
$$
 \frac{dR}{dB}=\frac{H(R)-H(B)}{(R-B)H'(R)}<0 .
$$
Continuity at $L_0$ follows from the same implicit equation there, with nonzero derivative in $R$. At $B\uparrow h$ the explicit root tends to $\sqrt h$ in the variable $\sqrt R$. This proves the gap assertions. $\square$
