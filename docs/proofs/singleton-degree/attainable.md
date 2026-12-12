# Attainable critical profiles and worst-case gaps

## Optimizing the limiting allocation

Fix $\beta>0$ and $w_0\in\mathbb R$. Use the notation of *Critical*, with $p=1-\Phi(w_0)$, $A=\sqrt2\varphi(w_0)$ and $r=p/A$. First allow all finite parameters $\lambda\ge0$ and $\theta\in\mathbb R$, before imposing the field and nesting constraints. Put
$$
 M=\sup_{\lambda,\theta}\Gamma(\lambda,\theta),\qquad
 g_\beta(x)=
 \begin{cases}
 x/(e\beta),&0\le x\le\beta,\\
 \exp(-\beta/x),&x\ge\beta.
 \end{cases}
$$

**Proposition.** The supremum is attained, and adjoining the escaping limit zero gives exactly the interval $[0,M]$. Moreover,
$$
 A\exp(-\beta/r)\le M\le A g_\beta(r).
$$
For $\beta\le r$ the bounds coincide. For $\beta>r$ the upper inequality is strict.

**Proof.** Choose $\lambda=0$ and $h_0=2^\theta=1/r$. Then the unrestricted capacity of group zero is exactly $p$ and there are no lower groups of positive capacity. Hence the gap equals $A\exp(-\beta/r)>0$. Continuity and decay at infinity from *Critical* imply attainment on a compact rectangle. The parameter domain is connected and the infimum is zero by decay, giving the interval statement.

For the upper bound take an unrestricted maximizing allocation $y$. Its value is at most $A$ since $h_jy_j\le A\pi_j$. Define a random variable $X$ by placing mass $h_jy_j/A$ at $1/h_j$ and the remaining mass at zero. Then $\mathbb EX=\sum_jy_j/A\le r$. Retaining $(1-\exp(-\beta h_j))y_j$ gives a feasible pooled allocation. Thus, setting $f(0)=0$ and $f(x)=\exp(-\beta/x)$ for $x>0$, we have
$$
 \Gamma/A\le\mathbb E f(X)\le\mathbb E g_\beta(X)
 \le g_\beta(\mathbb EX)\le g_\beta(r).
$$
Indeed $f(x)/x$ has its unique maximum at $\beta$, giving the linear majorant through the origin with equality at $\beta$. The slopes agree there and $f''(x)=\beta f(x)(\beta-2x)/x^4<0$ above it. This proves concavity and monotonicity as used in the display.

Suppose $\beta>r$ and equality holds at some maximizing parameter pair. Since $f(x)\le x/(e\beta)$, equality forces $\sum_j y_j=p$ and $1/h_j=\beta$ at every used group. Group zero always receives positive budget because it has positive capacity and strictly greatest reward. Thus $h_0=1/\beta$ and $y_0=p$. If $C_0>p$, the retained allocation leaves both unused budget and unused pooled capacity at group zero. If $C_0=p$ and $\lambda>0$, the unused budget can instead buy positive reward in group one. Either improvement contradicts equality. The remaining case $C_0=p$ and $\lambda=0$ forces $p=A\beta$, contrary to $\beta>r$. Attainment now gives strictness for the supremum. $\square$

# Two versions of the tower

The exact degree recursion in *Masks* matters. We give results both for that recursion and for sparse extensions with the same incidence construction, allowing larger local digits. Both start from a finite seed containing the prescribed solution orbit and a field containing the coefficients. The tower in each case consists of actual nested fields and spaces. No density of admissible field degrees among the integers is assumed.

Use the model of *Critical* for an ordinary binary curve over $\mathbb F_{2^f}$, with one setting specified before independent completions of the common seed. Write $d_B$ for the least total variation distance to the reference product law from $L$ distinct indices of the $B$ lists, and $d_*$ for the unrestricted optimum with $L$ observations. Put
$$
 X_k=\sqrt k(d_B-d_*),\quad
 \lambda_k=k\operatorname{Var}R_1,\quad
 \theta_k=\operatorname{center}_{b}
  (\ell+\tfrac12\log_2 k-kc_0),
