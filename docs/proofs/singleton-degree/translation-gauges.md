# Grouping the block covers by denominator

Use *Exceptional fixed translations of the sharp lower tail* with $b=2,4$, $\Lambda=\lambda_0 b^N$, $0<\tau\le1/54$, $R=\Lambda^{1/(3-2\tau)}$ and $s>0$. The first translation $\eta_N$ is any prescribed sequence independent of the second translation $\xi$, which is fixed across blocks. Write
$$
 A_N(\xi)=R^3\Pr_U(X_{\eta_N,\xi}(U)\le L_b+s/R),\qquad
 V=c_b s^3,\qquad 0\le\beta<\tau,\quad p=\tau-\beta .
$$
Here the phase model uses logarithmic sampling of the scale within each block. On the circle of $\xi$ define
$$
 E_+=\left\{\limsup_N (A_N-V)/R^\beta>0\right\},\qquad
 E_\infty=\left\{\limsup_N (A_N-V)/R^\beta=+\infty\right\}.
$$
Consider the Hausdorff gauge $g(r)=r^p L(1/r)$ for small $r>0$. Take $L$ positive and eventually nonincreasing, slowly varying in the sense that $L(cx)/L(x)\to1$ for every fixed $c>0$, with $g(r)/r$ eventually monotone. In particular changing any radius by a fixed factor changes its gauge by at most a constant factor. Here $L$ denotes the gauge factor, separate from the stationary action of the earlier papers.

For irrational $\sigma$ use its continued fraction convergents $m_n/q_n$ and set
$$
 u_n=q_n|\sigma-m_n/q_n|^p,\qquad
 S(C)=\sum_{n:\,u_n\le C} L(q_n^{1/p}).
$$

**Convergence lemma.** If $S(C)<\infty$ for every $C>0$, then $\mathcal H^g(E_+)=0$. If $S(C)<\infty$ for some $C>0$, then $\mathcal H^g(E_\infty)=0$.

**Proof.** For each fixed $h>0$, the event $A_N-V\ge h R^\beta$ requires, on sufficiently late blocks, an in-band direction $m/d$ with
$$
 d\le K R^p/h,\qquad |\sigma-m/d|\le K/R ,
$$
where $K$ is independent of $h$. Indeed the absolute remainder from *Dual sums* is eventually below $hR^\beta/2$ and the section integral is uniformly bounded. Thus $d|\sigma-m/d|^p\le K^{1+p}/h$. These denominators tend to infinity, and the approximations are eventually better than $1/(2d^2)$ since $1/p>2$. They are convergents by Legendre's theorem.

The covering lemma of *Exceptional fixed translations* gives $d$ arcs of radius at most $C_h R^{-1+2p}d^{-2}$. With $T=R/d^{1/p}$ this radius is
$$
 C_h d^{-1/p}T^{-(1-2p)},\qquad T\ge(h/K)^{1/p}.
$$
For a given $d$ the allowed $T$ form a subset of a geometric progression of common ratio $b^{1/(3-2\tau)}>1$. The sum of the gauges of the diameters on one block is at most
$$
 \ll_h T^{-p(1-2p)} L(d^{1/p}).
$$
Indeed $d$ cancels the power of $d^{-1/p}$ and the argument of $L$ is at least a fixed positive multiple of $d^{1/p}$, so monotonicity and slow variation apply. Geometric summation over the blocks costs only a constant depending on the fixed parameters. Consequently $S(K^{1+p}/h)<\infty$ gives a summable cover and zero Hausdorff gauge measure for the limsup of these events. For $E_+$ take the union over $h=1/j$. For $E_\infty$ take any one sufficiently large $h$ with $K^{1+p}/h\le C$. $\square$

# A countable form of interval mass transference

