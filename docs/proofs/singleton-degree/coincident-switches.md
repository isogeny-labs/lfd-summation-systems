# The two-sided limiting problem

In *Generic law of the base-two switches*, formula (5) depends on separating the increasing and decreasing inverse breakpoints. We investigate an aspect ratio for which they coincide. First consider the proposed local model independently of the geometric argument.

**Lemma.** Let $\kappa,A,D>0$. The real function
$$
 \Phi_a(x)=a x-\frac{\kappa}{2}x^2+A(x_+)^{3/2}-D((-x)_+)^{3/2}
$$
has exactly one global maximizer except at a unique slope
$$
 -\frac{A^2}{2\kappa}< a_D <-\frac{27A^2}{64\kappa}.
$$
There the maximizers are $-s^2$ and $t^2$, where
$$
 \begin{aligned}
 a_D&=-\kappa s^2-\tfrac32 D s=\kappa t^2-\tfrac32 A t,\\
 \kappa s^4+D s^3&=\kappa t^4-A t^3,\qquad
 s>0,\quad A/\kappa<t<9A/(8\kappa).
 \end{aligned}
 \tag{1}
$$
Their separation satisfies
$$
 0<s^2+t^2<\frac{27 A^2}{16\kappa^2}.
 \tag{2}
$$
Every global maximizer for every slope is nonzero and has strictly negative second derivative.

**Proof.** The objective tends to minus infinity in both directions. Zero cannot maximize, by the derivative for $a\ne0$ and by the positive fractional term for $a=0$. For $a\ge0$ the negative side is increasing and the positive side has one stationary point, a strict maximum.

For $a<0$ the unique negative maximum occurs at $-s^2$ where $a=-\kappa s^2-3Ds/2$. A positive maximum must have $x=t^2$ with $a=\kappa t^2-3At/2$ and $t>3A/(4\kappa)$. The smaller root gives a minimum and a double root gives no extremum. The respective curvatures are $-\kappa-3D/(4s)$ and $-\kappa+3A/(4t)$. At the two stationary maxima the values are
$$
 \tfrac12(\kappa s^4+D s^3),\qquad
 \tfrac12(\kappa t^4-A t^3).
$$
Where both exist the second value minus the first has derivative $t^2+s^2>0$ in $a$ by stationarity. At $a=-A^2/(2\kappa)$ the positive maximum has $t=A/\kappa$ and value zero, below the negative maximum. At $a=-27A^2/(64\kappa)$ we have $t=9A/(8\kappa)$. The positive value equals the negative maximum for $D=0$ by (1) of *Generic law*. Introducing $D>0$ strictly lowers the value at the new negative maximizer compared with its value for $D=0$, which itself is at most the old negative maximum. Thus the difference changes sign exactly once. Finally
$$
 s^2+t^2<t^2-a_D/\kappa=\frac{3At}{2\kappa}
              <\frac{27A^2}{16\kappa^2}.
$$
This proves (1) and (2). $\square$

# An explicit aspect with one coincident pair

Retain the symbols of *Generic law*. For side lengths $1,r$ the rectangle function is
$$
 f(x)=x_+^{3/2}-(x-1)_+^{3/2}-(x-r)_+^{3/2}+(x-1-r)_+^{3/2}.
$$
The far value $f(c)=(1+r)^{3/2}-1-r^{3/2}$ at $c=1+r$ increases strictly from $2\sqrt2-2$ to infinity for $r>1$. Take the unique $r=r_0>1$ where it is $1=f(1)$. Then $Z_1=Y=\ln m$ for $m=\max f$. The value $b=f(r)=r^{3/2}-(r-1)^{3/2}$ increases strictly from one and is below $m$ since $f'(r)>0$. Hence
$$
 R=Z_2/Y=1-\frac{\ln b}{\ln m}\in(0,1).
$$

**Lemma.** At this aspect $R$ is irrational.

**Proof.** Put $q=\sqrt r$. Squaring $(1+r)^{3/2}=2+r^{3/2}$ gives
$$
 P(q)=3q^4-4q^3+3q^2-3=0.
