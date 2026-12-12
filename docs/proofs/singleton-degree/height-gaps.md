# Two gaps in one limiting profile

Use *Simultaneous height spectrum for one translation sequence*. Fix $b=2,4$, $0\le\beta<\tau\le1/54$, $p=\tau-\beta$, $s>0$, irrational $\sigma$, one prescribed first sequence $\eta$ and a gauge $g(r)=r^pL(1/r)$ as there. Assume divergence of the continued fraction sums at every positive cutoff. We say a positive height is suppressed if its exact level set $E_\eta$ has less than infinite Hausdorff $g$-measure on some nonempty open arc. Write
$$
 \lambda=b^{1/(3-2\tau)},\qquad \alpha=1-2p,\qquad r=\lambda^{-\alpha}.
$$
Here $r$ denotes the contraction factor, independent of the radius argument of the gauge.

**Lemma.** Given two suppressed heights $h<H$, there exist open bounded intervals $I_h,I_H$ around them with closures in $(0,\infty)$, a scale $T_0>0$ and a subset $\mathcal N\subset\mathbb Z$ containing zero, with real centers $y_n$ for $n\in\mathcal N$, such that
$$
 F(y)=\sup_{n\in\mathcal N} T_n^p J(0,T_n(y-y_n)),\qquad
 T_n=T_0\lambda^n ,
$$
satisfies $|\{y:F(y)\in I_h\cup I_H\}|=0$ on the real line. The set $\{F>H\}$ contains a nonempty interval and every positive superlevel has finite length.

**Proof.** By the proof of the preceding paper, the support of the weighted vague limit $\mu$ consists entirely of heights of infinite local measure. Choose disjoint windows around the suppressed heights whose compact closures miss that support. On the divergent subsequence with $u_Q=Q|\sigma-m/Q|^p\to0$ used there, the weighted averages of $\nu_Q(\overline I_h\cup\overline I_H)$ tend to zero along the extraction of $\mu$, by the compact-set inequality. Here $\nu_Q$ is the unnormalized distribution of the grouped maximum $M_Q$ in one scaled period. Nonnegativity and divergence of the weights let us select individual increasing denominators with this quantity tending to zero for both windows together.

Write $l_Q=Q^{-1/p}$ and $U=u_Q^{-1/p}$. Each block selecting $m/Q$ in band gives a translated copy of $T^p J(z,T y)$ in the scaled coordinate $y=\xi/l_Q$, with $T=R l_Q$, $|z|=DT/U$ and period $1/(Q l_Q)\to\infty$. The center includes the exact stationary action and the prescribed first translation. Anchor the coordinate by moving one center to zero: take the block with $T\in[A,\lambda A)$, where $A$ is fixed with $A^pJ(0,0)>\sup I_H$. This block is selected eventually by the determinant argument in *Worst-case gauge law*. For each fixed integer $n$ the block $n$ steps from it also exists and is selected eventually since its scale stays bounded above and away from zero and $U\to\infty$.

Pass to a diagonal subsequence on which the anchor scale tends to $T_0\in[A,\lambda A]$ and the centers relative to the anchor, represented in the symmetric period, converge in the extended real line for each $n$. Retain exactly the finite limits as $\mathcal N$, so $0\in\mathcal N$ and $y_0=0$. On every compact interval the individual profiles at each fixed index converge uniformly to the displayed copies or to zero for escaping centers. Indeed the section parameters tend to zero, the rectangle formula gives joint continuity, and at diverging distance even the nearer periodic copy tends uniformly to zero by decay.

For any fixed positive cutoff $a$, all sufficiently negative indices are below $a$ by boundedness of $J$. The union above $a$ for indices $n>N$ has length $O_a(r^N)$ per period uniformly in the denominators by the tail lemma. This also holds on the line for the limiting copies by geometric summation. It follows that the grouped maxima converge in measure on each compact interval to $F$: discard the two tails with cutoff smaller than any given error tolerance, use uniform convergence on the finite middle range, then send $N$ to infinity. In particular $F$ is finite almost everywhere and has finite superlevel lengths at positive thresholds. On a further subsequence there is almost everywhere convergence on the line. Fatou's lemma for the open windows on each compact interval gives their null preimages since that interval eventually fits within one period. The anchor alone exceeds $H$ in a neighborhood of zero, proving the assertion. $\square$

