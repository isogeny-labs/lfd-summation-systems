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
