We sample the magnification of one deterministically tuned function for a time chosen uniformly in a growing logarithmic interval. This time variable is local to the independent contact model. It is separate from the outer-scale sampling in the original recursion.

# From magnification time to the shift

Use the hypotheses and notation of *Endpoint profiles and the shift suspension*. In particular $w_j\in[128,M]$ for $j\ge1$, $M<\infty$, and $\bar w$ is any extension in $X=[128,M]^{\mathbb Z}$. Put
$$
 W_n=\theta^n\bar w,\qquad S_n=\log(1/p_n),\qquad
 \ell_n=S_{n+1}-S_n,\qquad S_0=0 .
$$
Both $\ell_n$ and the continuous roof $\rho(W)$ lie between $a=15\log 2$ and $b=\log(3M^2)$. Let $\Psi(W,u)=D_u\Phi(W)$, using the entire alphabet. By the same derivative recovery proof, the suspension over $X$ embeds homeomorphically in $C^1_{\rm loc}([0,\infty))$. Denote its compact image by $Y$.

For $T>0$ and integers $N\ge1$ define probability measures
$$
 \lambda_T=\frac1T\int_0^T\delta_{H_{\exp(-s)}}\,ds,\qquad
 \nu_N=\frac1N\sum_{n=0}^{N-1}\delta_{W_n}.
$$
For any probability $\nu$ on $X$ define the measure $\mathcal L\nu$ on $Y$ by
$$
 (\mathcal L\nu)(f)=
 \frac{\int_X K_f(W)\,d\nu(W)}{\int_X\rho(W)\,d\nu(W)},
 \qquad K_f(W)=\int_0^{\rho(W)} f(\Psi(W,u))\,du . \tag{1}
$$
This samples $W$ with probability proportional to its roof length relative to $\nu$, then samples uniformly within that roof. For continuous $f$ on $Y$, $K_f$ is continuous by writing $u=z\rho(W)$ for $0\le z\le1$. The denominator is at least $a$, so the map is weakly continuous.

**Lemma.** Let $S_N\le T<S_{N+1}$. As $T\to\infty$, the difference $\lambda_T(f)-(\mathcal L\nu_N)(f)$ tends to zero for every bounded continuous test function on the ambient function space. Every cluster law of $\lambda_T$ is therefore $\mathcal L\nu$ for a cluster law $\nu$ of $\nu_N$, and every such law occurs.

**Proof.** The translated convergence theorem implies
$$
 \ell_n-\rho(W_n)\to0,\qquad
 \sup_{0\le u\le b}
 |f(D_uH_{p_n})-f(\Psi(W_n,u))|\to0.
$$
If either failed, take a subsequence of offending centers on which $W_n$ and any offending phases converge by compactness. The theorem gives $H_{p_n}\to\Phi(\lim W_n)$ and convergence of the lengths to the limiting roof. Joint continuity of dilation then contradicts the failure. This argument compares individual intervals at their own starting times and needs no bound on the accumulated discrepancy of the clocks.

Integrate the second estimate over the common part of the two intervals. Their unmatched part costs at most $\|f\|_\infty|\ell_n-\rho(W_n)|$. Since $H_{\exp(-S_n-u)}=D_u H_{p_n}$, averaging the errors gives
$$
 \frac1N\int_0^T f(H_{\exp(-s)})\,ds=\nu_N(K_f)+o(1),
 \qquad T/N=\nu_N(\rho)+o(1).
$$
The final incomplete interval costs at most $b\|f\|_\infty/N$ in the first estimate and $b/N$ in the second. Division proves the comparison. The probability measures on $X$ are weakly sequentially compact. Extracting along the associated indices $N$ proves one inclusion for cluster laws. Taking $T=S_N$ along any realizing subsequence proves the other. Each limiting base law is shift invariant by telescoping continuous test functions and supported on the bilateral limit set $\Omega$, since the distance of $W_n$ to $\Omega$ goes to zero in any compatible metric. $\square$
