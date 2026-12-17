# Comparing the two trace class tail probabilities

We use the limiting laws $Y_b$ of *Distribution*, for $b=2,4$, with
$a=0.21688$, $I(r)=1-r+r\ln r$ and the same function $G$.
Write $p_b(z)=\Pr(Y_b>z)$.

## A coupling by parity

Take $U$ with density $1/(u\ln 2)$ on $[1,2]$, and independent uniform phases $V_i$ on the circle, independent of $U$. Use the clipped coordinates $P_i$ of *Distribution* for $b=2$, extending to all integer indices by the constant $a$ outside the finite range. Put
$$
 Z_e=\max_{i\equiv e\bmod 2}P_i(U,V_i),\qquad e=0,1.
$$
For an independent fair bit $J$, we can realize the two laws as
$$
 Y_2=\max(Z_0,Z_1),\qquad Y_4=Z_J .
$$
Indeed $2^J U$ has density $1/(u\ln4)$ on $[1,4]$. The rate for level $j$ there is $2^J U4^{-j}=U2^{-(2j-J)}$, with phase $V_{2j-J}$. Conditional on the new scale these phases are independent and uniform. This gives the required law even though the two group maxima share the original scale.

Consequently, for every real $z$,
$$
 p_4(z)\le p_2(z)\le 2p_4(z),\qquad
 2p_4(z)-p_2(z)=\Pr(Z_0>z,\ Z_1>z). \tag{1}
$$

In fact $p_4(z)<p_2(z)$ throughout $L_4<z<C_*$. Otherwise the two indicators of group exceedance would agree almost surely since the difference of the probabilities is half their disagreement probability. Given $U=u$ the indicators are independent. Thus for almost every $u$ their success probabilities would be equal and in $\{0,1\}$. Both probabilities are continuous in $u$. Indeed $z>L_4>a$ so each group has zero conditional mass at $z$ by the same analytic preimage argument as in *Distribution*, applied just to that group's grid points. Now use continuity of the clipped coordinates and dominated convergence. The scale has full support on a connected interval, forcing the probabilities to be constant, contrary to $0<p_4(z)<1$ by full support. Below or at $L_4$ both tails equal one, and at or above $C_*$ both vanish.

## The exact interval of doubling

Define $g(r)=\sup_{x>0} G(r/2,x)$. Then the largest interval ending at $C_*$ on which $p_2=2p_4$ is $[z^\dagger,C_*]$, where
$$
 z^\dagger=\max_{\substack{1<r<s<2\\ I(s)=2I(r)}}\min\{g(r),g(s)\}.
 \tag{2}
$$

**Proof.** The two consecutive minimizing levels for $b=2$ in *Minima* give a pair with both values at least $L_2>a$. For values above $a$, (1) of *Distribution* confines both roots to $(1.07,1.20)$ and *Large Pool* confines both grid points to $[2^{-15},4]$. Thus one may maximize on the corresponding closed boxes subject to the rate constraint. Continuity gives attainment. The maximum is strictly below $C_*$ since equality would require two distinct roots attaining the unique maximizer of *Maximizer*.

For $z\ge a$, simultaneous exceedance requires two indices of opposite parity in this strip. Their rates have ratio less than eight by *Distribution*. Their index difference is odd in absolute value, hence exactly one. Their roots therefore satisfy the constraint in (2), ruling out simultaneous strict exceedance for $z\ge z^\dagger$.

Conversely take a maximizing pair and choose $i$ so that $u=2^i I(r)\in[1,2)$. Its two levels are $i,i-1$. Each maximizing point $x$ can be placed on its own grid by taking the corresponding phase to be $\ln x/\ln r$ or $\ln x/\ln s$ modulo one. For every $z<z^\dagger$, both levels still exceed $z$ throughout a relative open neighborhood of these choices, including a one-sided scale neighborhood if $u=1$. This has positive probability by the product law. Equation (1) proves the assertion. $\square$

# The unique optimizing crossing

