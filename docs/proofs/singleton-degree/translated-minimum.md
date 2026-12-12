# One phase translation and the two active ties

Use *Shrinking lower tail* with $b=2,4$, $\Lambda=\lambda_0 b^N$ on the prescribed progression, and active levels $i=8,5$ respectively and $j=i-1$. Let $\xi$ be uniform on $\mathbb R/\mathbb Z$, chosen once for all $N$. Give coordinate $j$ the additive shift $\xi$ and all other phase coordinates arbitrary deterministic constant shifts, allowed to depend on $N$. Write $\boldsymbol\xi_N$ for this vector. We study
$$
 G_N=\min_{1\le u\le b}P(u,\boldsymbol\phi(u)+\boldsymbol\xi_N)-L_b .
$$
This minimum is nonnegative because $L_b$ minimizes over all scale and phase choices. It exists by the continuous clipped model of *Distribution*. The probability below samples only $\xi$. There is no random sampling of $u$.

Use the moving minimizing phases $\psi_i,\psi_j$ and real lifts from *Shrinking lower tail*. Near the minimizing scale $u_b$ write
$$
 f=\phi_i-\psi_i+\xi_{N,i},\qquad g=\phi_j-\psi_j .
$$
Both derivatives are comparable to $\Lambda$ and positive on a fixed neighborhood. Put $u_k=f^{-1}(k)$ for integer crossings there, and write $\|x\|$ for distance to the nearest integer.

**Lemma.** For some constants $0<c<C$ and $\epsilon_0>0$, for $0<\epsilon\le\epsilon_0$ and all sufficiently large $\Lambda$,
$$
 \bigcup_{|u_k-u_b|\le c\epsilon}\{\xi:\|g(u_k)+\xi\|\le c\epsilon\}
 \ \subseteq\ \{G_N\le\epsilon\}
 \ \subseteq\
 \bigcup_{|u_k-u_b|\le C\epsilon}\{\xi:\|g(u_k)+\xi\|\le C\epsilon\}.
$$
In particular
$$
 \Pr(G_N\le\epsilon)\ll\Lambda\epsilon^2+\epsilon. \tag{1}
$$

**Proof.** At a minimizing scale with $G_N\le\epsilon$, the two transverse level minima and the opposite nonzero slopes at the unique phase ties give
$$
 |u-u_b|+\|f(u)\|+\|g(u)+\xi\|\ll\epsilon
$$
by the phase-model localization in *Shrinking lower tail*. That argument uses only the local linear bounds and compactness here, so it holds down to arbitrary positive $\epsilon$. Choose the nearest integer $k$ to $f(u)$. Since $u_b$ is interior and $f'\asymp\Lambda$, the crossing exists and $|u-u_k|\ll\epsilon/\Lambda$. The second phase changes by $O(\epsilon)$ on the way to the crossing. This gives the right inclusion.

For the left one, the first phase at $u_k$ is exactly at its tie. All other levels except $j$ are either this tied level or strictly below $L_b$ uniformly in their phases. Both active values differ from $L_b$ by $O(c\epsilon)$ by local Lipschitz continuity in scale and offset. Choose $c$ sufficiently small. Finally there are $O(1+\Lambda\epsilon)$ crossings in the larger interval and each arc has length $O(\epsilon)$, proving (1). $\square$

The smaller interval contains $\asymp\Lambda\epsilon$ crossings once $\Lambda\epsilon$ exceeds a sufficiently large constant. The remaining issue is the overlap of their arcs in the shift coordinate.
