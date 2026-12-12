# Global regularity of the two limiting densities

Let $Y_b=P(U,\mathbf V)$ be the limiting law from *Distribution* for $b=2,4$, with cumulative distribution $D_b$ and support $[L_b,C_*]$. We use the ten clipped coordinates there, with clipping level $a=0.21688$, root strip $1.07<r<1.20$ and $|\ell|\le220$ for the grid points $x=r^{v_i-\ell}$. This retains the original maximum for every input. We regard the phases as points in $[0,1]$ and keep the interval endpoints, which have probability zero.

## Positivity without a choice of winning phase

**Proposition.** Every compact subinterval of $(L_b,C_*)$ has a constant $c>0$ such that
$$
 D_b(t)-D_b(s)\ge c(t-s)
$$
whenever $s<t$ lie in that subinterval. Consequently any continuous density on the interior must be strictly positive everywhere there, and a density is bounded below almost everywhere on each such compact interval.

**Proof.** First $P$ is Lipschitz on the input box. Indeed in the strip $q=r/2$ lies in $[0.535,0.600]$ and all grid arguments range over a compact subinterval of $(0,\infty)$. The price representation of *Distribution* gives $G=\sup_{h\ge1}F_h$, including the slack case by passage to the limit $F_\infty$. The functions $F_h$ have a common Lipschitz bound here. The nonnegative-index series for $L,D$ and their first derivatives converge uniformly by exponential decay. For the remaining terms,
$$
 C_j=(1-q)q^{-j}(1-e^{-x2^{-j}}),\qquad
 |C_j|+|\partial_q C_j|+|\partial_x C_j|
 \le C(j+1)(2q)^{-j}
$$
with a constant uniform on the compact set. The coefficients $2^{-j}-2^{-h}$ for $j<h$ are bounded by $2^{-j}$. These estimates bound both derivatives including the outside factor $x$. A supremum preserves the common Lipschitz bound. The root maps have bounded derivative since $I'(r)=\ln r$ stays positive on the strip, and the finitely many grid maps have bounded derivatives. Clipping matches the constant exterior value continuously at strip endpoints by *Distribution*. Splitting line segments at these finitely many boundaries proves the claim.

Let $K>0$ be a Lipschitz constant, and fix a closed interval $[c_0,c_1]$ in the interior of the support. Choose two interior inputs with values respectively below $c_0$ and above $c_1$, using continuity and full support. Join them by a segment. Translate that segment through a small transverse disk perpendicular to it, preserving both endpoint inequalities and containment in the input box. For each translate take the first occurrence of $t$ and the last occurrence of $s$ before it. Between those occurrences the values lie in $(s,t)$, and the distance is at least $(t-s)/K$. Fubini's theorem on this cylinder gives the assertion with $c$ the disk's transverse volume times the minimum input density $1/(b\ln b)$ divided by $K$. Absolute continuity from *Distribution* gives the almost everywhere statement by differentiation. $\square$
