# Reduction to exact fills

Use the profile of *Critical* and the adjustable towers of *Attainable*. Fix finite $w_0$, let $A=\sqrt2\varphi(w_0)$, $p=1-\Phi(w_0)$, $r=p/A$, and set $T=\beta/r$. We study $T M/A$ for large $T$, with $M$ the worst limiting gap at fixed $\beta$. The critical limit in the field degrees is taken first.

For each Poisson mean $\lambda\ge0$ put $\pi_j=e^{-\lambda}\lambda^j/j!$ with the usual point mass at zero if $\lambda=0$. Set $s=r2^\theta$ and divide the values by $A$. In the allocation for unrestricted observations change variables to $z_j=h_j y_j/A$. The normalized unrestricted and pooled values $U(s)$ and $P_T(s)$ both maximize
$$
 \sum_{j\ge0} z_j,\qquad \sum_{j\ge0}2^j z_j\le s,\qquad 0\le z_j\le c_j(s).
$$
The unrestricted caps are $\pi_j$ and the pooled caps are $\pi_j(1-e^{-Ts/2^j})$. Fill in increasing $j$ in either case, allowing unused budget or a partial final group.

**Lemma.** For each $\lambda$, the maximum of $U(s)-P_T(s)$ on $s>0$ is attained among
$$
 s_m=\sum_{j=0}^m 2^j\pi_j,\qquad m=0,1,\ldots,\infty,\qquad s_\infty=e^\lambda.
$$

**Proof.** Extend both values by zero at zero. The pooled value is concave in $s$. A convex combination of feasible allocations at two budgets is feasible at the combined budget by concavity of every pooled cap and linearity of the cost. Both values are continuous at zero since each is at most $s$, and concavity gives continuity on the positive axis. The unrestricted value is affine between successive listed budgets and on $[0,s_0]$ by greedy filling. Hence the difference is convex on each such interval, and its maximum there is at an endpoint. On $[s_\infty,\infty)$ the unrestricted value is one and the pooled value is nondecreasing. The listed points form a compact set, and zero budget adds no larger gap. This proves the claim, including coincident endpoints for $\lambda=0$. $\square$

## An exact lower bound at large multipliers

Take $\lambda=\ln T$ and $s=s_0=1/T$ for $T\ge1$. The unrestricted budget goes entirely to group zero. The pool buys $(1-e^{-1})/T$ there, leaving budget $1/(eT)$. Group one has pooled capacity $(\ln T)(1-e^{-1/2})/T$ at cost two per unit. As soon as $2(\ln T)(1-e^{-1/2})\ge e^{-1}$ it can absorb the remaining budget. Hence
$$
 T(U-P_T)=1/(2e),\qquad T M/A\ge 1/(2e).
$$
This uses the full parameter range for adjustable towers. The original recursion restricts the admissible positive means and need not admit this particular choice.

# The limiting constant

The preceding lower bound is **not sharp**. We give a two-variable optimization for the correct constant. Write $F(v)=v e^{-v}$, $v\ge0$. For $0<q<1$, $x>0$, put
$$
 \begin{aligned}
 w_i&=(1-q)q^i\quad (i\ge0),\\
 L&=\sum_{i\ge0} w_i F(x2^i),&
 D&=\sum_{i\ge0} w_i e^{-x2^i},\\
 C_l&=(1-q)q^{-l}(1-e^{-x2^{-l}})\quad(l\ge1).
 \end{aligned}
$$
Here $D$ is a fraction of budget, unrelated to the degree cap of earlier papers. Define
$$
 R(D,C)=\max\left\{\sum_{l\ge1}2^{-l}v_l:
 0\le v_l\le C_l,\ \sum_{l\ge1}v_l\le D\right\},\qquad
 G(q,x)=L-x R(D,C).
$$
Spend $D$ in order, taking $v_l=\min(C_l,(D-\sum_{h<l}v_h)_+)$. This prefix rule maximizes every prefix sum and hence the objective by summation by parts. It allows both partial ties and budget left over after the entire list. Put $G(0,x)=F(x)/2$.

**Theorem.** For the adjustable recursion of *Attainable*,
$$
 \lim_{T\to\infty}\frac{T M}{A}
 = C_*=\max_{0\le q<1,\ x>0}G(q,x).
 \tag{1}
$$
Here $M$ is evaluated at $\beta=rT$. In particular $M\sim C_*p/\beta$. The limit takes the supremum of critical profiles separately at each multiplier. It is not a joint assertion when $\beta$ grows with the field degree.

## A finite identity

At a finite breakpoint $m$ let
$$
 x=\frac{T s_m}{2^m},\quad
 w_i^{(m)}=\frac{2^{m-i}\pi_{m-i}}{s_m}\quad(0\le i\le m),\qquad
 C_l^{(m)}=\frac{2^{m+l}\pi_{m+l}}{s_m}(1-e^{-x2^{-l}}).
$$
Extend the weights by zero beyond $m$. Write $L_m,D_m$ for the sums defining $L,D$ with these weights. Exactly,
$$
 T(U(s_m)-P_T(s_m))=L_m-xR(D_m,C^{(m)}). \tag{2}
