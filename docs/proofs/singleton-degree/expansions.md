# Logarithmic terms in the limiting density expansions

The one-sided expansions of *Density* allow logarithms. We investigate whether integration in the scale coordinate produces them for these two laws. A convergent Puiseux germ here means an analytic function of $t^{1/m}$ for some positive integer $m$, on a sufficiently short side $t\ge0$.

## Integration of two square roots with opposite slopes

Let $M_1,M_2$ be analytic near $u_0$, with $M_1(u_0)=M_2(u_0)=z_0$ and $M_1'(u_0)>0>M_2'(u_0)$. Put $z=z_0\pm t$ for $t>0$. On an interval shrinking to $u_0$, suppose $M_i(u)\ge z$ for both indices and the endpoints $a(t)\le b(t)$ are convergent Puiseux germs. For any analytic $P$ near $(u_0,z_0)$,
$$
 \int_{a(t)}^{b(t)} P(u,z)\sqrt{M_1(u)-z}\sqrt{M_2(u)-z}\,du
$$
is a convergent Puiseux germ of order at least two on the lower side. On the upper side no such interval of positive length exists locally.

**Proof.** Write $l=M_1^{-1}(z)$ and $h=M_2^{-1}(z)$ locally. Feasibility forces $l\le a\le b\le h$, which is impossible on the upper side. Below $z_0$ the width $d=h-l$ has a simple zero and is positive. Dividing $M_1(u)-z$ by $u-l$ and $M_2(u)-z$ by $h-u$ gives positive analytic units by the nonzero derivatives. Absorb their square roots into $P$. With $u=l+dy$ the integral becomes
$$
 d^2 \int_{(a-l)/d}^{(b-l)/d} Q(y,t)\sqrt{y(1-y)}\,dy ,
$$
where $Q$ is analytic near $[0,1]\times\{0\}$. The new bounds are bounded Puiseux quotients, hence convergent Puiseux germs with limits in $[0,1]$.

For the primitive starting at zero, an upper bound tending to an interior point gives analytic dependence on that bound and $t$ by splitting at a fixed interior point. At an upper bound $s$ tending to zero, substitution $y=sv$ gives $s^{3/2}$ times an analytic function of $(s,t)$ by compact parameter integration against $\sqrt v$. At one use the total integral minus the reflected tail. Each nonnegative Puiseux bound has a convergent Puiseux square root, including the identically zero case. The two primitive values therefore give the claim, retaining the factor $d^2$. $\square$

This argument permits cuts within the shrinking interval. It does not require that a particular pair of phase endpoints stay active over the entire interval.
