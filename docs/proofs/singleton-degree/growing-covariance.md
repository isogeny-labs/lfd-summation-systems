# A reduction retaining the exact phase

Use *Critical covariance with one prescribed translation* with $\epsilon\to0$, $\Lambda=\lambda_0 b^N$ for $b=2,4$ and $\mu=\Lambda\epsilon^2\ge\mu_0>0$. In this section there is no upper restriction on $\mu$. For thresholds $s,t$ in a compact subset of $(0,\infty)$ write
$$
 \Delta_{st}=\mu\left(\operatorname{Cov}_\xi(a_s,a_t\mid\eta)
 -\operatorname{Cov}_{\eta,\xi}(a_s,a_t)\right).
$$
The first term prescribes $\eta$ and the second averages over both translations. Recall $Y=g\circ f^{-1}$ with unshifted lifts, $Y'(w(a))=a$, $w_*=w(\sigma)$ and $L(a)=Y(w(a))-aw(a)$.

**Lemma.** Fix small $\delta>0$ as in (1) of the preceding paper and sufficiently large $T$. Set $x=\epsilon h$, $y=p-\sigma h$ and
$$
 \begin{aligned}
 \Phi_k(x,y)&=\frac{x}{\epsilon}
 \left[L\left(\sigma+\frac{\epsilon y}{x}\right)
       -L\left(\sigma+\frac{\epsilon(y+k)}{x}\right)\right]-k w_*\\
 &=k\int_0^1\left[w\left(\sigma+\frac{\epsilon(y+vk)}{x}\right)-w_*\right]\,dv,\\
 W_{st,k}(x,y)&=\frac{B_0}{x}H_s(x,Dy/x)
                    \overline{H_t(x,D(y+k)/x)} .
 \end{aligned}
$$
Then uniformly in all prescribed first shifts,
$$
 \Delta_{st}=
 \operatorname{Re}\sum_{0<|k|\le C_T} e(k(\eta+w_*))
 \epsilon\sum_{\substack{(x,y)\in\mathcal L_\epsilon\\
                 \delta<x\le T,\ |y|\le C_T}}
 W_{st,k}(x,y)e(\Phi_k(x,y))
 +O(T^{-2})+o_{\delta,T}(1). \tag{1}
$$
Here $\mathcal L_\epsilon$ is the lattice above with integer $h,p$, and $C_T$ is large enough to contain every contributing detuning and difference on this strip. The weights are uniformly bounded and equicontinuous for each fixed strip.

**Proof.** The off-band integrations by parts of Section 1 of the preceding paper use $M=\Lambda\epsilon$, the derivative ratio $\sigma+O(\epsilon)$ and bounded scaled endpoints with three derivatives. All remain valid for $\mu\ge\mu_0$ since $\ln\Lambda/\Lambda=o(\epsilon)$ uniformly. The discarded coefficient tail is $O_T(M^{-2})$ per $h$. The retained sums are bounded by a constant times the two-shift mean, so the total replacement error after scaling is $O_T(\mu/(\epsilon M^2))=O_T(\epsilon/\mu)$. The scaled conditional mean covariance averaged over the first shift is $O(1/\Lambda)$, and the scaled high frequency tail is $O(T^{-2})$ by *Critical covariance*. Below the strip there is at most one retained integer per $h$, hence no off-diagonal product.

On the strip apply stationary phase as in *Critical covariance* before taking products. At $p/h=\sigma+O_{\delta,T}(\epsilon)$ the exact phase is $hL(p/h)+1/8$. After extracting $e(hL(p/h)+1/8)\omega_b/\sqrt{Kh\mu}$ the absolute error in the amplitude relative to the approximation $H_s(x,Dy/x)$ is bounded additively by
$$
 O_{\delta,T}\left(\epsilon\ln(2/\epsilon)
                   +\frac{\ln(2+h\mu)}{\sqrt{h\mu}}\right)=o_{\delta,T}(1).
