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

Put $x_i=(i+t_*)\ell$. Multiply the difference in (1) by $T_h\exp(z)/(k(0)\sqrt p)$. For $|z|<\ell/2$ the result is
$$
 \exp(-d) F_p(z)+R(z)-M(z),\quad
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
