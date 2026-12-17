# A second expansion at the sixth replacement group

Use *Maximizer*, Section 1, with $h=6$. Near the unique limiting optimizer $z_*=(q_*,x_*)$ write $G=N/Z$ and $G_m=N_m/Z_m$ for the limiting and finite scaled losses at an unrestricted breakpoint. We work on a fixed compact neighborhood within the region where the sixth replacement group is strictly partial. This is also the active group of the finite loss there for all sufficiently large $m$. At this stage $q=m/(2\lambda)$ and $x=T s_m/2^m$ are treated as independent variables.

Define polynomials
$$
 a(i)=i(i-1)/2,\qquad
 b(i)=\tfrac12\left(a(i)^2-i(i-1)(2i-1)/6\right).
$$
For $F=N,Z$ let $F^{[1]}$ and $F^{[2]}$ multiply each term of exponent $i$ in $q$ by $-a(i)$ and $b(i)$ respectively. This convention includes negative exponents in the finite replacement sum.

**Lemma.** Uniformly on this neighborhood, including any fixed number of partial derivatives,
$$
 \begin{aligned}
 G_m&=G+H/m+W/m^2+O(m^{-3}),\\
 H&=(N^{[1]}-G Z^{[1]})/Z,\\
 W&=(N^{[2]}-G Z^{[2]}-H Z^{[1]})/Z .
 \end{aligned} \tag{1}
$$

**Proof.** For $0\le i\le m$ the multiplier on $q^i$ is $\prod_{j=0}^{i-1}(1-j/m)$. Inclusion-exclusion through order two gives $1-a(i)/m+b(i)/m^2$. Indeed $b(i)$ is the sum of pair products of the integers $0,\ldots,i-1$. The absolute error is at most the sum of triple products of the probabilities $j/m$, hence at most $a(i)^3/(6m^3)$. For $i>m$ the actual multiplier vanishes and the error is $O(i^6/m^3)$ by direct comparison. For $i=-l$ the multiplier is $\prod_{j=1}^l(1+j/m)^{-1}$. Its second coefficient is half the sum of $(\sum_{j=1}^l j)^2$ and $\sum_{j=1}^l j^2$, exactly $b(-l)$. Taylor remainders are uniform because $1\le l\le5$.

The coefficient errors are independent of $q,x$. Differentiating the positive powers of $q$ costs only polynomial factors in $i$ on the compact neighborhood, where $q$ is bounded away from zero and one. For the numerator, derivatives in $x$ introduce powers of $2^i$ controlled by $e^{-x2^i}$ since $x$ is bounded away from zero. Thus the errors in the summed expansions of $N_m,Z_m$ and their derivatives are $O(m^{-3})$. Taking the quotient proves (1) since $Z_m\ge1$. $\square$

# Residual and switches

For fixed finite $w_0$ put $A=\sqrt2\varphi(w_0)$, $p=1-\Phi(w_0)$, $T=\beta A/p$ and $t=\ln T$. Let $M$ be the worst limiting gap of *Attainable* over adjustable towers at multiplier $\beta$. In the notation of *Large Pool* we maximize $T(U(s)-P_T(s))$ over Poisson means $\lambda\ge0$ and $s=(p/A)2^\theta>0$. Its maximum is $\beta M/p$. The unrestricted breakpoints are $s_m=\sum_{i=0}^m2^i\pi_i$, where $\pi_i=e^{-\lambda}\lambda^i/i!$. We allow $m=\infty$.

Use stars for evaluation at $z_*=(q_*,x_*)$ as certified in *Maximizer*. Define
$$
 \begin{aligned}
 J(q)&=1/(2q)-1+\ln(2q),& j&=J_*,& j'&=J'(q_*),\\
 \delta_*&=\tfrac12\ln(j/(2\pi))+\ln Z_*-\ln x_*,&
 \mu(t)&=(t-\tfrac12\ln t+\delta_*)/j,& c&=j^2/j'.
 \end{aligned}
$$
Here $j,j',c$ are positive. With $C_*=G_*$, $K=jH_*$ set
$$
 \begin{aligned}
 Q&=-\nabla^2G_*,& g&=\nabla(JH)_*,& y^0&=Q^{-1}g,\\
 S&=Q_{qq}-Q_{qx}^2/Q_{xx},&
 B&=j^2 W_*-K\delta_*+\tfrac12 g^\top y^0,\\
 D&=\tfrac12 S c^2,& \eta&=-y^0_q/c,& \psi(t)&=\mu(t)+\eta .
 \end{aligned} \tag{2}
$$
The subscripts $q,x$ on vectors indicate components. Positive definiteness gives $S,D>0$.

