# A single mean near the upper endpoint

Use the original recursion with $b=2,4$, a fixed admissible $\lambda_0>0$ and $\Lambda=\lambda_0 b^N$. Write $U$ for a scale sampled with density $1/(u\ln b)$ on $[1,b]$. The random variable is $F_b(\Lambda U)$ of *Distribution*, with the field limit taken first. Write $(q_*,x_*)$ for the unique optimizer of *Maximizer*, $C_*=G(q_*,x_*)$, $\rho_*=2q_*>1$, and $I(r)=1-r+r\ln r$. Set $i_*=7$ for $b=2$ and $i_*=4$ for $b=4$. Then $B=b^{i_*}$ satisfies $1<u_*=B I(\rho_*)<b$ by *Distribution*.

**Localization lemma.** Fix sufficiently small open intervals $J,K$ about $q_*,x_*$ respectively. For some $\epsilon>0$, all sufficiently large $N$ and all $z>C_*-\epsilon$,
$$
 \Pr(F_b(\Lambda U)>z)
 =\frac1{\Lambda\ln b}
 \sum_{m:\ q_m\in J}\int_K
 \mathbf1_{\{G_m(q_m,x)>z\}}\frac{dx}{x u_m(x)} .
 \tag{1}
$$
Here $\lambda=B\Lambda$, $q_m=m/(2\lambda)$, $\pi_j=e^{-\lambda}\lambda^j/j!$, $s_m=\sum_{j=0}^m 2^j\pi_j$ and
$$
 u_m(x)=\frac{\ln x+m\ln2-\ln s_m}{\Lambda}.
$$
The finite breakpoint loss $G_m$ throughout this formula has a strictly partial sixth replacement group.

