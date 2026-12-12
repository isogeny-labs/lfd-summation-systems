# Differencing with a growing derivative order

We start with the loss in the exponential sum estimate needed for the lattice lines of *One-shift covariance at growing scales*. Write $e(t)=\exp(2\pi\mathrm i t)$.

**Lemma.** Let $m\to\infty$, $m\le\ln N_0$, and let $j\ge2$ be an integer with $2^j=o(m)$. Suppose a real $C^j$ phase $F$ on an interval of length at most $C N_0$ satisfies
$$
 b e^{-m/16}\le |F^{(j)}|\le b e^{m/16},
 \qquad N_0^{-j} e^m\le b\le e^{-m}.
$$
Here exponentials written with superscripts use the real exponential function. Uniformly for these phases,
$$
 \frac1{N_0}\left|\sum_n e(F(n))\right|
 \ll_C \exp(-c m/2^j)
$$
for an absolute $c>0$, summing over the integers in the interval.

**Proof.** A second derivative between $a$ and $A$ in absolute value, with $0<a\le A\le1/4$, gives a normalized bound
$$
 \ll_C (A+1/N_0)/\sqrt a .
$$
Indeed the derivative is monotone and passes within $\sqrt a$ of at most $O_C(1+N_0 A)$ integers. Each affected interval has length at most $2/\sqrt a$, and each intervening interval costs $O(1/\sqrt a)$ by summation by parts with monotone increments separated from integers, deleting an endpoint if needed. This also proves the lemma for $j=2$.

Set $r=j-2\ge1$, $n_0=\ln N_0$, and let $S$ be $\ln(1/b)-n_0$ clipped to $[m/4,r n_0]$. Thus
$$
 N_0^{-2}e^m\le b\exp(S)\le \exp(-3m/4).
$$
Indeed the unclipped product is $1/N_0$, and at either clipping boundary the corresponding original bound on $b$ suffices. Choose real $s_i$ for $1\le i\le r$ with
$$
 d_i=(m/8)2^{i-r}\le s_i\le n_0,\qquad \sum_i s_i=S.
$$
This is possible since $\sum_i d_i<m/4$. At the $i$-th differencing step average over $H_i=\lfloor\exp(s_i)\rfloor$ shifts. Keep differences $h_i$ with $H_i\exp(-d_i)\le h_i<H_i$. The discarded fraction and the diagonal cost are $O(\exp(-d_i))$. For all retained differences
$$
 S-m/4-r\ln 2\le\ln\prod_i h_i\le S .
$$

After $r$ steps the second derivative of the difference phase is an iterated integral of $F^{(j)}$ over the box of side lengths $h_i$. On the overlap interval it keeps a constant sign and lies in absolute value between
$$
 a=b\exp(S-m/4-r\ln2-m/16),\qquad
 A=b\exp(S+m/16).
$$
In particular $A<1/4$ eventually. Since $r=o(m)$, the second derivative estimate bounds every resulting normalized sum by $O_C(\exp(-m/8))$. Empty overlaps cost zero.

Let $U_i$ be the supremum of the normalized absolute sums after $i$ kept differences. Cauchy–Schwarz applied to the average of shifted sums extended by zero gives
$$
 U_{i-1}^2\le C_1\left(\exp(-d_i)+U_i\right).
$$
The constant is independent of $i,j$ because each new support is an interval of length at most $C N_0$ and each averaging length is at most $N_0$. Since $d_r=m/8$ and $d_{i-1}=d_i/2$, backward induction gives $U_i\le C_2\exp(-(m/8)2^{i-r})$ for $0\le i\le r$, taking $C_2$ large enough that $C_1(1+C_2)\le C_2^2$. This proves the lemma. $\square$

# A superpolynomial range

Use *One-shift covariance at growing scales*, abbreviated *Growing scales*. Take $\Lambda=\lambda_0 b^N$ for $b=2,4$, $\epsilon\to0$ and put
$$
 H=\ln(1/\epsilon),\qquad \mu=\Lambda\epsilon^2 .
$$
For a threshold $s>0$ the exact normalized mass is $a_s=\epsilon^{-3}\Pr_U(X_{\eta,\xi}(U)\le L_b+s\epsilon)$, where the scale $U$ has density $1/(u\ln b)$ on $[1,b]$. The second translation $\xi$ is uniform on the circle and can be reused across blocks. The first $\eta$ is prescribed independently of $\xi$, possibly varying with the block. We compare this to independent uniform translations on both active levels, keeping the other shifts fixed. Write
$$
 \Delta_{st}=\mu\left(\operatorname{Cov}_\xi(a_s,a_t\mid\eta)
                     -\operatorname{Cov}_{\eta,\xi}(a_s,a_t)\right).
