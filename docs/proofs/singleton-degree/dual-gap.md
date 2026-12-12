# Curvature after three differences and duality

Use *Sharp lower events below the cube-root scale* with $0\le\tau\le1/54$, $\Lambda=R^{3-2\tau}$. Fix a noncentral line in a dyadic strip $t<x\le 2t$, $|y|\le Cx$, $R^{-3/50}\le t\le R^{3/50}$. Parameterize by real step units $n$ with
$$
 (x',y')=\lambda(U_1,U_2),\quad U_1>0,\qquad
 Z_*=U_2x-U_1y\ne0,\qquad N_0=t/\lambda .
$$
Here the step is primitive as in *Sharp lower events*, with $\lambda\le 3R^{-1/2}$ and $R\lambda U_1=d\ge1$. Set
$$
 F(n)=Rx L(\sigma+y/(Rx))+\text{an affine function of } n,\qquad
 B=(\Lambda/R)\lambda^5 U_1^3(Z_*/t)^2 t^{-4}.
$$
The action $L$ is the exact stationary value from *Power gap*. For $1\le h_i\le R^{1/5}$ let $G=\Delta_{h_1}\Delta_{h_2}\Delta_{h_3}F$ on the overlap interval with $\Delta_h F(n)=F(n+h)-F(n)$. Write $c=B h_1h_2h_3$ and $l=\lambda U_1/x$.

**Lemma.** On any nonempty overlap,
$$
 |G''|\asymp c,\qquad
 G'''/G''=(-6+o(1))l,\qquad
 G''''/G''=(42+o(1))l^2 .
$$
The dual action $V(s)=G(n_s)-sn_s$ with $G'(n_s)=s$ on the derivative image satisfies
$$
 V^{(4)}(s)=(-66+o(1))\frac{l(n_s)^2}{G''(n_s)^3},\qquad
 |V^{(4)}|\asymp \frac{U_1^2}{c^3 N_0^2}.
$$
All errors are uniform, including for small $U_1$.

**Proof.** With $a=\sigma+y/(Rx)$ the argument of $L$ at step displacement $w$ is exactly
$$
 a+\frac{\lambda Z_* w}{Rx^2(1+lw)} .
$$
For $k=5,6,7$ this gives
$$
 F^{(k)}=k!Rx\sum_{j=2}^k \frac{L^{(j)}(a)}{j!}
       \left(\frac{\lambda Z_*}{Rx^2}\right)^j
       \binom{1-j}{k-j} l^{k-j}.
$$
The first term is $k!Rx(L''(a)/2)(\lambda Z_*/(Rx^2))^2(-l)^{k-2}$. The uniform inverse estimates of *One-shift covariance at growing scales* give $|L''|\asymp\Lambda$ and $L^{(j)}=O_j(\Lambda)$ for the higher terms. Thus their relative sizes are $O_j((1/(RU_1))^{j-2})$ since $|Z_*|/x$ is bounded. Here $1/(RU_1)=\lambda/d=o(1)$. Taking ratios gives the displayed coefficients for $F^{(6)},F^{(7)}$ relative to $F^{(5)}$, whose magnitude is comparable to $B$ with fixed sign.

The corresponding derivatives of $G$ integrate these derivatives over a shift box with sides $h_i$. Throughout the box $l$ changes by a relative $O(R^{1/5}/N_0)=o(1)$ since $N_0\gg R^{11/25}$. Integrating with the fixed sign of $F^{(5)}$ gives the first assertions. Now $V'=-n_s$ and $n_s'=1/G''(n_s)$, so
$$
 V^{(4)}=\frac{G''''/G''-3(G'''/G'')^2}{(G'')^3}
$$
at $n_s$. Substitution gives $42-3\cdot36=-66$ and proves the lemma. $\square$

# Transformation with uniform endpoint errors

