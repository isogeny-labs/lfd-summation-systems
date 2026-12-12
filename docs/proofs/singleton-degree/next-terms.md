# Exact maximizing intervals

Use the original limiting densities $f_b$ for $b=2,4$ with the interior endpoint values on $[L_b,C_*]$ as in *Modulus*. Let $c=z_c$ be the contact between prices six and seven in *Regularity*, and write $A$ and $E$ for the analytic factors in (2) there. In particular $A$ is the weighted area for price six alone. Set $\kappa_4=3E(0)/2$ and $\kappa_2=2\kappa_4$.

**Theorem.** For every sufficiently small $\delta>0$ the unique unordered pair maximizing $|f_b(y)-f_b(x)|$ subject to $|y-x|\le\delta$ is $\{c-\delta,c\}$ for both laws. In particular
$$
 \frac{\omega_2(\delta)}2=\omega_4(\delta)
 =\kappa_4\sqrt\delta+A''(c)\delta
     +\frac52 E'(0)\delta^{3/2}+O(\delta^2). \tag{1}
$$

The new coefficients satisfy
$$
 \begin{aligned}
 558253.60 &< A''(c) < 558253.68,\\
 -88146465540.58 &< \tfrac52 E'(0)<-88146465540.54 .
 \end{aligned} \tag{2}
$$
Thus the normalized modulus approaches its limit from above. The argument gives existence of a common small-distance range, without a numerical lower bound on its length.

## Excluding the rest of the support

Maximizers exist by continuity and compactness. By *Regularity* the tails satisfy $p_2=2p_4$ near $c$ since $c>z^\dagger$. Differentiating $p_4(c-t)=A(c-t)+t^{3/2}E(t)$ for $t>0$ gives
$$
 f_4(c-t)=-A'(c-t)+\tfrac32\sqrt t\,E(t)+t^{3/2}E'(t).
 \tag{3}
$$
On the right $f_4=-A'$. Thus the proposed pair gives the expansion on the right of (1) for the signed difference $f_4(c-\delta)-f_4(c)$, positive for small $\delta$. The ratio-two difference is exactly twice this value.

Fix any open neighborhood of $c$. If arbitrarily short maximizing pairs escaped it, a sequence with $\delta\downarrow0$ would have a subsequence with both points tending to a common $v$ outside that neighborhood. By (2) of *Expansions*, near $v$ the density is Lipschitz plus at most one term $A_{b,-}(v)\sqrt{(v-z)_+}$, as all other terms are smooth there. Take the coefficient to be zero for an unlisted point, including either endpoint. Since the square root of the positive part is half-Hölder with constant one, the limsup of the absolute difference divided by $\sqrt\delta$ is at most $|A_{b,-}(v)|$. The directed table in *Constants* bounds this by $288606$ for ratio four and $577212$ for ratio two, strictly below $\kappa_b$ in each case. This contradicts the lower bound from the proposed pair. Thus every maximizing pair is in the chosen neighborhood once $\delta$ is small enough.

## Strict optimization near the contact

Fix $b$ and write $f=f_b$. Bound $|f'|$ on a small open interval immediately to the right of $c$ by $M$. On the left, analyticity in (3) yields
$$
 f'(c-t)=-\frac{\kappa_b}{2\sqrt t}+O(1),\qquad
 f''(c-t)=-\frac{\kappa_b}{4t^{3/2}}+O(t^{-1/2}).
$$
Choose a neighborhood so short that $-f'>M+1$ and $f''<0$ on its left half. Apply the localization just proved, also requiring $\delta$ shorter than either half. Among intervals ending at or below $c$, moving any positive length interval toward $c$ strictly increases its drop by strict concavity. Extending the length to $\delta$ at fixed right endpoint $c$ strictly increases it again if needed. Continuity gives these comparisons up to $c$.

For an interval $[c-s,c+r]$ with $s\ge0$, $r>0$, $s+r\le\delta$, its absolute difference is at most
$$
 f(c-s)-f(c)+Mr < f(c-\delta)-f(c),
$$
since the extra left segment gains at least $(M+1)(\delta-s)$. An interval wholly on the right gains at most $M\delta$. This proves uniqueness and (1). $\square$

## Consequence for the corrected derivative

At $c$ all terms removed in *Corners* and *Expansions* other than the leading square root are analytic locally, since their centers are distinct from $c$. In particular the corrected remainder $T_4$ satisfies
$$
 T_4'(c-t)-T_4'(c)=-\tfrac{15}4 E'(0)\sqrt t+O(t),
$$
and the corresponding leading coefficient doubles for $T_2$. By (2) this term is nonzero. Consequently the global $C^{1,1/2}$ conclusion of *Corners* is sharp for both functions, even locally at $c$.

