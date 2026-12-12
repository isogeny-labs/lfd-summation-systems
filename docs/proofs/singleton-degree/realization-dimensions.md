Fix a finite alphabet $A$ of $q\ge2$ distinct weights at least 128. Give $A^{\mathbb N}$ the distance $e^{-n}$ when two sequences first differ at position $n+1$, and zero for equal sequences. Each prefix of length $n$ defines a cylinder of diameter $e^{-n}$. We study dimensions of the **weight sequences** in this metric.

# Counting prefixes

Use *Joint realization of endpoint profiles and sampling laws*. Let $Z\subset A^{\mathbb Z}$ be nonempty, compact, shift invariant and internally chain transitive. Let $K$ be a nonempty compact connected family of invariant profile laws supported on $Y_Z$, and $C=\mathcal L^{-1}(K)$ the corresponding shift laws after undoing the roof weighting. Let $E$ consist of sequences with bilateral limit set $Z$ and logarithmic sampling cluster set $K$. The preceding construction uses only symbols of $Z$, so $E$ is nonempty. Changing any finite prefix preserves these prescriptions, since the translates approach one another and the sampling theorem applies. Every cylinder therefore meets $E$. Both box dimensions are $\log q$ by the exact count $q^n$ of length $n$ prefixes.

For a word $u$ of length $n$ write $\pi_u$ for the uniform average of the $n$ translates of its bilateral periodic repetition, counting repetitions with multiplicity. Along prefixes of any one-sided sequence these laws have the same cluster set as the empirical translates of any left extension. For each test depending on coordinates $[-r,r]$ at most $2r$ of the $n$ windows centered at positions $1,\ldots,n$ can differ. Such tests are uniformly dense in the continuous functions. In particular the prefix laws of every member of $E$ have cluster set exactly $C$.

Use natural logarithms. Write $H_l(\mu)$ for the Shannon entropy of the length $l$ marginal at positions $1,\ldots,l$ and $h_\mu=\inf_l H_l(\mu)/l$ for entropy per shift, equal to the limit by subadditivity for invariant $\mu$. This is entropy in symbol time.

**Counting lemma.** For any invariant probability $\mu$ and $\epsilon>0$ there is a weak neighborhood $U$ of $\mu$ within the invariant probabilities such that, for all sufficiently large $n$,
$$
 \#\{u\in A^n:\pi_u\in U\}\le \exp(n(h_\mu+\epsilon)). \tag{1}
$$

**Proof.** Choose $l$ with $H_l(\mu)/l<h_\mu+\epsilon/3$. Take $U$ to be a sufficiently small open ball about its length $l$ marginal in total variation, pulled back to the invariant probabilities. This set is convex and by continuity $H_l(\nu)/l<h_\mu+2\epsilon/3$ throughout. If the word set is nonempty, take the average $\nu$ of its laws $\pi_u$. Then $\nu\in U$. Since the word set is closed under cyclic rotation, the length $n$ marginal of $\nu$ is uniform on the set. Indeed each fixed rotation permutes it, including words of smaller period. Thus its log cardinality equals $H_n(\nu)$, bounded above by
$$
 \lfloor n/l\rfloor H_l(\nu)+l\log q
$$
by splitting into disjoint blocks and a remainder. For $n$ large enough this gives (1). $\square$

For every $\mu\in C$ each member of $E$ meets these prefix families infinitely often. Cover by the cylinders from all lengths $n\ge N$. For $s>h_\mu+\epsilon$ the sum of diameters to power $s$ is bounded by a vanishing geometric tail. Thus $\dim_H E\le\inf_{\mu\in C} h_\mu$.

For packing dimension choose finitely many such neighborhoods centered in $C$ covering $C$. The prefix laws of each member of $E$ eventually remain in their union by compactness. Split $E$ into countably many sets according to a threshold after which this holds. By (1) each set has upper box dimension at most $\sup_{\mu\in C}h_\mu+\epsilon$. Countable stability of packing dimension and its upper box bound give $\dim_P E\le\sup_{\mu\in C} h_\mu$ after sending $\epsilon$ to zero.

# Many choices of a closed chain

Use the product metric $d$ of *Joint realization*. For probabilities on $Z$ set
$$
 D(\nu,\xi)=\sum_{j\ge1}2^{-j}|\nu(f_j)-\xi(f_j)|,
$$
where $f_j$ are finite-window functions dense in the continuous unit ball, each bounded by one. This metrizes weak convergence and is bounded by two. Fix an anchor $o\in Z$. An $\epsilon$-chain consists of points in $Z$ with $d(\theta x_i,x_{i+1})<\epsilon$, where $\theta$ is the left shift. For a closed chain based at $o$, list the starting points of its steps, including the initial anchor and omitting the final copy of the anchor. Read the coordinate zero of each listed point to obtain a word.

