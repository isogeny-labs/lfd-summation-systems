# Measuring the mesh from the upper threshold

Use *Minimum width over all phases*. Let $b=2,4$, $\ell\in[(\ln b)/3,27(\ln b)/80]$, $0\le p\le1/54$, and use $F_p$ and the scalar phase root $D_p(\ell,t)$ defined there. Write $F_p^{-1}$ for the inverse on positive arguments. Introduce an offset $0\le y\le\ell$ and put
$$
 \begin{aligned}
 S_p(\ell,y)&=\sum_{j\ge0}\exp(-j\ell)F_p(y+j\ell),\\
 B_{p,i}(\ell,y)&=F_p^{-1}(\exp(i\ell) S_p(\ell,y))-i\ell-y,\\
 B_p(\ell,y)&=\min_{i\in\mathbb Z}B_{p,i}(\ell,y).
 \end{aligned}
 \tag{1}
$$
Here and below $i$ is an integer index. The offset measures the logarithmic distance from the upper threshold to the first mesh value at or above that threshold.

**Lemma.** The map $y\mapsto (B_p(\ell,y)+y)/\ell$ modulo one identifies the offset circle with the phase circle by an increasing homeomorphism. At the corresponding phase $t$ we have $D_p(\ell,t)=B_p(\ell,y)$. Only a uniformly finite list of indices is needed for the minimum in (1).

**Proof.** Use $M_p(\ell,x)=\max_i\exp(-i\ell)F_p(x+i\ell)$ as in *Minimum width*. This is continuous and strictly increasing in $x$ and is unbounded above. At $x=y$ its value is strictly below $S_p(\ell,y)$ since all negative indices give zero and there are infinitely many positive summands. The unique solution $x>y$ to $M_p(\ell,x)=S_p(\ell,y)$ is the first crossing among the individual terms, hence $x-y=B_p(\ell,y)$. Existence of an attaining term and the uniform finite list follow from the uniform tails for bounded $x$ and the positive lower bound of $S_p$ by its $j=1$ term. Indeed $x$ stays uniformly bounded by continuity of the unique crossing on the compact parameter domain. This continuity follows from strict crossing and joint continuity of both sides.

The function $S_p$ increases strictly in $y$, so $x$ does too. By reindexing, $S_p(\ell,\ell)=\exp(\ell)S_p(\ell,0)$ and $M_p(\ell,x+\ell)=\exp(\ell)M_p(\ell,x)$. Thus $x$ increases by exactly $\ell$ in a period. On the mesh $x+\ell\mathbb Z$ at threshold $x-y$, the upper sum of the scalar equation equals $\exp(-x)S_p(\ell,y)$ and the lower maximum equals $\exp(-x)M_p(\ell,x)$. This proves the assertion. $\square$

## Strict concavity in the limiting problem

At $p=0$ each branch is
$$
 B_{0,i}(\ell,y)=\exp(2i\ell)S_0(\ell,y)^2-i\ell-y .
 \tag{2}
$$
For fixed spacing the square of the sum is strictly concave in $y$ by the diagonal and off-diagonal expansion in *Minimum width*. Hence every branch is strictly concave. So is the minimum, since at an interior convex combination of two distinct arguments one can use an attaining branch there to obtain the strict inequality with the two endpoint minima. The two period endpoints agree. Consequently for each fixed spacing there is a unique maximizing offset in the interior, hence a unique maximizing phase in this limiting problem. At a given offset the expression in (2) is strictly convex in the index extended to real values. Comparing the adjacent indices therefore suffices to identify a minimizing index.

# The sharp limiting maximum

Let $\ell_0=(\ln b)/3$ and $\ell_1=27(\ln b)/80$. Define
$$
 C_b=\max_{\ell_0\le\ell\le\ell_1,\ 0\le y\le\ell} B_0(\ell,y).
$$

**Theorem.** The maximizing pair is unique, with spacing $\ell_0$ and offset $y_b$ specified below. Thus the maximizing phase is $(C_b+y_b)/\ell_0$ modulo one. The certified enclosures are
$$
 \begin{aligned}
 2.21164089273&<C_2<2.21164089274,\\
 1.58360685388&<C_4<1.58360685389 .
 \end{aligned}
 \tag{3}
$$

