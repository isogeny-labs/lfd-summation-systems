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
