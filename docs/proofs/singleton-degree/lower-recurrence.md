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