$$
The estimate only needs $h\mu\to\infty$ and the normalized lift bounds, uniformly valid here. The errors in the scaled products are summable with weight $1/h$ on this strip. Subtracting the diagonal and writing the other index as $p+k$ gives (1). The integral identity uses $L'=-w$. The support and continuity assertions follow from the rectangular sections and their Lipschitz zero extensions. $\square$

# The growing regime

Here $a_s=\epsilon^{-3}\Pr_U(X_{\eta,\xi}(U)\le L_b+s\epsilon)$ with logarithmic scale density $\omega(u)=1/(u\ln b)$ on $[1,b]$. The first translation $\eta$ can depend on the block. The second translation $\xi$ is uniform on the circle and may be held fixed across blocks. We compare this experiment to the one where both translations are independent uniforms. All other shifts are prescribed.

**Theorem 1.** For every fixed $P>0$,
$$
 \boxed{\Delta_{st}=o(1)\quad\text{if}\quad
 \epsilon\to0,\quad\mu\to\infty,\quad\mu\le\epsilon^{-P}.} \tag{2}
$$
The error is uniform over prescribed first translations and over $s,t$ in a compact subset of $(0,\infty)$. It holds for each irrational velocity ratio $\sigma$, without bounds on rational approximation, and also in the rational case for the two optimizer geometries. In the latter case a nonzero third derivative of the limiting curve plays an essential role in this proof.

The terms in (1) are normalized lattice sums on fixed rectangles away from $x=0$. It suffices to prove cancellation on each rectangle for each fixed $k\ne0$ and then send $T$ to infinity. We can work with constant weights on subrectangles by equicontinuity and a finite partition, since there are $O(1/\epsilon)$ points in each fixed rectangle. This reduction treats the factors on the unit circle outside the sums uniformly. In particular we will not need to approximate the exact common phase $w_*$.

## A derivative test

Suppose $j\ge2$ is fixed, a real phase $F$ is $C^j$ on an interval of length $O(N_0)$, $N_0\to\infty$, and
$$
 |F^{(j)}|\asymp b_j,\qquad b_j\to0,\qquad N_0^j b_j\to\infty.
$$
Then the sum of $e(F(n))$ over integers in the interval is $o(N_0)$, uniformly for common derivative comparisons and scales. For $j=2$ use the second derivative estimate $O(N_0\sqrt{b_2}+1/\sqrt{b_2})$ in *Shrinking lower tail*.

For the induction choose an integer $H$ with
$$
 \max(1,1/(N_0^{j-1}b_j))\ll H\ll\min(N_0,1/b_j)
$$
so that both ratios of larger to smaller quantities tend to infinity. This is possible by taking the geometric mean of the bounds, since each upper candidate divided by either lower candidate diverges. Extend the summand by zero. Average $H$ shifts and apply Cauchy–Schwarz on the enlarged support. As in Section 2 of *Critical covariance with one prescribed translation*, this bounds the squared normalized sum by a constant times
$$
 \frac1H+\frac1H\sum_{d=1}^H
 \frac1{N_0}\left|\sum_{n\ \mathrm{in\ overlap}} e(F(n+d)-F(n))\right|.
$$
Shifts below $\zeta H$ cost $O(\zeta)$ for fixed $\zeta>0$. For the others the absolute derivative of order $j-1$ is comparable to $H b_j$, since $F^{(j)}$ has constant sign. The induction hypothesis applies uniformly. Let $\zeta$ tend to zero. This proves the test.

## Differentiation of the exact action