$$
where $R_1$ is the one-shift information remainder of *Critical*, $\ell=\log_2 L$, $b=2a+1$, $c_0=(\log_2 e)/2$, and centering takes values in $[-b/2,b/2)$. Let $\tau\in\{0,1\}$ be the trace class, $\nu=1+\tau$ and $\delta=1+2\tau$. Define
$$
 \mathcal L_\tau=\{0\}\cup
 \left\{\frac{58\nu}{3}\,2^{384-\delta-\nu j}:j\in\mathbb Z\right\}.
 \tag{1}
$$

**Theorem.** Fix the class, $B/\sqrt k\to\beta$ and the standardized information offset $w\to w_0$ as above. Require $k\sim n/a$, $a\to\infty$, $a\le\lfloor n^{0.03}\rfloor$ and $d=o(a)$.

* For the exact *Masks* recursion the attainable finite pairs are precisely $\mathcal L_\tau\times\mathbb R$. The attainable limits of $X_k$ in mean absolute error form $[0,M_\tau]$, where $M_\tau$ is the maximum of $\Gamma$ on this restricted domain.
* For the adjustable construction below the attainable finite pairs are precisely $[0,\infty)\times\mathbb R$. Thus the attainable limits over towers allowing this construction form $[0,M]$. The proposition bounds both maxima, gives their common exact value for $\beta\le r$, and gives a strict upper bound for $\beta>r$.
* In either version every nonempty closed subset of the respective interval occurs as the entire set of subsequential limits in mean absolute error on a single nested tower. All constructions use $d=0$ and preserve the degree and orbit conclusions for each sibling.

These are existence statements with choices of the settings. The second statement permits changing the degree recursion. It cannot establish arbitrary positive $\lambda$ for a tower following the first recursion.

## A permissible range of extension degrees

Let $t$ be the previous field degree, eventually even and divisible by $f$. Denote the local digit length by $m_0$ and the block width by $W$, to distinguish them from the ambient half-degree and standardized offset. Use
$$
 \begin{aligned}
 D&=2^u,& Q_0&=2^{128+u},&
 P&=Q_0^3+Q_0^2+Q_0+1,\\
 W&=2t\left\lceil 8m_0/(2t)\right\rceil,&
 n&=WP .
 \end{aligned}
$$
The original recursion has $u=t$, $m_0=40+7(u+1)$ and hence $W=58t$ for $t\ge188$. In the adjustable version take $u=t^2$ and allow any integer
$$
 40+7(u+1)\le m_0\le 33u .
$$
In both versions $8m_0\le W<9m_0$, $2t\mid n$ and $n\asymp D^3\log D$. In particular the previous field embeds with even relative degree. In the adjustable version $W/u$ can approximate any given number in $[64,256]$ with error $O(1/t)$ by taking $m_0$ nearest to that number times $u/8$.

Here are the checks needed to apply the preceding proofs with the enlarged digits.

1. In *Cube Root*, Sections 2–3, $S=2^{12+3(u+1)}$ is unchanged for cap $D$. The local $q_0=2^{m_0}$ still satisfies $q_0\ge256DS$, $q_0\ge4S^2$. With $B_i=(q_0/S-64i)q_0^{i-1}$ the bounds $q_0^i/(2S)\le B_i\le q_0^i/S$ and $B_1\ge S$ follow. The projection and absorption estimates there use these inequalities and geometric sums in $q_0$, with $1/(S q_0)+1/(2S)\le1/S-64D/q_0$. The relative height error remains $32/S$. In the endpoint lemma the only growing error factor satisfies $832m_0D/S=o(1)$, since $m_0=O(u)$. Hence the same $2m_0$ endpoint margin holds.
2. With radius $R=4m_0D$ we still have $n>4D(6R+3)$. The cut, penalty filtration and neighboring conflicts of *Cube Root* use the same width interval, at most $3D$ erased blocks and the same $P$ for this cap. The incidence dimension is at most
$$
 W\left(1+2\cdot4^{128+u}+4(29/4)^{128+u}\right)=O(n^{24/25})
$$
by *Many* and $(29/4)^{25}<2^{72}$. The coefficient argument of *Translates* works over the new field. It requires the coefficients to be fixed by the full cyclic Frobenius power, with no requirement that $u$ be the preceding field degree.
3. In *Masks*, Section 2, the previous dimension is at most $t$, the scalar conditions number $O((a+1)n^{24/25})=O(n^{0.99})$ and the directness and orbit exclusions number $2^{O(t+n^{24/25})}$. Thus a common seed of dimension $O(n^{24/25})$ exists with the same annihilation conditions. Also $2(a+1)+1\le D$ eventually. Subsequent completion and sampling estimates use the seed properties, field size and mask bounds. The choice of $u$ introduces no further restriction on them.

