# Curvature and the finite Poisson correction

Use the limiting allocation $G(q,x)$ of *Large Pool*. At a finite unrestricted breakpoint take $q=m/(2\lambda)$ and $x=T s_m/2^m$, where $T=\beta A/p$. Denote the scaled loss in (2) of that paper by $G_m(q,x)$. The following local expansion treats $q,x$ as independent variables. Imposing the relation with $T$ for integer $m$ is a separate step.

## A fixed partial group

Suppose the first $h-1$ replacement groups are filled and group $h$ is strictly partial. On this open region let
$$
 \begin{aligned}
 A_i(x)&=x(2^i-2^{-h})e^{-x2^i},\\
 B_l(x)&=x(2^{-l}-2^{-h})(1-e^{-x2^{-l}}),\\
 N(q,x)&=\sum_{i\ge0} q^i A_i(x)-\sum_{l=1}^{h-1}q^{-l}B_l(x),\\
 Z(q)&=\sum_{i\ge0}q^i=(1-q)^{-1}.
 \end{aligned}
$$
Then $G=N/Z$. Indeed every unit of missing budget earns the replacement price $x2^{-h}$ and the earlier groups earn their full excess above that price. For $0<q<1$, $x>0$ the displayed series and their first two derivatives converge uniformly on compact subsets.

**Local expansion.** Uniformly on any compact subset of this open region in $(0,1)\times(0,\infty)$,
$$
 G_m=G+\frac{H}{m}+O(m^{-2}),\qquad
 H=-\frac{q^2}{2}\left(G_{qq}+\frac{2G_q}{1-q}\right). \tag{1}
$$

**Proof.** At a finite cutoff multiply each $q^i$ in $N,Z$ by
$$
 a_m(i)=
 \begin{cases}
 \prod_{j=0}^{i-1}(1-j/m),&0\le i\le m,\\
 0,&i>m,\\
 \prod_{j=1}^l(1+j/m)^{-1},&i=-l<0.
 \end{cases}
$$
These are exactly the backward and forward ratios of the budget weights relative to group $m$, after removing $q^i$. Denote the modified sums by $N_m,Z_m$. The strict inequalities defining the partial group persist for large $m$ by uniform convergence of the missing budget and the first $h$ capacities. This follows from geometric domination on the compact set and convergence of each fixed ratio. Thus $G_m=N_m/Z_m$ there.

For all $i\ge0$ we have
$$
 a_m(i)=1-\frac{i(i-1)}{2m}+O(i^4/m^2).
$$
For $i\le m$ the union bound and the first two inclusion-exclusion bounds for independent events of probabilities $j/m$ bound the error by half the square of their sum. For $i>m$ the stated error dominates both terms. The finitely many negative indices have the same expansion with error $O_h(m^{-2})$ by Taylor's theorem. Summing against the powers of $q$ is uniform since $q$ stays away from zero and one and $A_i$ are bounded. Thus for $F=N,Z$ we have $F_m=F-q^2 F_{qq}/(2m)+O(m^{-2})$. Taking the quotient and differentiating $N=ZG$ proves (1). $\square$

At any interior stationary point with negative definite Hessian the correction $H$ is strictly positive. This sign depends on accounting for the change in normalization as well as the ratios.

# A unique global maximum

Recall the limiting loss of *Large Pool*. Here $0<q<1$, $x>0$ and
$$
 \begin{aligned}
 w_i&=(1-q)q^i,\quad
 L=\sum_{i\ge0} w_i x2^i e^{-x2^i},\quad
 D=\sum_{i\ge0} w_i e^{-x2^i},\\
 C_l&=(1-q)q^{-l}(1-e^{-x2^{-l}}),\qquad l\ge1,\\
 G&=L-x\max\left\{\sum_{l\ge1}2^{-l}v_l:
                   0\le v_l\le C_l,\ \sum_{l\ge1}v_l\le D\right\}.
 \end{aligned}
$$
At $q=0$ take $G=x e^{-x}/2$. Write $F_h=N/Z$ with the specified $h$ in Section 1, now evaluated whether or not group $h$ is partial. Then
$$
 F_h=L-x\left[2^{-h}D+\sum_{l<h}(2^{-l}-2^{-h})C_l\right]\le G.
 \tag{2}
