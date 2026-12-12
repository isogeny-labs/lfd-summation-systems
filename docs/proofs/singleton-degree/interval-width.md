# Uniform widths of rectangle sections

We use the notation of *Worst-case gauge law* and *A universal ratio bound for suppressed heights*. Fix $s>0$, $b=2,4$, $0<p=\tau-\beta\le\tau\le 1/54$. Write $\lambda=b^{1/(3-2\tau)}$, $\ell=\ln\lambda$, $\ell_-=(\ln 2)/3$ and $\ell_+=27(\ln 4)/80$. Thus $0<\ell_-\le\ell\le\ell_+$. Uniform constants below may depend on the fixed rectangle geometry. Write $m(z)=\max_t J(z,t)$, $m_0=m(0)$ and fix a small closed neighborhood of $z=0$ consisting of nondegenerate sections.

For real $y$ put
$$
 W_z(y)=|\{t:J(z,t)>m(z)e^{-y}\}|.
$$
This is zero for $y\le0$. For $y>0$ we have, uniformly on this neighborhood,
$$
 W_z(y)\asymp e^{2y}\min(1,\sqrt y),\qquad
 W_z(y)=k(z)\sqrt y+O(y)\quad(y\downarrow0),
 \tag{1}
$$
where $k$ is continuous and strictly positive. Moreover, for each $d>0$,
$$
 \lim_{c\downarrow0}
 \sup_{\substack{0<p\le1/54,\ y\ge dp\\z\text{ in the neighborhood}}}
 \left(\frac{W_z(y+cp)}{W_z(y-cp)}-1\right)=0 .
 \tag{2}
$$

**Proof.** In the reversed coordinate $x$ of the rectangle formula the maximum lies strictly between $b'$ and $a+b'$, where $0<a\le b'$ are the ordered side lengths after rescaling. The second derivative there is a positive multiple of
$$
 x^{-1/2}-(x-a)^{-1/2}-(x-b')^{-1/2}<0 .
$$
The maximizer $t_z$ is continuous by strict unimodality and uniform decay. Compactness keeps it a positive distance from the two breakpoints in the reversed coordinate. Taylor expansion with uniformly bounded third derivative gives the expansion in (1) with
$$
 k(z)=2\sqrt{\frac{2m(z)}{-J_{tt}(z,t_z)}} .
$$
Indeed the deficit $m(z)(1-e^{-y})$ is $m(z)y+O(y^2)$, and each displacement from the maximizer is first $O(\sqrt y)$ by the quadratic bound, then $k(z)\sqrt y/2+O(y)$ in absolute value. At the other extreme the two kernel bounds in *Worst-case gauge law* give
$$
 W_z(y)=\frac{A(z)^2}{m(z)^2}e^{2y}+O(1)
 \qquad(y\to\infty),
$$
where $A(z)$ is the section area times $\omega(u_b)\sqrt{2/K}$. Both leading coefficients stay bounded above and away from zero. The intermediate range follows by continuity and strict positivity. To prove (2), take $c\to0$ along any sequence and pass to a subsequence with $y$ converging in $[0,\infty]$. At zero use $cp/y\le c/d$ and the expansion in (1), at infinity use the exponential asymptotic and $cp\to0$, and at finite positive limits use uniform continuity. All three give ratio tending to one. $\square$
