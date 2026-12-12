We study the number of maximizing phases at a fixed finite rectangle aspect $r\ge1$. Two limiting boundary values require particular attention. At $9/16$ a pair can coalesce at the inflection. At zero a group of positions can approach the positive fractional singularity.

# Curvature between positive contacts

Use the notation of *Adaptive scaling of collapsing phase gaps* and *The moving inflection and fine phase gap*. Along a sequence of exceptional $p\downarrow0$ set
$$
 \omega=\rho/D^2,\quad y=z_0+\omega u,\quad
 N=1/(\kappa D\omega^2),\quad
 \Psi(u)=N B_p(y),\qquad B_p(y)=G_p(S_p(y))+8\ell_p-y ,
$$
where $z_0=Y/p-j\ell_p$ is the center. Recall $\rho=Xp^2e^{-2Y/p}$, $D\ge1$. For each increasing level $Z_q\ne Y$ use the nearest contact $\gamma_q=(Z_q/p-n_q\ell_p-z_0)/\omega$ and weight $\lambda_q=\lambda_{q,p}\asymp_r e^{(Y-Z_q)/p}$. Count distinct levels, with the doubled coefficient at the square. There are at most two such contacts. At $Z_q=Y$ the increasing correction is supported on $u\le0$.

**Lemma.** For any fixed $M>0$, eventually on $0<u<M$ except at the contacts,
$$
 \Psi'''(u)=-\tfrac38\left(u^{-3/2}
       +\sum_{\gamma_q>u}\lambda_q(\gamma_q-u)^{-3/2}\right)
       (1+o(1)) . \tag{1}
$$
The relative error is uniform, including arbitrarily small $u>0$ and arbitrarily close approaches from the left to any contact. In particular the curvature decreases strictly on every intervening open interval.

**Proof.** Write $S_p=V_p+R_p$ in the offset variable with $V_p$ the fully continued inner sum of (7) in *The moving inflection*. Restore **all** nearest corrections in $R_p$, including the positive correction at $Y$. The proof there bounds $V_p$ through three offset derivatives uniformly on $0<u<M$. Indeed it uses the analytic continuations at the selected indices, so the only needed distance bounds are for the unselected indices. These are at least $p\ell_p/3$ from all breakpoints in the compact positive deficit range outside the peak expansion. The full $S_p$ and its first offset derivative are bounded and $G_p'(S_p(y))/J_p=1+o(1)$ uniformly with $J_p=G_p'(S_p(z_0))\to J>0$.

In $N J_p R_p(y)$ the positive term is $(1+O_r(p))u^{3/2}$ times an analytic factor in $\sqrt{p\omega u}$ equal to one at zero, with the prefactor independent of $u$. Each negative active term is $-\lambda_q s^{3/2}$ times such a factor in $\sqrt{p\omega s}$, where $s=\gamma_q-u$. This is (8) of *The moving inflection* with all active terms restored. As $\omega s$ stays bounded by nearest-index selection, differentiation twice or three times gives the leading derivatives with uniform relative error $O_{r,M}(\sqrt p)$ by analytic expansion. In particular the third derivatives have the same negative sign.

The chain rule gives, with the primes on the right denoting offset derivatives on $S_p,V_p$ and argument derivatives on $G_p$,
$$
 \Psi'''(u)=\frac{G_p'(S_p)}{J_p}
 \frac{d^3}{du^3}(N J_p R_p(y))
 +\frac{\omega}{\kappa D}
 \bigl(G_p'''(S_p)(S_p')^3+3G_p''(S_p)S_p'S_p''+G_p'(S_p)V_p'''\bigr).
$$
The last part is bounded in magnitude by a constant times
$$
 \omega/D+\omega\left(u^{-1/2}+\sum_{\gamma_q>u}\lambda_q(\gamma_q-u)^{-1/2}\right).
$$
Relative to the positive parenthesis in (1), the $u$ term costs at most $\omega M$ and each $0<s\le1$ term costs at most $\omega$. For $s>1$ use the absolute bound $\omega\lambda_q\ll_r p^2 e^{-(Y+Z_q)/p}$ and $u^{-3/2}\ge M^{-3/2}$. This proves (1). $\square$

**Corollary.** For each fixed finite aspect, every sufficiently small positive exponent has at most four maximizing phases. For the square and the coincident aspect there are at most three.

Indeed all maximizing positions are eventually in a fixed compact subinterval of $(-M,M)$ by adaptive localization for sufficiently large $M$. The negative axis there is strictly concave by the upper curvature estimate (3) of *Adaptive scaling*. Zero cannot maximize by the positive right fractional expansion at $Y$ in *Switching of the maximizing phase in base two*. Each positive open interval between consecutive contacts, including the first and last, has at most one local maximum by (1). An interior stationary point with vanishing second derivative has negative derivative immediately to its left. A stationary local maximum in the open piece therefore has negative curvature and the derivative decreases strictly thereafter to its right endpoint. Thus a contact that maximizes can be counted with the piece immediately to its left, since the derivative is continuous and cannot vanish there after an interior maximum in that piece. This gives at most one negative and at most three positive maximizers. At the square and the coincident aspect there is at most one distinct noncoincident contact, giving the stronger count. The maximizing phases and offsets are in bijection on the short interval of *Switching*. Since every violating sequence would be exceptional, this proves the assertion.
