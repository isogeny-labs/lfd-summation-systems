# A counting criterion for a logarithmic measure lower bound

For $s>0$ use the Hausdorff gauge $g_s(t)=(\log(1/t))^{-s}$ near zero, with $g_s(0)=0$. We first isolate the counting estimates needed to detect a set that is small even among sets of Hausdorff dimension zero.

**Lemma.** Let $P_0$ be a nondegenerate compact interval and $E_m$ a sequence of subsets of $P_0$. Suppose for each $m$ there are constants $a_m,B_m,C_m>0$ with the following property. In each nondegenerate closed interval $P\subset P_0$, for all sufficiently large integers $N$ depending on $P,m$, there are at least $a_m |P|N^2$ closed intervals of length $e^{-C_m N}$ contained in $P\cap E_m$. Their centers have mutual distances at least $N^{-6}$ and each interval of length $t$ contains at most $B_m(N^2 t+N)$ centers of this family. Then
$$
 \mathcal H^{g_s}\left(\bigcap_{m\ge1}E_m\right)=\infty
 \qquad (0<s<2).
$$

**Proof.** Fix $s<q<2$. Shorten $P_0$ if necessary so $t/g_q(t)$ increases with $t$ up to its length. Recursively give every parent $P$ at generation $m-1$ one such family as children with common $N=N_m$ chosen after the finitely many parents are known. The lengths $\ell_m=e^{-C_m N_m}$ decrease to zero. Choose $N_m$ so large that gaps between siblings exceed $2\ell_m$ and $1/N_m<\ell_{m-1}$, with $\ell_0=|P_0|$. Split unit mass equally among the children of each parent, giving a probability $\mu$ on the nested compact limit by the usual measure on infinite paths. The limit lies in every $E_m$.

Write $D_m=\max(1,3 B_m/a_m)$. Require in addition that every child $Q$ at generation $m$ satisfy
$$
 \mu(Q)\le g_q(\ell_m)/D_{m+1}.
 \tag{1}
$$
This is possible since $\mu(Q)\le\mu(P)/(a_m|P|N_m^2)$ and $g_q(\ell_m)=(C_m N_m)^{-q}$. The next generation's counting constants are known in advance. The single root can be accommodated by a fixed factor $K\ge1$ with $1\le K g_q(\ell_0)/D_1$.

Consider an interval of length $\ell_m\le t<\ell_{m-1}$. It meets at most one parent $P$ of that generation because of the gaps at the first separation of any two parents. Centers of children it meets lie in an interval of length at most $2t$. If $t\ge1/N_m$ its mass is at most
$$
 D_m\mu(P)t/|P|\le K g_q(|P|)t/|P|\le K g_q(t).
$$
For $N_m^{-6}/3\le t<1/N_m$ the same count bounds the mass by $D_m\mu(P)/(|P|N_m)$. Require at construction that this be at most $g_q(N_m^{-6}/3)$, possible for the finitely many parents since the latter decays only logarithmically. For smaller $t$ at most one child meets the interval, so (1) suffices. These bounds yield positive Hausdorff $g_q$-measure by summing over any sufficiently fine cover, using interval hulls. Since $g_s(t)/g_q(t)\to\infty$, the claimed infinite measure follows. $\square$