$$

**Theorem.** For the two optimizer geometries set $\nu=2$ if the limiting velocity ratio $\sigma$ is irrational and $\nu=1$ if it is rational. Then
$$
 \boxed{\Delta_{st}=o(1)\quad\text{if}\quad
   \mu\to\infty,\qquad 2^{\nu\ln(\mu)/H}=o(H).} \tag{1}
$$
This holds uniformly for the prescribed shift and over $s,t$ in a fixed compact subset of $(0,\infty)$. Equivalently, $\ln H-\nu\ln(2)\ln(\mu)/H$ must tend to positive infinity for this estimate to apply. The bound permits
$$
 \ln\mu\le\frac{H}{\nu\ln 2}(\ln H-\omega(H))
$$
for any chosen $\omega(H)\to\infty$ consistent with growth. In particular any fixed positive coefficient strictly below $1/(\nu\ln2)$ times $H\ln H$ is admissible. Neither arithmetic type is assumed for the actual optimizers, so the smaller range is unconditional. No restriction on the quality of irrational approximation enters the theorem.

## Reduction and notation

We recall the exact reduction, which has no upper growth condition. On the local chart the unshifted lifts are $f,g$ for levels $i,j_0=i-1$. Use $Y=g\circ f^{-1}$, $Y'(w(a))=a$ and $w_*=w(\sigma)$. Let $h_l=b^l\rho_l$ with $\rho_l>1$ satisfying $1-\rho_l+\rho_l\ln\rho_l=u b^{-l}$. At the minimizing scale $u_b$ write $V_l=h_l'$, $\sigma=V_{j_0}/V_i$, $K=h_{j_0}''-\sigma h_i''>0$ and
$$
 A=K/V_i^2,\qquad
 B=(h_{j_0}'''-\sigma h_i'''-3 A V_i h_i'')/V_i^3 .
$$

By (1) of *Growing scales*, for small fixed $\delta>0$ and large fixed $T$ it suffices to bound the sums
$$
 \epsilon\sum_{(x,y)\in\mathcal L_\epsilon\cap\mathcal B}
 W(x,y)e(\Phi_k(x,y)),\qquad
 \mathcal L_\epsilon=\{(\epsilon h,p-\sigma h):h,p\in\mathbb Z\},
 \tag{2}
$$
where $\mathcal B$ is a fixed rectangle in $\delta\le x\le T$, $|y|\le C_T$, and $k$ is a fixed nonzero integer. The phase is
$$
 \Phi_k(x,y)=k\int_0^1
 \left[w\left(\sigma+\epsilon\frac{y+\theta k}{x}\right)-w_*\right]\,d\theta.
 \tag{3}
$$
There are finitely many such sums for fixed $T$, with outside factors of modulus one and total remainder $O(T^{-2})+o_{\delta,T}(1)$. The family of weights is bounded and equicontinuous for fixed strip, uniformly in thresholds. Since the number of points times $\epsilon$ is bounded, approximation by constants on fixed subrectangles reduces (2) to unweighted sums. This leaves the entire action inside the exponential.

# Analytic control of the inverse slope