$$
The polynomial is irreducible over the rationals. Modulo 11 the remainder of $X^{121}-X$ upon division by $P(X)$ is $4X^3+3X^2+X-2$, coprime to $P$ by the Euclidean algorithm. This excludes every linear or quadratic factor, since all their irreducible roots lie in the field with 121 elements.

Write $x_0\in(r,c)$ for the maximum point. Stationarity gives $\sqrt{x_0}=\sqrt{x_0-1}+\sqrt{x_0-r}$, so
$$
 c-x_0=2\sqrt{(x_0-1)(x_0-r)},\qquad
 x_0=(c+2\sqrt{r^2-r+1})/3.
$$
The difference of cubes gives $m=3\sqrt{x_0}\sqrt{x_0-1}\sqrt{x_0-r}$. Thus $m^2=9x_0(c-x_0)^2/4$ belongs to $K=\mathbb Q(q,\sqrt{r^2-r+1})$.

There is a real embedding of $K$ sending $q$ to a root of $P$ in $(-1,0)$. Indeed the endpoint signs are opposite and irreducibility gives the embedding of $\mathbb Q(q)$. The radicand $r^2-r+1$ stays strictly positive, so the embedding extends into the reals. Under it $r-1$ is negative. Consequently $r-1$ is not a square in $K$. The involution of $K(\sqrt{r-1})$ over $K$ sends $b=q^3-(r-1)\sqrt{r-1}$ to a strictly larger positive number. A rational log ratio would give $b^{2n}=m^{2k}$ for positive integers $n,k$. Applying the involution fixes the right side and increases the left, a contradiction. $\square$

**Corollary.** For any fixed $M>0$ the indices satisfying
$$
 \left\|\frac{Z_2-Y}{\widehat p_j\ell_{\widehat p_j}}\right\|_{\mathbb R/\mathbb Z}
 \ge j^{-M}
 \tag{3}
$$
have natural density one.

**Proof.** The finite-sum center equation of *Generic law* gives the expression inside the norm as
$$
 (R-1)\left(j+\widehat y_j(\widehat p_j)/\ell_{\widehat p_j}\right)
 = (R-1)j+(R-1)y_2/\ell_0+o(1).
$$
For every nonzero integer frequency the normalized exponential sum of the affine part tends to zero by the geometric sum formula. The vanishing perturbation changes its average by $o(1)$ at each fixed frequency. By Weyl's criterion the sequence is uniformly distributed modulo one, so the upper density of failures is at most $2\delta$ for any fixed $0<\delta<1/2$, by eventual containment in the arc of radius $\delta$. Let $\delta$ tend to zero. This concerns consecutive integer switch indices $j$ only. It uses no distribution hypothesis on any admissible orbit of arithmetic blocks. $\square$

A quantitative strengthening follows from the Baker–Wüstholz theorem on linear forms in logarithms (*Logarithmic forms and group varieties*, 1993). For fixed positive algebraic $b,m>1$ as here it gives
$$
 |h\ln b-k\ln m|\gg h^{-C}
$$
for $h\ge1$ and $k$ the nearest integer to $h\ln b/\ln m$, with some $C>1$. Indeed $|k|=O(h)$ and the form never vanishes by the lemma. Moreover the $o(1)$ in the corollary is $O(1/j)$. To see this, at $p=0$ the discarded geometric tail and its first offset derivative are exponentially small on the fixed offset interval. The truncated stationary point differs from $y_2$ there by an exponentially small amount by strict negative curvature. The retained summands and their first offset derivatives have uniformly summable bounds for one $p$ derivative on $0\le p\le\widehat p_j$, by the analytic peak expansion used in *Generic law*. This gives the assertion since $\widehat p_j=O(1/j)$ and $\ell_p=\ell_0+O(p)$.