$$
Indeed the bracket upper bounds the replacement value by charging all budget at price $2^{-h}$ and adding the full excess available at higher prices. Equality holds when the cumulative capacities first reach $D$ at $h$, including exact fills.

**Theorem.** There is a unique global maximum $C_*=G(q_*,x_*)$. The Hessian there is negative definite. Groups one through five fill to capacity and group six receives strictly between zero and its capacity. With
$$
 z_c=(0.5652701122979951216818,\ 0.3104185332488143611920)
$$
the Euclidean distance from $(q_*,x_*)$ to $z_c$ is less than $10^{-20}$, and
$$
 0.217507622585885422730<C_*<0.217507622585885422732. \tag{3}
$$

## Proof by a finite certificate

All inequalities below are checked by the integer certificate described in the next subsection. Consider
$$
 \mathcal B=[0.55,0.58]\times[0.30,0.32].
$$
Outside its interior $G<0.2175$. To see this, use the small and large $x$ bounds of *Large Pool*, Section 3, and its finite cover on $[0,1]\times[2^{-15},4]$. Stop on boxes strictly inside $\mathcal B$ or with certified upper bound below $0.2175$, bisecting both coordinates otherwise. The check terminates after 231,921 boxes including parents. Since *Large Pool* gives a value above $0.2175$, all maxima lie in the interior.

On $\mathcal B$ the normalized residuals
$$
 P_h=\frac{D-\sum_{l=1}^h C_l}{1-q}
$$
satisfy $P_4>0$ and $P_8<0$. Thus (2) implies $G=\max_{5\le h\le8} F_h$ on this box. We certify on the whole box for each of these four smooth functions that
$$
 \max(F_{h,qq},F_{h,xx})+|F_{h,qx}|<-1 .
$$
In particular each Hessian is bounded above by minus the identity in quadratic form. For any center $z\in\mathcal B$ integration on line segments gives
$$
 F_h(y)\le F_h(z)+\nabla F_h(z)\cdot(y-z)-\tfrac12\|y-z\|^2
 \le F_h(z)+\tfrac12\|\nabla F_h(z)\|^2. \tag{4}
$$
The last expression is below $0.2175$ at the respective centers
$$
 \begin{array}{c|cc}
 h&q&x\\\hline
 5&0.55875328&0.31639858\\
 7&0.56899938&0.30723094\\
 8&0.57112970&0.30552464
 \end{array}
$$
so every global maximizer must maximize $F_6$ on the box. By strict concavity there is only one. It lies in the interior, hence $\nabla F_6(q_*,x_*)=0$.

At $z_c$ the gradient norm of $F_6$ is below $10^{-20}$. Integrating the Hessian between $z_c$ and the stationary point and using Cauchy–Schwarz bounds their distance by this norm. On the coordinate box of that radius $P_5>0$ and $P_6<0$, so $G=F_6$ on an open neighborhood of the maximum. Direct evaluation at $z_c$ and (4) prove (3). $\square$

## Arithmetic behind the certificate

The global cover uses the directed upper bound from the checker of *Large Pool*. On $\mathcal B$ the new checker uses closed intervals with endpoints in units of $2^{-240}$. Every arithmetic operation rounds outwards. To bound $e^{-x2^i}$, start from $1-z\le e^{-z}\le1-z+z^2$ at $z=x2^{-120}$ and square 112 times to get index $-8$. Successive squarings reach index nine.

For each $h$ write $t=2^i$, $e_i=e^{-xt}$ and $u=2^{-h}$. The terms of $F_h$ are products
$$
 (1-q)q^i\cdot(t-u)x(e_i-\mathbf 1_{i<0}),\qquad i\ge1-h.
$$
The first two $x$ derivatives of the second factor are $(t-u)(e_i-\mathbf 1_{i<0}-xt e_i)$ and $(t-u)t e_i(xt-2)$. Differentiate the first factor directly in $q$. The terms of $P_h$ are $q^i(e_i-\mathbf 1_{i<0})$ starting at $i=-h$. In all these sums including first and second derivatives of $F_h$, a term at $i\ge10$ has absolute value at most
$$
 4(i+1)^2 2^{3i} 2^{-0.30\cdot2^i}.
