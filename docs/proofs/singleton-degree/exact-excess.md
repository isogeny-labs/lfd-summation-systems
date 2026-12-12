# Peaks grouped by convergent denominator

Use *Finite positive excess for fixed translations* with irrational $\sigma$, $b=2,4$, $\Lambda=\lambda_0 b^N$, $0<\tau\le1/54$, $R=\Lambda^{1/(3-2\tau)}$, $s>0$, $0\le\beta<\tau$, $p=\tau-\beta$. Write
$$
 Y_N(\xi)=\frac{R^3\Pr_U(X_{\eta_N,\xi}(U)\le L_b+s/R)-c_b s^3}{R^\beta}
$$
for the translated phase model with first translation sequence $\eta_N$ and fixed second translation $\xi$. Here $U$ has logarithmic density in the block. Select the primitive direction of *Dual sums* on each block independently of both shifts. For $a=m/d$ inside the band $R|a-\sigma|\le C$ define
$$
 \begin{aligned}
 z_N&=DR(a-\sigma),\qquad
 t_N(\xi)=\frac R d\langle d(\mathcal A_N(a)+\xi-a\eta_N)\rangle,\\
 B_N(\xi)&=\frac{R^p}{d} J(z_N,t_N(\xi)).
 \end{aligned}
$$
Here $\mathcal A_N(a)$ is the exact stationary action, the brackets give signed representatives in $[-1/2,1/2)$, and $J$ is the section integral from *Exceptional fixed translations*. Put $B_N=0$ outside the band. We have
$$
 Y_N=B_N+O(R^{-\beta-1/10000}),\qquad
 0\le J(z,t)\ll (1+|t|)^{-1/2}.
$$
Thus the limsup is unchanged if we use $B_N$. For each convergent $m/Q$ define $u(Q)=Q|\sigma-m/Q|^p$, $l_Q=Q^{-1/p}$ and
$$
 P_Q=\sup\{B_N(\xi):\ \xi\in\mathbb R/\mathbb Z,
             m/Q\text{ selected in band on block }N\}.
$$
Use zero for an empty family. Irrationality makes each such block family finite, and translation in $\xi$ removes the dependence of $P_Q$ on $\eta_N$.

**Necessary condition.** For $h>0$ and a gauge $g(r)=r^p L(1/r)$ of *Hausdorff measures of exceptional translations*, abbreviated *Gauges*, put
$$
 S_h(\epsilon)=\sum_{Q:\,P_Q>h-\epsilon} L(Q^{1/p})
 \qquad(0<\epsilon<h).
$$
If any one of these sums converges, the set $\{\xi:\limsup_N Y_N(\xi)=h\}$ has zero $\mathcal H^g$ measure for every prescribed first sequence. If only finitely many denominators qualify for some $\epsilon$, the set is empty.

**Proof.** Fix $w=h-\epsilon>0$. A point in the set has $B_N>w$ infinitely often. Such blocks require $d\ll_w R^p$ in the band and hence $d|\sigma-m/d|^p\ll_w1$. Their denominators tend to infinity by irrationality and the directions are eventually convergents by Legendre's theorem. Necessarily $P_d>w$. For each such denominator $Q$ and block put $T=R/Q^{1/p}$. The inequality $B_N>w$ gives $T\gg_w1$ and
$$
 |t_N|\ll_w T^{2p}.
$$
It follows that $\xi$ lies on the grid of $Q$ arcs centered at $a\eta_N-\mathcal A_N(a)+j/Q$ with radius $O_w(l_Q T^{-1+2p})$. Summing the gauges of their diameters over the blocks of one denominator costs $O_w(L(Q^{1/p}))$ by geometric summation as in Section 1 of *Gauges*. The convergent series therefore gives a summable limsup cover. $\square$

# Regularity and the cost of excluding overshoots

Let $\mathcal N_Q$ be the finite family of blocks in the definition of $P_Q$ and let $M_Q(\xi)=\max_{N\in\mathcal N_Q} B_N(\xi)$, with zero for an empty family. Fix $w>0$. The following estimates hold for all sufficiently large convergent denominators:

* If $P_Q>w$, then $u(Q)\ll_w1$. Writing $Q'$ for the next denominator gives $Q'\gg_w Q^{1/p-1}$.
* The set $F_Q(w)=\{M_Q>w\}$ is open, periodic with period $1/Q$, and has length $O_w(l_Q)$ per period. The sum of the lengths **before** taking the union over individual blocks is also $O_w(l_Q)$ per period.
* The total number of component arcs needed for all $F_d(w)$ with convergent denominators $d<Q$ is $O_w(Q^{2p/(1-p)}\ln(2Q))$ after ignoring a fixed initial segment.

