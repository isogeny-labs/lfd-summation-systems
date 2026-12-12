# Exact maximizing intervals

Use the original limiting densities $f_b$ for $b=2,4$ with the interior endpoint values on $[L_b,C_*]$ as in *Modulus*. Let $c=z_c$ be the contact between prices six and seven in *Regularity*, and write $A$ and $E$ for the analytic factors in (2) there. In particular $A$ is the weighted area for price six alone. Set $\kappa_4=3E(0)/2$ and $\kappa_2=2\kappa_4$.

**Theorem.** For every sufficiently small $\delta>0$ the unique unordered pair maximizing $|f_b(y)-f_b(x)|$ subject to $|y-x|\le\delta$ is $\{c-\delta,c\}$ for both laws. In particular
$$
 \frac{\omega_2(\delta)}2=\omega_4(\delta)
 =\kappa_4\sqrt\delta+A''(c)\delta
     +\frac52 E'(0)\delta^{3/2}+O(\delta^2). \tag{1}
$$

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
and the corresponding leading coefficient doubles for $T_2$. Thus $E'(0)\ne0$ would rule out every Hölder exponent above one half for both derivatives. The sign and nonvanishing estimates for the two new coefficients in (1) remain to be certified.
