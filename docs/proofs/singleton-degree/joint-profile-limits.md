A sequence of independent weights can have many endpoint profiles that carry no mass under any of its logarithmic sampling laws. We ask which sets of profiles and which families of laws can occur together.

# An obstruction and a reduction to chains

Let $X=[128,M]^{\mathbb Z}$, $128\le M<\infty$, with $(\theta x)_i=x_{i+1}$ and metric
$$
 d(x,y)=\tfrac13\sum_{i\in\mathbb Z}2^{-|i|}\min(1,|x_i-y_i|).
$$
This induces the product topology and both $\theta$ and $\theta^{-1}$ are 2-Lipschitz. For nonempty compact $Z\subset X$ with $\theta Z=Z$, let $Y_Z$ be its suspension in the profile space of *Endpoint profiles and the shift suspension*. Use the law map $\mathcal L$ of *Logarithmic laws of endpoint profiles*. A positive length $\epsilon$-chain from $x$ to $y$ in $Z$ consists of $z_0=x,\ldots,z_m=y$ in $Z$ with $m\ge1$ and $d(\theta z_i,z_{i+1})<\epsilon$ at every step. Internal chain transitivity means that such chains exist for every $x,y\in Z$ and every $\epsilon>0$.

**Necessity.** Suppose a one-sided sequence has profile limit set $Y_Z$. Extend it arbitrarily to $\bar w\in X$ and put $x_n=\theta^n\bar w$. Its set of subsequential limits is exactly $Z$ by the recovery theorem, since the phase-zero section of the suspension recovers the base set. Thus $d(x_n,Z)\to0$. Given $x,y\in Z$ and $\epsilon>0$, take sufficiently late visits within $\epsilon/4$ of $x$ and then $y$ at strictly increasing indices. Replace those orbit points by $x,y$ and the intervening points by points of $Z$ within $\epsilon/4$. Each step has error at most $3\epsilon/4$. This proves internal chain transitivity. By the sampling theorem the cluster family is nonempty, compact and connected and consists of flow invariant probabilities carried by $Y_Z$.

**Lemma.** Suppose $z_n\in Z$ for $n\ge1$ and $d(\theta z_n,z_{n+1})\to0$. There exists a single sequence of weights whose translates approach $z_n$ in distance. It has precisely the same bilateral limit set and empirical base cluster laws as this list of points.

**Proof.** Set $w_n=(z_n)_0$ and again extend arbitrarily on the left. For each fixed integer $i$, $d(\theta^i z_n,z_{n+i})\to0$. For positive $i$ this follows by summing finitely many successive errors with factors at most $2^i$. For negative $i$ apply the inverse shift to the positive comparison starting at $n+i$, which is eventually positive. Comparing coordinate zero gives $|w_{n+i}-(z_n)_i|\to0$. Truncation of the summable metric to any sufficiently large fixed window now gives $d(\theta^n\bar w,z_n)\to0$. This proves equality of point limit sets. For every continuous test on the compact alphabet space $X$, uniform continuity and averaging give vanishing difference between the two empirical integrals. Moving the initial index of the translate average from one to zero costs at most twice the test norm divided by the length. This proves the claim. $\square$

The lemma only asserts realization in the ambient full shift. The chosen extension and even the one-sided tail need not be admissible in the prescribed subsystem. For the desired sufficiency it remains to construct chains whose points approach every member of $Z$ along subsequences and whose empirical cluster set equals the inverse image of the desired family under $\mathcal L$.

# Joint realization

**Theorem.** There is a one-sided sequence in the ambient alphabet whose bilateral limit set is exactly $Z$ and whose logarithmic sampling laws have cluster set exactly $K$ if and only if

1. $Z$ is internally chain transitive, and
2. $K$ is a nonempty compact connected family of flow invariant probability measures supported on $Y_Z$.

Here the profiles are $H_r(v)=(F(r^2v)-F(0))/r^3$ for the full tie in the infinite independent model. Their topology is $C^1$ convergence on compact intervals of $[0,\infty)$. Sampling takes $r=e^{-s}$ with $s$ uniform on $[0,T]$, and cluster laws refer to weak limits as $T\to\infty$. Support contained in $Y_Z$ suffices.

**Proof of sufficiency.** Pull $K$ back by $\mathcal L$ to a nonempty compact connected family $C$ of shift invariant probabilities on $Z$, using the homeomorphism in *Logarithmic laws*. In particular the time weighting by the roof has already been undone. Choose a countable dense sequence $(f_j)_{j\ge1}$ in the real continuous unit ball on $Z$ in the supremum norm. Such a sequence exists by compact metrizability. Write
$$
 D(\mu,\nu)=\sum_{j\ge1}2^{-j}|\mu(f_j)-\nu(f_j)|.
