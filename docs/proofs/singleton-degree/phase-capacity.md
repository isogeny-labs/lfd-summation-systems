# Localizing the necessary inequality in phase

Use *Sharp order of suppressed interval widths*, abbreviated *Widths*, with $b=2,4$, $s>0$, irrational $\sigma$, $0<p=\tau-\beta\le\tau\le1/54$, $g(r)=r^p L(1/r)$ as there and fixed $h>0$. Assume both (3) and (7) of *Widths*. With $l_Q=Q^{-1/p}$, $w_Q=L(1/l_Q)$, $U=l_Q/|\sigma-m/Q|$, $\alpha=1-2p$ and $d_Q=l_Q\min(1,U^{-\alpha})$, these read
$$
 \sum_{Q:\,U^{-p}\le a}w_Q=\infty\quad(a>0),\qquad
 \sum_{Q\in\mathcal A} Qg(d_Q)<\infty,\qquad
 \mathcal A=\{Q:P_Q>h/2\}.
 \tag{1}
$$
All sums are over convergent denominators. The peak $P_Q$ of the grouped maximum $M_Q$ is independent of placements. Put $\ell=(\ln b)/(3-2\tau)$, $T_h=(h/m_0)^{1/p}$ and define
$$
 t_Q=\frac{\ln(Rl_Q/T_h)}{\ell}\pmod1,\qquad
 R=(\lambda_0 b^N)^{1/(3-2\tau)}.
$$
This class is independent of $N$. Let $\mathcal K$ be the set of phases $t$ in the circle such that for every open neighborhood $V$ of $t$,
$$
 \sum_{Q\in\mathcal A:\,t_Q\in V}w_Q=\infty .
$$

**Lemma.** The set $\mathcal K$ is compact and nonempty. Any closed subset of its complement has finite weight on $\mathcal A$. At every $t\in\mathcal K$ there is a subsequence in $\mathcal A$ with $t_Q\to t$, $U\to\infty$ and divergent total weight.

**Proof.** For $Q,U$ sufficiently large the peak exceeds $h/2$. Indeed choose a large fixed $B$ with $B^p J(0,0)>h$ and take a scale $T=Rl_Q\in[B,e^\ell B)$. The determinant argument in *Worst-case gauge law* gives selection for this convergent and the section parameter has magnitude $DT/U\to0$. Thus the first condition in (1) gives infinite weight on $\mathcal A$. Its subfamily with $U\le A$ for any fixed $A$ has finite weight by the second condition, since $d_Q\asymp_A l_Q$ and $Qg(l_Q)=w_Q$. The complement of $\mathcal K$ is open and any compact subset of it has a finite cover by neighborhoods of finite weight. This proves the first two claims. For the third concatenate increasing finite groups each of weight at least one, at stage $j$ requiring $U>j$ and phase distance less than $1/j$. $\square$

## The scalar roots

For $x_j=(j+t)\ell$ with $0\le t\le1$, put $F_p(x)=W_0(px)/(k(0)\sqrt p)$ for $p>0$ and $F_0(x)=\sqrt{x_+}$. Define $D_p(\ell,t)$ by the equality
$$
 \max_{j\ge0} e^{-x_j}F_p(x_j)=
 \sum_{j\ge0} e^{-x_j}F_p(x_j-D_p(\ell,t)).
 \tag{2}
$$
The endpoints $t=0,1$ agree since $F_p$ vanishes for nonpositive arguments. For $p\in[0,1/54]$ and $\ell\in I_b$ the root is positive, unique and jointly continuous. Indeed the right side at argument zero strictly exceeds the left side and decreases strictly to zero by strict increase of $F_p$ on the positive axis. The estimate (1) of *Widths* bounds the summands for every nonnegative argument by a constant times $e^{-26x_j/27}\sqrt{x_j}$. The same estimate and the expansion there give continuity at $p=0$ locally uniformly in $x$. Thus the sum and maximum are continuous, and the strict inequalities on either side of the root persist under perturbation. In particular $D_p\to D_0$ uniformly on the compact parameter range.

**Upper bound.** If a single first sequence suppresses all heights in $(h,h e^{pd})$, then
$$
 d\le\min_{t\in\mathcal K} D_p(\ell,t).
 \tag{3}
