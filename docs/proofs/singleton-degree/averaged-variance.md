# Exact modes and conditional means

Use *Translated variance* with $b=2,4$, $\Lambda=\lambda_0 b^N$, $\epsilon\to0$, $\mu=\Lambda\epsilon^2\to\infty$ and $M=\Lambda\epsilon$. Give the two active levels $i,j=i-1$ independent uniform circle translations $\eta,\xi$, sampled once across blocks. Write $a(\eta,\xi)$ for the probability over logarithmic scale $U$ of the translated event at $L_b+\epsilon$, divided by $\epsilon^3$. Other shifts are fixed independently of $(\eta,\xi)$. On the active chart let $f,g$ denote the offsets from the moving minimizing phases **before** adding $\eta,\xi$. Use $\omega(u)=1/(u\ln b)$ and $e(t)=\exp(2\pi\mathrm i t)$.

Let $c_{p,h}$ be the coefficient of $e(-p\eta+h\xi)$ for integers $p,h$. With $u=u_b+\epsilon z$ and the exact moving rectangle $P_\epsilon(z)$ of *Translated variance*, we have
$$
 c_{p,h}=\int \omega(u)e(hg(u)-pf(u))
     \int_{P_\epsilon(z)}e(\epsilon(pv-hw))\,dv\,dw\,dz. \tag{1}
$$
Indeed the two phase integrations use $\eta=\epsilon v-f(u)$ and $\xi=\epsilon w-g(u)$ modulo one. Their Jacobian together with $du=\epsilon\,dz$ cancels the normalization.

**Lemma.** The variance of the conditional means satisfies
$$
 \mu\operatorname{Var}_\eta(\mathbb E_\xi a)
 =\mu\sum_{p\ne0}|c_{p,0}|^2\ll 1/\Lambda .
$$
Also for $T\ge1$,
$$
 \mu\sum_{|h|>T/\epsilon}\sum_p|c_{p,h}|^2\ll T^{-2}.
$$

**Proof.** For $h=0$, the section integral is uniformly bounded with bounded variation in $z$ independently of $p$. The integrand inside the section has modulus one and is independent of $z$, so this follows from the uniformly Lipschitz endpoints and bounded support. The phase derivative in $z$ has magnitude comparable to $|p|M$, with reciprocal of variation $O(1/(|p|M))$ by the derivative bounds on $f$. Integration by parts gives $|c_{p,0}|\ll1/(|p|M)$, and $\mu/M^2=1/\Lambda$ proves the claim.

For the other estimate apply Parseval in $\eta$ to the $h$-th coefficient in $\xi$. The pointwise high frequency bound of *Translated variance*, Section 2, holds uniformly in the first shift. With the same $M$ as there this gives
$$
 \mu\sum_{|h|>T/\epsilon}\sum_p|c_{p,h}|^2
 \ll\frac1\Lambda\sum_{h>T/\epsilon}(h\epsilon)^{-4}
              (1+M^2h/\Lambda+\Lambda/h)
 \ll \frac1{MT^3}+\frac1{T^2}+\frac1{T^4}.
$$
This proves the lemma. $\square$

Consequently the two-shift scaled variance differs from the average over $\eta$ of the scaled conditional variance in $\xi$ by $o(1)$. It remains to analyze the contribution of $1\le h\le T/\epsilon$ and its complex conjugate before sending $T$ to infinity.
