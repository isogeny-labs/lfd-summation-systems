# Full-block error and stationary phases

Keep the original recursion and notation of *Quantitative outer-scale convergence*. Write $e(t)=\exp(2\pi\mathrm i t)$ and use $U$ with density $w_b(u)=1/(u\ln b)$ on $[1,b]$. For a level $i$ and nonzero integer $n$ put
$$
 A_{i,n}(u,z)=\int_0^1\mathbf1_{\{P_i(u,v)\le z\}}e(-nv)\,dv .
$$
On $z\in[L_b,C_*]$ this coefficient vanishes outside the narrow strip for its law in the preceding paper. Inside the strip it is continuous, since the equality set in the phase variable is finite, and it vanishes continuously at the strip edges by strict exclusion. The finite interval description there gives $|A_{i,n}|\ll |n|^{-1}$ uniformly.

For $i<j$ use the common closed strip interval in $[1,b]$ and write $h=(h_i,h_j)$ with $h_i=b^i\rho_i$. For $m=(m_1,m_2)$ with both entries nonzero let $H_m=m\cdot h$. The ratio $h_i'/h_j'$ is strictly monotone with derivative bounded away from zero by the determinant calculation of the preceding paper. Thus there is at most one $s$ in this interval with $H_m'(s)=0$. At such a point $|H_m''(s)|\gg\|m\|_\infty$ by the same determinant bound.

Define the signed error on the full block by
$$
 E_\Lambda(z)=\sqrt\Lambda\left[\Pr(F_b(\Lambda U)\le z)-\Pr(Y_b\le z)\right],
 \qquad \Lambda=\lambda_0 b^N .
$$
**Theorem.** For $b=2,4$ let $S_\Lambda$ be the sum in (1) below and $S_\Lambda^{\rm fin}$ the finite-interval version in (3). Extend both by zero off the closed support. Uniformly for all real $z$,
$$
 E_\Lambda(z)=S_\Lambda(z)+o(1)
 =S_\Lambda^{\rm fin}(z)+O\left(\Lambda^{-1/6}\log^2(2\Lambda)\right),
$$
where the two approximations are separate assertions. Both series are absolutely uniformly convergent. The finite-interval version gives an explicit power saving without a Diophantine condition on stationary points near the block edges.

## Cancellation of the logarithm

The two phase lifts of *Recursion* are
$$
 \phi_i=\Lambda h_i-\tfrac12(\ln\Lambda)h_i'+d_i,\qquad
 d_i=\frac{-\tfrac12\ln(2\pi b^i\rho_i)-\ln(1-\rho_i/2)}{\ln\rho_i}.
$$
Consequently $m\cdot\phi(s)=\Lambda H_m(s)+m\cdot d(s)$ **exactly** at the stationary point of the leading phase. There is no logarithmic drift in its value. This identity by itself does not control the shift of the stationary point of the full phase.

## The limiting series

For each such stationary point put $\chi(s)=1$ for $1<s<b$ and $\chi(s)=1/2$ at a block endpoint. Consider the sum over $i<j$ and all $m$ having a stationary point of
$$
 \chi(s)\frac{w_b(s) A_{i,m_1}(s,z) A_{j,m_2}(s,z)}
                  {\sqrt{|H_m''(s)|}}
 e\left(\Lambda H_m(s)+m\cdot d(s)+\tfrac18\operatorname{sgn}H_m''(s)\right).
 \tag{1}
$$
Artificial strip endpoints have zero amplitude. The sum is real by pairing $m$ with $-m$. It converges absolutely and uniformly in $z$ and $\Lambda$, even with arbitrary unit complex multipliers on the summands. Indeed at a stationary point the frequencies have comparable magnitudes by the positive upper and lower bounds for $h_i',h_j'$. For $\|m\|_\infty=k$ there are $O(k)$ terms each bounded by $O(k^{-5/2})$. Thus the tail past $K$ is $O(K^{-1/2})$.

