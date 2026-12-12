# Measuring the mesh from the upper threshold

Use *Minimum width over all phases*. Let $b=2,4$, $\ell\in[(\ln b)/3,27(\ln b)/80]$, $0\le p\le1/54$, and use $F_p$ and the scalar phase root $D_p(\ell,t)$ defined there. Write $F_p^{-1}$ for the inverse on positive arguments. Introduce an offset $0\le y\le\ell$ and put
$$
 \begin{aligned}
 S_p(\ell,y)&=\sum_{j\ge0}\exp(-j\ell)F_p(y+j\ell),\\
 B_{p,i}(\ell,y)&=F_p^{-1}(\exp(i\ell) S_p(\ell,y))-i\ell-y,\\
 B_p(\ell,y)&=\min_{i\in\mathbb Z}B_{p,i}(\ell,y).
 \end{aligned}
 \tag{1}
$$
Here and below $i$ is an integer index. The offset measures the logarithmic distance from the upper threshold to the first mesh value at or above that threshold.

**Lemma.** The map $y\mapsto (B_p(\ell,y)+y)/\ell$ modulo one identifies the offset circle with the phase circle by an increasing homeomorphism. At the corresponding phase $t$ we have $D_p(\ell,t)=B_p(\ell,y)$. Only a uniformly finite list of indices is needed for the minimum in (1).

**Proof.** Use $M_p(\ell,x)=\max_i\exp(-i\ell)F_p(x+i\ell)$ as in *Minimum width*. This is continuous and strictly increasing in $x$ and is unbounded above. At $x=y$ its value is strictly below $S_p(\ell,y)$ since all negative indices give zero and there are infinitely many positive summands. The unique solution $x>y$ to $M_p(\ell,x)=S_p(\ell,y)$ is the first crossing among the individual terms, hence $x-y=B_p(\ell,y)$. Existence of an attaining term and the uniform finite list follow from the uniform tails for bounded $x$ and the positive lower bound of $S_p$ by its $j=1$ term. Indeed $x$ stays uniformly bounded by continuity of the unique crossing on the compact parameter domain. This continuity follows from strict crossing and joint continuity of both sides.

The function $S_p$ increases strictly in $y$, so $x$ does too. By reindexing, $S_p(\ell,\ell)=\exp(\ell)S_p(\ell,0)$ and $M_p(\ell,x+\ell)=\exp(\ell)M_p(\ell,x)$. Thus $x$ increases by exactly $\ell$ in a period. On the mesh $x+\ell\mathbb Z$ at threshold $x-y$, the upper sum of the scalar equation equals $\exp(-x)S_p(\ell,y)$ and the lower maximum equals $\exp(-x)M_p(\ell,x)$. This proves the assertion. $\square$

## Strict concavity in the limiting problem

At $p=0$ each branch is
$$
 B_{0,i}(\ell,y)=\exp(2i\ell)S_0(\ell,y)^2-i\ell-y .
 \tag{2}
$$
For fixed spacing the square of the sum is strictly concave in $y$ by the diagonal and off-diagonal expansion in *Minimum width*. Hence every branch is strictly concave. So is the minimum, since at an interior convex combination of two distinct arguments one can use an attaining branch there to obtain the strict inequality with the two endpoint minima. The two period endpoints agree. Consequently for each fixed spacing there is a unique maximizing offset in the interior, hence a unique maximizing phase in this limiting problem. At a given offset the expression in (2) is strictly convex in the index extended to real values. Comparing the adjacent indices therefore suffices to identify a minimizing index.
