# Differencing with a growing derivative order

We start with the loss in the exponential sum estimate needed for the lattice lines of *One-shift covariance at growing scales*. Write $e(t)=\exp(2\pi\mathrm i t)$.

**Lemma.** Let $m\to\infty$, $m\le\ln N_0$, and let $j\ge2$ be an integer with $2^j=o(m)$. Suppose a real $C^j$ phase $F$ on an interval of length at most $C N_0$ satisfies
$$
 b e^{-m/16}\le |F^{(j)}|\le b e^{m/16},
 \qquad N_0^{-j} e^m\le b\le e^{-m}.
$$
Here exponentials written with superscripts use the real exponential function. Uniformly for these phases,
$$
 \frac1{N_0}\left|\sum_n e(F(n))\right|
 \ll_C \exp(-c m/2^j)
$$
for an absolute $c>0$, summing over the integers in the interval.

**Proof.** A second derivative between $a$ and $A$ in absolute value, with $0<a\le A\le1/4$, gives a normalized bound
$$
 \ll_C (A+1/N_0)/\sqrt a .
$$
Indeed the derivative is monotone and passes within $\sqrt a$ of at most $O_C(1+N_0 A)$ integers. Each affected interval has length at most $2/\sqrt a$, and each intervening interval costs $O(1/\sqrt a)$ by summation by parts with monotone increments separated from integers, deleting an endpoint if needed. This also proves the lemma for $j=2$.

Set $r=j-2\ge1$, $n_0=\ln N_0$, and let $S$ be $\ln(1/b)-n_0$ clipped to $[m/4,r n_0]$. Thus
$$
 N_0^{-2}e^m\le b\exp(S)\le \exp(-3m/4).
$$
Indeed the unclipped product is $1/N_0$, and at either clipping boundary the corresponding original bound on $b$ suffices. Choose real $s_i$ for $1\le i\le r$ with
$$
 d_i=(m/8)2^{i-r}\le s_i\le n_0,\qquad \sum_i s_i=S.
$$
This is possible since $\sum_i d_i<m/4$. At the $i$-th differencing step average over $H_i=\lfloor\exp(s_i)\rfloor$ shifts. Keep differences $h_i$ with $H_i\exp(-d_i)\le h_i<H_i$. The discarded fraction and the diagonal cost are $O(\exp(-d_i))$. For all retained differences
$$
 S-m/4-r\ln 2\le\ln\prod_i h_i\le S .
$$

After $r$ steps the second derivative of the difference phase is an iterated integral of $F^{(j)}$ over the box of side lengths $h_i$. On the overlap interval it keeps a constant sign and lies in absolute value between
$$
 a=b\exp(S-m/4-r\ln2-m/16),\qquad
 A=b\exp(S+m/16).
$$
In particular $A<1/4$ eventually. Since $r=o(m)$, the second derivative estimate bounds every resulting normalized sum by $O_C(\exp(-m/8))$. Empty overlaps cost zero.

Let $U_i$ be the supremum of the normalized absolute sums after $i$ kept differences. Cauchy–Schwarz applied to the average of shifted sums extended by zero gives
$$
 U_{i-1}^2\le C_1\left(\exp(-d_i)+U_i\right).
$$
The constant is independent of $i,j$ because each new support is an interval of length at most $C N_0$ and each averaging length is at most $N_0$. Since $d_r=m/8$ and $d_{i-1}=d_i/2$, backward induction gives $U_i\le C_2\exp(-(m/8)2^{i-r})$ for $0\le i\le r$, taking $C_2$ large enough that $C_1(1+C_2)\le C_2^2$. This proves the lemma. $\square$
