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

# Restricting the joint exceedance

A pair can contribute only where both levels have a positive measure of phases above $z_t$, since a constant acceptance indicator has zero nonconstant Fourier coefficients. By the two-level reduction in *Quantitative outer-scale convergence* the levels must be consecutive. Initially the root coordinates range over the full relevant strips of that paper, and the index of the smaller rate is not yet specified. We show that all contributing scales lie near the single pair in the table.

## Heights and competing prices

Use the outward-rounded checks detailed below. The roots $q_*,s_*$ are interior to the corresponding strip. Put $G_0=Q^2(N_*-M)$. We have
$$
 \begin{array}{ll}
 0.0005177350<G_0<0.0005177351 & (b=2),\\
 -0.0011157873<G_0<-0.0011157871 & (b=4).
 \end{array} \tag{3}
$$
The two thresholds are above $0.21738$ and $0.21713$ for ratios two and four respectively and strictly inside the support by *Minima* and *Maximizer*.

Let $B_q,B_s$ be the intervals of radius $10^{-12}$ around the rational coordinate centers in the checker. The true stationary coordinates are within $4\cdot10^{-57}$ of the centers. The script verifies the following facts using the price rectangle $\mathcal B$ of *Density*.

* At the smaller rate every price other than $h$ is below both thresholds throughout $B_q$ and to its left. At the larger rate every price other than $k$ is below both throughout $B_s$ and to its right. Here and below price four and all points outside $\mathcal B$ are excluded by *Density*.
* For the two selected prices let $x_0,y_0$ be the fixed rational vertical probes. At the stationary coordinates the vertical derivatives have magnitude below $10^{-32}$. At these probes throughout $B_q,B_s$ the horizontal slopes have signs $+,-$ respectively, with absolute values in $(0.018,0.04)$.
* In the same boxes each selected price at the probe is at most $\min(M,N_*)+10^{-10}$, with vertical derivative of magnitude below $10^{-9}$. The horizontal slope signs and bounds persist within $10^{-6}$ of the respective vertical probes.

For the first assertion test at each horizontal coordinate in the box the value plus the square of the vertical derivative at the price's probe. The horizontal derivative has the sign pointing inward. The Hessian bound $-\tfrac12\mathrm{Id}$ of *Density* gives the outer half-strip assertion by the tangent inequality, maximizing over vertical displacement. For the selected prices the same bound at a probe shows that the vertical peak is at most the probe value plus $10^{-64}$ at the stationary coordinates. Throughout the larger boxes any point exceeding either threshold lies within $10^{-4}$ of the probe by the vertical quadratic bound. Each vertical superlevel interval thus projects to a single arc of length less than one, since $0.0002/(0.278\ln(1.07))<1$. When the interval is empty the corresponding coefficient vanishes.

## The rational window

Write $\alpha=F_{h,q}(q_*,x_0)$ and $\beta=-F_{k,q}(s_*,y_0)$. The tangent bounds give, as necessary conditions for a joint exceedance,
$$
 z_t<M+10^{-64}+\alpha(q-q_*),\qquad
 z_t<N_*+10^{-64}-\beta(s-s_*).
$$
For the first inequality, if $q\le q_*$ only the selected price can win above $z_t$ and its tangent bound applies. Otherwise the inequality holds automatically. The second follows in the opposite direction. The script verifies
$$
 \begin{aligned}
 t+(-G_0)_++10^{-64}Q^2&<0.08\alpha,\\
 t+(G_0)_++10^{-64}Q^2&<0.08\beta .
 \end{aligned}
$$
Consequently $q>q_*-0.08/Q^2$ and $s<s_*+0.08/Q^2$. Since $ds/dq=bR(q)$ is between $1/2$ and $12$ on the full strip, these bounds in both directions already place $q,s$ in $B_q,B_s$. On these boxes $ds/dq>1$, hence $|q-q_*|<0.08/Q^2$.

The scale $b^j I(2q)$ is strictly inside $(1,b)$ throughout $B_q$ for the displayed index $j$. No other index can represent that smaller rate in this block. In particular no endpoint half-weight occurs. On the boxes,
$$
 0.15<R'(q)=\frac{1/q-b R(q)^2/s}{\ln(2s)}<0.30 .
$$
Every contributing mode therefore satisfies the hypothesis of (1) with $\eta=0.025$, since $0.30\cdot0.08<0.025$. This proves all the required localization and arc properties.

