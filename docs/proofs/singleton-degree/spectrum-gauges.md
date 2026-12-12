# Selecting scales for a general gauge

The exponential covers and switch intervals in *Logarithmic Hausdorff measure of full-spectrum aspects* involve different constants in the exponent. To compare the resulting series, let $g$ be continuous and nondecreasing near zero with $g(0)=0$ and $g(t)>0$ for small positive $t$. Consider
$$
 \sum_{j\ge1}j\,g(e^{-j}).
 \tag{1}
$$
All series tests ignore finitely many initial terms.

**Lemma.** For any $C>0$, (1) converges if and only if
$$
 \sum_{k\ge1}4^k f_k<\infty,\qquad f_k=g(e^{-C2^k}).
 \tag{2}
$$
In the divergent case there is an infinite set $\mathcal K$ of indices such that
$$
 \sum_{k\in\mathcal K}4^k f_k=\infty,\qquad
 \sum_{\substack{k\in\mathcal K\\ k\ge l}} f_k\le4 f_l
 \quad(l\in\mathcal K).
 \tag{3}
$$

**Proof.** Group (1) into $2^k\le j<2^{k+1}$. The sum in each block is between $4^k g(e^{-2^{k+1}})$ and $2\cdot4^k g(e^{-2^k})$. This proves the equivalence for $C=1$. Bounding $C$ between two consecutive integer powers of two reduces the other cases to shifts of the series indices.

Partition the sufficiently large indices into bins $2^{-h-1}<f_k\le2^{-h}$, $h$ integral. Each occupied bin is finite since $f_k\to0$. Keep its last index $k_h$. The total contribution of that bin in (2) is at most
$$
 2^{-h}\sum_{k\le k_h}4^k\le \tfrac83\,4^{k_h}f_{k_h}.
$$
Thus the retained series still diverges. Since the occupied bin numbers increase strictly on the retained indices, the remaining unweighted tail from $l=k_h$ is at most $\sum_{i\ge h}2^{-i}=2^{1-h}<4f_l$. This proves (3). $\square$

This selection permits arbitrarily long runs of comparable gauge values. In particular no bound on $g(e^{-x})/g(e^{-2x})$ is required.

# The gauge law

Use the base-two scalar problem of *Full spectrum of phase diameters*. Let $r_0>1$ solve $(1+r_0)^{3/2}-1-r_0^{3/2}=1$. For clarity, with $r>r_0$ set
$$
 f(x)=x_+^{3/2}-(x-1)_+^{3/2}-(x-r)_+^{3/2}+(x-1-r)_+^{3/2},
 \qquad m_f=\max f ,
$$
and put $Y=\ln(m_f/f(1+r))$, $Z=Z_2=\ln(m_f/f(r))$, $Z_1=\ln m_f$. In this range $0<Z<Y<Z_1$. Write $\ell_p=\ln(2)/(3-2p)$ and let $\mathcal M(r,p)$ be the set of globally maximizing phases. An exponent $p$ is exceptional if the shortest circular diameter of that set is positive. Using exactly the normalization in Section 2 of *Full spectrum*, with its positive constants $A,\kappa$ and $X=A^2/\kappa^2$, put
$$
 \mathcal D(r,p)=\frac{\ell_0\operatorname{diam}\mathcal M(r,p)}
                         {X p^2\exp(-2Y/p)} .
$$
Let $\mathcal F$ denote the set of $r>r_0$ at which the limits of $\mathcal D$ along sequences of exceptional exponents tending to zero form the full interval $[0,27/16]$.

**Theorem.** For the gauges of Section 1 assume also that $t/g(t)$ is nondecreasing for all sufficiently small positive $t$. Then in every nonempty open subinterval $U$ of $(r_0,\infty)$,
$$
 \mathcal H^g(\mathcal F\cap U)=
 \begin{cases}
 0 & \displaystyle\sum_{j\ge1}j\,g(e^{-j})<\infty,\\[3pt]
 \infty & \displaystyle\sum_{j\ge1}j\,g(e^{-j})=\infty .
 \end{cases}
 \tag{4}
$$
In particular this applies under the additional hypothesis $t^{1/6}=o(g(t))$. The proof below removes the need for that hypothesis by improving the spacing of the switch centers used in the measure construction.

**Convergence.** Section 3 of *Logarithmic Hausdorff measure of full-spectrum aspects* gives a countable union of limsup covers, up to a countable set of critical aspects. In each cover, index $j$ uses $O(j)$ intervals of length $O(e^{-\tau j}/j)$ for fixed $\tau>0$. Indeed outside these limsups the exponential breakpoint test eventually gives only the normalized limit $27/16$. For large $j$ the lengths are at most $e^{-\tau j/2}$, and by Section 1 the sum $\sum_j j\,g(e^{-\tau j/2})$ converges whenever (1) does. The tail covers have cost tending to zero, proving the first case. The ratio assumption on $g$ is unnecessary here.

# Spacing the switch centers at scale $N^{-2}$