We give the argument for countably many systems because separate infinite-measure statements need not imply an intersection statement. Write $|I|$ for length. Enlarge a closed interval $I$ concentrically to $I^g$ of length $g(|I|)$. Near zero, $g$ is increasing, $g(r)\to0$ and $g(r)/r$ increases as $r$ decreases to zero, tending to infinity. Indeed $L(x)\gg_\epsilon x^{-\epsilon}$ for every $\epsilon>0$ by iterating $L(2x)/L(x)\ge2^{-\epsilon}$ for large $x$ and using monotonicity. Take $\epsilon<1-p$ and use the assumed monotonicity of the ratio.

**Transfer lemma.** For each member of a countable family take a sequence of closed intervals with lengths tending to zero. Suppose that for each sequence almost every point of the circle belongs to infinitely many enlarged intervals. Then in every open arc the intersection of the original limsup sets has infinite $\mathcal H^g$ measure.

**Proof.** Work inside a closed interval $P_0$ of positive length in the given arc, small enough for the stated gauge properties. Fix any $K_0>1$. We build a probability measure $\nu$ on a nested compact set with
$$
 \nu(I)\ll g(|I|)/K_0 \tag{1}
$$
for every sufficiently short interval, with an absolute implied constant. Assign one sequence to each generation in a schedule revisiting every sequence infinitely often. Use only indices at least the generation number. The root has mass one.

In a parent $P$ of length $l$ choose a finite number $M$ of layers, with
$$
 M\ge 12\max\{g(l),K_0\nu(P)\}/l,\qquad M\ge1 .
$$
Each layer consists of finitely many children $J$ from the assigned sequence. Choose them so that

* the enlarged intervals within a layer are disjoint and contained in the interior of $P$, with sum of lengths at least $l/12$,
* $g(|J|)\ge 100M|J|$ and $|J|<l/2$,
* in each later layer all enlarged lengths are smaller than the least original length in the preceding layer, and enlarged intervals avoid the closed concentric triples of all earlier children.

For existence, the triples of one completed layer have total length at most $3l/(100M)$. Thus the open region remaining after any number of layers below $M$ has length at least $0.97l$. A sufficiently late tail has all the size properties. Its enlarged intervals lying wholly in this open region cover almost all of it by the limsup hypothesis and shrinking lengths. Choose a finite subfamily covering length at least $l/2$. Greedily take a longest remaining interval and discard those meeting it, then repeat. The triples of the chosen intervals cover the subfamily, proving the required length bound. In particular the original triples are disjoint across all layers.

Writing $S_P=\sum_{J\subset P}g(|J|)$ over all children, put $\nu(J)=\nu(P)g(|J|)/S_P$. These consistent masses define a probability on the nested limit since diameters shrink. Every nonroot interval satisfies $\nu(J)\le g(|J|)/K_0$ by the choice of $M$ and $S_P\ge Ml/12$. The measure has no atoms, and the schedule places its support in every specified limsup.

For (1) let $I$ have length $r$ and take the first generation at which $I$ meets at least two construction intervals. If none exists then $\nu(I)=0$. The intervals met are children of a common parent $P$. If $r\ge l$ the nonroot parent estimate suffices, taking $r<|P_0|$. Otherwise disjoint triples imply that every child met has length at most $r$. In any layer the enlarged intervals with lengths at most $r$ whose originals meet $I$ have total length at most $3r$ by disjointness. Enlarged lengths exceeding $r$ can occur among children met only in the **first** layer met, since later enlarged lengths are below the shortest original length in that layer. Their centers lie within distance $r/2$ of $I$, so only a bounded number are possible by disjointness. Each costs at most $g(r)$. Therefore
$$
 \nu(I)\ll\frac{\nu(P)}{S_P}(g(r)+Mr)
 \ll \frac{g(r)}{K_0}+\frac{\nu(P)}l r .
$$
For nonroot $P$ the last term is at most $g(r)/K_0$ by the monotone ratio. For $P_0$ the same holds for all sufficiently small $r$ since $g(r)/r\to\infty$. This proves (1). Covering the support with sufficiently short intervals gives a lower bound proportional to $K_0$ for its Hausdorff gauge measure. Arbitrary sets in a fine cover can be enclosed in intervals at bounded gauge cost since $g(2r)\asymp g(r)$. Letting $K_0$ grow proves the lemma. $\square$