For the first assertion use Section 1 and $|\sigma-m/Q|>1/(Q(Q'+Q))$. The length bound follows there too, summing $O_w(l_Q T^{-1+2p})$ over the geometric progression of $T\gg_w1$. At the wrap points of the signed representative, both one-sided limiting values of $B_N$ are $O(R^{p-1/2}Q^{-1/2})=o(1)$, since a selected direction has $Q\le\sqrt R$. In particular the function clipped from below at $w$ is continuous for all late $Q$.

We justify the component count for the true superlevel sets. A section at $z$ is a bounded rectangle or empty. For a nonempty rectangle $[v_-,v_+]\times[w_-,w_+]$,
$$
 J(z,t)=\omega(u_b)\sqrt{2/K}
    \int_{v_-}^{v_+}\int_{w_-}^{w_+}
                 (y-\sigma x-t)_+^{-1/2}\,dy\,dx ,
$$
using the constants of *Dual sums* and setting the kernel to zero at nonpositive arguments. Integration in $y$ gives a uniform bound on $|J(z,t)-J(z,t')|$ by a constant times $\sqrt{|t-t'|}$ from the two square roots. Integrating again gives a signed sum of four positive-part powers $(b_j-t)_+^{3/2}$, with $b_j=w_\pm-\sigma v_\pm$ and common prefactor $4\omega(u_b)\sqrt{2/K}/(3\sigma)$.

Between successive breakpoints the equation for a strictly positive level reduces to
$$
 \sum_{j=1}^k e_j(b_j-t)^{3/2}=H,\qquad
 k\le4,\quad e_j\in\{-1,1\},\quad H>0
$$
with all displayed bases positive. Multiply the left side minus $H$ over all sign choices. The result is a polynomial in $t$ of degree at most $3\cdot2^k/2$ for $k\ge1$, since every radical power occurs with even multiplicity in the expanded polynomial in the formal radicals. It is nonzero. Indeed each factor as $t\to-\infty$ has terms of orders $|t|^{3/2}, |t|^{1/2}$ and then $-H+O(|t|^{-1/2})$. Whether the two leading coefficients cancel or not, the factor is eventually nonzero. This also handles repeated breakpoints. Thus there are boundedly many components per period, counting breakpoints separately.

For any earlier denominator $d<Q$ with $P_d>w$ we have $d\ll_w Q^{p/(1-p)}$. Its in-band blocks have $R\le C/|\sigma-m_d/d|\ll dQ$ by the convergent bound, where $m_d/d$ is its convergent. Hence only $O(\ln(2Q))$ late blocks can contribute per denominator. Summing $O(d)$ arcs per block over these $d$ proves the count.

# Intervals at a prescribed height

Fix $0<w<v$. For each sufficiently large $Q$ with $P_Q>v$, we seek a grid consisting of $Q$ closed intervals, spaced by $1/Q$, of a common length $c_{w,v}l_Q$ with a fixed positive constant. On each interval require $M_Q>w$, and require that the fraction lost to $F_Q(v)$ tends to zero. We will use only rational pairs $w,v$.

## Deterministic sequences on denominators bounded away from zero in $u$

Restrict for now to $u(Q)\ge\delta>0$. Every in-band block at this denominator has
$$
 T=R/Q^{1/p}\le C/u(Q)^{1/p}\le C\delta^{-1/p}.
$$
Consequently the clipped functions $\max(w/2,B_N)$ have a uniform square-root modulus of continuity in the variable $\xi/l_Q$. Indeed on each continuity interval of $t_N$ the estimate for $J$ gives
$$
 |B_N(\xi)-B_N(\xi')|\ll T^{p+1/2}
       \sqrt{|\xi-\xi'|/l_Q}.
$$
The clipped values agree across the wrap, and on arcs of length at most $l_Q$ there is at most one wrap for each block. Taking the maximum preserves this estimate with a constant depending on $\delta,w$. There is a point in each period with $M_Q\le w/2$ by the length bound and $Q l_Q=o(1)$. Since $P_Q>v$, the clipped maximum crosses $(w+v)/2$. Center an interval there of length $c_{w,v,\delta}l_Q$, choosing the constant sufficiently small. Throughout it $w<M_Q<v$, so none of the interval is lost. This works for every prescribed sequence, with no separation hypothesis on the translated grids.

## Independent first translations without a lower bound on $u$

Suppose the $\eta_N$ are independent uniform circle variables, with all other parameters fixed. We construct the grids above on one event of probability one for all rational $0<w<v$.

First select a single witness block $N(Q)$ without looking at the translations. Its supremum must exceed $v$ with $T$ bounded above by a constant depending only on the fixed data and $v$. For small $u(Q)$, choose $k$ large and round $kQ^{1/p}$ down to the prescribed progression, giving $k/b^{1/(3-2\tau)}<T\le k$. By *Exceptional fixed translations* there is a fixed positive lower bound on $J(z,0)$ near $z=0$. Choose $k$ so the resulting lower bound on $T^p J(z,0)$ exceeds $v$. Then choose $\delta$ small enough that $u(Q)<\delta$ forces $R|\sigma-m/Q|=T u(Q)^{1/p}$ inside the band and $z_N$ inside this neighborhood. The determinant estimate of *Exceptional fixed translations* forces the selected direction to be $m/Q$ since $Q=O(R^p)$. For $u(Q)\ge\delta$ take any block with supremum exceeding $v$, using the preceding upper bound on $T$.

Apply the same clipped crossing argument to this one block. The grid can be chosen measurably as a function of $\eta_{N(Q)}$ alone, by translating a fixed grid found at zero first shift. On its intervals $w<B_{N(Q)}<v$. Each competing block at $Q$ has an independent uniform grid offset modulo $1/Q$ conditional on this witness. Indeed $Q a\eta_N=m\eta_N$ is uniform modulo one since the convergent numerator is eventually a nonzero integer, and the exact action adds a deterministic constant.

For any one of the witness intervals, the conditional expected fraction covered by the competing superlevel sets at $v$ is at most the sum of their total circle lengths, which is $O_v(Q l_Q)$ by Section 2. All $Q$ fractions are identical by periodicity. The series $\sum_Q Q l_Q$ converges even over all positive integers. By summability of expectations the fractions tend to zero almost surely, with no independence across denominators needed for this step. Take the countable intersection over rational pairs. Neither the event just obtained nor its proof depends on the ultimate height $h$ or the gauge factor $L$.
