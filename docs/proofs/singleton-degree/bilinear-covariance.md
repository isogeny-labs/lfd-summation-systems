# A bilinear moment bound

Let $e(t)=\exp(2\pi\mathrm i t)$, $P(t)=\sum_{j=0}^k\alpha_j t^j$ with real coefficients, and
$$
 B=\frac1{Y^2}\sum_{1\le x,y\le Y}e(P(xy))
$$
for positive integer $Y$. Let $J_{s,k}(Y)$ be the classical Vinogradov mean value in *One-shift covariance by Vinogradov mean values*. For any positive integer $s$ write $M_j=sY^j$ and
$$
 T_j=\sum_{|d|\le2M_j}
 \min\left(2M_j+1,\frac1{2\|\alpha_j d\|}\right),
$$
using the first entry at integral arguments. The norm denotes distance to the nearest integer.

**Lemma.** We have the product estimate
$$
 |B|^{8s^2}\le
 \left(\frac{J_{s,k}(Y)}{Y^{2s}}\right)^2
 \prod_{j=1}^k T_j. \tag{1}
$$
Always $T_j\le15 M_j^2$. When $0<|\alpha_j|\le1/(4M_j)$ we also have
$$
 T_j\le 3 M_j+\frac{1+\ln(2M_j)}{|\alpha_j|}. \tag{2}
$$

**Proof.** Take $2s$ independent uniforms $z_i$ in $\{1,\ldots,Y\}$. Let $R(v)$ be the probability that the vector of signed power sums has entries
$$
 v_j=\sum_{i=1}^s(z_i^j-z_{s+i}^j),\qquad 1\le j\le k .
$$
This law is supported on $|v_j|\le M_j$, and $\max_v R(v)=R(0)=J_{s,k}(Y)/Y^{2s}$ by Fourier inversion of the nonnegative absolute moment. Jensen's inequality over $x$, followed by expansion over the $y$ variables, gives
$$
 |B|^{2s}\le\sum_v R(v)\frac1Y\sum_x e\left(\sum_j\alpha_j v_j x^j\right).
$$
The right side is real and nonnegative. Apply Jensen again with weights $R(v)$ and expand the moment over the $x$ variables. Then
$$
 |B|^{4s^2}\le \sum_v R(v)\sum_w R(w)e\left(\sum_j\alpha_j v_jw_j\right).
$$
Square by Cauchy–Schwarz in $v$, using $\sum_v R(v)^2\le R(0)$ and summing the squared inner expression over the full integer box. Expand with $w,w'$ and bound each geometric sum in $v_j$ by the minimum in $T_j$ at $d=w_j-w'_j$. For each fixed $w'$ use $R(w)\le R(0)$ and sum all possible differences in the product box. Finally $\sum_{w'}R(w')=1$, giving (1). The trivial bound follows by counting terms. Under the smallness assumption in (2), the norm equals $|\alpha_j d|$ on this box, so the harmonic sum gives (2). $\square$
