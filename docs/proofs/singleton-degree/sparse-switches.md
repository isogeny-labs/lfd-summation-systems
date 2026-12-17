# A determinant bound near a drifting line

For each fixed finite rectangle, only a bounded number of indices per doubling need to be set aside to obtain a sharp base-two switch law. Section 3 gives the explicit count, including the square and the rectangle with coincident breakpoint levels. The argument uses the curvature contributed by the first correction to the normalized offset.

The breakpoint test in *Generic law of the base-two switches* involves distances to integers of an almost affine sequence. A nonzero inverse-linear correction makes the following estimate possible even when the affine part is rational. Write $\|u\|$ for distance to the nearest integer.

**Lemma.** Suppose that a real sequence has the expansion
$$
 T_j=\lambda j+\mu+\frac{b}{j}+\frac{c}{j^2}+\frac{d}{j^3}+O(j^{-4}),
 \qquad b\ne0 .
 \tag{1}
$$
Let $K=\lceil(4|b|)^{1/3}\rceil$. For every sufficiently large $N$, at most $2K$ integers $j\in[N,2N]$ satisfy $\|T_j\|<j^{-4}$. In particular there are $O(\log N)$ such indices up to $N$. The onset and implied constant can depend on the sequence.

**Proof.** Let $F(x)=\lambda x+\mu+b/x+c/x^2+d/x^3$. For each qualifying $j$ choose its nearest integer $m_j$ to $T_j$, so $m_j=F(j)+O(N^{-4})$. On $[N,2N]$ the second derivative of $F$ has constant sign for large $N$ and
$$
 \frac{|b|}{16N^3}\le |F''(x)/2|\le \frac{2|b|}{N^3}.
$$
Suppose three qualifying integers $i<j<k$ lie in a subinterval of length $N/K$. Put $V=(j-i)(k-j)(k-i)$. Divide the determinant with rows $(1,h,m_h)$ for $h=i,j,k$ by $V$. The result is the second divided difference of the ordinates. Replacing $m_h$ by $F(h)$ changes it by $O(N^{-4})$ because each error is divided by a product of two nonzero integer differences. The new divided difference equals $F''(\xi)/2$ for some $\xi\in(i,k)$ by subtracting the quadratic interpolant and applying Rolle's theorem twice. Hence the original determinant is nonzero. But its absolute value is at most
$$
 (N/K)^3\big(2|b|N^{-3}+O(N^{-4})\big)\le 1/2+O(N^{-1})<1,
$$
contradicting integrality. Cover by $K$ equal subintervals and then sum over dyadic ranges. $\square$

Only a bound on the remainder in (1) at integer arguments was used. This will allow the number of retained terms at the center to change with $j$. The lemma bounds failures of a sufficient test, without asserting that the switch law fails at those indices.

# The center of the switching window

Fix a finite rectangle aspect $r\ge1$. Use the base-two scalar problem of *Switching of the maximizing phase in base two* with sides normalized to $1,r$. Put
$$
 \begin{aligned}
 f(x)&=x_+^{3/2}-(x-1)_+^{3/2}-(x-r)_+^{3/2}+(x-1-r)_+^{3/2},\\
 c_*&=1+r,\qquad m=\max f,\qquad Y=\ln(m/f(c_*)),\\
 Z_1&=\ln(m/f(1)),\qquad Z_2=\ln(m/f(r)).
 \end{aligned}
$$
All three logarithms are strictly positive. For the width $W_0(v)$ at level $m e^{-v}$ let $k(0)$ denote its leading square root coefficient at zero. Write
$$
 \ell_p=\frac{\ln 2}{3-2p},\qquad
 F_p(x)=\frac{W_0(px)}{k(0)\sqrt p},\qquad F_0(x)=\sqrt{x_+}.
$$
By *Maximum width over all phases*, for small $p>0$ the global maximizing spacing is $\ell_p$. Every maximizing offset $y$ is interior to a fixed short closed interval $I\subset(0,\ell_0)$ about the unique limiting optimum $y_2$. There the only active branch and the phase are
$$
 \begin{aligned}
 S_p(y)&=\sum_{n\ge0}e^{-n\ell_p}F_p(y+n\ell_p),
 &G_p(s)&=F_p^{-1}(e^{-8\ell_p}s),\\
 B_p(y)&=G_p(S_p(y))+8\ell_p-y,
 &t(y)&=(B_p(y)+y)/\ell_p\bmod 1 .
 \end{aligned}