## Full measure for enlarged grids

Write $q_j$ for any increasing subsequence of convergent denominators, reindexed and ignoring initial repetitions. On each grid of $q_j$ equally spaced points use the same original interval length $l_j\asymp q_j^{-1/p}$, with arbitrary common translation. If
$$
 \sum_j L(q_j^{1/p})=\infty ,
$$
then the enlarged intervals have limsup of full Lebesgue measure.

Indeed let $B_j$ be the enlarged union, of measure $m_j=\min(1,q_j g(l_j))$. By monotonicity and slow variation $q_j g(l_j)\asymp L(q_j^{1/p})$, so $\sum_j m_j=\infty$. On any interval $I$, periodicity gives
$$
 \big||I\cap B_j|-m_j|I|\big|\le 2m_j/q_j
$$
by removing full periods and bounding the remainder by one period's mass and expected mass. Thus for $i<j$ the absolute covariance of the indicators is at most $2m_j q_i/q_j$, using the at most $q_i$ components of $B_i$. Convergent denominators at least double every two steps, so $\sum_{i<j}q_i\ll q_j$. On any finite consecutive range the count of visits has variance at most a constant times its mean. For any fixed starting index, the probability of no visit up to index $J$ tends to zero by Chebyshev's inequality as $J\to\infty$. Intersect over all starting indices. This proof uses no randomness of the translations.

# The local zero-infinity laws

**Theorem.** For irrational $\sigma$ and any nonempty open arc $I$,
$$
 \begin{aligned}
 \mathcal H^g(E_+\cap I)=\infty
   &\quad\Longleftrightarrow\quad S(C)=\infty\ \text{for some }C>0,\\
 \mathcal H^g(E_\infty\cap I)=\infty
   &\quad\Longleftrightarrow\quad S(C)=\infty\ \text{for every }C>0.
 \end{aligned} \tag{2}
$$
In each remaining case the measure is zero. Each infinite conclusion persists if we require
$$
 \ell(\xi)=\limsup_N\frac{\log^+ A_N(\xi)}{\ln R}=\beta ,
$$
and persists for the intersection of countably many such requirements with the same gauge and $p$, provided their respective divergence conditions hold. In particular $s$ and the prescribed first translation sequence may vary from one requirement to the next. Membership is for the same $\xi$, with the witnessing subsequences allowed to differ.

**Proof.** The zero directions follow from Section 1. Write $B=b^{1/(3-2\tau)}$ and choose an index $n$ with $u_n\le C$. For a fixed $k>0$ round $k q_n^{1/p}$ down to the nearest prescribed block, so
$$
 (k/B)q_n^{1/p}<R\le k q_n^{1/p},\qquad
 R|\sigma-m_n/q_n|\le k C^{1/p}.
$$
By the positive rectangle in *Exceptional fixed translations*, there are constants $c_0,c_1,c_2>0$ such that whenever $k C^{1/p}\le c_0$, the correction to $A_N$ is at least $c_1 R^\tau/q_n$ on every arc of radius $c_2/R$ around the translated grid of denominator $q_n$. To see that this is the selected direction, $q_n=O(R^p)$ and the determinant with the primitive step of *Dual sums* is $O(q_n/\sqrt R)=o(1)$, so it vanishes by integrality. The grid centers modulo one are
$$
 (m_n/q_n)\eta_N-\mathcal A_N(m_n/q_n)+j/q_n,\qquad 0\le j<q_n ,
$$
where $\mathcal A_N$ is the exact stationary action denoted by $L$ in *Dual sums*. Thus on these arcs
$$
 \frac{A_N-V}{R^\beta}\ \ge\ c_1(k/B)^p-O(R^{-\beta-1/10000}).
 \tag{3}
