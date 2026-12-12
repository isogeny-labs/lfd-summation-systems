# Isolating a rational direction

Use the limiting series (1) of *Resonance expansion*. Take the representative $m=(d,-a)$ with $d,a>0$ and the two levels in increasing index order. Write $R=h_i'/h_j'$ for their velocity ratio. Stationarity is equivalent to $R=a/d$. The following estimate sums over all integer modes, including imprimitive ones.

**Lemma.** Fix a reduced fraction $p/Q$ with $p,Q>0$. Assume every direction contributing at the threshold under study satisfies
$$
 |a/d-p/Q|\le\eta/Q^2 .
$$
Then
$$
 \sum_{a/d\ne p/Q} d^{-5/2}
 \le Q^{-5/2}\left(2\eta^{5/2}\zeta(5/2)
              +\tfrac43\eta^{3/2}\zeta(3/2)\right), \tag{1}
$$
where the sum uses only pairs in the indicated window and each pair is counted once.

**Proof.** Set $n=aQ-dp$. For each fixed nonzero $n$, the bound on the ratio gives $d\ge |n|Q/\eta$, and coprimality puts $d$ in a single residue class modulo $Q$. Each such $d$ determines at most one $a$. With $x=|n|Q/\eta$, summation of the decreasing function on this arithmetic progression gives at most
$$
 x^{-5/2}+Q^{-1}\int_x^\infty t^{-5/2}\,dt .
$$
Sum over both signs and all positive magnitudes of $n$. $\square$

## Retaining the entire harmonic family

Suppose only one pair of levels can contribute and the contributing stationary points are interior. Suppose also that at each such scale the two excluded phase sets are single arcs. Write $\ell_i,\ell_j$ for their lengths and $v_i,v_j$ for their centers modulo one. At a stationary point $s$ put
$$
 W(s)=\frac{2w_b(s)}{\pi^2 R(s)\sqrt{|h_i''(s)-R(s)h_j''(s)|}} .
$$
Then the absolute contribution of $(d,-a)$ together with its conjugate is at most $W(s)d^{-5/2}$ by the interval Fourier formula. Thus (1) times an upper bound for $W$ controls all directions except $p/Q$.

At the retained stationary point $s_*$ let $\epsilon=\operatorname{sgn}(h_i''-R h_j'')$ there. The contribution of that rational direction and all its harmonics, including conjugates, equals
$$
 \frac{W(s_*)}{Q^{5/2}}\sum_{l\ge1}
 \frac{\sin(\pi l Q\ell_i)\sin(\pi l p\ell_j)}{l^{5/2}}
 \cos\!\left(2\pi l(\theta-Qv_i+pv_j)+\epsilon\pi/4\right). \tag{2}
$$
Indeed the two minus signs from using excluded arcs cancel. The phase $\theta$ includes the leading stationary value and the constant phase correction for the primitive vector. These scale linearly with the harmonic index, whereas the Fresnel angle is unchanged. The same formula applies to orbit limits by the closed harmonic relations. The absolute tail in the sum past $l=L$ is at most $2/(3L^{3/2})$.

For a collection of thresholds sharing the same $s_*$, the phase $\theta$ is common. The arc centers and lengths may vary. A uniform lower bound for the maximum absolute value of (2) over these thresholds exceeding the competing bound from (1) would rule out identically vanishing orbit limits. The window, the arc assumptions and this last inequality still need to be established for the two laws.