Subtract the two affine approximations at any two failing indices in $[N,2N]$ with difference $h>0$. Then
$$
 h^{-C}\ll\|h(R-1)\|_{\mathbb R/\mathbb Z}
             \ll N^{-\min(1,M)} .
$$
Thus failures up to $N$ number $O(N^{1-\min(1,M)/C})$ by spacing and dyadic summation. The density-one result itself is independent of the logarithmic forms theorem.

# The switch at coincident levels

Use the scalar problem of *Switching of the maximizing phase in base two*. With $W_0(v)$ the length at level $m e^{-v}$, put
$$
 k(0)=\lim_{v\downarrow0}W_0(v)/\sqrt v,\qquad
 F_p(x)=\frac{W_0(px)}{k(0)\sqrt p},\qquad
 \ell_p=\frac{\ln 2}{3-2p}.
$$
Use $F_0(x)=\sqrt{x_+}$. For small $p>0$ all maxima occur at this spacing, with offset $y$ interior to a fixed short interval $I\subset(0,\ell_0)$ about the limiting optimum $y_2$. On $I$ the branch giving the objective and phase is
$$
 \begin{aligned}
 S_p(y)&=\sum_{n\ge0} e^{-n\ell_p} F_p(y+n\ell_p),&
 G_p(s)&=F_p^{-1}(e^{-8\ell_p}s),\\
 B_p(y)&=G_p(S_p(y))+8\ell_p-y,&
 t(y)&=(B_p(y)+y)/\ell_p\bmod 1 .
 \end{aligned}
$$
Define $z=z_j(p)=Y/p-j\ell_p$, $J_j=\{p:z_j(p)\in I\}$ in this small exponent range and $\varepsilon_p=p e^{-Y/p}$. The center $\widehat p_j$ solves $z_j(p)=\widehat y_j(p)$ using the maximizing offset on $I$ with the sum cut at $\lfloor\theta j\rfloor$ for fixed sufficiently small $\theta>0$. Put
$$
 \begin{aligned}
 \kappa&=-B_0''(y_2)>0,&
 C_0&=G_0'(S_0(y_2)) e^{y_2}/k(0)>0,\\
 s_c&=-f'(c)=\tfrac32(1+\sqrt r-\sqrt{1+r}),&
 s_1&=f'(1)=\tfrac32,\\
 A&=C_0 s_c^{-5/2},& D&=C_0 s_1^{-5/2}.
 \end{aligned}
 \tag{4}
$$
Here $G_0(s)=e^{-16\ell_0}s^2$. The curvature and branch assertions are those of *Generic law*, Section 2.

**Theorem.** At $r=r_0$, for any fixed $M>0$ and every sufficiently large $j$ satisfying (3), exactly one exponent $p_j$ in $J_j$ has more than one maximizing phase. It has exactly two. Using (1) and (4), their offsets and circular separation are
$$
 \begin{aligned}
 y_j^-&=z_j(p_j)+\varepsilon_{p_j}^2(-s^2+o(1)),\\
 y_j^+&=z_j(p_j)+\varepsilon_{p_j}^2(t^2+o(1)),\\
 \operatorname{dist}(t(y_j^-),t(y_j^+))
   &\sim \frac{s^2+t^2}{\ell_0}\,p_j^2 e^{-2Y/p_j}.
 \end{aligned}
 \tag{5}
$$
In the window (7) below the slope $B_p'(z_j(p))$ has a unique zero $p_j^\circ$ and
$$
 p_j-p_j^\circ=
 \left(\frac{a_D}{\kappa Y}+o(1)\right)p_j^2\varepsilon_{p_j}^2.
 \tag{6}
$$
In particular, (2) gives a strict failure of the generic leading constant evaluated at this aspect on a set of indices of density one.

## The two inverse branches

