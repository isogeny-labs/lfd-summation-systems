# Which frequencies can depend on the first shift?

Use *Critical covariance* on the prescribed $\Lambda=\lambda_0 b^N$ with $b=2,4$, $\epsilon\to0$, $0<\mu_0\le\mu=\Lambda\epsilon^2\le\mu_1<\infty$. The shifts $\eta,\xi$ enter the two active phases in that order. Fix $\eta$ arbitrarily, allowing dependence on the block. Only $\xi$ is uniform. Take the same masses $a_s$ with thresholds in a fixed compact subset of $(0,\infty)$ and write $c_{p,h}(s)$ for the joint coefficient at $e(-p\eta+h\xi)$, where $e(x)=\exp(2\pi\mathrm i x)$. Set $M=\Lambda\epsilon$.

**Lemma.** Fix $T\ge1$. For $1\le h\le T/\epsilon$ put
$$
 \mathcal P_h=\{p\in\mathbb Z: |p-\sigma h|\le C\epsilon h+1/4\},
$$
with $C$ sufficiently large for the common chart. Uniformly in all shifts and thresholds,
$$
 \widehat a_s(h;\eta)=
    \sum_{p\in\mathcal P_h} e(-p\eta)c_{p,h}(s)+O_T(M^{-2}),
$$
where the left side takes the Fourier coefficient in $\xi$ alone. In particular the scaled conditional covariance minus the scaled joint covariance equals
$$
 2\mu\operatorname{Re}
 \sum_{\delta/\epsilon<h\le T/\epsilon}
 \ \sum_{\substack{p,q\in\mathcal P_h\\p\ne q}}
 e((q-p)\eta)c_{p,h}(s)\overline{c_{q,h}(t)}
 +O(T^{-2})+o_T(1) \tag{1}
$$
for any fixed $0<\delta<1/(4C)$ and sufficiently large $T$.

**Proof.** Use the exact moving rectangle in (1) of *Finite part* at threshold $s$. On its scale interval of nonempty sections parametrize each coordinate by linear interpolation between its scaled endpoints, using two parameters in $[0,1]$. For fixed parameters denote the coordinates by $v(z),w(z)$ and the widths by $l_1(z),l_2(z)$. The amplitude in $z$ is now $\omega(u_b+\epsilon z)l_1(z)l_2(z)$, vanishing at the two ends. All these functions have bounded derivatives through order three on the closed interval. Indeed the endpoint branches before scaling are smooth near the tie by the transverse implicit equations of *Translated variance*. Each positive-order $z$ derivative of order $j$ introduces $\epsilon^j$ before division by $\epsilon$. The two widths have opposite strict slopes in the limit, giving a single interval.

For $p$ outside $\mathcal P_h$, put $d=|p-\sigma h|>1/4$. The phase
$$
 h g(u_b+\epsilon z)-p f(u_b+\epsilon z)+\epsilon(pv(z)-hw(z))
$$
has derivative of magnitude $\gg Md$. This follows from $g'/f'=\sigma+O(\epsilon)$, $f'\asymp\Lambda$ and $\epsilon(|p|+h)\ll\epsilon d+\epsilon h$. Its second and third derivatives are $O(Md)$ by the lift bounds and $h\epsilon\ll d$. Two integrations by parts, keeping the second boundary term, thus give $|c_{p,h}(s)|\ll(Md)^{-2}$. Integration over the unit square preserves this bound. The tail sums absolutely to $O(M^{-2})$. The coefficient in $\xi$ is continuous in $\eta$ by dominated convergence since the first-phase endpoints give only finitely many crossing locations in the scale chart per block. Hence Fourier inversion holds for every $\eta$.

The retained sums are uniformly bounded for fixed $T$ since $|\mathcal P_h|=O_T(1)$ and each coefficient is bounded by the mean. Replacing both factors in each product therefore costs $O_T(1/(\epsilon M^2))=o_T(1)$ in total. For $\epsilon h\le\delta$ there is at most one retained integer, so the squared or mixed product has no dependence on $\eta$. Subtract the average conditional covariance to remove all diagonal products and use the high frequency bounds of *Critical covariance* for the two tails. The scaled covariance of the conditional means is $O(1/\Lambda)$ by that paper. This proves (1). $\square$

# Cancellation on a strip

