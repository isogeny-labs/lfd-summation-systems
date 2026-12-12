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
