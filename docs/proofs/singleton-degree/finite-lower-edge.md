# The common logarithmic displacement

The minimum on a full block eventually exceeds the limiting lower endpoint. Theorem 1 gives a positive first-order lower bound. Theorem 2 tests a given threshold by intersecting intervals from two adjacent-cutoff ties. Theorem 3 describes exactly what the integer offsets would need to do to approach the bound.

Use the original recursion for $b=2,4$, $\Lambda=\lambda_0 b^N$ with fixed admissible $\lambda_0$, and $t=\Lambda u$, $1\le u\le b$. Write $i=8,5$ respectively and $j=i-1$ for the two levels of *Minima*. For $l=i,j$ put $B_l=b^l$, $\lambda_l=B_l\Lambda$, and let $\rho_l>1$ and $y_l$ be the root and lower anchor at the minimizing scale $u_b$. Thus $B_l I(\rho_l)=u_b$, where $I(r)=1-r+r\ln r$. Put
$$
 t_0=\Lambda u_b+\tfrac12\ln\Lambda,\qquad
 d_l=\ln\rho_l,\qquad
 p_l=\ln y_l+\tfrac12\ln(2\pi B_l\rho_l)+\ln(1-\rho_l/2).
$$
At mean $\lambda_l$ write $\pi_m$ for the Poisson probability, $s_m=\sum_{n=0}^m2^n\pi_n$ and $x_m=e^t s_m/2^m$.

**Localization.** For every fixed $S>0$, uniformly on $F_b(t)\le L_b+S/\Lambda$ for all sufficiently large $\Lambda$, we have
$$
 t=t_0+O_S(1).
$$
At each level there is an integer $m_l$ with
$$
 n_l=m_l-\lambda_l\rho_l=O_S(1),\qquad
 x_{m_l}=y_l+O_S(1/\Lambda),\qquad
 t-t_0=p_l+d_l n_l+O_S(1/\Lambda).
 \tag{1}
$$
The only competing cutoffs there are $m_l,m_l-1$.

**Proof.** Put $e_\Lambda=(\ln\Lambda)^2/\Lambda$. By uniform Poisson approximation and the localization argument of *Shrinking lower tail*, both signed offsets from the moving minimizing phases and $u-u_b$ are $O_S(e_\Lambda)$. This step uses only the uniform approximation and the two nonzero slopes on each tie. For either level take the integer $m=m_l$ corresponding to the smaller anchor in this local chart. Thus $m=\phi_l(u)+O(1)$, with $\phi_l$ the deterministic lift in *Quantitative outer-scale convergence*. Its single-cutoff approximation gives $x_m=y_l+O_S(e_\Lambda)$ and $m-\lambda_l\rho_l=O_S((\ln\Lambda)^2)$. The larger anchor corresponds to $m-1$. The strict gaps to all other grid points and levels persist for the finite problem. Indeed the compactness reduction above any threshold strictly between $0.21688$ and $L_b$ in *Quantitative outer-scale convergence* leaves bounded offsets from the lifts with uniform approximation, and the other levels are excluded uniformly by *Distribution*.

Suppress $l$ and put $r=m/\lambda$, $q=r/2$. The exact relation $x_{m-1}/x_m=2(1-2^m\pi_m/s_m)$ and the normalizing series of *Maximizer* yield $x_{m-1}/x_m=r+O(1/\Lambda)$. Hence the two losses are
$$
 G(q,x_m)+O(1/\Lambda),\qquad G(q,r x_m)+O(1/\Lambda).
$$
Here the second horizontal argument changes by $1/(2\lambda)$ at the preceding cutoff, absorbed by smoothness. The two limiting branches cross at the smooth anchor $y(r)$ from *Minima* with common value $h(r)$ and have opposite slopes bounded away from zero. Thus for a fixed $c>0$,
$$
 F_b(t)\ge h(r)+c|x_m-y(r)|-O(1/\Lambda).
$$
Writing $n=m-\lambda\rho$, Taylor expansion gives $h(r)=L_b+h'(\rho)n/\lambda+O(n^2/\lambda^2)$. The preliminary bound on $n$ makes the quadratic term $o(1/\Lambda)$. Therefore $n_i$ is bounded above and $n_j$ is bounded below by the opposite derivative signs.

Finally Stirling and the normalization give
$$
 t=\lambda I(r)+\tfrac12\ln(2\pi m)+\ln(1-q)+\ln x_m+O(1/\Lambda).