$$
In particular $\kappa=-B_0''(y_2)>0$. An exponent is exceptional if two or more distinct phases maximize.

Use the windows $J_j=\{p:z_j(p)=Y/p-j\ell_p\in I\}$ for small positive $p$. Truncate the sum at $n=\lfloor\theta j\rfloor$ with fixed sufficiently small $\theta>0$, marking the resulting objective and maximizing offset on $I$ by $\widehat B_{p,j}$ and $\widehat y_j(p)$. By *Switching*, Section 4, for large $j$ the unique center $\widehat p_j$ in $J_j$ satisfies
$$
 z_j(\widehat p_j)=\widehat y_j(\widehat p_j),\qquad
 \widehat p_j\sim Y/(j\ell_0).
$$
Define $\widehat q_j(p)=\widehat y_j(p)/\ell_p$ and $q_0=y_2/\ell_0$.

## Uniform expansion of the stationary point

For a constant $C>Y/\ell_0$ and $\theta$ sufficiently small, uniformly for $0\le p\le C/j$ we have
$$
 \widehat q_j(p)=q_0+q_1p+q_2p^2+q_3p^3+
 O_r(p^4+e^{-\eta j}),\qquad q_1<0,
 \tag{2}
$$
for some $\eta>0$. We fix $I,C,\theta$ for each rectangle. No uniformity at unbounded aspect is needed.

To prove the expansion let
$$
 L_j(p,q)=\partial_y\widehat B_{p,j}(y)\big|_{y=\ell_p q}.
$$
By *Minimum width over all phases*, (6), on the retained arguments
$$
 F_p(x)=\sqrt{x}\,V(px),\qquad V(0)=1,\quad V'(0)=c_{\rm pk}<-1/4 .
$$
The function $V$ is analytic near zero by inversion in the signed square root of the logarithmic deficit at the nondegenerate peak. Take $\theta$ small enough that all retained deficits, bounded by $(C/j)(\max I+\lfloor\theta j\rfloor\ell_{C/j})$, lie in a compact subinterval of this analytic range for large $j$. The same holds on a slightly enlarged $I$. The arguments $x=y+n\ell_p$ stay bounded away from zero. Each summand and its derivatives through order five in $y,p$ are bounded by a polynomial in $n$ times $e^{-n\ell_0}$, by the product and chain rules. Analytic inversion defining $G_p$ has bounded derivatives through this order on the compact positive input range, since the limiting inverse arguments are positive and the derivative of $\sqrt x$ there does not vanish.

Consequently all mixed derivatives of $L_j$ through order four are uniformly bounded near $q_0$. At $p=0$ these derivatives converge uniformly there to limiting functions with error $O_r(e^{-\eta j})$, by the geometric tails of the differentiated sums. These limits are obtained by summing each Taylor coefficient separately. We require no high derivatives of the untruncated objective for positive $p$. Shrinking $I$ if necessary, strict negative limiting curvature and opposite endpoint slope signs persist on $I$ by the same bounds and $p=O(1/j)$. Thus $\widehat q_j$ exists on this entire parameter range, stays near $q_0$, and $L_{j,q}$ at the root is bounded above by a negative constant. Implicit differentiation four times gives uniformly bounded derivatives through order four. At zero the roots approach $q_0$ exponentially by the mean value theorem. Their first three derivatives also have exponentially small errors from their limits, since implicit differentiation uses only the indicated partial derivatives and divides by $L_{j,q}$. Taylor's formula gives (2) apart from the sign.

## The first correction cannot vanish

To evaluate the limiting $p$ derivative of $L_j$ at $(0,q_0)$, separate the change in spacing from the change in $F_p$. At $p=0$ and variable spacing $\ell$ the slope at $y=\ell q$ is
$$
 2e^{-16\ell}U U_q-1,\qquad
 U=\sum_{n\ge0} e^{-n\ell}\sqrt{n+q}.
$$
At fixed $q>0$ both $U$ and $U_q$ are positive and strictly decreasing with strictly negative $\ell$ derivatives. Thus the spacing contribution is negative since $\ell'_0=2\ell_0/3>0$.

For fixed $\ell=\ell_0$, put $x_n=y+n\ell_0$ and
$$
 S=\sum_{n\ge0}e^{-n\ell_0}\sqrt{x_n},\qquad
 P=\sum_{n\ge0}e^{-n\ell_0}x_n^{3/2},\qquad
 X=e^{-16\ell_0}S^2,\qquad Q=2X(P/S-X).
