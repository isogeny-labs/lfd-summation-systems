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

# Small positive exponents

For fixed $p$ in the arithmetic problem the admissible spacings form $[\ell_p,\ell_1]$, where
$$
 \ell_p=\frac{\ln b}{3-2p}=\ell_0+p\,a_b+O(p^2),\qquad a_b=2\ell_0/3 .
$$
Let $C_b(p)$ be the maximum of $B_p$ over these spacings and offsets $0\le y\le\ell$. We keep the central rectangle geometry fixed and write $c$ for the coefficient in (6) of *Minimum width*, so $c<-1/4$.

**Theorem.** For sufficiently small $p>0$, every maximizing pair has spacing $\ell_p$, corresponding to $\tau=p$, $\beta=0$. Define
$$
 X_i=\exp(2i\ell)S^2,\qquad Q_i=2X_i(P/S-X_i),
 \qquad g_i(y)=a_b f_{i,\ell}(\ell_0,y)+c Q_i(\ell_0,y).
$$
Then
$$
 C_b(p)=C_b+p(A_b+c L_b^{(1)})+O(p^2),
 \tag{6}
$$
where $A_b$ and $L_b^{(1)}$ are the averages of $a_b f_{i,\ell}$ and $Q_i$ at $(\ell_0,y_b)$ with exactly the weights defining $L$ in Section 2. The checker certifies
$$
 \begin{aligned}
 -0.269308245 &< A_2 < -0.269308244,
 &0.864104893 &< L_2^{(1)} < 0.864104894,\\
 -0.467727293 &< A_4 < -0.467727292,
 &0.817072731 &< L_4^{(1)} < 0.817072732 .
 \end{aligned}
$$
In particular the first correction is strictly negative for either geometry. In base four the maximizing phase is unique for all sufficiently small positive $p$. In base two the following proof locates every maximizer without asserting uniqueness.

## Localization and branch expansions

By continuity on the compact domain in Section 1 and uniqueness in Section 2, all maximizing pairs tend to $(\ell_0,y_b)$ as $p\downarrow0$. Indeed their values are at least $B_p(\ell_p,y_b)\to C_b$, so any subsequential limit must be a limiting maximizer. Near this pair only the leading active indices can contribute to the minimum by the uniform finite list and strict gaps. Their branches converge in value and first partial derivatives to $f_i$ there. To justify this, the sums and first derivatives converge uniformly on compact interior offset ranges by (5) of *Minimum width*, including the factor $j$ for the spacing derivative. The inverse arguments for these fixed indices stay in a compact positive interval, where $F_p'$ tends uniformly to the strictly positive derivative of $\sqrt{x}$. This proves the claim by implicit differentiation. Since the active spacing derivatives are all strictly negative at the limiting pair, they remain negative on a fixed neighborhood. Reducing the spacing to $\ell_p$ within that neighborhood at fixed maximizing offset is admissible and would strictly increase the minimum if the original spacing were larger. This proves the spacing assertion.

In the same neighborhood we have
$$
 B_{p,i}(\ell,y)=f_i(\ell,y)+cp Q_i(\ell,y)+O(p^2)
 \tag{7}
$$
uniformly in value and in first derivatives with respect to $\ell,y$. Indeed $F_p(x)=\sqrt x(1+cpx+O(p^2x^2))$ when $px$ is sufficiently small. Its derivative expansion has error $O(p^2x^{3/2})$ there by the analytic expansion of the normalized width at zero. Thus $S_p=S+cpP+O(p^2)$ also in first derivatives, since all polynomial moments are summable against the geometric weights. For terms with $p(y+j\ell)$ above the fixed expansion cutoff, (5) of *Minimum width* gives exponentially small tails for both the functions and first derivatives. The split estimates the differentiated series directly. Inverting at the bounded positive argument $\exp(i\ell)S_p$ gives (7) by the compact inverse expansion, or by substituting $X_i+cpQ_i$ into $F_p$ and differentiating the inverse identity. Only first derivatives of the remote rectangle sections enter this reasoning.

At the moving spacing this gives
$$
 B_{p,i}(\ell_p,y)=f_i(\ell_0,y)+p g_i(y)+O(p^2)
 \tag{8}
$$
in value and first offset derivative, since the limiting coefficients are smooth near the pair.

## Maximization after the perturbation

In base two, only branch $-8$ is active near the limiting pair. The limiting function has strictly negative second derivative at $y_2$ by the off-diagonal expansion in Section 1, differentiated on a compact interior interval. All maximizing offsets $y(p)$ are interior, so the first derivative in (8) vanishes there. The mean value theorem applied to $f_{-8,y}$ first gives $y(p)-y_2=O(p)$, then Taylor expansion gives
$$
 y(p)=y_2-p\,g_{-8}'(y_2)/f_{-8,yy}(\ell_0,y_2)+O(p^2).
