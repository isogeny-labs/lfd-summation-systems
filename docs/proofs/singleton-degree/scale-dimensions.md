Let $A$ be a finite alphabet of at least two distinct weights in $[128,M]$. For a one-sided sequence $w$ use the actual scales $p_n(w)$ of its unique infinite full tie, with $p_0=1$. For a finite word $u$ put
$$
 R(u)=\sup_{w\text{ beginning with }u} p_{|u|}(w).
$$
For distinct weight sequences define their distance to be $R(u)$ at their longest common prefix $u$. This is a distance on sequences, with no distance between limiting functions presumed.

# Uniform comparison to the bilateral clock

Let $X=A^{\mathbb Z}$ with left shift $\theta$, and $\rho(x)=\log(1/t_1(x))$ the roof of *Endpoint profiles and the shift suspension*. Write $S_n\rho(x)=\sum_{i=0}^{n-1}\rho(\theta^i x)$. Every single step, one-sided or bilateral, has negative log ratio between $a=15\log 2$ and $b=\log(3M^2)$.

**Lemma.** There exists $D<\infty$ such that for $u$ of length $n$, every one-sided continuation $w$ and every $x\in X$ displaying $u$ at positions $1,\ldots,n$ satisfy
$$
 |\log p_n(w)+S_n\rho(x)|\le D,\qquad
 |\log R(u)+S_n\rho(x)|\le D. \tag{1}
$$

**Proof.** First extend the entire $w$ to a bilateral sequence $y$. Compare the two normalized slope lists. Write $A^+$ for the one-sided fixed point and $A^*$ for the bilateral one restricted to indices $i\ge0$. Evaluate the one-sided update at $A^*$. It has the same ratios $t_j$ for $j\ge1$ as the bilateral update. Only the initial inherited function changes, from the bilateral $U_0$ to $v^2/2$. At row $i$ the difference in inherited functions equals
$$
 d_i^{-3}\big((d_i^2v)^2/2-U_0(d_i^2v)\big),
 \qquad d_i=\prod_{j=1}^i t_j.
$$
The two functions at row zero vanish with their first derivatives at zero and have uniformly bounded second derivatives on $|v|\le9/4$ by the convergent curvature series of *Endpoint profiles*. The displayed difference is thus $O(d_i)$ uniformly on the critical bracket. The two critical values differ by at most this supremum since each maximizes its function on the same bracket. By the adjacent tie equation the defect of $A^*$ in the one-sided update is bounded in row $i$ by $C_0 2^{-15i}$ with an absolute $C_0$.

In the norm $|z|_h=\sup_{i\ge0}2^{-|i-h|}|z_i|$ the one-sided update contracts by $1/32$, by the weighted row estimate (5) of *Uniform threshold for all contact counts* applied to each fixed nonterminal row. The defect in this norm is at most $C_0 2^{-h}$ for $h\ge0$. Therefore
$$
 |A_h^+-A_h^*|\le(32/31)C_0 2^{-h}.
$$
The log ratio for step $j$ depends smoothly on the two consecutive slopes at $j-1,j$ and the fixed weight at $j$, with bounded derivatives on their compact ranges. Thus the one-sided and bilateral log ratios differ by $O(2^{1-j})$, summable independently of $n$.

Now replace $y$ by $x$. The bilateral locality estimate of *Endpoint profiles* bounds the change in log ratio at $1\le j\le n$ by a constant times $2^{-\min(j,n+1-j)}$. These errors also sum to a uniform bound. This gives the first inequality, and taking the supremum gives the second. $\square$

Using one bilateral extension of $uv$ and its shift by $|u|$ in (1) gives
$$
 e^{-3D}R(u)R(v)\le R(uv)\le e^{3D}R(u)R(v).
$$
For any symbol $c$ we have
$$
 e^{-b-2D}R(u)\le R(uc)\le e^{-a}R(u).
$$
The lower bound uses (1) along an extension of $uc$ and the upper bound uses the one-sided contraction directly before taking the supremum. Hence the distance is an ultrametric inducing the product topology. Each cylinder has diameter exactly $R(u)$ since two distinct next symbols are available.
