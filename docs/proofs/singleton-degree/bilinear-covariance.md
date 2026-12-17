# A bilinear moment bound

Let $e(t)=\exp(2\pi\mathrm i t)$, $P(t)=\sum_{j=0}^k\alpha_j t^j$ with real coefficients, and
$$
 B=\frac1{Y^2}\sum_{1\le x,y\le Y}e(P(xy))
$$
for positive integer $Y$. Let $J_{s,k}(Y)$ be the classical Vinogradov mean value in *One-shift covariance by Vinogradov mean values*. For any positive integer $s$ write $M_j=sY^j$ and
$$
 T_j=\sum_{|d|\le2M_j}
 \min\left(2M_j+1,\frac1{2\|\alpha_j d\|}\right),
$$
using the first entry at integral arguments. The norm denotes distance to the nearest integer.

**Lemma.** We have the product estimate
$$
 |B|^{8s^2}\le
 \left(\frac{J_{s,k}(Y)}{Y^{2s}}\right)^2
 \prod_{j=1}^k T_j. \tag{1}
$$
Always $T_j\le15 M_j^2$. When $0<|\alpha_j|\le1/(4M_j)$ we also have
$$
 T_j\le 3 M_j+\frac{1+\ln(2M_j)}{|\alpha_j|}. \tag{2}
$$

**Proof.** Take $2s$ independent uniforms $z_i$ in $\{1,\ldots,Y\}$. Let $R(v)$ be the probability that the vector of signed power sums has entries
$$
 v_j=\sum_{i=1}^s(z_i^j-z_{s+i}^j),\qquad 1\le j\le k .
$$
This law is supported on $|v_j|\le M_j$, and $\max_v R(v)=R(0)=J_{s,k}(Y)/Y^{2s}$ by Fourier inversion of the nonnegative absolute moment. Jensen's inequality over $x$, followed by expansion over the $y$ variables, gives
$$
 |B|^{2s}\le\sum_v R(v)\frac1Y\sum_x e\left(\sum_j\alpha_j v_j x^j\right).
$$
The right side is real and nonnegative. Apply Jensen again with weights $R(v)$ and expand the moment over the $x$ variables. Then
$$
 |B|^{4s^2}\le \sum_v R(v)\sum_w R(w)e\left(\sum_j\alpha_j v_jw_j\right).
