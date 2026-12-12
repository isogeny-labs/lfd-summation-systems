# A finite formula for the derivative modulus

Use the corrected function $T_b$ from *Corners*, with interior derivatives at the endpoints. Write $g_b=T_b'$ and
$$
 \nu_b(\delta)=\sup_{\substack{x,y\in[L_b,C_*]\\|x-y|\le\delta}} |g_b(x)-g_b(y)|.
$$
For a center $c$ and an available sign $\sigma\in\{-1,1\}$ let $D_{b,\sigma}(c)$ be the coefficient of $t^{3/2}$ in $f_b(c+\sigma t)$ for $t\downarrow0$. Define
$$
 a_{b,\sigma}(c)=\tfrac32\sigma D_{b,\sigma}(c)
$$
and assign zero for an unavailable side. Let $S_b'$ be the set where at least one of these two numbers is nonzero.

**Proposition.** The set $S_b'$ is finite. The function
$$
 g_b(z)-\sum_{c\in S_b'}\left(a_{b,-}(c)\sqrt{(c-z)_+}
                  +a_{b,+}(c)\sqrt{(z-c)_+}\right)
 \tag{1}
$$
is Lipschitz on the closed support. Define
$$
 K(A,B)=
 \begin{cases}
 \sqrt{A^2+B^2}, & AB<0,\\
 \max(|A|,|B|), & AB\ge0.
 \end{cases}
$$
Then
$$
 \nu_b(\delta)=\sqrt\delta\max_{c\in S_b'}K(a_{b,-}(c),a_{b,+}(c))+O(\delta).
 \tag{2}
$$

**Proof.** Finiteness follows from analyticity off a finite set in *Density*. On each side of any center, *Expansions* gives a convergent series in $\sqrt t$. The subtractions in *Corners* and *Expansions* do not affect its term of order three halves. After differentiation the constant term is the common derivative of *Corners*, and the coefficient of $\sqrt t$ is $a_{b,\sigma}(c)$. All higher terms have bounded first derivative in $t$ near zero by convergence. Subtractions based at other centers are locally analytic. Thus (1) is continuous and locally Lipschitz even across each center, hence globally Lipschitz by compactness.

For small enough $\delta$, any pair at distance at most $\delta$ is either in a fixed small neighborhood of a single center or bounded uniformly away from every center. Indeed take disjoint neighborhoods of a common radius and use half that radius as a buffer. The latter pairs contribute $O(\delta)$. In a single neighborhood only its two square roots matter up to a uniform $O(\delta)$ error. On one side the largest change of the singular term is the absolute coefficient times $\sqrt\delta$, attained by starting at the center. Across the center the absolute difference for distances $s,t$ on the left and right is
$$
 |A\sqrt s-B\sqrt t|,\qquad s,t\ge0,\quad s+t\le\delta .
$$
For equal signs or a zero coefficient this is bounded by the larger one-sided value. For opposite signs Cauchy–Schwarz gives the first line of $K$, attained at $s:t=A^2:B^2$ with $s+t=\delta$. These choices give matching lower bounds. An endpoint uses only its available side. This proves (2) provided the list is nonempty, which follows below. $\square$

## A certified competitor

At $c=z_c$ the right side is analytic. By (2) and (3) of *Higher-order terms of the sharp density modulus*, the left coefficients satisfy
$$
 132219698310.81<a_{4,-}(z_c)=-\tfrac{15}4 E'(0)<132219698310.87,
 \qquad a_{2,-}(z_c)=2a_{4,-}(z_c).
$$
These give lower bounds in (2). Deciding equality requires finding the other terms of order three halves, including any at centers with no leading square-root term.

# Classification and sharp constants

**Theorem.** There are eleven nonzero centers for ratio two and ten for ratio four. At each one just one side contributes. The following tables give the coefficients $a_{b,\sigma}$, with location errors below $10^{-12}$ and absolute coefficient errors below $20$ except for the ratio-two G65 entry of the first table, whose error is below $10000$. A dash denotes no contribution, including locations outside the support. The coefficients of order three halves in the original density are obtained by multiplying by $2\sigma/3$.

## The six tangencies

All contributions here are on the lower side. P$h$ denotes an exact fill after group $h$. G$hj$ denotes a tie of price $h$ at $x$ with price $j$ at $2qx$. The tangencies are precisely those retained in *Constants*.

| Tie | $c$ | $a_{2,-}$ | $a_{4,-}$ |
|:--|--:|--:|--:|
| P5 | 0.2173830929406 | 70319516567 | 35159758283 |
| P6 | 0.2174705905135 | 264439396622 | 132219698311 |
| P7 | 0.2172976716546 | 160559199 | 89221805 |
| P8 | 0.2170438653202 | — | 19116657 |
| G65 | 0.2172383354622 | 13233417197 | $-228274310$ |
| G75 | 0.2172329506978 | $-461222344$ | $-230611172$ |

## A switch at another level's peak

Each row specifies a transverse tie at rate $I(2q)$ and a vertical maximum of price $m$ at rate $2^k I(2q)$, at a common height $c$. Here $I(r)=1-r+r\ln r$. The sign column specifies the side of approach. The G65 row gives the only upper-side coefficient.

| Tie | $k$ | $m$ | $c$ | $\sigma$ | $a_{2,\sigma}$ | $a_{4,\sigma}$ |
|:--|--:|--:|--:|:--:|--:|--:|
| P5 | $-1$ | 5 | 0.217222148271 | $-$ | 440769368 | — |
| P5 | 1 | 7 | 0.217374035246 | $-$ | $-18809919339$ | — |
| G55 | 2 | 8 | 0.217016631326 | $-$ | — | $-643399203$ |
| P6 | $-2$ | 5 | 0.217059973681 | $-$ | — | 101780908 |
| P6 | $-1$ | 5 | 0.217361308145 | $-$ | 2911053167 | — |
| P6 | $-1$ | 6 | 0.217363130034 | $-$ | 886900565 | — |
| G65 | 1 | 7 | 0.217238174698 | $+$ | $-39970299281$ | — |
| P7 | $-2$ | 5 | 0.217131779864 | $-$ | — | 999877689 |
| G75 | $-1$ | 5 | 0.217213011293 | $-$ | $-2791914051$ | — |
| G86 | $-2$ | 5 | 0.216982784082 | $-$ | — | $-537102201$ |

## Exact maximizers

By (2) and the disjoint enclosures the limiting constants are $a_{b,-}(z_c)$, uniquely from P6 on the lower side. No straddling pair improves them. In fact for every sufficiently small $\delta>0$,
$$
 \nu_2(\delta)=2\nu_4(\delta)
 =2\big(g_4(z_c-\delta)-g_4(z_c)\big). \tag{3}
$$
The unordered maximizing pair is unique. Indeed (1) and the strict gap force every maximizing pair into any fixed neighborhood of $z_c$ as $\delta$ decreases to zero. By *Expansions*, on the left $g_b(z_c-t)$ is analytic in $\sqrt t$ with strictly positive linear coefficient in that variable. Thus $g_b$ is strictly decreasing and strictly concave in $z$ on a short left interval. Its negative derivative exceeds any fixed bound for the absolute derivative on a short right interval, where $g_b$ is analytic up to $z_c$. As in *Higher-order terms*, moving a left interval to end at the contact increases its drop, and shortening its left part to cross the contact loses more than the right part can gain. On the right alone the difference is $O(\delta)$. Finally all other square-root centers lie below $z_c$, and the linear corrections have constant derivatives here. Local density doubling and exact doubling of the removed leading term therefore give (3).
