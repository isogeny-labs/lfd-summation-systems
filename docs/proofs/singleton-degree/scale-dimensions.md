Let $A$ be a finite alphabet of at least two distinct weights in $[128,M]$. For a one-sided sequence $w$ use the actual scales $p_n(w)$ of its unique infinite full tie, with $p_0=1$. For a finite word $u$ put
$$
 R(u)=\sup_{w\text{ beginning with }u} p_{|u|}(w).
$$
For distinct weight sequences define their distance to be $R(u)$ at their longest common prefix $u$. This is a distance on sequences, with no distance between limiting functions presumed.

# Uniform comparison to the bilateral clock

Let $X=A^{\mathbb Z}$ with left shift $\theta$, and $\rho(x)=\log(1/t_1(x))$ the roof of *Endpoint profiles and the shift suspension*. Write $S_n\rho(x)=\sum_{i=0}^{n-1}\rho(\theta^i x)$. Every single step, one-sided or bilateral, has negative log ratio between $a=15\log 2$ and $b=\log(3M^2)$.

**Lemma.** There exists $D<\infty$ such that for $u$ of length $n$, every one-sided continuation $w$ and every $x\in X$ displaying $u$ at positions $1,\ldots,n$ satisfy
$$
 |\log p_n(w)+S_n\rho(x)|\le D,\qquad
 |\log R(u)+S_n\rho(x)|\le D. \tag{1}
$$

**Proof.** First extend the entire $w$ to a bilateral sequence $y$. Compare the two normalized slope lists. Write $A^+$ for the one-sided fixed point and $A^*$ for the bilateral one restricted to indices $i\ge0$. Evaluate the one-sided update at $A^*$. It has the same ratios $t_j$ for $j\ge1$ as the bilateral update. Only the initial inherited function changes, from the bilateral $U_0$ to $v^2/2$. At row $i$ the difference in inherited functions equals
$$
 d_i^{-3}\big((d_i^2v)^2/2-U_0(d_i^2v)\big),
 \qquad d_i=\prod_{j=1}^i t_j.
$$
The two functions at row zero vanish with their first derivatives at zero and have uniformly bounded second derivatives on $|v|\le9/4$ by the convergent curvature series of *Endpoint profiles*. The displayed difference is thus $O(d_i)$ uniformly on the critical bracket. The two critical values differ by at most this supremum since each maximizes its function on the same bracket. By the adjacent tie equation the defect of $A^*$ in the one-sided update is bounded in row $i$ by $C_0 2^{-15i}$ with an absolute $C_0$.

In the norm $|z|_h=\sup_{i\ge0}2^{-|i-h|}|z_i|$ the one-sided update contracts by $1/32$, by the weighted row estimate (5) of *Uniform threshold for all contact counts* applied to each fixed nonterminal row. The defect in this norm is at most $C_0 2^{-h}$ for $h\ge0$. Therefore
$$
 |A_h^+-A_h^*|\le(32/31)C_0 2^{-h}.
$$
The log ratio for step $j$ depends smoothly on the two consecutive slopes at $j-1,j$ and the fixed weight at $j$, with bounded derivatives on their compact ranges. Thus the one-sided and bilateral log ratios differ by $O(2^{1-j})$, summable independently of $n$.

Now replace $y$ by $x$. The bilateral locality estimate of *Endpoint profiles* bounds the change in log ratio at $1\le j\le n$ by a constant times $2^{-\min(j,n+1-j)}$. These errors also sum to a uniform bound. This gives the first inequality, and taking the supremum gives the second. $\square$

Using one bilateral extension of $uv$ and its shift by $|u|$ in (1) gives
$$
 e^{-3D}R(u)R(v)\le R(uv)\le e^{3D}R(u)R(v).
$$
For any symbol $c$ we have
$$
 e^{-b-2D}R(u)\le R(uc)\le e^{-a}R(u).
$$
The lower bound uses (1) along an extension of $uc$ and the upper bound uses the one-sided contraction directly before taking the supremum. Hence the distance is an ultrametric inducing the product topology. Each cylinder has diameter exactly $R(u)$ since two distinct next symbols are available.

