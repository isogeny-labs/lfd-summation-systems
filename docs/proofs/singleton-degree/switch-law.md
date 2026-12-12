# The limiting two-maxima problem

Use *Switching of the maximizing phase in base two* and the notation there. The expected scale for the offset from $z_j(p)=Y/p-j\ell_p$ is $\varepsilon_p^2$, where $\varepsilon_p=p\exp(-Y/p)$. We first determine the maximizers of the proposed local model, independently of its validity for a given rectangle.

**Lemma.** For $\kappa,A>0$ the function
$$
 \Phi_a(x)=a x-\frac{\kappa}{2}x^2+A(x_+)^{3/2}
$$
has exactly one global maximum for every real $a$ except
$$
 a_*=-\frac{27 A^2}{64\kappa}.
$$
At $a_*$ there are exactly two maximizing points
$$
 x_-=-\frac{27 A^2}{64\kappa^2},\qquad
 x_+=\frac{81 A^2}{64\kappa^2},\qquad
 x_+-x_-=\frac{27 A^2}{16\kappa^2}.
 \tag{1}
$$
All global maximizers for all $a$ are nonzero, with strictly negative second derivative.

**Proof.** The function tends to minus infinity at both ends. Zero is not a maximum since the derivative there is $a$, and at $a=0$ small positive arguments improve the value. For $a\ge0$ there is just one positive critical point, a strict maximum. For $a<0$ the negative maximizer is $a/\kappa$. On the positive axis the stationary equation is
$$
 a=\kappa r^2-\tfrac32 A r,\qquad r=\sqrt x>0.
$$
Only the larger root, strictly above $3A/(4\kappa)$, can be a local maximum, since the derivative does not change sign at a double root. At such a point comparison with the negative maximum gives
$$
 \Phi_a(r^2)-\Phi_a(a/\kappa)
   =-\frac{\kappa}{2}(r^2-a/\kappa)^2+A r^3
   =A r^2\left(r-\frac{9A}{8\kappa}\right).
$$
The unique equality occurs at $r=9A/(8\kappa)$ and gives (1). The negative curvature at a positive maximizing point follows from $-\kappa+3A/(4r)<0$, while on the negative side the second derivative is $-\kappa$. $\square$

# A deterministic separation condition

Normalize the side lengths to $1,r$ with $r>1$. A common rescaling multiplies the central width and its leading square root coefficient by the same factor, so the normalized scalar problem is unchanged. In the notation of *Switching*, write
$$
 f(x)=x_+^{3/2}-(x-1)_+^{3/2}-(x-r)_+^{3/2}+(x-1-r)_+^{3/2},
 \qquad m=\max f,\quad c=1+r .
$$
Define the three log level parameters
$$
 Y=\ln(m/f(c)),\qquad Z_1=\ln(m/f(1)),\qquad Z_2=\ln(m/f(r)).
$$
The increasing inverse has breakpoints at $Z_1,Z_2$, the decreasing inverse at $Y$. Let $W_0(v)$ denote the length at level $m\exp(-v)$ and $k(0)=\lim_{v\downarrow0}W_0(v)/\sqrt v$. We use
$$
 \ell_p=\frac{\ln 2}{3-2p},\quad
 F_p(x)=\frac{W_0(px)}{k(0)\sqrt p},\quad
 S_p(y)=\sum_{n\ge0}\exp(-n\ell_p)F_p(y+n\ell_p).
$$
At $p=0$ set $F_0(x)=\sqrt{x_+}$. By *Maximum width over all phases*, for small positive $p$ all global maximizers of the scalar width occur at spacing $\ell_p$. Their offsets are interior to a fixed small closed interval $I\subset(0,\ell_0)$ around the limiting optimum $y_2$. The only active branch on $I$ is
$$
 B_p(y)=G_p(S_p(y))+8\ell_p-y,\qquad
 G_p(s)=F_p^{-1}(\exp(-8\ell_p)s).
 \tag{2}