$$
Consequently $t-t_0=p_l+d_l n_l+o(1)$ at each level, since $n_l^2/\lambda_l=o(1)$. Both $d_l$ are positive, so the one-sided bounds together force $t-t_0=O_S(1)$ and both $n_l=O_S(1)$. The preceding lower bound on $F_b$ now forces $|x_m-y(r)|=O_S(1/\Lambda)$. Using smoothness of $y$ and returning to Stirling proves (1). $\square$

# The two finite branches

Fix a level and omit $l$. In this section $q=\rho/2$ is fixed. Let the two anchors be $x_+=y$ and $x_-=\rho y$. Subscripts on derivatives indicate evaluation at $(q,x_\pm)$. Define
$$
 \begin{aligned}
 a&=x_+G_{x,+}>0,\qquad c=-x_-G_{x,-}>0,\qquad Z=(1-q)^{-1},\\
 H_\pm&=-\frac{q^2}{2}(G_{qq,\pm}+2ZG_{q,\pm}),\\
 E(v)&=\frac1B\left(\frac{v(v+1)/2+1/12+q^2 Z^2}{\rho}
                         -\frac{v Z}2\right),\\
 g_\pm(v)&=\frac1B\left(\frac{vG_{q,\pm}}2+\frac{H_\pm}{\rho}\right).
 \end{aligned}
$$
For an integer $m$ with bounded offset $n=m-\lambda\rho$ put
$$
 \begin{aligned}
 P(n)&=p+dn,\qquad
 f(n)=g_+(n)-aE(n),\qquad g(n)=g_-(n-1)+cE(n-1),\\
 T(n)&=\frac{g(n)-f(n)}{a+c},\qquad
 D(n)=\frac{cf(n)+ag(n)}{a+c}.
 \end{aligned} \tag{2}
$$
There is a local crossing of the cutoff losses for $m,m-1$ at time $\tau(n)$ with common height $V(n)$, with uniform expansions for bounded $n$,
$$
 \begin{aligned}
 \tau(n)&=t_0+P(n)+T(n)/\Lambda+O(\Lambda^{-2}),\\
 V(n)&=L_b+D(n)/\Lambda+O(\Lambda^{-2}).
 \end{aligned} \tag{3}
$$
This is a local minimum of the maximum at this level. The other level may dominate there.

**Proof.** Let $k=\lambda\rho+v$ be an integer with bounded offset $v$, and let $t_k(x)$ be the time at which $x_k=x$. Write $q_k=k/(2\lambda)$ and $Z_k=s_k/(2^k\pi_k)$. By the first correction to the normalizer from *Switches*,
$$
 \ln Z_k=-\ln(1-q_k)-\frac{q_k^2}{k(1-q_k)^2}+O(k^{-2}).
$$
Stirling's formula applied to $t_k(x)=\ln x-\ln\pi_k-\ln Z_k$ gives
$$
 t_k(x)=t_0+\ln(x/y)+p+dv+E(v)/\Lambda+O(\Lambda^{-2}).
$$
Here $\lambda I(k/\lambda)$ gives the quadratic term $v^2/(2\lambda\rho)$ in addition to $\Lambda u_b+dv$. The linear terms at order $1/\lambda$ are $v/(2\lambda\rho)$ from $\tfrac12\ln(2\pi k)$ and $-vZ/(2\lambda)$ from $\ln(1-q_k)$. The remaining terms come from $1/(12k)$ and the normalizer.

Take $(k,x)=(m,y),(m-1,\rho y)$. In the second case $\ln(x/y)=d$ cancels the change of offset in $dv$. Both times have the same leading part $t_0+P(n)$. Write $w=\Lambda(t-t_0-P(n))$. Since $x_k=x\exp(t-t_k(x))$, the two finite losses, after subtracting $L_b$ and multiplying by $\Lambda$, are respectively
$$
 aw+f(n)+O(\Lambda^{-1}),\qquad -cw+g(n)+O(\Lambda^{-1}). \tag{4}
$$
Indeed *Maximizer*, (1), applies at the strictly partial groups at either anchor, giving $H_\pm/k$ in the unscaled expansion. Taylor expansion in $q_k$ contributes $vG_{q,\pm}/(2\lambda)$, and the displacement in $\ln x$ gives the remaining terms. The errors hold for bounded $n,w$ with one $w$ derivative by the same smooth series expansion.