# Finite interval structure at a missing window

For clarity the exact level here is
$$
 E_\eta(t)=\left\{\xi:\limsup_N
 \frac{R^3\Pr(X_{\eta_N,\xi}\le L_b+s/R)-c_b s^3}{R^\beta}=t\right\},
 \qquad R=(\lambda_0 b^N)^{1/(3-2\tau)} .
$$
The probability is for the translated phase model, sampling the outer scale logarithmically in its block. The first sequence $\eta$ is the same for all heights and $\xi$ is fixed across blocks. The divergence hypothesis in Section 1 is
$$
 \sum_{Q:\,u_Q\le C} L(Q^{1/p})=\infty\qquad (C>0)
 \tag{1}
$$
over convergent denominators, with the gauge factor of *Simultaneous height spectrum*.

For the limiting function write $f_n(y)=T_n^p J(0,T_n(y-y_n))$ and $D_t=\{F>t\}$. Each $f_n$ is continuous and its strict superlevel at any fixed $t>0$ is empty or one bounded open interval by *Worst-case gauge law*. For all sufficiently large retained $n$ it is nonempty. Write $a_n(t),b_n(t)$ for the left and right endpoints when present. By (1) of that paper, for a fixed $t>0$,
$$
 a_n(t)=y_n-P t^{-2}r^n+o(r^n),\qquad
 b_n(t)=y_n+o(r^n),\qquad P=A(0)^2 T_0^{-\alpha}>0 ,
 \tag{2}
$$
as $n\to\infty$ through retained indices. Here $A(0)$ is the central section area times $\omega(u_b)\sqrt{2/K}$ in the notation of the rectangle integral. Indeed the error is $O(T_n^{-1})=o(r^n)$ since $p>0$. The two errors are independent of the centers.

**Lemma.** If $t$ belongs to an open interval $I\subset(0,\infty)$ with $|F^{-1}(I)|=0$, then $D_t$ agrees up to a null set with a finite union of bounded intervals.

**Proof.** Choose $a<t$ in $I$. The sets $D_a$ and $D_t$ agree almost everywhere. Truncate to
$$
 D_t^{(N)}=\bigcup_{n\in\mathcal N,\ n\le N}\{f_n>t\}.
$$
This has $O_t(N+1)$ component intervals for large $N$ because all sufficiently negative indices are inactive. Its difference from $D_t$ has length $O_t(r^N)$ by geometric summation.

Each component begins at $a_n(t)$ for some $n\le N$. A segment of length $\delta r^N$ immediately to its left belongs to $D_a$ up to endpoints, for a fixed $\delta>0$. Indeed, (2) gives
$$
 a_n(t)-a_n(a)=\big(P(a^{-2}-t^{-2})+o(1)\big)r^n
$$
for large $n$, and strict increase on the rising branch gives a positive difference for each of the finitely many earlier active copies. For every preceding gap of length at least $\delta r^N$, including the first unbounded gap, such a segment lies outside $D_t^{(N)}$. The segments are disjoint and belong almost everywhere to $D_t$. Their combined length is at most the omitted tail length, which bounds their number independently of $N$.

Fill all shorter internal gaps. This changes length by $O_t((N+1)r^N)=o(1)$ and leaves a uniformly bounded number of intervals. Along a subsequence with constant interval count the ordered endpoints converge in the extended real line. Off the finite limiting endpoints their indicators converge locally almost everywhere to those of the limiting union, ignoring intervals escaping to infinity or collapsing to a point. Since the symmetric difference with $D_t$ tends to zero in measure, this union agrees with $D_t$ almost everywhere. Its finite length rules out unbounded component intervals. $\square$

## Accumulation at both extreme endpoints

Take $t\in I_h$ and $v\in I_H$ with $t<v$ and both below the peak of the anchor. Choose $t'>t$ still in $I_h$. Let $L_0<R_0$ be the leftmost and rightmost endpoints of the finite interval representative of $D_t$, deleting zero-length intervals. These exist since the anchor exceeds $v$. As $D_t$ is open, it cannot contain any point outside $[L_0,R_0]$ or either extreme endpoint. In particular $f_n(L_0),f_n(R_0)\le t$ for every retained index.