# The next contact coefficient

Use the analytic equality curve $x=X(q)$ and its restricted value $M(q)=F_6(q,X(q))$ from *Regularity*. Put $u=q-q_c$ and write
$$
 M(q_c+u)=c+m_2u^2+m_3u^3+m_4u^4+O(u^5),\qquad m_2<0.
$$
Let $Q$ invert $v=\operatorname{sgn}(u)\sqrt{c-M(q)}$ near zero. Then $Q(v)=q_c+dv+ev^2+\ell v^3+O(v^4)$, where comparing powers through four in $c-M(Q(v))=v^2$ gives
$$
 d=(-m_2)^{-1/2},\qquad
 e=\frac{m_3d^2}{-2m_2},\qquad
 \ell=\frac{m_2e^2+3m_3d^2e+m_4d^4}{-2m_2d}.
$$

Put $I(r)=1-r+r\ln r$ and $w(q,x)=1/(xI(2q)\ln 2)$. Evaluate $w$ and the price derivatives below at $(q,X(q))$. For $j=6,7$ write $u_j=1/F_{j,x}$ and let $x_j$ solve $F_j(q,x_j)=M(q)-s$ near $X$. The vertical slopes are positive at contact. By implicit differentiation
$$
 x_j=X-u_j s-\tfrac12 F_{j,xx}u_j^3s^2+O(s^3).
$$
Integrating the weight from $X$ to $x_j$ gives $-wu_j s+D_j s^2+O(s^3)$ with
$$
 D_j=-\tfrac12 wu_j^2(F_{j,xx}u_j+1/X),
$$
since $w_x=-w/X$. Thus for the extra vertical integral $sB(q,s)$ from $x_7$ to $x_6$,
$$
 \begin{aligned}
 B(q,0)&=w(u_7-u_6)=b_0+b_1u+b_2u^2+O(u^3),\\
 b_s&=B_s(q_c,0)=(D_6-D_7)(q_c).
 \end{aligned}
$$
In the fixed-interval formula of *Regularity*,
$$
 E(t)=\int_{-1}^1 (1-y^2) B(Q(\sqrt t\,y),t(1-y^2))Q'(\sqrt t\,y)\,dy,
$$
the coefficient of $v^2$ in $B(Q(v),0)Q'(v)$ is $3\ell b_0+3de b_1+d^3 b_2$. The linear term integrates to zero by oddness. Integrating $y^2(1-y^2)$ and $(1-y^2)^2$ gives
$$
 E(0)=\tfrac43 d b_0,\qquad
 E'(0)=\tfrac4{15}(3\ell b_0+3de b_1+d^3 b_2)+\tfrac{16}{15}d b_s. \tag{4}
$$
This requires the fourth-order restriction of the common value and only the second-order restriction of each reciprocal slope.

# The smooth contribution

Choose the rational center $P=(0.5652701123,0.3104185332)$. The checker verifies $F_6(P)>c$. For each of the four directions
$$
 D(t)=(1,t),\ (t,1),\ (-1,t),\ (t,-1),\qquad -1\le t\le1,
$$
write $F(r,t)=F_6(P+rD(t))$ and use $w(r,t)$ for the weight at the same point. Let $R(t,z)>0$ be the boundary radius where $F(R,t)=z$. Near $c$ the superlevel set is compactly contained up to closure in the rectangle of *Regularity*. Strict concavity gives a unique boundary on each ray with $F_r<0$. The radii are analytic up to each parameter endpoint and the four sectors cover the set without overlap except on their edges. The absolute Jacobian is $r$. Hence
$$
 A(z)=\sum_D\int_{-1}^1\int_0^{R(t,z)} r w(r,t)\,dr\,dt .
$$
At fixed $t$ we have $R_z=1/F_r$ and $R_{zz}=-F_{rr}/F_r^3$. Differentiation on the compact intervals gives
$$
 A''(c)=\sum_D\int_{-1}^1 H_D(t)\,dt,\qquad
 H_D(t)=\frac{w+R w_r}{F_r^2}-\frac{R w F_{rr}}{F_r^3}, \tag{5}
$$
evaluated at $r=R(t,c)$. In particular the smooth density slope for ratio four at $c$ is $-A''(c)$. The sign in (1) comes from approaching from the left.

## Enclosing the integrals

Use 64 equal panels on each face. For a panel with center $m$ and half-length $h=1/64$, set $a=h\sqrt{3/5}$ and abbreviate $H_D$ to $H$. The enclosure is
$$
 \frac h9\big(5H(m-a)+8H(m)+5H(m+a)\big)
 +\frac{8h^7}{175}\left[\frac{H^{(6)}}{6!}\right]_{[m-h,m+h]}, \tag{6}
