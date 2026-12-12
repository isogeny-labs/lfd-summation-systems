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

# Joint prescriptions

Use *Dimensions of joint realization sets*. Let $Z\subset X$ be nonempty, compact, shift invariant and internally chain transitive. Let $K$ be a nonempty compact connected family of invariant profile laws supported on the profile suspension $Y_Z$. Write $C=\mathcal L^{-1}(K)$ for the shift laws obtained by undoing the roof weighting of *Logarithmic laws*. Let $E$ consist of one-sided sequences in $A$ with bilateral limit set $Z$ and logarithmic sampling cluster set $K$.

**Theorem.** In the endpoint scale metric,
$$
 \dim_H E=\inf_{\mu\in C}\frac{h_\mu}{\lambda(\mu)},\qquad
 \dim_P E=\sup_{\mu\in C}\frac{h_\mu}{\lambda(\mu)},\qquad
 \underline{\dim}_B E=\overline{\dim}_B E=\delta . \tag{6}
$$
One compact subset attains both of the first two dimensions.

**Upper bounds.** The ambient realization theorem gives a sequence using symbols in $A$. Modifying any finite prefix preserves both prescriptions, since the empirical shift laws and bilateral limit set are unchanged. Thus $E$ is dense, proving the box claims by (5).

Let $\pi_u$ be the uniform law on the translates of the periodic repetition of $u$. Its prefix cluster set along every member of $E$ is $C$, by the finite-window comparison of *Dimensions*. By (1),
$$
 |-\log R(u)-|u|\lambda(\pi_u)|\le D.
$$
For $\mu\in C$ and $s>h_\mu/\lambda(\mu)$ choose $\epsilon>0$ with $h_\mu+\epsilon<s(\lambda(\mu)-\epsilon)$. By the counting lemma of *Dimensions* and continuity of the roof, there is a neighborhood $U$ of $\mu$ such that for large $n$
$$
 \sum_{|u|=n,\ \pi_u\in U} R(u)^s
 \le \exp\big(sD+n(h_\mu+\epsilon-s(\lambda(\mu)-\epsilon))\big).
 \tag{7}
$$
These cylinders cover $E$ infinitely often. Summing over all lengths beyond a threshold gives a vanishing Hausdorff cost. Taking the infimum gives the first upper bound.

For $s$ greater than the supremum in (6), cover $C$ by finitely many neighborhoods as in (7). The prefix laws of each member of $E$ eventually remain in their union by compactness. Split $E$ into countably many sets according to a threshold after which this holds. At sufficiently small $r$ for a fixed threshold, all stopping cylinders meeting that set have laws in the union by (4). Their total $s$ cost is bounded by summing the finitely many geometric tails in (7). Each costs at least $(cr)^s$, so their number is $O(r^{-s})$. The upper box bound on each set and countable stability of packing dimension give the second upper bound.

**Lengths and masses in the lower construction.** Write $\alpha_-,\alpha_+$ for the first two right sides in (6). The ratio is upper semicontinuous since entropy is the infimum of continuous normalized block entropies and the mean roof is continuous and positive. Use the compact family construction of *Dimensions* with the following choices.

* Choose $\mu_k\in C$ approaching all of $C$ along subsequences, with consecutive distances tending to zero and a maximizer of the **ratio** repeated infinitely often. The tours of successive finite nets in that proof allow any prescribed anchor in $C$.
* At stage $k$ use $R_k$ copies of a family of $b_k$ distinct words of length $l_k$, read from anchored closed chains with error below $1/k$. Each chain visits a $1/k$-net of $Z$ and has mean law within $1/k$ of $\mu_k$ in the weak metric of *Dimensions*. The counting construction gives $\log b_k\ge l_k(h_{\mu_k}-1/k)$.
* Use $N_0=0$ and $N_k=N_{k-1}+R_k l_k\ge\max(2kN_{k-1},2(k+1)l_{k+1})$. Use the uniform independent choices of words in each copy.

The verification at every cut in *Dimensions* depends only on the mean-law errors and these lengths, so the resulting compact family $F$ lies in $E$. Write $\gamma$ for its product probability after reading the words. For a prefix $u$ of length $n$ along $F$, sum below over all completed copies, once for each copy in its own stage $j$. We have, uniformly,
$$
 \begin{aligned}
 -\log\gamma([u])&\ge\sum_{\rm complete} l_j h_{\mu_j}-o(n),\\
 -\log R(u)&=\sum_{\rm complete} l_j\lambda(\mu_j)+o(n).
 \end{aligned} \tag{8}
$$
Indeed the prefix determines the completed choices, and their errors $l_j/j$ sum to $o(n)$ by discarding a fixed number of initial stages and bounding the remaining error per step. For the second line extend the entire readout bilaterally. By tracing, its shift at site $i$ approaches the corresponding chain point uniformly over all choices as $i\to\infty$. To see uniformity, each fixed window eventually agrees because all step errors in the tail are uniformly small, shifts are uniformly continuous and the alphabet is finite. Thus (1) allows replacement of the negative log radius by the sum of roofs at the chain points with uniform $o(n)$ error. The shift sum starts at zero whereas chain sites start at one, which costs at most $2b$. The mean roof of each completed copy differs from $\lambda(\mu_j)$ by a uniform quantity tending to zero by continuity of integration on the compact law space. The incomplete copy contributes at most $b l_k\le bn/(2k)$ for a cut in stage $k\ge2$. This proves (8).

For $0<s<\alpha_-$, (8) and $-\log R(u)\ge an$ give $\gamma([u])\le R(u)^s$ for all sufficiently long prefixes. Every nonsingleton set is contained in the cylinder of its longest common prefix with exactly its diameter. Singletons have zero mass in this case, so the Hausdorff lower bound follows by covering.

