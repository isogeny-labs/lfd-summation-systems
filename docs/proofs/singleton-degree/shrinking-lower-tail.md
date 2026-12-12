# Sampling one phase at crossings of the other

Use *Distribution* with $b=2,4$, $\Lambda=\lambda_0 b^N$ and the minimizing scale $u_b$. Denote the two active levels by $i$ and $j=i-1$, with $i=8$ for ratio two and $i=5$ for ratio four. For $l=i,j$ let $\psi_l$ be a local real lift of the minimizing phase at level $l$. These lifts are smooth near $u_b$ by the two transverse ties of *Minima*. Write
$$
 f_l(u)=\phi_l(u)-\psi_l(u)+\xi_l
$$
where $\phi_l$ is the lift of *Quantitative outer-scale convergence* and $\xi_l$ is any real constant. The original deterministic model takes $\xi_i=\xi_j=0$.

**Crossing lemma.** There is a fixed neighborhood of $u_b$ where the following holds for all large $\Lambda$. Fix any real $t$ and let $u_k$ solve $f_i(u_k)=k+t$. For any $M$ consecutive such integers in the neighborhood and any phase arc $J$ of length at most $C\epsilon$, $0<\epsilon<1$,
$$
 \left|\sum_k\mathbf1_J(f_j(u_k)\bmod1)-M|J|\right|
 \ll_C M\Lambda^{-1/3}+\sqrt{\Lambda\epsilon}+\Lambda^{1/3}.
 \tag{1}
$$
The bound is uniform in the shifts, $t$ and the arc location.