$$
By the first-order inversion in *Maximum width*, the coefficient of $p$ at fixed spacing in the branch value is $c_{\rm pk}Q$. Indeed the coefficient in the input sum is $c_{\rm pk}P$ and in $F_p(X)$ at fixed $X$ it is $c_{\rm pk}X^{3/2}$. Solving the inverse equation to first order gives the stated formula. At $y_2$ stationarity gives $X_y=1$, so $S_y/S=1/(2X)$. Since $P_y=3S/2$,
$$
 Q_y=P/S-X>0.
$$
For strict positivity use weights $e^{-n\ell_0}\sqrt{x_n}/S$. The weighted arithmetic mean of the distinct $x_n$ is $P/S$ and the weighted harmonic mean is $S/(2S_y)=X$. Hence the fixed-spacing contribution $c_{\rm pk}Q_y$ is also strictly negative. Both computations are valid for the limiting coefficients of the truncated slopes by the preceding geometric estimates. Since the limiting $q$ derivative of $L_j$ is $-\ell_0\kappa$, implicit differentiation gives
$$
 q_1=\frac{\ell'_0\,\partial_\ell(2e^{-16\ell}U U_q)|_{(\ell_0,q_0)}
                 +c_{\rm pk}(P/S-X)|_{y_2}}{\ell_0\kappa}<0 .
 \tag{3}
$$

## Expansion in inverse powers of the index

Let $Q_*(p)=q_0+q_1p+q_2p^2+q_3p^3$. Define $P_*(u)$ near zero by
$$
 P_*(u)\ell_{P_*(u)}(1+uQ_*(P_*(u)))=Yu,\qquad P_*(0)=0.
$$
This is analytic by the implicit function theorem since the left side has derivative $\ell_0>0$ in the unknown at zero. We have $P_*'(0)=Y/\ell_0$. At $u=1/j$ the center equation is exactly the same with $\widehat q_j$ in place of $Q_*$. Substituting $\widehat p_j$ in the displayed equation therefore gives residual $O_r(j^{-6})$ by (2), since the error in the offset ratio is multiplied by $u\widehat p_j\ell_{\widehat p_j}$. The derivative in the unknown stays bounded away from zero between the two solutions. Thus $\widehat p_j=P_*(1/j)+O_r(j^{-6})$. Expanding the analytic composition $Q_*(P_*(u))$ now gives
$$
 \widehat q_j(\widehat p_j)
 =q_0+\frac{h_1}{j}+\frac{h_2}{j^2}+\frac{h_3}{j^3}+O_r(j^{-4}),
 \qquad h_1=q_1Y/\ell_0<0 .
 \tag{4}
$$
The constants $h_i$ are its Taylor coefficients. This argument never differentiates the integer cutoff as a function of $j$.

# The switch law for every rectangle

Let $\mathcal Z$ be the set of distinct values among $Z_1,Z_2$ different from $Y$. For $Z\in\mathcal Z$ put
$$
 \lambda_Z=Z/Y-1,\qquad
 b_Z=\lambda_Z h_1=\frac{(Z-Y)q_1}{\ell_0},\qquad
 T_j(Z)=\frac{Z-Y}{\widehat p_j\ell_{\widehat p_j}}.
$$
Call $j$ excluded if $\|T_j(Z)\|<j^{-4}$ for some $Z\in\mathcal Z$. The definition applies once the centers exist.

**Theorem.** For every fixed $1\le r<\infty$ the number of excluded indices in $[N,2N]$ is at most
$$
 2\sum_{\substack{Z\in\mathcal Z\\ \lambda_Z\ \mathrm{irrational}}}
            \left\lceil (4|b_Z|)^{1/3}\right\rceil
 \tag{5}
$$
for all sufficiently large $N$. Summing over all $Z\in\mathcal Z$ also gives a valid bound with no rationality test. There are $O_r(\log N)$ exclusions up to $N$.

