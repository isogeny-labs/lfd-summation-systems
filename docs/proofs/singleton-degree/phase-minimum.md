# A unique phase at an upper peak

Use the scalar roots of *Exact supremum of suppressed interval widths* and the normalized central widths of *Stability rates for arbitrary compact phase sets*. Let $b=2,4$, $\ell\in I_b=[(\ln b)/3,27(\ln b)/80]$ and $0\le p\le1/54$. For $p>0$ write $F_p(x)=W_0(px)/(k(0)\sqrt p)$, and set $F_0(x)=\sqrt{x_+}$. Each function vanishes for $x\le0$ and is continuous and strictly increasing to infinity on the positive half-line. The scalar root $D_p(\ell,t)$ for a phase $t$ modulo one is the unique $d>0$ satisfying
$$
 \max_{x\in\ell(\mathbb Z+t)} \exp(-x)F_p(x)
   = \sum_{x\in\ell(\mathbb Z+t)}\exp(-x)F_p(x-d).
 \tag{1}
$$
The roots are jointly continuous, including the formal limit $p=0$. Define
$$
 R_p(\ell)=\sum_{j\ge1}\exp(-j\ell)F_p(j\ell),\qquad
 M_p(\ell,d)=\max_{i\in\mathbb Z}\exp(-i\ell)F_p(d+i\ell).
$$

**Lemma.** Exactly one phase has $D_p(\ell,t)\in\ell(\mathbb Z+t)$. Its root $d_p(\ell)$ is determined by
$$
 M_p(\ell,d_p(\ell))=R_p(\ell),\qquad
 t_p(\ell)=d_p(\ell)/\ell\pmod1 .
 \tag{2}
$$
Both quantities are continuous in $(p,\ell)$, using the circle topology for phase.

**Proof.** Substitute $x=d+i\ell$ into (1) at such a phase and cancel $\exp(-d)$. Conversely (2) implies (1). The maximum defining $M_p$ is attained and continuous on each compact $d$ range. The negative tail vanishes and the positive tail converges uniformly to zero by the exponential estimate (2) in *Stability rates*. The same estimate gives uniform convergence of the series for $R_p$. The envelope increases strictly since a positive maximizing term at any argument increases strictly thereafter. At $d=0$ the maximum is strictly smaller than the sum of the same positive terms, and the term $i=0$ grows without bound as $d$ increases. This gives a unique positive root, continuous by strict crossing. $\square$

## The limiting global minimum

For $p=0$ the unique phase in (2) is the unique global minimizer of (1). To see this fix $d=d_0(\ell)$ and shift the mesh to $x=d+z+i\ell$ for $0\le z\le\ell$. Cancel $\exp(-d-z)$ in (1), keeping the upper level at $d$. The difference of the squares of the right and left sides after cancellation is
$$
 G(z)=\left(\sum_{j\ge0}\exp(-j\ell)\sqrt{j\ell+z}\right)^2
       -\max_{i\in\mathbb Z}\exp(-2i\ell)(d+z+i\ell)_+ .
 \tag{3}
$$
The first term is strictly concave. Its diagonal terms are affine and each off-diagonal term is a positive multiple of $\sqrt{(z+a)(z+b')}$ with distinct nonnegative $a,b'$. Its second derivative on the interior is $-(a-b')^2/(4((z+a)(z+b'))^{3/2})$. Concavity extends to zero by continuity. One fixed off-diagonal pair gives strictness after summing the remaining concave terms by convergence. The subtracted maximum is convex as a supremum of convex functions. Since $G(0)=G(\ell)=0$ by (2) and reindexing, $G(z)>0$ throughout the interior. The right side of (1) decreases strictly in its threshold on a fixed mesh, so every other phase has a larger root.

Solving (2) at $p=0$ also gives
$$
 d_0(\ell)=\min_{i\in\mathbb Z}\{\exp(2i\ell)R_0(\ell)^2-i\ell\}.
 \tag{4}
$$
Indeed each expression in braces is the unique argument at which that individual term attains $R_0$. The first such crossing is the envelope crossing.

# Persistence for small positive exponents

**Theorem.** For sufficiently small $p>0$ and every $\ell\in I_b$, the unique phase minimizing $D_p(\ell,t)$ on the full circle is $t_p(\ell)$ in (2). The minimum is $d_p(\ell)$. Smallness of $p$ depends on the fixed geometry and is uniform over the spacing interval.

**Proof.** Put $d=d_p(\ell)$ and, for $0\le z\le\ell$, write
$$
 U_p(z)=\sum_{j\ge0}\exp(-j\ell)F_p(j\ell+z),\qquad
 V_{p,i}(z)=\exp(-i\ell)F_p(d+z+i\ell),\qquad
 V_p(z)=\max_i V_{p,i}(z).
$$
We must prove $U_p(z)>V_p(z)$ for $0<z<\ell$. The endpoints are equalities by (2) and reindexing. We use the estimates of *Stability rates*
$$
 F_p(x)\ll\exp(2px)\sqrt x,\qquad
 F_p'(x)\ll\exp(2px)(x^{-1/2}+\sqrt p)\qquad (x>0).
 \tag{5}
$$
On compact positive ranges $F_p$ and its first derivative tend uniformly to $\sqrt{x}$ and $1/(2\sqrt{x})$. Thus the sums and their derivatives excluding $j=0$ converge uniformly as $p\downarrow0$, also when the terms are multiplied by any fixed power of $j$. Indeed the tails are bounded by a polynomial times $\exp(-26j\ell/27)$. The $j=0$ term itself converges uniformly on the full range, and its derivative converges uniformly away from zero.

Only a fixed finite set of indices can realize $V_p(z)$. The lower bound from $i=0$ is positive uniformly by compactness and $d>0$, the negative tail vanishes, and the positive tail tends uniformly to zero. For all maximizing terms the arguments stay in a compact positive interval, by (5). In particular the maximum is uniformly Lipschitz in $z$. To see this, for sufficiently close points use the maximizing term at each point to bound the increment in the respective direction. Both arguments then stay away from zero. Subdivision gives the full estimate.

Suppose there is a sequence of failures with $p\downarrow0$. Take a subsequence on which $\ell\to\ell_0$ and $z$ converges. An interior limit contradicts (3). If $z\to0$, the peak expansion gives $F_p(z)=\sqrt z(1+o(1))$. Since the other terms in $U_p$ and the entire maximum change by $O(z)$ from equality at zero, this case is impossible as well.

Finally suppose $\ell-z\to0$. Keep one index $i$ maximizing at the failing points along a subsequence. At the limiting spacing it must maximize at the right endpoint. Consider
$$
 G_{p,i}(x)=U_p(x)^2-V_{p,i}(x)^2,\qquad 0\le x\le\ell .
$$
At $p=0,\ell=\ell_0$ this individual difference is concave by the same argument as (3), positive at the midpoint and zero at the right endpoint. Its left derivative at that endpoint is strictly negative by the secant inequality. The active argument is positive there. Consequently the derivatives of $G_{p,i}$ on the shrinking segments $[z,\ell]$ converge uniformly to this negative value by (5) and the compact derivative limit. But $G_{p,i}(\ell)\ge0$ for every member of the sequence. This forces $G_{p,i}(z)>0$, contradicting failure. The argument permits a tie at the endpoint and uses no second derivative control of the positive-$p$ profile at rectangle breakpoints. $\square$