$$
This metric induces weak convergence, is bounded by two, and is convex under mixtures with matching coefficients.

**Uniform transitions.** For each $\epsilon>0$ there is a finite $B=B(\epsilon)$ bounding the number of steps required to join any ordered pair in $Z$ by an $\epsilon$-chain. Indeed, for each pair fix one chain. Its strict inequalities persist if the two endpoints vary in sufficiently small relative neighborhoods, keeping all intermediate points fixed. This includes a one-step chain. Take a finite subcover of $Z\times Z$ and the maximum length. No bound uniform in $\epsilon$ is needed.

**Closed chains with controlled averages.** Fix an anchor $o\in Z$. Given an invariant probability $\xi$ on $Z$ and $\epsilon>0$, we construct a closed $\epsilon$-chain based at $o$ which visits an $\epsilon$-net and whose empirical law is within $\epsilon$ of $\xi$. Count each step by its starting point, omitting the final repeated endpoint.

Choose a finite $\epsilon$-net with $h$ points. First take a tour from $o$ visiting those points in turn and returning to $o$, of length at most $(h+1)B$. Choose $J$ with $2^{1-J}<\epsilon/3$ and an integer $L$ so large that
$$
 2(h+3)B/L<\epsilon/3.
$$
For $x\in Z$ form the vector of the first $J$ test averages on $x,\theta x,\ldots,\theta^{L-1}x$. Its $\xi$ integral is the vector of the corresponding $\xi$ means by invariance. Approximate that integral within $\epsilon/3$ in maximum norm by an equally weighted finite list of such vectors at points $x_1,\ldots,x_m$, $m\ge1$. For instance, partition the bounded range into small cubes of diameter less than $\epsilon/6$, choose a representative preimage from each positive mass cube and approximate the masses by rational probabilities within $\epsilon/6$ in total absolute error. Repeat points according to a common denominator.

After the tour join $o$ to $x_1$, follow $L$ exact steps to $\theta^L x_1$, then join to $x_2$ and continue, returning from $\theta^L x_m$ to $o$ at the end. This adds $mL$ exact steps and at most $(m+1)B$ transition steps. The tour and all transitions together cost at most $(h+m+2)B$ steps. Adding them to the exact pieces changes their mean law by at most
$$
 \frac{2(h+m+2)B}{mL}\le\frac{2(h+3)B}{L}.
$$
The vector approximation and the metric tail cost less than $2\epsilon/3$ in total. This proves the closed chain assertion even for nonergodic $\xi$ and tours far outside its support. The list being repeated is a chain of points, with no periodic orbit assumption.

**All intermediate cuts.** Take $\xi_k\in C$ with successive distances tending to zero and cluster set $C$. For each $r\ge1$ visit every point of a finite $1/r$-net of $C$ using finite chains in $C$ with successive distances less than $1/r$, starting at the preceding round's last point. Such chains exist since chain reachability for the identity at that tolerance gives relatively open equivalence classes with open complements. Include at least one entry per round, repeating a point if needed.

For each $k$ prepare the closed chain above with $\xi=\xi_k$, $\epsilon=1/k$, length $l_k$ and empirical law $\pi_k$. All lengths can be chosen before any repetition counts. Starting at $N_0=0$, append a positive integer number of copies in stage $k$, the least number for which the total length $N_k$ satisfies
$$
 N_k\ge 2kN_{k-1},\qquad N_k\ge 2(k+1)l_{k+1}. \tag{1}
$$
The shared anchor makes the last step of each copy valid even across stages. Thus the infinite list $(z_n)_{n\ge1}$ has errors tending to zero. Its cluster set is $Z$ by the visits to finer nets and closedness.

Let $\eta_N$ denote its first $N$ points' empirical law. At $N=N_{k-1}+m$ in stage $k$ we have
$$
 D\left(\eta_N,\frac{N_{k-1}}N\eta_{N_{k-1}}+\frac mN\xi_k\right)
 \le\frac{2l_k}N+\frac{m}{kN}. \tag{2}
$$
Omit a zero coefficient term. Whole copies have exactly law $\pi_k$. Only the last incomplete copy can contribute the first error, even at a cut inside a tour or transition. At a stage end that error is zero, so $D(\eta_{N_k},\xi_k)\le 2N_{k-1}/N_k+1/k\le2/k$. Throughout stage $k\ge2$ the right side of (2) is at most $2/k$ by the previous stage's second inequality. The mixture is within $2/(k-1)+D(\xi_{k-1},\xi_k)$ of $\xi_k$. Thus the distance to $C$ tends to zero and the stage ends give every member of $C$ as a limit.

