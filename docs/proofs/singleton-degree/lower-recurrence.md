# A necessary resonance for bounded gaps

The minimum approaches the limiting endpoint by *Shrinking lower tail*. We show that the gap multiplied by the scale nevertheless becomes arbitrarily large, even over arbitrarily long runs of blocks. Near the balanced lower bound we also give fixed intervals of scaled values with sparse returns. The two ratios are treated separately in Theorems 1 and 2. Theorem 3 and the obstruction following it address simultaneous returns.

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

# Matching blocks of the two ratios

Take a positive admissible mean $\mu$ for ratio four. It is also admissible for ratio two by *Attainable*, (1). Use $\Lambda=\mu4^N$ for both block starts, incrementing $N$ by one at a time. This samples every second ratio-two block. We can equally take $\Lambda_b=\mu_b4^N$ for fixed positive admissible starts $\mu_b$, for instance to match a specified pair of level means. Write $X_{b,N}$ for the corresponding scaled minima. Passing to every second index preserves the conclusion of Theorem 1 by taking twice the run length. It also preserves zero upper Banach density since a window of length $H$ uses a window of length at most $2H$ before restriction.

**Theorem 3.** For fixed $S_2,S_4>0$, there are arbitrarily late, arbitrarily long consecutive runs with both $X_{b,N}>S_b$ if either of the following holds for at least one ratio:

* $S_b\le\kappa_b+0.00030$.
* There is no integer $k\ge1$ for which $(4^k-1)p\in d_i\mathbb Z+d_j\mathbb Z$ at that ratio.

In particular the other threshold can be arbitrarily large. Under the second condition the limsup of $\min(X_{2,N},X_{4,N})$ is infinite.

**Proof.** The indicated ratio has zero upper Banach density of hits by Theorem 2 or by (1) applied to the matched progression. In arbitrarily long late windows free of hits of the other ratio, divide into pieces of a desired length $H$. If all complete pieces contain a hit of the first ratio, these windows give upper Banach density at least $1/H$, impossible. $\square$

## An obstruction for unrestricted matched thresholds

We give a precise reduction of the remaining question to simultaneous approximation. In this subsection symbols $D_b,p_b$ denote the form $D$ and constant $p$ at the indicated ratio. Set
$$
 \theta_b=\mu_b(b^i\rho_i,b^j\rho_j).
$$
The following two statements are equivalent.

1. There exist two fixed thresholds and a fixed positive integer $K$ such that every sufficiently late interval of $K$ matched indices has a hit of at least one ratio.
2. For some finite $C>0$ and positive integer $K$, for every sufficiently large $N$ there are $b\in\{2,4\}$, $0\le h<K$ integral and $m\in\mathbb Z^2$ with
$$
 |m-4^{N+h}\theta_b|\le C,\qquad
 |p_b+D_b(m-4^{N+h}\theta_b)|\le C4^{-N}. \tag{4}
$$

Necessity follows from localization. For sufficiency the two offsets in (4) are bounded, and the two values $P_l(n_l)$ of *Finite lower edge* differ by $O_C(4^{-N})$. At $t=t_0+P_i(n_i)$ the rescaled local times of both levels are bounded in terms of $C,K$ and the fixed starts. Thus the two pairs of cutoff losses are $L_b+O_{C,K}(1/\Lambda_b)$ by (4) of that paper at the index $N+h$. The two grids approach their minimizing phases, so the remaining cutoffs have a strict gap by the same exclusions. This gives a fixed threshold for each ratio and proves sufficiency.

If (4) holds then **both** ratios satisfy the integer resonance in Theorem 3, possibly with different $k$. In particular at each ratio there is a rational vector $w_b$ with $D_b(w_b)=p_b$ and odd denominator. There is an additional restriction on the joint accumulation set. Write $\mathbb T=\mathbb R/\mathbb Z$. For each ratio define the projection $\pi_b$ on $\mathbb T^2$ as follows.

* If $d_i/d_j$ is irrational take the identity.
* If $d_i/d_j=A/C'$ in lowest terms take $\pi_b(x)=Ax_i-C'x_j$ modulo one.

