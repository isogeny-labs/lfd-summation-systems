We study the endpoint of the infinite independent model in *Countably many tied maxima and endpoint regularity*. Standing throughout is a bound $128\le W_i\le M<\infty$. Translations of the weight sequence far from its first contact naturally produce sequences with indices in both directions.

# The tuning with a two-sided history

Let $\mathcal W=[128,M]^{\mathbb Z}$ with the product topology and $(\theta W)_i=W_{i+1}$. Use $s_i=W_i^{-2}$ and the same local formulas as in *Uniform threshold for all contact counts*. For a sequence $A$ in the closed ball $\sup_i|A_i+1/2|\le1/512$ put
$$
 q_i=\frac{-A_{i-1}}{3/2-4s_i A_i/3},\quad
 t_i=\frac{4s_i q_i}3,\quad
 d_{i,j}=\prod_{j<l\le i}t_l\quad(j\le i).
$$
Then $1/4<q_i<3/8$ and $1/(3M^2)\le t_i\le2^{-15}$. Define
$$
 \begin{aligned}
 T_s(v)&=\frac{27}{64s^2}\left[(1-16sv/9)_+^{3/2}-1+8sv/3\right],\\
 U_i(v)&=\sum_{j\le i}d_{i,j}^{-3}T_{s_j}(d_{i,j}^2 v),\qquad
 J_i(v)=A_i v-U_i(v)+(v_+)^{3/2}.
 \end{aligned}\tag{1}
$$
An empty product is one. On every compact $v$ interval the series converges in $C^1$ uniformly in both sequences. Indeed $T_s(0)=T_s'(0)=0$ and $T_s''(v)=(1-16sv/9)^{-1/2}$ near zero, bounded by two on $|v|\le9/4$. For sufficiently old terms the function and first derivative are bounded by a constant for the compact interval times $d_{i,j}\le2^{-15(i-j)}$. The old terms also converge in $C^2$ by the same estimate. In particular the whole series converges in $C^2$ on $|v|\le9/4$. The recursion is
$$
 U_i(v)=T_{s_i}(v)+t_i^{-3}U_{i-1}(t_i^2 v).
$$

**Lemma.** For every $W\in\mathcal W$ there is exactly one sequence $A$ in the indicated ball satisfying
$$
 V_i+s_{i+1}q_{i+1}^3-t_{i+1}^3 V_{i+1}=0
 \quad(i\in\mathbb Z),\qquad V_i=J_i(v_i),
 \tag{2}
$$
where $v_i$ is the unique stationary point in $[63/64,65/64]$. The solution commutes with the shift, and $A_i,q_i,t_i,v_i$ are continuous functions of the weights in the product topology. If a one-sided weight sequence translated to centers $n_j\to\infty$ tends coordinatewise to $W$, its translated tuning data converge coordinatewise to this solution, including convergence of the inherited functions $U$ in $C^1$ on compact intervals.

**Proof.** Start the recursion at a finite past index $m<i$ with $U_m(v)=v^2/2$. In (1) this keeps the terms $m<j\le i$ and adds $d_{i,m}v^2/2$. Hence it converges uniformly with the stated derivatives as $m\to-\infty$. The critical point estimates from *Uniform threshold* give opposite derivative signs with a uniform margin at the bracket endpoints and curvature at most $-1/5$ throughout. They pass to the limit, yielding the unique $v_i$. This also proves joint coordinatewise continuity of $v_i,V_i$ in $A,W$ by uniform approximation with finite histories.

Subtract the left side of (2) from $A_i$ in every row. For any fixed row the finite histories obey the contraction bound $1/32$ and the displacement bound $11/16384$ at the constant center. Indeed one can take the terminal row of the finite problem beyond $i+1$. Passing to the limit separately in each row and then taking the supremum proves the same estimates on the two-sided ball. This gives strict inclusion and contraction in the complete supremum norm, hence a unique fixed point. Shift equivariance follows from uniqueness.

For product continuity, take convergent weight data and extract a subsequence of the solutions converging on every coordinate by compactness of the product of the closed coordinate intervals. By the joint continuity just proved the limit solves (2) for the limiting weights. Uniqueness removes the extraction. For shifts of the one-sided model, every fixed window is eventually present. The inherited quadratic at its actual starting index recedes to the remote past. Its contribution and the missing tail tend uniformly to zero on compacts through one derivative, and through two derivatives on the critical bracket. The identical subsequence argument applies to the translated slopes, proving all the assertions. $\square$

**Locality.** For fixed $h$ write $|x|_h=\sup_i 2^{-|i-h|}|x_i|$. Integration of (5) in *Uniform threshold* along a line segment of inputs bounds the difference in row $i$ of the update map by
$$
 2^{|i-h|}\bigl(|A-\widetilde A|_h/32+11|s-\widetilde s|_h\bigr).
