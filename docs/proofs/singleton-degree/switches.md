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