**Proof.** Use $f_i=B_{0,i}$ and subscripts after a comma for derivatives. At $\ell_0$ we have the following two cases.

* For $b=2$, $y_2$ is the zero of $f_{-8,y}$ in $(0.03272418363763,0.03272418363764)$. The derivative is positive at the left end and negative at the right. Strict concavity gives uniqueness. The two neighboring branches exceed this one there by more than $0.001$.
* For $b=4$, $y_4$ is the zero of $f_{-2}-f_{-3}$ in $(0.10673101309925,0.10673101309926)$. The difference changes from negative to positive. Throughout this bracket $f_{-2,y}>0>f_{-3,y}$, giving uniqueness. The two outside neighbors $-4,-1$ exceed the tied value by more than $0.001$.

These signs, the gaps and the heights (3) at the proposed pairs follow from the integer enclosures given below. Thus the indicated branches are active by convexity in the index. For base two put $L=f_{-8}$. For base four take a fixed convex combination
$$
 L=\lambda f_{-2}+(1-\lambda) f_{-3},\qquad
 \lambda=\frac{-f_{-3,y}}{f_{-2,y}-f_{-3,y}}\bigg|_{(\ell_0,y_4)} .
$$
Here $0.3451536617<\lambda<0.3451536618$. In both cases $B_0\le L$ everywhere, with equality at the proposed pair. At that pair $L_y=0$. Since $L$ is strictly concave in $y$, this proves optimality at the given spacing.

To bound all other spacings, let $J_2=[0.02,0.04]$ and $J_4=[0.08,0.12]$. The certificate verifies
$$
 L_y(\ell,\min J_b)>0>L_y(\ell,\max J_b),
 \qquad L_\ell(\ell,y)<0\quad(y\in J_b)
 \tag{4}
$$
for every $\ell\in[\ell_0,\ell_1]$. Thus the maximum of $L$ at any spacing occurs in the interior of the same $J_b$, and that maximum decreases strictly as the spacing increases. Indeed take an offset maximizing at the larger spacing and keep it fixed while decreasing the spacing. The offset remains admissible and the value strictly increases. This proves strict global optimality of the proposed pair also for $B_0$. $\square$

## Details of the certificate

Write $S=S_0(\ell,y)$ and $x_j=y+j\ell$. In addition to $S$ the checker encloses
$$
 \begin{aligned}
 S_y&=\sum_{j\ge0}\frac{\exp(-j\ell)}{2\sqrt{x_j}},\\
 S_\ell&=\sum_{j\ge0}j\exp(-j\ell)
                 \left(\frac{1}{2\sqrt{x_j}}-\sqrt{x_j}\right),\\
 P&=\sum_{j\ge0}\exp(-j\ell)x_j^{3/2}.
 \end{aligned}
$$
These series and the differentiated series used here converge uniformly on each of the indicated positive offset intervals. From (2) the two first derivatives are
$$
 f_{i,y}=2\exp(2i\ell)S S_y-1,\qquad
 f_{i,\ell}=2\exp(2i\ell)S(i S+S_\ell)-i .
 \tag{5}
$$
At $(\ell_0,y_b)$ the checker verifies $f_{i,\ell}<-0.08$ for every active branch, including branch $-3$ at the base-four tie. This individual estimate will be important at positive $p$.

The implementation uses exact fractions and directed integer rounding on a grid with step $10^{-36}$. The routines of *Minimum width* enclose $\ln2$ by the first forty terms of $2\operatorname{arctanh}(1/3)$ and a geometric remainder. For each exponential $\exp(-x)$ they start with $1-u\le\exp(-u)\le1/(1+u)$ at $u=x/2^{64}$, then square outwards 64 times. Integer square roots give the remaining factors. For $j\ge N=260$, $1\le x_j\le j$ and $\exp(-\ell)<4/5$, so each of the four absolute tails is bounded by $7N^2(4/5)^N$ by comparison with $j^2(4/5)^j$ whose ratio is below $6/7$. The derivative tail for $S_\ell$ is negative. Eight equal subdivisions of the enclosing spacing interval suffice for the offset endpoint tests in (4). Crossing them with four subdivisions of $J_b$ gives the spacing derivative tests. The weight in (4) is enclosed once at the limiting pair and kept fixed throughout.
