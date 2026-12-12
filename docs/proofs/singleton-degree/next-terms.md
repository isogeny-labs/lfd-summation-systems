# Exact maximizing intervals

Use the original limiting densities $f_b$ for $b=2,4$ with the interior endpoint values on $[L_b,C_*]$ as in *Modulus*. Let $c=z_c$ be the contact between prices six and seven in *Regularity*, and write $A$ and $E$ for the analytic factors in (2) there. In particular $A$ is the weighted area for price six alone. Set $\kappa_4=3E(0)/2$ and $\kappa_2=2\kappa_4$.

**Theorem.** For every sufficiently small $\delta>0$ the unique unordered pair maximizing $|f_b(y)-f_b(x)|$ subject to $|y-x|\le\delta$ is $\{c-\delta,c\}$ for both laws. In particular
$$
 \frac{\omega_2(\delta)}2=\omega_4(\delta)
 =\kappa_4\sqrt\delta+A''(c)\delta
     +\frac52 E'(0)\delta^{3/2}+O(\delta^2). \tag{1}
$$

The new coefficients satisfy
$$
 \begin{aligned}
 558253.60 &< A''(c) < 558253.68,\\
 -88146465540.58 &< \tfrac52 E'(0)<-88146465540.54 .
 \end{aligned} \tag{3}
$$
Thus the normalized modulus approaches its limit from above. The argument gives existence of a common small-distance range, without a numerical lower bound on its length.

## Excluding the rest of the support

Maximizers exist by continuity and compactness. By *Regularity* the tails satisfy $p_2=2p_4$ near $c$ since $c>z^\dagger$. Differentiating $p_4(c-t)=A(c-t)+t^{3/2}E(t)$ for $t>0$ gives
$$
 f_4(c-t)=-A'(c-t)+\tfrac32\sqrt t\,E(t)+t^{3/2}E'(t).
 \tag{2}
$$
On the right $f_4=-A'$. Thus the proposed pair gives the expansion on the right of (1) for the signed difference $f_4(c-\delta)-f_4(c)$, positive for small $\delta$. The ratio-two difference is exactly twice this value.

Fix any open neighborhood of $c$. If arbitrarily short maximizing pairs escaped it, a sequence with $\delta\downarrow0$ would have a subsequence with both points tending to a common $v$ outside that neighborhood. By (2) of *Expansions*, near $v$ the density is Lipschitz plus at most one term $A_{b,-}(v)\sqrt{(v-z)_+}$, as all other terms are smooth there. Take the coefficient to be zero for an unlisted point, including either endpoint. Since the square root of the positive part is half-Hölder with constant one, the limsup of the absolute difference divided by $\sqrt\delta$ is at most $|A_{b,-}(v)|$. The directed table in *Constants* bounds this by $288606$ for ratio four and $577212$ for ratio two, strictly below $\kappa_b$ in each case. This contradicts the lower bound from the proposed pair. Thus every maximizing pair is in the chosen neighborhood once $\delta$ is small enough.

## Strict optimization near the contact

Fix $b$ and write $f=f_b$. Bound $|f'|$ on a small open interval immediately to the right of $c$ by $M$. On the left, analyticity in (2) yields
$$
 f'(c-t)=-\frac{\kappa_b}{2\sqrt t}+O(1),\qquad
 f''(c-t)=-\frac{\kappa_b}{4t^{3/2}}+O(t^{-1/2}).
$$
Choose a neighborhood so short that $-f'>M+1$ and $f''<0$ on its left half. Apply the localization just proved, also requiring $\delta$ shorter than either half. Among intervals ending at or below $c$, moving any positive length interval toward $c$ strictly increases its drop by strict concavity. Extending the length to $\delta$ at fixed right endpoint $c$ strictly increases it again if needed. Continuity gives these comparisons up to $c$.

For an interval $[c-s,c+r]$ with $s\ge0$, $r>0$, $s+r\le\delta$, its absolute difference is at most
$$
 f(c-s)-f(c)+Mr < f(c-\delta)-f(c),
$$
since the extra left segment gains at least $(M+1)(\delta-s)$. An interval wholly on the right gains at most $M\delta$. This proves uniqueness and (1). $\square$

## Consequence for the corrected derivative

At $c$ all terms removed in *Corners* and *Expansions* other than the leading square root are analytic locally, since their centers are distinct from $c$. In particular the corrected remainder $T_4$ satisfies
$$
 T_4'(c-t)-T_4'(c)=-\tfrac{15}4 E'(0)\sqrt t+O(t),
$$
and the corresponding leading coefficient doubles for $T_2$. By (3) this term is nonzero. Consequently the global $C^{1,1/2}$ conclusion of *Corners* is sharp for both functions, even locally at $c$.

# The next contact coefficient

Use the analytic equality curve $x=X(q)$ and its restricted value $M(q)=F_6(q,X(q))$ from *Regularity*. Put $u=q-q_c$ and write
$$
 M(q_c+u)=c+m_2u^2+m_3u^3+m_4u^4+O(u^5),\qquad m_2<0.
$$
Let $Q$ invert $v=\operatorname{sgn}(u)\sqrt{c-M(q)}$ near zero. Then $Q(v)=q_c+dv+ev^2+\ell v^3+O(v^4)$, where comparing powers through four in $c-M(Q(v))=v^2$ gives
$$
 d=(-m_2)^{-1/2},\qquad
 e=\frac{m_3d^2}{-2m_2},\qquad
 \ell=\frac{m_2e^2+3m_3d^2e+m_4d^4}{-2m_2d}.
$$

Put $I(r)=1-r+r\ln r$ and $w(q,x)=1/(xI(2q)\ln 2)$. Evaluate $w$ and the price derivatives below at $(q,X(q))$. For $j=6,7$ write $u_j=1/F_{j,x}$ and let $x_j$ solve $F_j(q,x_j)=M(q)-s$ near $X$. The vertical slopes are positive at contact. By implicit differentiation
$$
 x_j=X-u_j s-\tfrac12 F_{j,xx}u_j^3s^2+O(s^3).
$$
Integrating the weight from $X$ to $x_j$ gives $-wu_j s+D_j s^2+O(s^3)$ with
$$
 D_j=-\tfrac12 wu_j^2(F_{j,xx}u_j+1/X),
$$
since $w_x=-w/X$. Thus for the extra vertical integral $sB(q,s)$ from $x_7$ to $x_6$,
$$
 \begin{aligned}
 B(q,0)&=w(u_7-u_6)=b_0+b_1u+b_2u^2+O(u^3),\\
 b_s&=B_s(q_c,0)=(D_6-D_7)(q_c).
 \end{aligned}
$$
In the fixed-interval formula of *Regularity*,
$$
 E(t)=\int_{-1}^1 (1-y^2) B(Q(\sqrt t\,y),t(1-y^2))Q'(\sqrt t\,y)\,dy,
$$
the coefficient of $v^2$ in $B(Q(v),0)Q'(v)$ is $3\ell b_0+3de b_1+d^3 b_2$. The linear term integrates to zero by oddness. Integrating $y^2(1-y^2)$ and $(1-y^2)^2$ gives
$$
 E(0)=\tfrac43 d b_0,\qquad
 E'(0)=\tfrac4{15}(3\ell b_0+3de b_1+d^3 b_2)+\tfrac{16}{15}d b_s. \tag{4}
$$
This requires the fourth-order restriction of the common value and only the second-order restriction of each reciprocal slope.
