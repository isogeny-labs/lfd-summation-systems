# Two probability spaces

Take $b=2,4$ and $\Lambda=\lambda_0 b^N$ as in *Translated minimum*. Shift the second active phase $j=i-1$ by a single uniform circle variable $\xi$ reused across all blocks, with $i=8,5$ respectively. The remaining shifts may depend deterministically on the block. For fixed $\xi$ sample $U$ independently with density $\omega(u)=1/(u\ln b)$ on $[1,b]$. Write $X_\xi(u)$ for the resulting translated phase maximum. Use $f,g$ of *Translated minimum*, the offsets from the moving ties before adding $\xi$ to the second coordinate. With signed representatives in $[-1/2,1/2)$, put
$$
 Z_{\epsilon,\xi}(u)=\epsilon^{-1}
   (u-u_b,\langle f(u)\rangle,\langle g(u)+\xi\rangle).
$$
These coordinates are only needed in the local chart of *Shrinking lower tail*. For an axis-parallel box $B$ define
$$
 A_\xi(B)=\epsilon^{-3}\Pr_U(X_\xi(U)\le L_b+\epsilon,\
                                      Z_{\epsilon,\xi}(U)\in B),\qquad
 \nu(B)=\omega(u_b)\operatorname{vol}(B\cap\mathcal K)
$$
with $\mathcal K$ the tetrahedron of that paper. In particular $\nu(\mathbb R^3)=c_b>0$. Put $\mu=\Lambda\epsilon^2$.

**Mean formula.** For sufficiently small positive $\epsilon$ and large $\Lambda$, uniformly over boxes and deterministic shifts,
$$
 \mathbb E_\xi A_\xi(B)=\nu(B)+O\big(\epsilon+1/(\Lambda\epsilon)\big).
 \tag{1}
$$