**Theorem.** As $t\to\infty$ through real values,
$$
 \begin{aligned}
 \mathcal R(t)
 &=t^2\left(\frac{\beta M}{p}-C_*-\frac Kt\right)
     -\frac K2\ln t\\
 &=B-D\,\operatorname{dist}(\psi(t),\mathbb Z)^2
      +O\left(\frac{(\ln t)^2}{t}\right).
 \end{aligned} \tag{3}
$$
All subsequential limits form $[B-D/4,B]$. For every sufficiently large integer $m$ there is exactly one switch in this asymptotic range at which $m$ and $m+1$ are both global maximizing cutoffs. Its time $t_m$ satisfies
$$
 \psi(t_m)=m+\tfrac12+O((\ln t_m)^2/t_m).
$$
Between $t_{m-1}$ and $t_m$ only $m$ maximizes. Each winning cutoff gives exactly one optimizing pair $(\lambda,\theta)$, so there are precisely two pairs at a switch. These statements concern the continuous outer variable $t$, after taking the critical limit at each fixed $T$.

## Reduction of all optimizers to breakpoints

The phase lemma of *Large Pool* gives a maximizing breakpoint. We also exclude any other positive-gap maximizer. On an open unrestricted interval $U$ is affine and $P_T$ is concave, so an interior maximum would force the gap to be constant throughout the interval. At an interior point with positive gap we have $P_T<U\le s$, so group zero alone cannot absorb the budget. Write $c_i(s)=\pi_i(1-e^{-Ts/2^i})$. With pooled cutoff $a\ge1$ at that point, the function
$$
 s\,2^{-a}+\sum_{i<a}(1-2^{i-a})c_i(s)
$$
is an upper bound for $P_T$ everywhere, with equality there. For a full pooled list take instead $\sum_{i\ge0}c_i(s)$. These bounds follow by pricing the budget at $2^{-a}$ or zero. Both are strictly concave by the group-zero term. A strictly concave upper bound cannot touch an affine function at an interior point of an interval on which it dominates it, by the strict chord inequality. Beyond $s_\infty$ all pooled caps fit and their sum strictly increases. This proves the reduction.

By (6) of *Maximizer*, all winners for large $t$ have finite $m$, positive mean,
$$
 b=m-\mu(t)=O(1),\qquad
 (q,x)=z_*+O(t^{-1}).
 \tag{4}
$$
In what follows bounds hold uniformly for $|b|\le R$ with any sufficiently large fixed $R$. Choose $R$ to include the range in (4) and $|\eta|+3$.

## Optimizing continuously for one integer

The feasibility identity $x=T\pi_m Z_m(q)$ takes the exact form
$$
 \ln x=t-mJ(q)-\tfrac12\ln(2\pi m)+\ln Z_m(q)-r_m,\qquad
 r_m=\ln(m!)-(m+\tfrac12)\ln m+m-\tfrac12\ln(2\pi).
 \tag{5}
$$
Here $r_m=O(m^{-1})$ by Stirling. On a small fixed closed interval about $x_*$ there is a unique solution $q=q_m(t,x)$ near $q_*$. Indeed at $q_*$ the difference of the right and left sides is bounded uniformly by substitution of $m=\mu+b$. On a small fixed neighborhood the right side decreases with derivative $-mJ'(q)+(\ln Z_m)'(q)$ of order $-t$ by Section 1. Thus a root exists within $O(1/t)$, and uniqueness there and smoothness follow. With $E=mJ'(q)-(\ln Z_m)'(q)$ we have
$$
 \partial_t q_m=1/E,\qquad
 \partial_x q_m=-1/(xE),\qquad
 \partial_{xx}q_m=O(1/t).
$$
The last estimate uses $\partial_q E=O(t)$. All derivatives in $t$ here and below hold the integer $m$ fixed.

Take the interval sufficiently small that the neighborhood lies in the sixth-group region. The objective $G_m(q_m(t,x),x)$ converges with two $x$ derivatives to $G(q_*,x)$. Its second derivative is bounded above by a negative constant, and the first derivative at $x_*$ is $O(1/t)$. Hence it has a unique interior maximum $x_m(t)=x_*+O(1/t)$ on the interval. This maximum varies smoothly in $t$ by the implicit function theorem. Denote the value by $V_m(t)$. These local maxima include every global contender by (4). We need no uniqueness assertion for distant, noncompetitive stationary points.

