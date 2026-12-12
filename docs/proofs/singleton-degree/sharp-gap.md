# A fifth derivative estimate with three averaging lengths

Write $e(x)=\exp(2\pi\mathrm i x)$. Our first step strengthens the exponential sum estimate used in *A power improvement for the deterministic minimum gap*. The lengths here are chosen to control three successive diagonal costs and still allow the use of the second derivative estimate.

**Lemma.** Let $R$ tend to infinity. Suppose a real $C^5$ phase $F$ on an interval of length $O(N_0)$ has $|F^{(5)}|\asymp B$ there, with
$$
 N_0\gg R^{47/100},\qquad B\ll R^{-38/100},\qquad
 N_0^5 B\gg R^{40/100}.
$$
Then on any subinterval, with constants depending only on the comparison constants,
$$
 \frac1{N_0}\left|\sum_n e(F(n))\right|\ll R^{-1/80}.
 \tag{1}
$$

**Proof.** Put $r=1/80$. Choose three real lengths between $R^{2r},R^{4r},R^{8r}$ respectively and $N_0$ such that their product $H$ satisfies
$$
 R^{16r} N_0^{-2}\le BH\le R^{-16r}.
$$
Indeed $N_0\ge R^{16r}$ eventually, $B R^{14r}\le R^{-16r}$ since $30r<38/100$, and $BN_0^3\ge R^{16r}N_0^{-2}$. The possible products fill the whole interval by continuity. Round each length down to an integer $H_i$, losing at most a constant factor in the lower bounds.

For a sequence supported on the given interval with values of modulus at most one, write $S$ for the absolute sum divided by $N_0$. Write $S_h$ for the corresponding quantity for its product with the conjugate of its translate by $h$, using zero extension. For $1\le J\le N_0$, averaging $J$ translates, applying Cauchy–Schwarz on their combined support and expanding the square gives
$$
 S^2\ll J^{-1}+J^{-1}\sum_{1\le h<J} S_h .
$$
Apply this with $J=H_1,H_2,H_3$ in order. Squaring subsequent averages by Cauchy–Schwarz gives
$$
 S^8\ll H_1^{-4}+H_2^{-2}+H_3^{-1}
   +\frac1{H_1H_2H_3}\sum_{1\le h_i<H_i}S_{h_1,h_2,h_3}.
$$
Each final support is an interval or empty. The second derivative of the threefold difference phase is, up to sign, the integral of $F^{(5)}$ over the box with sides $h_i$ translated to the evaluation point, using the sum of its coordinates as displacement. It has magnitude comparable to $B h_1 h_2 h_3$ since the derivative has constant sign. Thus the second derivative estimate of *Shrinking lower tail* bounds the last normalized sums by
$$
 \ll \sqrt{B h_1h_2h_3}+\frac{1}{N_0\sqrt{B h_1h_2h_3}} .
$$
The average is $O(\sqrt{BH}+1/(N_0\sqrt{BH}))$ since $\sum_{1\le h<J}h^{-1/2}\le2\sqrt J$. This is $O(R^{-8r})$, as are all three diagonal terms. Taking eighth roots proves (1). $\square$
