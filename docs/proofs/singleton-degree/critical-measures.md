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
