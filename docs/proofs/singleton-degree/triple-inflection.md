When a second breakpoint approaches the moving inflection, a negative fractional term can create another local maximum. We first determine exactly when three positions tie in the local cubic problem. Realization by the original mesh is a separate question.

# A cubic with a single fractional term

Let $L>0$, $B,G,A\in\mathbb R$ and consider
$$
 P(y)=A y-y^3/6-L(G-y)_+^{3/2},\qquad y\ge B .
$$

**Proposition.** There are at most three global maximizers. All cases with three are obtained by the following construction and positive rescaling of the variable and value. Normalize the middle maximizer to $-1$ and choose
$$
 \sqrt2-1<x<1/2,\qquad
 z=\frac{(1-2x)(1+x)}{2(1-x)},\qquad
 G=-1+z,\quad A=x^2/2,\quad L=\frac{1-x^2}{3\sqrt z}.
 \tag{1}
$$
There is a unique $B<-1$ with $P(B)=P(-1)$. The three maximizing positions are $B,-1,x$.

**Proof.** On each side of $G$ the second derivative is strictly decreasing. To the left it is
$$
 -y-\frac{3L}{4\sqrt{G-y}},
$$
and to the right it is $-y$. Thus on each open piece there is at most one interior local maximum, necessarily of strictly negative second derivative. Indeed at a stationary inflection the derivative is negative on both sides. If $G$ is interior and a maximum, stationarity and the right-hand cubic require $G\ge0$. The right branch is then decreasing and the left derivative falls strictly to zero just before $G$. An earlier interior maximum on the left is impossible by strict decrease of the second derivative. This gives the bound including the possible domain endpoint.

A triple must therefore consist of $B$, an interior maximum $-m<G$ and another interior maximum $t>G$. We have $m>0$ by negative curvature on the left and $t>0$ by negative curvature on the right. Also $G<0$, since for $G\ge0$ the derivative would be negative from just after the first interior maximum through $G$ and decreasing thereafter. Replace $P(y)$ by $P(my)/m^3$ and use the same letters for its coefficients and boundary. Put $x=t/m$, $z=1+G$. Then $0<z<1$ and stationarity and equality of values give
$$
 A=x^2/2,\qquad
 3L\sqrt z=1-x^2,\qquad
 L z^{3/2}=(1-2x)(1+x)^2/6 .
$$
These imply (1) except for the lower bound on $x$. Strictly negative curvature at $-1$ gives $4z<1-x^2$, equivalent after substitution to $x^2+2x-1>0$.

Conversely (1) gives $0<z<1$ and all the displayed stationary and tie equations with negative curvature at both positions. There is just one earlier critical point on $(-\infty,-1)$, a strict minimum. Indeed $P'$ tends to $-\infty$ at the far left, is positive immediately before $-1$, and is strictly concave on $(-\infty,G)$. As $P$ tends to $+\infty$ at the far left, there is just one earlier crossing $B$ at the prescribed value. The function decreases strictly from $-1$ up to $G$ and the cubic on $[G,\infty)$ can attain its maximum only at $G$ or $x$. This proves the claim. $\square$

# Multiplicity at the adaptive inflection

**Theorem.** Fix a finite aspect $r\ge1$. Along any sequence of exceptional exponents $p\downarrow0$ with $\beta_p\to h=9/16$ in *Adaptive scaling of collapsing phase gaps*, there are eventually at most three maximizing phases. On any subsequence with three there must be both a lower and a higher increasing level, with both scaled locations tending to $h$. The higher one lies strictly between the middle maximizing position and the inflection of the fully continued objective.

We use the definitions in *The moving inflection and fine phase gap*, Section 2. In particular, with $g(s)=(s_+)^{3/2}$ put
$$
 f(s)=g(s)-g(s-1)-g(s-r)+g(s-1-r),\qquad
 Y=\ln\frac{\max f}{f(1+r)},\qquad Z_q=\ln\frac{\max f}{f(q)}
 \quad(q\in\{1,r\}).