We claim that on a fixed small real interval about $\sigma$, for one constant $C$ and all sufficiently large $\Lambda$,
$$
 |w^{(l)}(a)|\le\Lambda C^{l+1}l!\quad(l\ge1),\qquad
 \frac{w'(\sigma)}{\Lambda}\to\frac1A,\qquad
 \frac{w''(\sigma)}{\Lambda}\to-\frac{B}{A^3}\ne0 . \tag{4}
$$
The limits are (3) of *Growing scales*. It is important that the radius behind the derivative bound be independent of the block.

First the roots $\rho_l(u)$ extend holomorphically near $u_b$ by the nonzero derivative $\ln\rho_l$. At the optimizing anchors the two strict partial groups from *Minima* identify fixed price branches on real neighborhoods. For a price index $a_0$ the formula in *Endpoints* is
$$
 F_{a_0}(q,z)=(1-q)\sum_{n\ge1-a_0}q^n z(2^n-2^{-a_0})
             (e^{-z2^n}-\mathbf1_{n<0}).
$$
This is holomorphic for $q\ne0$ and $\operatorname{Re}z>0$ by locally uniform absolute convergence, with only finitely many negative indices. At each tie the two branches evaluated at $(\rho/2,y)$ and $(\rho/2,\rho y)$ have opposite strict derivatives in $y$. The analytic implicit function theorem therefore extends the tied anchor $y(\rho)$ locally and hence the phase lift $\psi_l=\ln(y(\rho_l))/\ln\rho_l$ up to an integer. We use local logarithms agreeing with the real ones. This argument extends the active branches only, without complexifying any maximum.

The formula of *Shrinking lower tail* gives the unshifted lifts up to additive constants as
$$
 \Lambda h_l+
 \frac{-\tfrac12\ln(2\pi\Lambda b^l\rho_l)-\ln(1-\rho_l/2)}{\ln\rho_l}
 -\psi_l .
$$
Consequently on a fixed smaller complex disk the derivatives of $f/\Lambda,g/\Lambda$ converge uniformly to $h_i',h_{j_0}'$ by Cauchy's formula. The ratio $R_\Lambda=g'/f'$ is holomorphic there for large $\Lambda$, and converges to $R=h_{j_0}'/h_i'$ with $R(u_b)=\sigma$ and $R'(u_b)=K/V_i>0$.

Choose a disk about $u_b$ with closure in that domain on which $R$ is injective. Its boundary has positive minimum distance in image from $\sigma$. For all $a$ in a sufficiently small fixed disk about $\sigma$ and all large $\Lambda$, Rouché's theorem comparing $R_\Lambda-a$ with $R-\sigma$ gives exactly one zero inside counting multiplicity. It is simple, and uniqueness patches the local inverses into one holomorphic $U_\Lambda(a)$. Thus $w(a)=f(U_\Lambda(a))$ there by the real inverse relation. After subtraction of $w_*$, its modulus is bounded by $O(\Lambda)$ independently of lift constants, so Cauchy's estimates on a smaller disk prove (4).

# Growing orders along lattice lines

Take a primitive lattice step $(\epsilon d,p'-\sigma d)=\lambda(u,v)$ with $d\ge1$, $u^2+v^2=1$ and $\epsilon\le\lambda\le C_0\exp(-H/\nu)$. For an irrational ratio, Dirichlet approximation with denominator at most $\lfloor\epsilon^{-1/2}\rfloor$ followed by division by common factors supplies such a vector. For $\sigma=p_*/Q$ in lowest terms take the horizontal step $(Q\epsilon,0)$. In all cases let
$$
 N_0=1/\lambda,\qquad m=H/8,\qquad
 \partial=u\partial_x+v\partial_y,\qquad R_0=vx-u(y+k/2).
$$
Here $m\le\ln N_0$ eventually, and $R_0$ is constant along a line.

## Uniform derivative comparison

For $2\le j=O(\ln H)$ set
$$
 b_j=(\mu/\epsilon)\lambda^j u^{j-1}.
$$
We claim
$$
 \frac{(\lambda\partial)^j\Phi_k}
 {b_j (-1)^{j-1} k j! /x^{j+1}}
 =R_0/A+o(1) . \tag{5}
$$
All estimates here are on the fixed rectangle. Write $r_\theta=(y+\theta k)/x$ and $R_\theta=vx-u(y+\theta k)$. The exact chain identity (4) of *Growing scales* is
$$
 \partial^j w(\sigma+\epsilon r_\theta)=
 \sum_{l=1}^j\frac{j!}{l!}\binom{j-1}{l-1}
 (-u/x)^{j-l}(\epsilon R_\theta/x^2)^l
 w^{(l)}(\sigma+\epsilon r_\theta).
$$
After normalization in (5) the term $l=1$ integrates to $R_0/A+o(1)$ by (4). For the remaining terms the $l!$ in (4) cancels. Their normalized absolute sum is bounded by
$$
 C_1\sum_{l=2}^j\binom{j-1}{l-1}(C_2\epsilon/u)^{l-1}
 \le C_1\left((1+C_2\lambda)^{j-1}-1\right)=o(1).
$$
Indeed $R_\theta$ and $1/x$ are bounded, and $\epsilon/u=\lambda/d\le\lambda$ even for nearly vertical steps. This proves (5). On lines with $|R_0|\ge\zeta>0$ it gives
$$
 b_j\exp(-m/16)\le |(\lambda\partial)^j\Phi_k|
                   \le b_j\exp(m/16) \tag{6}
$$
eventually, since $\ln(j!)+O_\zeta(j+1)=o(H)$ uniformly over these orders.

## Choice of order

Take the least $j\ge2$ for which $b_j\le\exp(-H/4)$. For large $H$,
$$
 j\le J=\left\lceil\nu\ln(\mu)/H\right\rceil+4\nu .
$$
Indeed (1)'s growth hypothesis gives $J=O(\ln H)$ and
$$
 \ln b_J\le\ln\mu+H-JH/\nu+J\ln C_0
 \le -3H+O(\ln H).
$$
Thus $2^j\le 2^{4\nu+1}2^{\nu\ln(\mu)/H}=o(m)$. For $j=2$ we have $N_0^2 b_2=\mu d/\lambda\ge\exp(m)$ eventually. For $j\ge3$ minimality gives
$$
 N_0^j b_j=N_0^j b_{j-1}\epsilon d
 >\exp\big((j/\nu-5/4)H-j\ln C_0\big)\ge\exp(m),
$$
using $j/\nu-5/4\ge1/4$. With (6) this verifies the hypotheses of Section 1 on every retained line. Each contributes $o(N_0)$ before multiplication by $\epsilon$.

## Counting the lines

For irrational $\sigma$, adjacent parallel lattice lines have spacing $\epsilon/\lambda$, by primitivity and the covolume. At most $O(1+\lambda/\epsilon)$ lines meet the rectangle. Those with $|R_0|<\zeta$ lie in a strip of width $2\zeta$ since the normal has unit length, so at most $1+2\zeta\lambda/\epsilon$ such lines occur. Each carries $O(N_0)$ points. Their total normalized cost is $O(\epsilon/\lambda+\zeta)$. In fact $\epsilon/\lambda\to0$, since otherwise some bounded positive denominator $d$ would have $\|d\sigma\|\le\lambda\to0$ along a subsequence. The retained lines cost $o(1)$ in total, by Section 1 and the order choice. Letting $\zeta\downarrow0$ proves cancellation without any rotation discrepancy estimate.

For rational slope only finitely many levels $y=l/Q$ occur in the rectangle, with step $Q\epsilon$. On each with $y+k/2\ne0$ we have $|R_0|\ge1/(2Q)$. This settles those levels. The level $y=-k/2$ can occur only when $Qk$ is even and requires its own analysis.

# Rational reflected pairs

On the reflected level the linear term of the integrand in (3) averages to zero after subtraction of $w_*$. A uniform Taylor expansion gives
$$
 \frac{\Phi_k(x,-k/2)}{\mu}
 =\frac{k^3}{24x^2}\frac{w''(\sigma)}{\Lambda}+\mathcal R(x),
 \qquad |\mathcal R(x)|\ll\epsilon . \tag{7}
$$
This bound holds on a complex neighborhood of the entire fixed interval $[\delta,T]$, for example at distance at most $\delta/3$ from it. Indeed $x^{-1}$ stays bounded there, so the arguments of $w$ remain in the disk of Section 3. The Taylor tail starting at order three is $O(\Lambda\epsilon^3)$ before division by $\mu$ by that analytic bound. The second Taylor coefficient uses $\int_0^1(\theta-1/2)^2\,d\theta=1/12$.

Cauchy's inequality yields $|\mathcal R^{(j)}(x)|\le C\epsilon j!(3/\delta)^j$ on the real strip. The absolute $j$-th derivative of $x^{-2}$ is $(j+1)!/x^{j+2}$, so the relative error compared with the first term in (7) is $O(\epsilon T^2(3T/\delta)^j)=o(1)$ for $j=O(\ln H)$ by (4). In particular the comparison (6) holds here with $\widetilde b_j=\mu\lambda^j$ instead of $b_j$, with $\lambda=Q\epsilon$.

Choose the least $j\ge2$ with $\widetilde b_j\le\exp(-H/4)$. The same upper bound $J$ works with $\nu=1$, giving $2^j=o(m)$. For $j\ge3$,
$$
 N_0^j\widetilde b_j=\mu>\exp(-H/4)(Q\epsilon)^{-(j-1)}\ge\exp(m)
$$
eventually. Apply Section 1. For $j=2$ the lower product $\mu$ may grow slowly. Here the second derivative has size comparable with $\mu\lambda^2$ by (7) with fixed order, so the normalized second derivative bound is
$$
 O\left(\sqrt{\mu\lambda^2}+1/\sqrt\mu\right)=o(1)
$$
by the order choice and growth. This proves cancellation for all levels, including the reflected pairs. Equation (2) now tends to zero, first on each fixed strip and then with the omitted tail sent to zero as $T\to\infty$. This proves the theorem. $\square$

# Transition to bounded critical scales

Write $\mathcal V_{st}=\mu\operatorname{Cov}_{\eta,\xi}(a_s,a_t)$ and define $\mathcal I_\mu=0$ at irrational slope. At rational slope use the reflected integral (5) of *Critical covariance with one prescribed translation*, including its exact center phase $\eta+w_*$. For $\mu\ge\mu_0>0$ with $2^{\nu\ln(\mu)/H}=o(H)$ the full statement is
$$
 \mu\operatorname{Cov}_\xi(a_s,a_t\mid\eta)
 =\mathcal V_{st}+\mathcal I_\mu(s,t;\eta+w_*)+o(1).
 \tag{8}
$$
Indeed this follows on bounded positive ranges of $\mu$ from that paper. On subsequences with $\mu\to\infty$ use (1) and the uniform bound $|\mathcal I_\mu|\ll \max(s,t)^2/(Q\mu)$ from (8) of *Growing scales*. Every sequence has a further subsequence of one of these two types. This also proves uniformity on $\mu_0\le\mu\le M(H)$ for each envelope $M$ satisfying the displayed growth condition with $M(H)$ in place of $\mu$.

Specifically, retain the exceptional term $E_{st}$ of *Growing scales*, Section 3. If the unique reduced direction $p/q$ selected there occurs, it is
$$
 E_{st}=\frac{2\omega(u_b)^2}{Kq} S_s(z_0)S_t(z_0)\ln\frac1{q\epsilon},
 \qquad z_0=\frac{V_i}{K}\frac{p/q-\sigma}{\epsilon},
$$
where $S_s(z)=W_iW_{j_0}[s-\alpha z]_+[s+\gamma z]_+$ is the limiting section area. Otherwise it is zero. The two-shift theorem in *Critical covariance* gives
$$
 \mathcal V_{st}-E_{st}=
 \begin{cases}
 C_\infty(s,t)+o(1)&\sigma\ \text{irrational},\\
 C_Q(s,t)+R_\mu(s,t)+o(1)&\sigma\ \text{rational}.
 \end{cases}
$$
The continuum, finite lattice and critical Fresnel terms are given respectively in (1), (3) and Section 1 of that paper. Thus (8) specifies the finite part even on sequences with unbounded exceptional term. At rational slope $R_\mu$ also vanishes as $\mu\to\infty$.

The condition $2^{\nu\ln(\mu)/H}=o(H)$ is sufficient. At $\ln\mu=H\ln H/(\nu\ln2)$ the argument no longer guarantees that the exponent $m/2^j$ in Section 1 diverges. We have no necessity claim at this boundary. Without any upper growth restriction the bounded estimate $\Delta_{st}=O(1)$ still follows from (2) by absolute summation and the fixed cutoff remainder. The earlier criterion for convergence in mean square to the volume prediction, namely $\mu\to\infty$ and $E_{ss}=o(\mu)$, is unchanged.

# Reproducible checks and interpretation

Run from the proof directory with Python 3.10 or later and assertions enabled.

    python3 verify_growing_covariance.py | diff - growing-covariance-checks.txt
    python3 verify_superpolynomial_covariance.py |
        diff - superpolynomial-covariance-checks.txt

The second checker uses the certified root and anchor refinements from *Finite part of the two-phase variance*, with outward interval arithmetic in units of $2^{-240}$. It checks the opposite price derivatives at both anchors. The following enclosures give the positive derivative needed for analytic inversion and the nonzero limiting inverse second derivative in (7).

| $b$ | $K/V_i$ | $-B/A^3$ |
|---:|:---:|:---:|
| 2 | $(0.003463361856,0.003463361859)$ | $(52359.523524,52359.523527)$ |
| 4 | $(0.001853248762,0.001853248765)$ | $(76185.780299,76185.780302)$ |

The growth coefficients satisfy
$$
 \begin{aligned}
 0.72134752044447 &< 1/(2\ln 2)< 0.72134752044450,\\
 1.44269504088895 &< 1/\ln 2< 1.44269504088898 .
 \end{aligned}
$$
These checks do not determine the arithmetic type of either slope.

For the shift allocation, in units of $m$ write $n=n_0/m$ and $L=\ln(1/b)/m$ with the derivative scale $b$ of Section 1. The checker tests the endpoints and both clipping breakpoints in $L$ at $n=1,3/2,4,8$ and $1\le r\le128$ by exact fractions. It charges $r\ln2\le m/16$ for floors, valid eventually. To see the general margins directly put $p=\ln(b\exp S)/m$. The lower and upper logarithmic bounds for the terminal second derivative in these units can be taken as $p-3/8$ and $p+1/16$. The two exponents in the second derivative test are at most
$$
 p/2+1/4\le-1/8,\qquad -n-p/2+3/16\le-5/16
$$
by $1-2n\le p\le-3/4$. The finite checks illustrate these inequalities. The proof gives the result for arbitrary growing orders in the stated range, without specifying an effective first block.

All statements concern marginal translation laws and the separate logarithmic sampling of $U$. We make no equidistribution assumption on an admissible block orbit and draw no conclusion about typicality at zero second translation.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The variance over translations gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