**Theorem.** The pair in (2) is unique and
$$
 0.2173885220300798< z^\dagger <0.2173885220300800.
$$
Write $r_i(u)$ for the root with rate $u2^{-i}$ and $m_i(u)=g(r_i(u))$ near the crossing. At its scale $u^\dagger$ the levels are $8,7$, with strictly partial groups $6,7$, respectively. Each has a unique maximizing grid point $x_i$ when the phase is free. We have
$$
 m_8(u^\dagger)=m_7(u^\dagger)=z^\dagger,\qquad
 \alpha=m_8'(u^\dagger)>0,\qquad \gamma=-m_7'(u^\dagger)>0 .
$$

## Reduction to four smooth functions

The following bounds are certified by the directed checks below. Put $T=0.217388$. For $0\le q\le1$ and $x>0$,
$$
 G(q,x)\ge T\quad\Longrightarrow\quad
 (q,x)\in\operatorname{int}\mathcal R,\qquad
 \mathcal R=[0.553,0.579]\times[0.29,0.33].
 \tag{3}
$$
Since $I(1.158)<4I(1.106)$, at most two levels can reach $T$, and these must be adjacent. On $\mathcal R$ the residual budget is positive after four groups and negative after subtracting the capacities of eight groups. Hence on this rectangle
$$
 G=\max_{5\le h\le8} F_h,\qquad
 \nabla^2 F_h\preceq-\mathrm{Id},
 \tag{4}
$$
where $F_h$ is the price function of *Maximizer*, (2). Indeed all prices are lower bounds and one is exact by the greedy rule, including at a tie. The Hessian bound holds separately for every price. We do not assume concavity of their maximum.

## Local existence and global exclusion

Take $U_c=1.475468949487043883537621669$ and $\eta=10^{-17}$. For $|u-U_c|\le\eta$ write $q_i=r_i(u)/2$ and $h_8=6$, $h_7=7$. The checker brackets a zero $x_i(u)$ of $F_{h_i,x}(q_i,\cdot)$ inside the rectangle. By (4) the zero is unique there. At that point the group is strictly partial and the price exceeds $T$. The implicit function theorem gives analytic dependence on $u$. Define
$$
 f_i(u)=F_{h_i}(q_i,x_i(u)),\qquad
 f_i'(u)=\frac{F_{h_i,q}(q_i,x_i(u))}{2^{i+1}\ln r_i(u)} .
$$
The checks give $0.00042293<f_8'<0.00042294$ and $0.00051110<-f_7'<0.00051111$. At $U_c$ the values differ by less than $10^{-21}$. Since $(f_8'-f_7')\eta>10^{-21}$, there is exactly one crossing in this interval.

To see why this local calculation decides the global problem, fix any $u$ in the interval. For each $i$ and each other price $j$ the checker supplies a point $w$ in the vertical range of $\mathcal R$ with
$$
 F_j(q_i,w)+\tfrac12 F_{j,x}(q_i,w)^2<0.21738,\qquad
 \sigma_i F_{j,q}(q_i,w)>0,\qquad
 \sigma_8=1,\quad\sigma_7=-1.
$$
Thus for every $(q,x)\in\mathcal R$ with $\sigma_i(q-q_i)\le0$ that price is below $0.21738$. Indeed the linear term in $q-q_i$ is nonpositive and maximizing the remaining upper quadratic in $x-w$ gives the displayed bound by (4). For $h_i$ use the same tangent inequality at $x_i(u)$, with zero vertical derivative and the same strict sign of the horizontal derivative. Its upper bound is $f_i(u)$ with equality only at $(q_i,x_i(u))$. By (3) this proves $m_i=f_i$ and excludes every other maximizer on the indicated side.

Now take $u=u^\dagger$ at the crossing. Any admissible pair with smaller first root than $r_8(u^\dagger)$ loses strictly at the first root. A larger first root forces a larger second root than $r_7(u^\dagger)$ by strict increase of $I$, and loses strictly there. Equality requires precisely the crossing pair and both unique grid points. The scale belongs to $(1,2)$, so its level representation is unique even allowing block endpoints. The checked value bounds give the stated enclosure. $\square$

