Let $X=A^{\mathbb Z}$ and $X^+=A^{\mathbb N}$ for a finite alphabet of at least two distinct independent weights at least 128. Use the endpoint scale metric on $X^+$ from *Dimensions in the endpoint scale metric*. Each cylinder $[u]$ has diameter $R(u)$ given by the supremum of the actual scale at its last symbol over all continuations. Write $\delta$ for the pressure zero, $\rho$ for the bilateral roof and $\lambda(\nu)=\int\rho\,d\nu$. All entropies use natural logarithms and symbol time.

# Uniqueness at the pressure zero

**Lemma.** There is a unique invariant probability $m$ on $X$ satisfying $h_m=\delta\lambda(m)$. It has full support and is ergodic.

**Proof.** The pressure construction supplies such a probability with
$$
 L^{-1}R(u)^\delta\le m([u])\le L R(u)^\delta
$$
for a fixed $L\ge1$. Stationarity allows the word at any location. This gives full support, and the product bound for $R$ supplies $\kappa>0$ with
$$
 m([uv])\ge\kappa\,m([u])m([v])
$$
for all finite words. Applying this twice and summing over intervening words gives $m(E\cap F)\ge \kappa^2m(E)m(F)$ for any two events on disjoint ordered finite intervals, taking $\kappa\le1$. If $B$ is invariant modulo null sets, approximate $B$ and its complement in measure by such finite-window events, initially on a common interval. Move the second event forward to a disjoint interval. Its approximation error is unchanged by invariance. As both errors tend to zero the intersection has vanishing measure, giving $m(B)(1-m(B))=0$.

For another invariant probability $\nu$ with $h_\nu=\delta\lambda(\nu)$, let $H_n$ be its length $n$ entropy. The relative entropy on that interval satisfies
$$
 \sum_{|u|=n}\nu([u])\log\frac{\nu([u])}{m([u])}
 \le -H_n+\delta n\lambda(\nu)+\delta D+\log L
 \le \delta D+\log L .
$$
Indeed the clock comparison (1) of *Dimensions in the endpoint scale metric* has error at most $D$, and $H_n\ge n h_\nu$. Grouping words into any event $E$ on that interval and its complement by the log sum inequality yields
$$
 \nu(E)\log(1/m(E))\le\delta D+\log L+\log 2
$$
when $m(E)>0$. Thus finite-window events of vanishing $m$ mass have vanishing $\nu$ mass. Finite unions of cylinders approximate every Borel set in the finite measure $m+\nu$ by regularity and the clopen basis, so $\nu\ll m$. The density is invariant almost surely since the bilateral shift is invertible and both measures are invariant. Ergodicity makes it constant, hence $\nu=m$. $\square$

# The measures at the ambient dimension

For a positive nondecreasing gauge $g$ tending to zero at zero, set $g(0)=0$. Use diameter costs $g(\operatorname{diam} U)$ in Hausdorff covers and in packings by disjoint closed balls centered in the set. Write $P^g_0$ for the packing premeasure, the limit of the packing suprema as the allowed diameter decreases to zero. Packing measure $\mathcal P^g$ takes the infimum of sums of these premeasures over countable covers. For powers $g(r)=r^s$ use superscript $s$.

**Proposition.** Let $m^+$ be the one-sided projection of $m$. For every subset $B\subset X^+$ and either $\mathcal M=\mathcal H^\delta$ or $\mathcal P^\delta$,
$$
 L^{-1}(m^+)^*(B)\le\mathcal M(B)\le L(m^+)^*(B), \tag{1}
$$
where the star denotes outer measure. In particular both measures of the full space are finite and positive.

**Proof.** Every nonsingleton set is contained in a cylinder of the same diameter by its longest common prefix. Singletons have zero $m^+$ mass by the cylinder bounds. Applying the upper mass bound to a fine cover gives the lower Hausdorff estimate. For the lower packing estimate take all cylinders at depth $n$ meeting a set $B'$. Each is a closed ball centered at a point of $B'$ since radii decrease strictly along branches. Their maximal diameter tends to zero, and their total $\delta$ cost is at least $(m^+)^*(B')/L$. This bounds the premeasure below, then countable subadditivity of outer mass gives the lower estimate for packing measure.

For a cylinder $[u]$ the sum of $\delta$ costs over all descendants at a fixed greater depth is at most $L m^+([u])$. Also every sufficiently fine packing centered in $[u]$ consists of subballs of $[u]$, and every positive diameter ball is a cylinder. Disjointness gives the same upper bound on its total cost. Thus both measures of $[u]$ are bounded by $L m^+([u])$. Decompose an open superset of $B$ into its countably many disjoint maximal cylinders and use outer regularity of $m^+$. This proves (1). $\square$

**Which prescriptions have full measure?** Write $E(Z,C)$ for the ambient sequences whose set of bilateral translation limits is $Z$ and whose empirical shift laws have cluster set $C$. Equivalently the pointwise endpoint profiles form the suspension over $Z$ and the logarithmic sampling laws have cluster family $K=\mathcal L(C)$, by *Endpoint profiles* and *Logarithmic laws*. The map $\mathcal L$ weights by the roof before distributing time uniformly along each fiber. Take an admissible prescription as in *Joint realization*, with $C$ nonempty, compact, connected and consisting of invariant probabilities supported on $Z$.

By ergodicity and the pointwise ergodic theorem, almost surely every finite word has its $m$ frequency, simultaneously. All these frequencies are positive. Hence every bilateral point is a translated limit by choosing successively longer centered words at increasing locations, and the empirical laws converge to $m$ by density of finite-window tests. These conditions ignore the left extension, so $E(X,\{m\})$ has full $m^+$ measure. By (1) it has full measure for both critical measures, and every other prescription is null for both.

Put
$$
 \alpha=\dim_H E(Z,C)=\inf_{\nu\in C}h_\nu/\lambda(\nu),\qquad
 \beta=\dim_P E(Z,C)=\sup_{\nu\in C}h_\nu/\lambda(\nu)
$$
by *Dimensions in the endpoint scale metric*. The ratio is upper semicontinuous, so its supremum is attained. Uniqueness gives $\beta=\delta$ exactly when $m\in C$, and $\alpha=\delta$ exactly when $C=\{m\}$. In either case $Z=X$ by full support. Thus full packing dimension permits both critical measures to vanish.
