# A skewness correction for empirical entropy

In the notation of *Entropy*, put $\sigma_J=\sqrt{\mathcal V}$ and $Z=(J-\mathcal H)/\sigma_J$ under $Q$. The goal is to approximate $\sigma_J\mathbb E(Z-w)_+$ to additive $o(1)$ bits. An error of order $k^{-1/2}$ for this expectation before scaling can cost order $a$ bits. The information law has large atoms at regularly spaced values in some regimes, so a uniform decay estimate away from the origin requires care.

## Setting and result

Use the sparse tower, seed and masks of *Geometric* and *Entropy*. In $F=\mathbb F_{2^n}$, $n=2m$, take the curve $Y^2+cY=c^3+A_2c^2+b_0$ over $\mathbb F_{2^f}$ with $b_0\ne0$, $f$ fixed dividing $n$, and Frobenius $\sigma(c)=c^{2^f}$. The two binary trace lists $H,T_{\rm lab}$ have lengths $a+1,d+1$ with leading coefficient one and independent coefficients within each list. Assume
$$
 a\to\infty,\quad a\le n^{0.03},\quad d=o(a),\quad k\sim n/a .
$$
For each setting choose $k$ distinct shifts $I$ modulo $n/f$ and an attainable pattern $\mathbf z$ of $(T_{\rm lab}(\sigma^ic))_{i\in I}$. There are $L=2^{n-o(n)}$ nonzero rational target coordinates with this pattern. Put $\ell=\log_2 L$. For a uniform start among them, at each target $c'=\sigma^ic$ count the unordered pairs of distinct $x,y$ in a common binary $m$-space $U$ satisfying
$$
 x^2y^2+c'xy+(c')^2(x+y)^2+b_0=0
$$
by their unordered marks $[H(x),H(y)]$. Let $P_U$ be the resulting law of the full vector across shifts.

With $s=2^{a+1}$, $Q$ has independent Poisson entries of means $2/s^2$ at unequal marks and $1/s^2$ at equal marks subject to $u_0+v_0=(z_i)_0+\operatorname{Tr}A_2$ for a mark $[u,v]$. Other entries vanish identically for both laws. For $J=-\log_2 Q$ on its support use the exact moments
$$
 \mathcal H=\mathbb E_Q J,\quad \mathcal V=\operatorname{Var}_Q J,\quad
 \kappa_3=\mathbb E_Q(J-\mathcal H)^3.
$$
For example, sum the corresponding cumulants of
$x\log_2 e+N\log_2(1/x)+\log_2(N!)$, $N\sim\operatorname{Pois}(x)$, over all positive means $x$. Write $\varphi,\Phi$ for the standard normal density and distribution function and set
$$
 w=(\ell-\mathcal H)/\sigma_J,\qquad G(w)=\varphi(w)-w(1-\Phi(w)).
$$

**Theorem.** Fix a nonempty family of $D$ settings with common masks before completion. Assume $k\sim n/a$ uniformly and $\log_2 D=o(\sqrt{a\sqrt k})$. At every sufficiently large step at least $2^{n^2/4-O(n^{1.96})}$ choices of $U$ extending the preceding space retain the conclusions of *Geometric* and satisfy simultaneously
$$
 \begin{aligned}
 \mathcal H-H(P_U)&=\sigma_J G(w)+\frac{\kappa_3}{6\mathcal V}w\varphi(w)+o(1),\\
 D_{\rm KL}(P_U\Vert Q)&=\sigma_J G(w)+\frac{\kappa_3}{6\mathcal V}w\varphi(w)+o(1).
 \end{aligned}
$$
Here $H(P_U)$ denotes Shannon entropy. The errors are absolute in bits, uniformly even when $w$ varies. In the correction one may replace $\kappa_3/\mathcal V$ by $2a+1$. The centering and scaling in the leading term and in $w$ use the exact moments.

## Size of the cumulants

At one shift let $N$ be the sum of the counts and $Y$ their joint information. Then $N\sim\operatorname{Pois}(1/2)$ and, writing $b=2a+1$,
$$
 Y=\tfrac12\log_2 e+bN+R,\qquad 0\le R\le N+\log_2(N!).
$$
Here $R$ counts occurrences at equal marks plus the sum of log-factorials. Its probability of being positive is at most $1/s+\sum_x x^2/2=O(1/s)$, where the sum is over the positive means at this shift with multiplicity. Indeed a Poisson count of at least two contributes at least one unordered pair. Hence for each fixed $p\ge1$, $\|R\|_p=o(1)$ by Cauchy–Schwarz and the bounded moments of its majorant. This is uniform in the two trace classes.