$$
Fix any phase in $\mathcal K$ and apply the weighted vague limit argument of *Simultaneous height spectrum* to the subsequence supplied by the lemma. That argument only needs $U\to\infty$ and divergent total weight, and its support consists of surviving heights for this sequence. Hence the proof of (4) of *Widths* applies with this limiting phase. Even if representatives approach opposite ends of $[0,1]$, either limit gives the same inequality. It says the right side of (2) at $d$ dominates the left side. Strict decrease gives the claim for this phase and then for their minimum. $\square$

# Covering the margins with later intervals

Write $\ell_b^-=(\ln b)/3$, $\ell_b^+=27(\ln b)/80$, $I_b=[\ell_b^-,\ell_b^+]$. The root bounds of *Widths* and uniform convergence give, for sufficiently small $p$,
$$
 D_p(\ell,t)<B_b,\qquad B_2=2.22,\quad B_4=1.59 .
$$
For $0\le d\le B_b$ put $v=h e^{pd}$ and $T_v=(v/m_0)^{1/p}$. For a profile $T^p J(z,T y)$ write $X=\ln(T/T_v)$. Call the closed superlevel intervals at $v,h$ respectively inner and outer. When the inner interval is nonempty, its left and right margins are the two lengths by which the outer interval extends it. Set
$$
 q(z)=\ln(m(z)/m_0),\qquad
 L(T,z)=T^{-1}W_z(pX+q(z)).
$$
This is the inner length, with zero also allowed for an empty interval. The outer length is given by adding $pd$ to the argument of $W_z$.

**Margin lemma.** For sufficiently small $p>0$, for every $\epsilon>0$ there is a $\zeta>0$ such that if $X\ge\epsilon$ and $|z_j|\le\zeta$ for $0\le j\le12$, then all thirteen inner intervals at $T_j=T e^{j\ell}$ have positive length. Each margin at $(T,z_0)$ is strictly smaller than **both** sums
$$
 \sum_{j\in P} L(T_j,z_j),\qquad
 P=\{1,3,\ldots,11\}\ \text{or}\ \{2,4,\ldots,12\}.
 \tag{4}
$$
Smallness of $p$ depends only on the fixed geometry. The neighborhood size $\zeta$ may depend on $p,\epsilon$.

**Proof.** First take all sections central and allow $X=0$, with the peak counted as a point. Suppose there are failures along $p\downarrow0$. If $X$ stays bounded along a subsequence, multiply all lengths by $T/(k(0)\sqrt p)$. By the two separate endpoint expansions in Section 1 of *Widths*, each scaled margin is
$$
 \tfrac12(\sqrt{X+d}-\sqrt X)+o(1)\le \sqrt{B_b}/2+o(1).
$$
The scaled sum for either parity is
$$
 \sum_{j\in P} e^{-j\ell}\sqrt{X+j\ell}+o(1)
 \ \ge\ \sum_{j\in P} e^{-j\ell_b^+}\sqrt{j\ell_b^-}+o(1).
$$
For base two each last sum without its error exceeds $1.54$ and for base four each exceeds $0.75$. The integer checks below certify these inequalities. Both bounds strictly exceed $\sqrt{B_b}/2$ for the corresponding base.

Otherwise pass to $X\to\infty$. The ratio of outer to inner length tends to one. In fact the arguments of $W_0$ are $pX+pd$ and $pX$ with difference tending to zero and ratio tending to one. For $pX$ tending to zero, a finite positive limit or infinity use respectively the square root expansion, continuity or exponential asymptotic of *Widths*, passing to subsequences as needed. Each margin is at most the excess of the lengths. Each parity sum is at least $e^{-2\ell_b^+}$ times the inner length by monotonicity of $W_0$ and its first contributing term. This excludes all central failures for sufficiently small $p$.

Now fix such a $p$ and $\epsilon>0$, taking $p$ also small enough that
$$
 e^{2pB_b}-1<e^{-2\ell_b^+}.
