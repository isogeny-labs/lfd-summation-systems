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
