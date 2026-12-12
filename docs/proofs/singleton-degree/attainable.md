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