$$
For a fixed $k$ the corresponding interval lengths are comparable to $q_n^{-1/p}$. The associated block indices tend to infinity.

If $S(C)=\infty$ for one $C$, choose a sufficiently small fixed $k$ in (3). The enlarged grids have full limsup measure by Section 2. The original grid limsup is contained in $E_+$ by (3). For $E_\infty$ first prescribe an integer $h\ge1$, then choose $k$ so large that $c_1(k/B)^p>2h$, then $C$ sufficiently small that $k C^{1/p}\le c_0$. Divergence for every $C>0$ gives full measure for the enlarged limsup for each $h$. Membership in all the corresponding original limsups forces unbounded excess after normalization. Apply the countable transfer lemma to this list of sequences, combining lists for countably many prescriptions if desired.

Finally membership in either set implies $\ell\ge\beta$, including trivially when $\beta=0$. For each $j\ge1$ the set $\{\ell\ge\beta+1/j\}$ has dimension strictly below $p$ or is empty by the covering bound of *Exceptional fixed translations*, which permits any prescribed first sequence. Such sets have zero $\mathcal H^g$ measure since $g(r)\ll r^p$. Removing them for all $j$ and all the prescriptions preserves the infinite measure. $\square$

For $\beta=0$, $E_+$ is the set where convergence to $V$ fails because the negative deviations tend uniformly to zero. The theorem then includes failures with zero polynomial growth exponent. For positive $\beta$, the logarithmic slope $\ell=\beta$ alone need not force a positive normalized excess, since a subpower factor can tend to zero. The sets in (2) specify the strength of recurrence.

## The exact level without an excess requirement

For irrational $\sigma$ the unconstrained level $\{\ell=\beta\}$, whenever nonempty, has infinite $\mathcal H^g$ measure on every open arc for all the gauges in this paper. For $\beta=0$ this follows from full Lebesgue measure and $g(r)/r\to\infty$. For $0<\beta<\tau$, *Exceptional fixed translations* gives nonemptiness precisely for irrationality exponent $\mu\ge1/p$. In this case choose reduced fractions with denominators $d_j\to\infty$ and errors $e_j$ such that $\ln(1/e_j)/\ln d_j\to\mu$. Set
$$
 Y_j=\min\left(\frac{1}{e_j\ln d_j},
        \ d_j^{1/p}L(d_j^{1/p})^{2/p}/\ln d_j\right)
$$
and round down to blocks. Then $\ln R_j/\ln d_j\to1/p$ by slow variation and $R_j e_j\to0$. As $p<\tau$, the determinant argument again forces the directions. Inner arcs of length $l_j=2c_2/R_j$ give
$A_{N_j}\gg R_j^\tau/d_j=R_j^{\beta+o(1)}$. Moreover
$$
 d_j g(l_j)\gg d_j R_j^{-p} L(d_j^{1/p})
   \ge (\ln d_j)^p/L(d_j^{1/p})\longrightarrow\infty ,
$$
up to a fixed factor, since $R_j/(2c_2)\le d_j^{1/p}$ eventually. The enlarged grids cover the whole circle eventually. The transfer lemma and removal of the higher levels prove the assertion. Thus the gauge conclusions for the unconstrained level and for the sets in (2) can differ.

# Critical powers and logarithmic refinements

For $L=1$, (2) gives infinite local $\mathcal H^p$ measure for $E_+$ exactly when $\liminf_n u_n<\infty$, and for $E_\infty$ exactly when $\liminf_n u_n=0$. Otherwise the corresponding set is empty, by the necessary condition in Section 1. Any logarithmic thinning $L(x)=(\ln x)^{-\alpha}$ with $\alpha>0$ instead gives zero for both sets. In fact
$$
 \frac{q_n^{1/p-1}}{q_{n+1}+q_n}<u_n^{1/p}
       <\frac{q_n^{1/p-1}}{q_{n+1}}
