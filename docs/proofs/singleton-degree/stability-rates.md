# A continuous representative for the exponent

Use *Global stability of near-maximal suppressed intervals*, abbreviated *Stability*. Fix $b=2,4$, $s>0$, irrational $\sigma$, $0<p=\tau-\beta\le\tau\le1/54$ sufficiently small, the gauge and lower height $h>0$. Assume both tests (7) of *Stability*. Let $\mathcal K$ be the nonempty compact set of divergent phases, $\ell=(\ln b)/(3-2\tau)$, $T_h=(h/m_0)^{1/p}$ and $T_j(t)=T_h\exp((j+t)\ell)$ for $j\in\mathbb Z$. Write $H_*$ for the maximum possible upper endpoint at $h$.

For $0<e<\ln(H_*/h)$ put $H=H_*\exp(-e)$ and
$$
 E(e)=\sup_{\eta:\,(h,H)\subset\mathcal S_\eta}
      |\ln(\mathcal S_\eta\setminus(h,H))|^* .
$$
Here $\mathcal S_\eta$ denotes the positive heights suppressed by a prescribed sequence, $|\cdot|^*$ is Lebesgue outer measure, and $\ln$ applied to a set takes its pointwise image. With $S_t$ the sum and $A_t$ the maximum of the central superlevel lengths on this absolute mesh, set
$$
 B(t)=S_t(H_*)-A_t(h),\qquad
 D(e)=\min_{t\in\mathcal K}\big(S_t(H_*\exp(-e))-A_t(h)\big).
$$
The nonnegative continuous function $B$ on $\mathcal K$ has minimum zero. The zeros are precisely the phases minimizing the scalar root at $h$. For fixed $H_*$ there is exactly one phase on the full circle with a peak at $H_*$, since $\ln(m_0T_j(t)^p/h)=p(j+t)\ell$.

**Lemma.** The cluster set of $\ln E(e)/\ln e$ at zero is a nonempty closed interval in $[1/2,1]$, allowing a singleton. If any minimizing phase has no peak at $H_*$, it is $\{1\}$ and $E(e)\asymp e$.

**Proof.** By (8) and (10) of *Stability*,
$$
 E(e)\asymp D(e),\qquad e\ll D(e)\ll\sqrt e.
$$
The first comparison is uniform in $e$ at fixed data. Thus the logarithmic quotient changes by $O(1/|\ln e|)$ when replacing $E$ by $D$. The latter is continuous by joint continuity of the mesh sum and maximum and compactness of the fixed phase set. It is positive for $e>0$ by strict increase of every sum as $e$ increases. On intervals $0<e<\epsilon<1$ sufficiently small, the continuous quotient for $D$ has bounded connected image. Intersecting the nested closures gives the asserted interval and the two bounds locate it. This argument needs no continuity of the supremum $E$ itself. At a nonpeak minimizing phase the nearest signed displacement from $H_*$ is fixed and nonzero, so (10) there gives $D(e)\ll e$. $\square$

The remaining case has exactly one minimizing phase, at a peak. To classify it one needs to know how the regular terms of $B$ change under a small shift of this phase.

# The slope at a peak

For this section let $t_*$ be **any** phase where the scalar root $d=D_p(\ell,t_*)$ of *Exact supremum of suppressed interval widths* satisfies $d=(j_*+t_*)\ell$ for some integer $j_*$. Thus $H_0=h\exp(pd)$ is the corresponding peak and $S_{t_*}(H_0)=A_{t_*}(h)$. We need a local statement on the full phase circle, independently of membership in $\mathcal K$.

**Slope lemma.** For sufficiently small $p>0$, with $z=\ell(t-t_*)$ on a local lift,
$$
 S_t(H_0)-A_t(h)\asymp
 \begin{cases}
 |z| & (z<0),\\
 \sqrt z & (z>0)
 \end{cases}
 \qquad(z\to0).
 \tag{1}
$$
In particular $t_*$ is a strict local minimum of the scalar root. Smallness of $p$ can be chosen uniformly over the admissible mesh spacings for the fixed section geometry.

## The derivative limit

Write $W(y)=|\{x:J(0,x)>m_0\exp(-y)\}|$ and $F_p(x)=W(px)/(k(0)\sqrt p)$, where $k(0)$ is the leading coefficient of the width at the central peak. Then $F_p$ vanishes on $x\le0$, tends to $\sqrt{x_+}$ uniformly on compact sets, and
$$
 F_p'(x)\longrightarrow \frac1{2\sqrt{x}}
