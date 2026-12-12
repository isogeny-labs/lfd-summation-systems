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

# Divergence by a weighted construction

Assume (1) diverges. Choose a sequence $L_m$ in $(0,27/16)$ dense in every tail and let $E_m$ be the aspects in $P_0$ with an exceptional $p\in J_j(r)$ for some $j\ge m$ and $|\mathcal D(r,p)-L_m|<1/m$. Every member of $\bigcap_m E_m$ belongs to $\mathcal F$. Indeed the indices tend to infinity and therefore the selected exponents tend to zero. Subsequences approach every target in the closed interval. The universal upper bound in *Full spectrum*, Section 2, rules out further limits.

Fix the spacing lemma constants $0<a_m\le1,C_m>0$ for target $L_m$ and tolerance $1/m$. Define
$$
 D_m=16/a_m,\qquad \xi_m=2^{-m}/D_{m+1}.
$$
Shorten $P_0$ into the range of monotonicity of $t/g(t)$ and assign it unit mass. Recursively construct finite disjoint families of closed child intervals. At generation $m$ in a parent $P$ use the abbreviations $a=a_m,C=C_m$. We may choose the starting scale separately in each parent. Take $N=2^k$ for $k$ on the list $\mathcal K$ of (3) for this $C$. The children at scale $N$ will have length $\ell_N=e^{-CN}$ and lie in $P\cap E_m$.

## Avoiding earlier children

Start beyond a threshold $N_0$ where $N\ge m$, the spacing lemma applies, $\ell_N<\min(|P|/2,N^{-2}/4)$ and $a|P|N^2\ge4$. At each chosen scale keep exactly
$$
 n_N=\left\lfloor a |P|N^2/2\right\rfloor\ge a|P|N^2/4
$$
of the candidates, discarding any whose center is within $4\ell_M$ of a previously selected center at a smaller index $M<N$. An earlier center rules out at most $1+8\ell_M N^2$ candidates by the new spacing. Hence the total number ruled out is at most
$$
 \sum_{M<N} n_M+8N^2\sum_{M<N} n_M\ell_M
 \le \frac{a|P|N^2}{6}+
 4a|P|N^2\sum_{\substack{M\ge N_0\\ M\ {\rm dyadic}}}M^2 e^{-CM}.
$$
Here the first sum uses the geometric decrease of squared dyadic indices. Choose $N_0$ so the last term is at most $a|P|N^2/6$. There are enough candidates regardless of the final index used. Gaps between siblings exceed twice the longer of their lengths, both within and between scales.

## Masses and intermediate scales

Choose a finite initial segment of the retained list above $N_0$ long enough that
$$
 S_P=\sum_{N=2^k\ {\rm chosen}}N^2 f_k
 \ge\frac{4\mu(P)}{a|P|\xi_m}.
$$
This is possible by (3). Give the family at scale $N$ mass $\mu(P)N^2 f_k/S_P$ and divide this equally among its $n_N$ members. Thus a child $Q$ at that scale satisfies
$$
 \mu(Q)\le \frac{4\mu(P)f_k}{a|P|S_P}\le \xi_m g(|Q|).
 \tag{8}
$$
There are finitely many parents at each generation. The probability on infinite paths defines a measure $\mu$ on the compact nested limit since lengths at least halve, and that limit lies in $\bigcap_m E_m$.

Consider a test interval $J$ of length $0<t<|P_0|$ meeting the limit. Descend while only one child contains points of the limit in $J$ and its length exceeds $t$. At the stopping parent $P$ in generation $m-1$ we have $t<|P|$. If just one child carries the intersection, its length is at most $t$, so $\mu(J)\le\xi_m g(t)$ by (8). Otherwise every child carrying points of the intersection has length at most $t$ by the sibling gaps. All their centers lie in an interval of length at most $2t$.

* For $N^{-2}>2t$ at most one such child occurs per scale. From the first contributing index $l$ onward, (3) bounds their total mass by $4\xi_m f_l\le4\xi_m g(t)$. If there is no such index this part has mass zero.
* For $N^{-2}\le2t$ there are at most $1+2tN^2\le4tN^2$ contributing children at scale $N$. By the first inequality of (8), summing over these scales costs at most
$$
 \frac{16\mu(P)t}{a|P|S_P}\sum_{N=2^k\ {\rm chosen}}N^2 f_k
 =D_m\mu(P)\frac{t}{|P|}
 \le D_m\xi_{m-1}g(t)\qquad(m\ge2).
$$
The last step uses $t/g(t)\le|P|/g(|P|)$.

As $t\downarrow0$ the stopping generation tends uniformly to infinity, because the first finitely many generations have positive minimum lengths and gaps. Since $D_m\xi_{m-1}=2^{1-m}$, we have $\mu(J)=o(g(t))$ uniformly and there are no atoms. Summing over interval hulls of arbitrary sufficiently fine covers gives infinite Hausdorff $g$-measure for the limit. This proves the divergence case of (4). $\square$

# Critical logarithmic corrections

Write $\log_1 x=\log x$ and $\log_{i+1}x=\log(\log_i x)$, always sufficiently far out that the factors are positive. For
$$
 g_\beta(t)=\frac{1}{(\log(1/t))^2(\log_2(1/t))^\beta}
$$
the test becomes $\sum 1/(j(\log j)^\beta)$. Thus the measure in every open subinterval is infinite for $\beta\le1$, including equality, and zero for $\beta>1$.

