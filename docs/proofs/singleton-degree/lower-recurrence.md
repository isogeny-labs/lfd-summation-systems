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

# A fixed neighborhood with sparse returns

Write $X_N=\Lambda_N(M_N-L_b)$ and $Y_N=\Lambda_N R_N$. Use the constants $\kappa_b$ of *Finite lower edge*, with
$$
 0.0016266355<\kappa_2<0.0016266358,\qquad
 0.0004624932<\kappa_4<0.0004624935 .
$$
The upper Banach density of a set $E$ of nonnegative indices is
$$
 \limsup_{H\to\infty}\sup_{a\ge0}
 \frac{\#(E\cap[a,a+H))}{H}
$$
with integer $a,H$.

**Theorem 2.** For the hit sets $X_N\le\kappa_b+\eta$ in the table, every sufficiently late hit satisfies $L<Y_N<U$. For each fixed positive integer $K$, there is eventually no chain of $m+1$ hits whose successive gaps are all at most $K$.

| $b$ | $\eta$ | $L$ | $U$ | $m$ |
|---:|---:|---:|---:|---:|
| 2 | 0.00020 | 0.090 | 0.34 | 1 |
| 4 | 0.00025 | 0.028 | 0.33 | 1 |
| 2 | 0.00030 | 0.008 | 0.40 | 3 |
| 4 | 0.00030 | 0.008 | 0.40 | 3 |

Thus successive gaps tend to infinity in the first two rows if there are infinitely many hits. All four sets have zero upper Banach density.

**Proof of the mismatch bounds.** We use the notation of *Finite lower edge*, (2), (6) and (7), writing $D_l$ for the affine height at level $l$ and $T_l$ for its quadratic time correction. The scalar $D_l$ differs from our linear form $D$. Recall
$$
 P_l(n)=p_l+d_ln,\qquad
 D_i(n)=C_i+\alpha P_i(n),\qquad D_j(n)=C_j-\gamma P_j(n),
$$
where $\alpha,\gamma>0$ and $C_i+\alpha z_*=C_j-\gamma z_*=\kappa_b$. Write $a_l,c_l>0$ for the magnitudes of the rising and falling time slopes.

For any sequence of hits tending to infinity, pass to a subsequence with convergent offsets, $Y_N$ and centered minimizing time $z=t-t_0$, all bounded. Use $n_i,n_j,Y,z$ for the limits. Then $P_l(n_l)=z$ for both levels. Writing $\delta=z-z_*$, the available excesses at threshold $\kappa_b+\eta$ are
$$
 e_i=\eta-\alpha\delta,\qquad e_j=\eta+\gamma\delta.
$$
They are nonnegative by the height bound. In the common time coordinate $v=\Lambda_N(t-t_0)$ the two interval centers are $Q_l=\Lambda_N P_l(n_l(N))+T_l(n_l(N))$. Their difference $Q_i-Q_j$ tends to $Y+T_i(n_i)-T_j(n_j)$. Each $v-Q_l$ lies between $-e_l/c_l+o(1)$ and $e_l/a_l+o(1)$ by the endpoint approximation in that paper. Subtracting in the order $(v-Q_j)-(v-Q_i)$ gives
$$
 T_j(n_j)-T_i(n_i)-\frac{e_j}{c_j}-\frac{e_i}{a_i}
 \ \le Y\le\
 T_j(n_j)-T_i(n_i)+\frac{e_j}{a_j}+\frac{e_i}{c_i}. \tag{3}
$$
The directed test below places this entire enclosure strictly inside $(L,U)$ for every $-\eta/\gamma\le\delta\le\eta/\alpha$. A violating sequence would have a limit outside that open interval, proving the eventual bounds.

**Proof of sparsity.** For a fixed $K$, (1) holds for every late step in a chain. Hence $Y_N$ increases by at least a factor $b^2$ per step. In each row $b^{2m}L>U$, excluding $m$ steps. Every sufficiently late interval of $K$ indices therefore contains at most $m$ hits. Partitioning a long interval into pieces of length $K$ gives upper Banach density at most $m/K$, as the finite initial segment contributes zero in the limit. Let $K$ tend to infinity. $\square$

More generally, whenever zero is excluded from the interval in (3) for every allowable $\delta$, compactness keeps $|Y_N|$ bounded above and bounded away from zero at late hits. The same argument gives zero upper Banach density with some finite chain bound. The numerical rows are sufficient choices. No optimality of these neighborhoods is claimed.