**Lemma.** Given an invariant probability $\mu$ on $Z$ and $\epsilon>0$, there are arbitrarily large lengths $l$ with a family of closed $\epsilon$-chains based at $o$, all of length $l$, such that

* every chain visits an $\epsilon$-net of $Z$ and has empirical law within $\epsilon$ of $\mu$ in $D$,
* the words read from the chains are distinct and their number $b$ satisfies
$$
 \log b\ge l(h_\mu-\epsilon). \tag{2}
$$

**Proof.** By internal chain transitivity and compactness, fix a uniform bound $B\ge1$ on transition lengths for this tolerance. Indeed a given chain of positive length still works with its endpoints varied in small neighborhoods, so finitely many such neighborhoods of pairs suffice. Fix a tour from $o$ visiting a finite $\epsilon$-net and returning to $o$ in $T$ steps. Choose $J$ with $2^{1-J}<\epsilon/4$, and $r$ so the first $J$ tests use only $[-r,r]$.

For $L>2r$ let $p$ be the distribution under $\mu$ of words on coordinates $0,\ldots,L-1$. For every word $u$ of positive probability choose a point $x(u)\in Z$ displaying it there. Starting from $o$, join to $x(u)$, take $L$ exact shifts and join $\theta^L x(u)$ back to $o$. Fix the two connecting chains once for each word, of lengths in $[1,B]$. The $L$ exact steps read precisely $u$. No return in the exact dynamics of $Z$ is required.

For an integer $m$ take counts $m_u$ summing to $m$ with $p'_u=m_u/m\to p_u$ as $m\to\infty$ for fixed $L$, using only the positive support. Append to the fixed tour the excursions for this multiset of words in any order. Length $l$ is independent of the ordering and
$$
 mL\le l\le m(L+2B)+T.
$$
For each of the first $J$ tests, averaging just the exact steps gives error at most $\|p'-p\|_1+4r/L$ from its $\mu$ mean. At each interior position the word determines the window and averaging with weights $p$ gives that mean by invariance. At most $2r$ positions per word have no such guarantee. Including the metric tail and the other steps, we obtain
$$
 D(\text{empirical law},\mu)
 \le \|p'-p\|_1+4r/L+2^{1-J}+2(2mB+T)/(mL).
$$

There are $m!/\prod_u m_u!$ distinct ordered lists. Group them by the ordered sequence of pairs of connecting lengths. There are at most $B^{2m}$ groups. Within a group, the tour length and every exact segment's starting index are fixed. Reading those segments recovers the ordered list, so the largest group gives at least
$$
 b\ge \frac{m!}{B^{2m}\prod_u m_u!}
$$
distinct words. For fixed $L$, the log multinomial divided by $m$ tends to $H_L(\mu)$ by the factorial estimate $\log n!=n\log n-n+O(\log(n+2))$ and continuity of finite entropy. Thus the limiting lower bound on $\log b/l$ is at least
$$
 \frac{Lh_\mu-2\log B}{L+2B}
 \ge h_\mu-\frac{2B\log q+2\log B}{L+2B}.
$$
If the numerator is negative the first bound follows already from $b\ge1$. Choose $L$ sufficiently large with $B,T,r$ fixed, then $m$ sufficiently large, to give both assertions. This order of choices permits arbitrarily rapid growth of the transition bound as the tolerance decreases. $\square$

# A compact family inside the prescribed set

**Theorem.** In the one-sided metric specified above,
$$
 \dim_H E=\inf_{\mu\in C}h_\mu,\qquad
 \dim_P E=\sup_{\mu\in C}h_\mu,\qquad
 \underline{\dim}_{B} E=\overline{\dim}_{B} E=\log q .
$$
The first two dimensions are already attained by one compact subset of $E$.

**Proof.** Write $h_-,h_+$ for the infimum and supremum. By upper semicontinuity of the infimum of the continuous functions $H_l/l$, some $\mu_*\in C$ has entropy $h_+$. Choose $\mu_k\in C$ with successive distances tending to zero, with limit set $C$ and with $\mu_*$ visited infinitely often. For each $j$ tour a finite $1/j$-net of $C$ from $\mu_*$ back to $\mu_*$ using steps shorter than $1/j$. Reachability by such finite steps defines open classes with open complements, so connectedness suffices. Concatenate the tours, retaining at least one entry per tour.

For each $k$ take the preceding family for $\mu_k$ and $\epsilon=1/k$, with length $l_k$ and size $b_k$. Choose these families before setting the stage lengths. Starting with $N_0=0$, stage $k$ consists of $R_k\ge1$ independent choices from its family. Choose $R_k$ large enough that
$$
 N_k=N_{k-1}+R_kl_k\ge 2kN_{k-1},\qquad
 N_k\ge 2(k+1)l_{k+1}. \tag{3}
