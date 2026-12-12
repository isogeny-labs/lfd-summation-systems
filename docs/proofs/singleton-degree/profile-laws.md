We sample the magnification of one deterministically tuned function for a time chosen uniformly in a growing logarithmic interval. This time variable is local to the independent contact model. It is separate from the outer-scale sampling in the original recursion.

# From magnification time to the shift

Use the hypotheses and notation of *Endpoint profiles and the shift suspension*. In particular $w_j\in[128,M]$ for $j\ge1$, $M<\infty$, and $\bar w$ is any extension in $X=[128,M]^{\mathbb Z}$. Put
$$
 W_n=\theta^n\bar w,\qquad S_n=\log(1/p_n),\qquad
 \ell_n=S_{n+1}-S_n,\qquad S_0=0 .
$$
Both $\ell_n$ and the continuous roof $\rho(W)$ lie between $a=15\log 2$ and $b=\log(3M^2)$. Let $\Psi(W,u)=D_u\Phi(W)$, using the entire alphabet. By the same derivative recovery proof, the suspension over $X$ embeds homeomorphically in $C^1_{\rm loc}([0,\infty))$. Denote its compact image by $Y$.

For $T>0$ and integers $N\ge1$ define probability measures
$$
 \lambda_T=\frac1T\int_0^T\delta_{H_{\exp(-s)}}\,ds,\qquad
 \nu_N=\frac1N\sum_{n=0}^{N-1}\delta_{W_n}.
$$
For any probability $\nu$ on $X$ define the measure $\mathcal L\nu$ on $Y$ by
$$
 (\mathcal L\nu)(f)=
 \frac{\int_X K_f(W)\,d\nu(W)}{\int_X\rho(W)\,d\nu(W)},
 \qquad K_f(W)=\int_0^{\rho(W)} f(\Psi(W,u))\,du . \tag{1}
$$
This samples $W$ with probability proportional to its roof length relative to $\nu$, then samples uniformly within that roof. For continuous $f$ on $Y$, $K_f$ is continuous by writing $u=z\rho(W)$ for $0\le z\le1$. The denominator is at least $a$, so the map is weakly continuous.

**Lemma.** Let $S_N\le T<S_{N+1}$. As $T\to\infty$, the difference $\lambda_T(f)-(\mathcal L\nu_N)(f)$ tends to zero for every bounded continuous test function on the ambient function space. Every cluster law of $\lambda_T$ is therefore $\mathcal L\nu$ for a cluster law $\nu$ of $\nu_N$, and every such law occurs.

**Proof.** The translated convergence theorem implies
$$
 \ell_n-\rho(W_n)\to0,\qquad
 \sup_{0\le u\le b}
 |f(D_uH_{p_n})-f(\Psi(W_n,u))|\to0.
$$
If either failed, take a subsequence of offending centers on which $W_n$ and any offending phases converge by compactness. The theorem gives $H_{p_n}\to\Phi(\lim W_n)$ and convergence of the lengths to the limiting roof. Joint continuity of dilation then contradicts the failure. This argument compares individual intervals at their own starting times and needs no bound on the accumulated discrepancy of the clocks.

Integrate the second estimate over the common part of the two intervals. Their unmatched part costs at most $\|f\|_\infty|\ell_n-\rho(W_n)|$. Since $H_{\exp(-S_n-u)}=D_u H_{p_n}$, averaging the errors gives
$$
 \frac1N\int_0^T f(H_{\exp(-s)})\,ds=\nu_N(K_f)+o(1),
 \qquad T/N=\nu_N(\rho)+o(1).
$$
The final incomplete interval costs at most $b\|f\|_\infty/N$ in the first estimate and $b/N$ in the second. Division proves the comparison. The probability measures on $X$ are weakly sequentially compact. Extracting along the associated indices $N$ proves one inclusion for cluster laws. Taking $T=S_N$ along any realizing subsequence proves the other. Each limiting base law is shift invariant by telescoping continuous test functions and supported on the bilateral limit set $\Omega$, since the distance of $W_n$ to $\Omega$ goes to zero in any compatible metric. $\square$

# Recovery, invariance and ergodicity

**Theorem.** Formula (1) is a homeomorphism from the probabilities on $X$ onto its image. It restricts to a homeomorphism from the shift invariant probabilities onto all probabilities on $Y$ invariant under every $D_s$. It preserves and reflects ergodicity on these invariant laws, and preserves and reflects mutual singularity. The same statements hold over any closed shift invariant subset with its restricted suspension.