For $0<s<t<\alpha_+$ use the ends $N_k$ of stages at the repeated maximizer. The previous stages have total length at most $N_k/(2k)$. Thus (8) gives $\gamma([u])\le R(u)^t$ for all occupied prefixes of length $N_k$ eventually. In any countable cover of $F$, some member meets $F$ in a set of positive $\gamma$ outer mass $m$. Take all cylinders of length $N_k$ meeting that intersection. They are disjoint closed balls centered there with radii equal to their diameters, each at most $e^{-aN_k}$. Their total $s$ cost is at least
$$
 \sum_u R(u)^t e^{aN_k(t-s)}\ge m e^{aN_k(t-s)}.
$$
This diverges, so that cover member has infinite packing premeasure. Taking the infimum over covers proves the packing lower bound. This argument allows different radii at the same stage end. Either zero lower bound is automatic. $\square$

# Certified examples for two weights

Let $A=\{128,256\}$ and $Z=X$. Given next symbol $w$, both the one-sided negative log step and the bilateral roof lie strictly between $L_w$ and $U_w$, where
$$
 (L_{128},U_{128})=(10.511,10.519),\qquad
 (L_{256},U_{256})=(11.897,11.906).
$$
Indeed the step is $\log(3w^2/(4q))$ with
$$
 \frac{255/512}{3/2+4(257/512)/(3\cdot128^2)}
 \le q\le\frac{257/512}{3/2}
$$
by the normalized slope box. For $s>0$ multiply the one-sided bounds over each word, take the supremum over continuations and sum. This gives
$$
 \log\sum_{w\in A}e^{-sU_w}\le P(s)\le
 \log\sum_{w\in A}e^{-sL_w}.
$$
The lower bound is positive at $0.06190$ and the upper bound negative at $0.06195$, so both box dimensions lie strictly between these numbers.

Let $\nu$ be the fair product law and $\zeta$ the point mass on constant 256. Put $\mu_t=t\nu+(1-t)\zeta$. Its entropy is $t\log2$ since conditioning the length $n$ block on the mixture label gives entropy $tn\log2$ and dropping that label increases the entropy by at most $\log2$. Thus
$$
 \frac{h_{\mu_t}}{\lambda(\mu_t)}
 =\frac{t\log2}{t\lambda(\nu)+(1-t)\lambda(\zeta)}
$$
is strictly increasing on $[0,1]$. Use the profile laws $K=\mathcal L(C)$, so $t$ is the coefficient before the logarithmic time weighting. The same roof bounds certify the following strict enclosures.

* For $C=\{\nu\}$, Hausdorff and packing dimensions coincide and lie in $(0.06181,0.06187)$, strictly below the box dimensions.
* For $C=\{\mu_t:1/4\le t\le3/4\}$ the Hausdorff dimension lies in $(0.01476,0.01479)$ and the packing dimension in $(0.04565,0.04570)$. All three dimension values are distinct.

At radius $e^{-100}$ the actual stopping partition contains 382 words of length nine and 260 of length ten. The one-sided bounds decide the stopping inequality for every such prefix without needing a maximizing tail.

# Checks and scope

Run with assertions enabled in the proof directory.

    python3 verify_scale_dimensions.py | diff - scale-dimensions-checks.txt

The script uses the rational logarithm enclosure from *Logarithmic laws*. It brackets $e^{-x}$ for $0<x<1$ by the Taylor sums through terms 15 and 14, respectively. It verifies the pressure signs, the ratio bounds and the first crossings of log scale 100 along every word of length ten, checking that the stopping cylinders partition the full space. All decimals in these certificates are rational bounds.

The conclusions concern a metric on finite-alphabet weight sequences in the independent model. They give no dimension statement for the limiting profiles themselves, for optimizer sets, continuous or unbounded alphabets or exact orbits required to stay inside $Z$. They imply no realization on the original mesh. In the scalar phase problem at $\tau=p$, $\beta=0$ retain the bounds of *Global phase multiplicity and nested scales*. Full spectrum for the square and the number of exceptional exponents in a mesh window are separate questions. We assign no aspect or arithmetic type to the actual optimizers and assume no equidistribution on an admissible block orbit.

The arithmetic interpretation has a separate gauge on shifts. Retain the assumptions of *Generic law*, Section 6, including irrational $\sigma$, fixed positive $s$ and lower height $h$ in that setting, divergence at every positive cutoff and summability for the grouped peaks above $h/2$. For a prescribed first sequence, suppression means finite Hausdorff measure in the shift gauge on some open arc of fixed second shifts at the specified exact limsup height. By *Exact supremum of suppressed interval widths*, the supremal normalized width $\ln(H/h)/p$ obtainable by choosing the first sequence equals the minimum of the scalar phase width over the nonempty compact divergent phase set. Write $\mathcal M(r,p)$ for the set of maximizing phases. Each nonempty compact subset of $\mathcal M(r,p)$ thus gives the scalar maximum. In particular either extreme singleton and the pair are possible abstract phase sets at any exceptional exponent. For the pure power gauge the continued fraction examples of *Generic law* allow each such finite prescription separately at fixed exponent, with arbitrarily rapid denominator growth.

Under the divergence test almost every sequence of independent uniform first shifts has no suppressed height by *Exact positive heights*. Infinite measure on every open arc does not imply membership of any particular second shift. By *Dual sums* the original recursion uses the pair of zero shifts. Neither the abstract examples nor the result on independent first shifts classifies that pair.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ above are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