$$
The objective in offset $y$ is $B_p(y)=G_p(S_p(y))+8\ell_p-y$ with $\ell_p=\ln(2)/(3-2p)$. Write $z_0=Y/p-j\ell_p$ for the center denoted $z$ in that paper. Use $\rho=Xp^2e^{-2Y/p}$, $u=(y-z_0)D^2/\rho$ with the adaptive factor $D$ of that paper. By (7) of *Adaptive scaling*, all maximizing $u$ tend to $h$. The offsets lie in the short interval where equality of objective values makes their phase distances equal to their offset distances divided by $\ell_p$. Thus the two counts agree.

If there is no higher level or if its scaled location stays a fixed positive distance from $h$, the theorem of *The moving inflection* gives exactly two maximizing phases eventually. Consequently any subsequence with at least three forces $r>r_0$ and the higher location to tend to $h$, since otherwise there is a separated further subsequence. Here $r_0$ is the coincident aspect with $f(1+r_0)=1$. In this remaining case $Z_r<Y<Z_1$. The single lower level must be in $\mathcal C_p$ since the adaptive boundary tends to $h$ and the empty maximum is $-\infty$. Thus $D=1$ and $\omega=\rho$. Write
$$
 \begin{aligned}
 \beta&=\beta_p=\gamma_r,\qquad \gamma=\gamma_1,\qquad
 \gamma_q=(Z_q/p-n_q\ell_p-z_0)/\rho,\\
 \Lambda&=\lambda_{r,p}\asymp_r e^{(Y-Z_r)/p}\to\infty,\qquad
 \lambda=\lambda_{1,p}\asymp_r e^{(Y-Z_1)/p}\to0 ,
 \end{aligned}
$$
where $n_q$ denotes a nearest mesh index. Both $\beta$ and $\gamma$ tend to $h$.

## Exact continuation and signs of derivatives

Set $N=1/(\kappa\rho^2)$, $y=z_0+\rho u$ and $\Psi(u)=N B_p(y)$. Use the two exact nonnegative inner corrections
$$
 E_q(y)=\frac{p e^{-n_q\ell_p}}{k(0)}
 \rho^{3/2}g(\gamma_q-u)L_q\!\left(\sqrt{p\rho(\gamma_q-u)_+}\right),
 \qquad
 \lambda_{q,p}=\frac{J_p L_q(0)\,p e^{-n_q\ell_p}}{\kappa k(0)\sqrt\rho}.
$$
Here $J_p=G_p'(S_p(z_0))\to J>0$. The $L_q$ are the analytic inverse factors with $L_q(0)>0$ in *The moving inflection*. Work throughout on a fixed small interval about $h$ contained in the positive axis. Define $W$ by replacing $S_p$ by $S_p+E_r$ in $\Psi$, and $F$ by replacing it by $S_p+E_r+E_1$. In particular $W=\Psi$ for $u\ge\beta$, and $F=W$ for $u\ge\gamma$.

The smooth function $F$ has
$$
 F''(u)=-1+\frac{3}{4\sqrt u}+O_r(p),\qquad
 F'''(u)=-\frac{3}{8u^{3/2}}+O_r(p).
 \tag{2}
$$
Indeed the proof of (7)–(9) of *The moving inflection* continues all nearest terms first. Here only the positive correction at $Y$ is restored, so the estimates for the regular part and this correction apply with $D=1$ and no higher term requiring separation. Thus $F$ has a unique inflection $a=h+O_r(p)$ on this interval and $F'''(u)\to-c$ whenever $u\to h$, with $c=8/9$.

For $s=\gamma-u>0$ we have uniformly
$$
 \begin{aligned}
 W-F&=-(1+o(1))\lambda s^{3/2},&
 W'-F'&=(1+o(1))\tfrac32\lambda \sqrt s,\\
 W''-F''&=-(1+o(1))\tfrac34\lambda s^{-1/2},&
 W'''-F'''&=-(1+o(1))\tfrac38\lambda s^{-3/2}.
 \end{aligned}\tag{3}