# Onset of simultaneous exceedance

**Theorem.** For $\epsilon\downarrow0$,
$$
 2p_4(z^\dagger-\epsilon)-p_2(z^\dagger-\epsilon)
 =D\epsilon^2+O(\epsilon^3),\qquad
 D=\frac{\pi(\alpha+\gamma)^2}
 {u^\dagger\ln 2\,(\alpha\gamma)^{3/2}\sqrt{K_8K_7}} ,
 \tag{5}
$$
where, at $u^\dagger$,
$$
 K_i=-F_{h_i,xx}(q_i,x_i)(x_i\ln r_i)^2>0 .
$$
In particular $10123664.81162<D<10123664.81164$. The difference vanishes on the other side of the crossing.

**Proof.** For small $\epsilon$ both exceedances in (1) must be above $T$. As $\epsilon$ decreases to zero they localize to the two levels, scale and points just proved unique. Otherwise compactness of the finite level and phase model gives a limiting pair attaining at least $z^\dagger$ away from those data, contradicting uniqueness. A point $x_i$ selects one phase modulo one. Locally no different grid point of that level can contribute, since the grid indices under consideration are finite and no other point on that grid attains the maximum. Thus the only two phase restrictions are on independent coordinates, and there is no multiplicity factor from an ordering of the two levels or from wrapping a phase around the circle.

Use a signed local phase displacement $v$ from the moving peak, so the grid point is $x_i(u)r_i(u)^v$. The loss from the peak has the analytic form
$$
 m_i(u)-G(q_i,x_i(u)r_i(u)^v)=v^2 A_i(u,v),
 \qquad A_i(u^\dagger,0)=K_i/2.
$$
This follows by strict partiality, stationarity and analytic Taylor expansion. The local coordinate $w=v\sqrt{A_i(u,v)}$ has analytic inverse. For $t_i=m_i(u)-z>0$ the conditional probability of exceedance is the difference of that inverse at $\sqrt{t_i}$ and $-\sqrt{t_i}$. Hence it is
$$
 \sqrt{t_i}\,B_i(u,t_i),\qquad B_i(u^\dagger,0)=2\sqrt{2/K_i},
$$
with $B_i$ analytic, since only odd powers remain. For $t_i\le0$ the probability is zero.

Set $z=z^\dagger-\epsilon$. The scale interval of simultaneous exceedance is $(l,h)$ where $m_8(l)=m_7(h)=z$. The local inverse functions give
$$
 l=u^\dagger-\epsilon/\alpha+O(\epsilon^2),\qquad
 h=u^\dagger+\epsilon/\gamma+O(\epsilon^2).
$$
On this interval $t_8=(u-l)(\alpha+O(\epsilon))$ and $t_7=(h-u)(\gamma+O(\epsilon))$ uniformly, by the mean value theorem. Conditional independence and the scale density give the difference in (5) as
$$
 \left(\frac{8\sqrt{\alpha\gamma}}{u^\dagger\ln 2\sqrt{K_8K_7}}
       +O(\epsilon)\right)
 \int_l^h\sqrt{(u-l)(h-u)}\,du .
$$
The integral equals $\pi(h-l)^2/8$, proving (5). In fact the one-sided expression is analytic in $\epsilon$ up to zero. After the substitution $u=l+(h-l)y$, the divided differences $t_8/(u-l)$ and $t_7/(h-u)$ extend analytically and stay positive on the closed parameter interval. Factoring out $(h-l)^2\sqrt{y(1-y)}$ leaves a jointly analytic integrand on a neighborhood of $\{0\}\times[0,1]$, permitting termwise integration by compactness. $\square$

# Checking the bounds

Run with Python 3.10 or newer, assertions enabled, in the directory containing the earlier scripts.

    python3 verify_comparison.py | diff - comparison-checks.txt

