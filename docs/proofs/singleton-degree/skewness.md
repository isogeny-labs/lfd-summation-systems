# A skewness correction for empirical entropy

In the notation of *Entropy*, put $\sigma_J=\sqrt{\mathcal V}$ and $Z=(J-\mathcal H)/\sigma_J$ under $Q$. The goal is to approximate $\sigma_J\mathbb E(Z-w)_+$ to additive $o(1)$ bits. An error of order $k^{-1/2}$ for this expectation before scaling can cost order $a$ bits. The information law has large atoms at regularly spaced values in some regimes, so a uniform decay estimate away from the origin requires care.

# A Fourier tail bound from two events

Let $\psi(t)=\mathbb E e^{itZ}$, $b=2a+1$ and $T=2\pi\sigma_J/b\asymp\sqrt k$. For every fixed $\epsilon>0$,
$$
 \int_{\epsilon\sqrt k}^\infty \frac{|\psi(t)|}{t^2}\,dt=O_\epsilon(k^{-1}).
 \tag{1}
$$
To prove this, at a single shift the event of all zero counts has probability $p_0=e^{-1/2}$. A single count at an unequal mark and no other counts has aggregate probability $p_1=e^{-1/2}/2$ in trace class one and $p_1=e^{-1/2}(1/2-1/s)$ in trace class zero, where $s=2^{a+1}$. The two events fix the one-shift information at values separated by $b$. Both probabilities are bounded below by an absolute positive constant for $a\ge1$.

For the one-shift information $Y$ and an independent copy $Y'$, the squared modulus of its characteristic function at $u$ equals $\mathbb E\cos(u(Y-Y'))$. Restricting $1-\cos$ to the two orders of those events bounds the squared modulus above by $1-4p_0p_1\sin^2(bu/2)$. Multiplying over independent shifts at $u=t/\sigma_J$ gives
$$
 |\psi(t)|\le \exp(-c k\sin^2(\pi t/T))
$$
with an absolute $c>0$. Centering does not change the moduli.

On each interval $[(j-1/2)T,(j+1/2)T]$, the sine in absolute value is at least $2|t-jT|/T$. The integral of the displayed majorant there is $O(T/\sqrt k)=O(1)$. For integers $j\ge1$ the extra factor $t^{-2}$ contributes at most $4/(jT)^2$. On the part of the central interval with $t\ge\epsilon\sqrt k$ it contributes at most $1/(\epsilon^2k)$. Summation proves (1). This argument allows peaks at all the multiples of $T$.