$$
The corresponding phase is $(B_p(y)+y)/\ell_p$ modulo one.

Let $J_j=\{p:z_j(p)\in I\}$ in the small positive exponent range. Call $p$ exceptional when at least two distinct phases maximize. We use three results of *Switching* for large $j$.

* There is at least one exceptional exponent in $J_j$ and the intervals are disjoint.
* Every maximizer at an exceptional $p\in J_j$ satisfies $|y-z_j(p)|=O(\varepsilon_p^2)$.
* All exceptional exponents in $J_j$ lie within $O(j^{-2}\exp(-\gamma j))$ of $\widehat p_j$, for some $\gamma>0$. This center solves $z_j(\widehat p_j)=\widehat y_j(\widehat p_j)$, where $\widehat y_j(p)$ maximizes (2) on $I$ with the sum cut off at $\lfloor\theta j\rfloor$. Here $\theta>0$ is fixed sufficiently small for the peak expansion there.

For a fixed $M>0$ consider the indices satisfying
$$
 \left\|\frac{Z_i-Y}{\widehat p_j\ell_{\widehat p_j}}\right\|_{\mathbb R/\mathbb Z}
      \ge j^{-M}\qquad(i=1,2).
 \tag{3}
$$
Set $s_c=-f'(c)$, $A_c=f(c)/s_c$ and define the constants of Section 1 by
$$
 \kappa=-B_0''(y_2)>0,\qquad
 A=G_0'(S_0(y_2))\exp(y_2)\,\frac{A_c^{3/2}}{s_c k(0)}>0.
 \tag{4}
$$
Here $G_0(s)=\exp(-16\ell_0)s^2$, and strict negativity of $B_0''$ follows from the off-diagonal calculation in *Minimum width over all phases*.

**Theorem.** For every sufficiently large index satisfying (3), there is exactly one exceptional exponent $p_j\in J_j$. It has exactly two maximizing offsets and
$$
 y_j^\pm=z_j(p_j)+\varepsilon_{p_j}^2(x_\pm+o(1)),\qquad
 \operatorname{dist}_{\mathbb R/\mathbb Z}(t_j^+,t_j^-)
 \sim \frac{27 A^2}{16\kappa^2\ell_0}\,p_j^2\exp(-2Y/p_j).
 \tag{5}
$$
Here $t_j^\pm$ are their phases. All limits in the deterministic result are along indices satisfying (3). Section 5 will show that for almost every aspect these conclusions hold for all sufficiently large indices.

# Local estimates in the moving coordinate

