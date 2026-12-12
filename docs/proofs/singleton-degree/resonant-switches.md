# A switch on a moving half-line

The determinant bound in *Sparse exclusions for every rectangle* leaves open the behavior of the maximizing phases at excluded indices. We investigate the effect of aligning an increasing breakpoint and the far breakpoint in different summands. First we solve the proposed limiting problem.

Let $A,\kappa,Y>0$, $0<Z<Y$, and put $d=Y-Z$, $X=A^2/\kappa^2$. Consider
$$
 \Psi_h(x)=\left(-\frac{A^2}{2\kappa}+\kappa Y h\right)x
              -\frac{\kappa}{2}x^2+A(x_+)^{3/2},
 \qquad x\ge d h .
 \tag{1}
$$

**Lemma.** At $h=0$ the only global maxima are $0$ and $X$. For all sufficiently small negative $h$ there is a unique maximum at $d h$. For all sufficiently small positive $h$ there is a unique maximum near $X$, converging to $X$ as $h\downarrow0$.

**Proof.** For $x\ge0$ the exact identity
$$
 \Psi_h(x)=-\frac{\kappa}{2}x(\sqrt x-\sqrt X)^2+\kappa Y h x
$$
proves the assertion at zero. For $h<0$ all nonnegative arguments give nonpositive values, while on $[d h,0]$ the derivative is bounded above by $-A^2/(2\kappa)+\kappa Z h<0$. Thus the left endpoint strictly wins. For $0<h<X/d$, the point $X$ is feasible and gives $\kappa Y h X$. Every feasible point below $X$ has strictly smaller value by the identity. On $[X,\infty)$ the curvature is at most $-\kappa/4$, and the derivative at $X$ is $\kappa Y h>0$. The unique maximizing point therefore lies between $X$ and $X+4Yh$. $\square$

The resulting separation in the scaled offset at the tie is $X$. The corresponding unconstrained model in *Generic law of the base-two switches* gives $27X/16$. A transfer to the scalar width problem must account for the origin of the half-line constraint and for the global maximizing offsets.

# Two limits for the phase diameter

Take the base-two scalar problem of *Sparse exclusions*. With rectangle sides $1,r$ define
$$
 \begin{aligned}
 f(x)&=x_+^{3/2}-(x-1)_+^{3/2}-(x-r)_+^{3/2}+(x-c)_+^{3/2},
       \qquad c=1+r,\\
 m&=\max f,\quad Y=\ln(m/f(c)),\quad Z=Z_2=\ln(m/f(r)),\quad Z_1=\ln m.
 \end{aligned}
$$
Work on $r>r_0$, where $r_0$ is the unique aspect with $f(c)=1$. Here $0<Z<Y<Z_1$ by *Sparse exclusions*, Section 3. Let $W_0(v)$ be the length at level $m e^{-v}$ and $k(0)$ its leading square root coefficient at zero. Put
$$
 \begin{aligned}
 \ell_p&=\ln(2)/(3-2p),\qquad F_p(u)=W_0(pu)/(k(0)\sqrt p),\qquad F_0(u)=\sqrt{u_+},\\
 S_p(y)&=\sum_{l\ge0}e^{-l\ell_p}F_p(y+l\ell_p),\qquad
 G_p(s)=F_p^{-1}(e^{-8\ell_p}s),\\
 B_p(y)&=G_p(S_p(y))+8\ell_p-y,\qquad t(y)=(B_p(y)+y)/\ell_p\bmod 1.
 \end{aligned}
$$
For small $p>0$ the global maximizing spacing is $\ell_p$. All maximizing offsets lie in the interior of a fixed short closed interval $I\subset(0,\ell_0)$ about the limiting optimum $y_2$. The objective there is $B_p$ and the phase is $t(y)$. Take $|I|<\ell_0/10$ and $B_0''<0$ throughout $I$. Use
$$
 \kappa=-B_0''(y_2),\qquad
 A=G_0'(S_0(y_2))\,\frac{e^{y_2} f(c)^{3/2}}{k(0)(-f'(c))^{5/2}},
 \qquad X=A^2/\kappa^2 .
