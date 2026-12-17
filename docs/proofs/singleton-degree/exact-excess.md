# Peaks grouped by convergent denominator

Use *Finite positive excess for fixed translations* with irrational $\sigma$, $b=2,4$, $\Lambda=\lambda_0 b^N$, $0<\tau\le1/54$, $R=\Lambda^{1/(3-2\tau)}$, $s>0$, $0\le\beta<\tau$, $p=\tau-\beta$. Write
$$
 Y_N(\xi)=\frac{R^3\Pr_U(X_{\eta_N,\xi}(U)\le L_b+s/R)-c_b s^3}{R^\beta}
$$
for the translated phase model with first translation sequence $\eta_N$ and fixed second translation $\xi$. Here $U$ has logarithmic density in the block. Select the primitive direction of *Dual sums* on each block independently of both shifts. For $a=m/d$ inside the band $R|a-\sigma|\le C$ define
$$
 \begin{aligned}
 z_N&=DR(a-\sigma),\qquad
 t_N(\xi)=\frac R d\langle d(\mathcal A_N(a)+\xi-a\eta_N)\rangle,\\
 B_N(\xi)&=\frac{R^p}{d} J(z_N,t_N(\xi)).
 \end{aligned}
$$
Here $\mathcal A_N(a)$ is the exact stationary action, the brackets give signed representatives in $[-1/2,1/2)$, and $J$ is the section integral from *Exceptional fixed translations*. Put $B_N=0$ outside the band. We have
$$
 Y_N=B_N+O(R^{-\beta-1/10000}),\qquad
 0\le J(z,t)\ll (1+|t|)^{-1/2}.
$$
Thus the limsup is unchanged if we use $B_N$. For each convergent $m/Q$ define $u(Q)=Q|\sigma-m/Q|^p$, $l_Q=Q^{-1/p}$ and
$$
 P_Q=\sup\{B_N(\xi):\ \xi\in\mathbb R/\mathbb Z,
             m/Q\text{ selected in band on block }N\}.
$$
Use zero for an empty family. Irrationality makes each such block family finite, and translation in $\xi$ removes the dependence of $P_Q$ on $\eta_N$.

**Necessary condition.** For $h>0$ and a gauge $g(r)=r^p L(1/r)$ of *Hausdorff measures of exceptional translations*, abbreviated *Gauges*, put
$$
 S_h(\epsilon)=\sum_{Q:\,P_Q>h-\epsilon} L(Q^{1/p})
 \qquad(0<\epsilon<h).
$$
If any one of these sums converges, the set $\{\xi:\limsup_N Y_N(\xi)=h\}$ has zero $\mathcal H^g$ measure for every prescribed first sequence. If only finitely many denominators qualify for some $\epsilon$, the set is empty.

**Proof.** Fix $w=h-\epsilon>0$. A point in the set has $B_N>w$ infinitely often. Such blocks require $d\ll_w R^p$ in the band and hence $d|\sigma-m/d|^p\ll_w1$. Their denominators tend to infinity by irrationality and the directions are eventually convergents by Legendre's theorem. Necessarily $P_d>w$. For each such denominator $Q$ and block put $T=R/Q^{1/p}$. The inequality $B_N>w$ gives $T\gg_w1$ and
$$
 |t_N|\ll_w T^{2p}.
$$
It follows that $\xi$ lies on the grid of $Q$ arcs centered at $a\eta_N-\mathcal A_N(a)+j/Q$ with radius $O_w(l_Q T^{-1+2p})$. Summing the gauges of their diameters over the blocks of one denominator costs $O_w(L(Q^{1/p}))$ by geometric summation as in Section 1 of *Gauges*. The convergent series therefore gives a summable limsup cover. $\square$

# Regularity and the cost of excluding overshoots

Let $\mathcal N_Q$ be the finite family of blocks in the definition of $P_Q$ and let $M_Q(\xi)=\max_{N\in\mathcal N_Q} B_N(\xi)$, with zero for an empty family. Fix $w>0$. The following estimates hold for all sufficiently large convergent denominators:

* If $P_Q>w$, then $u(Q)\ll_w1$. Writing $Q'$ for the next denominator gives $Q'\gg_w Q^{1/p-1}$.
* The set $F_Q(w)=\{M_Q>w\}$ is open, periodic with period $1/Q$, and has length $O_w(l_Q)$ per period. The sum of the lengths **before** taking the union over individual blocks is also $O_w(l_Q)$ per period.
* The total number of component arcs needed for all $F_d(w)$ with convergent denominators $d<Q$ is $O_w(Q^{2p/(1-p)}\ln(2Q))$ after ignoring a fixed initial segment.

For the first assertion use Section 1 and $|\sigma-m/Q|>1/(Q(Q'+Q))$. The length bound follows there too, summing $O_w(l_Q T^{-1+2p})$ over the geometric progression of $T\gg_w1$. At the wrap points of the signed representative, both one-sided limiting values of $B_N$ are $O(R^{p-1/2}Q^{-1/2})=o(1)$, since a selected direction has $Q\le\sqrt R$. In particular the function clipped from below at $w$ is continuous for all late $Q$.

We justify the component count for the true superlevel sets. A section at $z$ is a bounded rectangle or empty. For a nonempty rectangle $[v_-,v_+]\times[w_-,w_+]$,
$$
 J(z,t)=\omega(u_b)\sqrt{2/K}
    \int_{v_-}^{v_+}\int_{w_-}^{w_+}
                 (y-\sigma x-t)_+^{-1/2}\,dy\,dx ,
$$
using the constants of *Dual sums* and setting the kernel to zero at nonpositive arguments. Integration in $y$ gives a uniform bound on $|J(z,t)-J(z,t')|$ by a constant times $\sqrt{|t-t'|}$ from the two square roots. Integrating again gives a signed sum of four positive-part powers $(b_j-t)_+^{3/2}$, with $b_j=w_\pm-\sigma v_\pm$ and common prefactor $4\omega(u_b)\sqrt{2/K}/(3\sigma)$.

Between successive breakpoints the equation for a strictly positive level reduces to
$$
 \sum_{j=1}^k e_j(b_j-t)^{3/2}=H,\qquad
 k\le4,\quad e_j\in\{-1,1\},\quad H>0
$$
with all displayed bases positive. Multiply the left side minus $H$ over all sign choices. The result is a polynomial in $t$ of degree at most $3\cdot2^k/2$ for $k\ge1$, since every radical power occurs with even multiplicity in the expanded polynomial in the formal radicals. It is nonzero. Indeed each factor as $t\to-\infty$ has terms of orders $|t|^{3/2}, |t|^{1/2}$ and then $-H+O(|t|^{-1/2})$. Whether the two leading coefficients cancel or not, the factor is eventually nonzero. This also handles repeated breakpoints. Thus there are boundedly many components per period, counting breakpoints separately.

For any earlier denominator $d<Q$ with $P_d>w$ we have $d\ll_w Q^{p/(1-p)}$. Its in-band blocks have $R\le C/|\sigma-m_d/d|\ll dQ$ by the convergent bound, where $m_d/d$ is its convergent. Hence only $O(\ln(2Q))$ late blocks can contribute per denominator. Summing $O(d)$ arcs per block over these $d$ proves the count.

# Intervals at a prescribed height

Fix $0<w<v$. For each sufficiently large $Q$ with $P_Q>v$, we seek a grid consisting of $Q$ closed intervals, spaced by $1/Q$, of a common length $c_{w,v}l_Q$ with a fixed positive constant. On each interval require $M_Q>w$, and require that the fraction lost to $F_Q(v)$ tends to zero. We will use only rational pairs $w,v$.

## Deterministic sequences on denominators bounded away from zero in $u$

Restrict for now to $u(Q)\ge\delta>0$. Every in-band block at this denominator has
$$
 T=R/Q^{1/p}\le C/u(Q)^{1/p}\le C\delta^{-1/p}.
$$
Consequently the clipped functions $\max(w/2,B_N)$ have a uniform square-root modulus of continuity in the variable $\xi/l_Q$. Indeed on each continuity interval of $t_N$ the estimate for $J$ gives
$$
 |B_N(\xi)-B_N(\xi')|\ll T^{p+1/2}
       \sqrt{|\xi-\xi'|/l_Q}.
$$
The clipped values agree across the wrap, and on arcs of length at most $l_Q$ there is at most one wrap for each block. Taking the maximum preserves this estimate with a constant depending on $\delta,w$. There is a point in each period with $M_Q\le w/2$ by the length bound and $Q l_Q=o(1)$. Since $P_Q>v$, the clipped maximum crosses $(w+v)/2$. Center an interval there of length $c_{w,v,\delta}l_Q$, choosing the constant sufficiently small. Throughout it $w<M_Q<v$, so none of the interval is lost. This works for every prescribed sequence, with no separation hypothesis on the translated grids.

## Independent first translations without a lower bound on $u$

Suppose the $\eta_N$ are independent uniform circle variables, with all other parameters fixed. We construct the grids above on one event of probability one for all rational $0<w<v$.

First select a single witness block $N(Q)$ without looking at the translations. Its supremum must exceed $v$ with $T$ bounded above by a constant depending only on the fixed data and $v$. For small $u(Q)$, choose $k$ large and round $kQ^{1/p}$ down to the prescribed progression, giving $k/b^{1/(3-2\tau)}<T\le k$. By *Exceptional fixed translations* there is a fixed positive lower bound on $J(z,0)$ near $z=0$. Choose $k$ so the resulting lower bound on $T^p J(z,0)$ exceeds $v$. Then choose $\delta$ small enough that $u(Q)<\delta$ forces $R|\sigma-m/Q|=T u(Q)^{1/p}$ inside the band and $z_N$ inside this neighborhood. The determinant estimate of *Exceptional fixed translations* forces the selected direction to be $m/Q$ since $Q=O(R^p)$. For $u(Q)\ge\delta$ take any block with supremum exceeding $v$, using the preceding upper bound on $T$.

Apply the same clipped crossing argument to this one block. The grid can be chosen measurably as a function of $\eta_{N(Q)}$ alone, by translating a fixed grid found at zero first shift. On its intervals $w<B_{N(Q)}<v$. Each competing block at $Q$ has an independent uniform grid offset modulo $1/Q$ conditional on this witness. Indeed $Q a\eta_N=m\eta_N$ is uniform modulo one since the convergent numerator is eventually a nonzero integer, and the exact action adds a deterministic constant.

For any one of the witness intervals, the conditional expected fraction covered by the competing superlevel sets at $v$ is at most the sum of their total circle lengths, which is $O_v(Q l_Q)$ by Section 2. All $Q$ fractions are identical by periodicity. The series $\sum_Q Q l_Q$ converges even over all positive integers. By summability of expectations the fractions tend to zero almost surely, with no independence across denominators needed for this step. Take the countable intersection over rational pairs. Neither the event just obtained nor its proof depends on the ultimate height $h$ or the gauge factor $L$.

# Exact heights and the endpoint

Write $E(h)=\{\xi:\limsup_N Y_N(\xi)=h\}$. The admissible gauges are those of *Gauges*: $g(r)=r^p L(1/r)$ for small $r$, with $L$ positive, eventually nonincreasing and slowly varying at infinity, and $g(r)/r$ eventually monotone.

**Theorem.** In either of the following settings, simultaneously for every $h>0$ and every admissible gauge, we have
$$
 \mathcal H^g(E(h)\cap I)=\infty
 \quad\Longleftrightarrow\quad
 S_h(\epsilon)=\infty\quad\text{for every }0<\epsilon<h
 \tag{1}
$$
in every nonempty open arc $I$. Otherwise the measure is zero.

* The first sequence is arbitrary and $\liminf_Q u(Q)>0$.
* The first sequence lies in the probability-one event of Section 3 for independent uniform translations, with no restriction on $\liminf_Q u(Q)$.

For any first sequence the infinite conclusion also holds if, for every $\epsilon$, the series diverges on a subfamily with $u(Q)\ge\delta_\epsilon>0$. The lower bound on $u$ can vary with $\epsilon$.

**Proof.** Section 1 gives necessity. For sufficiency choose rational pairs $0<w_j<v_j<h$ with $w_j\to h$. In each sequence of targets take denominators with $P_Q>v_j$, using the restricted family if applicable. The series of $L(Q^{1/p})$ diverges for each sequence. Section 3 gives original target intervals $J$ of length $c_j l_Q$ on translated grids, all satisfying $M_Q>w_j$, with relative loss to $F_Q(h)\subset F_Q(v_j)$ tending to zero. Constants may depend on $j$. Their enlargements to length $g(|J|)$ cover almost every point infinitely often by the periodic grid estimate in *Gauges*, since $Q g(c_j l_Q)\asymp_j L(Q^{1/p})$.

We apply the relative interval construction in *Finite positive excess*. Here are the details checking its hypotheses with the new exclusions. In a small closed root interval $P_0$ of positive length inside $I$, take a sufficiently large $d_0$ that the closed set
$$
 G=(\mathbb R/\mathbb Z)\setminus\bigcup_{d\ge d_0} F_d(h)
$$
meets the root in at least $99$ percent of its length. The union uses convergent denominators, and this choice is possible by $\sum_d |F_d(h)|\ll_h\sum_d d^{1-1/p}<\infty$.

For each $j$ discard targets at $Q$ meeting any earlier exclusion with $d_0\le d<Q$. Almost every point of $G$ remains covered infinitely often by the enlargements of retained intervals. Indeed, if an enlargement of a discarded interval meets $G$, the points of $G$ in it are within $O_j(1/Q)$ of an earlier forbidden endpoint since $g(c_j l_Q)\ll_j1/Q$. By Section 2 these neighborhoods have total length
$$
 \ll_{j,h} Q^{-1+2p/(1-p)}\ln(2Q)
$$
at this denominator. The exponent is negative and the convergent denominators at least double every two steps. Summability proves the assertion. Counting true endpoints matters here because a crude covering arc can contain points below the specified height.

Each retained interval has at most a vanishing fraction lost to $F_Q(h)$ for fixed $j$. For later exclusions the total length on the entire circle is
$$
 \ll_h \sum_{d\ge Q'} d^{1-1/p}\ll_h (Q')^{2-1/p}=o_j(l_Q)
$$
since $Q'\gg_{v_j}Q^{1/p-1}$ and $(1/p-1)(1/p-2)>1/p$. Thus each retained interval in a sufficiently late tail for its sequence has at least $99$ percent of its length in $G$.

The construction from *Finite positive excess*, Section 2, now applies. To recall its measure argument, schedule each target sequence infinitely often. In a parent $P$ with at least $99$ percent of its length in $G$, the retained enlargements cover almost all of $P\cap G$ on every tail. Choose $M$ layers with
$$
 M\ge 12\max(g(|P|),K_0\nu(P))/|P|
$$
for arbitrary $K_0>1$, starting at mass one in the root. Within each layer take disjoint enlargements in the parent with total length at least $|P|/6$, avoiding previous original triples. This is possible by the greedy interval selection there, since $g(|J|)\ge100M|J|$ on a sufficiently late tail, leaving at least $96$ percent of the parent in the available part of $G$. Require each later layer's enlarged lengths below the least preceding original length. Divide the parent mass proportionally to enlarged lengths. The intermediate interval estimate there gives $\nu(A)\ll g(|A|)/K_0$ for every sufficiently short interval $A$: only the first layer met at a branching can have enlarged lengths exceeding $|A|$, and all remaining layers cost $O(M|A|)$ in total enlarged length for the children met. This argument allows different $c_j$ since the tail cutoff is chosen afresh in every layer.

The nested limit lies in $G$ by closedness and shrinking diameters. It gives $M_Q>w_j$ infinitely often for each $j$, with $Q\to\infty$, hence limsup at least $h$. Conversely $G$ excludes every late value above $h$ at a convergent denominator. Section 1 shows that any block with $B_N>h$ must eventually have such a denominator tending to infinity. Consequently the limsup is at most $h$. The absolute error between $B_N$ and $Y_N$ vanishes, so the limit set is contained in $E(h)$. The measure estimate for arbitrary $K_0$ proves (1). $\square$

## Which endpoint is included?

Put $H_*=\limsup_Q P_Q$, allowing zero and infinity. In the two full settings of (1), for $L=1$ the attainable positive heights are exactly $0<h\le H_*$, taking only finite $h$. Every such level has infinite local $\mathcal H^p$ measure and dimension $p$ by the upper bound of *Exceptional fixed translations* for $\beta>0$ and its nonconvergence bound for $\beta=0$. Indeed every strict threshold below the limsup is exceeded infinitely often, even when the limsup itself is never attained by a block peak. Heights above $H_*$ are impossible for any prescribed sequence by Section 1.

For a general gauge put
$$
 H_g=\sup\left(\{v>0:\ \sum_{Q:P_Q>v}L(Q^{1/p})=\infty\}\cup\{0\}\right).
$$
Again the positive finite heights of infinite local measure are exactly $0<h\le H_g$ under (1). Downward closure gives divergence at every $0<v<h$ when $h=H_g>0$ is finite. Divergence at $v=h$ itself is unnecessary.

# Bounds for all prescribed sequences

We can dispense with the lower bound on $u(Q)$ at a possible cost in the length of the targets. Define
$$
 a_0=1/p,\qquad
 b_Q=l_Q\min(1,u(Q)^{1+1/p}).
$$
For every first sequence, a sufficient condition for infinite local $\mathcal H^g$ measure of $E(h)$ is
$$
 \sum_{Q:P_Q>h-\epsilon} Q g(b_Q)=\infty
 \qquad(0<\epsilon<h).
 \tag{2}
$$
In addition, every finite height $0<h\le H_*$ is attained on an uncountable set in every open arc, irrespective of (2).

**Proof.** The rectangle formula in Section 2 gives a uniform Lipschitz bound in $t$ for $J(z,t)$. On bounded $t$ differentiate the positive-part powers, whose derivatives are continuous and bounded on the relevant compact range of arguments. For sufficiently negative $t$ differentiate the integral with kernel away from its singularity, and for sufficiently positive $t$ the function vanishes. Hence for a fixed window $0<w<v$ the maximum clipped at $w/2$ has Lipschitz constant in $\xi$ at most
$$
 O_w\left(l_Q^{-1}\max(1,u(Q)^{-(1+p)/p})\right)
$$
since $T\le C u(Q)^{-1/p}$, and the wrap values are below the clipping level. As in Section 3 we obtain a grid of intervals of length $c_{w,v} b_Q$ on which $w<M_Q<v$ whenever $P_Q>v$.

The proof of (1) applies to these grids. For enlarged coverage use $Q g(c_{w,v} b_Q)\asymp_{w,v} Q g(b_Q)$ and the periodic second moment argument of *Gauges*, which needs only divergence of the sum of the enlarged union lengths. For the earlier endpoints $g(c_{w,v} b_Q)\ll_{w,v}1/Q$ still holds. For the later exclusions note that
$$
 u(Q)^{-1/p}\le (Q'+Q)Q^{1-a_0},
 \qquad Q'\gg_v Q^{a_0-1}.
$$
The first estimate is the convergent lower error bound. Consequently
$$
 \frac{(Q')^{2-a_0}}{b_Q}
 \ll Q^{a_0}(Q')^{2-a_0}
       \big(1+Q' Q^{1-a_0}\big)^{1+p}
 \ll_v Q^{a_0-(a_0-1)(a_0-2)}=o(1).
$$
For the last inequality put $y=Q'Q^{1-a_0}\gg_v1$ and use boundedness of $y^{2-a_0}(1+y)^{1+p}$. This proves (2).

Even without divergence, each window below $h\le H_*$ has infinitely many available denominators. Enlarge the target lengths to $1/Q$ so the grid covers the circle. The earlier endpoint argument is unchanged, so almost every point of $G$ still belongs to infinitely many retained enlargements for each window. Inside each parent of positive length with at least $99$ percent in $G$, choose two distinct such points in its interior with disjoint open neighborhoods inside the parent. For the next scheduled window take one sufficiently late retained target in each neighborhood, possible by shrinking lengths. Both new parents have the required relative measure by the later tail estimate. Iterating with diameters tending to zero gives uncountably many points of $E(h)$ by the same closedness and height argument. $\square$

## A dimension bound

If the irrationality exponent $\mu$ is finite and $0<h\le H_*$, then for every prescription
$$
 \frac{1}{(1+p)\mu-1}\ \le\ \dim_{\rm H} E(h)\ \le\ p .
 \tag{3}
$$
Indeed $H_*>0$ implies $\mu\ge1/p$ by Section 1. For $\nu>\mu$ we have $u(Q)\ge Q^{1-p\nu}$ eventually, so $b_Q\ge Q^{-((1+p)\nu-1)}$. Take $0<t<1/((1+p)\nu-1)$. For each window the lengths $c_{w,v} b_Q$ raised to the power $t$ are eventually at least $1/Q$. Use the same retained intervals and the layered construction in (1), now with enlarged lengths **exactly** $1/Q$. In every layer these lengths are eventually at most the original lengths raised to $t$, and their ratios to the original lengths tend to infinity. Thus one can require the same disjointness and layer separation, with $M\ge12\max(|P|^t,K_0\nu_0(P))/|P|$ for the constructed measure $\nu_0$. Allocate mass proportionally to the chosen enlarged lengths. Each child has mass at most $|J|^t/K_0$, and at intermediate length $r$ every enlarged length in the first layer met at a branching is at most $r^t$ since the original lengths met are at most $r$. The remaining layers cost $O(Mr)$ as before. This proves infinite local $\mathcal H^t$ measure. Let $\nu\downarrow\mu$ and take the supremum over $t$. The upper bound follows from *Exceptional fixed translations*. In particular (3) gives the exact dimension at $\mu=1/p$ even if $u(Q)$ tends to zero on a subsequence.

# Scope and checks

For $\liminf u(Q)=0$ we have $H_*=\infty$ by rounding down to blocks with $R$ comparable to a small multiple of $|\sigma-m/Q|^{-1}$ as in *Exceptional fixed translations*. Equivalently, for every fixed $v$ the witness argument in Section 3 produces peaks above $v$ for all sufficiently small $u(Q)$. Thus uncountable attainment applies to every finite $h>0$. In this regime (2) can be weaker than the necessary condition because it uses a smaller length near very good approximations. We do not establish the full converse of Section 1 for arbitrary prescribed sequences in this case. The independent first translations are a separate probability experiment. The almost sure assertion does not identify any particular first sequence.

For rational slope, positive limsup heights already lie in the zero-dimensional exceptional set of *Exceptional fixed translations*, by the fixed denominator cover. The convergent series law above is for irrational slopes. The original recursion has the same normalized limsup as the translated model evaluated at **both** shifts zero by the uniform error of *Dual sums*. No almost sure result in the first shift or measure assertion in the second gives membership of this particular pair. We do not determine either optimizer's arithmetic type or assume equidistribution of the prescribed block orbit.

Run with Python 3.10 or later and assertions enabled.

    python3 verify_finite_excess.py | diff - finite-excess-checks.txt
    python3 verify_exact_excess.py | diff - exact-excess-checks.txt

The new checker multiplies the formal sign products for up to four radicals and verifies even powers with degree bounds $3,6,12,24$ after substitution. It checks the tail and dimension exponents in 48 rational examples and the finite permutation analogue of uniform grid offsets in 318 examples. The circle uniformity used in the proof follows from invariance of uniform measure under multiplication by a nonzero integer. The computations do not test independence of a prescribed sequence.

The probability defining $Y_N$ samples the outer scale logarithmically inside the block. The height sets keep the second shift fixed across blocks. The symbols $\tau,\beta,d$ used here are separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
