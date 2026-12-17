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

# Expansion and sign of the correction

In the rectangle coordinate of *Worst-case gauge law* let $f(x)$ be the central profile with its positive constant factor removed. Around its maximizer $x_0$ it has the analytic expression
$$
 f(x)=x^{3/2}-(x-a)^{3/2}-(x-b')^{3/2},\qquad
 b'<x_0<a+b',\quad 0<a\le b'.
$$
The reversal and translation of this coordinate preserve widths. Write $f_j=f^{(j)}(x_0)$ and
$$
 -\ln(f(x_0+v)/f_0)=A v^2+B v^3+C v^4+O(v^5),
 \quad
 A=-\frac{f_2}{2f_0}>0,\quad B=-\frac{f_3}{6f_0},\quad
 C=-\frac{f_4}{24f_0}+\frac{A^2}{2}.
$$
The signed square root of this logarithmic deficit is an analytic function of $v$ with derivative $\sqrt A$ at zero. Its local inverse evaluated at $\pm\sqrt y$ gives the two displacements at height $f_0\exp(-y)$. Subtracting the two Taylor series cancels even terms and gives
$$
 W_0(y)=k(0)\sqrt y(1+c y+O(y^2)),\qquad
 k(0)=2/\sqrt A,\qquad
 c=\frac{5B^2}{8A^3}-\frac{C}{2A^2}.
 \tag{6}
$$

**Sign.** In fact $c<-1/4$ for every nondegenerate rectangle. Let $u=\sqrt{x_0-a}$, $v=\sqrt{x_0-b'}$. The stationary equation gives $\sqrt{x_0}=u+v$. For $Q_j=u^{-j}+v^{-j}-(u+v)^{-j}$ we have
$$
 f_2=-3Q_1/4,\qquad f_3=3Q_3/8,\qquad f_4=-9Q_5/16.
$$
By Cauchy–Schwarz, $(u^{-3}+v^{-3})^2\le (u^{-1}+v^{-1})(u^{-5}+v^{-5})$. Convexity gives $Q_j\ge(1-2^{-j-1})(u^{-j}+v^{-j})$. Hence
$$
 \frac{f_3^2}{f_2 f_4}=\frac{Q_3^2}{3Q_1 Q_5}
 \le\frac13\cdot\frac43\cdot\frac{64}{63}<\frac35 .
$$
This is exactly the strict inequality needed for $c+1/4<0$ upon substitution in (6).

## Uniform branch expansions

Write $R=R_0(\ell)$ and define
$$
 P=\sum_{j\ge1}\exp(-j\ell)(j\ell)^{3/2},\qquad
 X_i=\exp(2i\ell)R^2 .
$$
For every fixed finite set of indices $i$, the crossing $d_{p,i}$ of the corresponding term in (2) with $R_p$ satisfies, uniformly over $I_b$,
$$
 d_{p,i}=X_i-i\ell+2c p X_i(P/R-X_i)+O(p^2).
 \tag{7}
$$
The derivative in $p$ at fixed spacing also equals $2c X_i(P/R-X_i)+O(p)$.

Indeed, (6) gives $F_p(x)=\sqrt x(1+cpx+O(p^2 x^2))$ when $0\le px\le\delta$ for a small fixed $\delta$. The power series after factoring out $\sqrt{x}$ permits termwise differentiation there, with derivative error $O(p x^{5/2})$. Thus
$$
 R_p=R+c p P+O(p^2),\qquad \partial_p R_p=cP+O(p).
$$
For the omitted indices $j\ell>\delta/p$ the exponentially weighted tails of both expansions are smaller than any power of $p$, using (5) and $p\,\partial_p F_p(x)=xF_p'(x)-F_p(x)/2$. These estimates concern sums of derivatives at fixed $p$, so the splitting point need not be differentiated. At the crossing we solve $F_p(d_{p,i}+i\ell)=\exp(i\ell)R_p$. The limiting argument $X_i$ stays in a compact positive range. Expanding and differentiating this implicit equation proves (7), since $F_p'$ tends uniformly there to $1/(2\sqrt x)$ with error $O(p)$ by (6).

Only a fixed finite list of indices can attain (2) for small $p$ by the compactness and tail bounds in Sections 1 and 2. Therefore taking the minimum of the expressions in (7) on such a list gives $d_p$ with uniform error $O(p^2)$, even near tied branches. At a leading minimizer, comparison with its preceding sample at $p=0$ gives $X_i\le\ell/(1-\exp(-2\ell))$. On the other hand
$$
 P/R\ge\ell/(1-\exp(-\ell)).
$$
Indeed $P/R$ is the average of $j\ell$ under geometric weights on $j\ge1$ tilted by the increasing factor $\sqrt{j\ell}$. The tilt cannot decrease the mean by nonnegativity of the covariance of two increasing functions. Thus the first correction on each leading minimizing branch is strictly negative, uniformly on its minimizing set.

# Spacing monotonicity and certified constants

On the entire interval $I_b$, the unique minimizing index in (4) is $i=-7$ for $b=2$ and $i=-2$ for $b=4$. For these two indices respectively write $i_b=i$. The function $d_p(\ell)$ is strictly decreasing in $\ell$ throughout $I_b$ for sufficiently small $p$, and strictly decreasing in $p$ at fixed $\ell$ in the same range.

**Proof.** We give the integer certificate below. For each interval it verifies
$$
 X_k-k\ell > X_{i_b}-i_b\ell+1/100\quad(k=i_b\pm1),\qquad
 2 X_{i_b}(i_b+R'/R)-i_b<-2.
 \tag{8}
$$
The first test suffices because $X_i-i\ell$ is strictly convex in real $i$. The second expression is the spacing derivative of the winning branch at zero. The strict gap and the finite list of contenders give the same unique branch for all sufficiently small $p$. By (5), the differentiated series for $R_p$ in $\ell$ converges uniformly to the differentiated limiting series, since each term incurs only an extra factor $j$ multiplying the weighted width and its derivative. Implicit differentiation of the branch crossing thus gives uniform convergence of the spacing derivative to that in (8). This proves strict decrease. Strict decrease in $p$ follows from (7) and the uniform sign just proved. $\square$

In particular put $\ell_b^+=27\ln(b)/80$. The least leading constants satisfy
$$
 \begin{aligned}
 2.1526271344&<d_0(\ell_2^+)<2.1526271345,\\
 1.4128253936&<d_0(\ell_4^+)<1.4128253937 .
 \end{aligned}
 \tag{9}
$$
The enclosures are for the leading terms. For small positive $p$ the least value over admissible spacings is $d_p(\ell_b^+)$, with the correction (7) evaluated there. This endpoint is allowed by taking $\tau=1/54$ and $\beta=\tau-p$. We make no claim that the leading lower decimals in (9) remain lower bounds at positive $p$.

## Details of the certificate

Enclose $\ln2$ by the first forty terms of $2\operatorname{arctanh}(1/3)$ and a geometric remainder. Subdivide each enclosing spacing interval into sixteen boxes. In each box $[l,r]$ sum the first 259 terms of $R$ by taking the lower products $\exp(-jr)\sqrt{jl}$ and upper products $\exp(-jl)\sqrt{jr}$. For the lower bound on the first moment $M=\sum j\exp(-j\ell)\sqrt{j\ell}$ use the same lower products multiplied by $j$. Both tails from $N=260$ are bounded by $7N^2(4/5)^N$ since $\ell>0.23$ gives $\exp(-\ell)<4/5$ and the ratio of successive bounds $j^2(4/5)^j$ is below $6/7$. Use
$$
 R'/R=1/(2\ell)-M/R
$$
to enclose the derivative from above, first checking that $i_b+R'/R$ is negative and then using the lower bound for $X_{i_b}$ in its product with that factor.

The checker uses integer square roots and outward rounding on a grid of step $10^{-36}$. For $\exp(-x)$ it brackets $\exp(-x/2^{64})$ between $1-x/2^{64}$ and $(1+x/2^{64})^{-1}$ and squares the bounds outward 64 times. It checks (8) on each box and (9) on separate enclosures of the right endpoints.

# What is guaranteed

For the arithmetic interpretation fix $s>0$, irrational $\sigma$, $0<p=\tau-\beta\le\tau\le1/54$, $\ell=(\ln b)/(3-2\tau)$, a lower height $h>0$ and the gauge $g(r)=r^p L(1/r)$ of *Exact supremum of suppressed interval widths*. For convergents $m/Q$ let $l_Q=Q^{-1/p}$, $U=l_Q/|\sigma-m/Q|$ and $P_Q$ be the peak of the grouped maximum. Assume
$$
 \sum_{Q:\,U^{-p}\le a} L(1/l_Q)=\infty\quad(a>0),\qquad
 \sum_{Q:P_Q>h/2}Qg(l_Q\min(1,U^{-(1-2p)}))<\infty .
$$
A positive height is suppressed for a prescribed first sequence $\eta$ when the set of fixed second shifts $\xi$ with that exact limsup for
$$
 R^{-\beta}\big(R^3\Pr(X_{\eta_N,\xi}\le L_b+s/R)-c_b s^3\big),
 \qquad R=(\lambda_0 b^N)^{1/(3-2\tau)}
$$
has finite Hausdorff $g$-measure on some nonempty open arc. Here the probability uses logarithmic sampling of the outer scale. Set $T_h=(h/m_0)^{1/p}$ and take the divergent phase set $\mathcal K$ of the classes $\ln(Rl_Q/T_h)/\ell$ modulo one as in that paper.

For sufficiently small $p$, the greatest $\ln(H/h)/p$ for which one can choose a sequence suppressing all of $(h,H)$ is $\min_{t\in\mathcal K}D_p(\ell,t)$. Consequently every such phase set permits at least $d_p(\ell)$, with equality precisely when $\mathcal K$ contains $t_p(\ell)$ by uniqueness and compactness. This guarantee takes the minimum over all nonempty compact phase sets. The maximum studied in *Sharp order of suppressed interval widths* instead optimizes the phase for the widest possible scalar window. Here a sequence can depend on the data and the lower height.

For the full phase circle, $H_*=h\exp(p d_p(\ell))$ and *Stability rates*, (5), gives $E(e)\asymp e$ as $e=\ln(H_*/H)\downarrow0$. Indeed the set of small left displacements contains $e$ itself. Here $E(e)$ is the supremum over sequences suppressing $(h,H)$ of the outer logarithmic measure of all other suppressed heights. This is an extremal statement at fixed $p$. At the maximum every attaining sequence has no suppressed height outside the open interval by *Rigidity outside a maximal suppressed interval*.

For $L=1$, abstract continued fractions can satisfy both tests and have a full phase circle by targeting successively finer nets with the next denominator larger than $Q^{Q+1}$, as in *Stability rates*. This illustrates sharpness conditionally. We have not assigned an arithmetic type to either actual optimizer. Under the divergence test almost every sequence of independent uniform first shifts has no suppressed heights by *Exact positive heights*. Infinite local measure does not settle membership for a particular second shift. The original recursion uses zero shifts and shares the normalized limsup at that pair by *Dual sums*. No equidistribution on its prescribed orbit is assumed.

## Reproducibility

With Python 3.10 or later and assertions enabled, run

    python3 verify_stability_rates.py | diff - stability-rates-checks.txt
    python3 verify_phase_minimum.py | diff - phase-minimum-checks.txt

The second checker certifies (8) and (9). The analytic persistence and expansion arguments rely on the proofs above. The threshold for sufficiently small $p$ is existential.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ and the approximation parameter $U$ are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
