# Full-block error and stationary phases

Keep the original recursion and notation of *Quantitative outer-scale convergence*. Write $e(t)=\exp(2\pi\mathrm i t)$ and use $U$ with density $w_b(u)=1/(u\ln b)$ on $[1,b]$. For a level $i$ and nonzero integer $n$ put
$$
 A_{i,n}(u,z)=\int_0^1\mathbf1_{\{P_i(u,v)\le z\}}e(-nv)\,dv .
$$
On $z\in[L_b,C_*]$ this coefficient vanishes outside the narrow strip for its law in the preceding paper. Inside the strip it is continuous, since the equality set in the phase variable is finite, and it vanishes continuously at the strip edges by strict exclusion. The finite interval description there gives $|A_{i,n}|\ll |n|^{-1}$ uniformly.

For $i<j$ use the common closed strip interval in $[1,b]$ and write $h=(h_i,h_j)$ with $h_i=b^i\rho_i$. For $m=(m_1,m_2)$ with both entries nonzero let $H_m=m\cdot h$. The ratio $h_i'/h_j'$ is strictly monotone with derivative bounded away from zero by the determinant calculation of the preceding paper. Thus there is at most one $s$ in this interval with $H_m'(s)=0$. At such a point $|H_m''(s)|\gg\|m\|_\infty$ by the same determinant bound.

## Cancellation of the logarithm

The two phase lifts of *Recursion* are
$$
 \phi_i=\Lambda h_i-\tfrac12(\ln\Lambda)h_i'+d_i,\qquad
 d_i=\frac{-\tfrac12\ln(2\pi b^i\rho_i)-\ln(1-\rho_i/2)}{\ln\rho_i}.
$$
Consequently $m\cdot\phi(s)=\Lambda H_m(s)+m\cdot d(s)$ **exactly** at the stationary point of the leading phase. There is no logarithmic drift in its value. This identity by itself does not control the shift of the stationary point of the full phase.

## A candidate series

For each such stationary point put $\chi(s)=1$ for $1<s<b$ and $\chi(s)=1/2$ at a block endpoint. Consider the sum over $i<j$ and all $m$ having a stationary point of
$$
 \chi(s)\frac{w_b(s) A_{i,m_1}(s,z) A_{j,m_2}(s,z)}
                  {\sqrt{|H_m''(s)|}}
 e\left(\Lambda H_m(s)+m\cdot d(s)+\tfrac18\operatorname{sgn}H_m''(s)\right).
 \tag{1}
$$
Artificial strip endpoints have zero amplitude. The sum is real by pairing $m$ with $-m$. It converges absolutely and uniformly in $z$ and $\Lambda$, even with arbitrary unit complex multipliers on the summands. Indeed at a stationary point the frequencies have comparable magnitudes by the positive upper and lower bounds for $h_i',h_j'$. For $\|m\|_\infty=k$ there are $O(k)$ terms each bounded by $O(k^{-5/2})$. Thus the tail past $K$ is $O(K^{-1/2})$.

Each law has a nonzero summand at an interior threshold. Use the primitive resonance and two intervals constructed near the minimizing scale in the lower bound of *Quantitative outer-scale convergence*. Both interval coefficients are nonzero by the nonintegrality of the products of their lengths with the corresponding frequencies. This observation does not preclude cancellation in the sum. Establishing the uniform asymptotic and controlling stationary points near the block edges require further estimates.