**Proof.** Both $f_l$ have derivative $\asymp\Lambda$ there. On the real interval interpolating these indices put $Y(v)=f_j(f_i^{-1}(v+t))$. Then
$$
 Y''=\frac{f_j''f_i'-f_j'f_i''}{(f_i')^3}
 =\frac{h_j''h_i'-h_j'h_i''}{\Lambda(h_i')^3}
     +O(\ln\Lambda/\Lambda^2),\qquad h_l=b^l\rho_l .
$$
Here the right side is evaluated at $f_i^{-1}(v+t)$. Since $I(\rho_l)=u b^{-l}$, we have $h_l'=1/\ln\rho_l$ and
$$
 \frac{h_l''}{h_l'}=-\frac1u\int_0^1(1-z)\rho_l^{-z}\,dz.
$$
The integral strictly decreases with $\rho_l$ and $\rho_j>\rho_i>1$, giving $Y''\asymp1/\Lambda$ with positive sign.

The same curvature bounds hold with $Y(v)$ replaced by $Y(v)-p(u(v))$ for $u(v)=f_i^{-1}(v+t)$ and any affine $p$ with bounded slope. In fact $u'=O(1/\Lambda)$ and $u''=O(1/\Lambda^2)$. Put $H=\lfloor\Lambda^{1/3}\rfloor$. For $1\le h\le 2H$ and $e(x)=\exp(2\pi\mathrm i x)$, the second derivative estimate gives
$$
 \left|\sum_k e(h(Y(k)-p(u_k)))\right|
 \ll M\sqrt{h/\Lambda}+\sqrt{\Lambda/h}. \tag{2}
$$
For completeness, the derivative of the phase before applying $e$ increases at a rate comparable with $\eta=h/\Lambda$. Its range comes within $\sqrt\eta$ of $O(1+M\eta)$ integers. For each such integer the affected interval has length $O(1/\sqrt\eta)$. In each intervening interval the consecutive phase increments are monotone and stay in a single interval $[n+\sqrt\eta,n+1-\sqrt\eta]$. The sum there costs $O(1/\sqrt\eta)$ by writing each exponential as its forward difference divided by $e(\Delta)-1$ for increment $\Delta$, omitting the last term. Indeed $1/(e(\Delta)-1)$ is a constant plus a constant multiple of $\cot(\pi\Delta)$, of size and total variation $O(1/\sqrt\eta)$ there. Summing proves (2), also on any shorter consecutive run.

We first need only arcs of length $1/H$. With
$$
 K_H(y)=H^{-1}\left|\sum_{r=0}^{H-1}e(ry)\right|^2,
$$
we have $K_H\gg H$ within distance $1/(2H)$ of zero by the sine quotient. Its Fourier coefficients are bounded by one and vanish for $|h|\ge H$. Translating the kernel to any arc center and using (2) shows that the number of $Y(k)-p(u_k)$ modulo one in an arc of length $1/H$ is at most a constant times
$$
 M/H+M\sqrt{H/\Lambda}+\sqrt{\Lambda/H}
 \ll M\Lambda^{-1/3}+\Lambda^{1/3}. \tag{3}
$$

## Moving arcs

We now prove (1) in a form also allowing $J_k=[p(u_k),q(u_k)]$ projected to the circle, with real affine endpoints of bounded slopes and $0\le q-p\le C\epsilon<1$. In this form replace $M|J|$ by $\sum_k |J_k|$. For a fixed arc take constant endpoints. If $C\epsilon\ge1$ for the fixed arc assertion, use its actual length, with a full circle handled directly. Either endpoint may be included or omitted.

Convolve each indicator with $D_H=K_H^2/\int_0^1 K_H^2$. This is a nonnegative kernel of mass one and degree at most $2H$. The denominator is comparable to $H$ by the preceding lower bound and $K_H\le H$, $\int K_H=1$. Thus
$$
 D_H(y)\ll H(1+H\|y\|)^{-4},
$$
where $\|y\|$ is distance to an integer. This follows from the sine quotient and $|\sin(\pi y)|\ge 2\|y\|$. At a point at distance $d$ from the nearer endpoint, the smoothing error is $O((1+Hd)^{-3})$ by integrating outside radius $d$. For each endpoint and each integer $n\ge0$, the shell $n\le H d<n+1$ relative to that endpoint is covered by two arcs of length $1/H$ after subtracting its location. Applying (3) and summing the convergent series bounds the total smoothing error by $O(M\Lambda^{-1/3}+\Lambda^{1/3})$. This covers degenerate arcs and endpoint conventions as well.

The constant terms of the smoothed functions give exactly the expected lengths. For $h>0$ the Fourier coefficient before smoothing is
$$
 \frac{e(-hp(u_k))-e(-hq(u_k))}{2\pi\mathrm i h}.
$$
The smoothing multiplier has magnitude at most one and is independent of $k$. For $h>1/\epsilon$ use (2) separately on the two exponentials, with factor $O(1/h)$. For $h\le1/\epsilon$ keep the difference together. After taking $e(-hp(u_k))$ into the phase, the remaining factor has sup norm and total variation $O_C(\epsilon)$ since the width is monotone in $k$, has range in $[0,C\epsilon]$, and the factor as a function of width has derivative of modulus one. Partial summation with (2) gives the smaller factor $O_C(\epsilon)$. The negative harmonics obey the same estimates. The total nonconstant contribution is therefore bounded by a constant times
$$
 \sum_{h=1}^{2H}\min(\epsilon,1/h)
       \left(M\sqrt{h/\Lambda}+\sqrt{\Lambda/h}\right)
 \ll M\sqrt{H/\Lambda}+\sqrt{\Lambda\epsilon}.
$$
For the second term split at $1/\epsilon$. This proves (1) and its moving version. $\square$

# The joint lower tail

Let $U$ have density $\omega(u)=1/(u\ln b)$ on $[1,b]$ and let $F_b(\Lambda U)$ be the original recursion after the field limit as in *Distribution*. We use two choices of observable $X$.

* For the original recursion set $X(u)=F_b(\Lambda u)$ and use $\xi=0$.
* In the phase model take $X(u)=P(u,\boldsymbol\phi(u)+\boldsymbol\xi)$ of *Distribution* with arbitrary constant shifts in all coordinates.

Use the signed representative $\langle y\rangle\in[-1/2,1/2)$ modulo one. Define, near $u_b$,
$$
 Z_\epsilon(u)=(z,v,w)
 =\epsilon^{-1}\big(u-u_b,\langle f_i(u)\rangle,\langle f_j(u)\rangle\big).
$$
Define it arbitrarily elsewhere since the events below are localized. For level $l$ denote by $m_l(u)$ its minimum over phases and set $\alpha=m_i'(u_b)>0$, $\gamma=-m_j'(u_b)>0$. At its tie with root $\rho=\rho_l(u_b)$ and lower anchor $y$ put
$$
 A_l=(\ln\rho)y G_x(\rho/2,y),\qquad
 B_l=-(\ln\rho)\rho y G_x(\rho/2,\rho y),\qquad
 T_l(v)=\max(A_l v,-B_l v).
$$
Both $A_l,B_l$ are positive. Define the bounded tetrahedron
$$
 \mathcal K=\{(z,v,w):\alpha z+T_i(v)\le1,\quad -\gamma z+T_j(w)\le1\}.
$$
In fact $-1/\gamma\le z\le1/\alpha$ and its rectangular sections have one side shrinking linearly to zero at each end.

**Theorem.** There exists $\epsilon_0>0$ such that for $\Lambda^{-1/3}\le\epsilon\le\epsilon_0$, any axis-parallel box $\mathcal B$ in $\mathbb R^3$, and both observables,
$$
 \begin{aligned}
 &\Pr\big(X(U)\le L_b+\epsilon,\ Z_\epsilon(U)\in\mathcal B\big)\\
 &\qquad=\epsilon^3\omega(u_b)\operatorname{vol}(\mathcal K\cap\mathcal B)
 +O\big(\epsilon^4+\epsilon^2\Lambda^{-1/3}+\epsilon\Lambda^{-2/3}\big).
 \end{aligned} \tag{4}
$$
The constants are uniform in boxes, shifts in the phase model and admissible $\Lambda$ sufficiently large. There is no distributional assumption on the sequence of phases.

## Reduction to linear inequalities

By *Minima* and *Distribution*, $E_b(u)=\min_{\mathbf v}P(u,\mathbf v)$ has its unique minimum at $u_b$ and is locally $\max(m_i(u),m_j(u))$. The two opposite nonzero slopes give $E_b(u)-L_b\gg|u-u_b|$ locally, with a positive gap off the neighborhood. For the original recursion we use the uniform estimate of *Quantitative outer-scale convergence*, (2),
$$
 \sup_u |F_b(\Lambda u)-P(u,\boldsymbol\phi(u))|
 \ll (\ln\Lambda)^2/\Lambda = O(\epsilon^2).
$$
The uniformity in the progression follows also by writing any admissible $\Lambda$ as a power of $b$ times the same fixed representative from *Attainable*, (1). Consequently $X(u)\le L_b+\epsilon$ requires $|u-u_b|=O(\epsilon)$.

All inactive levels are strictly below $L_b$ near $u_b$ uniformly in their phases by the strip exclusions of *Distribution*. On each active level the minimizing phase is unique at $u_b$. By compactness, only a neighborhood of that phase is relevant. There are exactly two tied grid points, both with a strictly partial replacement group, and all others have a strict gap. For small signed offset $a$ from the moving tie, Taylor expansion of the two smooth branches gives
$$
 P_l(u,\psi_l(u)+a)=m_l(u)+T_l(a)
           +O\big(a^2+|u-u_b||a|\big).
$$
Indeed the slopes at $u_b$ are $A_l,-B_l$, with the positive one at the smaller anchor. The increase from the minimum is at least a fixed positive multiple of $|a|$ nearby. Thus both signed offsets are $O(\epsilon)$ on the event.

It follows on any fixed bounded set of scaled coordinates near $u_b$ that
$$
 X(u)=L_b+\epsilon\max\{\alpha z+T_i(v),-\gamma z+T_j(w)\}+O(\epsilon^2).
$$
Take the neighborhood to be a fixed interval $I_0$ about $u_b$ inside the crossing lemma's domain. For a sufficiently large fixed $C$, the event in (4) is sandwiched between
$$
 U\in I_0,\qquad Z_\epsilon(U)\in R\mathcal K\cap\mathcal B,
 \qquad R=1\pm C\epsilon.
$$
Indeed a single fixed bounded set contains the localized event and $2\mathcal K$. Shrink $\epsilon_0$ so both radii lie in $[1/2,2]$. The volume difference is $O(\epsilon)$ even after intersecting with an arbitrary box, by nesting and cubic scaling.

## Integrating over the first phase

Fix $1/2\le R\le2$. We prove the volume estimate for $R\mathcal K\cap\mathcal B$. Write $\mathcal B=\mathcal B_z\times\mathcal B_v\times\mathcal B_w$. Fix $v\in\mathcal B_v$ in the bounded projection of $R\mathcal K$, and put $t=\epsilon v$. In the scale coordinate take
$$
 z\in\mathcal B_z,\qquad -R/\gamma\le z\le (R-T_i(v))/\alpha .
$$
At that scale the allowed signed second offsets belong to
$$
 J(u)=\epsilon\left(\mathcal B_w\cap
 \left[-(R+\gamma z)/B_j,(R+\gamma z)/A_j\right]\right),
 \qquad z=(u-u_b)/\epsilon .
$$
These intervals have length $O(\epsilon)$ and lie in $(-1/2,1/2)$. After discarding empty sections and splitting at the finitely many changes of the active endpoints, there are boundedly many intervals in $u$ of length $O(\epsilon)$ with affine endpoints for $J(u)$ of bounded slopes. This holds uniformly even for unbounded boxes. Points of subdivision can be assigned once or treated separately.

On one such piece $I$, substitution of the first phase gives the following contribution per unit $dv$,
$$
 \epsilon\sum_{u_k\in I} W(u_k)
       \mathbf1_{J(u_k)}(\langle f_j(u_k)\rangle),
 \qquad W(u)=\frac{\omega(u)}{f_i'(u)},\qquad f_i(u_k)=k+\epsilon v.
$$
This substitution is exact by splitting into the integer translates of the signed phase chart. As $f_i'\asymp\Lambda$ and $f_i''=O(\Lambda)$, the sup norm and total variation of $W$ are $O(1/\Lambda)$. There are $M=O(1+\Lambda\epsilon)$ successive indices. By the moving version of (1) and partial summation we can replace the indicator by $|J(u_k)|$ at a cost
$$
 \ll \frac{\epsilon}{\Lambda}
  \left((1+\Lambda\epsilon)\Lambda^{-1/3}
             +\sqrt{\Lambda\epsilon}+\Lambda^{1/3}\right)
 \ll \epsilon^2\Lambda^{-1/3}+\epsilon\Lambda^{-2/3}.
$$
Here the square-root contribution is the geometric mean of the last two bounds. The weight $W|J|$ has sup norm and variation $O(\epsilon/\Lambda)$ on the piece since the width is affine. Comparing its sum with the integral in the variable $f_i(u)-\epsilon v$ costs $O(\epsilon^2/\Lambda)$ including the outside factor. This follows by summing variations over unit cells and bounding the two end cells by the sup norm. Thus the main term per $dv$ is
$$
 \epsilon\int_I\omega(u)|J(u)|\,du.
$$
Integrate in $v$ over a bounded set, sum the pieces and substitute $du=\epsilon\,dz$. Replacing $\omega(u)$ by $\omega(u_b)$ costs $O(\epsilon^4)$, giving the desired volume with factor $\epsilon^3\omega(u_b)$. The two radii now prove (4). $\square$