$$
Write $\varepsilon_p=p e^{-Y/p}$, $z_j(p)=Y/p-j\ell_p$ and $J_j=\{p:z_j(p)\in I\}$ in the small exponent range. Let $\mathcal M(r,p)$ be the compact set of globally maximizing phases. Its diameter uses shortest circular distance. Call $p$ exceptional if this diameter is positive.

**Theorem.** There is a dense $G_\delta$ set $\mathcal R\subset(r_0,\infty)$ of Hausdorff dimension zero such that for each $r\in\mathcal R$ there are exceptional $p_j\in J_j$ along a subsequence $j\to\infty$ with
$$
 \mathcal D(r,p_j)=
 \frac{\ell_0\,\operatorname{diam}\mathcal M(r,p_j)}{X\varepsilon_{p_j}^2}
 \longrightarrow 1.
 \tag{2}
$$
At the same aspect, outside $O_r(\log N)$ indices up to $N$, the unique switch per sufficiently large index has exactly two maximizing phases with $\mathcal D\to27/16$. Thus there are uncountably many aspects exhibiting both limits. A pair of phases attaining the diameter realizes (2). We make no assertion of uniqueness or exact multiplicity on the subsequence in (2).

## Uniformity as the rectangle varies

All local arguments below use a compact interval of aspects inside $(r_0,\infty)$. We record why the reduction to $B_p$ and convergence of its first derivative are uniform there. The peak is analytic and nondegenerate, and the normalized expansion $F_p(u)=\sqrt u\,V(pu)$ has $V(0)=1$ and uniform analytic bounds near zero by the signed square root argument of *Generic law*, Section 5. On compact ranges of positive deficits the inverse slopes stay away from zero in the sense that $|f'|$ at each endpoint has a positive lower bound. First inverse derivatives are continuous even at breakpoints. For large deficits the bound $O(e^{2v})$ on the width and its first two derivatives from *Switching*, (5), is uniform. Indeed beyond $c$ the formula for $f$ is the integral of $(3/4)(x-u-v')^{-1/2}$ over $0\le u\le1$, $0\le v'\le r$, giving uniform power bounds also after differentiation at large $x$. Near zero $f(x)=x^{3/2}$.

Consequently the weighted tails in the sums and envelope of *Maximum width over all phases* tend uniformly to zero. More explicitly, below a small fixed deficit cutoff the square root formula bounds $F_p$ by $C\sqrt u$. Above it $p^{-1/2}\ll\sqrt u$ and $F_p(u)\ll\sqrt u\,e^{2pu}$. On interior offset intervals the corresponding first offset and spacing derivatives of the weighted terms are bounded by a polynomial in the index times a fixed geometric sequence, using the first inverse derivatives and the weight $e^{-l\ell}$. These estimates hold over the admissible spacing interval. The envelope crossing stays bounded by the strict limiting crossing and compactness, and a positive lower bound on the sum leaves only finitely many active indices as in *Maximum width*, Section 1. Uniform convergence and uniqueness of the limiting maximizing pair force all maximizing pairs into its neighborhood. The strict branch gap and negative spacing derivative there persist uniformly by these bounds and inversion on compact positive arguments. This gives the asserted reduction, $B_p\to B_0$ in $C^1(I)$ and joint continuity in the aspect and positive exponent. In particular all maximizing offsets converge uniformly to $y_2$.

# Tuning two mesh terms

In any nonempty open subinterval of $(r_0,\infty)$ choose an interior point $\rho$ with $R'(\rho)\ne0$ for $R=Z/Y$. This is possible by the nonconstant analyticity proved in *Generic law*, Section 5. Work in a small compact neighborhood of $\rho$ on which $|R'|$ is bounded below. For each large $j$ take $j-n$ the nearest integer to
$$
 (1-R(\rho))(j+y_2/\ell_0).
$$
Then $0<n<j$ with $n/j\to R(\rho)$. For each nearby $r$ solve
$$
 p\ell_p=(Y-Z)/(j-n).
 \tag{3}