$$
For verification let $T(u)=(S_p+E_r+E_1)(z_0+\rho u)$, $E(u)=E_1(z_0+\rho u)$. In the $u$ variable, $T'=O_r(\rho)$ and $T'',T'''=O_r(\rho^2)$ by the regular bounds and the scaled positive correction in (7)–(9) of *The moving inflection*. The derivatives of $E$ of order $i\le3$ are $O_r(E/s^i)$ and those of $N J_p E$ have the corresponding leading terms from $\lambda s^{3/2}$ with relative errors $O_r(\sqrt{p\rho s})$, by analyticity of $L_1$. Now
$$
 W-F=-N E\int_0^1 G_p'(T-vE)\,dv .
$$
The integral is $J_p(1+o(1))$. For orders $1\le i\le3$ its $i$th derivative times $s^i$ is $O_r(\rho+E)=o(1)$ by the chain rule and bounded derivatives of $G_p$ through order four. The latter follow by analytic inversion of the peak expansion on the compact positive input range. This proves (3), even at distances smaller than any power of $p$.

On $u<\beta$, $\Psi$ is strictly concave by the upper curvature estimate (3) of *Adaptive scaling*. The strong term alone gives an upper bound $O_r(1)-(1-o(1))3\Lambda/(4\sqrt{\beta-u})$ almost everywhere and the first derivative is absolutely continuous. Also
$$
 \Psi'(u)-W'(u)=(1+o(1))\tfrac32\Lambda\sqrt{\beta-u}\qquad (u<\beta).
 \tag{4}
$$
For (4) use the same integral argument through order one for $E_r$, leaving $E_1$ in the objective. The inner first derivatives in $u$ are still $O_r(\rho)$ by the bounds through order one in *The moving inflection*. This works through $u=\gamma$.

## Counting the positions

There is at most one maximum in the portion $u\le\beta$. If $\gamma\le\beta$, the remaining open interval has strictly decreasing curvature by (2), hence at most one local maximum. If $\gamma>\beta$, each of $(\beta,\gamma)$ and the portion $u>\gamma$ has strictly decreasing curvature by (2)–(3). Each allows at most one interior local maximum, necessarily with negative second derivative. The point $\gamma$ could maximize only if $\gamma\ge a$ by stationarity and the right-hand curvature. In that case a maximum there excludes a later one by strict concavity, and excludes an earlier one in $(\beta,\gamma)$ because the derivative after such an earlier maximum stays strictly negative and decreasing up to $\gamma$. All maximizers are interior to the fixed neighborhood eventually. This proves the bound of three.

For a triple there must be one maximum in each of the two open intervals. The derivative after the middle one stays negative up to $\gamma$, so the last requires $\gamma<a$ and must be strictly beyond $a$. The middle maximum requires $W''(\beta)>0$, since otherwise $W$ would be strictly concave between $\beta$ and $\gamma$ and could not have both a middle maximum and an equally high point at or to the left of $\beta$. Indeed in that case $\Psi'$ would decrease strictly through $\beta$ up to $\gamma$. Thus $\beta$ itself cannot maximize by stationarity and positive right curvature. We conclude that
$$
 u_1<\beta<u_2<\gamma<a<u_3 . \tag{5}
$$
This proves the theorem. $\square$

# The geometry forced by a triple

All statements below are conditional on a sequence of triples. Set
$$
 \begin{aligned}
 m&=a-u_2,\qquad x=(u_3-a)/m,\qquad z=(\gamma-u_2)/m,\qquad
 x_*=\sqrt2-1,\\
 \sigma&=(\lambda/c)^{2/3},\qquad d=a-\beta,\qquad e=\beta-u_1,\qquad
 L_p=\lambda/(c m^{3/2}).
 \end{aligned}
