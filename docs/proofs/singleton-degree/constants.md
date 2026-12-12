# Square-root coefficients and sharp density constants

We use the continuous densities of *Density* and the one-sided coefficients $A_\pm(z)$ of *Modulus*. Write $a=0.21688$. At rate $t=I(2q)$ let $D(t,z)$ be the distribution function of the clipped maximum on the single phase grid of ratio $2q$, with $D=1$ for $z>a$ outside the rate strip of *Density*. Put
$$
 B_b(q,z)=\prod_{k\in\mathbb Z\setminus\{0\}}D(b^k I(2q),z).
$$
Only finitely many factors can differ from one, uniformly over the rectangle $\mathcal B$ of *Density*. Let $S_h$ consist of the points $(q,x)$ in this rectangle where $F_h(q,x)$ attains the maximum over all prices at all points $(2q)^m x$ of that grid, including $m=0$.

## Removing the scale boundaries

For every $L_b<z<C_*$ the density admits the representation
$$
 f_b(z)=\sum_{h=5}^{12}
 \int_{\{F_h=z\}\cap S_h}
 \frac{2B_b(q,z)}{x I(2q)\ln b}\,
 \frac{d\ell}{|\nabla F_h|},
 \tag{1}
$$
where $d\ell$ denotes arc length in $(q,x)$. Only winning points are used in the integrals. Their gradients are nonzero.

Indeed decompose by winning level, grid point and price as in (5) of *Density*. At fixed $u$ the other levels independently lie below $z$ with joint probability $B_b(q,z)$ since their rates run through the other geometric multiples. Ties with another level have probability zero at fixed $u$ for $z>a$. The winning grid point $x=(2q)^{v-\ell}$ has phase element $dx/(x\ln(2q))$. Summing over the integer shifts of the phase interval partitions the positive axis. The constraint $S_h$ counts a repeated hit only at the highest point. Ties within a level give zero arc length by *Density*. Summing the scale intervals $t=ub^{-i}$ unfolds them to the positive rate axis, with measure $dt/(t\ln b)$. Their endpoints give zero arc length since a fixed $q$ cuts a price contour at most twice. Using $dt=2\ln(2q)\,dq$ and slicing by $F_h=z$ gives (1). Equivalently apply these changes on each regular contour chart of *Density*. They give the formula at each interior value even at a tangency.

## Other levels enter only through their values at contact

Fix an interior $z_0$. On any compact chart of a contributing price contour, take smooth coordinates $(z,w)$ with $F_h=z$, writing $q=q(z,w)$. In computing $A_\pm(z_0)$ in (1), we may replace
$$
 B_b(q(z,w),z)\quad\text{by}\quad B_b(q(z_0,w),z_0).
 \tag{2}
$$
To prove this, the change divided by $\sqrt{|z-z_0|}$ is uniformly bounded by the single-phase estimate of *Modulus* and smoothness of the rate maps, with clipping at the strip edges. At almost every $w$ it tends to zero. In fact, for any other rate a price hitting $z_0$ can have zero vertical derivative only at a vertical tangency of its price contour or at a stationary maximum. Each such price has at most two possible horizontal coordinates by strict concavity and the boundary exclusion of *Density*. For a nondegenerate oval these are the extrema of its horizontal projection, and a singleton maximum contributes just one. Each of the finitely many other rates therefore excludes only finitely many $q$ values, hence finitely many points of the original contour. At any remaining point all other phase hits at $z_0$ are simple. A band of width $\eta$ around $z_0$ then has phase measure $O_w(\eta)$ by the inverse function theorem and compactness, allowing all finite grid hits. Coupling by the same phase as in *Modulus* now gives a change $O_w(|z-z_0|)$. Dominated convergence proves (2) even in the presence of the moving indicator of $S_h$.

Consequently a transverse switch within $S_h$ contributes zero at square-root order, since it moves the boundary by $O(|z-z_0|)$. At a quadratic contact the changing set is confined to $O(\sqrt{|z-z_0|})$ of that point along the contour by Taylor expansion. Continuity then allows evaluation of the frozen weight at the contact itself when taking the difference of the indicators. This also applies to multiple simultaneous switches by taking the union of their changing sets. Smooth chart weights can be treated in the same way.
