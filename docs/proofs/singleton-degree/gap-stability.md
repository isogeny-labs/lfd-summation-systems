# Both inverse edges at large scale

Use *Rigidity outside a maximal suppressed interval* with $b=2,4$, $s>0$, $0<p=\tau-\beta\le1/54$, $0\le\beta<\tau$, irrational $\sigma$, a fixed lower height $h>0$ and $\alpha=1-2p$. Fix $0<u<h$. In a compact neighborhood of nondegenerate sections around $z=0$, let $a_T(z,w),b_T(z,w)$ be the left and right endpoints of the superlevel at $w$ of $T^p J(z,T y)$ on the line.

**Lemma.** For sufficiently large $T$ the two inverse branches on $u\le w\le h$ are differentiable, and uniformly in the indicated sections,
$$
 \begin{aligned}
 b_T(z,h)-a_T(z,h)&\ge c T^{-\alpha},\\
 |\partial_w a_T(z,w)|&\le C T^{-\alpha},\\
 |\partial_w b_T(z,w)|&\le C T^{-1-2p/3}.
 \end{aligned}
 \tag{1}
$$

**Proof.** The length bound follows from the two endpoint expansions in *Worst-case gauge law*, since the area is bounded below. At the left endpoint put $t=T a_T(z,w)$. Those expansions give $-t\asymp T^{2p}$ uniformly. The rectangle integral has kernel $(y'-\sigma x-t)^{-1/2}$ times a positive constant on this whole section for large $T$. Differentiating in $t$ gives one half the same prefactor times the integral of $(y'-\sigma x-t)^{-3/2}$. As $y'-\sigma x$ stays bounded, $J_t(z,t)\asymp T^{-3p}$. The inverse derivative has magnitude $T^{-1-p}/|J_t(z,t)|$, as claimed.

At the other end put $t_+=w_+-\sigma v_-$ in the rectangle notation of *Worst-case gauge law*. On a fixed interval $0<t_+-t<r_0$ the positive-part formula reduces exactly to $J(z,t)=C_0(t_+-t)^{3/2}$, since both rescaled side lengths stay bounded below. Thus for large $T$,
$$
 b_T(z,w)=T^{-1}\left(t_+-(w/C_0)^{2/3}T^{-2p/3}\right),
$$
and differentiation gives the last bound since $u>0$. $\square$

## A pointwise consequence

Let $I$ be an individual strict $h$-interval and $G$ a truncated maximum including its profile. Suppose this profile, clipped below at $u/2$, has Lipschitz constant $K_0$ independent of the truncation scale. Take a point $y$ outside $\overline I$ with $u\le G(y)<h$. For $r=\operatorname{dist}(y,I)$ one has $h-G(y)\le K_0r$ from the nearest endpoint. If a translated profile of scale $T$ covered by (1) exceeds $G(y)$, its own strict $h$-interval $J_T$ satisfies
$$
 d=\operatorname{dist}(y,J_T)\le C T^{-\alpha}(h-G(y))
     \le C K_0 T^{-\alpha}r .
 \tag{2}
$$
Indeed (1) bounds the displacement of either endpoint between the two levels. This also holds in a period circle by lifting the profile around its center. Take the scale cutoff so large that $d\le r/2$. For $d>0$, at least $\min(d,c T^{-\alpha})$ of $J_T$ immediately beyond the nearest endpoint lies outside $I$, up to endpoints. This is at least a fixed positive multiple of $d$ by (2) and $h-G(y)\le h$. Hence $y$ is covered by enlarging the corresponding component of the exterior union of strict $h$-intervals by a fixed multiple of its length. For $d=0$ the closure of that union suffices. This argument will allow the height range to reach $h$ without discarding a fixed neighborhood of the spatial endpoints.