$$
Take $|q(z_j)|<p\epsilon/2$ to guarantee positive lengths. If failures persist as all sections tend to zero with $X\ge\epsilon$, bounded $X$ gives a contradiction by compactness in $(X,\ell,d)$ and continuity of the endpoints after multiplying lengths by $T$. If $X\to\infty$, take limits $\ell\to\ell_*$ and $d\to d_*$. By the uniform tail formula of *Widths*, the outer to inner ratio at the first copy tends to $e^{2pd_*}$, while the ratios of the next two inner lengths to the first tend to $e^{-\alpha j\ell_*}$ for $j=1,2$. The section coefficients converge to the same positive value. The displayed strict bound again excludes failure. $\square$

# Attaining the maximal open interval

For first shifts $\eta=(\eta_N)$ and a fixed second shift $\xi$ let $E_\eta(w)$ be the exact level set in $\xi$ at limsup $w$ of
$$
 R^{-\beta}\big(R^3\Pr(X_{\eta_N,\xi}\le L_b+s/R)-c_b s^3\big)
$$
in the logarithmically sampled translated model. A height is suppressed when its exact level set has finite Hausdorff $g$-measure on some nonempty open arc. For positive heights the limsup can be taken over the grouped maxima $M_Q$ by *Simultaneous height spectrum*.

**Theorem.** Assume (1). For all sufficiently small $p>0$ the greatest $d\ge0$ for which some one sequence suppresses all of $(h,h e^{pd})$ is
$$
 d_*=\min_{t\in\mathcal K}D_p(\ell,t)
     =\min_{t\in\mathcal K}D_0(\ell,t)+o(1)\qquad(p\downarrow0).
 \tag{5}
$$
The error is uniform even if the nonempty phase set varies with the parameters. One sequence makes the union of all the exact level sets in this maximal open interval $g$-null. For **every** sequence suppressing that interval, both endpoints have infinite local $g$-measure in every nonempty open arc.

The upper bound and the uniform limit follow from Section 1, since the error of the minima is bounded by the uniform error of the functions. We prove the remaining assertions.

## Retaining enough inner length

First fix $0<d<d_*$ and again set $v=h e^{pd}$. Work in one period of length $1/(Q l_Q)$ in the coordinate $\xi/l_Q$. The individual corrections are translated profiles $T^pJ(z,T y)$ with $T=Rl_Q$ and $|z|=DT/U$. By *Worst-case gauge law*, for $T$ bounded below and $T\le C_{\rm band}U$ every scale of the progression is selected for this fraction once $Q$ is sufficiently large. The center includes the exact action and can be placed anywhere within the period by choosing $\eta_N$, since $m\eta_N$ can attain any residue modulo one for $m\ne0$. Different blocks can be placed independently and each belongs to only one group.

For any phase $t$ write $S(t),A(t)$ for the sum of the central inner lengths at $v$ and the maximum of the central outer lengths at $h$ respectively, on the full progression $T=T_h e^{(j+t)\ell}$, $j\in\mathbb Z$. Up to the common factor $k(0)\sqrt p/T_h$ these are the right side of (2) evaluated at $d$ and the left side of (2). Thus $S(t)-A(t)>0$ on $\mathcal K$. By continuity and compactness choose an open neighborhood $V$ of $\mathcal K$ and $\gamma>0$ with $S(t)-A(t)>4\gamma$ throughout $V$.

Retain inner intervals exactly for scales
$$
 X=\ln(T/T_v)\ge\epsilon,\qquad T\le\delta U .
 \tag{6}
$$
Choose $0<\epsilon<\ell_b^-$ so small that the central inner sum loses less than $\gamma$ by omitting $X<\epsilon$. At most one term with $0<X<\epsilon$ is lost, and $W_0(pX)\to0$ as $X\downarrow0$. Next choose $0<\delta<C_{\rm band}$ with $D\delta\le\zeta$ from the margin lemma. All retained inner lengths are positive, including those at the end of the list, by the small bound on $|q(z)|$ in that proof.

For $t_Q\in V$ and $Q,U$ sufficiently large the sum of the actual retained inner lengths exceeds the largest actual outer length. To see this, all nonempty outer intervals require a fixed positive lower bound on $T$ by boundedness of $J$. Their lengths are $O_h(T^{-\alpha})$ by decay, uniformly even for degenerating sections. Hence the sum for $T>M$ is less than $\gamma$ for $M$ sufficiently large, both for the central and actual lists. On the remaining compact range the section parameters tend uniformly to zero and all scales are selected, with $M\le\delta U$. The number of scales is bounded and length is continuous even at a peak. Thus the discrepancies on this range for the retained sum and for the outer maximum can each be made less than $\gamma/2$, comparing at the very same scales. The retained sum is at least $S(t_Q)-5\gamma/2$ and the outer maximum is at most $A(t_Q)+3\gamma/2$. This proves the strict comparison, including when a scale lies at the cutoff in (6).

