# A classical mean value estimate with degree dependence

Write $e(t)=\exp(2\pi\mathrm i t)$ and, for integers $k\ge2$, $X\ge1$, put
$$
 f(\alpha)=\sum_{x=1}^X e\left(\sum_{j=1}^k\alpha_j x^j\right),\qquad
 J_{s,k}(X)=\int_{[0,1]^k}|f(\alpha)|^{2s}\,d\alpha,\qquad
 K=k(k+1)/2.
$$
By orthogonality this counts ordered solutions of the first $k$ power sum identities between two lists of length $s$. We give a classical congruence argument so the degree dependence of the constants is visible.

**Lemma.** Let $t=\lceil k\ln(16K)\rceil$, $s=tk$. With an absolute constant $C$,
$$
 J_{s,k}(X)\le \exp(C k^3\ln(2k))\, X^{2s-K+1/16}. \tag{1}
$$

**Proof.** Suppress $k$ on the integral. For $0\le i\le t$ use the exponents $s_i=ik$, $D_i=K(1-1/k)^i$. We prove
$$
 J_{s_i}(X)\le C_i X^{2s_i-K+D_i},\qquad
 C_i=\exp(C_0 k^3\ln(2k)+C_1 i k^2)
$$
for absolute constants chosen sufficiently large. This holds at $i=0$. For $X\le (C_2 k^6)^k$ the trivial bound $J_{s_i}(X)\le X^{2s_i}$ suffices since $K\ln X=O(k^3\ln(2k))$. This cost is paid once in $C_i$.

Now suppose $X>(C_2 k^6)^k$ and pass from $s_i=S$ to $s_{i+1}=S+k$. Set $J=J_{S+k}(X)$. We first remove solutions with a repeated entry among the first $k$ variables on the left. Their number is at most
$$
 \binom{k}{2}X J_{S+k-1}(X)\le k^2 X J^{1-1/(S+k)}.
$$
For each equality the two factors become $f(2\alpha)$, bounded by $X$, and the last inequality is Hölder's. If this accounts for at least half of $J$, we have $J\le(2k^2 X)^{S+k}$. This suffices since $K-D_{i+1}\le(i+1)K/k\le S+k$ and $(S+k)\ln(2k^2)=O(k^2\ln^2(2k))$.

Otherwise choose $k^3$ primes in $[X^{1/k},2X^{1/k}]$, possible by the prime number theorem with $C_2$ sufficiently large and absolute. For any distinct $k$ entries the product of their pair differences is nonzero with absolute value at most $X^{k(k-1)/2}$. Thus at least one of the chosen primes separates all entries modulo that prime. For some $p$ at least $J/(2k^3)$ solutions have this property. Write $F_p$ for the part of $f^k$ restricted to ordered tuples of pairwise distinct residues modulo $p$. Orthogonality and Cauchy–Schwarz give
$$
 \frac{J}{4k^6}\le\int |F_p|^2|f|^{2S}.
$$
Indeed the restricted count is the inner product of $F_p f^S$ and $f^{S+k}$. Split $f$ into residue sums $f_\xi$ modulo $p$. For $S\ge1$, Hölder bounds the right side by $p^{2S-1}\sum_{\xi\bmod p}\int |F_p|^2|f_\xi|^{2S}$. For $S=0$ use the same expression with the zeroth powers equal to one.

In each integral the two restricted $k$-tuples $x,y$ satisfy
$$
 \sum_l(x_l-\xi)^j\equiv\sum_l(y_l-\xi)^j\pmod{p^j},
 \qquad 1\le j\le k .
$$
Indeed translating both lists by $-\xi$ preserves the full identities and the remaining variables become multiples of $p$. For each $x$ there are at most $k!\,p^{k(k-1)/2}$ possible $y$. To see this, lift the target moments independently to modulus $p^k$, with at most $\prod_j p^{k-j}$ choices. Modulo $p$ the moments determine the multiset by Newton identities since $p>k$. For each ordering the Jacobian of the moments is invertible modulo $p$ by the Vandermonde determinant and distinctness. Lifting one digit at a time solves an invertible linear system at each step. Each residue modulo $p^k$ occurs at most once in the original interval since $p^k\ge X$.

For fixed $x,y$ the remaining variables, after translation and division by $p$, lie in a common interval of at most $\lceil X/p\rceil$ consecutive integers. The prescribed differences of power sums have at most $J_S(\lceil X/p\rceil)$ solutions by orthogonality and the triangle inequality, also after translating this shorter interval. Combining gives
$$
 J\le4k^6 k!\,X^k p^{2S+k(k-1)/2} J_S(\lceil X/p\rceil).
$$
The exponent $2S-K+D_i$ is nonnegative and $O(k^2\ln(2k))$, so replacing $\lceil X/p\rceil$ by $X/p$ in its power costs at most $\exp(O(1))$ by the large-$X$ assumption. The remaining power of $p$ is $k^2-D_i$, bounded using $p\le2X^{1/k}$. The resulting exponent of $X$ is
$$
 k+2S-K+D_i+(k^2-D_i)/k=2(S+k)-K+D_{i+1}.
$$
The extra factor per step is at most $\exp(O(k^2))$ with absolute constants. This proves the induction, and $D_t\le K\exp(-t/k)\le1/16$ gives (1). $\square$