$$
uniformly on compact subsets of $(0,\infty)$. Indeed, writing $c=-J_{xx}(0,x_0)>0$ at the maximizer $x_0$, the two endpoint displacements are $\pm\sqrt{2m_0/c}\sqrt y+O(y)$ near $y=0$ by the Taylor expansion in *Sharp order of suppressed interval widths*. At either endpoint the absolute slope is $\sqrt{2m_0 c}\sqrt y+O(y)$. Inverse differentiation on the two branches gives $W'(y)=k(0)/(2\sqrt y)+O(1)$.

For large $y$ the left branch at height $m_0\exp(-y)$ has coordinate of magnitude comparable to $\exp(2y)$ and slope comparable to $\exp(-3y)$ by the kernel derivative calculation of *Stability*. Multiplying the inverse derivative by the height gives $O(\exp(2y))$. The right branch contributes $O(\exp(-2y/3))$ by the explicit right endpoint formula. Together with compactness away from the peak this gives
$$
 0<F_p'(x)\ll \exp(2px)(x^{-1/2}+\sqrt p),\qquad
 F_p(x)\ll \exp(2px)\sqrt x \qquad (x>0).
 \tag{2}
$$
The width estimate follows also from the uniform width lemma of *Sharp order of suppressed interval widths*. Since $1-2p\ge26/27$ and $\ell$ lies in a compact positive interval, the series of functions and first derivatives with terms $\exp(-j\ell)F_p(j\ell+z)$ for $j\ge1$ have uniformly summable tails for $|z|\le\ell/2$.

## Comparing the two slopes

Put $x_i=(i+t_*)\ell$. Multiply the difference in (1) by $T_h\exp(z)/(k(0)\sqrt p)$. For $|z|<\ell/2$ the result is $\exp(-d) F_p(z)+R(z)-M(z)$, where
$$
 R(z)=\exp(-d)\sum_{j\ge1}\exp(-j\ell) F_p(j\ell+z),\quad
 M(z)=\max_{i\in\mathbb Z}\exp(-x_i)F_p(x_i+z).
 \tag{3}
$$
In particular $R(0)=M(0)>0$. By (2), uniformly in $\ell$, twice the logarithmic derivative $2R'(0)/R(0)$ tends to
$$
 L(\ell)=\frac{\sum_{j\ge1}\exp(-j\ell)/\sqrt{j\ell}}
                  {\sum_{j\ge1}\exp(-j\ell)\sqrt{j\ell}}.
$$
Every maximizing $x_i$ at zero lies in a common compact positive range for small $p$. One sample in $[\ell,2\ell]$ gives a uniform positive lower bound and (2) excludes both ends. Along any sequence $p\to0$ with such $x_i\to x$ and $\ell\to\ell_0$, comparison to the preceding sample gives
$$
 \sqrt{x}\ge\exp(\ell_0)\sqrt{(x-\ell_0)_+},
 \qquad x\le\ell_0/(1-\exp(-2\ell_0)).
$$
Thus the limiting twice logarithmic derivative of that term is $1/x\ge(1-\exp(-2\ell_0))/\ell_0$.

There is an exact certificate for strict separation at **every** $\ell>0$. With $r=\exp(-\ell)$ expand
$$
 (1-r^2)\sum_{j\ge1}\sqrt j\,r^j-\sum_{j\ge1}\frac{r^j}{\sqrt j}
 =\sum_{j\ge2}\left(\frac{j-1}{\sqrt j}-\sqrt{j-2}\right) r^j>0 .
 \tag{4}
$$
Each coefficient is positive because $(j-1)^2-j(j-2)=1$. Consequently $L(\ell)<(1-\exp(-2\ell))/\ell$, with a uniform gap on the compact range. By the preceding subsequence argument every maximizing term has derivative strictly larger than $R'(0)$ for sufficiently small $p$, since its value agrees with $R(0)$.

Locally only finitely many terms can maximize by the same tail bound, and all locally relevant terms can be taken to be maximizers at zero by shrinking the neighborhood. This allows ties. For $z<0$ each such term lies below $R(z)$ by an amount comparable to $|z|$, while for $z>0$ their maximum differs from $R(z)$ by $O(z)$. The first term in (3) vanishes to the left and is asymptotic to $\exp(-d)\sqrt z$ to the right. This proves (1). Since the upper sum decreases strictly with its height, positive slack means a larger root. $\square$

# A formula for arbitrary compact phase sets

Suppose the only minimizing phase is $t_*$ and its upper endpoint $H_*$ is a peak. Take $q_0>0$ smaller than $p\ell/2$ and sufficiently small for (1) on both sides. Form the compact set of left displacements
$$
 P=\{q\in[0,q_0]:t_*-q/(p\ell)\in\mathcal K\},
$$
using the circle convention. In particular $0\in P$. Define
$$
 a(e)=\max(P\cap[0,e]),\qquad b(e)=\min(P\cap[e,q_0]),