## Placing all the copies

Concatenate the retained inner intervals in increasing order of $T$, adding the second one to the right of the first, the third to the left and alternating thereafter. Closed intervals touch at the endpoints. Their union $I$ is one interval of length equal to the retained sum. For any retained copy with at least twelve successors, all successors of odd step difference through eleven extend one end of the union, and all those of even step difference through twelve extend the other. Its distances to the final two ends of $I$, measured from its respective inner endpoints, are therefore at least the two sums (4) in some order. Its whole outer interval lies in $I$.

For large $U$ there are more than twelve retained copies. The final twelve scales are bounded below by $\delta U e^{-12\ell}$, so their outer intervals can extend past either end of $I$ by at most $O(U^{-\alpha})$. Place every unused copy with a nonempty outer interval so that this interval is contained in $I$, possible by the strict length comparison. This includes tiny inner intervals and all late sections. The entire arrangement above height $h$ fits within one period for large $Q$ by the uniform geometric length bound and growth of the period. On $I$ the maximum is at least $v$. Thus
$$
 \{h<M_Q<v\}
 \quad\text{is covered by at most two intervals of scaled length }
 O(U^{-\alpha})\text{ per period}.
 \tag{7}
$$
The constants and the required lower bounds on $Q,U$ may depend on the strict choice of $d$.

## Summable covers and one sequence at equality

In the original circle (7) costs $O(Qg(d_Q))$ by slow variation, taking the lower cutoff on $U$ above one. Only $Q\in\mathcal A$ can contribute. By Section 1 the remaining denominators in $\mathcal A$, with $t_Q\notin V$ or bounded $U$, have finite total $w_Q$ weight. For them use arbitrary placements. Indeed all outer intervals together cost $O(w_Q)$ per such denominator even if $U$ is large. For each scale $T\ge c_h>0$ their cost is at most
$$
 Qg(C_h l_Q T^{-\alpha})\ll w_Q T^{-\alpha p}.
$$
Here $L$ is eventually nonincreasing and slowly varying, so its value at $T^\alpha/(C_h l_Q)$ is bounded by a constant times $L(1/l_Q)$ uniformly. Sum over geometric $T$. We have thus obtained, for each strict $d$, placements and a summable family of covers of $\{h<M_Q<h e^{pd}\}$ for all sufficiently large $Q$, with diameters tending to zero.

Choose $0<d_i\uparrow d_*$ strictly from below. For each $i$ take an increasing threshold $Q_i$ so that the covers for $d_i$ on $Q\ge Q_i$ have total cost below $2^{-i}$ and diameters below $1/i$. On $Q_i\le Q<Q_{i+1}$ use precisely the placements for $d_i$. These choices are compatible because the block selection is independent of the translations and a block cannot belong to two denominators. Choose remaining shifts arbitrarily. If the limsup is anywhere strictly between $h$ and $h e^{p d_*}$, the grouped maximum exceeds $h$ infinitely often and is eventually below the moving upper level, since the latter tends to a strictly larger value than the limsup. All such points lie in the limsup of the chosen covers. Their union is $g$-null by summability. This proves attainment for the open interval, without requiring uniform cover constants as $d\uparrow d_*$.

## Why neither boundary can also be suppressed

Fix any sequence suppressing that open interval and use the divergent subsequence at a minimizing phase $t_*$ from Section 1. Write $H=h e^{pd_*}$. The support of the weighted vague limit there misses $(h,H)$. For any $0<a<A$ with $(a,A)$ disjoint from this support, the comparison of *Widths*, Section 2, on this same subsequence gives
$$
 \max_{j\in\mathbb Z} \frac{W_0(p\ln(T_j/T_h)-\ln(a/h))}{T_j}
 \le
 \sum_{j\in\mathbb Z} \frac{W_0(p\ln(T_j/T_h)-\ln(A/h))}{T_j},
 \quad T_j=T_h e^{(j+t_*)\ell}.
 \tag{8}