$$
Substitution in (8) gives (6) since $f_{-8,y}(\ell_0,y_2)=0$.

In base four, branch $-2$ remains increasing and branch $-3$ decreasing in offset near the pair. Their difference has opposite signs at the ends of a fixed sufficiently small neighborhood, so their unique crossing is the only possible maximum there. Global localization gives uniqueness. The crossing condition gives
$$
 y(p)=y_4-p\frac{g_{-2}(y_4)-g_{-3}(y_4)}
                   {f_{-2,y}(\ell_0,y_4)-f_{-3,y}(\ell_0,y_4)}
             +O(p^2).
$$
At the crossing the common value equals the same fixed convex combination used in Section 2. Its limiting offset derivative is zero, so (8) yields the weighted correction (6). In either base the maximizing phase is $(C_b(p)+y(p))/\ell_p$ modulo one by (1). $\square$

# Interpretation and scope

Assume $s>0$, irrational $\sigma$, $0<p=\tau-\beta\le\tau\le1/54$, $\ell=(\ln b)/(3-2\tau)$ and the gauge $g(r)=r^p L(1/r)$ of *Exact supremum of suppressed interval widths*. For a lower height $h>0$ and convergents $m/Q$, set $l_Q=Q^{-1/p}$ and $U=l_Q/|\sigma-m/Q|$. Assume both tests
$$
 \sum_{Q:\,U^{-p}\le a}L(1/l_Q)=\infty\quad(a>0),\qquad
 \sum_{Q:P_Q>h/2} Qg(l_Q\min(1,U^{-(1-2p)}))<\infty ,
$$
with $P_Q$ the peak of the grouped maximum. A positive height is suppressed for a prescribed first sequence $\eta$ if the set of fixed second shifts $\xi$ having that exact limsup of
$$
 R^{-\beta}\big(R^3\Pr(X_{\eta_N,\xi}\le L_b+s/R)-c_b s^3\big),
 \qquad R=(\lambda_0 b^N)^{1/(3-2\tau)}
$$
has finite Hausdorff $g$-measure on some nonempty open arc. The translated probability samples the outer scale logarithmically in each block.

Let $\mathcal K$ be the compact nonempty divergent phase set of *Exact supremum of suppressed interval widths*, using $t_Q=\ln(Rl_Q/T_h)/\ell$ modulo one with $T_h=(h/m_0)^{1/p}$. For sufficiently small $p$, the greatest normalized width $\ln(H/h)/p$ of an entire open interval $(h,H)$ that one sequence can suppress equals
$$
 \min_{t\in\mathcal K}D_p(\ell,t)\le C_b(p).
$$
Thus (6) is the sharp upper extremum over spacings and compact phase data. Equality requires the smallest spacing and every phase of $\mathcal K$ to be maximizing there, and these conditions suffice. A singleton at a maximizing phase works in the scalar model. The guarantee across all phase sets studied in *Minimum width* takes the opposite phase extremum and gives smaller leading constants. A sequence attaining the maximum for its own fixed data has no other suppressed positive heights by *Rigidity outside a maximal suppressed interval*.

For $L=1$ a singleton prescription is compatible with the abstract continued fraction tests. Given the additive rotation $c_0$ in $t_Q=c_0-\ln Q/(p\ell)$ modulo one, target a phase $t$ by rounding the next partial quotient to put the next denominator within $Q/2$ of $\exp(p\ell(k+c_0-t))$ for a sufficiently large integer $k$. Requiring this target to exceed $2Q^{Q+1}$ gives both arithmetic tests and phase convergence as in *Stability rates*. These conditional examples do not establish the arithmetic type of either actual optimizer or independent control of its geometry and slope.

Independent uniform first shifts almost surely have no suppressed heights under the divergence test by *Exact positive heights*. Infinite local measure does not determine membership for a specified second shift. The original recursion keeps both shifts zero and shares the normalized limsup at that pair by *Dual sums*. No equidistribution on its prescribed orbit is assumed.

## Reproducibility

With Python 3.10 or later and assertions enabled, keep both checkers in the same directory and run

    python3 verify_phase_minimum.py | diff - phase-minimum-checks.txt
    python3 verify_phase_maximum.py | diff - phase-maximum-checks.txt

The second checker imports integer rounding routines from the first. It certifies the limiting brackets, active branches, derivative signs and coefficients of the first correction. The threshold for sufficiently small positive $p$ is existential. No second derivative bound for the positive-$p$ offset sum at rectangle breakpoints is assumed.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ and the approximation parameter $U$ are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