The same tests identify the upper edge of joint exceedance with M67 for ratio two and M58 for ratio four. In fact the crossing coordinates of *Corners* are in $B_q,B_s$ by the earlier brackets. In these boxes the vertical maximizers of the selected prices are within $2\cdot10^{-9}$ of the probes by the derivative and curvature bounds. Their values are strictly increasing and strictly decreasing respectively along the rate relation. At the stationary direction both exceed $z_t$, so the common value at their crossing does too. A joint exceedance at a greater height would be localized by the same argument and is impossible by these opposite slopes. Just below the crossing, both levels have positive exceedance arcs.

## Size of all other directions

For $r>1$ set $D(r)=I(r)/(r\ln^2 r)$. Differentiation as in *Quantitative outer-scale convergence* gives
$$
 h_i''(u)-R(q) h_j''(u)=\frac{D(2q)-D(2s)}{u\ln(2s)}>0.
$$
Thus $\epsilon=+1$ in (2). The checker encloses $W$ on the boxes in an interval contained in $(0.53,1.60)$ with upper endpoint less than $1.01$ times the lower endpoint. Normalize the full series by multiplying it by $Q^{5/2}/W(u_*)$. By (1), the contributions of all directions other than $p/Q$ in these units have total absolute value below
$$
 1.01\,\eta^{3/2}\left(\tfrac{10}{3}\eta+4\right)<0.017.
$$
Here $\zeta(5/2)\le5/3$ and $\zeta(3/2)\le3$ follow by integral comparison.

# Two thresholds prevent cancellation

At the stationary direction, measure phases on a local real lift about each vertical peak. Let $v_i^0,v_j^0$ be the peak phases and set $\theta_0=\theta-Qv_i^0+pv_j^0$ modulo one. This parameter is common to the two thresholds. We verify that their actual arc centers can be replaced by the peak phases with a controlled error.

## Length and center enclosures

For either vertical price at its stationary coordinate $r=q_*$ or $s_*$ write $H$ for its vertical peak value, $n=p$ or $Q$ respectively, and $X$ for the interval of radius $10^{-9}$ about the appropriate vertical probe. Put
$$
 \Delta=Q^2(H-z_t)=
 \begin{cases}
 t+(-G_0)_+ & (r=q_*),\\
 t+(G_0)_+ & (r=s_*).
 \end{cases}
$$
By (3) both numbers lie between $0.0001$ and $0.002$. The true maximizer is within $2\cdot10^{-32}$ of the probe. Each of the two vertical endpoints at height $z_t$ is at distance at most $2\sqrt\Delta/Q$ from that maximizer by the curvature bound. Thus both are in $X$. Taylor's theorem at the maximum and the mean value theorem for the logarithm place **each** distance from peak phase to endpoint phase, multiplied by $n$, in the same interval
$$
 \mathcal H=\frac{n}{Q}\sqrt{\frac{2\Delta}{-F_{xx}(r,X)}}\,
                     \frac1{X\ln(2r)} . \tag{4}
$$
The derivative denotes the interval for the selected price. The checker verifies width below $10^{-6}$ for (4). Therefore $n\ell\in 2\mathcal H$, and the weighted displacement of the arc midpoint from the peak is below $5\cdot10^{-7}$, half the maximum difference between the two distances. In (2) the total error in the argument in cycles before multiplying by $l$ is below $10^{-6}$. A possible integer change of lift has no effect.

## The finite test

For each of the 1024 trial values $\theta_0=r/1024$, $0\le r<1024$, use the intervals in (4) for both thresholds. At every grid point, for at least one of the two thresholds, the absolute value of the sum of the first 24 terms in (2) exceeds $0.06$. Here we use the peak phases in place of the arc centers and omit the outside weight. This is a strict interval comparison for every grid point, with no optimization by floating-point sampling.

The derivative of any such partial sum with respect to phase is bounded by $2\pi\zeta(3/2)\le6\pi$. The nearest grid point is within $1/2048$ of the true $\theta_0$. Including the arc center error and the harmonic tail, the total error at the chosen threshold is at most
$$
 6\pi(1/2048+10^{-6})+\frac{2}{3\cdot24^{3/2}}<0.02 .
$$
Thus for every phase the maximum over the two thresholds is above $0.04$ in normalized units. Subtracting the competing bound and undoing normalization gives
$$
 \max_t |S_\Lambda(z_t)|>
 \frac{0.53(0.04-0.017)}{Q^{5/2}}>
 \frac{0.012}{Q^{5/2}},
