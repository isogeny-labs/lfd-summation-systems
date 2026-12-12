# A necessary resonance for bounded gaps

Use *Finite lower edge* with $b=2,4$, $\Lambda_N=\lambda_0 b^N$ and $M_N=\min_{1\le u\le b}F_b(\Lambda_N u)$. For fixed $S>0$ call $N$ a hit if $\Lambda_N(M_N-L_b)\le S$. Choose one minimizing time at each hit. With $i=8,5$ respectively and $j=i-1$, denote the two smaller-anchor cutoff indices by $m_i,m_j$ and their offsets by
$$
 n_l(N)=m_l(N)-\Lambda_N b^l\rho_l,\qquad l=i,j .
$$
Here $I(\rho_l)=u_b b^{-l}$, $I(x)=1-x+x\ln x$ and $\rho_j>\rho_i>1$. Let $d_l=\ln\rho_l$, $p_l$ as in that paper, $p=p_i-p_j$ and $D(x)=d_ix_i-d_jx_j$. The localization lemma gives
$$
 |n(N)|=O_S(1),\qquad R_N=p+D(n(N))=O_S(1/\Lambda_N).
$$

**Transition lemma.** For every fixed integer $K\ge1$, all sufficiently late pairs of hits at indices $N,N+k$ with $1\le k\le K$ satisfy, with $h=b^k$,
$$
 v=n(N+k)-h n(N)\in\mathbb Z^2,\qquad
 D(v)=(h-1)p,\qquad R_{N+k}=h R_N.
 \tag{1}
$$
In particular $\Lambda_{N+k}R_{N+k}=h^2\Lambda_N R_N$.

**Proof.** In the difference defining $v$ the nonintegral parts cancel exactly since $\Lambda_{N+k}=h\Lambda_N$. Boundedness of both offsets and $h$ leaves a finite set of integer vectors. The quantity
$$
 D(v)-(h-1)p=R_{N+k}-hR_N
$$
belongs to a fixed finite set of real numbers and tends uniformly to zero as $N\to\infty$ through the indicated pairs. It therefore vanishes eventually, giving (1). This argument needs no effective separation estimate for the nonzero values. $\square$

Consequently if a fixed gap $k$ occurs infinitely often then
$(b^k-1)p\in d_i\mathbb Z+d_j\mathbb Z$. If $p\notin d_i\mathbb Q+d_j\mathbb Q$, all fixed thresholds have gaps tending to infinity between successive hits, whenever there are infinitely many. This last statement is conditional. In the case $d_i/d_j\notin\mathbb Q$ the map $D$ is injective on rational vectors. Hence for all recurring bounded gaps the normalized transitions $v/(h-1)$ must be the same rational vector, if they exist.

# Long stretches above any fixed threshold

**Theorem 1.** For either ratio and every admissible seed, each $S>0$ and each integer $K\ge1$ admit arbitrarily late runs of $K$ successive indices with no hits. In particular
$$
 \limsup_{N\to\infty}\Lambda_N(M_N-L_b)=+\infty.
$$
One may also choose runs with lengths and thresholds both tending to infinity.

**Proof.** Suppose all sufficiently late intervals of $K$ indices contain a hit. Then successive hits have gaps at most $K$. Relation (1) applies to the whole tail of this sequence. Write $r=\rho_i$, $s=\rho_j$. We have
$$
 I(s)=b I(r),\qquad
 0<b(r-1)-(s-1)=br\ln r-s\ln s . \tag{2}
$$
Indeed $I$ is strictly convex with $I(1)=0$ and strictly increasing above one, so $I(1+b(r-1))>bI(r)$. The strict inequality in (2) follows, and the equality follows by expansion. The seed is a nonzero rational number by *Attainable*, (1).

*Irrational logarithm ratio.* If $d_i/d_j$ is irrational, there is just one rational vector $w$ with $D(w)=p$ once any transition in (1) exists. For every successive pair of late hits
$$
 n(N+k)+w=b^k(n(N)+w).
$$
Iterating and using boundedness forces $n(N)=-w$ at the first such hit and thereafter. Hence $r$ and $s$ are rational, since $\Lambda_N b^l\rho_l=m_l(N)+w_l$ for each $l$. This contradicts (2). Indeed, clearing rational denominators in (2) and exponentiating would make the exponential of a positive rational number rational, contrary to the transcendence of $e$.

*Rational logarithm ratio.* Write $d_i/d_j=A/C$ with integers $0<A<C$. Along the chain (1) multiplies $R_N$ by $b^k$ at each step. Boundedness forces $R_N=0$ throughout. A single transition gives $p/d_j\in\mathbb Q$, so $R_N=0$ implies
$$
 (A/C)b^i r-b^j s\in\mathbb Q.
$$
Writing $r=x^A$, $s=x^C$ with $x>1$, this makes $x$ algebraic since the degrees differ. But (2) yields
$$
 \ln x=\frac{b(r-1)-(s-1)}{b A r-C s}.
$$
The denominator is nonzero by (2), and the right side is nonzero algebraic. The Hermite–Lindemann theorem says that the exponential of a nonzero algebraic number is transcendental, contradicting algebraicity of $x$.

Both alternatives are impossible. Taking successively larger $S$ and $K$ gives the last assertion. $\square$

The second case actually excludes $R_N=0$ at **any** hit if a transition satisfying (1) exists, regardless of its separation from that hit. The argument in the first case uses boundedness over the whole infinite chain. Neither case provides an effective first missing interval.