By *Switching*, Sections 2–4, each large $J_j$ has an exceptional exponent, meaning one with multiple maximizing phases. All such exponents satisfy $|p-\widehat p_j|=O(j^{-2}e^{-\gamma j})$ for some $\gamma>0$, and all their maximizing offsets satisfy $|y-z|=O(\varepsilon_p^2)$. These estimates include coincident levels. Work with $w=y-z$ in the box
$$
 |p-\widehat p_j|\le j^{-2} e^{-\gamma' j},\qquad
 |w|\le j^{-M-2},\qquad
 0<\gamma'<\min(\gamma,2\ell_0).
 \tag{7}
$$
Here $p\sim Y/(j\ell_0)$, $z\to y_2$ and $z+w$ is interior to $I$ uniformly. The deficits are
$$
 v_n=p(y+n\ell_p)=Y+p(w+(n-j)\ell_p).
$$
For $n\ne j$ their distance from $Y=Z_1$ is $\gg j^{-1}$. For all $n$ their distance from $Z_2$ is $\gg j^{-M-1}$, since the tested number in (3) changes by $O(e^{-\gamma' j})$ across the parameter window and $|w|/\ell_p=o(j^{-M})$.

In just the $j$th term let $u=v_j-Y=pw$. Continue the decreasing endpoint analytically from $u\le0$ by dropping $(x-c)_+^{3/2}$ near $c$, and the increasing endpoint from $u\ge0$ by dropping $-(x-1)_+^{3/2}$ near $1$. Both slopes are nonzero. Write $S_p^{\rm reg},B_p^{\rm reg}$ for the resulting expressions in the original coordinate $y$.

For $u>0$ put $x=c+u b_+$ on the decreasing branch. The level equation $f(x)=e^{-u}$ after subtraction of one and division by $u$ becomes
$$
 -s_c b_+ +\sqrt u\, b_+^{3/2}+O(u)=-1+O(u).
$$
For $u=-v<0$ put $x=1+v b_-$ on the increasing branch. With the same subtraction and division by $v$ the equation is
$$
 s_1 b_- -\sqrt v\, b_-^{3/2}+O(v)=1+O(v).
$$
In both equations the remainder terms are analytic in the displacement parameter and the unknown near the positive initial solution. The analytic implicit function theorem in the square root gives initial values $1/s_c,1/s_1$ and first coefficients $s_c^{-5/2},s_1^{-5/2}$, respectively. The continued solutions have zero first coefficient in this variable. Both true endpoints therefore increase relative to their continuations on the indicated sides. The increasing endpoint is subtracted in the width. In the moving coordinate the exact increment to the regular sum is
$$
 E(p,w)=\frac{\varepsilon_p e^z}{k(0)}
 \left[w_+^{3/2}L_c(\sqrt{p w_+})
       -(-w)_+^{3/2}L_1(\sqrt{p(-w)_+})\right],
 \tag{8}
$$
where $L_i$ are analytic near zero with $L_i(0)=s_i^{-5/2}$. We used $p e^{-j\ell_p}=\varepsilon_p e^z$.

## Derivatives in the moving coordinate

The regular part satisfies, with $p$ differentiation at fixed $y$,
$$
 \partial_y^2 B_p^{\rm reg}=-\kappa+o(1),\qquad
 \partial_p\partial_y B_p^{\rm reg}=O(1).
$$
Indeed below the cutoff the expansion $F_p(x)=\sqrt{x}\,V(px)$ with analytic $V(0)=1$ gives polynomial factors in $n$ times $e^{-n\ell_0}$ through two derivatives, as $x=y+n\ell_p$ stays away from zero. Above it the deficits stay away from zero. On compact positive ranges each remaining singularity of a second derivative grows at worst as inverse square root of distance, by the nonzero slopes, and (7) gives polynomial bounds in $j$ after the two continuations. For large deficits the width and first two derivatives are $O(e^{2v_n})$ by *Switching*, (5). Thus the tail with derivatives is exponentially small by summing a polynomial in $j,n$ times $e^{-(1-2p)n\ell_p}$ above $\lfloor\theta j\rfloor$. The bounds persist on slightly enlarged boxes. Composition with $G_p$ preserves them by analytic inversion on the compact positive input range. These are the regular estimates of *Generic law*, now with both singularities at $Y$ removed.

Let $H_j(p,w)=B_p(z+w)$. Its difference from the regular objective is $E$ times the integral of $G_p'$ along the straight input segment from $S_p^{\rm reg}$ to $S_p^{\rm reg}+E$. This factor tends to $G_0'(S_0(y_2))$ and has bounded $w$ derivative. Its $p$ and mixed $p,w$ derivatives at fixed moving offset are polynomially bounded, since $z'=-Y/p^2-j\ell_p'=O(j^2)$ and (8) and its first $w$ derivative remain exponentially small under one such $p$ derivative. In fact $E=O(\varepsilon_p |w|^{3/2})$, $E_w=O(\varepsilon_p\sqrt{|w|})$ and differentiation at fixed $w$ costs at most a polynomial factor in $j$, with both quantities identically zero at $w=0$. Thus on the whole box
$$
 \partial_p\partial_w H_j(p,w)
   =(-\kappa+o(1))z'+O(1)
   =(\kappa Y+o(1))/p^2>0 .
 \tag{9}
$$
No second $w$ derivative at zero is required.

## Passage to the global maximizers

Along any sequence in (7) with $a_j(p)=\partial_w H_j(p,0)/\varepsilon_p^2\to a$ we have
$$
 \frac{H_j(p,\varepsilon_p^2 x)-H_j(p,0)}{\varepsilon_p^4}
       \longrightarrow \Phi_a(x)
 \tag{10}
$$
in $C^1$ on compact intervals and in $C^2$ on compact sets away from zero. Integrating the regular curvature twice gives the quadratic part since the slope at zero is unchanged. In (8) the substitution and normalization leave the powers $x_+^{3/2},(-x)_+^{3/2}$ times analytic factors evaluated at $\varepsilon_p\sqrt{p x_+},\varepsilon_p\sqrt{p(-x)_+}$, respectively, and the common prefactor $e^z/k(0)$. The stated convergence of derivatives follows directly, with the first derivatives of the products bounded by a constant times $\sqrt{|x|}$ near zero. The integral factor from $G_p'$ has vanishing first and second $x$ derivatives on the respective sets, since its regular input has bounded first two offset derivatives and its increment is $\varepsilon_p^4$ times the normalized expression just estimated. This yields exactly (4).

At any exceptional exponent stationarity at a maximizing $w=O(\varepsilon_p^2)$ gives $a_j(p)=O(1)$ by the regular curvature bound and $E_w=O(\varepsilon_p\sqrt{|w|})$. Pass to a subsequential limit of these slopes and of the smallest and largest rescaled maximizing offsets. Both limiting points maximize $\Phi_a$ on the real line, by comparison with each fixed $x$ in (10), eventually feasible in $I$. If they coincided, their common limit would be nonzero with negative curvature by Section 1. Strict concavity in a neighborhood by (10) would contradict the distinct maxima. Hence $a=a_D$ and the limits are $-s^2,t^2$. This works for every subsequence and every other maximizing point must likewise approach this pair. Each of two sufficiently small disjoint neighborhoods has strictly negative curvature for large $j$. Exactly two points maximize. Equality of objective values makes the phase difference equal modulo one to the offset difference divided by $\ell_p$, proving (5).

If two exceptional parameters $p'<p''$ existed in the same $J_j$, use the positive maximizing $w_+$ at $p'$ and the negative maximizing $w_-$ at $p''$. Both fixed offsets are feasible throughout the intervening window by (7). By integrating (9) between them, $H_j(p,w_+)-H_j(p,w_-)$ is strictly increasing, contradicting a nonnegative value at $p'$ and a nonpositive one at $p''$. Existence was supplied by *Switching*. Finally the slope at the unique switch is $(a_D+o(1))\varepsilon_{p_j}^2<0$. By (9) it crosses zero once within a sufficiently large constant times $p_j^2\varepsilon_{p_j}^2$ to the right. This stays inside (7) by the choice of $\gamma'$ and the initial localization. The mean value theorem gives (6). $\square$