**Proof.** Use half-open coordinates $0\le u<\rho(W)$ throughout. They are Borel coordinates since their domain is an increasing union of compact sets $u\le\rho(W)-1/k$ on which $\Psi$ is a homeomorphism onto its image. Fix $h=a/2$. For every Borel set $E\subset X$,
$$
 \nu(E)=\frac{(\mathcal L\nu)(E\times[0,h))}
                  {(\mathcal L\nu)(X\times[0,h))}. \tag{2}
$$
Here and below coordinate sets denote their images in $Y$. This proves injectivity. The inverse is continuous by compactness of the probabilities on $X$ and the Hausdorff property of the target.

Let $\mu$ be flow invariant and set $\eta(E)=\mu(E\times[0,h))/h$. On the bottom layer the restriction is exactly $\eta(dW)\,du$. Indeed for each $E$, equal length subintervals related by translations inside this layer have equal mass. Partition into equal half-open pieces, then approximate arbitrary lengths by rational multiples of $h$. These rectangles determine the measure. Translate each layer $jh\le u<(j+1)h$, truncated by $u<\rho(W)$, back by $jh$. No boundary is crossed, so the product description extends to the entire half-open domain. In particular $\eta(\rho)=1$.

The top strip over $E$, given by $\rho(W)-h\le u<\rho(W)$, moves bijectively in time $h$ to the bottom strip over $\theta E$. Thus $\eta(E)=\eta(\theta E)$ and $\mu=\mathcal L(\eta/\eta(X))$. Conversely if $\nu$ is invariant, translation by any time $0<s<h$ preserves (1). The portion below $\rho(W)-s$ translates within each fiber, and the top strip maps to a bottom strip by shifting the base and preserving vertical length. Iteration and inversion give all times.

For a mixture of two base laws, (1) weights the two image laws in proportion to the original coefficients multiplied by their respective mean roofs. Every interior mixture on the image segment is obtained by dividing the new coefficients by those means and normalizing. Hence extreme invariant probabilities correspond. Extremality is equivalent to ergodicity here, using invariance modulo null sets for each group element. Indeed a nontrivial invariant event splits the measure by conditioning. Conversely a nontrivial splitting gives a nonconstant Radon–Nikodym density of a component with respect to the original measure, invariant almost everywhere for each group element. A suitable level set gives the event.

Disjoint sets of full base measure lift to disjoint sets of full suspended measure. Conversely, if an event has suspended probabilities one and zero, its fractional length in the bottom layer is a Borel function of $W$ equal to one and zero almost surely for the respective base laws. This separates the latter. In particular distinct ergodic flow laws are mutually singular. For example, the density of the first law with respect to the sum is invariant and therefore constant almost surely for each law. Equal constants would imply identical laws, so distinct laws have disjoint level sets of full measure. $\square$

**Consequences.** Logarithmic sampling converges exactly when $\nu_N$ converges, by the lemma, compactness and injectivity. Equivalently, for every finite window the averages of every continuous test of that window converge. Continuous functions of finitely many coordinates are uniformly dense by Stone–Weierstrass. On a finite alphabet this amounts to convergence of all finite word frequencies. The arbitrary left extension affects at most finitely many terms for each window. All limiting laws are invariant and supported over $\Omega$, though they need not give positive mass to every open subset there. Invariance alone need not suffice for a law to occur for a particular sequence.

# Precisely which families occur

**Theorem.** As $w$ varies in the full one-sided alphabet, the possible cluster sets of $\lambda_T$ are precisely the nonempty compact connected sets of invariant probabilities on $Y$. Every such set occurs even with $\Omega=X$.

**Proof of necessity.** Choose a countable dense sequence $f_j$ in the unit ball of real continuous functions on $X$, with each $f_j$ depending on coordinates $[-j,j]$ only. One may enumerate a dense collection of continuous finite-window tests, placing each at a sufficiently large index and filling unused indices with zero. Metrize weak convergence by
$$
 d(\mu,\nu)=\sum_{j\ge1}2^{-j}|\mu(f_j)-\nu(f_j)|.
$$
It is bounded by two, and distances between mixtures with matching coefficients are bounded by the same mixture of distances. By compactness the cluster set of $\nu_N$ is nonempty and compact. It is connected since $d(\nu_{N+1},\nu_N)\le 2/(N+1)$. Indeed, if it split into disjoint nonempty compact sets, eventually all terms would lie in two separated neighborhoods of them, visiting both infinitely often but unable to cross. Apply the lemma and (1).