$$
by the convergent bounds. Along the indices qualifying for any fixed $C$, the next denominator is therefore at least a fixed positive multiple of $q_n^{1/p-1}$ for large $n$. Since $1/p-1>1$, the logarithms grow at least geometrically along this subsequence.

For $L(x)=(\ln\ln x)^{-\alpha}$, $\alpha>0$, the series in (2) are equivalent for convergence to sums of $(\ln\ln q_n)^{-\alpha}$ over the same indices. They converge for $\alpha>1$ by the preceding geometric growth. The following examples show sharpness and different borderlines for the two sets. They are constructions of abstract irrational slopes for the arithmetic criteria, with no assertion that either optimizer realizes them.

Put $a=1/p-1$. After a finite prefix prescribe continued fraction partial quotients
$$
 a_{n+1}=\lfloor q_n^{a-1} f_n\rfloor,\qquad 1\le f_n\le n .
$$
Then $q_{n+1}\sim q_n^a f_n$ and $u_n\sim f_n^{-p}$. Also $\ln\ln q_n=n\ln a+O(1)$. The recurrence for $\ln q_n$ is multiplication by $a$ plus $O(\ln n)$, giving an upper bound $O(a^n)$ by summation, and $\ln q_{n+1}\ge a\ln q_n-\ln 2$ gives the matching lower bound after a sufficiently large prefix. Thus all these examples have irrationality exponent $1/p$ by the convergent bounds and Legendre's theorem.

* With $f_n=n$, both sets have infinite local gauge measure exactly for $0<\alpha\le1$ among the iterated logarithmic gauges.
* With $f_n=1$, $E_+$ has the same transition while $E_\infty$ is empty.
* For any $0<\theta<1$, use $f_n=n$ on indices $n=\lfloor j^{1/\theta}\rfloor$ and one otherwise. The $E_+$ transition is still at one. For every sufficiently small fixed $C$ the qualifying tail for $E_\infty$ consists precisely of the sparse indices, giving the series $\sum_j j^{-\alpha/\theta}$ up to constant factors. Thus $E_\infty$ has infinite local measure precisely for $0<\alpha\le\theta$ in this family of gauges. Taking powers of two instead as the sparse indices gives zero for every $\alpha>0$ while the unthinned $\mathcal H^p$ measure remains locally infinite.

For the third example with $\theta<\alpha\le1$, the difference $E_+\setminus E_\infty$ has infinite local gauge measure, even on $\ell=\beta$. This follows by removing the null set from the infinite one.

# Rational slopes, original shifts and reproducibility

For rational slope the denominator is eventually fixed, as in *Exceptional fixed translations*. For each positive excess threshold $h R^\beta$ only a bounded number of arcs of radius $O_h(R^{-1+2p})$ is needed per block. These have summable $g$ cost since $g(r)\ll r^p$, $p>0$ and $R$ grows geometrically. Thus both sets have zero measure for all the present gauges. This does not prove emptiness.

The zero shifts of the original recursion have lower limit $V$ for $A_N$ in both arithmetic cases by *Exceptional fixed translations*. The absolute vanishing error in *Dual sums* makes the same normalized excess tests valid there as for the phase model evaluated at zero. Neither zero nor infinite Hausdorff gauge measure for a translation set decides membership of that particular point. The criteria do not identify the arithmetic type of the actual optimizers or require equidistribution on the prescribed orbit. The case $p=0$ is outside this gauge theorem.

With Python 3.10 or later and assertions enabled, run

    python3 verify_exceptional_translations.py |
        diff - exceptional-translations-checks.txt
    python3 verify_translation_gauges.py | diff - translation-gauges-checks.txt

The new checker verifies the exponent cancellation for the block cover, tests the periodic discrepancy and covariance bounds on 702 rational grids, and checks nine synthetic continued fraction steps. These are arithmetic checks. The full measure and intersection statements follow from the proofs above.

The outer scale is sampled logarithmically inside each block. Only the exceptional sets vary the second translation, with a single value reused across blocks. The local symbols $\tau,\beta$ and the denominator $d$ are independent of the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