**Proof.** By the local linear bounds in *Shrinking lower tail*, the event lies between the two conditions $Z_{\epsilon,\xi}\in B\cap R\mathcal K$ in the local chart for $R=1\pm C\epsilon$. This phase-model reduction holds for all small gaps. Fix the scaled first offset $v$ in the bounded projection of the larger tetrahedron. At $u_k=f^{-1}(k+\epsilon v)$, the second offset after translation is uniform on the phase circle before scaling. Thus the probability of the allowed section is $\epsilon W(z_k,v)$, where $z_k=(u_k-u_b)/\epsilon$ and $W(z,v)$ is the section length in the last coordinate of $B\cap R\mathcal K$. Split into the integer translates of the first phase chart and use $du_k/dv=\epsilon/f'(u_k)$. After normalization the average is
$$
 \frac1\epsilon\int\sum_k\frac{\omega(u_k)}{f'(u_k)}W(z_k,v)\,dv.
$$
The sum ranges over crossings in the chart. For fixed $v$, $W$ is bounded with bounded variation uniformly over boxes, by affine slicing and clipping. The other weight has size and variation $O(1/\Lambda)$ since $f'\asymp\Lambda$ and $f''=O(\Lambda)$. Thus replacing the sum by integration in $f(u)-\epsilon v$ costs $O(1/(\Lambda\epsilon))$ after normalization by comparison on unit intervals. Changing to $z=(u-u_b)/\epsilon$ gives the volume weighted by $\omega(u_b+\epsilon z)$. Replacing the density at cost $O(\epsilon)$ and using the $O(\epsilon)$ volume of the difference between the two dilations proves (1). $\square$

The mean need not describe a typical shift. If $\Lambda\epsilon\to\infty$ while $\mu\to0$, the left side of (1) tends to $c_b$ for the whole space. Yet $A_\xi(\mathbb R^3)=0$ with probability tending to one by the first bound in *Translated minimum*. In particular convergence to $c_b$ in probability fails in this regime.

# Concentration for a prescribed box

Write the tetrahedron as
$$
 \mathcal K=\{(z,v,w):\alpha z+T_i(v)\le1,\quad
             -\gamma z+T_j(w)\le1\},\qquad T_l(x)=\max(A_l x,-B_l x).
$$
Here $\alpha,\gamma$ are the positive magnitudes of the crossing scale slopes and $A_l,B_l$ those of the positive and negative phase slopes at the ties, as in *Shrinking lower tail*. All are strictly positive.

**Theorem 1.** For $\mu\ge1$, all sufficiently small $\epsilon>0$ and all sufficiently large admissible $\Lambda$, uniformly for each prescribed box $B$ and each deterministic choice of the other shifts,
$$
 \Pr_\xi\big(|A_\xi(B)-\nu(B)|>C\epsilon+\delta\big)
 \le \min\left(1,\frac{C}{\mu\delta^2}\right)
 \quad(\delta>0). \tag{2}
$$
In particular $\mathbb E_\xi|A_\xi(B)-\nu(B)|\ll\epsilon+\mu^{-1/2}$ by integrating the bound. This is a weak second-moment inequality. Integrating it against $\delta$ would not by itself give a variance of order $1/\mu$.

## Replacing each crossing by a straight segment

Put $M=\Lambda\epsilon$, $u(x)=f^{-1}(x)$ in the local chart, $Y(x)=g(u(x))$, $z_k=(u(k)-u_b)/\epsilon$ and
$$
 V_l=1/\ln\rho_l(u_b),\qquad \sigma=V_j/V_i,\qquad D_0=\omega(u_b)/V_i .
$$
Here $\rho_l$ solves $1-\rho_l+\rho_l\ln\rho_l=u b^{-l}$ on the branch above one. In a fixed range $|u-u_b|\le C_1\epsilon$, the phase formulas and curvature lemma of *Translated minimum* give
$$
 f'/\Lambda=V_i+O(\epsilon),\quad
 Y'=\sigma+O(\epsilon),\quad Y''\asymp 1/\Lambda,\quad
 u''=O(\Lambda^{-2}). \tag{3}
$$
Indeed the errors from the lower-order phase terms are $O(\ln\Lambda/\Lambda)$ in the first two estimates, absorbed since $\epsilon\ge\Lambda^{-1/2}$. Curvature is positive. Choose $C_1$ large enough to contain the projected ranges used below, with room to spare. The corresponding $x$ interval has length $O(M)$.

For $P=R\mathcal K\cap B'$ where $1/2\le R\le2$ and $B'$ is any box, define
$$
 H_P(\xi)=\frac{D_0}{\mu}\sum_k\int
 \mathbf1_P\left(z_k,v,
       \frac{\langle Y(k)+\sigma\epsilon v+\xi\rangle}{\epsilon}\right)\,dv
 \tag{4}
$$
over integers in this chart. For suitable $P_-,P_+$ of this form,
$$
 (1-C\epsilon)H_{P_-}\le A_\xi(B)\le(1+C\epsilon)H_{P_+},
 \qquad
 \omega(u_b)\operatorname{vol}(P_\pm)=\nu(B)+O(\epsilon). \tag{5}
$$
To see this, substitute $f(u)=k+\epsilon v$. On the relevant bounded $v$ range,
$$
 \frac{u(k+\epsilon v)-u_b}{\epsilon}=z_k+O(1/\Lambda),\qquad
 Y(k+\epsilon v)=Y(k)+\sigma\epsilon v+O(\epsilon^2).
$$
Whenever either scaled second offset is bounded, there is no wrap at the signed chart boundary and the two scaled offsets differ by $O(\epsilon)$. The normalized integration element is $(D_0/\mu)(1+O(\epsilon))\,dv$. Apply the local linear bounds of (1), changing the dilation radii to $1\pm C\epsilon$ and enlarging or eroding the box by $C\epsilon$ in each coordinate. Allow an empty erosion. Strict margins can be used for any endpoint conventions. Volume changes by $O(\epsilon)$ since all tetrahedra are bounded and the additional box boundary strips have that volume.

Averaging (4) gives
$$
 \mathbb E H_P=\frac{D_0}{M}\sum_k\operatorname{area}(P_{z_k})
 =\omega(u_b)\operatorname{vol}(P)+O(\epsilon).
$$
Here $P_z$ denotes the $(v,w)$ section. Its area is bounded with uniformly bounded variation, as both side lengths are clipped affine functions on boundedly many pieces. Comparing with the integral in $k$ costs $O(1/M)$ after normalization. The substitution $k=f(u_b+\epsilon z)$ and (3) give the stated formula, since $1/M=\epsilon/\mu\le\epsilon$.

## Frequencies away from the exceptional direction

Write $e(t)=\exp(2\pi\mathrm i t)$. The coefficient of $e(h\xi)$ in (4) is
$$
 \widehat H_P(h)=\frac{D_0}{M}\sum_k e(hY(k))
       \int_{P_{z_k}} e\big(h\epsilon(\sigma v-w)\big)\,dv\,dw . \tag{6}
$$
It is enough to show that the nonconstant part, before multiplication by $D_0/M$, has weak $L^2$ size $O(\sqrt\Lambda)$, since $\sqrt\Lambda/M=1/\sqrt\mu$.

First consider $h>0$ with $h>H=\lfloor c/\epsilon\rfloor$, where $c>0$ is any sufficiently small fixed constant specified below. Each section in (6) is a rectangle with endpoints affine in $z$ on boundedly many subintervals. Integrating both exponentials gives, on each such piece, at most four sums, with outside factors $O((h\epsilon)^{-2})$ since $\sigma>0$. Their phases have the form
$$
 h\big(Y(k)+a u(k)+d\big)
$$
with $a$ uniformly bounded, because $\epsilon z_k=u(k)-u_b$. Thus (3) preserves the curvature bounds after adding $a u$. By the second derivative estimate of *Translated minimum*, the sum of squared coefficients before normalization over $h>H$ is bounded by a constant times
$$
 \sum_{h>H}(h\epsilon)^{-4}
       \left(M^2 h/\Lambda+\Lambda/h\right)\ll\Lambda .
 \tag{7}
$$
Here $M^2/(\Lambda\epsilon^2)=\Lambda$. The estimate also holds with arbitrary multipliers of modulus at most one in this range.

Let $J$ be the range of $Y'$ over the full chart $|u-u_b|\le C_1\epsilon$, and enlarge it by $\epsilon$ on both sides to $J^+$. Write $|J^+|\le L\epsilon$ and take $2cL<1/2$, with $L>2$. At most one reduced fraction $p/q$ in $J^+$ has $q<\eta/\sqrt\epsilon$, where $\eta^{-2}>L$. For the low frequencies use the multiplier
$$
 \chi(h)=2(1-|h|/(2H))_+-(1-|h|/H)_+ .
$$
It equals one on $|h|\le H$, vanishes for $|h|\ge2H$, and is between zero and one. The complementary high part is covered by (7).

In the low part first exclude all multiples of the exceptional denominator $q$ if present. For fixed $v,w$, the integers contributing in (6) form an interval by convexity and monotonicity. For $1\le h\le2H$ with no fraction $p'/h$ in $J^+$ the first derivative bound on any such interval is $O(1/(h\epsilon))$. Indeed $hY'$ remains at distance at least $h\epsilon$ from every integer. The sum of squares costs $O(\epsilon^{-2})=O(\Lambda)$.

For the remaining nonexceptional frequencies use the second derivative estimate as in (7), without the decaying weight. The first term costs $O(M^2 H^2/\Lambda)=O(\Lambda)$. For the second term we have $\sum 1/h=O(1)$ on these frequencies. In fact all the reduced denominators are at least $\eta/\sqrt\epsilon$. For $Q\le q'<2Q$ there are $O(1+\epsilon Q^2)=O(\epsilon Q^2)$ reduced fractions by their separation, and the multiples of each denominator contribute at most $(1+\ln(2H/Q))/Q$. Summing the dyadic bounds up to $2H$ gives $O(1)$ just as in *Translated minimum*. Since the projected $(v,w)$ domain is bounded, integrating the sums over it preserves the $O(\sqrt\Lambda)$ bound on their $\ell^2$ norm by the triangle inequality. Negative frequencies give the conjugates. Parseval proves the required strong $L^2$ bound for all the parts considered so far.

## Keeping the exceptional direction

For an integrable function $F$ on the unit circle use the norm
$$
 \|F\|_*=\sup_{0<|E|\le1}|E|^{-1/2}\int_E|F(x)|\,dx ,
$$
over measurable sets. This norm is bounded by $\|F\|_2$, satisfies the triangle inequality also for integrals by Fubini, and implies $\Pr(|F|>t)\le\|F\|_*^2/t^2$. Conversely a tail at most $A^2/t^2$ gives $\|F\|_*\le2A$ by integrating $\min(|E|,A^2/t^2)$. Convolution costs at most the $L^1$ norm of the kernel. The map $\xi\mapsto q\xi\bmod1$ preserves uniform measure for every positive integer $q$, so pullback costs at most a factor two by the tail comparison.

Suppose the exceptional fraction $p/q$ exists. For fixed $v,w$ let $I$ be the real interval of crossing coordinates with $((u(x)-u_b)/\epsilon,v,w)\in P$ within the chart. For $h=mq\ne0$ with $|h|\le2H$,
$$
 \sum_{k\in I\cap\mathbb Z}e(hY(k))
 =\int_I e(m\Phi(x))\,dx+O(1),\qquad
 \Phi(x)=qY(x)-px . \tag{8}
$$
Indeed subtraction of $mpk$ leaves the exponential unchanged and the derivative of $m\Phi$ is monotone with absolute value at most $2HL\epsilon<1/2$. To verify the sum-integral error, write $F=m\Phi$. Euler summation gives bounded endpoint terms and, up to a constant, the integral of the periodic sawtooth times $F'e(F)$. The sawtooth has Fourier coefficients $O(1/|n|)$ for $n\ne0$ and mean zero. For each such $n$, integrate $F'e(F+nx)$ by parts using $F'/(F'+n)$. This quotient has sup norm and variation $O(1/|n|)$ by monotonicity and $|F'|\le1/2$. The resulting series converges absolutely after the coefficient factor. One can use Fejér means first, since the sawtooth is bounded and the interval finite. This proves (8) uniformly, including changes of endpoint conventions. The errors in (8) for all low multiples have $L^2$ cost $O(\sqrt H)=O(\sqrt\Lambda)$ by Parseval before integration in $v,w$.