# Pressure and balls on the full shift

Use natural logarithms. For real $s$ put
$$
 Q_n(s)=\sum_{u\in A^n} R(u)^s,\qquad
 P(s)=\lim_{n\to\infty}\frac1n\log Q_n(s).
$$
Write $\lambda(\mu)=\int\rho\,d\mu$ for the mean roof of an invariant probability on $X$ and $h_\mu$ for its entropy per shift. We prove
$$
 P(s)=\max_{\mu\ \mathrm{invariant\ on}\ X}
       \{h_\mu-s\lambda(\mu)\}. \tag{2}
$$

**Existence and cylinder bounds.** Write $L=3D|s|$. The product bounds give
$$
 |\log Q_{n+m}-\log Q_n-\log Q_m|\le L .
$$
Adding $L$ to the log partition sums makes them subadditive and subtracting $L$ makes them superadditive. Their normalized limits therefore exist and agree, and $|\log Q_n-nP(s)|\le L$. The empty word has radius one. Since $e^{-bn}\le R(u)\le e^{-an}$ for length $n$, for $t>0$ we have
$$
 -bt\le P(s+t)-P(s)\le-at .
$$
Thus $P(0)=\log|A|$ and there is a unique positive zero $\delta$.

Give words of length $N$ the probabilities $R(v)^s/Q_N(s)$, extend each by any fixed tail and take a weak subsequential limit as $N\to\infty$. On a cylinder $[u]$ of length $n\le N$, summing over suffixes gives mass between $e^{\pm L} R(u)^s Q_{N-n}(s)/Q_N(s)$, where the two signs denote the two bounds. Cylinders are clopen. Thus the limiting probability has masses comparable to $R(u)^s e^{-nP(s)}$ within factors $e^{\pm3L}$. The same comparison with factors $e^{\pm5L}$ holds after any number $j$ of left shifts. Indeed sum over $[vu]$ for $|v|=j$, using the product bound and $|\log Q_j-jP(s)|\le L$. Any weak limit of the Cesàro averages of these shifts is invariant by telescoping and retains these bounds. Use the stationary bilateral extension $\mu_s$ obtained by prescribing each interval's word probabilities from the stationary one-sided law. Consistency on both ends follows from stationarity. We have
$$
 e^{-5L} R(u)^s e^{-nP(s)}
 \le \mu_s([u])\le e^{5L} R(u)^s e^{-nP(s)}. \tag{3}
$$

**Variational formula.** For any invariant $\mu$ let $H_n(\mu)$ be its length $n$ Shannon entropy. The finite log sum inequality gives
$$
 H_n(\mu)+s\sum_{|u|=n}\mu([u])\log R(u)\le\log Q_n(s).
$$
By (1) and invariance the sum multiplying $s$ differs from $-n\lambda(\mu)$ by at most $D$. Divide by $n$ and use $H_n/n\to h_\mu$. Conversely, taking negative logarithms in (3) and averaging under $\mu_s$ gives $H_n(\mu_s)=nP(s)+sn\lambda(\mu_s)+O_s(1)$, proving equality in (2). In particular $\delta=\max_\mu h_\mu/\lambda(\mu)$.

**Variable stopping lengths.** Write $c=e^{-b-2D}$. For $0<r<1$ stop each sequence at the first prefix $u$ with $R(u)\le r$. The resulting cylinders form a finite partition, with
$$
 cr<R(u)\le r,\qquad
 \frac{\log(1/r)}b\le |u|\le\left\lceil\frac{\log(1/r)}a\right\rceil .
 \tag{4}
$$
Each cylinder is exactly the closed ball of radius $r$ about any of its members. At $s=\delta$, (3) and (4) give for the one-sided projection of $\mu_\delta$
$$
 e^{-15D\delta} c^\delta r^\delta
 \le\mu_\delta(\overline B(w,r))
 \le e^{15D\delta} r^\delta .\tag{5}
$$
These bounds hold also at $r=1$. The number of stopping cylinders is therefore comparable to $r^{-\delta}$. Distinct stopping cylinders have mutual distances greater than $r$, so every dense subset has both box dimensions equal to $\delta$.