The centered fourth moment of $Y$ is $O(b^4)$. Expanding the centered second and third powers using Hölder's inequality, every mixed term with at least one centered $R$ contributes $o(b)$ and $o(b^2)$ respectively. Both centered moments of orders two and three of $N$ equal $1/2$. Independence under $Q$ gives
$$
 \mathcal V=k(b^2/2+o(b)),\qquad
 \kappa_3=k(b^3/2+o(b^2)),\qquad
 \kappa_3/\mathcal V=b+o(1).
$$
Since $w\varphi(w)$ is bounded, the claimed replacement costs $o(1)$.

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

# The positive part of the reference information

Put $\lambda=\kappa_3/\sigma_J^3=O(k^{-1/2})$. Compare the law of $Z$ with the finite signed measure
$$
 d\nu(x)=\left(1+\frac{\lambda}{6}(x^3-3x)\right)\varphi(x)\,dx .
$$
Its mass is one and its first moment vanishes. Three integrations by parts, using $(x^3-3x)\varphi(x)=-\varphi'''(x)$, give its Fourier transform in the convention of (1):
$$
 \widehat\nu(t)=e^{-t^2/2}\left(1+\lambda(it)^3/6\right).
$$

## Central frequencies

For the centered, scaled one-shift summands $X_i=(Y_i-\mathbb E Y_i)/\sigma_J$ we have $\mathbb E|X_i|^p=O(k^{-p/2})$ for $2\le p\le4$. Uniformly for $|t|\le\epsilon\sqrt k$ with a sufficiently small fixed $\epsilon$, write $u_i=\mathbb E e^{itX_i}-1$. Centering gives $|u_i|\le t^2\mathbb E X_i^2/2\le1/2$. Taylor's formula through degree three, with remainder bounded by $|t|^4\mathbb E X_i^4/24$, and the expansion $\log(1+u_i)=u_i+O(|u_i|^2)$ with the natural logarithm give
$$
 \sum_i\log(1+u_i)=-t^2/2+\lambda(it)^3/6+E(t),
 \qquad |E(t)|\le C t^4/k .
$$
Here the variances sum to one and the third centered moments sum to $\lambda$. Reduce $\epsilon$ so $|E(t)|\le t^2/4$. The cubic term is purely imaginary, so replacing its exponential by its linear Taylor polynomial costs at most half the square of its modulus. Bounding $|e^{E(t)}-1|$ by $|E(t)|e^{|E(t)|}$ therefore gives
$$
 |\psi(t)-\widehat\nu(t)|
 \le (C'/k)(t^4+t^6)e^{-t^2/4}.
$$
Dividing by $t^2$ and integrating on this central range costs $O(1/k)$. Outside it the signed comparison has an exponentially small weighted tail, and (1) handles $\psi$. Thus
$$
 \int_0^\infty \frac{|\psi(t)-\widehat\nu(t)|}{t^2}\,dt=O(1/k). \tag{2}
$$

## Recovering the correction

Use $x_+=(x+|x|)/2$ and the identity
$$
 |x|=\frac{2}{\pi}\int_0^\infty\frac{1-\cos(tx)}{t^2}\,dt .
$$
The identity follows by scaling and integration by parts using the Dirichlet integral. For each fixed $w$, the absolute first moments after translation are finite even for the total variation measure of $\nu$, so the integral and expectation can be exchanged. The linear terms and constant masses cancel. The remaining difference of the two positive-part expectations is bounded by (2) divided by $\pi$, independently of $w$, since the translation factor $e^{-itw}$ has modulus one.

The Gaussian integral against $(x-w)_+$ equals $G(w)$. The cubic correction integral is
$$
 -\int_w^\infty(x-w)\varphi'''(x)\,dx
 =-\varphi'(w)=w\varphi(w).
$$
Consequently for **every** real $\ell$ the reference law satisfies
$$
 \mathbb E_Q(J-\ell)_+
 =\sigma_J G(w)+\frac{\kappa_3}{6\mathcal V}w\varphi(w)
 +O(a/\sqrt k). \tag{3}
$$
The remainder tends to zero in the stated range. This comparison concerns an integrated tail, so it does not require a distribution function expansion at a jump.