The following estimate will serve twice. Fix a rectangle $\mathcal B$ in $(x,y)$ with $x$ bounded away from zero and consider
$$
 \mathcal L_\epsilon=\{(\epsilon h,p-\sigma h):h,p\in\mathbb Z\}.
$$
Suppose $\sigma$ is irrational. For fixed real $a$ and real $\beta$ in a compact set avoiding zero,
$$
 \epsilon\sum_{\mathcal L_\epsilon\cap\mathcal B}
 W(x,y)e\left(\frac{\beta(y+a)}{\epsilon x}+l(x,y)\right)=o(1) \tag{2}
$$
uniformly over arbitrary affine $l$ and uniformly bounded equicontinuous weights $W$ on $\mathcal B$. Rectangle edges may be open or closed.

**Proof.** Unweighted rectangle counts times $\epsilon$ converge to area. Indeed for a fixed $y$ interval count the translates $p-\sigma h$ using the equidistribution of the irrational rotation, first on intervals of $h$ by differences of initial sums. The periodic counting function is Riemann integrable with integral equal to that interval's length. This also gives convergence for bounded sets with boundary of area zero by approximation with rectangles. We can reduce (2) to the unweighted assertion on fixed subrectangles by a finite partition.

By Dirichlet approximation there is a primitive lattice vector
$$
 (\epsilon d,m-\sigma d)=\lambda(u,v),\qquad
 d\ge1,\quad u^2+v^2=1,\quad \epsilon\le\lambda\ll\sqrt\epsilon.
$$
Use denominators up to $\lfloor\epsilon^{-1/2}\rfloor$ and divide out a common factor. Lines of lattice points in this direction have spacing $\epsilon/\lambda$ by the covolume and primitivity. There are $O(\lambda/\epsilon)$ lines meeting the rectangle. On each, the points are spaced by $\lambda$. Put $L=1/\lambda$. We need a bound $o(L)$ on the sum along each line apart from an arbitrarily small discarded area.

Here are the derivative tests we use on integer intervals of length $O(L)$. A phase with absolute second derivative comparable to $b$ has sum $O(L\sqrt b+1/\sqrt b)$ by the second derivative test of *Shrinking lower tail*, unchanged for negative curvature by conjugation. If the absolute third derivative is comparable to $b$, $b\to0$ and $L^3 b\to\infty$, the sum is $o(L)$. To see this let $H=\lfloor b^{-1/3}\rfloor=o(L)$ and average $H$ integer shifts of the summand extended by zero. Cauchy–Schwarz over the enlarged support and expansion of the square bound the squared sum divided by $L^2$ by a constant times
$$
 \frac1H+\frac1H\sum_{j=1}^H
 \left(\sqrt{jb}+\frac1{L\sqrt{jb}}\right)=o(1).
$$
Indeed the difference phases have absolute second derivative comparable to $jb$ on each overlap because the third derivative has constant sign. Neither test restricts an affine term.

Pass to a subsequence where $(u,v)$ converges. Along the unit direction, the first three derivatives of $(y+a)/x$ are
$$
 R/x^2,\qquad -2uR/x^3,\qquad 6u^2R/x^4,
 \qquad R=vx-u(y+a).
$$
The quantity $R$ is constant on each line. If the limiting $u$ is positive, discard lines with $|R|<\zeta$ for fixed $\zeta>0$. Eventually the discarded points lie within the corresponding fixed strip of width $4\zeta$ around the limiting line, with normalized count $O(\zeta)+o(1)$. Elsewhere the third derivative in integer step units is comparable to $\lambda^3/\epsilon$ in absolute value. This tends to zero and its product with $L^3$ tends to infinity. The third derivative test applies uniformly, then we let $\zeta\downarrow0$.

If $u\to0$, then $|R|$ is bounded below on the rectangle. The absolute second derivative in step units is comparable to
$$
 b=\lambda^2 u/\epsilon=d\lambda\to0,\qquad L^2b=d/\lambda\to\infty .
$$
Here $\lambda^2/\epsilon$ is bounded. The second derivative test gives $o(L)$ without discarding any lines. Summing over lines proves (2) along each extracted subsequence, hence in general. $\square$

