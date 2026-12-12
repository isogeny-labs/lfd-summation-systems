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