It remains to bound the nonconstant part of the continuous integral. The pushforward of $dx$ on $I$ under $-\Phi$ modulo one has a density $D_I$ with
$$
 \|D_I-|I|\|_*\ll\sqrt{\Lambda/q}. \tag{9}
$$
To prove this split $I$ at the stationary point if there is one. On each monotone piece use the distance $y$ in the image from the end where $|\Phi'|$ is smallest. Then $dx$ has nonincreasing density $b(y)=1/|\Phi'|$ in this new coordinate, extended by zero beyond the image length. Since $\Phi''\gg q/\Lambda$, integrating the derivative of $|\Phi'|^2$ with respect to $y$ gives $|\Phi'|^2\gg qy/\Lambda$. Thus $b(y)\ll\sqrt{\Lambda/q}\,y^{-1/2}$ even for a stationary endpoint.

Up to reflection and translation the folded density is $\sum_{n\ge0} b(x+n)$ for $0<x<1$. The terms with $n\ge1$ lie in sum between $\int_{x+1}^\infty b$ and $\int_x^\infty b$ by monotonicity. Consequently the difference of the folded density from its mean is bounded in absolute value by
$$
 b(x)+\int_0^2 b(y)\,dy\ll\sqrt{\Lambda/q}\,(x^{-1/2}+1).
