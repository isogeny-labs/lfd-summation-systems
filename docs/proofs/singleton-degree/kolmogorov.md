# The sharp unconditioned rate

**Theorem.** Use the original recursion, $b=2,4$ and $\Lambda=\lambda_0 b^N$ with any fixed admissible $\lambda_0>0$. Let $U$ have density $1/(u\ln b)$ on $[1,b]$ and $Y_b$ be the limiting law of *Distribution*. For the ordinary Kolmogorov distance,
$$
 d_K(F_b(\Lambda U),Y_b)
 =\sup_{z\in\mathbb R}|\Pr(F_b(\Lambda U)\le z)-\Pr(Y_b\le z)|
 =\Theta(\Lambda^{-1/2}).
$$
More precisely, with $Q$ in the table below, for all sufficiently large $N$ the distance is at least
$$
 \frac{0.01}{Q^{5/2}\sqrt\Lambda}.
$$
The lower bound uses only two fixed thresholds per law. It holds over the full block without a restriction on the sampled scale. The constant is very small and the argument does not give a numerical onset.

The upper bound is from *Quantitative outer-scale convergence*. For the lower bound we prove a uniform statement about the leading series of *Resonance expansion*. Allow any unit phases on the primitive frequency directions, enforcing their positive integer powers on harmonics and conjugacy for opposite modes. The fixed phase corrections linear in the frequency can be included in these phases. The Fresnel angles are kept separately. For every such assignment the maximum of the absolute series values at the two thresholds is greater than $0.012/Q^{5/2}$. Thus even this enlarged phase space has no assignment that cancels the series identically.

## The two rational directions

We use the following reduced fractions $p/Q$. The last column gives the index of the smaller rate. The larger rate has index one less.

| $b$ | $p$ | $Q$ | Index |
|--:|--:|--:|--:|
| 2 | 48298088356240609327 | 67368452059148156159 | 8 |
| 4 | 19238482281194539162635 | 37479081758572687767172 | 5 |

These fractions were found by continued fractions near the simultaneous maxima M67 and M58 of *Corners*. Only their verified properties below are used. Write $I(r)=1-r+r\ln r$. Denote the two root coordinates by $q,s$ with $q<s$ and $I(2s)=bI(2q)$. Write $u=b^j I(2q)$ with $j$ the index in the table. Define
$$
 R(q)=\frac{\ln(2q)}{\ln(2s)},\qquad
 R(q_*)=p/Q,\qquad s_*=s(q_*).
$$
For prices $(h,k)=(6,7)$ or $(5,8)$ respectively, let $M$ and $N_*$ be the vertical maxima of $F_h(q_*,x)$ and $F_k(s_*,y)$ in the rectangle of *Density*. Use
$$
 z_t=\min(M,N_*)-t/Q^2,\qquad t\in\{0.00015,0.00079\}.
$$
In particular these are exact thresholds. Rounding them to conventional floating-point precision can erase their difference.

# Isolating a rational direction

Use the limiting series (1) of *Resonance expansion*. Take the representative $m=(d,-a)$ with $d,a>0$ and the two levels in increasing index order. Here $i=j-1$, $h_i=b^i(2s)$, $h_j=b^j(2q)$ and $w_b(u)=1/(u\ln b)$. Thus $R(q)=h_i'/h_j'$ is their velocity ratio. Stationarity is equivalent to $R=a/d$. The following estimate sums over all integer modes, including imprimitive ones.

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

Suppose only one pair of levels can contribute and the contributing stationary points are interior. Suppose also that at each such scale the two excluded phase sets are single arcs. Write $\ell_i,\ell_j$ for their lengths and $v_i,v_j$ for their centers modulo one. At a stationary scale $u$ put
$$
 W(u)=\frac{2w_b(u)}{\pi^2 R(q)\sqrt{|h_i''(u)-R(q)h_j''(u)|}} .
$$
Then the absolute contribution of $(d,-a)$ together with its conjugate is at most $W(u)d^{-5/2}$ by the interval Fourier formula. Thus (1) times an upper bound for $W$ controls all directions except $p/Q$.

At the retained stationary scale $u_*$ let $\epsilon=\operatorname{sgn}(h_i''-R h_j'')$ there. The contribution of that rational direction and all its harmonics, including conjugates, equals
$$
 \frac{W(u_*)}{Q^{5/2}}\sum_{l\ge1}
 \frac{\sin(\pi l Q\ell_i)\sin(\pi l p\ell_j)}{l^{5/2}}
 \cos\!\left(2\pi l(\theta-Qv_i+pv_j)+\epsilon\pi/4\right). \tag{2}
$$
Indeed the two minus signs from using excluded arcs cancel. The phase $\theta$ includes the leading stationary value and the constant phase correction for the primitive vector. These scale linearly with the harmonic index, whereas the Fresnel angle is unchanged. The same formula applies to orbit limits by the closed harmonic relations. The absolute tail in the sum past $l=L$ is at most $2/(3L^{3/2})$.

For a collection of thresholds sharing the same $u_*$, the phase $\theta$ is common. The arc centers and lengths may vary. A uniform lower bound for the maximum absolute value of (2) over these thresholds exceeding the competing bound from (1) would rule out identically vanishing orbit limits.