For every sufficiently large nonexcluded index $j$ there is exactly one exceptional exponent $p_j$ in $J_j$. At this exponent there are exactly two global maximizing phases. Along these indices their distance on the unit circle is
$$
 \operatorname{dist}(t_j^-,t_j^+)
 \sim \frac{A^2}{\kappa^2\ell_0}\,\mathcal G(r)\,p_j^2 e^{-2Y/p_j},
 \qquad
 A=\frac{G_0'(S_0(y_2))e^{y_2}}{k(0)}
       \frac{f(c_*)^{3/2}}{(-f'(c_*))^{5/2}} .
 \tag{6}
$$
Here $\mathcal G(r)=27/16$ except at the unique $r_0>1$ with $f(1+r_0)=1$. At $r_0$, $\mathcal G(r_0)=S_*^2+T_*^2$ where
$$
 \begin{aligned}
 T_*^2-\tfrac32 T_*&=-S_*^2-\tfrac32 d_* S_*,\\
 T_*^4-T_*^3&=S_*^4+d_* S_*^3,\qquad
 d_*=(1+\sqrt{r_0}-\sqrt{1+r_0})^{5/2},
 \end{aligned}
$$
with $S_*>0$ and $1<T_*<9/8$. This constant is between $1.387204086059$ and $1.387204086060$.

**Proof of the count.** By the center equation,
$$
 T_j(Z)=\lambda_Z\big(j+\widehat q_j(\widehat p_j)\big).
$$
Thus (4) gives (1) with $b=b_Z\ne0$ and Section 1 applies. For rational $\lambda_Z$ the affine part $\lambda_Z(j+q_0)$ takes only finitely many residues modulo one, regardless of $q_0$. Nonzero residues stay a fixed distance from zero. On a zero residue the distance for the full expression is $|b_Z|/j+O_r(j^{-2})$. Either way there are no sufficiently large failures for that level. Taking the union proves (5), with no independence assumption on the two tests.

**Proof of the switch law.** We first classify the possible level coincidences. At $r=1$ we have $f(r)=1>2\sqrt2-2=f(1+r)$. The difference $f(r)-f(1+r)$ has derivative
$$
 \tfrac32(2\sqrt r-\sqrt{r-1}-\sqrt{r+1})>0
$$
for $r>1$ by strict concavity. Hence $Z_2<Y$ always. The value $f(1+r)=(1+r)^{3/2}-1-r^{3/2}$ increases strictly to infinity. Since $f(1)=1$, only $r_0$ gives $Z_1=Y$. The increasing levels are distinct unless $r=1$, since $f(r)=r^{3/2}-(r-1)^{3/2}$ increases strictly.

For $r>1$ different from $r_0$ the nonexclusion inequalities are exactly (3) of *Generic law* with $M=4$. The cutoff can be chosen as small as required there and in Section 2. The deterministic theorem gives the multiplicities and (6) directly. For $r=r_0$ only $Z_2$ is tested. The theorem of *Coincident breakpoints and the switch constant*, Section 3, takes precisely this hypothesis at $M=4$. Its two-sided model and Section 4 there give the stated constant and its enclosure. The present count improves the density estimate for this test.

For the square the increasing endpoint encounters one breakpoint at $x=1$. Its formula uses $-2(x-1)_+^{3/2}$ and its slope there is $3/2$. The maximum still lies strictly between $1$ and $2$ and is nondegenerate. The far endpoint at $2$ has strictly negative slope and the isolated positive fractional term has coefficient one in $f$. The localization, existence and center estimates of *Switching* include this case. To check the remaining hypotheses of the deterministic argument of *Generic law*, use its moving coordinates
$$
 w=y-z_j(p),\qquad
 |p-\widehat p_j|\le j^{-2}e^{-\gamma' j},\qquad |w|\le j^{-6}
$$
with $\gamma'>0$ sufficiently small as in (6) there. Nonexclusion for the single increasing level gives distance $\gg_r j^{-5}$ from it for every deficit $Y+p(w+(n-j)\ell_p)$, since the change of the tested quotient is exponentially small. For $n\ne j$ the distance to $Y$ is $\gg_r j^{-1}$. The doubled term leaves the same inverse square root bound on the second inverse derivative by the nonzero slope. Thus the differentiated tails after regularization are still polynomial factors times exponentially small weights. Only the decreasing endpoint at $n=j$ needs continuation, and its fractional coefficient is unchanged in form. These are exactly the local estimates used for (7)–(10) of *Generic law*. Its limiting objective, positive mixed derivative at fixed $w$ and global comparison therefore apply verbatim, with the square's own $A$. This proves (6) also at $r=1$. $\square$

A nonexcluded index gives the corresponding slope displacement as well, by (11) of *Generic law* or (6) of *Coincident breakpoints*. The onset of (5) may depend on the aspect, including its distance from a coincidence. No switch is shown to violate (6) merely because its index is excluded.

# Reproducibility and interpretation

## Verification

Use Python 3.10 or later with assertions enabled in the proof directory.

    python3 verify_phase_maximum.py | diff - phase-maximum-checks.txt
    python3 verify_switch_law.py | diff - switch-law-checks.txt
    python3 verify_coincident_switches.py | diff - coincident-switches-checks.txt
    python3 verify_sparse_switches.py | diff - sparse-switches-checks.txt

The last checker encloses the coefficients in $q_1=a_{\rm sp}+c_{\rm pk}a_{\rm pk}$ of (3). It gives
$$
 -2.09838654<a_{\rm sp}<-2.09838653,\qquad
 0.62280188<a_{\rm pk}<0.62280189 .
$$
Thus even the aspect-independent upper bound $q_1<-2.25$ holds. For details let $S_{[1]},S_{y,[1]}$ be the sums for $S,S_y$ with an extra factor $n$. At the stationary pair,
$$
 \begin{aligned}
 \kappa&=2e^{-16\ell_0}\big(S(-S_{yy})-S_y^2\big),\\
 a_{\rm sp}&=-\frac{4 e^{-16\ell_0}}{3\kappa}
        \left(16SS_y+S_{[1]}S_y+S S_{y,[1]}\right),\\
 a_{\rm pk}&=\frac{P/S-X}{\ell_0\kappa}.
 \end{aligned}
$$
Indeed $S=\sqrt\ell\,U$ and $S_y=U_q/\sqrt\ell$ at $y=\ell q$, so the square root factors cancel before the spacing derivative. The checker imports the rational interval routines of *Maximum width*, including the offset bracket verified by the two derivative signs. It uses integer square roots and outward rounding on a $10^{-36}$ grid. For the three additional sums $S_{[1]},S_{y,[1]},-S_{yy}$ each term for $n\ge260$ is bounded by $n^2(4/5)^n$ since $1\le x_n\le n$ and $e^{-\ell_0}<4/5$. The ratio of successive bounds is below $6/7$, so seven times the first bounds each tail.

To check (4) write $g=Y/\ell_0$ and $v=q_0+2g/3$. The exact analytic equation becomes $p(1+u(Q_*(p)+2g/3))=gu$. In particular
$$
 \begin{aligned}
 P_*(u)&=gu-gvu^2+g(v^2-q_1g)u^3+O(u^4),\\
 h_2&=q_2g^2-q_1gv,\qquad
 h_3=q_1g(v^2-q_1g)-2q_2g^2v+q_3g^3 .
 \end{aligned}
$$
The script checks both compositions through degree three on 300 rational inputs. It also checks 2,240 determinants using five model coefficients $b$, all triples from eight indices in a short interval and all endpoint errors $\pm2j^{-4}$. These finite tests concern the formulas. The uniform bounds and switch conclusions follow from the proofs above.

## Scope

The scalar result at $\tau=p$ and $\beta=0$ applies separately to each fixed finite rectangle, without identifying the aspect or arithmetic type of either actual optimizer. A count of indices in $[N,2N]$ concerns the switch index alone. It entails no distribution assertion for an admissible block orbit, for the outer scale, or for a prescribed shift.

For the arithmetic application retain the hypotheses of *Generic law*, Section 6, including irrational $\sigma$, fixed positive $s$ and lower height $h$, the specified gauge, divergence at every positive cutoff and the summability condition for grouped peaks above $h/2$. Suppression for a prescribed first sequence means finite Hausdorff measure in that gauge on some open arc of fixed second shifts at the specified exact limsup height. By *Exact supremum of suppressed interval widths*, the supremal normalized width $\ln(H/h)/p$ obtainable by choosing the first sequence is the minimum of the scalar width over the nonempty compact divergent phase set. Thus at each switch covered by (6) precisely three abstract compact phase sets achieve the scalar maximum, the two singletons and their union. For the pure power gauge, the continued fraction construction of *Generic law* permits each prescription separately at a fixed exponent, with arbitrarily fast growth of successive denominators.

By *Exact positive heights*, under the divergence hypothesis almost every sequence of independent uniform first shifts has no suppressed height. Infinite measure on every open arc does not decide membership of any specified shift. The original recursion uses the pair of zero shifts by *Dual sums*. Neither the abstract arithmetic examples nor the assertion about independent first shifts classifies that pair.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ above are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