$$
In particular $0<z<1$, $x>0$ and $d>m>0$. We will prove
$$
 \begin{aligned}
 \operatorname{dist}(x,[x_*,1/2])&=o(1),&
 z&=\frac{(1-2x)(1+x)}{2(1-x)}+o(1),\\
 L_p\sqrt z&=(1-x^2)/3+o(1),&
 m&=O(\sigma),\quad d\asymp\sigma,\quad e=O(d^4/\Lambda^2).
 \end{aligned}\tag{6}
$$
The ratio $m/\sigma$ can have zero as a formal limit in these equations. We treat that possibility separately.

## The two right positions

Stationarity gives $F'(u_3)=0$ and $F'(u_2)<0$ by (3). On the shrinking interval of interest $F''(v)=(c+o(1))(a-v)$ by (2). Integration from $a$ to each stationary position of $\Psi$ gives
$$
 F'(a)=(c+o(1))m^2x^2/2,\qquad F'(u_2)=F'(a)-(c+o(1))m^2/2.
$$
Thus $x\le1+o(1)$ before any use of the tie equation. For bounded $y$,
$$
 \frac{F(a+my)-F(a)}{c m^3}
 =\frac{x^2 y}{2}-\frac{y^3}{6}+o(1)
 \tag{7}
$$
uniformly by the same integration. At $u_2$ use (3) in the derivative identity first. This gives $3L_p\sqrt z=1-x^2+o(1)$ and hence $L_p\sqrt z=O(1)$. The penalty in the value identity can therefore also be estimated with an absolute $o(1)$ error after scaling, even if $L_p$ diverges. By (7) at $-1,x$ we get
$$
 L_p z^{3/2}=(1-2x)(1+x)^2/6+o(1).
$$
This forces $x\le1/2+o(1)$, so $L_p\sqrt z$ is bounded below by a positive constant. Division gives the formula for $z$ in (6) and $L_p\gg1$ gives $m=O(\sigma)$. Finally $W''(u_2)<0$ and (3) imply $4z\le1-x^2+o(1)$ after multiplying by $z/(cm)$. Substituting the formula for $z$ gives $x^2+2x-1\ge-o(1)$. This proves the first three assertions of (6).

## The left position and the scale of the boundary

By $W''(\beta)>0$ and (3),
$$
 (c+o(1))d>(1+o(1))\frac{3\lambda}{4\sqrt{\gamma-\beta}} .
$$
Since $\gamma-\beta<d$, this gives $d\gg\sigma$. If $d/\sigma\to\infty$ on a subsequence, then $m=o(d)$. Integration of (2) with $F'(a)=O(m^2)$ yields
$$
 F(\beta)-F(u_3)\sim c d^3/6 .
$$
But $F(\beta)-W(\beta)=O(\lambda d^{3/2})=o(d^3)$, contradicting $\Psi(\beta)=W(\beta)\le F(u_3)$. This proves $d\asymp\sigma$. The same curvature inequality now yields $\gamma-\beta\asymp d$.

By (3) and (5), $0<-W'(\beta)=O(d^2+\lambda\sqrt d)=O(d^2)$. On $[u_1,\beta]$ the upper bound $W''\le O(1)$ follows from (2)–(3). Thus (4) and stationarity give
$$
 \Lambda\sqrt e\le -W'(u_1)\le -W'(\beta)+O(e).
$$
Absorb the error as $\sqrt e/\Lambda\to0$ to obtain the last estimate in (6). Strict concavity on the left now gives
$$
 0<F(u_3)-W(\beta)=\Psi(u_1)-\Psi(\beta)
 \le -W'(\beta)e=O(d^6/\Lambda^2)=o(d^3).
 \tag{8}
