# A classical mean value estimate with degree dependence

Write $e(t)=\exp(2\pi\mathrm i t)$ and, for integers $k\ge2$, $X\ge1$, put
$$
 f(\alpha)=\sum_{x=1}^X e\left(\sum_{j=1}^k\alpha_j x^j\right),\qquad
 J_{s,k}(X)=\int_{[0,1]^k}|f(\alpha)|^{2s}\,d\alpha,\qquad
 K=k(k+1)/2.
$$
By orthogonality this counts ordered solutions of the first $k$ power sum identities between two lists of length $s$. We give a classical congruence argument so the degree dependence of the constants is visible.

**Lemma.** Let $t=\lceil k\ln(16K)\rceil$, $s=tk$. With $C=70$,
$$
 J_{s,k}(X)\le \exp(C k^3\ln(2k))\, X^{2s-K+1/16}. \tag{1}
$$

**Proof.** Suppress $k$ on the integral. For $0\le i\le t$ use the exponents $s_i=ik$, $D_i=K(1-1/k)^i$. We prove
$$
 J_{s_i}(X)\le C_i X^{2s_i-K+D_i},\qquad
 C_i=\exp(C_0 k^3\ln(2k)+C_1 i k^2)
$$
for $C_0=20$, $C_1=10$. This holds at $i=0$. Write $C_2=1024$. For $X\le (C_2 k^6)^k$ the trivial bound $J_{s_i}(X)\le X^{2s_i}$ suffices since $K\ln X\le 11k^3\ln(2k)$. This cost is paid once in $C_i$.

Now suppose $X>(C_2 k^6)^k$ and pass from $s_i=S$ to $s_{i+1}=S+k$. Set $J=J_{S+k}(X)$. We first remove solutions with a repeated entry among the first $k$ variables on the left. Their number is at most
$$
 \binom{k}{2}X J_{S+k-1}(X)\le k^2 X J^{1-1/(S+k)}.
$$
For each equality the two factors become $f(2\alpha)$, bounded by $X$, and the last inequality is Hölder's. If this accounts for at least half of $J$, we have $J\le(2k^2 X)^{S+k}$. This suffices since $K-D_{i+1}\le(i+1)K/k\le S+k$ and $t\le5k\ln(2k)$ gives $(S+k)\ln(2k^2)\le10 k^2\ln^2(2k)\le10k^3\ln(2k)$.

Otherwise choose $k^3$ primes in $[z,16z]$ for $z=X^{1/k}$. We justify availability directly. Let $\vartheta(z)=\sum_{p\le z}\ln p$ over primes. The divisibility of $\binom{2n}{n}$ by all primes in $(n,2n]$ and summation at powers of two give $\vartheta(z)\le4z\ln2$. Conversely for $M=2\lfloor8z\rfloor$,
$$
 M\ln2-\ln(M+1)\le\ln\binom{M}{M/2}
 \le\vartheta(M)+\sqrt M\ln M .
$$
Indeed the factorial valuation formula charges at most one copy of $\ln p$ per prime power up to $M$, and higher powers occur only for $p\le\sqrt M$. For $M\ge16384$ the two error terms together are below $M\ln2/3$ by monotonicity after division by $M$. Thus $\vartheta(16z)-\vartheta(z)\ge6z\ln2$. This supplies at least $k^3$ primes since $\ln(16z)\le\sqrt z$ and $z\ge1024k^6$. For any distinct $k$ entries the product of their pair differences is nonzero with absolute value at most $X^{k(k-1)/2}$. Thus at least one of the chosen primes separates all entries modulo that prime. For some $p$ at least $J/(2k^3)$ solutions have this property. Write $F_p$ for the part of $f^k$ restricted to ordered tuples of pairwise distinct residues modulo $p$. Orthogonality and Cauchy–Schwarz give
$$
 \frac{J}{4k^6}\le\int |F_p|^2|f|^{2S}.
$$
Indeed the restricted count is the inner product of $F_p f^S$ and $f^{S+k}$. Split $f$ into residue sums $f_\xi$ modulo $p$. For $S\ge1$, Hölder bounds the right side by $p^{2S-1}\sum_{\xi\bmod p}\int |F_p|^2|f_\xi|^{2S}$. For $S=0$ use the same expression with the zeroth powers equal to one.

In each integral the two restricted $k$-tuples $x,y$ satisfy
$$
 \sum_l(x_l-\xi)^j\equiv\sum_l(y_l-\xi)^j\pmod{p^j},
 \qquad 1\le j\le k .
