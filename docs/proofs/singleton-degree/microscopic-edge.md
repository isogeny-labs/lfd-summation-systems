# A single mean near the upper endpoint

Use the original recursion with $b=2,4$, a fixed admissible $\lambda_0>0$ and $\Lambda=\lambda_0 b^N$. Write $U$ for a scale sampled with density $1/(u\ln b)$ on $[1,b]$. The random variable is $F_b(\Lambda U)$ of *Distribution*, with the field limit taken first. Write $(q_*,x_*)$ for the unique optimizer of *Maximizer*, $C_*=G(q_*,x_*)$, $\rho_*=2q_*>1$, and $I(r)=1-r+r\ln r$. Set $i_*=7$ for $b=2$ and $i_*=4$ for $b=4$. Then $B=b^{i_*}$ satisfies $1<u_*=B I(\rho_*)<b$ by *Distribution*.

**Localization lemma.** Fix sufficiently small open intervals $J,K$ about $q_*,x_*$ respectively. For some $\epsilon>0$, all sufficiently large $N$ and all $z>C_*-\epsilon$,
$$
 \Pr(F_b(\Lambda U)>z)
 =\frac1{\Lambda\ln b}
 \sum_{m:\ q_m\in J}\int_K
 \mathbf1_{\{G_m(q_m,x)>z\}}\frac{dx}{x u_m(x)} .
 \tag{1}
$$
Here $\lambda=B\Lambda$, $q_m=m/(2\lambda)$, $\pi_j=e^{-\lambda}\lambda^j/j!$, $s_m=\sum_{j=0}^m 2^j\pi_j$ and
$$
 u_m(x)=\frac{\ln x+m\ln2-\ln s_m}{\Lambda}.
$$
The finite breakpoint loss $G_m$ throughout this formula has a strictly partial sixth replacement group.

**Proof.** The breakpoint representation in *Recursion* allows all admissible means, including zero. On any sequence of breakpoints with $N\to\infty$, $1\le u\le b$ and loss tending to $C_*$, the escape bounds in *Large Pool* and uniqueness in *Maximizer* force the mean $\lambda'$ to diverge, the cutoff $m$ to be finite eventually, $m/(2\lambda')\to q_*$ and $e^{\Lambda u}s_m(\lambda')/2^m\to x_*$. Stirling's formula gives $\Lambda u/\lambda'\to I(\rho_*)$. Since $\lambda'/\Lambda$ is an integer power of $b$ and $u_*$ is strictly interior, this ratio must equal $B$ eventually. The adjustable upper bound gives limsup at most $C_*$ uniformly as $N\to\infty$. Thus a fixed positive gap excludes every breakpoint outside the stated mean and rectangle, by contradiction with a sequence of vanishing gaps. Shrink the rectangle initially so its closure lies within the strict sixth group region. Uniform persistence is proved in *Maximizer*.

Conversely for $q_m\in J$ and $x\in K$, Stirling's formula and $s_m/(2^m\pi_m)=(1-q_m)^{-1}+O(1/m)$ give
$$
 u_m(x)=B I(2q_m)+O(\ln\Lambda/\Lambda)
$$
uniformly. These scales lie in $(1,b)$ for small enough $J$. To see that distinct cutoffs use disjoint scale intervals, write $x_m(u)=e^{\Lambda u}s_m/2^m$. Then
$$
 \frac{x_{m+1}(u)}{x_m(u)}
 =\frac12+\frac{\lambda}{m+1}\frac{2^m\pi_m}{s_m}
 =\frac1{2q_m}+O(1/m).
$$
Take $1/\rho_*<r<1$ and shrink $J$ so the ratio is uniformly below $r$ for large $N$. Choose $K$ with $r\sup K<\inf K$. The indices with $q_m\in J$ are consecutive, so no two of them can have $x_m(u)\in K$ simultaneously. Now a strict exceedance of the supremum threshold means that at least one breakpoint exceeds it. The disjoint intervals let us add their probabilities, and $du_m/dx=1/(\Lambda x)$ gives (1). $\square$