**Proof.** The breakpoint representation in *Recursion* allows all admissible means, including zero. On any sequence of breakpoints with $N\to\infty$, $1\le u\le b$ and loss tending to $C_*$, the escape bounds in *Large Pool* and uniqueness in *Maximizer* force the mean $\lambda'$ to diverge, the cutoff $m$ to be finite eventually, $m/(2\lambda')\to q_*$ and $e^{\Lambda u}s_m(\lambda')/2^m\to x_*$. Stirling's formula gives $\Lambda u/\lambda'\to I(\rho_*)$. Since $\lambda'/\Lambda$ is an integer power of $b$ and $u_*$ is strictly interior, this ratio must equal $B$ eventually. The adjustable upper bound gives limsup at most $C_*$ uniformly as $N\to\infty$. Thus a fixed positive gap excludes every breakpoint outside the stated mean and rectangle, by contradiction with a sequence of vanishing gaps. Shrink the rectangle initially so its closure lies within the strict sixth group region. Uniform persistence is proved in *Maximizer*.

Conversely for $q_m\in J$ and $x\in K$, Stirling's formula and $s_m/(2^m\pi_m)=(1-q_m)^{-1}+O(1/m)$ give
$$
 u_m(x)=B I(2q_m)+O(\ln\Lambda/\Lambda)
$$
uniformly. These scales lie in $(1,b)$ for small enough $J$. To see that distinct cutoffs use disjoint scale intervals, write $x_m(u)=e^{\Lambda u}s_m/2^m$. Then
$$
 \frac{x_{m+1}(u)}{x_m(u)}
 =\frac12+\frac{\lambda}{m+1}\frac{2^m\pi_m}{s_m}
 =\frac1{2q_m}+O(1/m).
$$
Take $1/\rho_*<r<1$ and shrink $J$ so the ratio is uniformly below $r$ for large $N$. Choose $K$ with $r\sup K<\inf K$. The indices with $q_m\in J$ are consecutive, so no two of them can have $x_m(u)\in K$ simultaneously. Now a strict exceedance of the supremum threshold means that at least one breakpoint exceeds it. The disjoint intervals let us add their probabilities, and $du_m/dx=1/(\Lambda x)$ gives (1). $\square$

# The maximum and the two closest cutoffs

Write $z_*=(q_*,x_*)$ and use stars for evaluation there. Let $H,W$ be the coefficients of $1/m,1/m^2$ in *Switches*, (1). Define
$$
 \begin{aligned}
 h(q,x)&=H(q,x)/(2q), & w(q,x)&=W(q,x)/(4q^2),\\
 Q&=-\nabla^2G_*, & c&=Q_{xx},\qquad g=\nabla h_*,\\
 r&=Q^{-1}g, & \sigma&=2r_q,\\
 D&=w_*+\tfrac12 g^T r, & \kappa&=\det Q/(8c).
 \end{aligned}
$$
Here $r_q,r_x$ denote components. We have $Q>0$ by *Maximizer*. Define the smooth centering $E_N$, the shifted index $a_N$ and its distance $\delta_N$ to an integer by
$$
 E_N=C_*+\frac{h_*}{\lambda},\qquad
 a_N=\rho_*\lambda+\sigma,\qquad
 \delta_N=\operatorname{dist}(a_N,\mathbb Z),\qquad \lambda=B\Lambda.
$$

**Theorem 1.** For either ratio,
$$
 \max_{1\le u\le b}F_b(\Lambda u)
 = E_N+\frac{D-\kappa\delta_N^2}{\lambda^2}
      +O(\lambda^{-3}). \tag{2}
$$
In particular the maximum eventually lies strictly between $C_*$ and $E_N$, since $h_*>0$ and $D<0$ as checked below. Only the floor and ceiling of $a_N$ can win. The nearest integer is the unique winner outside a region of width $O(1/\lambda)$ around the half-integers. Formula (2) holds throughout that region, including exact ties.

**Proof.** On the rectangle of (1), substituting $m=2\lambda q_m$ into the expansion of *Switches* gives
$$
 G_m(q_m,x)=G(q_m,x)+h(q_m,x)/\lambda+w(q_m,x)/\lambda^2+O(\lambda^{-3}).
$$
This expansion holds also with any fixed number of $x$ derivatives. The dependence of $1/m$ on the horizontal position contributes to $g_q$. For $v=\lambda((q_m,x)-z_*)$ put
$$
 R(v)=\tfrac12(v-r)^T Q(v-r)
 =\kappa(m-a_N)^2+
 \frac c2\left(v_x-r_x+\frac{Q_{qx}}{2c}(m-a_N)\right)^2 .
$$
Taylor expansion and completion of squares give
$$
 \lambda^2(G_m-E_N)=D-R(v)+
 O\left(\frac{(1+|v|)^3}{\lambda}\right). \tag{3}
$$
Indeed the leading terms are $w_*+g^Tv-v^TQv/2$. The error bounds respectively use third, second and first derivatives of $G,h,w$, plus the uniform remainder.

Shrink the rectangle so that $G(q,x)\le C_*-c_0|(q,x)-z_*|^2$ for some $c_0>0$. Lipschitz continuity of $h$ and boundedness of $w$ give throughout the rectangle
$$
 \lambda^2(G_m-E_N)\le -c_0 |v|^2+O(1+|v|). \tag{4}
$$
A nearest cutoff with $x=x_*$ achieves a bounded scaled difference by (3) and is feasible by (1). Thus any maximizing point has bounded $v$, by the gap in the localization lemma and (4). The maximum exists by continuity from *Recursion*. For any fixed bound on $|m-a_N|$, the second square in $R$ can be set to zero by a feasible $x$. The maximum at this cutoff has scaled value $D-\kappa(m-a_N)^2+O(1/\lambda)$ uniformly. Its maximizing $x$ in the rectangle is unique, since $G_{m,xx}$ stays strictly negative there and (4) forces the optimum into the interior. All integers outside the two stated candidates have squared distance at least one, against at most $1/4$ for the nearest. The two candidates for nonintegral $a_N$ have squared distances differing by $|1-2\{a_N\}|$, proving the claims. $\square$

## Resolving a close comparison

There is a unique crossing in a continuous interpolation for each sufficiently large adjacent pair. This gives an exact comparison rule even though the admissible orbit itself is discrete. Vary $\lambda$ temporarily as a real parameter, let $a=\rho_*\lambda+\sigma$ and fix an integer $m$ with $m\le a\le m+1$. Use the two local maxima $V_j(\lambda)=\max_{x\in K}G_j(j/(2\lambda),x)$ for $j=m,m+1$. Then
$$
 \begin{aligned}
 V_{m+1}-V_m&=\frac{2\kappa}{\lambda^2}(a-m-1/2)+O(\lambda^{-3}),\\
 V_{m+1}'-V_m'&=\frac{2\kappa\rho_*}{\lambda^2}+O(\lambda^{-3}).
 \end{aligned}
$$
For the derivative, differentiate at **fixed** $j$. The optimality equation and the derivative expansion in *Switches* give
$v_x=r_x-Q_{qx}(j-a)/(2c)+O(1/\lambda)$ at the unique smooth optimum. There
$$
 \partial_q G_j=\lambda^{-1}[-(Qv)_q+H_q(z_*)/\rho_*]+O(\lambda^{-2}).
$$
The difference of $(Qv)_q$ between the two cutoffs is $(Q_{qq}-Q_{qx}^2/c)/2+O(1/\lambda)=4\kappa+O(1/\lambda)$. Multiply by $-q_j/\lambda$ in each envelope derivative, where $q_j=q_*+O(1/\lambda)$. This proves the slope formula without differentiating an error across integer indices.

The signs at the ends differ and the slope is positive. Thus there is a single crossing $a=m+1/2+O(1/m)$, specified exactly by equality of the two local values. On the actual orbit the lower cutoff wins below the crossing and the upper one above it. At equality both win at distinct scales by (1). This statement does not assert that the orbit ever hits an exact tie.

# The tail on the scale of the lattice

For real $s$ and a phase $a$ modulo one define
$$
 \begin{aligned}
 P_b&=\frac{2\sqrt{2/c}}{B x_* u_*\ln b},\\
 \mathcal T_b(s,a)&=P_b\sum_{j\in\mathbb Z}
      \sqrt{[D+B^2s-\kappa(j-a)^2]_+},\qquad [y]_+=\max(y,0).
 \end{aligned}
$$
This is a continuous function, periodic and even in $a$, with locally only finitely many contributing terms. Its first positive values occur just to the right of
$(\kappa\operatorname{dist}(a,\mathbb Z)^2-D)/B^2$.

**Theorem 2.** Uniformly for $s$ in any fixed compact real interval,
$$
 \Lambda^2\Pr\!\left(F_b(\Lambda U)>E_N-\frac{s}{\Lambda^2}\right)
 =\mathcal T_b(s,a_N)+O(\Lambda^{-1/2}). \tag{5}
$$
In particular at a half-integer phase both nearest terms enter together. For a threshold measured down from the actual block maximum by $s/\Lambda^2$, replace $s$ on the right by $s+(\kappa\delta_N^2-D)/B^2$ with the same error order.

**Proof.** In (1) the event is $\lambda^2(G_m-E_N)>-B^2s$. By (4) the relevant $v$ are bounded uniformly. So are the ellipses $R(v)\le D+B^2s+1$ when nonempty. Enlarge a fixed box to contain both sets, so we need only boundedly many integer indices. Throughout the box the event lies between $R(v)<D+B^2s\pm C/\lambda$ with the smaller ellipse included and the larger one enclosing it, by (3). All those slices are feasible for large $N$.

At fixed $m$ the length in $v_x$ cut out by $R(v)<y$ is
$$
 2\sqrt{2/c}\sqrt{[y-\kappa(m-a_N)^2]_+}.
$$
Its change under a perturbation $O(1/\lambda)$ in $y$ is $O(\lambda^{-1/2})$ even at tangencies. Using $dx=dv_x/\lambda$ in (1), multiplication by $\Lambda^2$ leaves the density
$$
 \frac{1}{B x u_m(x)\ln b}
 =\frac{1}{B x_* u_*\ln b}+O(\ln\lambda/\lambda).
$$
This gives (5). The centering at the true maximum follows from (2) and the same square-root estimate. $\square$

## Recovery of the limiting density

Uniformly over phases, as $s\to+\infty$,
$$
 \mathcal T_b(s,a)=d_b s+O(\sqrt{s}),\qquad
 d_b=\frac{4\pi}{x_* I(\rho_*)\ln b\sqrt{\det Q}} .
$$
Indeed the integral of $\sqrt{[y-\kappa t^2]_+}$ for $y>0$ is $\pi y/(2\sqrt\kappa)$. Its lattice sum at any translate differs by at most the total variation $2\sqrt y$, by comparison on each unit interval. Taking $y=D+B^2s$ and using $u_*=B I(\rho_*)$ gives precisely the coefficient in *Distribution*, (5).

**Theorem 3.** For any sequence of positive gaps $\epsilon_N\to0$ with $\Lambda^2\epsilon_N\to\infty$,
$$
 \Pr(F_b(\Lambda U)>E_N-\epsilon_N)
 =d_b\epsilon_N
 \left[1+O\left(\sqrt{\epsilon_N}
     +\frac1{\Lambda\sqrt{\epsilon_N}}+\frac{\ln\Lambda}{\Lambda}\right)\right].
 \tag{6}
$$
The same estimate holds with the block maximum in place of $E_N$. In particular
$\Pr(F_b(\Lambda U)> C_*)\sim d_b h_*/(B\Lambda)$, even though $Y_b$ cannot exceed $C_*$.

**Proof.** Put $s=\Lambda^2\epsilon_N$. Bound (4) confines the event to $|v|\le C\sqrt s$. Choose $C$ large enough also to contain $R(v)\le 2B^2s$. This box lies inside the rectangle after scaling back since $\sqrt s=o(\lambda)$. In (3) the error on the box is $O(s^{3/2}/\lambda)=o(s)$. Sandwich the event as before, using the two heights $D+B^2s\pm C' s^{3/2}/\lambda$. The relative density error on the box is $O((\sqrt s+\ln\lambda)/\lambda)$ by Stirling's formula and smoothness of $I$. The variation bound gives a sum of lengths at each height with absolute error $O(\sqrt s)$ from its integral. After division by the leading term of order $s$, these errors give (6). Replacing the center by the maximum changes the heights by $O(1)$, also covered. For the final claim take $\epsilon_N=h_*/\lambda$. $\square$

## Matching the two block sizes

The exact factor of two between the limiting upper tails in *Distribution* has a finite-block counterpart. Choose a large mean $\lambda$ admissible for ratio four. It is admissible for ratio two as well by *Attainable*, (1). Use $\Lambda_2=\lambda/128$ and $\Lambda_4=\lambda/256$, both on the respective progressions. For every threshold $z>C_*-\epsilon$ with a common sufficiently small fixed $\epsilon>0$,
$$
 \Pr(F_2(\Lambda_2 U_2)>z)=2\Pr(F_4(\Lambda_4 U_4)>z).
$$
Indeed choose the same intervals $J,K$ in (1). The product $\Lambda_b u_m(x)=\ln x+m\ln2-\ln s_m$ and all the finite losses are identical, leaving only the factor $1/\ln b$. The two block maxima coincide as well, since they approach $C_*$ and the laws have those maxima as essential suprema by continuity. This comparison aligns the means, so its two values of $\Lambda$ differ.

# Which profiles occur on an orbit?

Write $\theta=\rho_*B\lambda_0$ and let $\Omega$ be the set of accumulation points on the circle of $b^N\theta$. Equivalently, take a base-$b$ expansion of the fractional part of $\theta$, use every infinite digit string whose finite prefixes recur arbitrarily far out in this expansion, and map the resulting numbers to the circle. This gives $\Omega$ by compactness of the digit space, continuity of evaluation and the correspondence between multiplication and shifting digits. Either representation of a terminating expansion works on the circle.

**Corollary.** Put
$$
 \mathcal D=\{\operatorname{dist}(y+\sigma,\mathbb Z):y\in\Omega\}.
$$
The full set of joint subsequential limits of the scaled maximum $\Lambda^2(\max F_b-E_N)$ over the block and the left side of (5) as a function of $s$ is
$$
 \left\{\left(\frac{D-\kappa d^2}{B^2},\ \mathcal T_b(\,\cdot\,,d)\right):
                  d\in\mathcal D\right\}.
$$
Convergence for the functions is uniform on compact sets. Different $d$ give different profiles. Both sequences converge exactly when
$$
 (b-1)b^k\theta\in\mathbb Z\quad\text{for some integer }k\ge0. \tag{7}
$$

**Proof.** Equations (2) and (5), compactness and reflection symmetry give the set. The first threshold of positivity distinguishes $d$ on $[0,1/2]$. For convergence, $\mathcal D$ must be a singleton. Then $\Omega$ has at most two members. Multiplication by $b$ maps $\Omega$ onto itself by taking limits of successors and subsequences of predecessors. If it permutes two distinct points $y,z$ of equal folded distance, then $y+z+2\sigma=0$ modulo one. Also $(b-1)(y+z)=0$ modulo one, by adding their images. This requires $2(b-1)\sigma$ integral, excluded for both ratios by the enclosure below. Thus $\Omega$ consists of a single fixed point. Convergence to that point implies eventual equality since sufficiently small circular distances to it expand by $b$ at each step. This is equivalent to (7), which also plainly suffices. $\square$

In particular there are finitely many profiles exactly when $\theta$ is rational. Indeed finite $\mathcal D$ implies finite $\Omega$ and hence a permutation of it. Distances to this finite set tend to zero and eventually multiply by $b$ at each step by separation, forcing eventual membership. A periodic point of this map is rational, as is every preimage. The converse follows from the finite residue classes of a fixed denominator. For the admissible means, (7) is equivalent to $29\rho_*/3$ being a dyadic rational for $b=2$ and to $29\rho_*$ being dyadic for $b=4$, by the powers of two in *Attainable*, (1). We do not decide those arithmetic properties of the optimizer or assume that its orbit is dense.

# Directed checks

The enclosures used for the sign and arithmetic tests are
$$
 \begin{aligned}
 0.29606&<h_*<0.29607,& 1.38855&<\sigma<1.38856,\\
 -1.27369&<D<-1.27368,& 0.26186&<\kappa<0.26187,\\
 1.82082&<c<1.82083 .
 \end{aligned}
$$
Run these commands from the proof directory with Python 3.10 or newer and assertions enabled.

    python3 verify_maximizer.py | diff - maximizer-checks.txt
    python3 verify_switches.py | diff - switches-checks.txt
    python3 verify_distribution.py | diff - distribution-checks.txt
    python3 verify_microscopic_edge.py | diff - microscopic-edge-checks.txt

The last checker also encloses $r_x,Q_{qx},u_*,P_b,d_b$. Use the certified coordinate box of radius $10^{-20}$ and outward rounding in units of $2^{-240}$ from *Maximizer*. Obtain $W_*$ from *Switches* and differentiate
$$
 h=-\tfrac q4(G_{qq}+2G_q/(1-q))
$$
using stationarity at $z_*$. For the additional derivatives $G_{qqq},G_{qqx}$ take the sixth price with terms $-5$ through $9$. In each term differentiate the factor $(1-q)q^i$ two or three times and the factor $x(2^i-1/64)(e^{-x2^i}-\mathbf1_{i<0})$ once or zero times respectively. On the box $q>0.55$, $0.30<x<0.32$, each omitted term for $i\ge10$ is bounded by
$100(i+1)^3 2^{2i}2^{-0.30\cdot2^i}$ by the product rule. The first bound is below $10^{-70}$ and the ratio below $1/2$, so the added error interval of radius $10^{-45}$ suffices. For square roots use integer square roots of scaled endpoints, increasing the upper result by one unit. Logarithms and $\pi$ use the certified series in *Switches*. Evaluation of the integrated profile coefficient also checks overlap with the separate density enclosure from *Distribution*.

# Scope

Here $\Lambda U=\ln(\beta A/p)$ and $F_b=\beta M_\tau/p$ at that argument in the notation of *Recursion*. The field limit defining $M_\tau$ precedes the limit of the outer scale. The estimates concern sampling $U$ logarithmically in a block. They imply neither randomization at one fixed scale nor a simultaneous growth result for multiplier and field degree. In *Switches* the adjustable construction can vary the mean at fixed multiplier. Here the mean belongs to the original progression and the multiplier varies within a block. The two cutoff shifts consequently solve different optimization problems.

For each fixed multiplier the profile statements of *Critical* use independent accepted spaces on the fixed curve with zero offsets. The scaled error tends to zero in mean absolute value. The fraction of ordered tuples with distinct members and vanishing error tends to one. We draw no conclusion about the law on exceptional tuples. With $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and $d=0=o(a_{\rm in})$ for sampling, each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can become the next parent.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. If empty, the intersection gives the unit by degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ in every binary basis and monomial order. Independent mathematical review is pending.