$$
Square by Cauchy–Schwarz in $v$, using $\sum_v R(v)^2\le R(0)$ and summing the squared inner expression over the full integer box. Expand with $w,w'$ and bound each geometric sum in $v_j$ by the minimum in $T_j$ at $d=w_j-w'_j$. For each fixed $w'$ use $R(w)\le R(0)$ and sum all possible differences in the product box. Finally $\sum_{w'}R(w')=1$, giving (1). The trivial bound follows by counting terms. Under the smallness assumption in (2), the norm equals $|\alpha_j d|$ on this box, so the harmonic sum gives (2). $\square$

# Saving from several coefficients

Put $H\to\infty$, $Y=\lfloor\exp(H/10)\rfloor$ and $k\to\infty$ with $k=o(\sqrt H)$. Use $s=16k^2$. Suppose a set $\mathcal J$ of at least $k/100$ indices $j\in[k/3,k]$ satisfies
$$
 -0.17 jH-o(H)\le\ln|\alpha_j|\le -0.13 jH+o(H), \tag{3}
$$
with uniform errors. Then, for all sufficiently large $H$,
$$
 |B|\le \exp\left(-\frac{H}{40960000\,k^2}\right)=o(1). \tag{4}
$$

**Proof.** Let $K=k(k+1)/2$. We use the intermediate estimate in Section 1 of *One-shift covariance by Vinogradov mean values*, abbreviated *Vinogradov*. At iteration $i=16k$ the moment index is $ik=16k^2$ and the defect in the exponent of $Y$ is $D=K(1-1/k)^{16k}$. This iteration is within the preceding induction for all sufficiently large $k$, since $\ln(16K)\to\infty$. Thus
$$
 \frac{J_{s,k}(Y)}{Y^{2s}}\le
 \exp(20k^3\ln(2k)+160 k^3) Y^{-K+D},
 \qquad D\le k^2\,2^{-16}. \tag{5}
$$
Using a small fixed fraction of $k^2$ as defect keeps the moment index proportional to $k^2$.

Uniformly in $1\le j\le k$ we have $\ln M_j=jH/10+o(H)$ and $\ln(1+\ln(2M_j))=o(H)$. For $j\in\mathcal J$, $|\alpha_j| M_j\le\exp(-0.03jH+o(H))<1/4$, so (2) yields
$$
 \frac{T_j}{M_j^2}
 \le 3/M_j+\frac{1+\ln(2M_j)}{|\alpha_j|M_j^2}
 \le\exp(-0.02 jH).
$$
The other indices use the trivial estimate. Since $\sum_{j\in\mathcal J} j\ge k^2/300$,
$$
 \prod_j T_j\le15^k s^{2k}Y^{2K}\exp(-k^2 H/15000).
$$
In (1) the factor $Y^{2K}$ cancels. In logarithmic units the remaining loss from $Y^{2D}$ is at most $k^2H/(5\cdot2^{16})$. The other costs are at most
$$
 40k^3\ln(2k)+320k^3+k\ln15+2k\ln s=o(k^2 H).
$$
As $1/15000-1/(5\cdot2^{16})>1/20000$, this gives $|B|^{8s^2}\le\exp(-k^2H/20000)$ eventually. Taking the indicated root proves (4). $\square$

# Deterministic covariance theorem

Use the notation of *Vinogradov* with $\Lambda=\lambda_0 b^N$ for $b=2,4$, $\epsilon\to0$ and
$$
 H=\ln(1/\epsilon),\qquad \mu=\Lambda\epsilon^2 .
$$
The exact normalized masses are $a_s=\epsilon^{-3}\Pr_U(X_{\eta,\xi}(U)\le L_b+s\epsilon)$ using logarithmic density $1/(u\ln b)$ on $[1,b]$. Here $s,t$ denote positive thresholds, independently of the moment index in Sections 1 and 2. The first shift $\eta$ is prescribed independently of the uniform second shift $\xi$, and may vary by block. Compare with independent uniform translations in both active phases, using the same translations at both thresholds. Write
$$
 \Delta_{st}=\mu\left(\operatorname{Cov}_\xi(a_s,a_t\mid\eta)
                      -\operatorname{Cov}_{\eta,\xi}(a_s,a_t)\right).
$$

**Theorem.** For the two optimizer geometries, uniformly in the prescribed first shift and over thresholds in each compact subset of $(0,\infty)$,
$$
 \boxed{\Delta_{st}=o(1)\quad\text{if}\quad
       \mu\to\infty,\qquad\ln\mu=o(H^{3/2}).} \tag{6}
$$
Both rational and irrational limiting velocity ratios are included, with no restriction on irrational approximation.

## The phase on a lattice line

It suffices to treat subsequences with $\ln\mu/H\to\infty$, since the case of bounded $\ln\mu/H$ is covered by *Vinogradov* and every sequence admits a further subsequence of one of these types. Recall the exact reduction (5) of that paper. On a fixed rectangle $\mathcal B$ in $\delta\le x\le T$ with bounded $y$ and $\delta>0$, for a fixed nonzero integer $l$, we must prove
$$
 \epsilon\sum_{\mathcal L_\epsilon\cap\mathcal B} e(\Phi_l(x,y))=o(1),
 \qquad
 \mathcal L_\epsilon=\{(\epsilon h,p-\sigma h):h,p\in\mathbb Z\}.
 \tag{7}
$$
Here $\sigma$ is the limiting velocity ratio and $w$ is the inverse of the slope of the second phase as a function of the first phase in unshifted lifts. The exact phase is
$$
 \Phi_l(x,y)=l\int_0^1
 \left[w\left(\sigma+\epsilon\frac{y+\tau l}{x}\right)-w(\sigma)\right]d\tau.
$$
The reduction holds without a growth cap. Its bounded equicontinuous weights can be approximated uniformly by constants on fixed subrectangles, since the point count is $O(1/\epsilon)$. The outside factors depending on $\eta$ have modulus one. There are finitely many terms at fixed cutoffs with scaled remainder $O(T^{-2})+o_{\delta,T}(1)$, so it suffices to prove (7) and then let $T$ grow.

Take a primitive step $(\epsilon d,p'-\sigma d)=\lambda(u,v)$ with $d\ge1$, $u^2+v^2=1$ and $\epsilon\le\lambda\le C\sqrt\epsilon$. At irrational slope use Dirichlet approximation up to $\lfloor1/\sqrt\epsilon\rfloor$ and divide out common factors. At rational slope of denominator $Q$ take the horizontal step $(Q\epsilon,0)$. On each line $R_0=vx-u(y+l/2)$ is constant. For irrational slope discard lines with $|R_0|<\zeta$ for a small fixed $\zeta>0$. Adjacent lines have spacing $\epsilon/\lambda$ by primitivity. The normalized cost of discarded lines is therefore $O(\epsilon/\lambda+\zeta)$ since each line has $O(1/\lambda)$ points. We have $\epsilon/\lambda\to0$ by irrationality, since otherwise bounded positive denominators would have errors tending to zero. For rational slope retain every level. The nonzero values of $|R_0|$ are then at least $1/(2Q)$.

Let $F$ denote the exact phase restricted to a retained line, with parameter counting steps. Define $\theta,r$ by
$$
 \begin{array}{c|cc}
 &\theta&r\\ \hline
 |R_0|\text{ bounded below}
    &-\ln(\lambda u)/H&\ln(\mu/(\epsilon u))/(\theta H)\\
 y=-l/2\text{ on a rational horizontal line}
    &-\ln\lambda/H&\ln\mu/(\theta H).
 \end{array}
$$
Since $\epsilon\le\lambda u\le\lambda\le C\sqrt\epsilon$ and $\epsilon/u=\lambda/d$, we have
$$
 1/2-o(1)\le\theta\le1,\qquad r\to\infty,\qquad r=o(\sqrt H).
$$
In particular $\ln(1/u)=O(H)$. Take the degree $k=\lceil 2r\rceil$.

For all $2\le j\le k+1$, uniformly on the retained segment,
$$
 \ln\left|\frac{F^{(j)}}{j!}\right|=\theta H(r-j)+o(H).
 \tag{8}
$$
We detail why the larger degree is permitted here. The analytic inverse estimate of *One-shift covariance beyond polynomial growth*, Section 3, gives $|w^{(j)}|\le\Lambda C^{j+1}j!$ on a common slope neighborhood, $w'(\sigma)/\Lambda\to1/A>0$ and $w''(\sigma)/\Lambda\to-B_3/A^3\ne0$, writing $B_3$ for the cubic constant called $B$ there. For nonzero retained $R_0$, the chain identity of that paper gives
$$
 \frac{F^{(j)}/j!}{(\mu/\epsilon)\lambda^j u^{j-1}(-1)^{j-1}l/x^{j+1}}
 =R_0/A+o(1)+O\left((1+C'\lambda)^{j-1}-1\right).
$$
Indeed the term from the first derivative of $w$ uses its uniform normalized convergence over the shrinking slope range. Each higher derivative of order $a$ costs a factor bounded by a constant times $\binom{j-1}{a-1}(C'\epsilon/u)^{a-1}$ there, by factorial cancellation. The error tends to zero because $k\lambda\to0$. The denominator's scale $(\mu/\epsilon)\lambda^j u^{j-1}$ equals $\exp(\theta H(r-j))$, and the remaining factor involving $x$ has logarithm $O(j+1)$ in absolute value.

On the reflected line the first Taylor term in the inverse slope integrates to zero. The expansion on a fixed complex neighborhood of $[\delta,T]$ from that paper gives
$$
 \Phi_l(x,-l/2)/\mu=\frac{l^3 w''(\sigma)}{24\Lambda x^2}+O(\epsilon).
$$
The remainder after $j$ differentiations in $x$ is $O(\epsilon C^j j!)$ by Cauchy's estimate. Relative to the nonzero leading derivative this is $O(\epsilon C_1^{j+1})=o(1)$ for our orders. Converting to step units contributes $\lambda^j$, so the scale is $\mu\lambda^j=\exp(\theta H(r-j))$, again with logarithmic error $O(j+1)$. This proves (8) in both cases.

## Shifts by products

Write $I$ for the consecutive integers on the retained segment and $I'$ for those with $n+Y^2\in I$, using $Y=\lfloor\exp(H/10)\rfloor$. For each $1\le a,b'\le Y$, the translate $I'+ab'$ lies inside $I$ and omits at most $Y^2$ integers. Consequently
$$
 \left|\sum_{n\in I}e(F(n))\right|
 \le Y^2+\sum_{n\in I'}
 \left|\frac1{Y^2}\sum_{a,b'=1}^Y e(F(n+ab'))\right|.
 \tag{9}
$$
This also holds if $I'$ is empty. The first term is $o(1/\lambda)$ as $\lambda\le C\exp(-H/2)$.

At each $n\in I'$ approximate $F(n+z)$ for $0\le z\le Y^2$ by its degree $k$ Taylor polynomial $P_n(z)$. By (8) the absolute error is bounded by
$$
 \exp\left(\theta H(r-k-1)+(k+1)H/5+o(H)\right).
$$
Since $r\le k/2$ and $\theta\ge0.49$ eventually, this is at most $\exp(-0.04 kH)$ for all sufficiently large $H$. Thus the replacement costs $o(1)$ in each normalized inner sum.

For every integer $j$ in
$$
 \mathcal J=\left[\frac{r}{1-0.13/\theta},
                      \frac{r}{1-0.17/\theta}\right]\cap\mathbb Z
$$
we have $0.13\le\theta(1-r/j)\le0.17$. The interval lies inside $[r,2r]$ and has length at least $0.04r$ since $\theta\le1$. Thus for large $r$ it contains at least $k/100$ integers, all at least $k/3$. Formula (8) gives precisely (3) for the coefficients of $P_n$ in these degrees. Applying (4) to the inner sum in (9), the contribution of each retained line is bounded by
$$
 Y^2+O(1/\lambda)
 \left(\exp(-H/(40960000 k^2))+O(\exp(-0.04kH))\right)
 =o(1/\lambda).
$$
All bounds are uniform for the retained lines at fixed rectangle, $l$ and $\zeta$. The rectangle meets $O(1+\lambda/\epsilon)$ lines. Multiplication by $\epsilon$ after summing gives $o(1)$, and we then let $\zeta\downarrow0$ in the irrational case. This establishes (7) and hence (6). $\square$

# Critical transition and limits of the estimate

For any fixed $\mu_0>0$, on $\mu\ge\mu_0$ and $\ln\mu=o(H^{3/2})$ the full expansion is
$$
 \mu\operatorname{Cov}_\xi(a_s,a_t\mid\eta)-E_{st}
 =
 \begin{cases}
 C_\infty(s,t)+o(1)&\sigma\ \text{irrational},\\
 C_Q(s,t)+R_\mu(s,t)+\mathcal I_\mu(s,t;\eta+w_*)+o(1)
   &\sigma\ \text{rational}.
 \end{cases} \tag{10}
$$
Here $E_{st}$ is the exceptional logarithmic term of *Critical covariance*, with its common threshold cutoff. The continuum, rational finite part and critical Fresnel terms are (1), (3) and Section 1 of that paper. The reflected rational term is (5) of *Critical covariance with one prescribed translation*, with exact center $w_*=w(\sigma)$. On bounded positive ranges this follows from that paper. On sequences with $\mu\to\infty$ apply (6) together with the two-shift expansion and the uniform bound $\mathcal I_\mu=O(1/(Q\mu))$ from *One-shift covariance at growing scales*. Together the two cases give (10) by subsequence extraction, uniformly under any upper envelope $\ln\mu\le g(H)$ with $g(H)=o(H^{3/2})$. Both critical corrections vanish as $\mu\to\infty$.

For $\ln\mu$ comparable to $H^{3/2}$, the degree used in (9) is comparable to $\sqrt H$. The exponent $H/(40960000k^2)$ then stays bounded. The proof no longer gives $o(1)$ by absolute summation over the base points. This is a limitation of the estimate. We have no example of failure there. For arbitrary growth, the earlier $\Delta_{st}=O(1)$ bound and the mean square criterion in *One-shift covariance at growing scales* remain valid.

# Reproducible checks and interpretation

From the proof directory with Python 3.10 or newer and assertions enabled, run

    python3 verify_vinogradov_covariance.py |
        diff - vinogradov-covariance-checks.txt
    python3 verify_bilinear_covariance.py |
        diff - bilinear-covariance-checks.txt

The second checker computes the signed power sum distribution exactly and tests (1) including the intermediate Jensen bound. It uses all coefficient vectors with entries $0,1/4,1/2,3/4$ in degrees 1 through $k$. The constant phase is immaterial. Fourth roots of unity allow integer counts and exact rational arithmetic.

| $Y$ | moment index | degree | central count | coefficient vectors |
|---:|---:|---:|---:|---:|
| 4 | 1 | 2 | 4 | 16 |
| 3 | 2 | 2 | 15 | 16 |
| 3 | 1 | 3 | 3 | 64 |

It also checks the coefficient interval with four values of $r$ and 52 rational values of $\theta$ from $0.49$ to 1. The exact margin before absorbing lower-order costs is
$$
 1/15000-1/(5\cdot2^{16})=7817/122880000>1/20000.
$$
The analytic estimates justify arbitrary increasing degree in the stated regime. The sample checks do not specify an effective first block.

We do not determine either optimizer's arithmetic type. The translations are shared across thresholds and the uniform translations may be held fixed across blocks. These are marginal probability statements, separate from logarithmic sampling of $U$ inside each block. We assume no equidistribution on the admissible block orbit and draw no conclusion about typical behavior at zero second shift.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The variance over translations gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