$$
Reading the infinite list of points $z_n$ at coordinate zero gives a compact set $F$ of sequences by continuity from the product of finite choice sets.

**Verification of the prescription.** Every copy begins at the same anchor and returns to it on its last step. Thus $d(\theta z_n,z_{n+1})\to0$ including the steps between stages. The visits to finer nets ensure that the limit set is $Z$. For the first $N=N_{k-1}+m$ points' empirical law $\eta_N$, $1\le m\le R_kl_k$,
$$
 D\left(\eta_N,\frac{N_{k-1}}N\eta_{N_{k-1}}+\frac mN\mu_k\right)
 \le\frac{2l_k}N+\frac{m}{kN}. \tag{4}
$$
Ignore a zero coefficient term. Every complete copy is within $1/k$ regardless of which word was chosen. The single incomplete copy costs at most the first term, which can be dropped at the stage end. Thus $D(\eta_{N_k},\mu_k)\le2/k$. Throughout stage $k\ge2$, (3) bounds the first term by $1/k$. The mixture on the left is within $2/(k-1)+D(\mu_{k-1},\mu_k)$ of $\mu_k$. These bounds give exactly $C$ as the empirical cluster set.

By the tracing lemma of *Joint realization*, the actual translates of the sequence read at coordinate zero approach $z_n$ in distance. In fact for every fixed window the two eventually agree, since the alphabet is finite. The pointwise and logarithmic sampling theorems then give precisely the prescribed limits, so $F\subset E$. No orbit restriction inside $Z$ is imposed on the readout.

**Cylinder masses.** Put the uniform product probability on the choices and push it to $F$, obtaining $\gamma$. For $x\in F$ denote its length $n$ cylinder by $[x]_n$. Distinct words within a family and fixed lengths imply that the prefix determines all complete choices. Hence
$$
 -\log\gamma([x]_n)\ \ge\ \sum_{\text{completed copies}}\log b_k,
$$
where each copy contributes the log size of its own family. This is equality at complete boundaries. At a cut in stage $k$ the length omitted from the sum is at most $l_k$, at most $n/(2k)$ for $k\ge2$. By (2) each completed copy in stages $j\ge J$ contributes at least its length times $h_- -1/J$. Discarding the fixed initial length $N_{J-1}$ and then taking $J\to\infty$ gives
$$
 \liminf_{n\to\infty}\ \inf_{x\in F}
 \frac{-\log\gamma([x]_n)}{n}\ge h_- .
$$
At ends $N_k$ with $\mu_k=\mu_*$, the last stage alone contributes at least $(N_k-N_{k-1})(h_+-1/k)$, giving a uniform lower bound $h_+-o(1)$ on the normalized negative log mass along that subsequence.

For $0<s<h_-$ every sufficiently long cylinder has mass at most its diameter to power $s$. Every nonsingleton subset of positive diameter $e^{-n}$ lies in a length $n$ cylinder, and singletons have zero mass in this case. Summing over any fine cover proves $\dim_H F\ge h_-$. For packing, take $0<s<t<h_+$. At the indicated stage ends every length $N_k$ cylinder has mass at most $e^{-t N_k}$ eventually. In every countable cover of $F$ one member meets $F$ in a set of positive $\gamma$ outer mass $c$. This set meets at least $c e^{tN_k}$ distinct length $N_k$ cylinders. They are disjoint closed balls centered at points of the set with diameter $e^{-N_k}$. The sum of their diameters to power $s$ tends to infinity, so that member has infinite packing premeasure at exponent $s$. Taking the infimum over countable covers gives infinite packing measure. This proves $\dim_P F\ge h_+$, with either zero lower bound automatic. Together with the prefix estimates this proves all equalities. $\square$

# A nontransitive example with three different dimensions

Take $A=\{128,129,130\}$ and write $B=\{128,129\}$ and $c=130$. Let $Z$ consist of sequences whose **class** ($B$ or $\{c\}$) changes at most once. Symbols within class $B$ are unrestricted. This is closed and shift invariant, since a second class change is witnessed in a finite window. The cylinders of changes $B$ to $c$ and $c$ to $B$ at the origin are both nonempty and have no forward connection in $Z$. In particular the system is not topologically transitive.

