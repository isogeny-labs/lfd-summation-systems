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