$$
Indeed all pooled entries through $m$ fit since their unrestricted counterparts use exactly the budget. Their missing value times $T$ is $L_m$, and their missing budget divided by $s_m$ is $D_m$. Each following group $m+l$ supplies up to $C_l^{(m)}$ of that normalized budget at scaled value $x2^{-l}$ per unit. No use of an approximate Poisson ratio has yet been made.

## When the scaled gap vanishes

View the weights at $j\le m$ as a Poisson variable of mean $2\lambda$ conditioned to be at most $m$, written in reverse order. The same budget distribution at $m=\infty$ is the unconditioned Poisson law of mean $2\lambda$. In either case the scaled gap is bounded above by
$$
 \sum_{j\le m} \frac{2^j\pi_j}{s_m} F(Ts_m/2^j)
 \le 2\max_{j\le m} \frac{2^j\pi_j}{s_m}. \tag{3}
$$
The first bound uses the retained allocation. The second follows by summing $F(v)\le2\int_{v/2}^v e^{-z}\,dz$ on disjoint dyadic intervals.

If $\lambda$ remains bounded as $T\to\infty$, the gap in (3) tends uniformly to zero. Indeed $s_m\ge e^{-\lambda}$, so each fixed-$j$ kernel tends uniformly to zero. The budget tails are bounded by the unconditioned Poisson tails divided by the probability of zero, uniformly small for large cutoffs. Thus we may take $\lambda\to\infty$. The case $m=\infty$ now gives zero by the vanishing maximal Poisson atom.

For finite $m$ pass to a subsequence with $m/(2\lambda)\to q$ in $[0,\infty]$. If $q\ge1$, the maximal budget weight tends to zero as well. A mode is at $j_*=\min(m,\lfloor 2\lambda\rfloor)$ with $j_* /(2\lambda)\to1$. Every fixed number of predecessors have weight asymptotic to the mode by successive ratios. Their total is at most one, which suffices by taking arbitrarily many. This covers approach to one from below even when the conditioning event is rare.

## Geometric weights at the cutoff

Suppose $0\le q<1$. Successive backward ratios of the budget weights are $(m-i)/(2\lambda)$ at distance $i$ from the cutoff. They are eventually bounded by a fixed number below one. For each fixed $i$ the ratio to the zeroth weight tends to $q^i$, also when $q=0$ and $m$ stays bounded, with zero extension understood. Summation and normalization give
$$
 w_i^{(m)}\longrightarrow (1-q)q^i
$$
in absolute sum, taking $0^0=1$. If $x\to0$ or $x\to\infty$, bounded convergence with these tight weights makes $L_m\to0$.

For $x\to x_0\in(0,\infty)$ and $0<q<1$ the same argument gives $L_m\to L$ and $D_m\to D$ at $x_0$. Moreover,
$$
 C_l^{(m)}=w_0^{(m)}
 \left(\prod_{h=1}^l\frac{2\lambda}{m+h}\right)(1-e^{-x2^{-l}})
 \longrightarrow C_l
$$
for each fixed $l$. Cutting the replacement list after $J$ terms costs at most $2^{-J-1}$ in $R$ since $D_m\le1$. The finite greedy rule is continuous across ties, proving convergence in (2) to $G(q,x_0)$. When $q=0$, already $C_1^{(m)}\to\infty$, so all of $D_m$ fits in the first replacement group. This gives $F(x_0)/2$, as claimed. These cases exhaust the possible limits by extraction.

The same arguments give continuity of $G$ for $0\le q<1$, $x>0$. Its decay is uniform as $q\to1$ since $L\le2(1-q)$. On compact subintervals of $[0,1)$ the weights are uniformly tight, giving uniform decay at either end of the $x$ range. Thus the positive supremum is attained. The phase lemma and the preceding classification give the upper bound in (1).

## Realizing parameters along the full multiplier limit

Fix $q\in(0,1)$ and $x>0$. Put $\rho=2q$. It suffices to have $m/\lambda\to\rho$ and
$$
 T\pi_m\to (1-q)x,
$$
since $T s_m/2^m=T\pi_m/w_0^{(m)}$. For $\rho\ne1$ let $I=1/\rho-1+\ln\rho>0$, $m=\lfloor(\ln T)/I\rfloor$ and initially $\lambda_0=m/\rho$. Stirling's formula gives
$$
 \ln(T\pi_m(\lambda_0))
 =\ln T-mI-\tfrac12\ln(2\pi m)+o(1).
$$
The derivative of $\ln\pi_m(\lambda)$ is $m/\lambda-1$. On $|\lambda-\lambda_0|\le K\ln m$ it tends uniformly to the nonzero number $\rho-1$. For fixed sufficiently large $K$ the intermediate value theorem therefore gives $\lambda$ in the interval with $T\pi_m=(1-q)x$ exactly.

When $\rho=1$ take $m$ nearest to $(T/((1-q)x))^2/(2\pi)$ and $\lambda=m$. Stirling gives the required limit. When $q=0$ take $m=0$, $\lambda=\ln(T/x)$. These choices apply for all sufficiently large real $T$. For each such $T$ set $s=s_m$ and $\theta=\log_2(s/r)$. Both parameters are finite at this stage, so *Attainable* realizes them for either trace class on adjustable towers. This proves the lower bound and (1). $\square$
