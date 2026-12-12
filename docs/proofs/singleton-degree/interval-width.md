# Uniform widths of rectangle sections

We use the notation of *Worst-case gauge law* and *A universal ratio bound for suppressed heights*. Fix $s>0$, $b=2,4$, $0<p=\tau-\beta\le\tau\le 1/54$. Write $\lambda=b^{1/(3-2\tau)}$, $\ell=\ln\lambda$, $\ell_-=(\ln 2)/3$ and $\ell_+=27(\ln 4)/80$. Thus $0<\ell_-\le\ell\le\ell_+$. Uniform constants below may depend on the fixed rectangle geometry. Write $m(z)=\max_t J(z,t)$, $m_0=m(0)$ and fix a small closed neighborhood of $z=0$ consisting of nondegenerate sections.

For real $y$ put
$$
 W_z(y)=|\{t:J(z,t)>m(z)e^{-y}\}|.
$$
This is zero for $y\le0$. For $y>0$ we have, uniformly on this neighborhood,
$$
 W_z(y)\asymp e^{2y}\min(1,\sqrt y),\qquad
 W_z(y)=k(z)\sqrt y+O(y)\quad(y\downarrow0),
 \tag{1}
$$
where $k$ is continuous and strictly positive. Moreover, for each $d>0$,
$$
 \lim_{c\downarrow0}
 \sup_{\substack{0<p\le1/54,\ y\ge dp\\z\text{ in the neighborhood}}}
 \left(\frac{W_z(y+cp)}{W_z(y-cp)}-1\right)=0 .
 \tag{2}
$$

