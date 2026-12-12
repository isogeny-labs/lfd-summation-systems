# Sharp modulus of continuity of the limiting densities

Use the continuous densities $f_b$ of *Density* on $[L_b,C_*]$, assigning the one-sided limits at both endpoints. Define
$$
 \omega_b(\delta)=\sup_{\substack{s,t\in[L_b,C_*]\\ |t-s|\le\delta}}|f_b(t)-f_b(s)|.
$$

## The lower bound

Let $z_c$ be the sixth and seventh price contact of *Regularity*. From its analytic factors, differentiation on the lower side gives
$$
 f_b(z_c-\delta)-f_b(z_c)=\kappa_b\sqrt{\delta}+O(\delta),
 \qquad
 \kappa_4=\tfrac32 E(0),\quad \kappa_2=3E(0).
$$
Here $212951.13752<E(0)<212951.13754$. The analytic background changes by $O(\delta)$, and the overlap correction is absent in this neighborhood. Thus $\liminf_{\delta\downarrow0}\omega_b(\delta)/\sqrt\delta\ge\kappa_b>0$. Neither law admits an exponent larger than one half.

## Short intervals for a single phase

Let $P_i(u,V_i)$ be a clipped level in *Distribution*, with $V_i$ uniform on the phase circle. For every interval $J\subset(a,\infty)$ of length $\delta$, where $a=0.21688$, we have uniformly in the scale and level
$$
 \Pr(P_i(u,V_i)\in J)\le \frac{32\sqrt{\delta}}{0.278\ln(1.07)} .
 \tag{1}
$$
Indeed by *Density* a contributing grid point lies in $\mathcal B$, with $0.278\le x\le0.345$, $1.07\le r=2q\le1.19$, and a winning price among $5,\ldots,12$. At fixed $q$ each such price has second vertical derivative at most $-1/2$. On either monotone side of its maximum, a segment of length $d$ changes the price by at least $d^2/4$, by integrating the derivative from the end nearer the maximum. Hence the preimage of $J$ in $x$ has total length at most $4\sqrt\delta$ for that price.

For $x=r^{v-\ell}$ the phase length element is $dx/(x\ln r)$. Summing over all integer $\ell$ unfolds the phase interval $[0,1)$ into a partition of the positive axis in $x$. Counting hits with multiplicity gives an upper bound even when the same phase has several hits. Summing the eight price bounds gives (1). Absent roots contribute zero because the clipping atom lies outside $J$.

In particular the conditional distribution function above $a$ varies by $O(\sqrt\delta)$ when both its threshold and its scale vary by at most $\delta$ on compact threshold intervals in $(a,\infty)$. Couple by the same phase at both scales. The uniform Lipschitz bound of *Density* for clipped coordinates confines any change of indicator to a value band of length $O(\delta)$, and (1) applies for sufficiently small $\delta$. Products over the independent other levels inherit the bound by telescoping.