$$
Indeed translating both lists by $-\xi$ preserves the full identities and the remaining variables become multiples of $p$. For each $x$ there are at most $k!\,p^{k(k-1)/2}$ possible $y$. To see this, lift the target moments independently to modulus $p^k$, with at most $\prod_j p^{k-j}$ choices. Modulo $p$ the moments determine the multiset by Newton identities since $p>k$. For each ordering the Jacobian of the moments is invertible modulo $p$ by the Vandermonde determinant and distinctness. Lifting one digit at a time solves an invertible linear system at each step. Each residue modulo $p^k$ occurs at most once in the original interval since $p^k\ge X$.

For fixed $x,y$ the remaining variables, after translation and division by $p$, lie in a common interval of at most $\lceil X/p\rceil$ consecutive integers. The prescribed differences of power sums have at most $J_S(\lceil X/p\rceil)$ solutions by orthogonality and the triangle inequality, also after translating this shorter interval. Combining gives
$$
 J\le4k^6 k!\,X^k p^{2S+k(k-1)/2} J_S(\lceil X/p\rceil).
$$
The exponent $2S-K+D_i$ is between zero and $10k^2\ln(2k)$, so replacing $\lceil X/p\rceil$ by $X/p$ in its power costs at most $\exp(1)$ since $10k^2\ln(2k)p/X\le160k^2\ln(2k)/z^{k-1}\le1$. The remaining power of $p$ is $k^2-D_i$, bounded using $p\le16X^{1/k}$. The resulting exponent of $X$ is
$$
 k+2S-K+D_i+(k^2-D_i)/k=2(S+k)-K+D_{i+1}.
$$
The extra factor per step is at most $4 k^6 k!\exp(1)16^{k^2}\le\exp(10k^2)$. This proves the induction, and $D_t\le K\exp(-t/k)\le1/16$ gives (1). $\square$

# From moments to short polynomial sums

We use the separation obtained by translating the summation interval. Only the next-to-leading coefficient needs to separate, so a one-dimensional sampling argument suffices.

**Lemma.** Let $P$ be real of degree $k\ge3$ with leading coefficient $\alpha$, and $Y\ge4$ an integer. Suppose
$$
 Y^{1-k}\le k|\alpha|,\qquad k|\alpha|\sqrt Y\le1/2.
 \tag{2}
$$
Put $d=k-1$, $K_d=d(d+1)/2$ and take $s=d\lceil d\ln(16K_d)\rceil$. Then
$$
 \frac1Y\left|\sum_{n=1}^Y e(P(n))\right|
 \le \frac2{\sqrt Y}
 +\exp\left(\frac{80 k^3\ln(2k)-(7/16)\ln Y}{2s}\right).
 \tag{3}
$$

**Proof.** Define the trigonometric polynomial
$$
 G(\beta)=\left(\sum_{n=1}^Y
 e\left(\alpha n^k+\sum_{j=1}^d\beta_j n^j\right)\right)^s .
$$
Its squared integral over the $d$-torus is at most $J_{s,d}(Y)$ by orthogonality and the triangle inequality. Its frequencies in coordinate $j$ are between zero and $M_j=sY^j$.

