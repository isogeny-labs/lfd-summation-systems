A phase gap can vanish on the scale of *Positive gap profiles at exceptional exponents* while the two extreme positions stay separated on a smaller scale. We study this possibility by using the curvature from lower levels that remain active at the greatest maximizing position.

# Localization on the smaller scale

Use the scalar problem and notation of *Positive gap profiles* at fixed $1\le r<\infty$. Along any exceptional sequence $p\downarrow0$, put $x_-=\min E_p$, $x_+=\max E_p$. These subscripts refer to the extreme maximizing offsets in the variable $x=(y-z)/\rho$. Write $h=9/16$ and define
$$
 \mathcal A_p=\{q:Z_q<Y,\ b_{q,p}>x_+\},\qquad
 D_p=1+\sum_{q\in\mathcal A_p}\frac{3\lambda_{q,p}}{4\sqrt{b_{q,p}}}.
 \tag{1}
$$
We first show $x_+>0$, making (1) well defined. A contact at $x_+$ is excluded from $\mathcal A_p$. The normalization uses an actual maximizer, so it describes the geometry after the maximizing positions are known.

**Localization lemma.** For every such sequence, eventually $x_+>0$ and
$$
 -h-o(1)\ \le\ D_p^2 x_- < D_p^2 x_+\ \le\ 9/4+o(1).
 \tag{2}
$$
No bound on the growth of $D_p$ is required.

**Proof.** The original $x$ coordinates are uniformly bounded by *Positive gap profiles*. On a fixed compact interval containing them and zero let $P_p(x)=B_p'(z+\rho x)/(\kappa\rho)$. This function is absolutely continuous. By (7) of that paper and the chain rule there is a number $\xi=\xi_p\downarrow0$ (or a decreasing majorant tending to zero) such that almost everywhere
$$
 P_p'(x)\le -(1-\xi)+(1+\xi)g_0''(x)
 -(1-\xi)\sum_{Z_q<Y}\lambda_{q,p}g_0''(b_{q,p}-x).
 \tag{3}
$$
Here $g_0''(s)=3/(4\sqrt{s})$ for $s>0$ and zero for $s<0$. Indeed the regular curvature of the composition is $-1+o(1)$ after division by $\kappa$. The coefficient of the positive singularity tends uniformly to one. Each negative singularity in the sum has the additional exact factor $G_p'(S_p(z+\rho x))/J_p=1+o(1)$ uniformly, giving the one-sided bound even for unbounded coefficients. We dropped the nonpositive singular terms from coincidence and higher levels.

Stationarity at both extremes rules out $x_+\le0$ by integration. Now write $D=D_p$. On $0<x<x_+$ every term of $\mathcal A_p$ has curvature magnitude at least its value at zero before the factor $1-\xi$. Consequently
$$
 P_p'(x)\le -(1-\xi)D+(1+\xi)\frac{3}{4\sqrt x}.
$$
On the negative axis (3) is strictly negative. Integrate between the extremes and write $s=\sqrt{\max(0,x_-)}$, $t=\sqrt{x_+}$. This gives
$$
 (1-\xi)D(t^2-s^2)\le(1+\xi)\tfrac32(t-s).
$$
Since $t>s$, division yields the upper bound in (2).

For each $q\in\mathcal A_p$,
$$
 D^2 b_{q,p}\ge 9\lambda_{q,p}^2/16\longrightarrow\infty
 \tag{4}
$$
uniformly over the selected indices, since every fixed lower level has $\lambda_{q,p}\to\infty$. Thus on $[-1/D^2,0]$ its inverse square root curvature relative to that at zero is $1+o(1)$ uniformly. Using (3) there yields $P_p'\le-(1-o(1))D$, also valid if the selection is empty. When $x_-<0$ integrate again, using just the last part of the negative interval. Then
$$
 (1-o(1))D\min(-x_-,D^{-2})
 \le \tfrac32(1+\xi)t-(1-\xi)Dt^2
 \le \frac{9(1+\xi)^2}{16(1-\xi)D}.
$$
The coefficient $9/16<1$ first rules out $-x_-\ge D^{-2}$ and then gives the asserted lower bound. $\square$