$$
This proves (9) on adding the at most two pieces. In particular no part of the stationary neighborhood has been removed.

The $m$-th Fourier coefficient of $D_I$ is the integral in (8). Multiplying by $\chi(mq)$ corresponds to convolution on this circle by a kernel of $L^1$ norm at most three. Indeed the kernel with coefficients $\chi(h)$ is twice the Fejér kernel of order $2H$ minus that of order $H$ in the convention of *Shrinking lower tail*. Averaging this kernel at the $q$ arguments $(x+j)/q$, $0\le j<q$, gives precisely the coefficients $\chi(mq)$ with no increase in $L^1$ norm. Subtract the mean before convolution. Evaluating at $q(\xi+\epsilon(\sigma v-w))$ implements both the frequency change and the remaining exponential in (6). Thus (9) and integration over the bounded $(v,w)$ domain give norm $O(\sqrt\Lambda)$ for this part as well.

Combining the estimates and restoring $D_0/M$ yields
$$
 \|H_P-\mathbb E H_P\|_*\ll\mu^{-1/2}.
$$
The pointwise bounds (5) and the mean estimate now give (2) by the triangle inequality and the tail comparison. All constants are independent of the location and dimensions of the prescribed box. $\square$

# Uniformity and the sharp condition on the gap

Let $a_\xi=A_\xi(\mathbb R^3)$ and define the conditional discrepancy
$$
 \mathcal D_\xi=\sup_B\left|\frac{A_\xi(B)}{a_\xi}-\frac{\nu(B)}{c_b}\right|