Let $\beta(h)$ be the coefficients of degrees 1 through $d$ of $P(n+h)$ for $1\le h\le L=\lfloor\sqrt Y\rfloor$. Their last coordinates are separated modulo one by at least $Y^{-d}$ by (2), since the increment per shift is $k\alpha$ and the total drift is at most $1/2$. At a fixed last coordinate $v$, Cauchy–Schwarz over the other Fourier indices and Parseval give
$$
 |G(\beta',v)|^2\le \prod_{j<d}(M_j+1)
                   \int |G(u,v)|^2\,du .
$$
For a one-dimensional polynomial $g(v)$ of frequencies from zero to $M_d$, take disjoint arcs of length $Y^{-d}$ centered at the last coordinates $v_h$. Each center value of $|g|^2$ is at most its arc average plus the integral of $2|g'g|$ on the arc. Hence
$$
 \sum_h|g(v_h)|^2\le (Y^d+4\pi M_d)\int |g|^2
$$
by Cauchy–Schwarz and Parseval on $g'$. Apply this inside the preceding integral. We obtain
$$
 \sum_{h=1}^L|G(\beta(h))|^2
 \le 14s(2s)^{d-1}Y^{K_d}J_{s,d}(Y).
$$
The constant terms of the translated polynomials have no effect on absolute values. Each translated sum differs from the original sum by at most $2L$ from the endpoints. Use the smallest absolute translated sum, divide the last bound by $L Y^{2s}$ and apply (1). The factor $1/L\le2/\sqrt Y$ leaves $Y^{-7/16}$ after the defect. The remaining factor $28s(2s)^{d-1}$ fits within $\exp(10 k^3\ln(2k))$ since $s\le5k^2\ln(2k)$. Taking $2s$-th roots proves (3). $\square$

# Application to covariance

Use *One-shift covariance beyond polynomial growth* with $b=2,4$, $\Lambda=\lambda_0 b^N$, $\epsilon\to0$ and
$$
 H=\ln(1/\epsilon),\qquad \mu=\Lambda\epsilon^2 .
$$
Write $a_s=\epsilon^{-3}\Pr_U(X_{\eta,\xi}(U)\le L_b+s\epsilon)$ with scale density $1/(u\ln b)$ on $[1,b]$. Here $s,t$ denote thresholds, independently of the moment indices above. Prescribe $\eta$ arbitrarily, possibly changing it by block, and take $\xi$ uniform on the circle. Compare this to independent uniform $\eta,\xi$ on the two active levels. Both shifts are shared across thresholds. The uniform shifts may be reused across blocks. Set
$$
 \Delta_{st}=\mu\left(\operatorname{Cov}_\xi(a_s,a_t\mid\eta)
                       -\operatorname{Cov}_{\eta,\xi}(a_s,a_t)\right).
$$

**Theorem.** Uniformly over the prescribed first shift and over $s,t$ in a fixed compact subset of $(0,\infty)$,
$$
 \boxed{\Delta_{st}=o(1)\quad\text{for}\quad
  \mu\to\infty,\qquad \ln\mu\le
   \frac1{10}\frac{H^{5/4}}{(\ln H)^{1/4}}.} \tag{4}
$$
This includes every irrational approximation type and the rational case, including reflected pairs. The constant $1/10$ is a sufficient value chosen with slack. The theorem in particular applies when $\ln\mu=o(H^{5/4}/(\ln H)^{1/4})$.

## The exact phase and the two derivative scales

It suffices to consider $\ln\mu/H\to\infty$. On subsequences where the ratio is bounded the result follows from *One-shift covariance at growing scales*. Any sequence admits a further subsequence of one of these types.

We recall the reduction (2) and (3) from *One-shift covariance beyond polynomial growth*. It has no upper growth restriction. For each fixed nonzero integer $l$ it suffices to prove
$$
 \epsilon\sum_{(x,y)\in\mathcal L_\epsilon\cap\mathcal B} e(\Phi_l(x,y))=o(1),
 \qquad
 \mathcal L_\epsilon=\{(\epsilon h,p-\sigma h):h,p\in\mathbb Z\}, \tag{5}
$$
on each fixed rectangle $\mathcal B$ with $0<\delta\le x\le T$ and bounded $y$. The exact action is
$$
 \Phi_l(x,y)=l\int_0^1\left[w\left(\sigma+\epsilon\frac{y+\theta l}{x}\right)
                                  -w(\sigma)\right]d\theta .
$$
Here $\sigma$ is the limiting velocity ratio and $w$ inverts the slope of the second phase as a function of the first. The reduction allows subdivision of the rectangle and constant approximation of the bounded equicontinuous amplitudes because $\epsilon$ times the point count is bounded. The outside factors depending on the first shift have modulus one. Only finitely many sums enter at fixed strip cutoffs, with a scaled remainder $O(T^{-2})+o_{\delta,T}(1)$, so $T$ can be sent to infinity last.

Choose the primitive step $(\epsilon d,p'-\sigma d)=\lambda(u,v)$, $u^2+v^2=1$, $d\ge1$, $\epsilon\le\lambda\le C_0\sqrt\epsilon$ as in that paper. For irrational slope use Dirichlet approximation up to $\lfloor1/\sqrt\epsilon\rfloor$ and divide by common factors. For rational slope of denominator $Q$ take the horizontal step $(Q\epsilon,0)$. Along a line write $F$ for the restriction of $\Phi_l$ with parameter counting steps, so $F^{(j)}=(\lambda\partial)^j\Phi_l$ for $\partial=u\partial_x+v\partial_y$. Use
$$
 R_0=vx-u(y+l/2).
$$
This is constant along the line. In the irrational case discard lines with $|R_0|<\zeta$ for a fixed $\zeta>0$. Adjacent lattice lines have spacing $\epsilon/\lambda$ by primitivity. Thus the discarded cost in (5) is $O(\epsilon/\lambda+\zeta)$ since each line has $O(1/\lambda)$ points. Here $\epsilon/\lambda\to0$, since otherwise a bounded positive denominator would approach exact resonance. In the rational case retain all lines. Those with $R_0\ne0$ have $|R_0|\ge1/(2Q)$.

Set
$$
 b_j=
 \begin{cases}
 (\mu/\epsilon)\lambda^j u^{j-1} & |R_0|\ \text{bounded below},\\
 \mu\lambda^j & y=-l/2\ \text{on a rational horizontal line}.
 \end{cases}
$$
For $2\le j\le 2+O(H^{1/4})$ the needed estimates are
$$
 b_j\exp(-o(H))\le |F^{(j)}|\le b_j\exp(o(H)) . \tag{6}
$$
We justify the increase in derivative order explicitly. Section 3 of the preceding paper gives $|w^{(i)}|\le\Lambda C^{i+1}i!$ on a fixed slope neighborhood and limits $w'(\sigma)/\Lambda\to1/A>0$, $w''(\sigma)/\Lambda\to-B/A^3\ne0$. On nonreflected lines the exact chain rule there gives
$$
 \frac{F^{(j)}}{b_j(-1)^{j-1}l j!/x^{j+1}}
 = R_0/A+o(1)+O\left((1+C'\lambda)^{j-1}-1\right).
$$
The $o(1)$ uses only convergence of the first derivative on the shrinking slope range. The binomial bound follows from $\epsilon/u=\lambda/d\le\lambda$ after cancellation of the factorials of the higher derivatives. It still tends to zero since $j\lambda\to0$. On the reflected line the corresponding analytic expansion is
$$
 \Phi_l(x,-l/2)/\mu=\frac{l^3}{24x^2}\frac{w''(\sigma)}{\Lambda}
                     +O(\epsilon)
$$
on a fixed complex neighborhood of $[\delta,T]$. Cauchy's estimate on the remainder gives $O(\epsilon C^j j!)$ for its $j$-th derivative. Relative to the leading derivative this tends to zero since $\epsilon(C T)^j=o(1)$ for the orders here. In either case $j\ln(j+1)=o(H)$ proves (6), with errors uniform over the retained lines at fixed cutoffs.

## Taylor blocks and the degree budget

Choose the least $k\ge2$ with $b_k\le\exp(-H/4)$. In either case $b_{j+1}/b_j$ lies between $\epsilon$ and $C_0\sqrt\epsilon$ since $\lambda u=\epsilon d$ and the reflected step is $Q\epsilon$. The first scale is at least $\mu\epsilon^2$ and $b_j\le(\mu/\epsilon)(C_0\sqrt\epsilon)^j$. Thus $k\to\infty$ when $\ln\mu/H\to\infty$, and
$$
 k\le\lceil 2\ln\mu/H\rceil+8
 \le (1/5+o(1))(H/\ln H)^{1/4}.
 \tag{7}
$$
Indeed the upper bound on $b_j$ at the indicated order has logarithm at most $-3H+O(j)$, and the indicated order is $o(H)$. By minimality,
$$
 e^{-5H/4}<b_k\le e^{-H/4}.
$$
Take integer blocks of length
$$
 Y=\left\lfloor (e^{H/8}/b_k)^{1/k}\right\rfloor,\qquad
 (3/8+o(1))H/k\le\ln Y\le (11/8)H/k .
$$
Rounding changes $k\ln Y$ by $o(1)$ since $H/k$ dominates $\ln k$. Also $Y=o(1/\lambda)$ since $k\to\infty$.

On each full block take the Taylor polynomial of degree $k$ of $F$ at its first point, using local integer coordinates $1,\ldots,Y$. Its leading coefficient is $\alpha=F^{(k)}(1)/k!$ in those coordinates. By (6), $k\ln k=o(H)$ and the ratio of derivative scales, the absolute Taylor error throughout the block is bounded by
$$
 b_k\exp(-H/2+o(H))Y^{k+1}
 \le \exp(-3H/8+o(H))=o(1).
$$
Here $\ln Y=o(H)$. Thus replacing the phase costs $o(Y)$ in each block. We also have
$$
 |\alpha|Y^k=\exp(H/8+o(H)),\qquad
 |\alpha|\le\exp(-H/4+o(H)).
$$
The first identity implies $k|\alpha|Y^{k-1}\to\infty$ and the second gives $k|\alpha|\sqrt Y\to0$. This proves both separation requirements of (2).

To apply (3), the critical ratio satisfies
$$
 \limsup\frac{80 k^3\ln(2k)}{\ln Y}
 \le 80\cdot(1/5)^4\cdot\frac14\cdot\frac83
 =\frac{32}{375}<\frac14 .
$$
This follows from (7), $\ln(2k)\le(1/4+o(1))\ln H$ and the lower bound on $\ln Y$. The exponent in (3) is therefore at most $-3\ln Y/(32s)$ eventually, with $s$ now the moment index. It tends to negative infinity since $s\le5k^2\ln(2k)$ and $k\to\infty$. This proves a uniform $o(Y)$ bound for full blocks.

On each line the incomplete block contributes at most $Y=o(1/\lambda)$, so each retained line costs $o(1/\lambda)$ uniformly. At most $O(1+\lambda/\epsilon)$ lines meet the rectangle. Multiply by $\epsilon$, sum and let $\zeta$ tend to zero in the irrational case. This proves (5) and hence (4). $\square$

# Critical transition and limitations

For every fixed $\mu_0>0$ take $\mu\ge\mu_0$ with the upper restriction of (4). Write $\mathcal V_{st}=\mu\operatorname{Cov}_{\eta,\xi}(a_s,a_t)$. Uniformly on this range,
$$
 \mu\operatorname{Cov}_\xi(a_s,a_t\mid\eta)=
 \mathcal V_{st}+\mathcal I_\mu(s,t;\eta+w_*)+o(1).
 \tag{8}
$$
Here $w_*=w(\sigma)$ is the exact center. The additional term is zero for irrational $\sigma$ and is the reflected integral (5) of *Critical covariance with one prescribed translation* for rational $\sigma$. For bounded $\mu$ this is precisely that paper's theorem. On each subsequence with $\mu\to\infty$ use (4) and the bound $\mathcal I_\mu=O(1/(Q\mu))$ from *One-shift covariance at growing scales*, uniform on compact threshold sets. Since every sequence admits a further subsequence of one of these types, (8) follows.

To recover the finite part, retain the exceptional direction and normalization of *Critical covariance*. Subtract its term $E_{st}$ from both sides of (8). The joint covariance term then satisfies
$$
 \mathcal V_{st}-E_{st}=
 \begin{cases}
 C_\infty(s,t)+o(1)&\sigma\ \text{irrational},\\
 C_Q(s,t)+R_\mu(s,t)+o(1)&\sigma\ \text{rational}.
 \end{cases}
$$
Here the continuum, finite lattice and Fresnel terms are (1), (3) and Section 1 of *Critical covariance*. In particular $R_\mu\to0$ as $\mu\to\infty$. This expansion also covers arbitrarily large exceptional terms. We do not determine the arithmetic type of either optimizer.

The bound in (4) is sufficient. In the proof, sampling translations of the Taylor block saves a fixed power of $Y$, and we pay an exponential cost with logarithm of order $k^3\ln k$. For larger growth the proof may lose this saving. We have no counterexample at the stated boundary. For unrestricted growth the bounded estimate $\Delta_{st}=O(1)$ and the mean square criterion of *One-shift covariance at growing scales* still apply. The estimates concern marginal translation laws and the separate logarithmic sampling within each block. No equidistribution of an admissible block orbit or typical behavior at zero second translation is inferred.

# Exact checks and scope

Use Python 3.10 or later with assertions enabled in the proof directory.

    python3 verify_superpolynomial_covariance.py |
        diff - superpolynomial-covariance-checks.txt
    python3 verify_vinogradov_covariance.py |
        diff - vinogradov-covariance-checks.txt

The first checker repeats the directed tie and inverse derivative checks. The second enumerates sorted representatives for the distinct-residue tuples on a full residue interval modulo $p^k$, counting all $k!$ orderings. Each target consists of the power sums modulo $p^j$ for $1\le j\le k$. Translation of the interval modulo $p^k$ preserves this test.

| degree | prime | attained targets | multiplicity at every target |
|---:|---:|---:|---:|
| 2 | 3 | 9 | 6 |
| 2 | 7 | 147 | 14 |
| 3 | 5 | 1250 | 750 |

The script also verifies the moment exponent recurrence with exact fractions for powers of two from 2 through 128 and for degree 3. It checks (2) at $Y=2^{4k}$, $\alpha=Y^{2-k}$ for $3\le k\le128$ and evaluates the limiting cost comparison by rational arithmetic. These finite tests support the identities. The proof treats unbounded degrees without relying on a numerical cutoff.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The variance over translations gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