## Which variances occur?

By *Periodic*, (6), for either class
$$
 \operatorname{Var}R_1\sim 2^{-\nu a-\delta}.
$$
As $k\sim n/a$, this gives
$$
 \lambda_k\sim \frac{W}{a}\,2^{384+3u-\nu a-\delta}. \tag{2}
$$
If $\lambda_k$ tends to a finite strictly positive limit, taking logarithms gives $\nu a+\log_2 a=3u+\log_2 u+O(1)$. Comparison at $a=3u/\nu$ and monotonicity with slope at least one show that
$$
 a=3u/\nu+j,\qquad j=O(1).
$$
Eventually $u$ is even, so $j$ is an integer. For the original recursion any constant-$j$ subsequence gives exactly the corresponding value of (1). Conversely any fixed $j$ gives that limit. For the adjustable recursion choose $j$ so
$$
 \lambda=(\nu/3)\,\xi\,2^{384-\delta-\nu j},
 \qquad 64\le\xi\le256.
$$
This covers every positive number since $2^\nu\le4$. Take $W/u\to\xi$ as just proved. For $\lambda=0$ in either version take $a=4u$. All these choices have $a\asymp u\asymp\log n$, hence obey the required upper bound. It remains to arrange $k$, the phase and the offset simultaneously.

# Tuning a phase with fixed mask length

The construction of *Rounding* chose $a$ along a suitable irrational rotation. The variance constraint here can fix $a$ outright. We give a quantitative substitute that works for every sufficiently large $b$.

**Lemma.** The largest circular gap $g_b$ of the points
$$
 \{j b/c_0\bmod 1:1\le j\le b^{18}\}
$$
tends to zero as $b\to\infty$ through integers.

**Proof.** Write $\|x\|$ for distance to the nearest integer. We first show that $\|q\ln2\|\ge q^{-16}$ for all sufficiently large positive integers $q$. For a positive integer $m$ let $L_m=\operatorname{lcm}(1,\ldots,m)$ and
$$
 I_m=\int_0^1 \left(\frac{x(1-x)}{1+x}\right)^m\frac{dx}{1+x}.
$$
Then $L_m I_m=C_m\ln2+E_m$ with $C_m,E_m$ integers and $|C_m|\le L_m 6^m$. In fact, putting $y=1+x$, expand $(y-1)^m(2-y)^m/y^{m+1}$. The numerator has coefficient absolute sum at most $6^m$. Its coefficient of $y^{m-j}$ for $1\le j\le m$ is divisible by $2^j$ from the second factor. This cancels the power of two in integrating $y^{-1-j}$ from one to two. The remaining denominators apart from the logarithm divide $L_m$.

Restricting to $[1/4,1/2]$ for the lower bound and maximizing the integrand factor for the upper bound gives
$$
 8^{-m}/6\le I_m\le (3-2\sqrt2)^m .
$$
By the prime number theorem in the form $\ln L_m\sim m$, eventually $L_m\le3^m$. Set $m=\lceil3\ln q\rceil$. Then $0<qL_m I_m<1/2$ for large $q$, since $1+3\ln(3(3-2\sqrt2))<0$. For $z$ the nearest integer to $q\ln2$, the integer $C_m z+qE_m$ lies at distance at least $qL_m I_m$ from $qL_m I_m$. Consequently
$$
 18^m\|q\ln2\|\ge qL_m I_m\ge q8^{-m}/6,
$$
which gives the claimed weak exponent since $1-3\ln144>-16$.

For any fixed positive integer $l$, $\|lb/c_0\|=\|2lb\ln2\|\ge (2lb)^{-16}$ eventually. The geometric sum at frequency $l$, divided by $b^{18}$, is therefore $O_l(b^{-2})$. Weyl's criterion for these finite arrays gives convergence of their empirical measures to uniform measure on the circle. Equivalently, test trigonometric polynomials first and use uniform approximation for continuous functions. Every interval of a fixed finite equal partition eventually receives a point, proving the gap claim. $\square$
