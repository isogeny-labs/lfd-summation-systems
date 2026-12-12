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