$$
In fact $W''>0$ throughout $[u_1,\beta]$ by strict decrease to $W''(\beta)>0$ there. Thus (4) gives the relative refinement
$$
 e\sim\frac{4 W'(\beta)^2}{9\Lambda^2}
 \tag{9}
$$
even if the boundary slope is $o(d^2)$. Indeed the upper bound for $W''$ first gives $e=O(W'(\beta)^2/\Lambda^2)$ and then $W'(u_1)\sim W'(\beta)$.

# The limiting profiles and the two degeneracies

Pass to any subsequence with $x\to X_1\in[x_*,1/2]$. All position differences below convert to circular phase gaps by multiplication by $\rho/\ell_p$ since $D=1$.

## Three distinct positions on one scale

Suppose $x_*<X_1<1/2$. With $z_1,L_1,G_1$ from (1) at $X_1$ we have $z\to z_1$, $L_p\to L_1$ and $m/\sigma\to L_1^{-2/3}$. For bounded $y$,
$$
 \frac{W(a+my)-F(a)}{cm^3}
 \ \longrightarrow\
 P(y)=\frac{X_1^2 y}{2}-\frac{y^3}{6}-L_1(G_1-y)_+^{3/2}
 \tag{10}
$$
uniformly by (3) and (7). The first two derivatives converge locally uniformly away from $G_1$ by (2)–(3) and stationarity at $u_3$. The scaled boundary $-d/m$ is bounded and at most $-1$. Every limit $B$ satisfies $P(B)=P(-1)$ by (8) and $P''(B)\ge0$ by positive right curvature at $\beta$. Since $P''(-1)<0$, only the earlier crossing in the proposition is possible. Consequently
$$
 ((u_1-a)/m,(u_2-a)/m,(u_3-a)/m)\longrightarrow(B,-1,X_1).
$$
In particular the two successive gaps divided by $m$ tend to $-1-B$ and $1+X_1$. Formula (9) gives $e\sim4 c^2m^4 P'(B)^2/(9\Lambda^2)$ since the earlier crossing has strictly negative derivative.

## Coalescence on the left

Suppose $X_1=x_*$. Formula (10) still holds with $z_1=x_*/2$, $L_1=(1-x_*^2)/(3\sqrt{z_1})$ and $G_1=-1+z_1$. Now $P'(-1)=P''(-1)=0$ and $P'''<0$ to the left of $G_1$. Thus $P$ is strictly decreasing up to $-1$. There is no earlier crossing and (8) forces $d/m\to1$. The scaled positions tend to $(-1,-1,x_*)$.

There is a finer law for the first two positions even in this degeneracy. Let $a_2$ be the unique zero of $W''$ in $(\beta,u_2)$, which exists by the strict signs and monotonicity already proved. Set $\delta_2=a_2-\beta>0$. On $[u_1,u_2]$, $\gamma-u\sim z_1 m$ uniformly by (6) and $d/m\to1$. Therefore (2) and (3) give
$$
 W'''(u)\longrightarrow-c_2,\qquad
 c_2=c\left(1+\frac{3L_1}{8z_1^{3/2}}\right)
     =c\left(1+\frac1{2z_1}\right).
$$
The local tie calculation in *The moving inflection*, (1)–(2), now applies on this shrinking interval with $F$ there replaced by $W$. To verify the relative conclusion directly, write $w=u_2-\beta=o(m)$. Then $W''(u)=(c_2+o(1))(a_2-u)$ on the interval and $-W'(\beta)=O(w^2)$ since $W'(u_2)=0$. By (9) the gain $W(u_2)-W(\beta)$ is $O(w^6/\Lambda^2)$. On the other hand
$$
 W(\beta)-W(u_2)=\int_\beta^{u_2}(v-\beta)W''(v)\,dv
 =c_2(\delta_2 w^2/2-w^3/3)+o(w^3).
$$
It follows that $w\sim3\delta_2/2$ and integration gives $-W'(\beta)\sim3c_2\delta_2^2/8$. Thus
$$
 u_2-u_1\sim 3\delta_2/2,\qquad
 e\sim c_2^2\delta_2^4/(16\Lambda^2),\qquad
 u_3-u_2\sim(1+x_*)m .
$$

## Coalescence on the right

Suppose $X_1=1/2$. Then $z\to0$ and $L_p\sqrt z\to1/4$. Consequently $m=o(\sigma)$ and
$$
 \gamma-u_2\sim\frac{m^4}{16\sigma^3},\qquad
 u_3-u_2\sim3m/2.
$$
Scale now by $\sigma$. Since $F'(a)=O(m^2)$ and $\gamma-a=O(m)$, the analogue of (10) is
$$
 \frac{W(a+\sigma y)-F(a)}{c\sigma^3}
 \ \longrightarrow\ -y^3/6-(-y)_+^{3/2}.
$$
The convergence is uniform on compact sets and includes the first derivative by (3). The boundary $-d/\sigma$ stays bounded and bounded away from zero. By (8) its limit must be the unique negative zero $-6^{2/3}$. Hence the scaled positions tend to $(-6^{2/3},0,0)$ and $u_2-u_1\sim 6^{2/3}\sigma$. Using the derivative at that zero in (9) gives $e\sim c^2 6^{2/3}\sigma^4/\Lambda^2$. Neither endpoint analysis needs a lower bound on a splitting scale in terms of $p$.

# Checks and interpretation

Run with assertions enabled and Python 3.10 or later in the proof directory.

    python3 verify_moving_inflection.py | diff - moving-inflection-checks.txt
    python3 verify_triple_inflection.py | diff - triple-inflection-checks.txt

The second checker uses $y=G-zw^2$ with $w\ge1$ in the normalized cubic (1). The earlier crossing is the root above one of the following polynomial, from removal of the double root at the middle maximum.
$$
 \begin{aligned}
 6(P(y)-P(-1))&=z(w-1)^2 Q(w),\\
 Q(w)&=z^2(w^4+2w^3-2w-1)+3z(w+1)^2+(x^2-1)(2w+1).
 \end{aligned}
$$
The code brackets that crossing and the zero of $P''$ to the left of $-1$ by 160 steps of rational bisection after finding a sign change. It verifies the signs at the enclosures, their ordering and the exact stationary and equal-value equations. There are 85 interior profiles and 13 pairs approaching the endpoints, with 555 checks of the factorization. At the lower end it encloses the ratio of $-1-B$ to the distance from $B$ to the nearby inflection, checking approach to $3/2$. At the upper end it checks the cube $(-B)^3/L^2$ against $36$ and $16 L^2z$ against one. These tests concern the model only.

## Scope

The theorem is scalar at $\tau=p$, $\beta=0$ in the height notation, separate from the adaptive boundary $\beta$ used above. The count applies along exceptional sequences at the adaptive inflection, including when the higher level is arbitrarily close. The cubic has actual triples, but our constraints on the mesh are necessary conditions and do not establish the existence of an exponent with three maximizing phases. We make no assertion about the number of exceptional exponents at a given index or full spectrum for the square. No aspect or arithmetic type is assigned to either actual optimizer. No equidistribution is assumed for an admissible block orbit.

The arithmetic interpretation has a separate gauge on shifts. Retain the assumptions of *Generic law*, Section 6, including irrational $\sigma$, fixed positive $s$ and lower height $h$ in that setting, divergence at every positive cutoff and summability for the grouped peaks above $h/2$. For a prescribed first sequence, suppression means finite Hausdorff measure in the shift gauge on some open arc of fixed second shifts at the specified exact limsup height. By *Exact supremum of suppressed interval widths*, the supremal normalized width $\ln(H/h)/p$ obtainable by choosing the first sequence equals the minimum of the scalar phase width over the nonempty compact divergent phase set. Write $\mathcal M(r,p)$ for the set of maximizing phases. Each nonempty compact subset of $\mathcal M(r,p)$ thus gives the scalar maximum. In particular either extreme singleton and the pair are possible abstract phase sets at any exceptional exponent. For the pure power gauge the continued fraction examples of *Generic law* allow each such finite prescription separately at fixed exponent, with arbitrarily rapid denominator growth.

Under the divergence test almost every sequence of independent uniform first shifts has no suppressed height by *Exact positive heights*. Infinite measure on every open arc does not imply membership of any particular second shift. By *Dual sums* the original recursion uses the pair of zero shifts. Neither the abstract examples nor the result on independent first shifts classifies that pair.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ above are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