The tracing lemma supplies the one-sided weights. Measures on $Z$ have the same weak topology when viewed on $X$, by continuity of inclusion and compactness of the probability space on $Z$. The pointwise classification gives exactly $Y_Z$. The sampling comparison in *Logarithmic laws*, including its estimate for the last partial roof, now gives exactly $K=\mathcal L(C)$. This proves sufficiency. $\square$

# An intrinsic condition on the profiles

Let $Y_X$ denote the whole bounded profile space. Write $D_s f(v)=e^{3s}f(e^{-2s}v)$ for its dilation flow, distinct from the probability metric $D$ above. In a compact invariant set $P\subset Y_X$ use any compatible metric. A flow chain with tolerance $\delta>0$ and minimum duration $R>0$ has points $p_0,\ldots,p_m$ in $P$, $m\ge1$, and times $s_i\ge R$ with $D_{s_i}p_i$ within $\delta$ of $p_{i+1}$. Internal chain transitivity for the flow requires such a chain for all ordered pairs of endpoints and all $\delta,R>0$. This condition is metric independent by compactness.

**Corollary.** A pair $(P,K)$ occurs precisely when $P$ is a nonempty compact subset of $Y_X$ invariant under all dilations and internally chain transitive for the flow, and $K$ is a nonempty compact connected family of invariant probabilities supported on $P$.

**Proof.** For a realized pair, the point limit set is compact and invariant by the profile classification. The forward trajectory $H_{\exp(-s)}=D_s H_1$ has compact closure in the ambient function space. Indeed bounded times give compact arcs and every sequence of times tending to infinity has a convergent subsequence of profiles. Its distance to $P$ tends to zero. Choose a compatible ambient metric. Given $R,\delta$, use uniform continuity of $(t,f)\mapsto D_t f$ over $[R,2R]$ times this compact closure. Take sufficiently late visits close to the prescribed endpoints separated by at least $R$. Divide the elapsed time into equal parts in $[R,2R]$, using the integer part of the duration divided by $R$ as their count. Replace the subdivision points by nearby points of $P$, using the prescribed endpoints. The replacement distances can be made less than $\delta/2$ and small enough that each flowed point moves by less than $\delta/2$ under replacement. This gives the required chain. The law conditions follow as before.

Conversely use the suspension coordinates of *Endpoint profiles*, writing $[x,r]$ here with **normalized** phase $0\le r\le1$, representing elapsed time $r\rho(x)$. The only endpoint identification is $[x,1]=[\theta x,0]$. For invariant $P$, the set $Z=\{x:[x,0]\in P\}$ is compact and invariant in both shift directions and $P=Y_Z$, by flowing to the section and along complete roofs.

Fix $\epsilon>0$. There exists $\delta>0$ such that if $[x,r],[y,t]$ in $P$ are within $\delta$, with $r,t\in[0,1)$, then
$$
 d(\theta^j x,y)<\epsilon\quad\text{for some }j\in\{-1,0,1\}. \tag{3}
$$
Otherwise extract convergent representatives of violating pairs in $Z\times[0,1]$ at distances tending to zero in the quotient. Their limiting representatives give the same profile, hence agree or are the two descriptions at a seam. Either case contradicts violation by continuity.

Take a flow chain between phase-zero points with this tolerance and minimum duration $3\max_X\rho$. Each flight from a half-open representative with base $x$ crosses $m\ge2$ roofs, ending with base $\theta^m x$. For the next chain point with base $y$, (3) gives $d(\theta^{m+j}x,y)<\epsilon$ with $m+j\ge1$. Follow the exact base orbit for $m+j-1$ steps, then step to $y$. All points lie in $Z$. Concatenation proves internal chain transitivity of $Z$, so the theorem applies. $\square$

# Profiles missed by every invariant law

Suppose $M\ge129$. Denote 128 and 129 by 0 and 1 in this section. Let $Z$ consist of the two constant sequences and all bilateral sequences with exactly one change of symbol, in either direction. This is compact since two changes can be detected in a finite window. It is shift invariant. A change between sites $j-1$ and $j$ moves to sites $j-2$ and $j-1$ under the shift. Thus each nonconstant point tends to one constant in forward time and the other in backward time.