$$
This follows from $q,x<1$, $x\ge0.30$ and the displayed factors. The majorant decreases by a factor greater than two per step, with first term below $2^{-260}$. Adding $[-10^{-45},10^{-45}]$ therefore covers the omitted tails. The Hessian tests use 150 boxes of side $0.002$ for each of four functions. The remaining tests use the indicated centers and boxes directly.

# The first correction at large multiplier

Use $A=\sqrt2\varphi(w_0)$ and $p=1-\Phi(w_0)$ at fixed finite standardized offset $w_0$. Let $M$ denote the maximum limiting scaled gap for the adjustable towers of *Attainable* at multiplier $\beta$. Set $T=\beta A/p$, $t=\ln T$, and define
$$
 J(q)=\frac{1}{2q}-1+\ln(2q),\qquad
 \delta(q,x)=\tfrac12\ln\!\frac{J(q)}{2\pi}+\ln Z(q)-\ln x .
$$
Use stars for evaluation at the maximizer $z_*=(q_*,x_*)$. In a neighborhood of this point $J$ and $J'$ are positive since $q_*>1/2$.

**Theorem.** In the iterated limit of *Large Pool*,
$$
 \frac{\beta M}{p}
 =C_*+\frac{K}{t}+\frac{K\ln t}{2t^2}+O(t^{-2}),\qquad
 K=J_* H_*=-\frac{J_*q_*^2}{2}G_{qq}(z_*).
 \tag{5}
$$
In particular
$$
 0.0024194297118996745<K<0.0024194297118996747.
$$
Every maximizing unrestricted breakpoint is eventually finite with positive Poisson mean and satisfies
$$
 \|(q,x)-z_*\|=O(t^{-1}),\qquad
 m=\frac{t-\tfrac12\ln t+\delta_*}{J_*}+O(1),\qquad
 \lambda=\frac{m}{2q_*}+O(1). \tag{6}
$$


## The constraint from the integer cutoff

By *Large Pool*, maximizing the scaled gap $\beta M/p$ reduces to the scaled losses at unrestricted breakpoints $s_m=\sum_{j=0}^m2^j\pi_j$ for Poisson masses $\pi_j$ of mean $\lambda$, including $m=\infty$. The maximum is attained by *Attainable* and the breakpoint lemma. The escape analysis of *Large Pool* and uniqueness above show that all maximizers among the breakpoints have $m,\lambda\to\infty$ and $(q,x)\to z_*$. Indeed every sequence has a subsequence with these parameters converging to a maximizing pair. A sequence staying outside any fixed neighborhood would contradict this. We henceforth use a closed neighborhood of $z_*$ where the partial group is six and $J,J'$ are bounded below by positive constants.

With $\lambda=m/(2q)$, the exact relation $x=T s_m/2^m=T\pi_m Z_m(q)$ and Stirling's formula give
$$
 \ln x=t-mJ(q)-\tfrac12\ln(2\pi m)+\ln Z(q)+O(m^{-1}).
 \tag{7}
$$
The estimate is uniform by the expansion of $Z_m$ in Section 1. For feasible points in this neighborhood it implies $m\asymp t$, then $m=t/J(q)+O(\ln t)$, and finally
$$
 mJ(q)=t-\tfrac12\ln t+\delta(q,x)+O((\ln t)/t).
 \tag{8}
$$
Thus $1/m=J(q)/t+J(q)\ln t/(2t^2)+O(t^{-2})$. By (1), with $B_1(q,x)=J(q)H(q,x)$ we have uniformly there
$$
 G_m(q,x)=G(q,x)+\left(\frac1t+\frac{\ln t}{2t^2}\right)B_1(q,x)+O(t^{-2}). \tag{9}
$$
All required derivatives of the smooth branch are bounded on a sufficiently small closed neighborhood by the exponential tails in Section 2.

## A feasible lower bound and localization