Use $A=K/V_i^2>0$ and $B$ of (3) in *Critical covariance with one prescribed translation*. On a fixed neighborhood of $\sigma$ we have
$$
 w^{(l)}(a)=O_l(\Lambda)\quad(l\ge1),\qquad
 \frac{w'(\sigma)}{\Lambda}\longrightarrow\frac1A,\qquad
 \frac{w''(\sigma)}{\Lambda}\longrightarrow-\frac{B}{A^3}.
 \tag{3}
$$
Indeed $Y'(f(u))=g'(u)/f'(u)$ has uniformly bounded derivatives of each fixed order and first derivative bounded away from zero there in the $u$ coordinate, by the smooth lift formula and $K>0$. Composing its inverse with $f$ gives the derivative bounds. The two limits follow from $w'=1/Y''$ and $w''=-Y'''/(Y'')^3$ at $w_*$. Only finitely many derivative orders will be used for each $P$.

Consider a unit direction $(u,v)$ with $u>0$ and step length $\lambda$ satisfying $\epsilon d=\lambda u$ for an integer $d\ge1$. Write $\partial=u\partial_x+v\partial_y$ and set
$$
 r_\theta=(y+\theta k)/x,\qquad
 R_\theta=vx-u(y+\theta k),\qquad R=vx-u(y+k/2).
$$
We have $\partial r_\theta=R_\theta/x^2$ and $\partial R_\theta=0$. For every $j\ge1$,
$$
 \partial^j w(\sigma+\epsilon r_\theta)
 =\sum_{l=1}^j
 \frac{j!}{l!}\binom{j-1}{l-1}
 (-u/x)^{j-l}(\epsilon R_\theta/x^2)^l
 w^{(l)}(\sigma+\epsilon r_\theta). \tag{4}
$$
For example expand the increment of $r_\theta$ along the line at distance $t$ as $t(R_\theta/x^2)/(1+ut/x)$, then take the coefficient of $t^j$ in the finite Taylor expansion of the composition.

For fixed $j\ge2$ put
$$
 b_j=\frac{\mu}{\epsilon}\lambda^j u^{j-1}
     =\mu d\lambda(\epsilon d)^{j-2}.
$$
Using (4) in the integral in Section 1 gives, as $\lambda\to0$,
$$
 (\lambda\partial)^j\Phi_k
 = b_j\left(\frac{(-1)^{j-1} k j!}{A x^{j+1}} R +o(1)\right). \tag{5}
$$
In the $l=1$ term we used $w'(\sigma+\epsilon r_\theta)/\Lambda=1/A+o(1)$ uniformly and integrated $R_\theta$. Upon division by $b_j$, every term with $l\ge2$ is $O_j((\epsilon/u)^{l-1})$ by (3), with constants allowed to depend on the fixed strip and $k$. Since $\epsilon/u=\lambda/d\le\lambda$, these terms vanish even on directions tending to the vertical. This is an estimate for derivatives of the full phase. The absolute error in a cubic approximation to the phase itself can grow with $\mu$.

## Irrational slopes

As in the preceding paper take a primitive vector
$$
 (\epsilon d,m-\sigma d)=\lambda(u,v),\quad
 1\le d,\quad u^2+v^2=1,\quad \epsilon\le\lambda\ll\sqrt\epsilon
$$
by Dirichlet approximation and removal of common factors. The lattice has covolume $\epsilon$. There are $O(\lambda/\epsilon)$ lines in this direction meeting the rectangle, since adjacent lines are $\epsilon/\lambda$ apart. On each line the integer step is the indicated vector, and the summation interval has length $O(N_0)$ in step units for $N_0=1/\lambda$.

Pass to a subsequence with convergent directions. For fixed $\zeta>0$, discard lines with $|R|<\zeta$. Eventually these points are inside the fixed strip $|v_\infty x-u_\infty(y+k/2)|<2\zeta$, where the subscript denotes the limiting direction. The normalized count is $O(\zeta)+o(1)$ by convergence to area on bounded sets with negligible boundary. This counting assertion follows by irrational rotation of $\sigma h$ on integer intervals for each rectangle and then by rectangle approximation, as proved in Section 2 of the preceding paper. Only frequency indices are averaged. In particular no rate of convergence is required.

On every other line (5) gives the derivative comparison uniformly. Choose the **least** $j\ge2$ with $b_j\le\epsilon^{1/4}$. This order is bounded by any fixed integer $J>2P+5/2$ for small enough $\epsilon$, since
$$
 b_J\ll_J\epsilon^{J/2-P-1}.
$$
If $j=2$, $N_0^2 b_2=\mu d/\lambda\to\infty$. If $j\ge3$, minimality gives
$$
 N_0^j b_j=\lambda^{-j} b_{j-1}\epsilon d
 >\lambda^{-j}\epsilon^{5/4}\gg_j\epsilon^{5/4-j/2}\longrightarrow\infty .
$$
The derivative test therefore gives $o(N_0)$ on each line, uniformly since only a finite set of orders is needed. Summing over lines and multiplying by $\epsilon$ gives $o(1)$. Let $\zeta\downarrow0$. Every subsequence admits this argument on a further subsequence, proving cancellation without any assumption on the limiting direction. In fact this part works throughout $\mu_0\le\mu\le\epsilon^{-P}$.

## Rational slopes and reflected terms

Write $\sigma=p_0'/Q$ in lowest terms. Only finitely many levels $y=m/Q$ meet the rectangle, each with $h$ in one residue class modulo $Q$. Use the horizontal step $\lambda=Q\epsilon$, $d=Q$, $(u,v)=(1,0)$. Unless $y=-k/2$, the factor $R$ is a fixed nonzero number. The same order choice applies to (5), giving $o(1/\lambda)$ per level.

On the reflected level $y=-k/2$, possible only for $Qk$ even, the first term of (5) vanishes. For every fixed $j$ the exact integral in Section 1 instead gives
$$
 \frac{\Phi_k(x,-k/2)}{\mu}
   =\frac{k^3}{24x^2}\frac{w''(\sigma)}{\Lambda}
       +O_{C^j}(\epsilon)
   \ \longrightarrow\ -\frac{B k^3}{24 A^3 x^2}
       \quad\text{in } C^j([\delta,T]). \tag{6}
$$
Indeed $\int_0^1(\theta-1/2)\,d\theta=0$ and the second moment is $1/12$. Taylor's integral remainder uses $w^{(3)}$ evaluated at arguments $\sigma+O(\epsilon)$ and multiplied by $O(\epsilon^3)$. Its derivatives through order $j$ are $O_j(\Lambda\epsilon^3)$ by (3), which gives (6) upon division by $\mu$. This expansion of the normalized phase does not replace the phase inside the exponential.

The directed checks below give $B\ne0$ for both geometries. Every fixed positive derivative order of $x^{-2}$ has absolute value bounded below on the strip. Thus the new derivative size in step units is comparable to $\widetilde b_j=\mu\lambda^j$. Choose the least $j\ge2$ with $\widetilde b_j\le\epsilon^{1/4}$, again bounded in terms of $P$. Now $N_0^j\widetilde b_j=\mu\to\infty$ for every such $j$. This is precisely where the growing regime matters. The derivative test gives cancellation even on this level. The finite sums in (1) have therefore vanished for fixed $T$, and the $O(T^{-2})$ error tends to zero as $T\to\infty$. This proves Theorem 1. $\square$

# Uniform expansion through the critical scale

Recall $D=V_i/K$, $B_0=2\omega(u_b)^2/K$ and $S_s(z)=W_iW_j[s-\alpha z]_+[s+\gamma z]_+$. Take a fixed $r_0\ge1$ bounding the threshold set. Use the exceptional fraction of *Critical covariance* on the chart of radius $20000 r_0\epsilon$ around $u_b$. Thus $p/q$ is reduced with $q<1/(16\sqrt{r_0\epsilon})$ and lies in the range of $g'/f'$ enlarged by $r_0\epsilon$ at each end. There is at most one. With $z_0=D(p/q-\sigma)/\epsilon$ put
$$
 E_{st}=\frac{B_0}{q}S_s(z_0)S_t(z_0)\ln(1/(q\epsilon)),
$$
using zero in the absence of that fraction.

**Corollary.** For each fixed $P>0$ and $\mu_0>0$, uniformly on $\mu_0\le\mu\le\epsilon^{-P}$,
$$
 \begin{aligned}
 &\mu\operatorname{Cov}_\xi(a_s,a_t\mid\eta)-E_{st}\\
 &\quad =
 \begin{cases}
 C_\infty(s,t)+o(1) &\sigma\ \text{irrational},\\
 C_Q(s,t)+R_\mu(s,t)+\mathcal I_\mu(s,t;\eta+w_*)+o(1)
   &\sigma\ \text{rational}.
 \end{cases}
 \end{aligned} \tag{7}
$$
Here $C_\infty,C_Q,R_\mu$ are respectively the continuum, rational finite part and Fresnel kernels in *Critical covariance*, equations (1), (3) and Section 1. The reflected term is (5) of *Critical covariance with one prescribed translation*. Both $R_\mu$ and $\mathcal I_\mu$ vanish uniformly on compact threshold sets as $\mu\to\infty$. The former conclusion follows from the uniformly summable series in *Critical covariance*. We give a quantitative bound for the latter below. With these bounds (7) follows by subsequences, using the preceding paper when $\mu$ stays bounded and Theorem 1 with the joint expansion when it tends to infinity.

## A bound on the reflected integral

Suppose $\sigma$ has reduced denominator $Q$. Put $r=\max(s,t)$, $Z=1/\max(\alpha,\gamma)$, $a=D/(2Z)$ and $c=-B/(24A^3)\ne0$. In the notation of the preceding paper,
$$
 \mathcal I_\mu(s,t;\theta)=
 \frac{B_0}{Q}\operatorname{Re}\sum_{\substack{k\ne0\\Qk\ \mathrm{even}}}
 e(k\theta)J_k,\qquad
 J_k=\int_0^\infty e(\mu c k^3/x^2)P_k(x)\,\frac{dx}{x^5},
$$
where
$$
 P_k(x)=x^4 H_s(x,-Dk/(2x))\overline{H_t(x,Dk/(2x))}.
$$
By the section supports this product vanishes for $x\le a|k|/r$. On the common support, a half-line, there are four interval transforms. Each contributes a difference of exponentials of affine functions of $x$ divided by $2\pi\mathrm i$ after extracting the factor $1/x$ and, for each first-coordinate transform, $1/\sigma$. For example the endpoint phases in the first coordinate at threshold $s$ are $\sigma(sx+\alpha Dk/2)$ times $-1/B_i,1/A_i$. Their absolute slopes sum to $\sigma s W_i$. The other coordinate gives $s W_j$ and the two remaining factors have the corresponding bounds for $t$. Thus $P_k$ is continuous with piecewise derivative bounds
$$
 |P_k|\le P_0=\frac1{\pi^4\sigma^2},\qquad
 |P_k'|\le rP_1=\frac{2r(\sigma W_i+W_j)}{\pi^3\sigma^2}.
$$
Integration by parts against the exponential differentiates $P_k(x)/x^2$ up to a constant. The boundary terms vanish, including at the first common endpoint. With $L_k=a|k|/r$ this gives
$$
 |J_k|\le\frac{P_0/L_k^2+rP_1/L_k}{4\pi\mu |c|\,|k|^3}.
$$
Summing over both signs, bounding each zeta sum by $4/3$, proves
$$
 \boxed{|\mathcal I_\mu|\le
 \frac{r^2}{Q\mu}\frac{8 B_0}{3}
 \frac{P_0/a^2+P_1/a}{4\pi |c|}.} \tag{8}
$$
The bound concerns the critical integral. On growing scales its small size by itself gives no estimate on the corresponding discrete sum. The derivative argument at (6) controls that sum separately.

# Mean square and unrestricted growth

**Theorem 2.** Fix $s>0$ and any prescribed sequence of first shifts. Along arbitrary shrinking gaps the exact criterion is
$$
 \mathbb E_\xi|a_s-c_b s^3|^2\longrightarrow0
 \quad\Longleftrightarrow\quad
 \mu\longrightarrow\infty\quad\text{and}\quad E_{ss}=o(\mu). \tag{9}
$$
The second condition is evaluated once $\mu\ge1$. Here $c_b=\omega(u_b)\int S_1(z)\,dz$ is the logarithmic volume coefficient. The estimates are uniform in the first shift.

**Proof.** Mean square convergence implies convergence in probability, so Theorem 2 of *Critical covariance with one prescribed translation* forces $\mu\to\infty$. For $\mu\ge1$ we have the weaker but unrestricted estimate
$$
 \mu\operatorname{Cov}_\xi(a_s,a_t\mid\eta)=E_{st}+O(1).
$$
Indeed (1) with fixed sufficiently large $T$ bounds $\Delta_{st}$ by a constant by absolute summation, and the two-shift expansion of *Critical covariance* holds without an upper restriction. Also $\mathbb E_\xi a_s=c_b s^3+O(\epsilon+1/M)$ by *Translated tail* with the gap multiplied by $s$. For $\mu\to\infty$ the squared bias tends to zero and the variance is $E_{ss}/\mu+O(1/\mu)$. This proves both directions. $\square$

For rational slope the selected fraction eventually equals the slope and (9) requires $\ln(1/\epsilon)=o(\mu)$ in addition to growth. For irrational slope with
$$
 \limsup_{q\to\infty}\frac{\ln(1/\|q\sigma\|)}{q}<\infty
$$
growth alone suffices by *Translated variance*. Here $\|\cdot\|$ denotes distance to the nearest integer. In the remaining irrational case the section factor in $E_{ss}$ matters for a given sequence. Growth alone fails as a universal criterion even within each fixed polynomial range. Indeed take reduced fractions $p/q$ with error $d=|\sigma-p/q|$ and $\ln(1/d)/q\to\infty$ as in *Translated variance*. Set
$$
 \epsilon=\sqrt d,\qquad H=\ln(1/d)/q.
$$
Choose the least admissible $\Lambda=\lambda_0 b^N$ with $\Lambda d\ge\sqrt H$, so $\sqrt H\le\mu<b\sqrt H$ eventually. These gaps satisfy $\mu\le\epsilon^{-P}$ for every fixed $P>0$ eventually. Pass to increasing block indices if needed. Since $q\sqrt\epsilon\to0$ and $d/\epsilon\to0$, the fraction qualifies and $z_0\to0$. Thus $E_{ss}\sim B_0 S_s(0)^2 H/2$ and $E_{ss}/\mu$ diverges. Convergence in probability still holds. The example describes a subsequence of admissible blocks and may be extended to intervening blocks with any growing choice satisfying the gap restrictions.

For any arithmetic type, $E_{ss}=O(\ln(1/\epsilon))$. In particular mean square convergence holds for growth faster than every fixed power of $1/\epsilon$. What remains open here is the additive $o(1)$ precision **after scaling the covariance by $\mu$** on sequences with no polynomial upper bound. In (5) the order needed to make $b_j$ small may then be unbounded. Neither the fixed-order derivative test nor the decay of the continuous integral (8) proves cancellation on those sequences.

# Checks and interpretation

Run in the proof directory with Python 3.10 or later and assertions enabled.

    python3 verify_prescribed_covariance.py | diff - prescribed-covariance-checks.txt
    python3 verify_growing_covariance.py | diff - growing-covariance-checks.txt

The new checker compares the integer coefficients in (4) through order 64 with direct differentiation. In the basis $(u/x)^{j-l}(\epsilon R_\theta/x^2)^l w^{(l)}$, the recurrence is $c_{j+1,l}=c_{j,l-1}-(j+l)c_{j,l}$ with $c_{1,1}=1$ and zero entries outside the triangle. Equation (4) proves the identity at all orders. The finite check imposes no limit on $P$.

The same checker evaluates (8) with $3$ in place of $\pi$ in the majorant, using the certified refinements of *Finite part* and interval rounding in units of $2^{-240}$. The last column bounds the multiplier of $r^2/(Q\mu)$.

| $b$ | $\lvert c\rvert$ | upper bound on multiplier |
|---:|:---:|---:|
| 2 | $(2181.6468134,2181.6468137)$ | $61.01186452$ |
| 4 | $(3174.4075124,3174.4075127)$ | $2.11818948$ |

If rational, each slope has denominator greater than $10^{16}$ by the preceding certificate. Neither arithmetic type is determined. The estimates concern marginal translation laws and the separate logarithmic sampling of $U$ within each block. No equidistribution of an admissible block orbit, independence across blocks or typical behavior of the unshifted second phase is assumed.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The variance over translations gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