On the inside of each extreme endpoint, $F>t'$ almost everywhere in a one-sided neighborhood since $D_t$ and $D_{t'}$ agree almost everywhere. For any fixed integer cutoff, none of the copies up to that cutoff can exceed $t'$ sufficiently close to either endpoint: only finitely many can reach the level and each is continuous. Consequently for each endpoint $E\in\{L_0,R_0\}$ we can choose $n_j\to\infty$ and $x_j\to E$ with $f_{n_j}(x_j)>t'$. By (2), $y_{n_j}\to E$. Moreover $f_{n_j}(y_{n_j})=T_{n_j}^pJ(0,0)\to\infty$.

It follows that the open set $D_v$ has points arbitrarily close to both extreme endpoints of $D_t$ and is contained in $D_t$. Each such point gives positive length in every neighborhood containing it. By the finite interval lemma at $v$, the representative of $D_v$ must therefore have the same extreme endpoints. In particular there is $\rho>0$ such that
$$
 |(L_0,L_0+\rho)\setminus D_v|=0 .
 \tag{3}
$$
We will also use the sequence of indices whose centers approach $R_0$. Their $v$-intervals eventually miss $(L_0,L_0+\rho)$ after decreasing $\rho$ if necessary.

# Comparing the scales available at the left edge

**Theorem.** Under (1), for any one prescribed first sequence and any two suppressed heights $0<h<H$,
$$
 \boxed{\frac Hh<\sqrt{1+\frac{r^2}{1-r}}},\qquad
 r=b^{-(1-2p)/(3-2\tau)} .
 \tag{4}
$$
This gives a strict improvement on the proposed $\sqrt{1+1/(1-r)}$ and also on $1/\sqrt{1-r}$.

**Proof.** Use the common limit of Section 1. In Section 2 choose $t<h$ and $v>H$ in the interiors of their respective windows. Set
$$
 B=P(t^{-2}-v^{-2})>0,\qquad C=P v^{-2}.
$$
Since no $t$-interval can begin to the left of $L_0$, subtraction of the left endpoints in (2) shows that for all large retained $n$
$$
 a_n(v)-L_0\ge(B+o(1))r^n,\qquad
 b_n(v)-a_n(v)=(C+o(1))r^n .
 \tag{5}
$$
For any of the earlier active $v$-intervals the distance from $L_0$ is strictly positive by continuity and $f_n(L_0)\le t<v$.

Fix $0<\epsilon<B$ and take arbitrarily large indices $N$ whose centers approach $R_0$, as supplied by Section 2. Consider
$$
 J_N=(L_0,L_0+(B-\epsilon)r^{N-1}).
$$
This interval lies within (3) eventually. No copy with $n\le N-1$ can exceed $v$ in it: use the first bound in (5) with error smaller than $\epsilon$ and $r^n\ge r^{N-1}$, then exclude the finitely many earlier active copies by their positive distances. The copy at $N$ also misses $J_N$ because it approaches the other endpoint. Thus almost all of $J_N$ must be covered by indices at least $N+1$. Even allowing every integer from there on, the sum of the available lengths is at most
$$
 (C+\epsilon)\sum_{n=N+1}^\infty r^n
       =(C+\epsilon)\frac{r^{N+1}}{1-r}
$$
for large $N$. Divide the resulting inequality by $r^{N-1}$ and let $\epsilon\downarrow0$. This gives $B/C\le r^2/(1-r)$, or $(v/t)^2\le1+r^2/(1-r)$. Since $H/h<v/t$, (4) follows. $\square$

If the suppressed set is nonempty, it therefore has positive infimum $a$ and finite supremum $b_*$ with $b_*/a\le\sqrt{1+r^2/(1-r)}$. Indeed fix one member to bound the entire set away from zero and infinity, then take the two extrema by limits. If it is empty every height survives. In particular for each sequence all sufficiently small and all sufficiently large positive heights have infinite local gauge measure. The location of a possible interval of suppression may depend on the sequence.