$$
when $a_\xi>0$, setting $\mathcal D_\xi=1$ when the conditioning event has zero probability. The supremum can be taken with rational endpoints by monotone approximation, so it is measurable. This convention records a missing conditional distribution as a failure of approximation.

**Theorem 2.** Uniformly for $\mu\ge1$ in the range of Theorem 1,
$$
 \begin{aligned}
 \mathbb E_\xi|a_\xi-c_b|&\ll \epsilon+\mu^{-1/2},\\
 \Pr_\xi(\mathcal D_\xi>C(\epsilon+\delta))&\le
                  \min(1,C/(\mu\delta^5)),\quad 0<\delta<1,\\
 \mathbb E_\xi\mathcal D_\xi&\ll\epsilon+\mu^{-1/5}.
 \end{aligned} \tag{10}
$$
In particular along $\epsilon\to0$ the conditional law converges in probability uniformly on boxes **if and only if** $\mu\to\infty$. No speed of divergence is required. The limiting distribution is uniform volume on $\mathcal K$.

**Proof of sufficiency.** The first bound follows from (2) on the full box. All the measures are supported in a fixed bounded cube for small $\epsilon$ by localization. Use lower orthants with corners on a grid of mesh at most $\delta$ in that cube, extending one step past each face. There are $O(\delta^{-3})$ such tests. By (2) and a union bound all their discrepancies in unnormalized mass are at most $C\epsilon+\delta$ except on a set of probability $O(1/(\mu\delta^5))$. Bracket any lower orthant by two grid orthants. Their limiting masses differ by $O(\delta)$ since $\nu$ has bounded density on the cube. This works for open or closed faces, including any atoms of the observed law. Inclusion-exclusion at eight corners now controls all boxes, including the total mass.

For $\epsilon+\delta$ small enough the good set has $a_\xi\ge c_b/2$, so division changes the bound only by a fixed factor. For larger $\epsilon+\delta$ enlarge $C$ using $\mathcal D_\xi\le1$. This proves the probability bound. Integration gives the last estimate of (10). $\square$

In the limiting law the variable $(z+1/\gamma)/(1/\alpha+1/\gamma)$ has density $6s(1-s)$ on $[0,1]$. Given $z$, the other coordinates are independent uniforms on
$$
 \left[-\frac{1-\alpha z}{B_i},\frac{1-\alpha z}{A_i}\right],
 \qquad
 \left[-\frac{1+\gamma z}{B_j},\frac{1+\gamma z}{A_j}\right].
$$
Indeed the area of the rectangular section is proportional to $(1-\alpha z)(1+\gamma z)$. We do not claim optimality of the exponent $1/5$ obtained by the grid argument.

## Necessity for the conditional law

Suppose along a subsequence $\mu\le T<\infty$ while $\epsilon\to0$. Let $J_\xi$ count the integer crossings from the outer union in *Translated minimum*: in the local chart they satisfy
$$
 |u(k)-u_b|\le C\epsilon,\qquad \|Y(k)+\xi\|\le C\epsilon ,
$$
where $\|\cdot\|$ is distance to an integer. Each point of the lower event lies within $C'\epsilon/\Lambda$ of one of these crossings by the proof of that lemma, increasing the constants if necessary. The expected count is $O((1+\Lambda\epsilon)\epsilon)=O(1+T)$. Thus with probability at least $1/2$ the count is at most a fixed integer $J_0(T)\ge1$ by Markov's inequality.

