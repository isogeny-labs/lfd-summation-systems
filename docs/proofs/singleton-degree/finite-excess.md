# Quantifying the cost of excluding high values

Use *Hausdorff measures of exceptional translations* with irrational $\sigma$, $b=2,4$, $\Lambda=\lambda_0 b^N$, $0<\tau\le1/54$, $R=\Lambda^{1/(3-2\tau)}$, $0\le\beta<\tau$ and $p=\tau-\beta$. Fix the geometry, progression and exponents. Enumerate countably many pairs $(s_i,\eta_{i,N})$ of positive thresholds and prescribed first shift sequences. The second translation $\xi$ is common to all blocks and requirements. Put
$$
 Y_{i,N}(\xi)=R^{-\beta}\left(R^3\Pr_U(X_{\eta_{i,N},\xi}(U)
                 \le L_b+s_i/R)-c_b s_i^3\right).
$$
Here $X$ is the translated phase model and $U$ has logarithmic density on $[1,b]$. For a convergent $m/d$ of $\sigma$ write $u(d)=d|\sigma-m/d|^p$, dropping any repeated initial denominator. Set $l_d=d^{-1/p}$.

**Lemma.** For any $\varepsilon>0$ one can choose finite $H_i\ge1$ and open forbidden sets $F_d$ indexed by convergent denominators with $u(d)\le1$, with these properties:

* For each $i$, every sufficiently late event $Y_{i,N}>H_i$ is covered by $F_d$ at the selected primitive denominator of that block.
* The set $F_d$ is periodic with period $1/d$. Its measure per period is at most $\varepsilon l_d$. In particular every interval of length $l_d$ loses at most $2\varepsilon l_d$.
* For each larger convergent denominator $Q$ the total number of arcs used in $F_d$ for $d<Q$ is $O(Q^{3p/(1-p)}\ln(2Q))$.

**Proof.** By the sharp expansion in *Dual sums* and (1) of *Exceptional fixed translations*, there are constants $K_i\ge1$ such that on late blocks an event $Y_{i,N}>H$ with $H\ge1$ requires a reduced direction $m/d$ satisfying
$$
 R|\sigma-m/d|\le K_i,\qquad
 \frac{K_i R^p}d(1+|\zeta|)^{-1/2}>H .
$$
The absolute error is absorbed by doubling the coefficient. The signed parameter $\zeta$ has $|\zeta|/R$ equal to the distance to the nearest point of a translated grid of spacing $1/d$. Hence $u(d)\le K_i^{1+p}/H$. Choose $H=H_i$ so large that $u(d)\le1$ is necessary, which forces a convergent for large $d$ by Legendre's theorem. The event is covered by open arcs centered at this grid of radii
$$
 (K_i/H_i)^2 R^{-1+2p}d^{-2}
 = (K_i/H_i)^2 l_d T^{-1+2p},
 \qquad T=R/d^{1/p}\ge (H_i/K_i)^{1/p}.
$$
For a fixed $d,i$, include these covers only for eligible blocks satisfying the two necessary scale bounds $R|\sigma-m/d|\le K_i$ and $T\ge(H_i/K_i)^{1/p}$ with the selected direction $m/d$. Sum the lengths per period over blocks. Geometric summation bounds the result by
$$
 C_{b,\tau,p}\,l_d (K_i/H_i)^{1/p}.
$$
Choose $H_i$ large enough that this is at most $2^{-i}\varepsilon l_d$ for $i\ge1$, with $H_i\ge K_i$. Include requirement $i$ only at $d\ge\max(i,K_i)$ and beyond its initial block cutoff. This affects only finitely many relevant blocks for each $i$, since irrationality forces the in-band denominators to infinity. The unions give the first two properties.

For $d<Q$ let $d'$ be the next convergent denominator after $d$, so $d'\le Q$. Since $|\sigma-m/d|>1/(d(d'+d))$, eligibility gives $d^{1/p-1}\le 2Q$. All included blocks have $1\le R\le K_i d(d'+d)\le2Q^3$. Thus each $d$ uses at most $d$ requirements, each with $O(\ln(2Q))$ blocks and $d$ arcs per block. Summing $d^2$ up to $(2Q)^{p/(1-p)}$ gives the last assertion. $\square$