**Rational variant.** If $\sigma=P/Q$ in lowest terms, there are finitely many levels $y=m/Q$ in the rectangle. On each, $h$ belongs to one residue class modulo $Q$. For $y+a\ne0$ the second derivative of the phase along this progression has magnitude comparable to $\epsilon$ for fixed $Q,m,a$, so its contribution to (2) vanishes by the second derivative test and step approximation of the weight. For $y=-a$ the reciprocal phase disappears entirely. When $l$ is constant the sum on that level after removing $e(l)$ is a Riemann sum with limit given by integration in $x$ divided by $Q$, with error $o(1)$ uniform for the same weight families.

# The conditional covariance

Write $w=f(u)$, $Y(w)=g(f^{-1}(w))$ for the unshifted local lifts. Let $h_l(u)=b^l\rho_l(u)$ for the two active levels $i,j$, $V_l=h_l'(u_b)$ and $\sigma=V_j/V_i$. The constants used below, with derivatives at $u_b$, are
$$
 \begin{aligned}
 K&=h_j''-\sigma h_i'',& A&=K/V_i^2,&
 B&=(h_j'''-\sigma h_i'''-3 A V_i h_i'')/V_i^3,\\
 D&=V_i/K,& B_0&=2\omega_b^2/K,&
 \omega_b&=1/(u_b\ln b).
 \end{aligned}