$$
with $S_\Lambda$ the leading series of *Resonance expansion*. This inequality applies also to every harmonic-compatible phase assignment described in the theorem. In particular no point of the compact orbit limit set in (9) of that paper can give the zero function. The uniform $o(1)$ approximation to the scaled signed error then gives the stated $0.01$ bound for all sufficiently large blocks. This proves an eventual bound, stronger than positivity of a limsup. $\square$

# Reproduction and precision

Use Python 3.10 or newer with assertions enabled in the proof directory.

    python3 verify_corners.py | diff - corners-checks.txt
    python3 verify_outer_rate.py | diff - outer-rate-checks.txt
    python3 verify_resonance_series.py | diff - resonance-series-checks.txt
    python3 verify_kolmogorov.py | diff - kolmogorov-checks.txt

The new script uses the earlier outward-rounded integer arithmetic in units of $2^{-240}$. Its variable `D` denotes the integer $Q$ of this paper. The centers in the data rows are rational guesses. The required accuracy is proved by the following tests.

* Write $\bar q,\bar s$ for the horizontal centers. At $q=\bar q\pm10^{-57}$ bracket $s$ within $10^{-60}$ of $\bar s\pm10^{-57}bp/Q$ using $I(2s)=bI(2q)$. The signs of $Q\ln(2q)-p\ln(2s)$ are opposite. Monotonicity then gives the root in the stated $q$ bracket and the $s$ bracket of radius $4\cdot10^{-57}$. Logarithms in this comparison use $35$ terms of the series for $2\operatorname{arctanh}((v-1)/(v+1))$. The argument has absolute value below $0.1$, so the tail is below $10^{-65}$.
* For (3) the ordinary value enclosure in the earlier price routine is too wide after multiplication by $Q^2$. At the vertical probes compute $\exp(-x/256)$ by Taylor expansion through degree 24, with error below $10^{-65}$ since $x<0.32$. Square successively for indices $-8$ through $9$. In the series of *Density*, for $x>0.30$ the omitted terms from index ten in the sum before multiplication by $x(1-q)$ are bounded by $2^i\exp(-0.30\cdot2^i)$ at index $i$. The first bound is below $10^{-120}$ and the ratio below $1/2$. The checker adds $[-10^{-65},10^{-65}]$ to that sum, then allows the vertical optimization error of at most $10^{-64}$. The original derivative routines suffice for the slope and curvature tests.
* For the outer half-strip bounds the probes in order of prices five through twelve are $0.316,0.310,0.307,0.3055,0.3046,0.3041,0.3039,0.3037$. Omit the selected price at each rate. The rational boxes of *Corners* for M67 and M58 fit inside the larger horizontal boxes used here. All interval bounds on $R'$, $W$ and $\Delta$ are verified before the harmonic test.
* The trigonometric checks use the earlier Machin enclosure of $\pi$. Reduce $\sin(\pi t)$ by an integer shift and verify that the remaining radian argument has absolute value below two. The sine polynomial through degree 23 is also its Taylor polynomial through degree 24, hence error below $2^{25}/25!<10^{-17}$. The cosine factor on the trial grid uses $\sin(\pi(2lr/1024+3/4))$ reduced periodically. The interval lower bound for each absolute value is the maximum of zero, the lower endpoint and the negative of the upper endpoint.

# Scope

All probability estimates here concern logarithmic sampling of $U$ in the original recursion after taking the field limit for every fixed multiplier. Writing $p_0$ for the Gaussian tail denoted by $p$ in *Recursion*, we have $\Lambda U=\ln(\beta A/p_0)$ and $F_b=\beta M_\tau/p_0$ at that argument. The random phases defining the comparison law are independent of the outer scale. The actual phases used to approximate the recursion are deterministic functions of the scale. The result gives no randomization at a single fixed $u$ and no simultaneous growth theorem for field degree and multiplier. The adjustable recursion instead has the point mass at $C_*$ in its corresponding outer limit.

At fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A proportion tending to one of ordered tuples have distinct members and vanishing error. These results do not describe the distribution of exceptional choices. Each step has at least $2^{n^2/4-O(n^{1.96})}$ accepted choices. Each sibling extends its parent, contains the common seed, preserves the prescribed unrestricted solution orbit and may be the next parent. The regime is $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

The degree statements of *Conditioned* apply to every sibling for arbitrary offsets and nonzero $b_*,c$. Intersect the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/c^2)$. An empty intersection gives the unit by degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are exactly the pullbacks of affine forms vanishing on compatible labels, and the iterative Boolean degree for a reduced basis is $\Omega((n/\log n)^{1/3})$ in every binary basis and monomial order. The proof and its dependencies await independent mathematical review.