The two original branches are strictly increasing and strictly decreasing respectively in a fixed small time neighborhood of $t_0+P(n)$, by the limiting slopes. All other cutoffs at this level are strictly lower there by the isolated tie and uniform grid approximation. In fact at the central time the single-cutoff formula gives the limiting chart with smaller anchor $y$, and the gaps persist on a sufficiently small neighborhood. Equation (4) gives a unique crossing at $w=T(n)+O(1/\Lambda)$ by bracketing on either side, with scaled height $D(n)+O(1/\Lambda)$. This proves (3). $\square$

# The balanced height

Although $T$ is quadratic, $D$ is affine. More precisely, restoring the level indices,
$$
 D_l(n)=C_l+\beta_l P_l(n),\qquad
 \beta_l=\frac{h'(\rho_l)}{B_l d_l},\qquad C_l=D_l(0)-\beta_l p_l .
$$
Indeed $E(n-1)-E(n)=(Z/2-n/\rho)/B$. The coefficient of $n$ in $D$ is
$$
 \frac{cG_{q,+}/2+aG_{q,-}/2-ac/\rho}{B(a+c)}=\frac{h'(\rho)}B
$$
by differentiating the tie at $y(\rho),\rho y(\rho)$ as in *Minima*. Put $\alpha=\beta_i>0$, $\gamma=-\beta_j>0$, and define
$$
 z_*=\frac{C_j-C_i}{\alpha+\gamma},\qquad
 \kappa_b=\frac{\gamma C_i+\alpha C_j}{\alpha+\gamma}.
$$

**Theorem 1.** With $M_N=\min_{1\le u\le b}F_b(\Lambda u)$, for all sufficiently large admissible $\Lambda$,
$$
 M_N\ge L_b+\frac{\kappa_b}{\Lambda}-O(\Lambda^{-2}).
 \tag{5}
$$
In particular $M_N>L_b$ eventually. Directed bounds below give
$$
 0.0016266355<\kappa_2<0.0016266358,\qquad
 0.0004624932<\kappa_4<0.0004624935 .
$$

**Proof.** It suffices to consider points with $F_b(t)\le L_b+S/\Lambda$ for fixed $S>\kappa_b$. Write $z=t-t_0$. By (1), $P_l(n_l)=z+O_S(1/\Lambda)$ and the variable $w$ of (4) is bounded for both levels. Each maximum of the two lines in (4) is at least their common height at intersection. Hence
$$
 \begin{aligned}
 \Lambda(F_b(t)-L_b)
 &\ge\max(C_i+\alpha z,C_j-\gamma z)-O_S(1/\Lambda)\\
 &=\kappa_b+\max\{\alpha(z-z_*),-\gamma(z-z_*)\}-O_S(1/\Lambda).
 \end{aligned} \tag{6}
$$
The common logarithmic displacement therefore drops out of the height. The two lines were minimized over a real variable, and feasibility of simultaneous near-ties on the actual integer grids is a separate question. $\square$

# Which cutoffs meet a microscopic threshold?

Fix $S>\kappa_b$ and consider $|s|\le S$. Here is a bounded list for testing $M_N\le L_b+s/\Lambda$. Write
$$
 R_S=1+|z_*|+\frac{S+1}{\min(\alpha,\gamma)},\qquad
 \mathcal N_l=\{n\in\mathbb Z-\lambda_l\rho_l: |P_l(n)|\le R_S\}.
$$
Every possible hit is included for sufficiently large $\Lambda$. Indeed (6) bounds $|z-z_*|$ by $(S+1)/\min(\alpha,\gamma)$, and (1) supplies the remaining margin. The list sizes and offsets are bounded in terms of $S$, since $d_l>0$.

Use a common time coordinate $v=\Lambda(t-t_0)$, which can have size $O_S(\Lambda)$. For each candidate define
$$
 \begin{aligned}
 Q_l(n)&=\Lambda P_l(n)+T_l(n),\\
 A_l(n,s)&=Q_l(n)+(D_l(n)-s)/c_l,\\
 R_l(n,s)&=Q_l(n)+(s-D_l(n))/a_l .
 \end{aligned} \tag{7}
$$
A reversed interval is empty. For the exact test let $\widehat A_l$ be the $v$ coordinate at which the decreasing loss at $m_l-1$ equals $L_b+s/\Lambda$, and $\widehat R_l$ the corresponding coordinate for the increasing loss at $m_l$. Use the unique roots in the local chart of (3), with $m_l=\lambda_l\rho_l+n$.

**Theorem 2.** For all sufficiently large $\Lambda$ the exact test is
$$
 M_N\le L_b+s/\Lambda\quad\Longleftrightarrow\quad
 \exists(n_i,n_j)\in\mathcal N_i\times\mathcal N_j:
 \quad\max_{l=i,j}\widehat A_l\le\min_{l=i,j}\widehat R_l .
 \tag{8}
$$
Here and below each endpoint uses its own offset and the same $s$. With $U$ of density $1/(u\ln b)$ on $[1,b]$,
$$
 \begin{aligned}
 &\Lambda^2\Pr\big(F_b(\Lambda U)\le L_b+s/\Lambda\big)\\
 &\quad=\frac1{u_b\ln b}
 \sum_{n_i\in\mathcal N_i,\ n_j\in\mathcal N_j}
 \left[\min_{l=i,j} R_l-\max_{l=i,j}A_l\right]_+
       +O_S(\ln\Lambda/\Lambda).
 \end{aligned} \tag{9}
$$
The error is uniform even at tangencies. The sum depends on $N$. An isolated equality counts in (8) and has zero length in (9).

**Proof.** By (4) and strict monotonicity, both individual roots exist on the chart and
$$
 \widehat A_l=A_l+O_S(1/\Lambda),\qquad
 \widehat R_l=R_l+O_S(1/\Lambda).
$$
Indeed take bounded $w$ on either side of the predicted root with a margin of one and use the nonzero slopes. All points between the exact roots when ordered are in this chart. Necessity in (8) follows from localization. Conversely, at an intersection the adjacent cutoffs at both levels meet the threshold and all other cutoffs have a strict gap. To see the latter directly, $t=t_0+O_S(1)$ implies $u\to u_b$ and each chosen $x_{m_l}\to y_l$. Thus the two phase grids converge to the two minimizing grids by the single-cutoff formula. The compactness reduction in (1) and the uniform inactive-level gap exclude the remaining cutoffs. Also $u_b$ is interior, so there is no clipping at block ends.

Within a level the centers of distinct candidates are separated by at least $\Lambda d_l-O_S(1)$ in $v$. Thus the exact intersections for distinct pairs are disjoint, and each has bounded length. The positive part of the overlap changes by $O_S(1/\Lambda)$ under the endpoint perturbations, without any division by a small overlap. Finally $du=dv/\Lambda^2$ and the density differs from $1/(u_b\ln b)$ by $O_S(\ln\Lambda/\Lambda)$ on all candidate intervals. This proves (9). $\square$

## A formula for the truncated minimum

For each pair put
$$
 H_N(n_i,n_j)=\max_{l,r\in\{i,j\}}
 \frac{Q_l-Q_r+D_l/c_l+D_r/a_r}{1/c_l+1/a_r},
 \qquad H_N^*=\min_{\mathcal N_i\times\mathcal N_j} H_N .
$$
The terms with $l=r$ give $D_l$. All four inequalities $A_l\le R_r$ hold precisely when $s\ge H_N$. In particular the test uses the actual mismatch of the times and both one-sided slopes. Uniformly,
$$
 \min\{S,\Lambda(M_N-L_b)\}=\min\{S,H_N^*\}+O_S(1/\Lambda).
 \tag{10}
$$
Indeed exact feasibility implies $H_N^*\le s+O_S(1/\Lambda)$, and $s\ge H_N^*+C_S/\Lambda$ implies exact feasibility for sufficiently large $C_S$, by the endpoint errors and positive denominators. To apply these implications inside $[-S,S]$, note from (5) that the true scaled minimum is positive eventually. If $H_N^*\le0$, testing at $s=C_S/\Lambda$ contradicts (5) for large $\Lambda$. The upper truncation then gives (10) in all cases. Use (8) when a decision is needed inside the error range of (10).

# Arithmetic of approaching the bound

Define
$$
 n_l^*=(z_*-p_l)/d_l,\qquad
 \Delta_*=T_i(n_i^*)-T_j(n_j^*) .
$$
For each $N$, let $m_l$ be a nearest integer to $\lambda_l\rho_l+n_l^*$, with either convention at ties, and write $e_l=m_l-\lambda_l\rho_l-n_l^*$.

**Theorem 3.** Along any subsequence $N\to\infty$,
$$
 \Lambda(M_N-L_b)\longrightarrow\kappa_b
 \quad\Longleftrightarrow\quad
 \begin{cases}
 e_i\to0,\quad e_j\to0,\\
 \Lambda(d_i e_i-d_j e_j)\to-\Delta_* .
 \end{cases} \tag{11}
$$
Every such subsequence has successive gaps tending to infinity.

**Proof.** Suppose the scaled minimum tends to $\kappa_b$. At a minimizer (6) forces $t-t_0\to z_*$. Thus the candidate offsets tend to $n_l^*$ by (1), so their integers are eventually the unique nearest ones in the statement. Both $D_l$ tend to $\kappa_b$. By (4), the scaled level maximum equals
$$
 D_l+\max\{a_l(v-Q_l),-c_l(v-Q_l)\}+O(1/\Lambda).
$$
As neither level exceeds the scaled minimum at the chosen point, both $v-Q_l$ tend to zero. Therefore $Q_i-Q_j\to0$, giving (11). Conversely, the arithmetic conditions imply $D_i,D_j\to\kappa_b$ and $Q_i-Q_j\to0$. Taking $v=Q_i$ realizes the two local charts simultaneously and gives scaled value $\kappa_b+o(1)$ by (4) and the exclusions in Theorem 2. Bound (5) finishes the equivalence.

For the gap assertion, suppose two indices $N,N+k$ recur in this subsequence at fixed positive separation $k$. Set $h=b^k$. For either level
$$
 e_l(N+k)-h e_l(N)\in\mathbb Z+(h-1)n_l^* .
$$
The difference tends to zero, so it must vanish eventually along these pairs by discreteness. But then the expression $\Lambda(d_i e_i-d_j e_j)$ at $N+k$ equals $h^2$ times its value at $N$. This is impossible since $\Delta_*\ne0$ by the directed tests. Bounded gaps infinitely often would give such a fixed separation. $\square$

This also proves that $\liminf_N\Lambda(M_N-L_b)=\kappa_b$ exactly when the simultaneous conditions in (11) occur along some subsequence. They demand a specified signed mismatch at shrinking precision. Density of the two phases in a fixed torus alone would not imply this condition. We do not establish the existence of such a subsequence.

# Reproducible signs and constants

Run the following in the proof directory with Python 3.10 or newer and assertions enabled.

    python3 verify_minima.py | diff - minima-checks.txt
    python3 verify_maximizer.py | diff - maximizer-checks.txt
    python3 verify_switches.py | diff - switches-checks.txt
    python3 verify_outer_rate.py | diff - outer-rate-checks.txt
    python3 verify_shrinking_lower_tail.py | diff - shrinking-lower-tail-checks.txt
    python3 verify_finite_lower_edge.py | diff - finite-lower-edge-checks.txt

Use the rational coordinate centers with radii $10^{-14}$ of *Minima*. The two groups at each level are checked for strictly partial use before evaluating $G_q,G_x,G_{qq}$ by the price series. The relevant group pairs are $(6,5),(7,6)$ for ratio two and $(5,5),(9,6)$ for ratio four. The ninth group uses the additional capacity in the earlier minimum checker. The strict slope signs are tested on the coordinate boxes. All operations use the outward intervals in units of $2^{-240}$ and the tail bounds from *Maximizer*. For $p_l$ the script reduces the logarithms to arguments $4y,2(1-q),\pi\rho/4,2$ and uses the logarithm and Machin enclosures in *Switches*.

The script computes $D(0)$ and $D(1)$ by (2) and checks that the interval for their difference divided by $d$ overlaps the slope enclosure from *Distribution*. It then evaluates the two-line intersection and checks both heights at the resulting offsets against the enclosure for $\kappa_b$. The identities used here are algebraic. Interval overlap is a consistency check. In addition to the bounds in Theorem 1, the directed enclosures give

| $b$ | $z_*$ | $n_i^*$ | $n_j^*$ |
|---:|:---:|:---:|:---:|
| 2 | $(3.092001,3.092004)$ | $(14.315359,14.315362)$ | $(13.371933,13.371936)$ |
| 4 | $(3.553023,3.553026)$ | $(14.267241,14.267244)$ | $(12.749112,12.749115)$ |

For the signs in (11) the bounds are
$$
 -0.218811<\Delta_*<-0.218808\quad(b=2),\qquad
 -0.132740<\Delta_*<-0.132737\quad(b=4).
$$
These tests give no explicit first block for the asymptotic conclusions.

# Scope

In (9) the random choice is the logarithmically sampled outer scale $U$. For $t=\ln(\beta A/p)$, $F_b(t)=\beta M_\tau/p$ in *Recursion*. The field limit at each fixed multiplier precedes the outer-scale limit. There is no assertion about simultaneous growth of the multiplier and the field degree. The adjustable version of *Attainable* allows continuously varying means and has a different outer limit concentrated at $C_*$. The two integer conditions here concern the original recursion only.

For each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. This gives no lower-tail law for exceptional choices. Each step has at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can become the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/c^2)$. An empty intersection gives the unit by degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are exactly pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
