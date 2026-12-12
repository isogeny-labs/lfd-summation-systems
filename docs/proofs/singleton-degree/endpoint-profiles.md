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
