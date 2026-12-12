# A determinant bound near a drifting line

The breakpoint test in *Generic law of the base-two switches* involves distances to integers of an almost affine sequence. A nonzero inverse-linear correction makes the following estimate possible even when the affine part is rational. Write $\|u\|$ for distance to the nearest integer.

**Lemma.** Suppose that a real sequence has the expansion
$$
 T_j=\lambda j+\mu+\frac{b}{j}+\frac{c}{j^2}+\frac{d}{j^3}+O(j^{-4}),
 \qquad b\ne0 .
 \tag{1}
$$
Let $K=\lceil(4|b|)^{1/3}\rceil$. For every sufficiently large $N$, at most $2K$ integers $j\in[N,2N]$ satisfy $\|T_j\|<j^{-4}$. In particular there are $O(\log N)$ such indices up to $N$. The onset and implied constant can depend on the sequence.

**Proof.** Let $F(x)=\lambda x+\mu+b/x+c/x^2+d/x^3$. For each qualifying $j$ choose its nearest integer $m_j$ to $T_j$, so $m_j=F(j)+O(N^{-4})$. On $[N,2N]$ the second derivative of $F$ has constant sign for large $N$ and
$$
 \frac{|b|}{16N^3}\le |F''(x)/2|\le \frac{2|b|}{N^3}.
$$
Suppose three qualifying integers $i<j<k$ lie in a subinterval of length $N/K$. Put $V=(j-i)(k-j)(k-i)$. Divide the determinant with rows $(1,h,m_h)$ for $h=i,j,k$ by $V$. The result is the second divided difference of the ordinates. Replacing $m_h$ by $F(h)$ changes it by $O(N^{-4})$ because each error is divided by a product of two nonzero integer differences. The new divided difference equals $F''(\xi)/2$ for some $\xi\in(i,k)$ by subtracting the quadratic interpolant and applying Rolle's theorem twice. Hence the original determinant is nonzero. But its absolute value is at most
$$
 (N/K)^3\big(2|b|N^{-3}+O(N^{-4})\big)\le 1/2+O(N^{-1})<1,
$$
contradicting integrality. Cover by $K$ equal subintervals and then sum over dyadic ranges. $\square$

Only a bound on the remainder in (1) at integer arguments was used. This will allow the number of retained terms at the center to change with $j$. The lemma bounds failures of a sufficient test, without asserting that the switch law fails at those indices.

# The center of the switching window

Fix a finite rectangle aspect $r\ge1$. Use the base-two scalar problem of *Switching of the maximizing phase in base two* with sides normalized to $1,r$. Put
$$
 \begin{aligned}
 f(x)&=x_+^{3/2}-(x-1)_+^{3/2}-(x-r)_+^{3/2}+(x-1-r)_+^{3/2},\\
 c_*&=1+r,\qquad m=\max f,\qquad Y=\ln(m/f(c_*)),\\
 Z_1&=\ln(m/f(1)),\qquad Z_2=\ln(m/f(r)).
 \end{aligned}
$$
All three logarithms are strictly positive. For the width $W_0(v)$ at level $m e^{-v}$ let $k(0)$ denote its leading square root coefficient at zero. Write
$$
 \ell_p=\frac{\ln 2}{3-2p},\qquad
 F_p(x)=\frac{W_0(px)}{k(0)\sqrt p},\qquad F_0(x)=\sqrt{x_+}.
$$
By *Maximum width over all phases*, for small $p>0$ the global maximizing spacing is $\ell_p$. Every maximizing offset $y$ is interior to a fixed short closed interval $I\subset(0,\ell_0)$ about the unique limiting optimum $y_2$. There the only active branch and the phase are
$$
 \begin{aligned}
 S_p(y)&=\sum_{n\ge0}e^{-n\ell_p}F_p(y+n\ell_p),
 &G_p(s)&=F_p^{-1}(e^{-8\ell_p}s),\\
 B_p(y)&=G_p(S_p(y))+8\ell_p-y,
 &t(y)&=(B_p(y)+y)/\ell_p\bmod 1 .
 \end{aligned}
$$
In particular $\kappa=-B_0''(y_2)>0$. An exponent is exceptional if two or more distinct phases maximize.

Use the windows $J_j=\{p:z_j(p)=Y/p-j\ell_p\in I\}$ for small positive $p$. Truncate the sum at $n=\lfloor\theta j\rfloor$ with fixed sufficiently small $\theta>0$, marking the resulting objective and maximizing offset on $I$ by $\widehat B_{p,j}$ and $\widehat y_j(p)$. By *Switching*, Section 4, for large $j$ the unique center $\widehat p_j$ in $J_j$ satisfies
$$
 z_j(\widehat p_j)=\widehat y_j(\widehat p_j),\qquad
 \widehat p_j\sim Y/(j\ell_0).
$$
Define $\widehat q_j(p)=\widehat y_j(p)/\ell_p$ and $q_0=y_2/\ell_0$.

## Uniform expansion of the stationary point

For a constant $C>Y/\ell_0$ and $\theta$ sufficiently small, uniformly for $0\le p\le C/j$ we have
$$
 \widehat q_j(p)=q_0+q_1p+q_2p^2+q_3p^3+
 O_r(p^4+e^{-\eta j}),\qquad q_1<0,
 \tag{2}
$$
for some $\eta>0$. We fix $I,C,\theta$ for each rectangle. No uniformity at unbounded aspect is needed.

To prove the expansion let
$$
 L_j(p,q)=\partial_y\widehat B_{p,j}(y)\big|_{y=\ell_p q}.