$$
where an empty minimum means $+\infty$.

**Rate formula.** For all sufficiently small $e>0$,
$$
 E(e)\asymp e+\min\big\{a(e)+\sqrt{e-a(e)},\ b(e)\big\}.
 \tag{5}
$$
The comparison constants may depend on the fixed data and phase set. No discreteness assumption on $P$ is used.

**Proof.** Away from the chosen neighborhood, $B$ is bounded below by a positive constant on $\mathcal K$ if that part is nonempty. Its points cannot minimize at small $e$ by Section 1. At signed displacement $x=p\ell(t-t_*)$ in the neighborhood, (10) of *Stability* expresses the slack at $H$ up to constants as
$$
 B(t)+e+\sqrt{(x+e)_+}-\sqrt{x_+}.
$$
For $x\ge0$ the contribution $B(t)\asymp\sqrt{x}$ from (1) makes this comparable to $e+\sqrt{x+e}$, also at zero. Thus the right side cannot improve the order at $x=0$. For $x=-q\le0$ the expression is comparable to $e+q+\sqrt{(e-q)_+}$. The minimum of $q+\sqrt{e-q}$ on $P\cap[0,e]$ is at $a(e)$ since this function is decreasing for $e<1/4$. On $P\cap[e,q_0]$ the function to minimize is $q$. Taking the smaller value proves (5). $\square$

## Limiting exponents

Let $\mathcal C$ be the cluster set of $\ln E(e)/\ln e$ as $e\downarrow0$. If a minimizing phase is not at a peak, Section 1 gives $\mathcal C=\{1\}$. In the remaining case use $P$ above.

* If zero is isolated in $P$, then $E(e)\asymp\sqrt e$ and $\mathcal C=\{1/2\}$.
* If positive points of $P$ accumulate at zero, consider complementary open intervals $(a,b)$ with both endpoints in $P$, $0<a<b<1$. Set
$$
 \gamma=\lim_{\epsilon\downarrow0}
 \inf\left(\left\{\frac{\ln b}{\ln a}: (a,b)\text{ such a gap},\ b<\epsilon\right\}\cup\{1\}\right).
$$
Here $b$ as a gap endpoint is local to this formula and the proof below. Then
$$
 \boxed{\mathcal C=[\max(1/2,\gamma),1].}
 \tag{6}
$$

**Proof.** Isolation gives the first assertion by (5). In the accumulation case, $E(e)\asymp e$ at every sufficiently small positive $e\in P$, so the upper limit of the exponent is one. For $e$ in a gap $(a,b)$, (5) gives $E(e)\ll\min(\sqrt e,b)$. Such gaps contain every sufficiently small $e\notin P$, and their upper endpoints tend to zero as $e\to0$ by accumulation. Since $\ln e<0$,
$$
 \frac{\ln E(e)}{\ln e}\ge
 \max\left(\tfrac12,\frac{\ln b}{\ln e}\right)-O(1/|\ln e|)
 \ge\max\left(\tfrac12,\frac{\ln b}{\ln a}\right)-O(1/|\ln e|).
$$
This proves the lower bound for the lower limit, settling $\gamma=1$. If $\gamma<1$, choose gaps with $b\to0$ and $\ln b/\ln a\to\gamma$. Then $b/a\to\infty$, so $e=2a$ is eventually inside the gap. Formula (5) gives $E(2a)\asymp\min(\sqrt a,b)$, yielding the reverse inequality. The interval property from Section 1 now proves (6). $\square$

In the accumulation case, the stronger assertion $E(e)\asymp e$ holds exactly when the ratios $b/a$ are bounded over all sufficiently small gaps. Indeed a bounded ratio gives the upper estimate by (5), and along gaps with $b/a\to\infty$ the values $E(2a)/(2a)$ tend to infinity. A singleton exponent $\{1\}$ therefore need not imply a linear bound. For example, take $P$ consisting of zero and the points $\exp(-j^2)$ for all sufficiently large integers $j$. The logarithmic ratios tend to one, while the ordinary ratios diverge.

# Conditional realizations

**Classification.** The possible cluster sets under the hypotheses of this paper are confined to
$$
 \{1/2\}\qquad\text{and}\qquad [a,1]\quad(1/2\le a\le1).
$$
Every listed set occurs for the scalar laws with suitable compact phase data. Each such phase prescription is realizable in the abstract continued fraction tests. These are conditional statements about the translated model for fixed geometry.