Then every accumulation point $(x_2,x_4)$ of $(4^N\theta_2,4^N\theta_4)$ modulo the two integer lattices satisfies
$$
 4^a\pi_b(x_b)=\pi_b(w_b)\quad\text{in the target torus}
 \quad\text{for some }b\in\{2,4\},\ a\ge0\text{ integral}. \tag{5}
$$
Indeed fix a converging subsequence and choose bounded real lifts converging to representatives of the limit. For each fixed $q\ge0$ apply (4) starting at $N+q$. After subtracting the integer translates of the lifts multiplied by $4^{q+h}$, only finitely many integer vectors remain for this $q$. Passing to the limit gives, for some $a\in[q,q+K)$ and some ratio, a real offset
$$
 n_a=m_a-4^a x_b,\qquad |n_a|\le C,\qquad D_b(n_a+w_b)=0 .
$$
Use each $q$ separately. There are infinitely many distinct such times for one ratio. In the rational case any one gives (5). In the irrational case, for two such times $a<a'$ the vector
$$
 n_{a'}+w_b-4^{a'-a}(n_a+w_b)
$$
is rational and annihilated by $D_b$. It vanishes by injectivity. Boundedness at unbounded $a'$ forces $n_a+w_b=0$, again giving (5).

Consequently one joint accumulation point with both projected coordinates outside the indicated rational preimages suffices for simultaneous runs above every fixed pair of thresholds. This criterion requires no assertion of equidistribution. We have not verified it for the two specific optimizers. Neither a proof of (4) nor its exclusion at arbitrary thresholds follows here. In particular Theorem 1 by itself gives separate runs that need not align.

# Directed checks and limitations

Use Python 3.10 or newer with assertions enabled in the proof directory.

    python3 verify_minima.py | diff - minima-checks.txt
    python3 verify_finite_lower_edge.py | diff - finite-lower-edge-checks.txt
    python3 verify_lower_recurrence.py | diff - lower-recurrence-checks.txt

The last script uses the outward interval arithmetic in units of $2^{-240}$ from *Maximizer* and the coefficients from *Finite lower edge*, including the root and anchor radii $10^{-14}$ from *Minima*. It evaluates $T_l$ at $0,1,-1$ to obtain its constant, linear and quadratic coefficients by exact interpolation with intervals. In every table row it subdivides $[0,1]$ into 256 equal closed intervals. For each interval of values of $t$ it evaluates
$$
 \delta=\eta\left(\frac{t}{\alpha}-\frac{1-t}{\gamma}\right),
 \qquad n_l=\frac{z_*+\delta-p_l}{d_l}.
$$
This covers the entire allowed range, including both tangencies. It uses the nested polynomial form for $T_l(n_l)$ and checks the lower and upper expressions in (3) against the exact rational margins in the table. The comparison $b^{2m}L>U$ is rational. Compactness supplies eventual strict bounds without an explicit first index.

For one ratio we have proved unbounded scaled gaps and long runs of misses at every fixed threshold. We have not proved infinitely many hits at any fixed threshold, a general density formula, or whether the lower coefficient $\kappa_b$ is approached. The progression need not be sampled randomly for these results. None of the upper Banach density conclusions on indices is a probability law for a scale $U$ sampled with density $1/(u\ln b)$ inside a single block, as in *Finite lower edge*.

# Scope

As in *Recursion*, $F_b(t)=\beta M_\tau/p_0$ at $t=\ln(\beta A/p_0)$ with $p_0$ the Gaussian tail. Take the field limit first at every fixed multiplier. The results do not transfer to simultaneous growth of field degree and multiplier. The adjustable recursion allows continuous means and has a different outer limit concentrated at $C_*$. The present argument uses the original rational progression.

For each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The recurrence theorem gives no frequency assertion for exceptional choices. With $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and $d=0=o(a_{\rm in})$ for sampling, each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and may become the next parent.

For every sibling, arbitrary offsets and nonzero $b_*,c$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/c^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ in every binary basis and monomial order. Independent mathematical review is pending.