Choose $m$ nearest to $(t-\tfrac12\ln t+\delta_*)/J_*$. At $q=q_*$ the exact log ratio $\ln(T\pi_m Z_m(q)/x_*)$ is bounded independently of $t$ by (7). At $q=q_*\pm c/t$ its change is $\mp cJ'_*/J_*+o(1)$ for any fixed $c$. This follows by subtracting (7) at the two parameters, using the formula for the logarithm even before enforcing the target $x_*$. Choosing $c$ sufficiently large gives opposite signs. Continuity supplies a feasible $q=q_*+O(t^{-1})$ with $x=x_*$ and exactly this integer $m$. The mean and phase are free in the adjustable construction at each fixed $T$, so this point is admissible.

The gradient of $G$ vanishes at $z_*$. Hence the lower bound obtained from (9) at this point is the right side of (5) up to $O(t^{-2})$. For any maximizing breakpoint put $u=\|(q,x)-z_*\|$. By (4) the leading value is at most $C_*-u^2/2$, and $B_1(q,x)=K+O(u)$. Comparing with the lower bound gives
$$
 u^2/2\le O(u/t)+O(t^{-2}).
$$
This forces $u=O(t^{-1})$, proving (5) and then (6) by (8). In particular integer rounding need not be neglected to obtain the displayed logarithmic term. Stationarity gives the stated formula for $K$ from (1). Its interval follows by evaluating that formula on the coordinate box around $z_c$, bounding $\ln(2q)$ by the alternating series for $\ln(1+y)$ at $y=2q-1\in(0,1)$ through orders 40 and 41. $\square$

# Scope and verification

The assertion concerns the optimum after taking a critical limit **at each fixed multiplier**. It does not justify growing the multiplier with the field degree. For each fixed $T$ and each selected finite breakpoint, take the corresponding $\lambda$ and $\theta=\log_2(s_m A/p)$ on the adjustable towers of *Attainable*. The positive means allowed by the original recursion form a geometric progression, so the continuous adjustment in (7) is unavailable there. No matching correction is claimed for that recursion.

For either trace class these settings have $B/\sqrt k\to\beta$, $k\sim n/a$, $a\to\infty$, $a\le\lfloor n^{0.03}\rfloor$ and target mask parameter $d=0$. By *Critical* the limiting gap is for typical independent selected tuples, in mean absolute error for $\sqrt k(d_B-d_*)$ where $d_B,d_*$ are the pooled and unrestricted optima. The common seed gives at least $2^{n^2/4-O(n^{1.96})}$ accepted choices of space, all extending the preceding member and preserving the prescribed unrestricted orbit. A fraction tending to one of ordered tuples have distinct members and satisfy the profile to vanishing scaled error. Every sibling may serve as next parent. No bound for an arbitrary exceptional tuple follows.

Each sibling retains the degree conclusions of *Conditioned*. After target specialization intersect the permitted label pairs with $u_0+v_0=\operatorname{Tr}(b_*/c^2)$ for arbitrary offsets and nonzero coefficients $b_*,c$. An empty intersection gives the unit through degree $2(a+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on the compatible labels, with iterative Boolean degree $\Omega((n/\log n)^{1/3})$ for a reduced basis for every binary basis and monomial order. Sampling itself uses the fixed curve and zero offsets.

## Reproducible checks

With Python 3.10 or newer and assertions enabled, run in the directory containing the checker for *Large Pool*.

    python3 verify_maximizer.py | diff - maximizer-checks.txt

The certificate uses integer endpoints and rational input constants throughout. The final four output lines are separate floating-point illustrations for $t=100,1000,10000,100000$. They round the proposed cutoff, bisect in $q$ for the target $x$, and compare the resulting normalized loss to (5) after multiplying the residual by $t^2$. The log probability uses Stirling through $1/(12m)$ and the finite ratio comparison uses 161 initial weights and 54 replacement groups. These checks concern feasible choices and do not certify exact finite maximizers.

The bounded term after multiplying the error by $t^2$ could depend on the fractional part of the predicted cutoff. We do not identify it here. This proof and the underlying manuscripts await independent review.