Put $R_i=Z_i/Y$. Work on a nondegenerate compact interval $P_0$ inside $U$ with a slightly larger compact neighborhood where $|R_i'|$ are bounded below for both $i$. Such intervals exist by the nonconstant analyticity in *Generic law of the base-two switches*, Section 5. Put
$$
 x(r)=1-R_2(r),\qquad q_0=y_2/\ell_0 ,
$$
where $y_2$ is the limiting maximizing offset of *Maximum width over all phases*. Thus $x$ is a smooth change of variable with $0<c\le |x'|\le C_0$ and range inside $(0,1)$. Use the switching windows $J_j(r)$ given by $Y/p-j\ell_p\in I$ in the small exponent range, with $I$ the fixed short offset interval around $y_2$.

**Spacing lemma.** Fix $0<L<27/16$ and $\eta>0$. There are constants $a,C>0$ such that in every nondegenerate closed $P\subset P_0$, for all sufficiently large integers $N$ depending on $P,L,\eta$, there are at least $a|P|N^2$ closed intervals of length $e^{-CN}$ inside $P$, with centers at mutual distances at least $N^{-2}$. Every aspect in each interval admits an exceptional exponent in some $J_j(r)$ with $N\le j\le2N$ and $|\mathcal D(r,p)-L|<\eta$.

## Where the tuned aspects lie

We use three uniform facts from *Logarithmic Hausdorff measure*, Sections 2, 4 and 5. In its notation $T_{2,j}=(Z-Y)/(\widehat p_j\ell_{\widehat p_j})$, with $\widehat p_j$ the finite-sum center. Write $T_j=T_{2,j}$. Then
$$
 T_j(r)=-(j+q_0)x(r)+O(1/j),\qquad
 T_j'(r)=-j x'(r)+O(1).
 \tag{5}
$$
The first estimate follows by substituting $\widehat y_j(\widehat p_j)/\ell_{\widehat p_j}=q_0+O(1/j)$ in its (3). For every seed $\rho\in P_0$, let $k$ be a nearest integer to $(j+q_0)x(\rho)$. With $k=j-n$ the tuning in that paper gives a center $r_j$ within $O(1/j)$ of $\rho$ satisfying
$$
 |T_j(r_j)+k|\ll e^{-\nu j}
 \tag{6}
$$
for some $\nu>0$, by its (9). Crucially, the stability conclusion (5) of that paper supplies a genuine switch with the required tolerance throughout $|r-r_j|\le e^{-B j}$ for some $B>0$. The approximation (6) alone would give no such existence result.

It follows that if $N\le j\le2N$ and
$$
 \|(j+q_0)x(\rho)\|_{\mathbb R/\mathbb Z}\le D/N,
 \tag{7}
$$
then $|r_j-\rho|\le D'/N^2$ for some constant $D'$ depending on $D$ and the fixed compact neighborhood and target. In fact (5)–(6) bound the difference of the two test values by $O(1/N)$, and the whole segment is in the larger neighborhood with $|T_j'|\gg N$.

## Finding short returns on a positive fraction of each interval

Let $V$ be the image under $x$ of the middle half of $P$, and fix $\delta=1/16$. Delete from $V$ the intervals
$$
 |x-a/q|\le 1/(qN),\qquad 1\le q<\delta N,\quad a\in\mathbb Z .
$$
For each $q$ at most $q|V|+3$ of these intervals meet $V$. Thus the total removed length is at most $2\delta |V|+O(\log N/N)$, leaving at least $|V|/2$ for $N$ sufficiently large. For every remaining $x$, Dirichlet approximation gives a reduced fraction $a/q$ with
$$
 \delta N\le q\le N,\qquad |x-a/q|\le1/(qN).
$$
Indeed two of the $N+1$ fractional parts of $0,x,\ldots,Nx$ lie in the same one of $N$ equal subintervals. Reduction preserves the stated approximation bound and the deletion excludes smaller denominators.

For $0\le l<q$ the points $la/q$ modulo one run through the whole grid of mesh $1/q$. Choose $l$ so that $la/q$ is within $1/(2q)$ of $-(N+q_0)x$ modulo one. Then $j=N+l$ satisfies (7) with $D=1+1/(2\delta)$ since $|l(x-a/q)|\le1/N$. This is a finite covering argument over the free aspect variable. It uses no distribution assumption on an arithmetic orbit.

Pulling back to the middle half of $P$ gives a set of seeds of length at least $c|P|/(4 C_0)$. Each has a tuned center within $D'/N^2$ and all those centers lie in the interior of $P$ for large $N$. Choose a maximal $N^{-2}$-separated subfamily, which is finite by boundedness. Intervals of radius $(D'+1)/N^2$ about the selected centers cover the seed set, so their number is at least
$$
 \frac{c}{8C_0(D'+1)}|P|N^2.
$$
Taking $C=2B$ gives closed switch intervals of the required length inside $P$ by the middle-half margin. This proves the spacing lemma. $\square$