**Proof.** The restriction follows from Sections 1 and 3. Fix the geometry and admissible sufficiently small $p$. The continuous function $t-D_p(\ell,t)/\ell$ has endpoint difference one on $[0,1]$ by periodicity of the root. Choose $t_*$ with integral value. At this phase the scalar root occurs at a peak. By (1) the root is strictly larger throughout a punctured neighborhood of $t_*$. Thus any compact phase set confined to this neighborhood together with $t_*$, and containing $t_*$, has precisely this minimizing phase.

The singleton $\{t_*\}$ gives the cluster set $\{1/2\}$. A singleton at a nonpeak phase gives $\{1\}$, since the continuous function above also takes noninteger values. For $1/2\le a<1$ take
$$
 P=\{0\}\cup\{q_j:j\ge1\},\qquad q_{j+1}=q_j^{1/a},
 \qquad
 \mathcal K=\{t_*-q/(p\ell):q\in P\}\pmod1,
$$
with $q_1\in(0,1)$ sufficiently small to stay inside the local neighborhood and displacement range. Each gap $(q_{j+1},q_j)$ has logarithmic ratio $a$. Formula (6) proves realization of $[a,1]$.

Here are the arithmetic details. For a convergent $m/Q$ write
$$
 l_Q=Q^{-1/p},\quad U=l_Q/|\sigma-m/Q|,\qquad
 t_Q=c-\frac{\ln Q}{p\ell}\pmod1,\qquad
 c=\log_b\lambda_0-\frac{\ln(h/m_0)}{p\ell}.
$$
Take the gauge $g(r)=r^p$. In the notation of *Stability* the tests require infinitely many $Q$ above every fixed cutoff on $U$ and convergence of
$$
 \sum_{Q:P_Q>h/2} Q\left(l_Q\min(1,U^{-(1-2p)})\right)^p ,
$$
where $P_Q$ is the peak of the grouped maximum. If the next denominators satisfy $Q'\ge Q^{Q+1}$ eventually, then $U>Q'Q^{1-1/p}\to\infty$ and the latter terms are eventually bounded by $Q^{-p(1-2p)(Q+2-1/p)}$. Both tests hold, and the divergent phase set is just the set of subsequential limits of $t_Q$, since the weights equal one.

For any prescribed nonempty compact subset of the circle, choose a sequence of target phases $\theta_i$ with just that cluster set, for instance by concatenating finite $1/i$-nets in the set. Given the preceding two denominators $Q_-,Q$ with $Q\ge2$, take an integer $k$ so large that
$$
 X=\exp(p\ell(k+c-\theta_i))>2Q^{Q+1}.
$$
Choose the next partial quotient nearest to $(X-Q_-)/Q$. Then $Q'$ lies within $Q/2$ of $X$. Thus $Q'\ge Q^{Q+1}$ and the new phase differs from $\theta_i$ modulo one by $O(Q/(p\ell X))\to0$. Iteration defines an abstract irrational with precisely the requested phase set for this fixed additive constant. Equivalently one can prescribe the unshifted phases first and use $h$ to set the common rotation once $m_0$ is fixed. $\square$

## Scope and verification

For clarity, $\mathcal S_\eta$ consists of heights $w>0$ for which the exact level set of fixed second shifts $\xi$ at limsup $w$ of
$$
 R^{-\beta}\left(R^3\Pr(X_{\eta_N,\xi}\le L_b+s/R)-c_b s^3\right),
 \qquad R=(\lambda_0 b^N)^{1/(3-2\tau)}
$$
has finite Hausdorff $g$-measure on some nonempty open arc. The probability uses logarithmic sampling in the translated model. The supremum in Section 1 permits a different prescribed sequence at each value of $e$. We have obtained orders of magnitude and logarithmic exponents, without proving asymptotic constants or a common optimizing sequence.

The arithmetic construction specifies continued fraction data for the scalar tests with the indicated phase rotation. It does not prove that either actual optimizer has such arithmetic, or that its geometry and slope can be chosen independently. Under the divergence hypothesis almost every independent uniform sequence of first shifts has no suppressed heights by *Exact positive heights*. Infinite local measure does not determine membership of a given second shift. The original recursion uses two zero shifts and shares the normalized limsup at that pair by *Dual sums*. No equidistribution on the prescribed orbit is used.

With Python 3.10 or later and assertions enabled, run

    python3 verify_gap_stability.py | diff - gap-stability-checks.txt
    python3 verify_stability_rates.py | diff - stability-rates-checks.txt

The second checker verifies 10,000 instances of the coefficient identity and compares the formula of Section 3 against exhaustive minimization for 61,440 pairs of finite sets and thresholds. It compares radicals by exact integer squaring with sign checks, and tests 4,158 dyadic gaps at twice the lower endpoint. The infinite coefficient identity and the limiting arguments are proved above.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ and the approximation parameter $U$ are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