Write $e(t)=\exp(2\pi\mathrm i t)$. Let $J$ be any subinterval of the overlap and assume $0<c\le1$ and $M=cN_0\ge1$. Trim $J$ to the closed interval between its first and last included integers. Empty sums or one integer can be bounded directly by one. For the trimmed interval we have
$$
 \sum_{n\in J\cap\mathbb Z} e(G(n))
 =\sum_{k\in G'(J)\cap\mathbb Z}
 \frac{e(V(k)+\operatorname{sgn}(G'')/8)}{\sqrt{|G''(n_k)|}}
 +O(c^{-1/2}\ln(2N_0)).
 \tag{1}
$$
Here and below $G'(J)$ denotes the image interval regardless of orientation. The weight in the transformed sum has supremum plus total variation $O(c^{-1/2})$, since $|G'''|\ll c/N_0$ and $|J|\ll N_0$.

**Proof.** Conjugating if necessary, take $G''>0$. Write $J=[A,B_1]$, $\alpha=G'(A)$, $\beta=G'(B_1)$. The elementary Fourier series of the periodization of $\mathbf1_J e(G)$ at zero expresses the left side, with half endpoint weights, as the symmetric limit of
$$
 \sum_{k}\int_J e(G(v)-kv)\,dv.
$$
Indeed the periodization is piecewise smooth and its Fourier series converges to the midpoint of the one-sided limits there. Restoring full weights costs $O(1)$.

For $k$ at distance at least one outside $[\alpha,\beta]$, integrate once by parts. The integrated remainder is bounded by a constant times
$$
 \int_\alpha^\beta |w-k|^{-2}\,dw ,
$$
whose sum is $O(\ln(2+\beta-\alpha))$ by summing the inverse squares from distance one at each end. The endpoint terms involve sums of $1/(\alpha-k)$ and $1/(\beta-k)$ since $A,B_1$ are integers. In the symmetric limit each is $O(\ln(2+\beta-\alpha))$. For example center the symmetric truncation at the nearest integer to $\alpha$ without changing its limit. Pairing opposite indices at distance at least two from that center gives $O(j^{-2})$ per complete pair at index $j$. The missing partners leave at most a harmonic sum through $\beta-\alpha+3$, with denominators bounded away from zero. The same proof applies at $\beta$.

The boundedly many integers within distance one of either endpoint of the derivative interval contribute $O(c^{-1/2})$ by the integral second derivative estimate, and their terms on the right of (1) satisfy the same bound. For the remaining interior $k$ let $n_k$ solve $G'(n_k)=k$ and put
$$
 y=\operatorname{sgn}(v-n_k)\sqrt{2(G(v)-kv-V(k))/c}.
$$
The derivative $dy/dv$ is bounded above and away from zero. Indeed $|y|\asymp|v-n_k|$ and $|G'(v)-k|\asymp c|v-n_k|$. The inverse Jacobian $a(y)=dv/dy$ satisfies
$$
 a(0)=\sqrt{c/G''(n_k)},\qquad |a'(y)|\ll 1/N_0.
$$
For the derivative bound write $y$ as $v-n_k$ times the square root of the Taylor integral average of $G''/c$ with weight $2(1-t)$ on $[0,1]$. Its first two differentiated averages are $O(1/N_0)$ and $O(1/N_0^2)$ by Section 1, giving $|d^2y/dv^2|\ll1/N_0$.

The constant part $a(0)$ integrated with $e(cy^2/2)$ over the full real line gives $a(0)e(1/8)/\sqrt c$ by the Fresnel integral. Truncation at the transformed endpoints costs $O((k-\alpha)^{-1}+(\beta-k)^{-1})$ by integration by parts on the two tails. For $a(y)-a(0)$ integrate absolutely on $|y|\le c^{-1/2}$, using $O(|y|/N_0)$, and integrate by parts on the rest with divisor $2\pi\mathrm i cy$. The total error from the difference is $O(\ln(2N_0)/(cN_0))$ per frequency including the boundary terms. There are $O(cN_0)$ frequencies and the truncation errors sum harmonically. Multiplication by $e(V(k))$ and summation give (1). $\square$

## Two further differences

For a phase $V$ with $|V^{(4)}|\asymp D$ on an interval of length $O(M)$, $M\ge1$, every subinterval satisfies
$$
 \frac1M\left|\sum_k e(V(k))\right|
 \ll D^{1/14}+(M^4D)^{-1/8}+M^{-1/8}.
 \tag{2}
$$
To see this let $P_*=\min(D^{-1/14},(M^4D)^{1/8},M^{1/8})$. For $P_*\le2$ use the trivial bound. Otherwise choose two lengths $J_1,J_2$ between $P_*^2,P_*^4$ respectively and $M$ such that
$$
 P_*^8 M^{-2}\le D J_1J_2\le P_*^{-8}.
$$
Indeed $D P_*^6\le P_*^{-8}$, $D M^2\ge P_*^8 M^{-2}$, and $M\ge P_*^8$. Round down at constant cost. Two applications of the differencing inequality in Section 1 of *Sharp lower events* bound the fourth power of the normalized sum by
$$
 \ll J_1^{-2}+J_2^{-1}+\sqrt{D J_1J_2}
                      +1/(M\sqrt{D J_1J_2})\ll P_*^{-4}.
$$
The last two terms follow by the second derivative test averaged over positive shifts, since the twice differenced second derivative has magnitude comparable to $D h_1h_2$ and $\sum_{h<J} h^{-1/2}\le2\sqrt J$. This proves (2).

For $M=cN_0\ge1$ apply (2) with $D=U_1^2/(c^3N_0^2)$ in (1) by partial summation. The resulting bound, divided by $N_0$, is
$$
 \ll c^{2/7} U_1^{1/7} N_0^{-1/7}
 +c^{3/8} U_1^{-1/4} N_0^{-1/4}
 +c^{3/8} N_0^{-1/8}
 +\frac{\ln(2N_0)}{N_0\sqrt c}.
 \tag{3}
$$
When $M<1$ the ordinary second derivative test gives $O(\sqrt c+1/(N_0\sqrt c))$, absorbed by the last term. Thus (3) applies for $0<c\le1$ including very short intervals.

# A uniform line estimate across dyadic scales

Write $t=R^q$, $|q|\le3/50$, and retain $|Z_*|\ge R^{-3/100}t$. Define
$$
 \begin{aligned}
 r&=\tau+1/10000+(3/25)\min(q,0),\\
 n_*&=1/2+q,\qquad a_*=1/2+2\tau+4q-14r,\qquad
 p_*=1/2-2\tau-6/100+q.
 \end{aligned}
$$
For the phase $F$ in Section 1 and every subinterval of its piece on the line,
$$
 \frac1{N_0}\left|\sum_n e(F(n))\right|\ll R^{-r}.
 \tag{4}
$$
In particular all affine terms are allowed. For $r\le0$ the trivial bound suffices.

**Proof.** The geometry gives
$$
 N_0\gg R^{n_*},\qquad B R^{14r}\ll U_1^3 R^{-a_*},\qquad
 N_0^5 B\gg R^{p_*}.
$$
The last inequality uses $U_1\ge1/(R\lambda)$ and the lower bound on $|Z_*|$. The following strict inequalities hold with uniform positive margins:
$$
 \begin{gathered}
 n_*>16r,\quad p_*>16r,\quad 8r<1/5,\quad a_*>0,\\
 (2a_*+n_*)/7>8r,\qquad (3a_*+n_*)/8>8r .
 \end{gathered} \tag{5}
$$
They are affine on each half of the parameter rectangle, so it suffices to test $q=-3/50,0,3/50$ at $\tau=0,1/54$. The minimum margins in the last row are $683/472500$ and $16301/1080000$.

If $B\le R^{-30r}$, repeat Section 1 of *Sharp lower events* with this $r$. The three real lengths can be chosen between $R^{2r},R^{4r},R^{8r}$ respectively and $N_0$, with product $H$ satisfying
$$
 R^{16r}N_0^{-2}\le BH\le R^{-16r},
$$
by (5) and $B R^{14r}\le R^{-16r}$. Round down at constant cost. The fifth derivative of $F$ has magnitude comparable to $B$ by Section 1. After three differences the ordinary second derivative estimate bounds the average of the normalized final sums by $O(\sqrt{BH}+1/(N_0\sqrt{BH}))=O(R^{-8r})$. This uses the fixed sign of $F^{(5)}$ on the whole piece, so large shifts here do not require the approximation for $V^{(4)}$. The three diagonal costs are $O(R^{-8r})$ and taking eighth roots proves (4).

If $B>R^{-30r}$, choose $H_i=\lfloor R^{2^i r}\rfloor$ for $i=1,2,3$. These lengths do satisfy the shift restriction in Section 1 by (5). As in *Sharp lower events*, the eighth power of the left side of (4) is bounded by a constant times
$$
 H_1^{-4}+H_2^{-2}+H_3^{-1}
 +\frac1{H_1H_2H_3}\sum_{1\le h_i<H_i}
 \frac1{N_0}\left|\sum e(G(n))\right|,
$$
where the inner sums are over the corresponding overlaps. Empty sums vanish. Apply (3) using $c=B h_1 h_2 h_3\ll U_1^3 R^{-a_*}$, eventually below one. The first term of (3) costs $O(R^{-(2a_*+n_*)/7})$. The next two together cost $O(R^{-(3a_*+n_*)/8})$, since $U_1^{9/8-1/4}\le1$. For the last term average the reciprocal square roots of the shifts to obtain
$$
 \ll\frac{\ln(2N_0)}{N_0\sqrt{B H_1H_2H_3}}
 \ll(\ln R)R^{-n_*+8r}.
$$
Here $N_0\le R^{1+3/50}$ since $\lambda\ge1/R$. By (5) every bound is $O(R^{-8r})$, as are the three diagonal costs. This proves (4). $\square$

# Sharp lower probabilities with two prescribed shifts

**Theorem.** Use *Sharp lower events* on $\Lambda=\lambda_0 b^N$ for $b=2,4$ with
$$
 0\le\tau\le1/54,\qquad R=\Lambda^{1/(3-2\tau)}.
$$
Take $X(u)$ either to be the translated phase model, with both active shifts $\eta,\xi$ prescribed and all other shifts arbitrary, or $F_b(\Lambda u)$ of the original recursion with zero shifts. Let $U$ have density $\omega(u)=1/(u\ln b)$ on $[1,b]$. Uniformly in $\tau$, the shifts, the allowed primitive step and $s$ on any compact positive range,
$$
 R^3\Pr_U(X(U)\le L_b+s/R)
   = c_b s^3+\mathcal R(\mathbf1_{s\mathcal K})+O(R^{-1/10000}).
 \tag{6}
$$
The correction is exactly (2) of *Sharp lower events*. In particular $c_b=\omega(u_b)\operatorname{vol}(\mathcal K)$ and the section of $s\mathcal K$ at $z$ is
$$
 (s-\alpha z)[-1/B_i,1/A_i]\ \times\
 (s+\gamma z)[-1/B_j,1/A_j]
$$
when both factors are nonnegative, empty otherwise. Use $i=8,5$ for $b=2,4$ respectively and $j=i-1$. For the primitive step $(d/R,m-\sigma d)$ of Section 1 with $1\le d\le\sqrt R$, put $a=m/d$. Outside $R|a-\sigma|\le C$ the correction is zero, where $C$ is sufficiently large as in *Sharp lower events*. Inside the band use the unshifted lifts $f,g$ relative to the moving ties and set
$$
 \begin{aligned}
 L(a)&=g(u_a)-a f(u_a),\qquad g'(u_a)/f'(u_a)=a,\\
 z_0&=DR(a-\sigma),\qquad
 \zeta=(R/d)\langle d(L(a)+\xi-a\eta)\rangle,\\
 \mathcal R(P)&=\frac{R^\tau}{d}\omega(u_b)\sqrt{2/K}
       \int P(z_0,v,w)(w-\sigma v-\zeta)_+^{-1/2}\,dv\,dw .
 \end{aligned}
$$
Here $D=V_i/K$ is the geometric constant, distinct from the derivative scale in Section 2. We use the signed representative in $[-1/2,1/2)$ and the kernel vanishes for nonpositive argument.

**Proof.** We give the parameter changes in the proof of *Sharp lower events*. Use the scaled coordinates there and smooth the indicator of a slightly perturbed dilation by convolution with a smooth probability density of radius $\rho$. Set
$$
 \rho=R^{-1/20},\quad \delta=R^{-3/50},\quad
 T=R^{3/50},\quad\kappa=R^{-3/100}.
$$
The uniform section Lipschitz bound follows from the rectangular sections and is preserved by convolution. The zero frequency contributes the volume up to $O(1/R)$. Outside the band $|y|\le Cx$ with $x=h/R$, $y=p-\sigma h$ for integer modes $p,h$, $h\ge0$, two integrations by parts cost
$$
 \ll \rho^{-2}(\Lambda/R)^{-2}(R/\rho+R^2)\ll R^{-1}.
$$
For $h>0$ in the band the two tails outside $\delta<x\le T$ cost
$$
 \ll R^\tau(\sqrt\delta+T^{3/2}(\rho T)^{-20})\ll R^{-1/100}
$$
by the integral second derivative estimate, with twenty integrations in the last smoothing variable for the high tail. For each remaining term the stationary approximation has error
$$
 \ll\frac{\ln R}{h\mu}+\frac{T+\ln R}{R\sqrt{h\mu}},
 \qquad \mu=\Lambda/R^2.
$$
Indeed $\Lambda\ge R^2$ and the stationary calculation there uses only the section Lipschitz bound and bounded first moments. Since $h\mu\ge R^{2-2/54-3/50}$ and there are $O(RT^2)$ modes, the sum of these errors is $O(R^{-7/10})$.

The stationary terms have prefactor $R^{\tau-1}$ and phase $RxL(\sigma+y/(Rx))+h\xi-p\eta+1/8$. On each dyadic strip $t<x\le2t$ inside the cutoffs, the weighted sum on a retained noncentral line before this prefactor is
$$
 \ll N_0 R^{-r}t^{-1/2}\min(1,t^{-2}).
$$
For $t<1$ apply (4) by partial summation with the section Lipschitz estimate. For $t\ge1$ use the four corners of each translated section before averaging the convolution. The section coordinate is $Dy/x$ minus a constant, hence multiplication of an affine endpoint by $x$ gives an affine phase in $x,y$. Section membership cuts a line down to an interval. Each remaining weight has supremum plus variation $O(t^{-5/2})$, so (4) again applies. The lines with $0<|Z_*|<\kappa t$ satisfy the same bound without $R^{-r}$ by trivial summation.

There are $O(tR\lambda)$ noncentral lines per strip and at most $2\kappa tR\lambda$ discarded lines by the primitive lattice spacing. Restoring the prefactor, the total is
$$
 \ll \sum_t (R^{\tau-r}+R^\tau\kappa)t^{3/2}\min(1,t^{-2})
 \ll R^{-1/10000}.
$$
Indeed $R^{\tau-r}=R^{-1/10000}\max(1,t^{-3/25})$ and the dyadic sum remains bounded near zero.

For the central progression $(h,p)=k(d,m)$ in the band retain the exact phase $x\zeta+1/8$ modulo one. As in *Sharp lower events*, the section transform with weight $x^{-1/2}$ has bounded absolute integral and supremum plus variation $O(\delta^{-1/2})$ on the truncated interval. At mesh $d/R\le R^{-1/2}$ split at $|\zeta|=R^{1/10}$. Variation below the split, geometric sums and integration by parts above it, and extension to the full half-line together cost
$$
 \ll R^\tau\left(R^{-1/2}(\delta^{-1/2}+R^{1/10})
   +\delta^{-1/2}R^{-1/10}+\sqrt\delta+T^{-3/2}\right)
 \ll R^{-1/100}.
$$
The Abel inversion of *Power gap* gives precisely $\mathcal R$ applied to the smoothed test. If the line is absent there is no central contribution.

Finally, $O((\ln\Lambda)^2/\Lambda)=o(R^{-2})$ uniformly for the original recursion. The localization and transverse tie estimates in *Sharp lower events* therefore bracket the event by smoothed dilations at $s\pm C_1\rho$ since $1/R=o(\rho)$. The volume changes by $O(\rho)$ and the bounded section layer has area $O(\rho)$ uniformly at $z_0$. Splitting the singular kernel at argument $\rho$ costs $O(R^\tau\sqrt\rho)=O(R^{-1/200})$ after the full prefactor. This proves (6). $\square$

# Minimum, limitations and checks

The section correction is nonnegative in (6). For each fixed $s>0$ the probability is positive on every sufficiently late block, since $c_b>0$. At $\tau=1/54$ we have $R=\Lambda^{27/80}$. The envelope bounds the phase model below by $L_b$ and the original recursion below by $L_b-O((\ln\Lambda)^2/\Lambda)$. Thus after multiplying the minimum gap by $R$, its lower limit is nonnegative and its upper limit is at most $s$. Sending $s$ to zero gives
$$
 \boxed{\min_{1\le u\le b}F_b(\Lambda u)-L_b=o(\Lambda^{-27/80})}.
$$
The translated minimum has the same estimate uniformly. The gain over $1/3$ is $1/240$. The positive lower bound of order $1/\Lambda$ for the original recursion from *Finite lower edge* still leaves the optimal exponent open. Formula (6) does not settle smaller scales beyond this range. It makes no determination of the arithmetic type of either optimizer or of the recurrence of an enhanced correction for the actual unshifted recursion.

With Python 3.10 or later and assertions enabled, run

    python3 verify_sharp_gap.py | diff - sharp-gap-checks.txt
    python3 verify_dual_gap.py | diff - dual-gap-checks.txt

The first checks the corner identities and the previous exponents. The second verifies the coefficient arithmetic in Section 1, the monomial powers in (3), all six vertex tests for (5), and the transfer inequalities at the adverse endpoint. For example the boundary layer saves $7/1080$ and the low frequencies save $31/2700$. These verify arithmetic in the proof and give no effective first block.

The probability uses logarithmic sampling of the outer scale inside a block. There is no averaging over translations or equidistribution assumption on the prescribed block orbit. The exponent $\tau$ and denominator $d$ above are independent of the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