$$
By *Minimum width over all phases*, (6), on the retained arguments
$$
 F_p(x)=\sqrt{x}\,V(px),\qquad V(0)=1,\quad V'(0)=c_{\rm pk}<-1/4 .
$$
The function $V$ is analytic near zero by inversion in the signed square root of the logarithmic deficit at the nondegenerate peak. Take $\theta$ small enough that all retained deficits, bounded by $(C/j)(\max I+\lfloor\theta j\rfloor\ell_{C/j})$, lie in a compact subinterval of this analytic range for large $j$. The same holds on a slightly enlarged $I$. The arguments $x=y+n\ell_p$ stay bounded away from zero. Each summand and its derivatives through order five in $y,p$ are bounded by a polynomial in $n$ times $e^{-n\ell_0}$, by the product and chain rules. Analytic inversion defining $G_p$ has bounded derivatives through this order on the compact positive input range, since the limiting inverse arguments are positive and the derivative of $\sqrt x$ there does not vanish.

Consequently all mixed derivatives of $L_j$ through order four are uniformly bounded near $q_0$. At $p=0$ these derivatives converge uniformly there to limiting functions with error $O_r(e^{-\eta j})$, by the geometric tails of the differentiated sums. These limits are obtained by summing each Taylor coefficient separately. We require no high derivatives of the untruncated objective for positive $p$. Shrinking $I$ if necessary, strict negative limiting curvature and opposite endpoint slope signs persist on $I$ by the same bounds and $p=O(1/j)$. Thus $\widehat q_j$ exists on this entire parameter range, stays near $q_0$, and $L_{j,q}$ at the root is bounded above by a negative constant. Implicit differentiation four times gives uniformly bounded derivatives through order four. At zero the roots approach $q_0$ exponentially by the mean value theorem. Their first three derivatives also have exponentially small errors from their limits, since implicit differentiation uses only the indicated partial derivatives and divides by $L_{j,q}$. Taylor's formula gives (2) apart from the sign.

## The first correction cannot vanish

To evaluate the limiting $p$ derivative of $L_j$ at $(0,q_0)$, separate the change in spacing from the change in $F_p$. At $p=0$ and variable spacing $\ell$ the slope at $y=\ell q$ is
$$
 2e^{-16\ell}U U_q-1,\qquad
 U=\sum_{n\ge0} e^{-n\ell}\sqrt{n+q}.
$$
At fixed $q>0$ both $U$ and $U_q$ are positive and strictly decreasing with strictly negative $\ell$ derivatives. Thus the spacing contribution is negative since $\ell'_0=2\ell_0/3>0$.

For fixed $\ell=\ell_0$, put $x_n=y+n\ell_0$ and
$$
 S=\sum_{n\ge0}e^{-n\ell_0}\sqrt{x_n},\qquad
 P=\sum_{n\ge0}e^{-n\ell_0}x_n^{3/2},\qquad
 X=e^{-16\ell_0}S^2,\qquad Q=2X(P/S-X).
$$
By the first-order inversion in *Maximum width*, the coefficient of $p$ at fixed spacing in the branch value is $c_{\rm pk}Q$. Indeed the coefficient in the input sum is $c_{\rm pk}P$ and in $F_p(X)$ at fixed $X$ it is $c_{\rm pk}X^{3/2}$. Solving the inverse equation to first order gives the stated formula. At $y_2$ stationarity gives $X_y=1$, so $S_y/S=1/(2X)$. Since $P_y=3S/2$,
$$
 Q_y=P/S-X>0.
$$
For strict positivity use weights $e^{-n\ell_0}\sqrt{x_n}/S$. The weighted arithmetic mean of the distinct $x_n$ is $P/S$ and the weighted harmonic mean is $S/(2S_y)=X$. Hence the fixed-spacing contribution $c_{\rm pk}Q_y$ is also strictly negative. Both computations are valid for the limiting coefficients of the truncated slopes by the preceding geometric estimates. Since the limiting $q$ derivative of $L_j$ is $-\ell_0\kappa$, implicit differentiation gives
$$
 q_1=\frac{\ell'_0\,\partial_\ell(2e^{-16\ell}U U_q)|_{(\ell_0,q_0)}
                 +c_{\rm pk}(P/S-X)|_{y_2}}{\ell_0\kappa}<0 .
 \tag{3}
$$

## Expansion in inverse powers of the index

Let $Q_*(p)=q_0+q_1p+q_2p^2+q_3p^3$. Define $P_*(u)$ near zero by
$$
 P_*(u)\ell_{P_*(u)}(1+uQ_*(P_*(u)))=Yu,\qquad P_*(0)=0.
$$
This is analytic by the implicit function theorem since the left side has derivative $\ell_0>0$ in the unknown at zero. We have $P_*'(0)=Y/\ell_0$. At $u=1/j$ the center equation is exactly the same with $\widehat q_j$ in place of $Q_*$. Substituting $\widehat p_j$ in the displayed equation therefore gives residual $O_r(j^{-6})$ by (2), since the error in the offset ratio is multiplied by $u\widehat p_j\ell_{\widehat p_j}$. The derivative in the unknown stays bounded away from zero between the two solutions. Thus $\widehat p_j=P_*(1/j)+O_r(j^{-6})$. Expanding the analytic composition $Q_*(P_*(u))$ now gives
$$
 \widehat q_j(\widehat p_j)
 =q_0+\frac{h_1}{j}+\frac{h_2}{j^2}+\frac{h_3}{j^3}+O_r(j^{-4}),
 \qquad h_1=q_1Y/\ell_0<0 .
 \tag{4}
$$
The constants $h_i$ are its Taylor coefficients. This argument never differentiates the integer cutoff as a function of $j$.