For (3) the checker covers $[0,1]\times[2^{-15},4]$ with the directed upper bound of *Large Pool*. Starting on the 17 dyadic strips, discard a box wholly inside the open rectangle or with upper bound strictly below $T$. Otherwise halve both axes. This visits 410,461 boxes including parents. The omitted tails are below $0.2$ by *Large Pool*. The rate comparison uses the logarithm bounds of *Switches*.

The two residual tests use the full rectangle. For the Hessian use 260 boxes of side $0.002$ for each price, bounding each diagonal entry plus the absolute off-diagonal entry by a number below $-1$. These 1,040 checks use the outward rounding of *Maximizer*. Its tail majorant with $0.29$ in place of $0.30$ is
$$
 4(j+1)^2 2^{3j}2^{-0.29\cdot2^j}\qquad (j\ge10).
$$
The first term is below $2^{-258}$, and the ratio is below $1/2$. The same $10^{-45}$ error allowance suffices.

The rational centers used to enclose the two roots and points are

| Level | Root center | Point center |
|---:|---:|---:|
| 8 | 1.109268807034128970463615506 | 0.310178383317144644852418279 |
| 7 | 1.155631720571919704298259596 | 0.307261376847588139815969607 |

For scale radius $\delta=10^{-17}$, then $10^{-23}$, test the rate at root radius $\delta/10$ and the signs of $F_{h_i,x}$ at point radius $\delta$ over that root box. Check the two residual signs and the price on each resulting box. The smaller boxes bound the difference at $U_c$. The larger give the value bounds, slopes and
$$
 0.00194766<K_8<0.00194767,\qquad
 0.00356216<K_7<0.00356217.
$$
For the competing tangent tests, in increasing price index omitting the winner, use $w=0.316418,0.306673,0.304725$ at level eight and $0.315678,0.310271,0.305607$ at level seven. For (5) the checker uses the unrounded intervals, the Machin formula bounds of *Switches* and the directed integer square roots of *Distribution*. The coefficient enclosure does not bound the error at any fixed positive $\epsilon$.

As a separate numerical check, run `python3 diagnostic_overlap.py` with NumPy 2 or later. A truncated greedy allocation and numerical integration over $|u-U_c|\le 3000\epsilon$ give approximate ratios of overlap to $\epsilon^2$ of 10,121,307, 10,123,438 and 10,123,651 at $\epsilon=10^{-7},10^{-8},10^{-9}$. These floating-point values illustrate convergence only. The certificate uses none of them.

# Scope

Our coupling concerns the two limiting distributions for the original recursion. In each trace class take the field limit first at each fixed multiplier $\beta$, then sample $t=\ln(\beta A/p)=\lambda_0 b^N U_b$ with density $1/(u\ln b)$ for $U_b$ on $[1,b]$ and send $N$ to infinity as in *Distribution*. Only then take the small tail limit. The coupling need not describe a joint limit for two deterministic scales. No uniform approximation for shrinking tail windows, simultaneous growth of the field and multiplier, or analogous comparison on adjustable towers follows. On adjustable towers both normalized limiting laws are point masses at $C_*$.

The inner sampling statement remains that of *Critical* and *Distribution*. With zero offsets on the fixed curve, each prescribed profile has vanishing mean absolute scaled error for independently selected accepted spaces. A proportion tending to one of ordered tuples have distinct members and vanishing error. The outer randomness here describes no distribution of exceptional choices. There are at least $2^{n^2/4-O(n^{1.96})}$ accepted choices, each extending the previous space, retaining the common seed and the prescribed unrestricted solution orbit, and eligible as the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$, and the sampling construction takes $d=0=o(a_{\rm in})$.

For arbitrary offsets and nonzero $b_*,c$, the earlier *Conditioned* degree result applies in every sibling. Intersect the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/c^2)$. An empty intersection yields the unit by degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are exactly the pullbacks of affine forms vanishing on the compatible labels, and the iterative Boolean degree for a reduced basis is $\Omega((n/\log n)^{1/3})$ in every binary basis and monomial order. The proof and its dependencies await independent mathematical review.