$$
where brackets enclose the range. Indeed the weighted sum integrates every polynomial of degree at most five exactly by moments. Apply it to the degree-five Hermite interpolant matching values and first derivatives at the three nodes. The pointwise remainder is the sixth derivative divided by $6!$ at an intermediate point times $((t-m)^3-a^2(t-m))^2$. This last factor is nonnegative with integral $8h^7/175$, proving (6).

For either a node enclosure or a full panel $J$, take a midpoint $m_0\in J$ and a trial radius $r_0$ from floating-point bisection. Only the following directed tests validate this guess. Take a radius interval $S=[r_0-\eta,r_0+\eta]$ with $\eta$ about $10^{-12}+\max_{t\in J}|t-m_0|/80$. Check positivity and containment of the image box in the rectangle of *Regularity*. Enclose the spatial gradient there by its center value at $P+r_0D(m_0)$ plus the interval Hessian times the displacement box. This gives upper bounds $-L<0$ on $F_r$ throughout and
$$
 |F(r_0,t)-c|\le |F(r_0,m_0)-c|+
 r_0\sup|\nabla F_6\cdot D'|\ |t-m_0| < L\eta
$$
for $t\in J$. Thus the endpoint signs bracket $R(t,c)$ for the entire interval.

For the sixth derivative bound, expand in an increment of $t$ about any point of $J$. Start the radius series with $S$. At each order $k=1,\ldots,6$ substitute the earlier coefficients and zero at order $k$ into $F(R(t,c),t)-c$. Divide the negative of the resulting coefficient by $F_r$ to obtain the next radius coefficient, since its multiplier is exactly $F_r$. Substitute the completed series into (5) and use the sixth coefficient directly in (6). This uses derivatives of $F_6$ through order eight. At each quadrature node only the constant term is needed.

## Reproduction and tails

Run with Python 3.10 or later and assertions enabled in the proof directory.

    python3 verify_next_terms.py | diff - next-terms-checks.txt

The calculation uses the contact box in *Regularity*, integer intervals in units of $2^{-240}$ from *Maximizer*, and the logarithm and square root enclosures of *Switches* and *Comparison*. To reproduce (4), solve the residual equation $R_6(q,X(q))=0$ by the same coefficient recursion as for the radius, dividing by $R_{6,x}$, through order four. The script checks the earlier curvature and $E(0)$ enclosures as well as (2).

All series use ordinary Taylor coefficients. For index $k$ the bivariate table multiplies coefficients of $(1-q)q^k$ and $(2^k-2^{-j})x(\exp(-2^kx)-\mathbf1_{k<0})$ for price $j$, omitting the outer factors for the residual. For $k\ge10$, $0.552<q<0.580$ and $0.289<x<0.331$, the absolute contribution to any coefficient through total order eight is bounded by
$$
 4 k^8 2^{9k}\exp(-0.289\cdot 2^k).
$$
Indeed the binomial coefficients are bounded by $k^8$, the remaining powers of $q$ by one, and each derivative in $x$ contributes at most a factor $2^k$ before factorial division. The bound at ten is below $10^{-90}$ and the ratio of successive bounds is below $1/2$ thereafter. For instance use $\exp(1)>2.7$. The checker adds $[-10^{-50},10^{-50}]$ per table entry for this whole tail. The call for the center gradient uses the earlier error bound of *Maximizer*.

# Scope

These statements concern the original recursion under the iterated limit of *Distribution*. First take the field limit for every fixed multiplier $\beta$. Then sample $\ln(\beta A/p)=\lambda_0 b^N U$ with density $1/(u\ln b)$ on $[1,b]$ for $U$ and take $N\to\infty$. Only then take the distance in the modulus to zero. There is no density estimate at finite $N$ or simultaneous growth theorem for multiplier and field degree. The adjustable recursion has a point mass at $C_*$ in its corresponding limit.

At fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A proportion tending to one of ordered tuples have distinct members and vanishing error. These results do not describe the distribution of exceptional choices. Each step has at least $2^{n^2/4-O(n^{1.96})}$ accepted choices. Each sibling extends its parent, contains the common seed, preserves the prescribed unrestricted solution orbit and may be the next parent. The regime is $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

The degree statements of *Conditioned* apply to every sibling for arbitrary offsets and nonzero $b_*,c$. Intersect the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/c^2)$. An empty intersection gives the unit by degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are exactly the pullbacks of affine forms vanishing on compatible labels, and the iterative Boolean degree for a reduced basis is $\Omega((n/\log n)^{1/3})$ in every binary basis and monomial order. The proof and its dependencies await independent mathematical review.
