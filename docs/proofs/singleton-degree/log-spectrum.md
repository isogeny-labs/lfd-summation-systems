# A counting criterion for a logarithmic measure lower bound

For $s>0$ use the Hausdorff gauge $g_s(t)=(\log(1/t))^{-s}$ near zero, with $g_s(0)=0$. We first isolate the counting estimates needed to detect a set that is small even among sets of Hausdorff dimension zero.

**Lemma.** Let $P_0$ be a nondegenerate compact interval and $E_m$ a sequence of subsets of $P_0$. Suppose for each $m$ there are constants $a_m,B_m,C_m>0$ with the following property. In each nondegenerate closed interval $P\subset P_0$, for all sufficiently large integers $N$ depending on $P,m$, there are at least $a_m |P|N^2$ closed intervals of length $e^{-C_m N}$ contained in $P\cap E_m$. Their centers have mutual distances at least $N^{-6}$ and each interval of length $t$ contains at most $B_m(N^2 t+N)$ centers of this family. Then
$$
 \mathcal H^{g_s}\left(\bigcap_{m\ge1}E_m\right)=\infty
 \qquad (0<s\le2).
$$

**Proof.** It suffices to prove infinite measure for $g=g_2$. Shorten $P_0$ so $t/g(t)$ is increasing on the relevant range. We construct a nested probability measure $\mu$, starting with mass one on $P_0$. The endpoint requires using many index ranges inside each parent. Set $D_m=\max(1,8B_m/a_m)$ and $\xi_m=2^{-m}/D_{m+1}$.

Given a generation $m-1$ parent $P$, abbreviate $a_m,B_m,C_m$ by $a,B,C$. First choose a positive integer $M$ so large that
$$
 \frac{4 C^2\mu(P)}{M a|P|}\le\xi_m.
 \tag{1}
$$
Next take $N$ sufficiently large and use the families at $N_i=2^i N$, $0\le i<M$. Let $\Delta=N_{M-1}^{-6}/4$. Select in increasing order of $i$ exactly $\lfloor a |P|N_i^2/2\rfloor$ intervals of each family, avoiding centers within $\Delta$ of previously selected centers. This is possible since each previous center rules out at most one current center, and the total previously selected is at most $a |P|N_i^2/6$ by the geometric series. We may take every selected count at least $a|P|N_i^2/4$. All selected centers have spacing at least $\Delta$. As $M$ is already fixed we can require $e^{-CN}<\min(\Delta/4,|P|/2)$.

These selections are the children of $P$. Assign mass $\mu(P)/M$ to each family and divide equally within it. Each child $Q$ in family $i$ has
$$
 \mu(Q)\le\frac{4\mu(P)}{M a |P|N_i^2}
          \le \xi_m\,g(|Q|),
$$
by (1). The tree gives a probability on infinite paths and hence a probability on the nested compact limit, contained in every $E_m$.

To check all scales, take an interval of length $0<t<|P_0|$ meeting the limit. Descend from the root while it meets only one child carrying the limit in that interval and this child has length greater than $t$. This terminates since lengths at least halve. At the stopping parent $P$ in generation $m-1$ we have $t<|P|$. If just one child carries the intersection, its mass is at most $\xi_m g(t)$. Otherwise $t\ge\Delta/2$ and the centers of the children meeting the interval lie in a segment of length at most $2t$. Summing the local counts times the individual masses gives
$$
 \mu(\text{interval})\le
 \frac{4 B\mu(P)}{M a |P|}\sum_{i=0}^{M-1}(2t+1/N_i)
 \le D_m\frac{\mu(P)}{|P|}(t+1/N).
$$
For $t\ge1/N$ and $m\ge2$ this is at most $2D_m\xi_{m-1}g(t)$ by monotonicity of $t/g(t)$. For $\Delta/2\le t<1/N$ require at construction that
$$
 2D_m\mu(P)/(|P|N)\le 2^{-m}g(\Delta/2).
$$
This is possible because $M$ was fixed before $N$, so $g(\Delta/2)$ decays only logarithmically in $N$. The stopping generation tends uniformly to infinity as $t\downarrow0$ by finiteness, positive child lengths and positive gaps at each finite stage. Since $D_m\xi_{m-1}=2^{1-m}$, the mass of each such interval is $o(g(t))$ uniformly. Singletons have zero mass. Summing over interval hulls in any sufficiently fine cover gives infinite $g$-measure. The smaller exponents have larger gauges. $\square$