Write $y=(u,v)=t((q,x)-z_*)$ at this optimizer. Substituting $m=\mu+b$ into (5), using $\ln m=\ln(t/j)+O(\ln t/t)$, gives
$$
 0=-jb-(j'/j)u+O(\ln t/t),\qquad
 u=-cb+O(\ln t/t).
$$
By (1) and Taylor expansion,
$$
 t\,\nabla G_m(q,x)=-Qy+j\nabla H_*+O(\ln t/t).
 \tag{6}
$$
The $x$ stationarity equation is $(G_m)_x+(G_m)_q\partial_x q_m=0$. Since $g_x=jH_{x,*}$ it gives
$$
 v=(g_x-Q_{qx}u)/Q_{xx}+O(\ln t/t).
 \tag{7}
$$
These formulas describe the optimizing coordinates as a function of the cutoff. The actual mean and phase are recovered by $\lambda=m/(2q)$ and $\theta=\log_2(x2^m A/(Tp))$.

## The value and its slope

From the definition of $b$,
$$
 \frac1m=\frac jt+\frac{j(\tfrac12\ln t-\delta_*-jb)}{t^2}
          +O((\ln t)^2/t^3).
$$
Using (1), stationarity of $G$ at $z_*$ and $-j^2 H_* b=j'H_*u+O(\ln t/t)$ gives
$$
 \begin{aligned}
 R_m(t)&=t^2(V_m(t)-C_*-K/t)-\tfrac K2\ln t\\
 &=j^2W_*-K\delta_*+g^\top y-\tfrac12 y^\top Qy
       +O((\ln t)^2/t)\\
 &= B-D(m-\psi(t))^2+O((\ln t)^2/t).
 \end{aligned} \tag{8}
$$
For the last step, the quadratic loses $S(u-y^0_q)^2/2$ after optimizing its second coordinate. Equation (7) gives that optimal coordinate to within $O(\ln t/t)$. Since the nearest integer to $\psi$ is admissible in our bounded range, maximizing (8) proves (3) uniformly, including at half-integers.

We do not differentiate the value error in (8). By stationarity in $x$, the exact derivative is $V_m'=(G_m)_q/E$. At the optimizer, $t/E=j/j'+O(\ln t/t)$. Thus (6) and (7) give
$$
 \begin{aligned}
 t^2 V_m'
 &=\frac{j}{j'}\left[-S(u-y^0_q)-j'H_*\right]+O(\ln t/t)\\
 &=-K+\frac{2D}{j}(m-\psi(t))+O(\ln t/t).
 \end{aligned} \tag{9}
$$
The term $-j'H_*$ appears because the finite objective at fixed $m$ has correction gradient $j\nabla H_*$ in (6), whereas $g=\nabla(JH)_*$ in (8).

## Ties and limits

The phase $\psi$ increases continuously to infinity for $t>1$. In $|\psi-(m+1/2)|\le1/4$ only $m$ and $m+1$ can win for large $t$, by a fixed gap in the squared distances in (8). At the left endpoint the smaller index wins strictly, at the right endpoint the larger. Throughout this interval
$$
 t^2(V_{m+1}'-V_m')=2D/j+O(\ln t/t)>0
$$
by (9). Thus there is exactly one tie, the crossing is transverse, and (8) gives its claimed location. Outside these intervals a unique nearest integer wins by the same fixed separation. This proves the switch assertion and rules out skipped indices in the asymptotic range. Consecutive switch times have spacing tending to $j$.

On any subsequence with a limiting phase modulo one, the limiting residual is given by (3) at that phase. Every phase occurs at arbitrarily large real $t$, proving the stated cluster interval. Away from a limiting half-integer the signed displacement $m-\psi$ is the nearest integer minus the phase, interpreted modulo one in $(-1/2,1/2)$. At a limiting half-integer the two possible limits are $-1/2$ and $1/2$. Each occurs at the exact ties and can also be approached from the respective side. For phases within the error in (8) of a half-integer the actual switch time decides the sign. Substitution in (6)–(7), with $u=-c(m-\psi+\eta)+o(1)$, gives all corresponding rescaled coordinate limits. $\square$

## Excluding earlier switches for large indices

For clarity, an index counts only when its group has positive mass. At $\lambda=0$ there is just one distinct positive breakpoint, labeled zero. With this convention no arbitrarily large index can also win at bounded $T$.

For $0<T\le1$ the bound of *Attainable* is attained at $\lambda=0$ and $s=1$. In its Jensen argument the random variable has mean at most $r=p/A$. For $T<1$, the concave majorant is strictly concave near $r>\beta$ with a supporting tangent there meeting it only at $r$. Equality forces the variable to be constant $r$. At $T=1$ equality with the linear majorant of the original function requires support on $\{0,r\}$ and mean $r$, with the same conclusion. Thus the unrestricted value uses the entire unit of normalized Poisson mass at a single group, forcing $\lambda=0$.

Fix $1\le T\le T_0<\infty$. The maximizing means stay bounded uniformly. Indeed the normalized gap $U-P_T$ is at least $e^{-T_0}$ at its maximum, and for any unrestricted maximizing allocation $(z_i)$ it is at most $\sum_i z_i e^{-Ts/2^i}$. The part with $s/2^i<\epsilon$ is at most $\epsilon$ by the budget $\sum_i2^iz_i\le s$. The part with $s/2^i>L$ is at most $e^{-L}$. In between, a bounded number of indices each contribute at most the largest Poisson mass, which tends to zero as $\lambda\to\infty$.

With $\lambda$ bounded, $s_{m-1}\to e^\lambda$ uniformly by the Poisson series. Throughout $[s_{m-1},e^\lambda]$ all pooled caps fit for large $m$, since even the missing group-zero budget $\pi_0 e^{-Ts}$ has a uniform positive lower bound. Hence the pooled value increases at least at the rate $T\pi_0 e^{-Ts}$, whereas unrestricted slopes are at most $2^{-m}$. No distinct breakpoint $s_m$ for such $m$ can maximize there. This rules out additional switches at bounded multipliers.

# Constants and verification

The directed interval calculation gives
$$
 \begin{aligned}
 0.004927961417206026&< B <0.004927961417206027,\\
 0.00000006853599317649&< D <0.00000006853599317650,\\
 -157.756247003084&<\eta<-157.756247003083 .
 \end{aligned}
$$
The shift is given without reducing modulo one, since assigning the correct index requires the full shift.

For the calculation use the coordinate box of *Maximizer*, Theorem (3), and its integer interval operations, exponential bounds and derivatives. For the normalizing series $Z=1/(1-q)$ we use
$$
 Z^{[1]}=-q^2Z^3,\qquad Z^{[2]}=2q^3Z^4+3q^4Z^5.
$$
These follow by summing the factorial powers since $b(i)=2\binom i3+3\binom i4$ for $i\ge0$. In the numerator include indices $-5$ through nine. The additional factors $a(i),b(i)$ and the first derivative in $q$ cost at most a polynomial in $i$. More explicitly each omitted term in $N^{[1]},N^{[2]}$ and the first derivatives of $N^{[1]}$ is bounded for $i\ge10$ by $4(i+1)^6 2^{3i}2^{-0.30\cdot2^i}$ from the exponential factors in *Maximizer*. The sum is below $10^{-45}$. Use the quotient rule in (1) for the derivatives of $H$.

The checker uses Machin's identity $\pi=16\arctan(1/5)-4\arctan(1/239)$ with alternating bounds through 40 and 41 terms. Scale logarithm arguments by powers of two and sum $2\sum_{k=0}^{49}z^{2k+1}/(2k+1)$ with $z=(v-1)/(v+1)$ for $\ln v$. At $|z|<0.34$ the absolute remainder is below $2(0.34)^{101}/(101(1-0.34^2))<10^{-44}$. The series comparisons and constants use exact rational inputs and integer interval bounds.

Run with Python 3.10 or newer and assertions enabled in the directory containing the preceding checkers.

    python3 verify_switches.py | diff - switches-checks.txt

The last three lines are separate 66-digit numerical comparisons. They test neighboring cutoffs $m,m+1$ at $m=10^7,10^{10},10^{13}$ and phases $m+1/4,m+1/2,m+3/4$. They solve (5) using Stirling through $-1/(360m^3)$ and optimize the second coordinate by iterating the stationarity equation with a fixed curvature estimate. They retain 301 normalization weights and numerator terms through index nine. They compare both values with (8) and the slope differences with (9). The checks require the predicted strict order at the quarter phases. No exact tie is presumed at the nominal half phase.

# Scope

These switches refer to the worst critical profile on adjustable towers. For each fixed real $T$ take the critical limit first, with pool size divided by $\sqrt k$ tending to $\beta=Tp/A$, and with standardized offset tending to $w_0$. The formulas do not assert a uniform limit for multipliers varying with the field degree. The continuous choice of $\lambda$ in (5) uses the adjustable construction of *Attainable*. The original recursion restricts positive limiting means to a geometric progression.

For either fixed trace class take $k\sim n/a$, $a\to\infty$, $a\le\lfloor n^{0.03}\rfloor$ and target label parameter $d=0$. The scaled distance gap of *Critical* converges in mean absolute error to the prescribed profile for typical independent selected tuples. Each sibling extends the preceding space, contains the common seed and preserves the prescribed unrestricted solution orbit. At least $2^{n^2/4-O(n^{1.96})}$ accepted choices remain, with a fraction tending to one of ordered tuples distinct and satisfying the profile to vanishing scaled error. Any sibling may be the next parent. Arbitrary exceptional tuples need not follow this analysis.

The degree dichotomy of *Conditioned* holds for every sibling. For arbitrary offsets and nonzero coefficients $b_*,c'$ intersect the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty set gives the unit through degree $2(a+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on the compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Sampling uses the fixed curve and zero offsets.

The proof gives no explicit first index for the eventual switch law. It depends on the earlier mathematical arguments. Independent review is pending.