Each law has a nonzero summand at an interior threshold. Use the primitive resonance and two intervals constructed near the minimizing scale in the lower bound of *Quantitative outer-scale convergence*. Both interval coefficients are nonzero by the nonintegrality of the products of their lengths with the corresponding frequencies. This observation does not preclude cancellation in the sum.

# Finite intervals in the quadratic coordinate

Let $[a,c]$ be the intersection of the two closed strips with the scale block for the pair under consideration. Omit intersections of zero length. The strips are those of *Quantitative outer-scale convergence* with $0.54290\le\rho/2\le0.58696$ for ratio two and $0.535\le\rho/2\le0.595$ for ratio four. Near any artificial strip edge the corresponding level is strictly below $L_b$ for every phase. Extend each interval slightly at both ends for the **phase functions only**, keeping the roots in $(1,2)$ and the derivative ratio strictly monotone with derivative bounded away from zero. Fix these extensions throughout.

Write $k=\|m\|_\infty$, $H=H_m$ and $g=H/k$. For each mode with a stationary point $s$ in the extended interval put $\epsilon=\operatorname{sgn}g''(s)$ and
$$
 y(u)=\operatorname{sgn}(u-s)\sqrt{2\epsilon(g(u)-g(s))}.
$$
Then $y$ is increasing, $y(s)=0$, $y'(s)=\sqrt{|g''(s)|}$ and
$$
 H(u)=H(s)+\tfrac12 k\epsilon y(u)^2. \tag{2}
$$
In fact $|g'(u)|\asymp |u-s|$ by factoring out a nonzero multiple of the difference of the velocity ratios at $u$ and $s$. The multiple is uniformly bounded above and away from zero by comparability of the frequencies. Thus the analytic factor under the square root after removing $(u-s)^2$ is uniformly positive with bounded derivatives, by Taylor's integral formula. It follows that $y'$ is bounded above and away from zero, and $y''$ is bounded, uniformly over these modes. For modes without such a stationary point $|g'|$ is bounded away from zero on $[a,c]$. Otherwise take a limit of normalized frequency vectors and points of $[a,c]$. The limiting zero is simple by the determinant bound, so a zero persists inside the extension, a contradiction.

Let $s_0=\max(a,\min(c,s))$ and define
$$
 \begin{aligned}
 {\cal F}_{m,\Lambda}&=\int_{\sqrt{\Lambda k}\,y(a)}^{\sqrt{\Lambda k}\,y(c)}
                      e(\epsilon t^2/2)\,dt,\\
 S_\Lambda^{\rm fin}(z)&=\sum_{i<j,m}
 \frac{w_b(s) A_{i,m_1}(s_0,z) A_{j,m_2}(s_0,z)}
      {\sqrt{|H_m''(s)|}}\,
 e\left(\Lambda H_m(s)+m\cdot d(s)\right){\cal F}_{m,\Lambda}.
 \end{aligned} \tag{3}
$$
Here the sum takes all modes with both entries nonzero and $s$ in the extended interval. The weight $1/(s\ln b)$ uses its smooth extension. The Fourier amplitudes are extended constantly from the nearest endpoint. The integral limits retain the actual scale block even if $s$ lies just outside it.

The Fresnel integrals are uniformly bounded by integration by parts outside $[-1,1]$. Hence the same absolute $O(K^{-1/2})$ tail as in (1) applies. For a fixed mode with $s$ strictly inside, the integral tends to $e(\epsilon/8)$ by the Gaussian Fresnel formula. At an endpoint it tends to half this number, and outside the original interval it tends to zero. A strip edge gives zero amplitude even for an exact endpoint. Taking a finite truncation and then using the uniform tails proves
$$
 \|S_\Lambda^{\rm fin}-S_\Lambda\|_\infty=o(1).
$$
This argument assigns no uniform speed to replacing the finite Fresnel factors by their limits.