To check internal chain transitivity, fix a tolerance and a radius $r$ large enough that agreement on $[-r,r]$ implies distance below that tolerance. In the full $B$ shift any two points can be joined by a chain. Indeed choose a point agreeing on that window with the shift of the starting point and on a far translated window with the destination. Jump to the chosen point, follow its orbit and replace its final iterate by the destination. The constant $c$ and any constant from $B$ can be joined in either direction using a single class change. Jump from the first constant to a change far to the right, shift until it is far to the left, then jump to the other constant. Finally any point with a change can be followed far enough forward that the next shift agrees on the window with a point in one pure class. For arrival, take a far backward iterate of the destination and choose a pure class point whose shift agrees with that iterate on the window. Jump to the iterate and follow exact steps. This connects all pairs.

Let $\nu$ be the fair binary product law on the full $B$ shift, $\delta$ the point mass on constant $c$, and take
$$
 C=\{\mu_t=t\nu+(1-t)\delta:1/4\le t\le3/4\},\qquad K=\mathcal L(C).
$$
The length $l$ marginal has one atom of mass $1-t$ and $2^l$ atoms of mass $t/2^l$. Its entropy is the binary entropy of $t$ plus $tl\log2$. Thus
$$
 \dim_H E=\tfrac14\log2
 <\dim_P E=\tfrac34\log2
 <\underline{\dim}_B E=\overline{\dim}_B E=\log3 .
$$
Every invariant law on $Z$ misses the entire set of changes, because the events specified by different change locations are disjoint translates. No exact forward orbit in $Z$ has the required bilateral limit set. The theorem counts ambient realizations, which can make repeated changes with increasing gaps.

The coefficients in the profile laws must be interpreted in logarithmic time. If $\rho$ is the continuous roof of *Endpoint profiles*, the coefficient of $\mathcal L\nu$ in $\mathcal L\mu_t$ is
$$
 \frac{t\nu(\rho)}{t\nu(\rho)+(1-t)\delta(\rho)}.
$$
The dimension formulas use $h_{\mu_t}$ per shift, calculated after undoing this time weighting. They measure subsets of the one-sided sequence space. We calculate neither flow entropy per unit time nor a dimension of the limiting functions themselves.

# Reproducible checks and scope

Run from the proof directory with assertions enabled.

    python3 verify_realization_dimensions.py | diff - realization-dimensions-checks.txt

For binary words of length $n\le10$ and cyclic block lengths $l\le\min(n,4)$ the script groups words by their cyclic count vectors $(c_i)$. It verifies uniformity under rotation with multiplicity. For a group of size $g$ with $n=al+r$ it checks the exact integer form of the counting bound
$$
 g^n\left(\prod_{c_i>0}c_i^{c_i}\right)^a\le 2^{nr} n^{na}.
$$
A separate finite coding fixture tests all 2,520 orderings of two copies of each two-bit word, with varying connector lengths. It checks recovery within each length schedule and the mass bound at every cut of a three-factor product. These are combinatorial tests of the decoding and mass arguments only. The script also enumerates the example's legal words through length eight and verifies the entropy identity at $t=1/4,1/2,3/4$ by clearing denominators and exponentiating. The asymptotic assertions follow from the proofs.

These results concern ambient weight sequences on a fixed finite alphabet in the independent contact model. They make no claim for a continuous or unbounded alphabet, for exact orbits constrained to the subsystem, or for realization on the original mesh. In the scalar phase problem at $\tau=p$, $\beta=0$ retain the bounds of *Global phase multiplicity and nested scales*. Full spectrum for the square and the number of exceptional exponents in a mesh window are separate questions. We assign no aspect or arithmetic type to the actual optimizers and assume no equidistribution on an admissible block orbit.

The arithmetic interpretation has a separate gauge on shifts. Retain the assumptions of *Generic law*, Section 6, including irrational $\sigma$, fixed positive $s$ and lower height $h$ in that setting, divergence at every positive cutoff and summability for the grouped peaks above $h/2$. For a prescribed first sequence, suppression means finite Hausdorff measure in the shift gauge on some open arc of fixed second shifts at the specified exact limsup height. By *Exact supremum of suppressed interval widths*, the supremal normalized width $\ln(H/h)/p$ obtainable by choosing the first sequence equals the minimum of the scalar phase width over the nonempty compact divergent phase set. Write $\mathcal M(r,p)$ for the set of maximizing phases. Each nonempty compact subset of $\mathcal M(r,p)$ thus gives the scalar maximum. In particular either extreme singleton and the pair are possible abstract phase sets at any exceptional exponent. For the pure power gauge the continued fraction examples of *Generic law* allow each such finite prescription separately at fixed exponent, with arbitrarily rapid denominator growth.

Under the divergence test almost every sequence of independent uniform first shifts has no suppressed height by *Exact positive heights*. Infinite measure on every open arc does not imply membership of any particular second shift. By *Dual sums* the original recursion uses the pair of zero shifts. Neither the abstract examples nor the result on independent first shifts classifies that pair.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ above are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
