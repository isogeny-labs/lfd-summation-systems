# Optimal subsampling from pooled geometric spaces

Use the setting of *Rounding*. At one step of the tower draw $B$ independent completions of the same seed, each conditioned on the same selection event $\mathcal S$ of probability at least a fixed $c>0$. A pool contains every pair of a list index and a start in its cell, giving $BL$ observations. The optimization allows choosing $L$ distinct indices from the pool, with repetitions of outcome values permitted. The set of choices can depend on the observed counts.

# Conditioning and averaging

Write $P_U$ for one empirical law with all starts and $P'_U$ for the good-start subprobability with denominator $L$ from *Entropy*. Set $q_v=Q(v)$, $p_v=P'_U(v)$ and $C=\{v:q_v>0,\ \lceil0.45k\rceil\le |v|\le k\}$. Write $\mathbb E_{\mathcal S}$ for expectation under the conditional law of a completion. Uniformly over such selection events,
$$
 \|\mathbb E_{\mathcal S}P_U-Q\|_1+
 \|\mathbb E_{\mathcal S}P'_U-Q\|_1\le e^{-\Omega(k)}. \tag{1}
$$

Indeed, for every deterministic function $f$ supported on $C$ with $|f|\le1$, *Entropy*, (6), and Cauchy–Schwarz give
$$
 \left|\mathbb E_{\mathcal S}\left[\int f\,d(P_U-Q)\right]\right|
 \le c^{-1/2}\left(\mathbb E_U\left|\int f\,d(P_U-Q)\right|^2\right)^{1/2}
 \le c^{-1/2}2^{-n/4+o(n)}.
$$
Take $f$ to be the sign of the conditional mean difference on $C$. It is fixed once $\mathcal S$ is specified and does not depend on the sampled completion. Outside $C$ the reference mass and the unconditional expected empirical mass are exponentially small in $k$, and conditioning increases the latter by at most $1/c$. The same factor applies to the expected deleted mass, proving (1).

Let $\bar p_v$ average $p_v$ over the $B$ independent conditional draws and put $\mu_v=\mathbb E_{\mathcal S}p_v$. For each deterministic $A\subseteq C$,
$$
 BL\,\mathbb E_{\mathcal S}^{\otimes B}\sum_{v\in A}(\bar p_v-\mu_v)^2
 \le c^{-1}\left(Q(A)+e^{-\Omega(k)}\right). \tag{2}
$$
Independence makes the left side $L$ times the sum of single-draw conditional variances. Each is at most the conditional second moment about $q_v$. Dropping the selection indicator in this nonnegative bound costs at most $1/c$, and *Entropy*, (1), gives (2). Keeping the conditional mean in the centered average permits the bias in (1) to be paid once in total absolute error, without a factor $BL$.