$$
This gives a unique small positive $p=p(r)\asymp j^{-1}$ with $p'(r)=O(j^{-1})$. The two offsets coincide at
$$
 z=Z/p-n\ell_p=Y/p-j\ell_p
   =\ell_p\left(\frac{j-n}{1-R(r)}-j\right).
$$
At $\rho$ the distance of $z$ from $y_2$ is bounded by a fixed constant by rounding. On the compact neighborhood the derivative of $z$ has magnitude comparable to $j$ and fixed sign for large $j$, since the contribution from differentiating $\ell_p$ is $O(1)$. Thus within $O(j^{-1})$ of $\rho$ one can sweep a fixed closed subinterval of the interior of $I$ containing $y_2$ in its interior.

At the two ends of this sweep the continuous expression $B_p'(z)+A^2\varepsilon_p^2/(2\kappa)$ has opposite signs by uniform first derivative convergence. Choose a zero, denoting the aspect and exponent there by $r_j,p_*$. With $\epsilon=\varepsilon_{p_*}$ and all constants evaluated at $r_j$, we have
$$
 z_j(p_*)=Z/p_*-n\ell_{p_*}\to y_2,\qquad
 B_{p_*}'(z_j(p_*))=-\frac{A^2}{2\kappa}\epsilon^2 .
 \tag{4}
$$
The convergence follows from strict limiting curvature. We have tuned the slope at coincidence. Existence of a switch nearby still needs proof.

# The moving constraint

Keep $r_j$ fixed while varying the exponent by
$$
 p=p_*+h p_*^2\epsilon^2,\qquad |h|\le H,\qquad
 z=z_j(p),\quad w=y-z,\quad
 \delta=Z/p-n\ell_p-z .
$$
Here $H$ is fixed. Uniformly in this range,
$$
 \varepsilon_p/\epsilon\to1,\qquad
 z-z_j(p_*)=(-Y h+o(1))\epsilon^2,\qquad
 \delta=((Y-Z)h+o(1))\epsilon^2.
 \tag{5}
$$
Indeed the spacing contribution to either displacement is $O(jp_*^2\epsilon^2)$ and the reciprocal is expanded at $p_*$. In this section constants may vary continuously with $r_j\to\rho$. In limit formulas we use their values at $\rho$.

## Removing three fractional terms

Choose $k$ so that $\delta_1=Z_1/p-k\ell_p-z$ is nearest zero at $p_*$, keeping this integer fixed throughout the window. It differs from $j,n$ since $Z_1>Y>Z$ with fixed positive margins. We have $k=O(j)$ and $\delta_1(p)-\delta_1(p_*)=O(\epsilon^2)$. For $|w|\le a$ with fixed sufficiently small $a>0$ the three designated terms are the only possible contacts. In fact for each level all other deficits have distance $\gg p$ from that level, by the spacing and the nearest-integer choice. Take $a$ small enough that $z+w$ is interior to $I$ for large $j$.

Continue the decreasing inverse at $c$ in term $j$ from below its logarithmic breakpoint by deleting $(x-c)_+^{3/2}$ locally. Continue the increasing inverse at $r_j$ in term $n$ and at $1$ in term $k$ from above the respective logarithmic breakpoints by deleting the corresponding negative fractional powers locally. Write $S^0$ for the modified sum evaluated at $z+w$. The exact sum has the form
$$
 S_p(z+w)=S^0+E_1+E_c-E_2 ,
 \tag{6}
$$
where
$$
 \begin{aligned}
 E_c&=P_j(w_+)^{3/2}L_c(\sqrt{p w_+}),\\
 E_2&=P_n((\delta-w)_+)^{3/2} L_2(\sqrt{p(\delta-w)_+}),\\
 E_1&=-P_k((\delta_1-w)_+)^{3/2} L_1(\sqrt{p(\delta_1-w)_+}),\\
 P_l&=p e^{-l\ell_p}/k(0).
 \end{aligned}