More generally fix $k\ge2$ and take
$$
 g(t)=(\log(1/t))^{-2}
       \left(\prod_{i=2}^{k-1}(\log_i(1/t))^{-1}\right)
       (\log_k(1/t))^{-\beta}.
$$
All these gauges satisfy the hypotheses. With $u=\log(1/t)$ the logarithmic derivatives with respect to $u$ of $g(e^{-u})$ and $e^{-u}/g(e^{-u})$ are respectively $-2/u+o(1/u)$ and $-1+o(1)$. The summand in (1) is
$$
 \frac{1}{j(\log j)\cdots(\log_{k-2} j)(\log_{k-1}j)^\beta},
$$
with no intervening logarithms for $k=2$. The integral test and substitution $v=\log_{k-1}j$ give the same threshold, with infinite measure at equality for every fixed depth.

# Without the ratio condition

For an arbitrary gauge as in Section 1 the exact test uses
$$
 g_*(t)=t\inf_{0<u\le t}\frac{g(u)}{u},\qquad g_*(0)=0
$$
in the series. Indeed $g_*\le g$. For $0<s<t$ the competitors $u\le s$ in $g_*(t)$ cost at least $g_*(s)$, while those with $s<u\le t$ cost at least $g(s)$. Hence $g_*$ is nondecreasing, and $g_*(t)/t$ is nonincreasing by construction. Together these give
$$
 g_*(s)\le g_*(t)\le(t/s)g_*(s),
$$
so $g_*$ is continuous and either positive near zero or identically zero there. For subsets of the real line,
$$
 \mathcal H^{g_*}\le \mathcal H^g\le 2\mathcal H^{g_*}.
$$
To see the upper estimate, replace a set of diameter $t>0$ by its interval hull and subdivide into $\lceil t/u\rceil\le 2t/u$ intervals of lengths at most $u\le t$. Choose $u$ separately for each member of a countable cover to approach the infimum with arbitrarily small summable errors. Diameters do not increase. Zero-diameter sets cost zero. This proves the comparison, including the zero case with the left measure interpreted as zero. Applying (4) to $g_*$ now gives the claimed test for $\mathcal H^g$.

The unmodified divergence criterion can fail without the ratio condition. Let $a_1=4$, $b_n=\lceil e^{a_n}\rceil$, $a_{n+1}=b_n+1$. On $[a_n,b_n]$ set $g(e^{-x})=e^{-2a_n}$ and interpolate linearly in $x$ across each unit gap. This defines a continuous nondecreasing gauge near zero after setting $g(0)=0$. Since $g(e^{-a_n})/e^{-a_n}=e^{-a_n}\to0$, the envelope is zero. But the integers in the upper half of each block contribute at least a fixed positive constant to (1), since $b_n^2e^{-2a_n}\ge1$. Thus the original series diverges while every subset of the line has zero $g$-measure.

# Verification and interpretation

## Reproduction

Use Python 3.10 or later with assertions enabled in the proof directory.

    python3 verify_log_spectrum.py | diff - log-spectrum-checks.txt
    python3 verify_spectrum_gauges.py | diff - spectrum-gauges-checks.txt

The second script checks (3) on a list of 324 rational values in ten bins with both long runs and abrupt decreases. It uses the grid construction in Section 3 to check 7,272 short returns after deleting 176 seed and scale pairs. The offsets are rational test inputs. On nested grids it discards 34,432 candidates in the forbidden regions and selects 282,944 children, then checks the two mass estimates for 2,048 dyadic test lengths using irregularly spaced families. All computations are exact. The finite tests check the ingredients, while placement of the switches uses the analytic estimates in *Logarithmic Hausdorff measure* and the conclusions about infinite covers use the proof above.

## Scope

Equation (4) measures **rectangle aspects** in the base-two scalar problem at $\tau=p$, $\beta=0$. The parameter $\beta$ in Section 5 is a separate exponent of a logarithmic correction. The theorem concerns the interval above $r_0$. It does not classify a given aspect, give exact multiplicities at every switch or assign an aspect or arithmetic type to either actual optimizer. Ordinary Hausdorff dimension remains zero by *Generic law*. The argument uses no distribution hypothesis for the prescribed arithmetic block orbit.

The arithmetic interpretation has a separate gauge on shifts. Retain the assumptions of *Generic law*, Section 6, including irrational $\sigma$, fixed positive $s$ and lower height $h$ in that setting, divergence at every positive cutoff and summability for the grouped peaks above $h/2$. For a prescribed first sequence, suppression means finite Hausdorff measure in the shift gauge on some open arc of fixed second shifts at the specified exact limsup height. By *Exact supremum of suppressed interval widths*, the supremal normalized width $\ln(H/h)/p$ obtainable by choosing the first sequence equals the minimum of the scalar phase width over the nonempty compact divergent phase set. Each nonempty compact subset of $\mathcal M(r,p)$ thus gives the scalar maximum. In particular either extreme singleton and the pair are possible abstract phase sets at the constructed switches. For the pure power gauge the continued fraction examples of *Generic law* allow each such finite prescription separately at fixed exponent, with arbitrarily rapid denominator growth.

Under the divergence test almost every sequence of independent uniform first shifts has no suppressed height by *Exact positive heights*. Infinite measure on every open arc does not imply membership of any particular second shift. By *Dual sums* the original recursion uses the pair of zero shifts. Neither the abstract examples nor the result on independent first shifts classifies that pair.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ above are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
