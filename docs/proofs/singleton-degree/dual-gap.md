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