$$
Indeed $2^{|j-h|}\le 2^{|i-h|}2^{|j-i|}$. Take finite histories first and pass to the limit in each row. At the two fixed points, taking the weighted supremum and absorbing the first term gives
$$
 |A-\widetilde A|_h\le(352/31)|s-\widetilde s|_h.
$$
Thus changing only weights at distances at least $m$ from $h$ changes $A_h$ by at most $12\cdot2^{-m}\|s-\widetilde s\|_\infty$. The rational formulas give the same exponential decay up to constants for $q_h,t_h$ and $\log(1/t_h)$, since all denominators and $t_h$ are bounded away from zero.

# Profiles and dilation

For the two-sided solution set $P_0=1$, $P_j=t_jP_{j-1}$ in both directions. Define
$$
 B_j=\tfrac9{16}W_j^2P_j^2=P_{j-1}^2s_jq_j^2,\qquad
 C_B(v)=g(B-v)-g(B)+\tfrac32\sqrt B\,v,\qquad g(v)=(v_+)^{3/2}.
$$
In particular $B_{j+1}<P_j^2/2<2P_j^2<B_j$. The contacts decrease from infinity to zero. The profile at the reference scale is
$$
 \Phi(W)(v)=g(v)-\sum_{j\in\mathbb Z} W_j C_{B_j}(v),
 \qquad v\ge0. \tag{3}
$$
Use $C^1$ convergence on every compact interval including the right derivative at zero. The past $j\le0$ in this sum is exactly $U_0$, by substituting $d_{0,j}=1/P_j$ in (1). For the future,
$$
 0\le W_j C_{B_j}'(v)\le\tfrac32 W_j\sqrt{B_j}
 =\tfrac32 P_{j-1}q_j .
$$
The geometric bound and vanishing values at zero prove convergence and continuity in $W$ in this topology. Both the value and derivative at zero vanish. Since $P_j A_j-P_{j-1} A_{j-1}=\tfrac32 P_{j-1}q_j$, summing over the future gives
$$
 \Phi(W)(v)=J_0(v)-\sum_{j>0}W_j[g(B_j-v)-g(B_j)].\tag{4}
$$

Let $D_u f(v)=e^{3u}f(e^{-2u}v)$ for real $u$. This continuous group action sends $C_B$ to $C_{e^{2u}B}$ and fixes $g$. Shifting the sequence divides every scale by $P_1$ and reindexes the contacts. Thus with the positive continuous roof $\rho(W)=\log(1/t_1(W))$,
$$
 D_{\rho(W)}\Phi(W)=\Phi(\theta W),\qquad
 D_{\log(1/P_i)}\Phi(W)=\Phi(\theta^i W)\quad(i\in\mathbb Z). \tag{5}
$$

**All maxima.** On $(B_1,B_0)$ the function is $J_0$ plus a constant by (4). Its second derivative decreases strictly there, since $g''$ decreases strictly and each past curvature increases. The series of curvatures converges locally uniformly by (1). Thus $v_0$ is a nondegenerate maximum and the derivative is strictly decreasing and negative to its right. Repeating by (5) gives one such maximum at $P_i^2 v_i$ in every gap. Its value is
$$
 P_i^3 V_i+\sum_{j>i}W_j B_j^{3/2}.
$$
Consecutive values agree by (2), since $W_{i+1} B_{i+1}^{3/2}=P_i^3s_{i+1}q_{i+1}^3$. Their limit at zero is zero. Each contact lies strictly below that height by the decreasing branch on its left. There can be no other interior maximum in a gap, because the derivative is strictly concave there and already crosses downwards at the indicated point. Maximizing on each closed gap proves that the full global maximizing set is zero and precisely those points. Under $D_u$ the positive positions are multiplied by $e^{2u}$.

# Classification at the endpoint

Fix one-sided weights $w=(w_j)_{j\ge1}$ in $[128,M]$ and the unique full tie
$$
 F(y)=a y-y^2/2+g(y)-\sum_{j\ge1}w_j g(b_j-y),\qquad y\ge0.
$$
Write $p_i$ for its one-sided scales ($p_0=1$), so $b_j=9w_j^2p_j^2/16$. Extend $w$ arbitrarily to $\bar w\in\mathcal W$. Let $\Omega$ be the set of limits of $\theta^{n_k}\bar w$ as $n_k\to\infty$. It is independent of the extension, compact and nonempty by the nested closures of forward tails. Shifting the indices of a realizing sequence by either one or minus one proves $\theta\Omega=\Omega$.