$$
Indeed the mass on every compact subinterval of $(a,A)$ tends to zero along a further extraction as in *Widths*. The phase is already fixed in the limit. We keep all integer indices to allow $a<h$. At $(a,A)=(h,H)$ equality holds by (2). If $h$ were missing from the support, closedness would allow a smaller $a$ with $A=H$ unchanged. The positive maximizing term on the left would strictly increase. If $H$ were missing from the support, one could increase $A$ with $a=h$ unchanged, strictly decreasing the sum on the right. Both contradict (8). Thus both endpoints belong to the support and have the asserted infinite local measure by *Simultaneous height spectrum*. $\square$

# Arithmetic examples and scope

The phase minimum can equal a single prescribed root in an abstract continued fraction example. More strongly, one growth construction suffices to approach the largest scalar constant for each base along a sequence of exponents. We describe implications of arithmetic hypotheses only.

Take $L=1$ and suppose that the convergent denominators eventually satisfy
$$
 Q'\ge Q^{Q+1},\qquad \operatorname{dist}(\ln Q,\mathbb Z)\to0,
 \tag{9}
$$
where $Q'$ is the successor of $Q$. These properties are possible for an abstract irrational. Given the current and previous denominators $Q,Q_-$, choose a large integer $k$ with $e^k>2Q^{Q+1}$ and take the next partial quotient to be the nearest integer to $(e^k-Q_-)/Q$. Then $|Q'-e^k|\le Q/2$, so $\ln Q'-k\to0$ and the growth inequality holds. As in *Widths*, $U>Q'Q^{1-1/p}$ gives both tests (1) for each fixed $p$ in range, with all late denominators in $\mathcal A$.

For an integer $n$ choose $p=1/(n\ell)$ whenever this is admissible. Since
$$
 t_Q=\log_b\lambda_0-n\ln(h/m_0)-n\ln Q\pmod1,
$$
the phase set consists of the single class $\log_b\lambda_0-n\ln(h/m_0)$. Here the denominator limit precedes any variation of $n$. By choosing $h$ this class can be any phase. To keep one $h$ as $n$ varies, fix $\ln(h/m_0)$ irrational. Take a maximizing pair $(\ell_*,t_*)$ for $D_0$ on $I_b$ times the circle, and let $\tau_*$ correspond to $\ell_*$. For large $n$ take $\tau_n=\max(\tau_*,n^{-1/2})$, $\ell_n=(\ln b)/(3-2\tau_n)$ and $p_n=1/(n\ell_n)$. Then $p_n\le\tau_n\le1/54$ eventually and $\ell_n\to\ell_*$. With fixed $\lambda_0$, the singleton phases approach $t_*$ on a subsequence by density of irrational rotations in $n$. Thus by (5) the optimal normalized widths tend along this subsequence to the scalar maximum in *Widths*, conditionally on (9). The section geometry and $m_0$ are fixed here. This density concerns a freely chosen sequence of exponents. It is unrelated to equidistribution of any admissible block orbit.

We do not know that either actual optimizer has this arithmetic type. The formula concerns an entire interval and allows the optimizing first shifts to depend on the parameters. For two individual suppressed heights without the intervening gap, see *A universal ratio bound for suppressed heights*. Under the divergence in (1), independent uniform first shifts almost surely have no suppressed heights by *Exact positive heights*. For the original recursion the shifts are both zero. The vanishing error in *Dual sums* transfers the limsup at that pair, and the present assertions about sets of second shifts do not settle its membership.

## Reproducibility

With Python 3.10 or later and assertions enabled, run

    python3 verify_interval_width.py | diff - interval-width-checks.txt
    python3 verify_phase_capacity.py | diff - phase-capacity-checks.txt

The first comparison certifies the bounds on $D_0$ used to choose $B_b$. The second bounds $e^{-\ell_b^+}=b^{-27/80}$ by integer powers and uses six positive terms of the series for $2\operatorname{arctanh}(1/3)$ as a lower bound on $\ln2$. Integer square roots give lower bounds for the two parity sums at each base. It also checks the tail inequality and 7,656 pairs of margins on finite alternating arrangements. The compactness, measure and limiting placement arguments rely on the proofs above. The smallness threshold for $p$ is existential.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ and the approximation parameter $U$ are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
