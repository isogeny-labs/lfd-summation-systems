# Comparing the two trace class tail probabilities

We use the limiting laws $Y_b$ of *Distribution*, for $b=2,4$, with
$a=0.21688$, $I(r)=1-r+r\ln r$ and the same function $G$.
Write $p_b(z)=\Pr(Y_b>z)$.

## A coupling by parity

Take $U$ with density $1/(u\ln 2)$ on $[1,2]$, and independent uniform phases $V_i$ on the circle, independent of $U$. Use the clipped coordinates $P_i$ of *Distribution* for $b=2$, extending to all integer indices by the constant $a$ outside the finite range. Put
$$
 Z_e=\max_{i\equiv e\bmod 2}P_i(U,V_i),\qquad e=0,1.
$$
For an independent fair bit $J$, we can realize the two laws as
$$
 Y_2=\max(Z_0,Z_1),\qquad Y_4=Z_J .
$$
Indeed $2^J U$ has density $1/(u\ln4)$ on $[1,4]$. The rate for level $j$ there is $2^J U4^{-j}=U2^{-(2j-J)}$, with phase $V_{2j-J}$. Conditional on the new scale these phases are independent and uniform. This gives the required law even though the two group maxima share the original scale.

Consequently, for every real $z$,
$$
 p_4(z)\le p_2(z)\le 2p_4(z),\qquad
 2p_4(z)-p_2(z)=\Pr(Z_0>z,\ Z_1>z). \tag{1}
$$

## The exact interval of doubling

Define $g(r)=\sup_{x>0} G(r/2,x)$. Then the largest interval ending at $C_*$ on which $p_2=2p_4$ is $[z^\dagger,C_*]$, where
$$
 z^\dagger=\max_{\substack{1<r<s<2\\ I(s)=2I(r)}}\min\{g(r),g(s)\}.
 \tag{2}
$$

**Proof.** The two consecutive minimizing levels for $b=2$ in *Minima* give a pair with both values at least $L_2>a$. For values above $a$, (1) of *Distribution* confines both roots to $(1.07,1.20)$ and *Large Pool* confines both grid points to $[2^{-15},4]$. Thus one may maximize on the corresponding closed boxes subject to the rate constraint. Continuity gives attainment. The maximum is strictly below $C_*$ since equality would require two distinct roots attaining the unique maximizer of *Maximizer*.

For $z\ge a$, simultaneous exceedance requires two indices of opposite parity in this strip. Their rates have ratio less than eight by *Distribution*. Their index difference is odd in absolute value, hence exactly one. Their roots therefore satisfy the constraint in (2), ruling out simultaneous strict exceedance for $z\ge z^\dagger$.

Conversely take a maximizing pair and choose $i$ so that $u=2^i I(r)\in[1,2)$. Its two levels are $i,i-1$. Each maximizing point $x$ can be placed on its own grid by taking the corresponding phase to be $\ln x/\ln r$ or $\ln x/\ln s$ modulo one. For every $z<z^\dagger$, both levels still exceed $z$ throughout a relative open neighborhood of these choices, including a one-sided scale neighborhood if $u=1$. This has positive probability by the product law. Equation (1) proves the assertion. $\square$