$$
For the endpoint $b=c,r_j,1$ respectively, the analytic factor starts at $f(b)^{3/2}/|f'(b)|^{5/2}>0$. These expansions follow as in *Coincident breakpoints*, Section 3. In detail, write the endpoint as $b+v u$ where $v$ is the positive magnitude of the log displacement on the side where the deleted term is active. Divide the level equation minus $f(b)$ by $v$. The initial solution is $u=f(b)/|f'(b)|$. The coefficient of $\sqrt v$ in the solution is $u(0)^{3/2}/|f'(b)|$ by implicit differentiation. The continued solution lacks this term. The true endpoints increase relative to the continuations, and the width subtracts the increasing endpoint. This gives all signs in (6) and uniform analytic bounds in the square root by compactness.

The three positive prefactors have very different sizes. Since $p e^{-l\ell_p}=p e^{-V/p} e^{V/p-l\ell_p}$ at the associated level $V$, (5) and bounded offsets give
$$
 P_j/\epsilon\to e^{y_2}/k(0),\qquad
 P_n/\epsilon\to\infty,\qquad
 P_k/\epsilon\to0 .
 \tag{7}
$$
Each $P_l$ itself tends to zero exponentially in $j$.

## The slope and the weak term

Put
$$
 H^0(p,w)=G_p(S^0)+8\ell_p-z-w,\quad
 H^1(p,w)=G_p(S^0+E_1)+8\ell_p-z-w .
$$
On this box, in the original $y$ coordinate the regular sum has bounded first and second derivatives in $p,y$, with its pure offset derivatives through order two converging uniformly to those of $S_0(y)$. To see this, up to $\lfloor\theta j\rfloor$ take $\theta>0$ small enough to use the analytic peak formula. Its differentiated terms are bounded by polynomials in $l$ times $e^{-l\ell_0}$. Beyond the cutoff the deficits are bounded away from zero. The only second derivative singularities on compact deficit intervals have inverse square root growth since the endpoint slopes are nonzero. They have either been continued away or are at distance $\gg p$. At large deficits use the bound from Section 2. Thus after two derivatives the tail is bounded by a sum of polynomial factors in $j,l$ times $e^{-(1-2p)l\ell_p}$ and is exponentially small. Composition with $G_p$ is smooth with bounded derivatives on the required compact positive input range by the peak formula.

It follows that $H^0_{ww}=B_0''(z+w)+o(1)$ uniformly. At fixed moving offset $w=0$, the mixed derivative is
$$
 \partial_p H^0_w(p,0)=(-\kappa+o(1))(-Y/p^2-j\ell_p')+O(1)
                       =(\kappa Y+o(1))/p^2 .
 \tag{8}
$$
We cannot assume such a derivative bound across the weak breakpoint. Instead write $D=H^1-H^0$. Uniformly,
$$
 \begin{aligned}
 |D_w(p,w)-D_w(p,0)|&\ll P_k\sqrt{|w|},\\
 |D_w(p,0)-D_w(p_*,0)|&=o(\epsilon^2).
 \end{aligned}
 \tag{9}
$$
Indeed $D$ is $E_1$ times the integral of $G_p'$ along the input segment. The function $s\mapsto(s_+)^{3/2}L_1(\sqrt{p s_+})$ on bounded arguments has uniformly bounded first derivative with a uniform square root modulus of continuity. Both the function and its first derivative are Lipschitz in $\sqrt p$ there. This gives the first bound by the product rule and the uniform regular estimates. Between the two parameters at $w=0$, $S^0$ and $S^0_w$ change by $O(\epsilon^2)$ by (5) and the original-coordinate estimates. The relative change of $P_k$ is $O((1/p_*+k)|p-p_*|)=O(\epsilon^2)$, the change of $\sqrt p$ is $O(\epsilon^2)$, and that of $\delta_1$ is $O(\epsilon^2)$. Thus $E_1$ and its first offset derivative change by at most $O(P_k\epsilon)$, giving the second bound by (7).

At $(p_*,0)$ both $E_c,E_2$ and their first offset derivatives vanish. The slope in (4) therefore already includes the full weak contribution. Equations (8) and (9) give
$$
 H^1_w(p,0)=\epsilon^2\left(-A^2/(2\kappa)+\kappa Yh+o(1)\right).
 \tag{10}
$$
The subtraction of this linear part matters because $P_k=o(\epsilon)$ need not be $o(\epsilon^2)$.