Write $z=z_j(p)$, $w=y-z$ and $H_j(p,w)=B_p(z+w)$. Work on the box
$$
 |p-\widehat p_j|\le j^{-2}\exp(-\gamma' j),\qquad
 |w|\le j^{-M-2}
 \tag{6}
$$
with $0<\gamma'<\min(\gamma,2\ell_0)$. We have $p\sim Y/(j\ell_0)$, $z\to y_2$ uniformly there, and the parameter interval is inside $J_j$ eventually. Indeed $z_j(\widehat p_j)\to y_2$ by the truncated convergence and $z_j'=O(j^2)$ on this scale. By (3), throughout the box all arguments $v_n=p(y+n\ell_p)$ have distance at least a constant times $j^{-M-1}$ from either $Z_i$. To see this, use
$$
 v_n=Y+p\big(w+(n-j)\ell_p\big).
$$
The change of $(Z_i-Y)/(p\ell_p)$ from the center is $O(\exp(-\gamma' j))$ by differentiation. For $n\ne j$ the distance from $Y$ is at least a constant times $1/j$.

## The regular part

In the $j$th term only, replace the decreasing inverse at $Y+pw$ by the continuation from $pw\le0$ obtained by omitting $(x-c)_+^{3/2}$ near $c$. This continuation is analytic by $f'(c)\ne0$. Write $S_p^{\rm reg}$ and $B_p^{\rm reg}$ for the modified sum and objective, evaluated in the original offset $y$. On (6) we have
$$
 \partial_y^2 B_p^{\rm reg}(y)=-\kappa+o(1),\qquad
 \partial_p\partial_y B_p^{\rm reg}(y)=O(1)
 \quad\text{at fixed }y .
 \tag{7}
$$
The corresponding first partial derivatives are bounded as well.

Here are the details justifying the differentiations. Up to $\lfloor\theta j\rfloor$, $F_p(x)=\sqrt{x}\,V(px)$ for an analytic function $V$ on a neighborhood of the retained log deficits with $V(0)=1$. This is the peak expansion of *Minimum width*. The arguments $x=y+n\ell_p$ are bounded away from zero. The summands and their derivatives through order two in $y,p$ are bounded by a polynomial in $n$ times $\exp(-n\ell_0)$, uniformly on the box. Thus the pure offset derivatives through order two approach those of the limiting sum at $y_2$.

For $n>\lfloor\theta j\rfloor$ the deficits are bounded away from zero. On a compact positive range the two inverse derivatives through order two have at most polynomial growth in $j$ under the distance bounds above. Indeed the slopes at the finitely many breakpoints are nonzero and the second derivatives on either side are at worst inverse square roots by the rectangle formula. At the modified inverse its own breakpoint is removed. For large $v$ the bounds on the width and both derivatives are $O(\exp(2v))$ by *Switching*, (5). After differentiation at fixed $y$ the factors from $p^{-1/2}$, the arguments and the weights are bounded by a polynomial in $j,n$ times the geometric weight. Thus all tail sums through order two are exponentially small, using $1-2p\ge26/27$. These local estimates hold on slightly enlarged boxes with the same types of bounds. The functions $G_p$ and their derivatives of any fixed finite order are uniformly bounded on the required compact positive input range by analytic inversion near $p=0$. This proves (7).

## The fractional term and mixed derivative

For $v=Y+u$ with $u>0$ small, the change in the decreasing inverse from its analytic continuation is
$$
 u^{3/2} L(\sqrt u),\qquad L(0)=A_c^{3/2}/s_c ,
$$
with $L$ analytic near zero. Indeed put $x=c+u b$ in the inverse equation, divide the difference from $f(c)$ by $u$, and solve for $b$ as a function of $\sqrt u$. The derivative in $b$ at $u=0$ is $-s_c$, the solution starts at $b=A_c>0$, and the extra term in the equation is $\sqrt u\,b^{3/2}$. This yields the coefficient stated and permits differentiation of the expansion. Therefore the difference between the full sum and the regular sum in the moving coordinates is exactly
$$
 D_j(p,w)=\frac{\varepsilon_p\exp(z)}{k(0)}(w_+)^{3/2}
                 L(\sqrt{p w_+}).
 \tag{8}
$$
Here $p\exp(-j\ell_p)=\varepsilon_p\exp(z)$. Both (8) and its first $w$ derivative, as well as their $p$ derivatives at fixed $w$, are exponentially small uniformly on the box. Indeed each $p$ differentiation costs at most a polynomial in $j$, and the fractional power is taken in a coordinate fixed under this differentiation. At $w=0$ both expressions and their $p$ derivatives are zero.

Apply the integral mean value formula to the change in $G_p$ with input increment $D_j$. The factor multiplying $D_j$ tends uniformly to $G_0'(S_0(y_2))$. Its first $w$ derivative is bounded, and the $p$ and mixed derivatives at fixed $w$ are polynomially bounded by (7), its sum estimates and $z'=O(j^2)$. Thus the fractional contribution to $\partial_p\partial_w H_j$ is exponentially small even across $w=0$. The regular contribution by (7) is $(-\kappa+o(1))z'+O(1)$. Since $z'=-Y/p^2-j\ell_p'$, this proves
$$
 \partial_p\partial_w H_j(p,w)=(\kappa Y+o(1))/p^2>0
 \tag{9}
$$
uniformly on (6). Differentiation here is always at fixed moving offset.

## The limiting objective

Put $a_j(p)=\partial_w H_j(p,0)/\varepsilon_p^2$. Along any sequence in (6) with $a_j(p)\to a$ the functions
$$
 \Psi_{j,p}(x)=
 \frac{H_j(p,\varepsilon_p^2 x)-H_j(p,0)}{\varepsilon_p^4}
 \longrightarrow \Phi_a(x)
 \tag{10}
$$
converge in $C^1$ on compact intervals and in $C^2$ on compact sets excluding zero. For the regular part integrate the curvature estimate (7) and use the equality of the full and regular slopes at zero. In (8), substitution of $w=\varepsilon_p^2 x$ and division by $\varepsilon_p^4$ leave
$$
 \exp(z)(x_+)^{3/2} L(\varepsilon_p\sqrt{p x_+})/k(0).
$$
This converges with the indicated derivatives by analyticity of $L$. The multiplier from $G_p$ tends to its stated constant with vanishing first and second derivatives in $x$ on the respective sets, by the regular estimates and the chain rule. This gives exactly $A$ in (4).

# The number and location of switches

Take any exceptional $p$ in $J_j$. It lies in (6) for large $j$. Its maximizing offsets have $w=O(\varepsilon_p^2)$ by *Switching*. The regular derivative changes by $O(|w|)$ from its value at zero, and the fractional term contributes $O(\varepsilon_p\sqrt{|w|})$ by (8). Stationarity at one maximizer therefore gives $a_j(p)=O(1)$. Thus along any sequence of such exceptions we can take a convergent subsequence of slopes and of the scaled least and greatest maximizers.

Both limit points are global maximizers of $\Phi_a$. Indeed for each fixed competitor $x$ the argument in (10) is eventually feasible in $I$, so the maximizing inequalities pass to the limit for every real $x$. The two limit points cannot coincide. Otherwise their common limit is nonzero with strictly negative second derivative by Section 1. On a fixed small interval around that point (10) then gives strict concavity for large $j$, ruling out the two distinct maximizing arguments. Thus $a=a_*$ and the two limiting points are precisely (1). As this applies along every subsequence, all exceptional slopes tend to $a_*$, and all maximizing arguments in rescaled coordinates eventually lie in two disjoint small neighborhoods of the points (1). On each neighborhood the second derivatives are strictly negative by the same argument. There are exactly two maximizers, one on each side. The first formula in (5) follows, and the second follows by division of the offset difference by $\ell_p$, since the two objective values agree.

There cannot be two exceptional exponents $p'<p''$ in the same $J_j$ for large $j$. Use the positive maximizing moving offset $w_+$ at $p'$ and the negative one $w_-$ at $p''$, keeping both offsets fixed for comparison. The full rectangle $[p',p'']\times[w_-,w_+]$ lies inside (6), so these points remain admissible throughout. By (9),
$$
 p\longmapsto H_j(p,w_+)-H_j(p,w_-)
$$
is strictly increasing. This contradicts its nonnegative value at $p'$ and nonpositive value at $p''$. Existence from *Switching* completes the deterministic theorem. $\square$

There is a further location estimate. The unscaled moving slope $\partial_w H_j(p,0)$ has a unique zero $p_j^\circ$ in the parameter window (6), and
$$
 p_j-p_j^\circ=
 \left(\frac{a_*}{\kappa Y}+o(1)\right)p_j^2\,\varepsilon_{p_j}^2 .
 \tag{11}
$$
Indeed at $p_j$ the slope is $(a_*+o(1))\varepsilon_{p_j}^2<0$. By (9) moving right by a sufficiently large constant times $p_j^2\varepsilon_{p_j}^2$ makes it positive. This remains inside the window because $\gamma'<2\ell_0$ and the original localization bound uses $\gamma>\gamma'$. Strict monotonicity and the mean value theorem give (11). In particular the zero of the slope at the breakpoint occurs strictly after the actual change of global maximizer.

# Generic separation in the aspect ratio

**Theorem.** For Lebesgue almost every $r>1$, condition (3) holds with $M=2$ at all sufficiently large indices. In fact, the set of aspects for which the conclusion (5) with exact multiplicities fails infinitely often has Hausdorff dimension zero.

**Proof.** Let $R_i(r)=Z_i(r)/Y(r)$. Both functions are real analytic on $(1,\infty)$. The maximum occurs at a unique $x_0\in(r,1+r)$ with $f''(x_0)<0$, so its location and height are analytic locally in $r$ by the implicit function theorem. The three breakpoint values are positive analytic functions there, all below the maximum.

Neither ratio is constant. For large $r$ the stationary equation gives
$$
 \sqrt{x_0-r}=\sqrt{x_0}-\sqrt{x_0-1}
             =1/(\sqrt{x_0}+\sqrt{x_0-1}).
$$
Thus $x_0-r=O(1/r)$. On $[r,x_0]$ the nonnegative derivative is $O(r^{-1/2})$, so $m-f(r)=O(r^{-3/2})$. Direct expansion gives $m\sim(3/2)\sqrt r$ and $m-f(1+r)\to1$. Consequently $Y\sim1/m$, $Z_2/Y\to0$ and $Z_1/Y\to\infty$ since $f(1)=1$. This proves the required nonconstancy. Remove the discrete zero sets of $R_i'$ and cover the remainder by countably many compact subintervals on which both absolute derivatives are bounded below by positive constants.

On any such compact subinterval use one fixed cutoff fraction $\theta$ for $\widehat p_j$ and one fixed offset interval $I$. To justify this, the analytic expansion of $W_0(v)/\sqrt v$ at zero has locally uniform radii and derivative bounds in $r$ by the analytic inverse at the peak. Indeed the signed square root of the logarithmic deficit in the local displacement is analytic jointly with the aspect and has nonzero displacement derivative. The inverse difference at the two signs gives the claimed analytic factor. Compactness gives a common small deficit cutoff, and $Y$ is bounded above and away from zero. Thus one can fix $\theta$ as in *Switching*, reducing it if necessary. The limiting offset problem is independent of $r$ after normalization. The two strict derivative signs at the endpoints of $I$ and the strictly negative limiting curvature persist for the finite sums uniformly by the same geometric majorants as in Section 3. This also holds on slightly enlarged exponent ranges with $p\asymp1/j$ near the center. Differentiation of the retained terms in $r$ and in $p$ at fixed offset, including one offset derivative, costs at most polynomial factors in $n$ times the geometric weights. Implicit differentiation therefore gives
$$
 |\partial_r\widehat y_j(p,r)|+|\partial_p\widehat y_j(p,r)|=O(1).
$$
The center equation $Y(r)/p-j\ell_p=\widehat y_j(p,r)$ has $r$ derivative $O(j)$ and its $p$ derivative is negative with magnitude comparable to $j^2$. Hence $|\widehat p_j'(r)|=O(1/j)$ uniformly there.

For each $i$ the function tested against integers in (3) is exactly
$$
 T_{i,j}(r)=(R_i(r)-1)
   \left(j+\widehat y_j(\widehat p_j,r)/\ell_{\widehat p_j}\right).
$$
Its derivative is $jR_i'(r)+O(1)$. It is therefore strictly monotone for large $j$, with derivative magnitude comparable to $j$ and range of length $O(j)$. The inverse image of all intervals of radius $j^{-M}$ around integers is covered by $O(j)$ intervals of length $O(j^{-M-1})$. The total length is summable at $M=2$. The first Borel–Cantelli lemma proves the almost-everywhere assertion without any independence assumption.

For each $s_0>0$ choose a positive integer $M$ with $(M+1)s_0>2$. The sum over the same covering intervals of the $s_0$ powers of their lengths is then finite. The limsup of the bad sets is Hausdorff $s_0$-null by tail covers. Outside it the deterministic theorem applies eventually. Taking the countable union of compact subintervals and restoring the countable critical sets leaves the possible failures Hausdorff $s_0$-null for every $s_0>0$. This proves the theorem. $\square$

# Scope and verification

The aspect variable in Section 5 is a free geometric parameter. The dimension bound does not decide whether any prescribed rectangle meets (3), or whether any failures actually occur. No generic condition has been proved for either actual optimizer. The switch law concerns maximization of a scalar function over the phase circle and admissible spacings. Base two has $\ell_p=\ln(2)/(3-2p)$ at the smallest admissible spacing, with $\tau=p$ and $\beta=0$. For a fixed separated aspect all estimates above concern large $j$, equivalently the sequence of small positive switch exponents. There is no numerical uniform cutoff covering all aspects.

For the translated interpretation, take irrational $\sigma$, fixed $s>0$ and lower height $h>0$, and the gauge $g(r')=(r')^p L(1/r')$ of *Exact supremum of suppressed interval widths*. Write $l_Q=Q^{-1/p}$ and $U=l_Q/|\sigma-m'/Q|$ for a convergent $m'/Q$, and let $P_Q$ denote the peak of the grouped maximum. Assume
$$
 \sum_{Q:\,U^{-p}\le a_0}L(1/l_Q)=\infty\quad(a_0>0),\qquad
 \sum_{Q:P_Q>h/2} Qg(l_Q\min(1,U^{-(1-2p)}))<\infty .
$$
Suppression of a height for a prescribed first sequence $\eta$ means that the exact level set in fixed second shifts $\xi$ at that limsup of
$$
 R^{-\beta}\left(R^3\Pr(X_{\eta_N,\xi}\le L_b+s/R)-c_b s^3\right),
 \qquad R=(\lambda_0 b^N)^{1/(3-2\tau)}
$$
has finite Hausdorff $g$-measure on some nonempty open arc. The translated probability samples the outer scale logarithmically. The greatest normalized width $\ln(H/h)/p$ for which some sequence suppresses all of $(h,H)$ is the minimum of $D_p(\ell_p,t)$ on the compact nonempty divergent phase set. Consequently at a switch covered by (5) exactly three choices of abstract nonempty compact phase set achieve the scalar maximum, the two singletons and their union. This count concerns phase sets alone.

For $L=1$ these prescriptions are compatible with the abstract arithmetic tests, as in *Switching*. For the fixed rotation $c_0$ in $c_0-\ln Q/(p\ell_p)$ modulo one, target each desired phase $t$ in turn by putting $Q'$ within $Q/2$ of $\exp(p\ell_p(k+c_0-t))$ using the nearest next partial quotient. Take the integer $k$ large enough that the target exceeds $2Q^{Q+1}$. The phase errors vanish and the growth implies both tests. No claim is made that one optimizer or one continued fraction realizes these prescriptions at every exponent.

Under the divergence test almost every sequence of independent uniform first shifts has no suppressed height by *Exact positive heights*. Infinite local measure does not decide membership of a specified shift. The original recursion has both shifts zero and shares the normalized limsup at that pair by *Dual sums*. No equidistribution on the prescribed orbit is assumed.

## Reproducibility

With Python 3.10 or later and assertions enabled, run

    python3 verify_phase_switches.py | diff - phase-switches-checks.txt
    python3 verify_switch_law.py | diff - switch-law-checks.txt

The second checker verifies 576 rational pairs of model constants and 14,400 evaluations of the positive-side identity
$$
 \Phi_{a_*}(x_-)-\Phi_{a_*}(v^2)=
 (v-9A/(8\kappa))^2
 \left(\kappa v^2/2+Av/8+9A^2/(128\kappa)\right)
 \qquad (v\ge0).
$$
It also checks 200 stationary rectangles and 485 linear examples of the interval covering estimate. The limiting and metric conclusions use the proofs above. These checks do not attempt to distinguish exponentially close maximizing phases by floating-point search.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ and the approximation parameter $U$ are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
