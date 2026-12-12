# Strict information tails and geometric total variation

Use the reference law of *Periodic*. In each of the $k$ independent shifts write $Y=c_0+bN+R$, with $c_0=(\log_2 e)/2$, $b=2a+1$, $N$ the total count and $R$ the number of occurrences at equal marks plus all the log-factorials. Write $J$ for the sum of these information variables, $\mathcal H=\mathbb E_Q J$, $\sigma_J^2=\operatorname{Var}_Q J$ and $w=(\ell-\mathcal H)/\sigma_J$ for real $\ell$.

# Conditioning on the nonzero remainders

Reveal which shifts have $R>0$ and all counts at those shifts. Write $\mathcal A$ for this information and $m_0$ for the number of unrevealed shifts. The conditional law at a remaining shift is explicit. The event $R=0$ forces all equal marks to be empty and each unequal count to be zero or one. Since this is a product of coordinate restrictions, the unequal counts remain independent with probability $p=x/(1+x)$ of one, where $x=2/s^2$ and $s=2^{a+1}$.

Let $u=s^2/4$ in trace class one and $u=s^2/4-s/2$ in class zero. Thus conditional on $\mathcal A$ we have
$$
 J=C_{\mathcal A}+b B,\qquad B\sim\operatorname{Bin}(m_0 u,p),\qquad
 C_{\mathcal A}=kc_0+\sum_{i:R_i>0}(bN_i+R_i).
$$
In particular the residue $r=\{(J-\ell)/b\}$ is already determined. Put $M_{\mathcal A}=\mathbb E(J\mid\mathcal A)$ and $S_{\mathcal A}^2=\operatorname{Var}(J\mid\mathcal A)$. Since $\Pr(R>0)=O(1/s)$, $m_0/k\to1$ in probability and $\Pr(m_0<k/2)\le e^{-\Omega(k)}$ by the binomial tail. Now
$$
 S_{\mathcal A}^2=b^2m_0 u p(1-p),\qquad
 up(1-p)\to1/2,\qquad \sigma_J^2\sim b^2k/2.
$$
Consequently $S_{\mathcal A}^2/\sigma_J^2\to1$ in probability and in mean by boundedness. The law of total variance gives $\mathbb E(M_{\mathcal A}-\mathcal H)^2=o(\sigma_J^2)$.

On $m_0\ge k/2$ the conditional maximum atom is $O(k^{-1/2})$ uniformly. Indeed Fourier inversion bounds every binomial mass by
$$
 \frac1{2\pi}\int_{-\pi}^{\pi}
 \exp\big(-2m_0 u p(1-p)\sin^2(t/2)\big)\,dt=O(k^{-1/2})
$$
using $\sin(|t|/2)\ge |t|/\pi$. This bound also controls the mass of any interval of length strictly less than $b$ once the residue is known.