**Preparing finite words.** For every invariant law $\xi$ on $X$ and $\epsilon>0$, a periodic word has orbit measure within $\epsilon$ of $\xi$. Here are details allowing a continuous alphabet. Take $J$ with $2^{1-J}<\epsilon/3$ and $L>12J/\epsilon$, increasing $L$ also to exceed $2J$. For the first $J$ tests form the continuous vector of their averages over shifts $0,\ldots,L-1$. Its $\xi$ integral is the vector of their $\xi$ means. Approximate this integral within $\epsilon/3$ in maximum norm by an equally weighted finite list of vector values. For instance, partition the bounded range into small cubes, select a preimage in each occupied cube and approximate the masses by rational probabilities with a common denominator, using repetitions. Concatenate positions $0,\ldots,L-1$ of these selected sequences and repeat cyclically. Only $2J$ positions per piece can have altered windows, costing at most $4J/L$ per test. Adding the tail proves the assertion.

A prefix of length $m$ from repetitions of a word of length $l$ with periodic law $\pi$, placed anywhere in arbitrary surroundings, satisfies
$$
 \sum_{j\ge1}2^{-j}
 \left|\sum_{i=1}^m f_j(W_{n+i})-m\pi(f_j)\right|
 \le 2l+8 .\tag{3}
$$
Here the prefix occupies positions $n+1,\ldots,n+m$. Whole periods in the ideal periodic continuation have zero discrepancy and the remainder costs at most $2l$. At most $2j$ windows per test can differ at the two outer ends, costing $\sum_j 4j2^{-j}=8$. In particular there is no cost proportional to the number of repetitions.

**Construction.** Pull the desired family back by (2) to a compact connected set $K$ of invariant base laws. Choose $\xi_k\in K$ with successive distances tending to zero and cluster set exactly $K$. To do this, visit every point of a finite $1/r$-net at round $r$, joining the current point to each destination by a finite chain of steps shorter than $1/r$ in $K$. The equivalence classes of reachability by such chains are open and have open complements, hence form a single class. Repeat a destination if necessary to ensure at least one entry per round. This uses no path connectedness.

For each $k\ge1$ prepare a word of length $l_k$ with periodic law $\pi_k$ satisfying $d(\pi_k,\xi_k)<1/k$. Also prepare a word $B_k$ of length $b_k$ by concatenating every word of length $2k+1$ from a finite $1/k$-net of the alphabet. All this preparation is independent of the repetition counts. Starting at $N_0=0$, append $B_k$ and then a positive integer number of repetitions of the periodic word. Choose the least such number for which the new total $N_k$ satisfies
$$
 \begin{aligned}
 N_k&\ge k(2N_{k-1}+2b_k+2l_k+8),\\
 N_k&\ge (k+1)(2b_{k+1}+2l_{k+1}+8).
 \end{aligned}\tag{4}
$$
Every bilateral sequence is approached by centering at appropriate subwords inside $B_k$, proving $\Omega=X$.

Use $\widehat\nu_N=N^{-1}\sum_{n=1}^N\delta_{W_n}$, within $2/N$ of $\nu_N$. At $N=N_{k-1}+m$ in stage $k$, compare with
$$
 \frac{N_{k-1}}N\widehat\nu_{N_{k-1}}+\frac mN\xi_k
$$
with a zero coefficient term omitted. The distance is at most
$$
 \frac{2b_k+2l_k+8}{N}+\frac m{kN}.\tag{5}
$$
Use the trivial bound two per inserted symbol, then (3) on the remaining prefix and the error in $\pi_k$. This includes cuts inside $B_k$. At the end of the stage the old term costs at most $2N_{k-1}/N_k$ more in comparison with $\xi_k$, so (4) gives $d(\widehat\nu_{N_k},\xi_k)\le2/k$. At every intermediate index for $k\ge2$, (5) is at most $2/k$ by the preceding stage's second inequality. The mixture itself lies within $2/(k-1)+d(\xi_{k-1},\xi_k)$ of $\xi_k$. Hence the distance to $K$ vanishes throughout and all of $K$ occurs along stage ends. The lemma transfers both assertions to logarithmic time, including cuts inside roofs. $\square$