To travel by a chain from one constant to the other, jump to a corresponding change arbitrarily far to the right, shift exactly until the change is far to the left and jump to the other constant. Both errors can be made arbitrarily small. From any nonconstant starting point one may first follow the forward orbit and jump to its limiting constant. To arrive at a nonconstant destination one may jump from its backward limiting constant to a sufficiently early preimage and follow exact steps. These paths prove internal chain transitivity. Yet no forward orbit is dense. The two open cylinders specified at sites $-1,0$ by 01 and 10 have no forward connection in $Z$, so this system is not topologically transitive.

Every nonconstant point is an isolated singleton with infinitely many distinct translates. Invariance gives each singleton zero mass, and there are only countably many. Thus every invariant law on $Z$ is a mixture of the two constant point masses. By the law correspondence every invariant profile law on $Y_Z$ is carried by the two corresponding periodic circles. Their union is closed. Every other profile therefore has a relative open neighborhood of zero mass under **every** such law. The theorem permits all of $Y_Z$ as the point limit set even with a prescribed single circle law as the sole sampling limit.

For an explicit ambient realization of that last choice, concatenate $0^{k^2}1^k$ for $k=1,2,\ldots$. Gaps between successive changes tend to infinity, both orientations occur infinitely often, and centering at any fixed displacement from the respective changes realizes every nonconstant point of $Z$. Deep interiors realize both constants. No other limit is possible. Through $k$ blocks there are $O(k^2)$ ones among order $k^3$ symbols, and the next partial block adds at most $k+1$ ones. Every fixed window therefore has limiting frequency one of being all zero, so sampling converges to the zero-symbol circle law. In contrast, a sequence constrained to be the positive tail of an element of $Z$ is eventually constant and cannot realize the prescribed point set.

**Forbidden case.** Keep only the constants and changes from 0 to 1. This is still compact and invariant, and its suspension admits invariant laws. In this set a point with symbol 1 at coordinate zero has symbol 1 also at coordinate one. With tolerance less than $1/3$ every chain starting at constant 1 thus keeps symbol 1 at zero, since a mismatch there costs at least $1/3$. Constant 0 is unreachable. No ambient sequence realizes this entire set of bilateral limits.

# Verification and scope

With assertions enabled run in the proof directory.

    python3 verify_joint_profile_limits.py | diff - joint-profile-limits-checks.txt

The script represents a binary change exactly by its left and right symbols and the first index of the right symbol. Outside a symmetric window containing both changes, each remaining metric tail is a geometric series. At six tolerances it verifies closed chains using both orientations and checks that the nearest omitted changes are close to constants. More distant changes are closer still. The constant parts of each chain divide their time in the ratio three to one. The script checks (1) for five stages and the scalar version of (2) at all 1,369,168 cuts using $f(x)=x_{-1}+x_0-1$ in binary notation with target mean $-1/2$. It checks central windows of the traced periodic repetitions of each chain, then tests the two example languages through radius eight. These are finite checks of the estimates. The proofs treat arbitrary tolerances, all continuous tests and infinite sequences.

The conclusions concern the bounded independent contact model only. They imply no extension to unbounded weights or realization on the original mesh. In the scalar phase problem at $\tau=p$, $\beta=0$ retain the bounds of *Global phase multiplicity and nested scales*. Full spectrum for the square and the number of exceptional exponents in a mesh window are separate questions. We assign no aspect or arithmetic type to the actual optimizers and assume no equidistribution on an admissible block orbit.

The arithmetic interpretation has a separate gauge on shifts. Retain the assumptions of *Generic law*, Section 6, including irrational $\sigma$, fixed positive $s$ and lower height $h$ in that setting, divergence at every positive cutoff and summability for the grouped peaks above $h/2$. For a prescribed first sequence, suppression means finite Hausdorff measure in the shift gauge on some open arc of fixed second shifts at the specified exact limsup height. By *Exact supremum of suppressed interval widths*, the supremal normalized width $\ln(H/h)/p$ obtainable by choosing the first sequence equals the minimum of the scalar phase width over the nonempty compact divergent phase set. Write $\mathcal M(r,p)$ for the set of maximizing phases. Each nonempty compact subset of $\mathcal M(r,p)$ thus gives the scalar maximum. In particular either extreme singleton and the pair are possible abstract phase sets at any exceptional exponent. For the pure power gauge the continued fraction examples of *Generic law* allow each such finite prescription separately at fixed exponent, with arbitrarily rapid denominator growth.

Under the divergence test almost every sequence of independent uniform first shifts has no suppressed height by *Exact positive heights*. Infinite measure on every open arc does not imply membership of any particular second shift. By *Dual sums* the original recursion uses the pair of zero shifts. Neither the abstract examples nor the result on independent first shifts classifies that pair.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ above are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
