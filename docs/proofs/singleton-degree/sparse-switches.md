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