**Proof.** In the reversed coordinate $x$ of the rectangle formula the maximum lies strictly between $b'$ and $a+b'$, where $0<a\le b'$ are the ordered side lengths after rescaling. The second derivative there is a positive multiple of
$$
 x^{-1/2}-(x-a)^{-1/2}-(x-b')^{-1/2}<0 .
$$
The maximizer $t_z$ is continuous by strict unimodality and uniform decay. Compactness keeps it a positive distance from the two breakpoints in the reversed coordinate. Taylor expansion with uniformly bounded third derivative gives the expansion in (1) with
$$
 k(z)=2\sqrt{\frac{2m(z)}{-J_{tt}(z,t_z)}} .
$$
Indeed the deficit $m(z)(1-e^{-y})$ is $m(z)y+O(y^2)$, and each displacement from the maximizer is first $O(\sqrt y)$ by the quadratic bound, then $k(z)\sqrt y/2+O(y)$ in absolute value. At the other extreme the two kernel bounds in *Worst-case gauge law* give
$$
 W_z(y)=\frac{A(z)^2}{m(z)^2}e^{2y}+O(1)
 \qquad(y\to\infty),
$$
where $A(z)$ is the section area times $\omega(u_b)\sqrt{2/K}$. Both leading coefficients stay bounded above and away from zero. The intermediate range follows by continuity and strict positivity. To prove (2), take $c\to0$ along any sequence and pass to a subsequence with $y$ converging in $[0,\infty]$. At zero use $cp/y\le c/d$ and the expansion in (1), at infinity use the exponential asymptotic and $cp\to0$, and at finite positive limits use uniform continuity. All three give ratio tending to one. $\square$

# Comparing the two levels on one mesh

Assume irrational $\sigma$. Write $R=(\lambda_0 b^N)^{1/(3-2\tau)}$, and let $E_\eta(w)$ be the set of fixed second shifts $\xi$ for which
$$
 \limsup_N R^{-\beta}
 \left(R^3\Pr(X_{\eta_N,\xi}\le L_b+s/R)-c_b s^3\right)=w
$$
in the logarithmically sampled translated model. A positive $w$ is suppressed for the prescribed first shifts $\eta$ if this level set has finite Hausdorff $g$-measure on some nonempty open arc. Use $g(r)=r^p L(1/r)$ with $L$ positive, slowly varying and eventually nonincreasing, and $g(r)/r$ eventually monotone. For convergents $m/Q$ put
$$
 l_Q=Q^{-1/p},\quad u_Q=Q|\sigma-m/Q|^p,\quad U=u_Q^{-1/p},
 \quad T=R l_Q .
$$
Assume for this section that
$$
 \sum_{Q:\,u_Q\le a} L(Q^{1/p})=\infty\qquad(a>0).
 \tag{3}
$$

**Theorem.** If one $\eta$ suppresses every height in $(h,H)$, $0<h<H$, then
$$
 d=\frac{\ln(H/h)}p\le C
$$
with $C$ independent of $p,\tau,h,H,\eta$ and the gauge. More precisely, for some $0\le t\le1$ and $x_j=(j+t)\ell$,
$$
 \max_{j\ge0} e^{-x_j}W_0(px_j)
 \ \le\ \sum_{j\ge0}e^{-x_j}W_0(p(x_j-d)).
 \tag{4}
$$
The mesh phase is shared by the two sides. Two isolated suppressed heights do not give the missing interval used here.

**Proof.** Let $M_Q$ be the maximum of the normalized corrections in the blocks selecting $m/Q$ in band. In the variable $\xi/l_Q$ let $\nu_Q$ be the distribution of $M_Q$ under length in one period of size $1/(Q l_Q)$. The proof of *Simultaneous height spectrum* gives a weighted vague limit $\mu$ along $u_Q\to0$ with divergent total weight, whose support misses $(h,H)$. For each compact subinterval $[a,A]\subset(h,H)$ the weighted averages of $\nu_Q([a,A])$ tend to zero along this extraction by the compact-set inequality. Exhaust $(h,H)$ by nested compact subintervals and select successively larger $Q$ with mass on the $i$th interval below $1/i$. This is possible by positivity and divergence of the weights. Thus $\nu_Q([a,A])\to0$ on the selected sequence for every such pair.

Write $T_h=(h/m_0)^{1/p}$. In the full block progression index the log scales relative to $T_h$ as $(j+t_Q)\ell$, $j\in\mathbb Z$, $0\le t_Q<1$, extending backwards formally as needed. Take a further subsequence with $t_Q\to t$. Every fixed index eventually exists and selects $m/Q$ by the determinant argument of *Worst-case gauge law*, since $T$ stays in a compact positive range and $U\to\infty$. Its profile is a translate of $T^p J(z,T y)$ in the scaled coordinate, with $|z|=DT/U$. Above level $w>0$ its length per period therefore tends to
$$
 T_h^{-1}e^{-x_j} W_0(px_j-\ln(w/h)).
$$
Indeed the section converges to the central one, superlevel lengths are continuous even at the maximum, and the growing period contains the entire relevant interval after recentering. This limit also passes through the sum of the individual lengths. Sufficiently negative indices are inactive by boundedness of $J$, and the upper tail is bounded by a geometric sum of $O_w(T^{-1+2p})$ by decay, counting unselected indices as zero. This passage is for fixed $p,h,w$.

The largest individual length at $a$ is at most $\nu_Q((a,\infty))$, which in turn is bounded by $\nu_Q([a,A])$ plus the sum of individual lengths at $A$. Pass to the limit for each left-hand index, then take $a\downarrow h$, $A\uparrow H$. The same tail bound works throughout this step. Indices $j<0$ give zero, including the possible scale with $x_{-1}=0$. This proves (4).

The left side of (4) is at least a constant times $\sqrt p$ by taking $j=1$ in (1). On the right, with $v=x_j-d>0$, each term is at most a constant times
$$
 \sqrt p\,e^{-d} e^{-(1-2p)v}\sqrt v .
$$
The sum of the factors depending on $v$ is bounded uniformly since $\ell\ge\ell_->0$ and $1-2p\ge26/27$. Thus $e^d$ is uniformly bounded. $\square$

## First-order constants

For $\ell\in I_b=[(\ln b)/3,27(\ln b)/80]$ define $D(\ell,t)$ by
$$
 \max_{j\ge0} e^{-x_j}\sqrt{x_j}
   = \sum_{j\ge0} e^{-x_j}\sqrt{(x_j-D(\ell,t))_+}.
 \tag{5}
$$
At zero the sum strictly exceeds the maximum. The sum decreases continuously and strictly to zero as the argument increases to infinity. This gives a unique positive root, continuous in $(\ell,t)$ by uniform tail convergence, strict monotonicity and continuity of the maximum. Set $D_b=\max_{\ell\in I_b,\,0\le t\le1} D(\ell,t)$.

Under the hypotheses of Section 2, along any family with $p\downarrow0$,
$$
 \limsup \frac{\ln(H/h)}p\le D_b,\qquad
 2.211<D_2<2.212,\qquad 1.583<D_4<1.584 .
 \tag{6}
$$
Indeed extract a subsequence on which $d$ tends to its upper limit and $(\ell,t)$ converges. Divide (4) by $k(0)\sqrt p$. For bounded $x$ the expansion in (1) gives uniform convergence of $W_0(px)/(k(0)\sqrt p)$ to $\sqrt{x_+}$. For the right side the summable majorant follows from (1) with $x_j-d\le x_j$ and decay $e^{-26x_j/27}$. Passing to the limit for every left-hand index gives the inequality in (5) with the maximum at most the sum for the limiting $d$. This proves the first claim. This argument takes the denominator limit first for each fixed parameter choice. No rate of approximation relative to $p$ is required.

Here are details of the integer certificate for (6). Use $\ln2=2\operatorname{arctanh}(1/3)$ and bound the tail after twelve terms by a geometric series. This puts $I_2$ inside $[0.231049,0.233938]$ and $I_4$ inside twice that interval. Subdivide the product with $[0,1]$ into closed boxes. On each box enclose each $x_j$ by its endpoint values. For the left side use the largest of the first five individual lower bounds, taking the smaller endpoint value in each range. On the right use the first 200 individual upper bounds, evaluating at the point closest to $d+1/2$ in each range, with $d$ the proposed upper bound. Both rules follow from unimodality. The omitted tail is below $10^{-8}$ since each term is at most $e^{-0.115j}$. The checker obtains strict separation on 487 boxes for base two and 135 for base four.

For the lower bounds on $D_b$, at $(\ell,t)=(0.231050,0.713)$ and $(0.462100,0.657)$ respectively, the first 200 terms on the right at the proposed lower bound exceed the full left maximum by more than $10^{-4}$. These are witnesses for (5) alone. The checker encloses square roots with integer square roots and exponentials by applying $1-u\le e^{-u}\le1/(1+u)$ at $u=x/2^{40}$ followed by forty outward-rounded squarings. This certifies the scalar bounds without assuming that a particular progression or placement realizes the maximizing pair.

# A matching order under the summability hypothesis

Write $P_Q=\sup_\xi M_Q(\xi)$, independent of the first shifts, $\alpha=1-2p$ and $d_Q=l_Q\min(1,U^{-\alpha})$. In this section assume
$$
 \sum_{Q:\,P_Q>h/2} Qg(d_Q)<\infty .
 \tag{7}
$$

**Theorem.** There exists $c>0$ independent of $p,\tau,h$ and the gauge such that under (7) one first sequence suppresses the whole interval
$$
 (h e^{-cp},h e^{cp}).
$$
In fact the union of the exact level sets over this interval has zero Hausdorff $g$-measure. This construction needs (7) alone in the irrational setting. When (3) also holds, the two results establish order $p$ for the largest possible logarithmic width, allowing choice of the first sequence.

**Proof.** Denote the two levels by $w=h e^{-cp}$ and $v=h e^{cp}$. We take $c$ small enough that $w>h/2$. For large $Q,U$ we will arrange that $w<M_Q<v$ is covered in one scaled period by two intervals of lengths $O_{p,h,\tau}(U^{-\alpha})$. All sufficiently large thresholds for $Q,U$ in this proof can depend on $p,h,\tau$. The uniform assertion is about the constant $c$ in the height window.

Use the availability and translation argument of *Worst-case gauge law*. For $T$ bounded below and $T\le C_{\rm band}U$ all progression values are selected for this convergent eventually. In the scaled period a first shift can move the profile to any position since $m\eta_N$ can attain any residue modulo one. Different blocks can be moved independently and each selects at most one fraction. Take closed superlevels at $v,w$ as inner and outer intervals respectively, allowing empty intervals and points. Their lengths for $|z|$ small are
$$
 L_T=T^{-1}W_z(y_T-cp),\qquad
 O_T=T^{-1}W_z(y_T+cp),\qquad
 y_T=p\ln(T/T_h)+\ln(m(z)/m_0).
$$
Here $O_T$ denotes a length. At equality to the peak the closed superlevel is a point and the formula still gives its length.

## A uniform starting margin

Choose $0<a<\ell_-/4$ sufficiently small as below, then $0<c<a/4$. Take $\delta=\delta(p)>0$ below the band constant so that for $T\le\delta U$ the sections are in the neighborhood of Section 1 and $|\ln(m(z)/m_0)|\le ap/4$. This is possible since $|z|=DT/U$ and $m$ is continuous. The first progression value $T_0$ with $x_0=\ln(T_0/T_h)\ge a$ satisfies $a\le x_0<a+\ell$. It and its predecessor are in this range and available for sufficiently large $Q,U$.

All values preceding $T_0/\lambda$ have $y_T/p\le a-\ell+a/4<-c$ and empty outer intervals. The starting inner length is positive and $\gg\sqrt{pa}/T_0$ by (1). If the predecessor has a nonempty outer interval then $x_0-\ell\ge-c-a/4$, so $y_{T_0}/p-c\ge\ell_- -2c-a/2\ge\ell_-/2$. Consequently
$$
 L_{T_0}\gg T_0^{-1}\sqrt{p\ell_-},\qquad
 O_{T_0/\lambda}\ll \lambda T_0^{-1}\sqrt{pa}.
$$
The second inequality uses $x_0-\ell<a$. The constants here are independent of $a,c$ by (1). Choose $a$ so small that the second length is less than the first whenever the predecessor contributes. Place its outer interval inside the starting inner interval.

## Alternating the ends

For consecutive progression values $T_0\le T\le\delta U$ we have $y_T\ge3ap/4$. For any two such values up to two steps apart the ratio of their inner lengths is between $1/K$ and $K$ for one $K\ge1$ independent of $c,p,h,\tau$. Indeed $y_T-cp\ge ap/2$ and the difference of the two arguments is at most $p(2\ell_++a/2)$. Their ratio and the ratio of their exponentials are bounded both ways. Apply (1) and use the bounded ratio of scales. By (2) we can now fix $c$ sufficiently small, uniformly in these parameters, so that
$$
 0\le O_T-L_T\le L_T/(2K)
$$
throughout this range.

Start with the inner interval at $T_0$. Add each next inner interval by touching the right end of the connected inner union, then the left end, alternating thereafter. The old outer extension on the side being enlarged is bounded by the excess length from the last visit to that end, at most two steps earlier. It is covered by the new inner interval since that excess is at most half the new length. The new outer interval cannot protrude past the opposite end, since its excess is at most half the preceding inner length and the union already contains that much length. This proves the extension bound inductively, including the initial visits using the starting interval at both ends.

The total length stays bounded for fixed parameters by summing the bound $O_w(T^{-\alpha})$ over the progression from $T_0$ onwards. Thus these placements fit in one period for large $Q$. The last two values are comparable to $U$ for large $U$, leaving outer extensions of length $O_{p,h,\tau}(U^{-\alpha})$ at each end. Any remaining copy with $T>\delta U$ has outer length of this same order even at a degenerating section, by the decay bound. Place each such outer interval inside the starting inner interval, whose length has a positive lower bound for fixed parameters. All points with $w<M_Q<v$ lie in the two stated extensions.

## A single null cover for the whole window

On denominators with $U$ below the fixed threshold choose placements arbitrarily. For those with $P_Q>h/2$ and bounded $U$, the superlevel above $w$ uses only boundedly many scales since $T$ is bounded below and $T\le C_{\rm band}U$. Its cover uses $O(Q)$ intervals of length $O(l_Q)=O(d_Q)$ in the original variable. For large $U$ the two extensions per period give at most $2Q$ intervals of length $O(d_Q)$. The total gauge cost is finite by (7) and slow variation. Every point whose limsup belongs to $(w,v)$ has $w<M_Q<v$ infinitely often, since the limsup at positive heights equals that of the grouped maxima by *Simultaneous height spectrum*. Each such denominator satisfies $P_Q>h/2$. The diameters tend to zero, so the tail covers prove the null assertion simultaneously for all those points. $\square$

# Scope and verification

Conditions (3) and (7) can hold together at the level of the arithmetic tests, even for arbitrarily small $p$ with one abstract irrational. For example, take $L=1$ and after a finite continued fraction prefix choose the next partial quotient to be $Q^Q$, starting at $Q\ge2$. The next denominator $Q'$ is at least $Q^{Q+1}$. For each fixed $p>0$ in our range,
$$
 U>Q' Q^{1-1/p}\ge Q^{Q+2-1/p},\qquad
 Qg(d_Q)=U^{-\alpha p}\quad\text{eventually}.
$$
Thus $u_Q\to0$ and the latter terms are summable even over all convergent denominators. This is a conditional illustration of the two tests. No arithmetic type has been established for either actual optimizer. Under (3) independent uniform first translations almost surely have no suppressed heights by *Exact positive heights*. Section 3 allows a sequence tailored to $h,p$ and the other parameters. It gives no uniform positive width for every prescribed sequence.

The constants in (6) refer to the comparison of a maximum with a sum. The comparison allows all the inner lengths to add without overlap. We have not established sharpness of those constants for placements. For two individual suppressed heights one can use *A universal ratio bound for suppressed heights* without assuming suppression between them.

The original recursion has both shifts zero and shares the normalized limsup at that pair by the absolute error estimate of *Dual sums*. The measure results do not identify that point, and we assume no equidistribution on its prescribed orbit.

## Reproducibility

With Python 3.10 or later and assertions enabled, run

    python3 verify_worst_heights.py | diff - worst-heights-checks.txt
    python3 verify_height_spectrum.py | diff - height-spectrum-checks.txt
    python3 verify_height_gaps.py | diff - height-gaps-checks.txt
    python3 verify_interval_width.py | diff - interval-width-checks.txt

The last comparison certifies the strict enclosures for the two scalar constants in (6) as described in Section 2. The limiting arguments and the uniform choice of the window in Section 3 rely on the proofs above.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ and the approximation parameter $U$ are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
