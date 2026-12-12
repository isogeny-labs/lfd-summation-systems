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
