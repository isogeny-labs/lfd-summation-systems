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

# A second moment without a logarithm

Here and below constants are uniform in the prescribed deterministic translations, including translations depending on $N$.

**Lemma.** Suppose $I$ is a real interval of length comparable to $\Lambda\epsilon$, and $Y$ is twice continuously differentiable there with
$$
 0<c_1/\Lambda\le Y''\le c_2/\Lambda .
$$
Take $A/\Lambda\le\epsilon\le\epsilon_0$ with $A$ sufficiently large and $\epsilon_0$ sufficiently small. Fix $a>0$, set $r=a\epsilon<1/2$ and put
$$
 W_r(x)=(1-\|x\|/r)_+ .
$$
There exists a subinterval $I'$ containing $M\asymp\Lambda\epsilon$ successive integers, independent of $\xi$, for which
$$
 Z(\xi)=\sum_{k\in I'\cap\mathbb Z}W_r(Y(k)+\xi),\qquad
 \mathbb E Z=Mr,\qquad \operatorname{Var} Z\ll M\epsilon. \tag{2}
$$
The constants may depend on $a,c_1,c_2$ and the length comparison constants for $I$.

**Proof.** Write $J=Y'(I)$. Its length is comparable to $\epsilon$, say $l\epsilon\le |J|\le L\epsilon$. Enlarge $J$ by $\epsilon$ on each side to $J^+$. Put $Q_0=\delta/\sqrt\epsilon$ with $\delta>0$ small enough that $\delta^{-2}>L+2$. There is at most one reduced rational in $J^+$ with denominator below $Q_0$, since distinct ones have separation greater than $1/Q_0^2$. Of the first and last quarters of $J$ take one farther from that rational, or either one if absent. The resulting interval $J'$ has distance at least $l\epsilon/4$ from any such rational. Take $I'$ to be its inverse image under $Y'$. The curvature bounds give $|I'|\asymp\Lambda\epsilon$, so increasing $A$ ensures the required comparison for $M$.

Write $e(x)=\exp(2\pi\mathrm i x)$ and $S_h=\sum_{k\in I'\cap\mathbb Z}e(hY(k))$. The Fourier coefficients of the tent are $r$ at zero and
$r(\sin(\pi hr)/(\pi hr))^2$ for $h\ne0$, by convolution of two intervals of length $r$ centered at zero and division by $r$. Thus Parseval gives the asserted mean and
$$
 \operatorname{Var} Z
 \ll\epsilon^2\sum_{h\ge1}(1+h\epsilon)^{-4}|S_h|^2 . \tag{3}
$$
The second derivative estimate proved in *Shrinking lower tail* gives
$$
 |S_h|^2\ll M^2 h/\Lambda+\Lambda/h. \tag{4}
$$
Its proof applies whenever $h/\Lambda$ is sufficiently small, and beyond that range the first term dominates the trivial bound up to a fixed factor. Summing the first term of (4) throughout (3) costs $O(M^2/\Lambda)=O(M\epsilon)$. For $h>1/\epsilon$ the second term costs $O(\Lambda\epsilon^2)$ since the weight decays as $(h\epsilon)^{-4}$.

For $1\le h\le1/\epsilon$, say that $h$ is close if some $p/h$, $p\in\mathbb Z$, has distance at most $\eta\epsilon$ from $J'$, with $\eta=\min(1/4,l/8)$. For all other $h$, the monotone derivative $hY'$ stays in one integer gap at distance at least $\eta h\epsilon$ from both ends. The first derivative estimate gives
$$
 |S_h|\ll\min(M,1/(h\epsilon)).
$$
Indeed the successive increments stay in the same gap and are monotone. Summation by parts with the reciprocal of the exponential increment minus one, as in *Shrinking lower tail*, bounds the sum by a constant times the reciprocal distance. These frequencies cost at most
$$
 C\sum_{h\ge1}\min\{(M\epsilon)^2,h^{-2}\}\ll M\epsilon, \tag{5}
$$
by comparison with the integral on $[0,\infty)$. Keeping the trivial bound here is important when $M\epsilon$ is small.

For close $h$ the reduced fraction has denominator $q\ge Q_0$ by construction. We claim
$$
 \sum_{\substack{h\le1/\epsilon\\ h\ {\rm close}}}\frac1h\ll1. \tag{6}
$$
In a dyadic range $Q\le q<2Q$ with $Q=2^jQ_0$, $j\ge0$, the reduced fractions in $J^+$ are separated by at least $1/(4Q^2)$. There are $O(1+\epsilon Q^2)=O(\epsilon Q^2)$ of them since $\epsilon Q^2\ge\delta^2$. For each fraction the sum over all multiples of its denominator up to $1/\epsilon$ is bounded by $(1+\ln(1/(\epsilon Q)))/Q$ with weight $1/h$. The total over that range is
$$
 O\left(\epsilon Q(1+\ln(1/(\epsilon Q)))\right).
$$
Summing for $Q\le1/\epsilon$ proves (6), since the terms counted backwards from the last range are $O((1+j)2^{-j})$ at distance $j$ from the end. The contribution of $\Lambda/h$ for close frequencies is now $O(\Lambda\epsilon^2)$. This proves (2). $\square$

The interval choice removes the one possible rational that could contribute an uncontrolled sum over multiples of a small denominator. It uses the actual derivative range for this block, with no arithmetic hypothesis on its limiting slope.