**Theorem.** The set of all subsequential limits of
$$
 H_r(v)=\frac{F(r^2v)-F(0)}{r^3},\qquad r\downarrow0,
$$
in $C^1$ on compact subsets of $[0,\infty)$ is homeomorphic to the suspension
$$
 \{(W,u): W\in\Omega,\ 0\le u\le\rho(W)\}
 \big/\big((W,\rho(W))\sim(\theta W,0)\big).
$$
The homeomorphism is $[W,u]\mapsto D_u\Phi(W)$. Increasing the suspension time by $s$ corresponds to applying $D_s$.

**Proof of the limit assertions.** Whenever $\theta^{n_k}\bar w\to W$ with $n_k\to\infty$, we have
$$
 H_{p_{n_k}}\longrightarrow\Phi(W),\qquad
 \log(p_{n_k}/p_{n_k+1})\longrightarrow\rho(W).
$$
Indeed, at scale $p_n$ the exact expression for $H_{p_n}$ is (4) with $J_0$ replaced by the one-sided $J_n$, and the future contacts given by $w_{n+j}, b_{n+j}/p_n^2$ for $j>0$. This follows by subtracting the constant and absorbing the linear terms of the first $n$ contacts in the slope, leaving the quadratic and centered terms in $U_n$. The lemma handles $J_n$, the scale ratio and each fixed future term. The future derivative tail after $L$ terms is bounded by $\tfrac9{16}\sum_{j>L}2^{-15(j-1)}$, and the tail vanishes at zero. This gives convergence through one derivative on every compact interval.

For any sequence tending to zero, pick $p_{n+1}<r\le p_n$ and put $u=\log(p_n/r)$. Then $n\to\infty$ and $0\le u<\log(p_n/p_{n+1})\le\log(3M^2)$. Extract convergent translates and phases by compactness. Their limits satisfy $W\in\Omega$ and $0\le u_*\le\rho(W)$. Since $H_r=D_u H_{p_n}$, the extracted limit is $D_{u_*}\Phi(W)$. Conversely, for any such pair choose increasing centers realizing $W$ and use $r_k=p_{n_k}e^{-u_*}$. This works also at the upper endpoint by continuity. Equation (5) respects the gluing and gives the stated action for every real time, since the roof is bounded below by $15\log 2$.

**Recovery of the full sequence.** For any profile $f=D_u\Phi(W)$ and every $x>0$ the limit
$$
 L_f(x)=\lim_{h\downarrow0}\frac{f'(x-h)-f'(x)}{\sqrt h}
$$
is zero except at $x=e^{2u}B_j$, where it equals $3W_j/2$. In a small neighborhood of a positive point, the sufficiently remote future contributes only affine terms and the sufficiently remote past is $C^2$ by (1). The remaining contacts are isolated. At a contact the one singular summand has derivative increment $3W_j\sqrt h/2$, with all smooth terms contributing $O(h)$. This recovers the contacts and their weights without labels.

Use the unique representative with $0\le u<\rho(W)$. For every recovered pair $(x,W_j)$ compute
$$
 \frac{4\sqrt{x}}{3W_j}=e^u P_j .
$$
These numbers decrease strictly from infinity to zero. The smallest one at least one is $e^u P_0=e^u$, because $e^u P_1<1$. It recovers both the phase and index zero, and ordering the other contacts recovers the entire indexed sequence. Even adjacent equal weights cause no ambiguity. Thus the continuous map from the compact quotient is injective, and its target is Hausdorff. This proves the homeomorphism. $\square$

# Scale symmetries and examples

A nonzero return under dilation exists exactly when the sequence $W$ is periodic. Indeed, commute the dilation with $D_{-u}$ and start at phase zero. A positive return must traverse an integer number $m>0$ of complete roofs with $\theta^mW=W$, by recovery. Conversely each such return works by (5). If $l$ is the least period, all return times form
$$
 \left(\sum_{i=0}^{l-1}\rho(\theta^i W)\right)\mathbb Z .
$$
For constant weights the bilateral solution is constant by uniqueness, with common ratio $t$. The limit space is a circle of circumference $\log(1/t)$ in time coordinates. Each profile satisfies $f(t^2v)=t^3 f(v)$, with no smaller positive return time. The positive maxima are $e^{2u}t^{2j}v_0$ for $j\in\mathbb Z$.

For a nonperiodic example take $M=129$, irrational $0<\alpha<1$ and
$$
 w_j=128+\lfloor(j+1)\alpha\rfloor-\lfloor j\alpha\rfloor .
$$
In every block of length $m$ the count of 129 differs from $m\alpha$ by at most one. The same holds in every bilateral limit since the alphabet is discrete. Hence each has irrational frequency of 129, impossible for a periodic sequence. No limiting profile has a nonzero dilation return.