$$
Let $w_*=f(u_*)$ be the **exact** local center $Y'(w_*)=\sigma$. By the lift formula in *Shrinking lower tail*, $f,g$ are $\Lambda h_i,\Lambda h_j$ plus terms of order $O(\ln\Lambda)$ with any fixed number of derivatives, up to additive constants. Since $K>0$, the center exists uniquely near $u_b$ and $u_*-u_b=O(\ln\Lambda/\Lambda)$. Differentiating $Y(f(u))=g(u)$ gives
$$
 \Lambda Y''(w_*)=A+O(\ln\Lambda/\Lambda),\qquad
 \Lambda^2 Y'''(w_*)=B+O(\ln\Lambda/\Lambda). \tag{3}
$$
On a fixed small $u$ neighborhood $Y''\asymp1/\Lambda$ and $Y^{(j)}=O(\Lambda^{1-j})$ for each fixed $j\ge2$.

For the section $P_s(z)$ of *Critical covariance*, recall
$$
 H_s(x,z)=\int_{P_s(z)} e(x(\sigma v-w'))\,dv\,dw'.
$$
This vanishes outside $-s/\gamma\le z\le s/\alpha$. We compare the exact mass
$a_s=\epsilon^{-3}\Pr_U(X_{\eta,\xi}(U)\le L_b+s\epsilon)$
under the prescribed translation to the two-shift calculation. The probability inside this definition uses density $1/(u\ln b)$ on $[1,b]$.

**Theorem 1.** Let $\mathcal V_{st}$ be the scaled two-shift covariance of *Critical covariance*, equivalently up to $o(1)$ the expression
$$
 \begin{cases}
 E_{st}+C_\infty(s,t) & \sigma\ \text{irrational},\\
 E_{st}+C_Q(s,t)+R_\mu(s,t) & \sigma=P/Q\ \text{in lowest terms}.
 \end{cases}
$$
Use the same exceptional term $E_{st}$ including the common cutoff and logarithm there. In the compact critical regime of Section 1, uniformly in $\eta$ and thresholds,
$$
 \mu\operatorname{Cov}_{\xi}(a_s,a_t\mid\eta)=
 \mathcal V_{st}+
 \begin{cases}
 0 & \sigma\ \text{irrational},\\
 \mathcal I_\mu(s,t;\eta+w_*) & \sigma=P/Q
 \end{cases}
 +o(1). \tag{4}
$$
The reflected pairs contribute the following absolutely convergent function of a circle argument $\theta$,
$$
 \begin{aligned}
 \mathcal I_\mu(s,t;\theta)
 &=\frac{B_0}{Q}\operatorname{Re}
   \sum_{\substack{k\ne0\\Qk\ \mathrm{even}}} e(k\theta)J_k(s,t;\mu),\\
 J_k(s,t;\mu)
 &=\int_0^\infty e\left(-\frac{\mu B k^3}{24 A^3 x^2}\right)
 H_s\left(x,-\frac{Dk}{2x}\right)
 \overline{H_t\left(x,\frac{Dk}{2x}\right)}\,\frac{dx}{x}.
 \end{aligned} \tag{5}
$$
This term averages to zero in $\eta$. The exact phase in (4) is invariant modulo one under integer changes of lift. Approximating $w_*$ only to order $O(\ln\Lambda)$ would not suffice.

## Calculation of the phase

Use $x=\epsilon h$, $y=p-\sigma h$ and $q=p+k$ in (1). On $\delta\le x\le T$ only bounded $y,k$ occur. If $w(a)$ solves $Y'(w(a))=a$ locally, define
$$
 L(a)=Y(w(a))-a w(a).
$$
The joint stationary-phase approximation on the strip gives
$$
 c_{p,h}(s)=\frac{\omega_b\,e(hL(p/h)+1/8)}{\sqrt{K h\mu}}
       \left(H_s(x,Dy/x)+o(1)\right).
$$
In fact $p/h=\sigma+O_{\delta,T}(\epsilon)$ throughout and $h\mu\to\infty$. The stationary point is in a fixed extended chart in $z$, at $Dy/x+O_{\delta,T}(\epsilon\ln(2/\epsilon))$, by (3) and the lift slopes. The Lipschitz zero extension in Section 2 of *Critical covariance* applies through collapsing sections. We retain the complex amplitude and phase before taking the mixed product. The uniform errors give $o(1)$ after summation in (1), since $\sum_{\delta/\epsilon<h\le T/\epsilon}1/h=O_{\delta,T}(1)$.

Now $L'=-w(a)$, $L''=-1/Y''$ and $L'''=Y'''/(Y'')^3$ at $w(a)$, with $L^{(4)}=O(\Lambda)$ by the same inverse function bounds. By (3),
$$
 \begin{aligned}
 h\left(L(p/h)-L(q/h)\right)
 ={}& k w_*+\frac{\mu k(2y+k)}{2A\epsilon x}\\
 &+\frac{\mu B}{6A^3x^2}\left(y^3-(y+k)^3\right)+o(1).
 \end{aligned} \tag{6}
$$
The fourth-order error is $O_{\delta,T}(\Lambda/h^3)=O_{\delta,T}(\epsilon)$ and replacing the second and third derivatives by their leading terms costs $O_{\delta,T}(\ln\Lambda/h)=o(1)$. The first derivative was kept exact.

For each $k\ne0$, remove the constant $e(k(\eta+w_*))$. The remaining leading summand including the covariance factor, before taking real parts, is $\epsilon B_0$ times
$$
 \frac{H_s(x,Dy/x)\overline{H_t(x,D(y+k)/x)}}{x}
 e\left(\frac{\mu B(y^3-(y+k)^3)}{6A^3x^2}\right)
 e\left(\frac{\mu k(y+k/2)}{A\epsilon x}\right).
$$
Only the last factor oscillates rapidly. The others form a bounded equicontinuous family on the compact strip. We can sum over an entire fixed rectangle in $x,y$ since the product vanishes outside the retained band for sufficiently large $C$. In particular the two supports are disjoint for $x\le\delta$ by decreasing $\delta$ if needed. For irrational $\sigma$ apply (2), with no restriction on its approximation quality. For rational $\sigma$ the only surviving level is $y=-k/2$, possible exactly when $Qk$ is even. It puts $p,q$ on opposite sides of $\sigma h$ at equal distances. The Riemann sum on that level gives (5) up to the cutoff $T$. This proves (4) upon taking $T\to\infty$, using (1) and the next bounds. $\square$

## Size and nontriviality of the correction

Put $r=\max(s,t)$ and $Z=1/\max(\alpha,\gamma)$. The two sections in (5) have opposite scale arguments, so the product can be nonzero only for $x\ge D|k|/(2rZ)$. Each transform has modulus at most $1/(\pi^2\sigma x^2)$ by the two interval integrals. Consequently
$$
 |J_k|\le\frac{(2rZ/D)^4}{4\pi^4\sigma^2 |k|^4},\qquad
 |\mathcal I_\mu|\le\frac{r^4}{Q}\,
 \frac{2B_0(2Z/D)^4}{3^5\sigma^2}. \tag{7}
$$
Here we used $\pi>3$ and $\sum_{k\ge1}k^{-4}\le4/3$. These bounds give continuity, uniform convergence and an explicit tail estimate by $\sum_{k>n}k^{-4}\le1/(3n^3)$. Symmetry follows by interchanging the thresholds and replacing $k$ by $-k$.

The correction can depend genuinely on the first translation. Fix $s=t>0$ and an allowed positive $k$. The coefficient $J_k(s,s;\mu)$ is entire in $\mu$ by substitution $v=1/x^2$, which gives the Fourier transform of an integrable density on a bounded interval evaluated at $\mu Bk^3/(24A^3)$. Here $B\ne0$ by the checks below. For all sufficiently large $x$ each of the four interval lengths multiplied by its frequency is affine in $x$ with nonzero slope. The product of transforms therefore has only isolated zeros on that tail. By uniqueness of Fourier transforms the entire function is not identically zero. Its real zeros are isolated, and $J_{-k}(s,s;\mu)=\overline{J_k(s,s;\mu)}$. Thus, conditional on rationality, for each fixed $s$ the diagonal correction is nonconstant in $\theta$ outside a discrete exceptional set of positive $\mu$, using even just $k=2$. One may prescribe $\eta=\theta-w_*$ on each block. This shows why uniform agreement with the two-shift formula needs qualification in the rational case.

# Total mass under one random translation

**Theorem 2.** For each fixed $s>0$, along any sequence $\epsilon\to0$ and any prescribed first translations, $a_s$ converges in probability over $\xi$ to $c_b s^3$ if and only if $\mu\to\infty$. On each compact positive range of $\mu$ there are constants $p,\delta>0$ such that eventually
$$
 \inf_\eta\Pr_\xi(|a_s-c_b s^3|>\delta)\ge p .
$$
Here $c_b=\omega_b\int S_1(z)\,dz$ as in *Critical covariance*. Variance alone would not prove the probability assertion.

**Reduction.** Replacing $\epsilon$ by $s\epsilon$ reduces the proof to $s=1$. Sufficiency follows from (10) of *Translated tail*, already uniform in the other shifts. If $\mu\to0$, the crossing union of *Translated minimum* gives probability $O(\epsilon+\mu)$ of any positive mass. For necessity it therefore suffices to consider compact positive ranges.

Suppose $\sigma=P/Q$. Failure of the uniform assertion gives a sequence of first shifts and a subsequence with $\mu\to\tau>0$ and $a_1\to c_b$ in probability. The uniform mean formula of *Translated tail* and nonnegativity imply convergence in $L^1$, by taking expectations of $\min(a_1,c_b)$. But for fixed $h=kQ>0$, the lemma of Section 1 retains just $p=kP$ eventually. By Section 1 of *Critical covariance* the conditional Fourier coefficient has limiting modulus
$$
 \omega_b\left|\int S_1(z)e(kQ\tau Kz^2/2)\,dz\right|,
$$
which is nonzero for all sufficiently large fixed $k$ by stationary phase and $S_1(0)>0$. This contradicts convergence in $L^1$.

## The crossing lattice for irrational slope

Use the notation of (8) in *Critical covariance*. At each $w=n-\eta$ with $n\in\mathbb Z$ put $z(w)=(f^{-1}(w)-u_b)/\epsilon$ on the chart. For $z(w)\in I_1=[-1/\gamma,1/\alpha]$, the contribution to the approximating sum is
$$
 \frac{\omega_b}{V_i\mu}\int_{V_1(z(w))}
 \mathbf1_{W_1(z(w))}
 \left(\frac{\langle Y(w)+\xi+\sigma\epsilon v\rangle}{\epsilon}\right)\,dv,
$$
with signed circle representative inside the brackets and $P_1(z)=V_1(z)\times W_1(z)$. Write $H$ for the sum. Uniformly for each prescribed $\eta$,
$$
 \mathbb E_\xi|a_1-H|=O(\epsilon).
$$
Indeed the exact mass and $H$ both lie between the straight sums for dilations $1\pm C\epsilon$ with relative factors $1\pm C\epsilon$ by the comparison in *Translated tail*. Each expectation over $\xi$ equals its limiting weighted volume up to $O(\epsilon+1/M)=O(\epsilon)$ by bounded variation summation on the translated lattice. The volume difference is $O(\epsilon)$.

Each summand is a periodic trapezoid with possible changes of slope at the four knots
$$
 -Y(w)+\epsilon L_j(z(w))\pmod1,\qquad 1\le j\le4 ,
$$
where $L_j$ are the affine differences of an endpoint of $W_1$ and $\sigma$ times an endpoint of $V_1$. Denote the smallest difference by $L_1$. Its knot is a left edge with slope jump $\omega_b/(V_i\mu\sigma\epsilon)$, separated from the other three knots by at least a fixed multiple of $\epsilon$ on a closed interior subinterval of $I_1$ of positive length.

On the $w$ interval corresponding to this subinterval, $Y'$ has range of length comparable to $\epsilon$ since $Y''\asymp1/\Lambda$, $z'\asymp 1/M$ and $M\asymp1/\epsilon$. As in *Critical covariance*, enlarge the derivative range by $\epsilon$ on each end. At most one reduced fraction of denominator below $\kappa/\sqrt\epsilon$ lies there for sufficiently small fixed $\kappa>0$. Choose the preimage $J$ of the first or last quarter of the original range, farther from this fraction if present. Then $Y'(J)$ has distance at least $c_0\epsilon$ from every fraction below the cutoff. At least $c_2/\epsilon$ left edges arise in $J$ counting with multiplicities, uniformly over $\eta$, by the interval length.

A different crossing $w+d$, $d\in\mathbb Z\setminus\{0\}$, can spoil isolation of one such edge only if $z(w+d)\in I_1$ and for some integer $p$ and some $j$,
$$
 |Y(w+d)-Y(w)-p-\epsilon(L_j(z(w+d))-L_1(z(w)))|
 \le 2\rho\epsilon . \tag{8}
$$
We will choose $0<\rho\le1$ small. Necessarily $|d|\le C/\epsilon$, $|p/d-\sigma|\le C\epsilon$ and $|d|$ tends uniformly to infinity by irrationality. We show that fewer than half the candidate edges need be discarded, uniformly on the prescribed lattice.

## Small separations

Let $0<c<1$ be sufficiently small, independently of $\rho$. For $|d|\le c/\epsilon$, (8) implies
$$
 \operatorname{dist}(p/d,Y'(J))\le
 C(|d|/\Lambda+\epsilon/|d|)<c_0\epsilon .
$$
Thus the reduced denominator is at least $\kappa/\sqrt\epsilon$. For each $(d,p,j)$ the expression inside the absolute value in (8) has derivative of constant sign and magnitude $\gg |d|/\Lambda$ over the eligible interval. The difference of the $Y'$ terms has this size by curvature, and the derivative of the affine corrections costs $O(1/\Lambda)$. So there are at most $1+C\rho\epsilon\Lambda/|d|$ lattice points satisfying (8).

For dyadic reduced denominators $[R,2R)$ from the cutoff to $c/\epsilon$ there are $O(\epsilon R^2)$ fractions by separation in the $O(\epsilon)$ slope range. Each gives $O(c/(\epsilon R))$ signed multiples and reciprocal sum $O((1+\ln(c/(\epsilon R)))/R)$. Summing the geometric series over $R$ gives
$$
 \#\{(d,p)\}\ll c^2/\epsilon,\qquad
 \sum_{d,p}|d|^{-1}\ll c.
$$
Hence small separations spoil at most $C'(c^2+\rho c)/\epsilon$ edges. Fix $c$ so the first term is below $c_2/(8\epsilon)$.

## Large separations

The unit rounding cost per interval could now exhaust the count. We locate each interval modulo the prescribed lattice. Write
$$
 x=\epsilon d,\quad y=p-\sigma d,\quad a=\epsilon(w-w_*).
$$
Here $c\le|x|\le C$, $|y|\le C'$ and $a$ is bounded. Taylor expansion around the exact center, using (3), gives
$$
 \begin{aligned}
 Y(w+d)-Y(w)-p
 &=-y+\frac{Ax}{\mu}(a+x/2)
 +\epsilon\frac{B}{6\mu^2}\big((a+x)^3-a^3\big)+o(\epsilon),\\
 z(w)&=a/(\mu V_i)+o(1).
 \end{aligned}
$$
The quadratic coefficient error is $O(\ln\Lambda/\Lambda)=o(\epsilon)$, the fourth-order remainder is $O(\epsilon^2)$, and the second formula follows from $u_*-u_b=O(\ln\Lambda/\Lambda)$ and inversion of $f$. The same formula holds at $w+d$ with $a+x$. Define
$$
 \begin{aligned}
 a_0&=\frac{\mu y}{Ax}-x/2,\\
 G_j(x,y)&=-\frac{\mu}{Ax}
 \left(\frac{B((a_0+x)^3-a_0^3)}{6\mu^2}
 -L_j\left(\frac{a_0+x}{\mu V_i}\right)
 +L_1\left(\frac{a_0}{\mu V_i}\right)\right).
 \end{aligned}
$$
The affine functions are extended by their formulas. Equation (8) first implies $a=a_0+O_c(\epsilon)$ since $|Ax/\mu|$ is bounded below. Substituting that estimate into the order-$\epsilon$ term then gives
$$
 \left|w-\left(w_*+\frac{\mu y}{A\epsilon x}
                 -\frac{x}{2\epsilon}+G_j(x,y)\right)\right|
 \le C_c\rho+o_c(1). \tag{9}
$$
Thus each $(d,p,j)$ allows at most one lattice point for small fixed $\rho$ and sufficiently small $\epsilon$. It can contribute only if the parenthesis plus $\eta$ lies within $2C_c\rho$ of an integer.

Apply (2) on the two fixed rectangles $c\le|x|\le C$, $|y|\le C'$. For every fixed nonzero Fourier character of index $m$, take $\beta=m\mu/A$, the affine phase $m(w_*+\eta-x/(2\epsilon))$ and weight $e(mG_j)$. These weights are uniformly bounded and equicontinuous on the rectangles, even when $\mu$ varies in the prescribed compact set. Together with the unweighted count, (2) proves uniform distribution modulo one of the tested arguments in (9), with counting measure multiplied by $\epsilon$ and total mass tending to the rectangle area. Explicitly, bound the arc indicator by continuous majorants and minorants with arbitrarily close integrals and approximate those by trigonometric polynomials. For fixed $\rho$ the total number of spoiled edges here is at most $(C_c'\rho+o_c(1))/\epsilon$.

Take $\rho$ sufficiently small after $c$ so the combined loss is less than $c_2/(2\epsilon)$ eventually, also avoiding knots of the same summand. Intervals of radius $\rho\epsilon$ around the remaining edges are disjoint. On at least one half of each interval the absolute slope of $H$ is at least $c_3/\epsilon$ by its slope jump. The length on that half within tolerance $\delta$ of $c_b$ is at most $2\epsilon\delta/c_3$. For fixed $\delta<c_3\rho/4$ this leaves at least $\rho\epsilon/2$ of deviation per edge. Summing and using the uniform $L^1$ approximation to transfer half the tolerance proves Theorem 2. $\square$

# Directed checks and scope

Run with Python 3.10 or later and assertions enabled in the proof directory.

    python3 verify_critical_covariance.py | diff - critical-covariance-checks.txt
    python3 verify_prescribed_covariance.py | diff - prescribed-covariance-checks.txt

The second checker uses the three certified refinements of *Finite part* in units of $2^{-240}$. It evaluates (3) through the formulas for $A,B$ above using
$$
 h_l''=-V_l^3/(b^l\rho_l),\qquad
 h_l'''=(V_l^4+3V_l^5)/(b^l\rho_l)^2