On this set, if $a_\xi>0$, the conditional law of $z$ is supported on at most $J_0(T)$ intervals of length $2C'/\Lambda$. One such interval must carry mass at least $1/J_0(T)$, whereas its limiting mass is $O(1/\Lambda)$ by bounded density. A box testing only that coordinate gives discrepancy at least $1/(2J_0(T))$ eventually. The same lower bound holds by convention for a missing law. This rules out convergence in probability along the subsequence and proves necessity. In particular even at $\epsilon=t/\sqrt\Lambda$ for a fixed large $t$, the continuous conditional law cannot be the limit in this sense. This argument alone does not rule out convergence of the total mass at every fixed $t$.

## Almost sure conclusions

For a prescribed sequence of deterministic shifts and gaps with $\epsilon_N\to0$ and $\sum_N1/\mu_N<\infty$, we have $a_\xi\to c_b$ and $\mathcal D_\xi\to0$ for almost every single translation reused throughout the sequence. Apply (2) and (10) to each fixed positive rational tolerance and use the first Borel–Cantelli lemma. For varying tolerances $\delta_N\to0$, the corresponding errors are $O(\epsilon_N+\delta_N)$ almost surely if $\sum_N1/(\mu_N\delta_N^5)<\infty$, with power two sufficient for a prescribed box or the total mass. The argument does not require independence across blocks. Exceptional sets can depend on the deterministic choices.

# Directed margins and scope

Run the following comparisons from the proof directory with Python 3.10 or newer and assertions enabled.

    python3 verify_minima.py | diff - minima-checks.txt
    python3 verify_shrinking_lower_tail.py | diff - shrinking-lower-tail-checks.txt
    python3 verify_translated_minimum.py | diff - translated-minimum-checks.txt
    python3 verify_translated_tail.py | diff - translated-tail-checks.txt

The last script repeats the strict slope, velocity and curvature checks of *Translated minimum*. Those use the root and anchor boxes of radius $10^{-14}$ and the $10^{-13}$ scale boxes in *Minima*, with directed integer arithmetic in units of $2^{-240}$. The scale slope magnitudes are between $0.0002$ and $0.0005$, the phase slope magnitudes between $0.0005$ and $0.0018$, and $10<V_i<14$, $6<V_j<8$. Thus $2\mathcal K$ is contained in $|z|\le10000$, $|v|,|w|\le14000$, with slopes of affine section endpoints at most one in magnitude.

Take $C_1=20000$. Eventually the $x$ interval has length at most $560000M$ and $0.0001<\Lambda Y''<0.0004$ by the strict curvature margins. Hence $L=226$ works. We may take $\eta=1/16$, $c=1/1024$ since $\eta^{-2}>226$ and $2cL<1/2$. For the high frequency phases $|a|\le2$ because $\sigma<1$ and section slopes have magnitude at most one. Locally $|f''|/\Lambda<8$ eventually, since the limiting magnitude at $u_b$ is at most $V_i/(2u_b)<7$ by the integral formula in *Shrinking lower tail*. Thus $|u''|<0.01/\Lambda^2$, and for $\Lambda\ge500$ this correction times two is less than half the lower curvature bound. The other eventual comparisons still require sufficiently large $\Lambda$. We give no explicit first block.

## Interpretation

The conditional law concerns the scale sampled with density $1/(u\ln b)$ inside a block after fixing the translation. The probability of a deviation in (2) or (10) concerns the translation itself. The deterministic original has all shifts zero. Its uniform approximation by the unshifted model has error $O((\ln\Lambda)^2/\Lambda)$ by *Quantitative outer-scale convergence*, but no metric assertion here locates zero outside the exceptional sets.

With $t=\ln(\beta A/p_0)$, where $p_0$ is the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. This analysis gives no simultaneous growth result for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, *Critical* gives vanishing mean absolute scaled error for each prescribed profile under independent selection of accepted spaces on the fixed curve with zero offsets. A fraction tending to one of ordered tuples have distinct members and vanishing error. The shift law gives no distribution on exceptional tuples. With $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and $d=0=o(a_{\rm in})$ for sampling, each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Each sibling extends its parent, contains the common seed, preserves the prescribed unrestricted solution orbit and can become the next parent.

For each sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are exactly pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ in every binary basis and monomial order. Independent mathematical review is pending.