$$
at $u_b$, obtained by differentiating $V_l=1/\ln\rho_l$. It checks agreement of the two enclosures of $A$ with the independent curvature expression of *Shrinking lower tail* and repeats the strict Farey brackets of *Finite part*. If the ratio is rational, then $Q>10^{16}$ for either optimizer.

| $b$ | $B/(24A^3)$ | upper bound on $Q|\mathcal I_\mu|/r^4$ |
|---:|:---:|---:|
| 2 | $(-2181.64681357,-2181.64681354)$ | $57520$ |
| 4 | $(-3174.40751255,-3174.40751252)$ | $606$ |

The last column uses (7). Thus for $s,t\le1$ any additional rational term has absolute size below $5.752\cdot10^{-12}$ for both optimizers. This bounds the explicit correction, without a numerical convergence rate for the remainder in (4). No arithmetic classification follows from the finite brackets.

The covariance theorem assumes $\mu$ stays in a compact subinterval of $(0,\infty)$. The cubic phase used in the weights need not be equicontinuous when $\mu$ grows, and the derivative tests above do not give the same conclusion in that regime. The probability criterion itself covers arbitrary $\mu$ along shrinking gaps. The translation $\xi$ is uniform and may be held fixed across blocks because these are marginal probability assertions. The first shift is arbitrary but prescribed independently of $\xi$. No equidistribution of an admissible block orbit or typical behavior at the particular second shift zero is inferred. The logarithmic scale $U$ inside a block is sampled separately.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The variance over translations gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
