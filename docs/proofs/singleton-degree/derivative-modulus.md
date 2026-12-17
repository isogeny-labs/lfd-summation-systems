# A finite formula for the derivative modulus

Use the corrected function $T_b$ from *Corners*, with interior derivatives at the endpoints. Write $g_b=T_b'$ and
$$
 \nu_b(\delta)=\sup_{\substack{x,y\in[L_b,C_*]\\|x-y|\le\delta}} |g_b(x)-g_b(y)|.
$$
For a center $c$ and an available sign $\sigma\in\{-1,1\}$ let $D_{b,\sigma}(c)$ be the coefficient of $t^{3/2}$ in $f_b(c+\sigma t)$ for $t\downarrow0$. Define
$$
 a_{b,\sigma}(c)=\tfrac32\sigma D_{b,\sigma}(c)
$$
and assign zero for an unavailable side. Let $S_b'$ be the set where at least one of these two numbers is nonzero.

**Proposition.** The set $S_b'$ is finite. The function
$$
 g_b(z)-\sum_{c\in S_b'}\left(a_{b,-}(c)\sqrt{(c-z)_+}
                  +a_{b,+}(c)\sqrt{(z-c)_+}\right)
 \tag{1}
$$
is Lipschitz on the closed support. Define
$$
 K(A,B)=
 \begin{cases}
 \sqrt{A^2+B^2}, & AB<0,\\
 \max(|A|,|B|), & AB\ge0.
 \end{cases}
$$
Then
$$
 \nu_b(\delta)=\sqrt\delta\max_{c\in S_b'}K(a_{b,-}(c),a_{b,+}(c))+O(\delta).
 \tag{2}
$$

**Proof.** Finiteness follows from analyticity off a finite set in *Density*. On each side of any center, *Expansions* gives a convergent series in $\sqrt t$. The subtractions in *Corners* and *Expansions* do not affect its term of order three halves. After differentiation the constant term is the common derivative of *Corners*, and the coefficient of $\sqrt t$ is $a_{b,\sigma}(c)$. All higher terms have bounded first derivative in $t$ near zero by convergence. Subtractions based at other centers are locally analytic. Thus (1) is continuous and locally Lipschitz even across each center, hence globally Lipschitz by compactness.

For small enough $\delta$, any pair at distance at most $\delta$ is either in a fixed small neighborhood of a single center or bounded uniformly away from every center. Indeed take disjoint neighborhoods of a common radius and use half that radius as a buffer. The latter pairs contribute $O(\delta)$. In a single neighborhood only its two square roots matter up to a uniform $O(\delta)$ error. On one side the largest change of the singular term is the absolute coefficient times $\sqrt\delta$, attained by starting at the center. Across the center the absolute difference for distances $s,t$ on the left and right is
$$
 |A\sqrt s-B\sqrt t|,\qquad s,t\ge0,\quad s+t\le\delta .
$$
For equal signs or a zero coefficient this is bounded by the larger one-sided value. For opposite signs Cauchy–Schwarz gives the first line of $K$, attained at $s:t=A^2:B^2$ with $s+t=\delta$. These choices give matching lower bounds. An endpoint uses only its available side. This proves (2) provided the list is nonempty, which follows below. $\square$

## A certified competitor

At $c=z_c$ the right side is analytic. By (2) and (3) of *Higher-order terms of the sharp density modulus*, the left coefficients satisfy
$$
 132219698310.81<a_{4,-}(z_c)=-\tfrac{15}4 E'(0)<132219698310.87,
 \qquad a_{2,-}(z_c)=2a_{4,-}(z_c).
$$
These give lower bounds in (2). Deciding equality requires finding the other terms of order three halves, including any at centers with no leading square-root term.

# Classification and sharp constants

**Theorem.** There are eleven nonzero centers for ratio two and ten for ratio four. At each one just one side contributes. The following tables give the coefficients $a_{b,\sigma}$, with location errors below $10^{-12}$ and absolute coefficient errors below $20$ except for the ratio-two G65 entry of the first table, whose error is below $10000$. A dash denotes no contribution, including locations outside the support. The coefficients of order three halves in the original density are obtained by multiplying by $2\sigma/3$.

## The six tangencies

All contributions here are on the lower side. P$h$ denotes an exact fill after group $h$. G$hj$ denotes a tie of price $h$ at $x$ with price $j$ at $2qx$. The tangencies are precisely those retained in *Constants*.

| Tie | $c$ | $a_{2,-}$ | $a_{4,-}$ |
|:--|--:|--:|--:|
| P5 | 0.2173830929406 | 70319516567 | 35159758283 |
| P6 | 0.2174705905135 | 264439396622 | 132219698311 |
| P7 | 0.2172976716546 | 160559199 | 89221805 |
| P8 | 0.2170438653202 | — | 19116657 |
| G65 | 0.2172383354622 | 13233417197 | $-228274310$ |
| G75 | 0.2172329506978 | $-461222344$ | $-230611172$ |

## A switch at another level's peak

Each row specifies a transverse tie at rate $I(2q)$ and a vertical maximum of price $m$ at rate $2^k I(2q)$, at a common height $c$. Here $I(r)=1-r+r\ln r$. The sign column specifies the side of approach. The G65 row gives the only upper-side coefficient.

| Tie | $k$ | $m$ | $c$ | $\sigma$ | $a_{2,\sigma}$ | $a_{4,\sigma}$ |
|:--|--:|--:|--:|:--:|--:|--:|
| P5 | $-1$ | 5 | 0.217222148271 | $-$ | 440769368 | — |
| P5 | 1 | 7 | 0.217374035246 | $-$ | $-18809919339$ | — |
| G55 | 2 | 8 | 0.217016631326 | $-$ | — | $-643399203$ |
| P6 | $-2$ | 5 | 0.217059973681 | $-$ | — | 101780908 |
| P6 | $-1$ | 5 | 0.217361308145 | $-$ | 2911053167 | — |
| P6 | $-1$ | 6 | 0.217363130034 | $-$ | 886900565 | — |
| G65 | 1 | 7 | 0.217238174698 | $+$ | $-39970299281$ | — |
| P7 | $-2$ | 5 | 0.217131779864 | $-$ | — | 999877689 |
| G75 | $-1$ | 5 | 0.217213011293 | $-$ | $-2791914051$ | — |
| G86 | $-2$ | 5 | 0.216982784082 | $-$ | — | $-537102201$ |

## Exact maximizers

By (2) and the disjoint enclosures the limiting constants are $a_{b,-}(z_c)$, uniquely from P6 on the lower side. No straddling pair improves them. In fact for every sufficiently small $\delta>0$,
$$
 \nu_2(\delta)=2\nu_4(\delta)
 =2\big(g_4(z_c-\delta)-g_4(z_c)\big). \tag{3}
$$
The unordered maximizing pair is unique. Indeed (1) and the strict gap force every maximizing pair into any fixed neighborhood of $z_c$ as $\delta$ decreases to zero. By *Expansions*, on the left $g_b(z_c-t)$ is analytic in $\sqrt t$ with strictly positive linear coefficient in that variable. Thus $g_b$ is strictly decreasing and strictly concave in $z$ on a short left interval. Its negative derivative exceeds any fixed bound for the absolute derivative on a short right interval, where $g_b$ is analytic up to $z_c$. As in *Higher-order terms*, moving a left interval to end at the contact increases its drop, and shortening its left part to cross the contact loses more than the right part can gain. On the right alone the difference is $O(\delta)$. Finally all other square-root centers lie below $z_c$, and the linear corrections have constant derivatives here. Local density doubling and exact doubling of the removed leading term therefore give (3).

# Localization of the fractional powers

We work with the distribution function. A term $C|z-c|^{5/2}$ on one side gives $15C/4$ as the corresponding square-root coefficient of the corrected derivative, on either side, by differentiating twice. Lower fractional powers are removed by the earlier corrections. We can identify $C$ modulo smooth functions and one-sided integer powers by convergence in $\sqrt{|z-c|}$ from *Expansions*.

For $c$ in the closed support below $C_*$ use the scale integral of the product of conditional distribution functions in (3) of *Expansions*. Identifying the two ends of a scale block by relabeling levels is legitimate since scaling every rate by $b$ just shifts their indices. Only rates in the strip of *Density* can contribute above $0.21688$. At a specified level use $q$ with rate $I(2q)$, giving scale measure
$$
 \lambda_b(q)\,dq=\frac{2\ln(2q)}{I(2q)\ln b}\,dq .
$$
Any other rate is a geometric multiple of this one. At fixed $c$ only finitely many scale points have a price tie at an active phase hit or a vertical maximum there, by *Modulus* and strict concavity of the price contours. Choose small disjoint intervals about these scale points, allowing an interval to cross the identified block boundary. Their ends are regular and do not create singular terms. Away from these intervals the phase endpoints are simple and analytic. At $C_*$ one-sided analyticity already follows from *Expansions*.

Split each conditional probability into contributions from disjoint arcs around its hits and a constant from the complement, as in *Expansions*. In expanding the product **only one arc per level** can occur in any term. Use just the cuts associated with the selected arcs.

* With only simple phase endpoints and no tangency, all cuts in the scale variable are analytic functions of $z$ by transversality, even when several meet. They have a fixed ordering on each sufficiently short side. Integration therefore gives integer powers on each side. This includes the triple ties of *Corners* in the absence of another level's peak.
* At a tangency the weight from the other levels is analytic, including the three strictly partial probability factors checked in *Corners*. All six tangencies have distinct heights. The contribution is computed below.
* An arc with a vertical maximum against an otherwise smooth weight does not by itself produce a fractional power. For a single winning price integrate the smooth weight over the phase and scale region $F\le z$, using $F$ as one local coordinate since $F_q\ne0$ at the peak. At a tie with a second candidate $G$ use $(F,G)$ as coordinates and integrate over $F,G\le z$. The intersection is transverse by *Constants*, since neither price of a tangency is vertically stationary. No triple tie has a zero vertical derivative by *Corners*. In both arguments a smooth cutoff supported near the central hit gives a smooth function of $z$ by ordinary differentiation of integrals with moving limits. The remainder away from the hit has regular phase endpoints after shrinking the scale interval.
* Two peaks on distinct levels give the shrinking product integral of *Corners*. Both peaks win strictly, and any further levels have probability one with strict margins in the contributing cases. That integral is one-sided analytic in $z-c$ by factoring its two endpoint square roots. Three simultaneous peaks on distinct levels are impossible. Other arcs on either of the same levels must still be examined separately.
* The remaining possibility is a peak on one level and a tie on another. The cover below proves that each contributing pair is a strict peak and an ordinary two-way switch with both vertical derivatives nonzero. At each such occurrence the remaining levels have probability one locally. No two different pairs of this type have the same height and no such height is a tangency or simultaneous peak height. Thus we can isolate the product of this peak arc and this switch arc. The single-arc terms against smooth weights have already been considered.

These alternatives include a peak and a separate switch on the same level, since those arcs are added, never multiplied. The cover uses thresholds strictly below the two support minima, and all surviving heights are interior. This handles the lower endpoints as well.

# The switch correction

Write $F=F_h(q,x)$ and $G=F_{h+1}(q,x)$ for P$h$, or $G=F_j(q,2qx)$ for G$hj$. Near any switch in the tables the equality is a graph $x=X(q)$ with
$$
 M(q)=F(q,X(q)),\qquad \alpha=F_x(q,X(q))>\beta=G_x(q,X(q)),\qquad \alpha\beta\ne0.
$$
The translated derivative includes the factor $2q$. The winning branch is $F$ above $X$ and $G$ below. Let $s=M(q)-z$, and denote the local solutions of $F=z,G=z$ in $x$ by $x_F,x_G$. Relative to analytic continuation from $s<0$, the accepted phase probability changes for $s>0$ by
$$
 \int_{x_F}^{x_G}\frac{dx}{x\ln(2q)}
 =s\,C(q,s),\qquad
 C(q,0)=\frac{1/\alpha-1/\beta}{X(q)\ln(2q)}. \tag{4}
$$
Indeed for two positive slopes the upper end moves from $x_F$ to $x_G$, and for two negative slopes the lower end moves from $x_G$ to $x_F$. For opposite slopes the accepted gap closes, so the correction cancels the continued integral from $x_G$ to $x_F$. This gives the same signed formula in all cases.

## Coincidence with a peak

Let $q_0$ be the switch coordinate. Set $I(2p(q))=2^k I(2q)$ and let $N(q)$ be the vertical maximum of price $m$ at $p(q)$, attained at $y$ when $q=q_0$. Write
$$
 c=M(q_0)=N(q_0),\quad A=M'(q_0),\quad B=N'(q_0),\quad
 P=\frac{2}{y\ln(2p(q_0))}\sqrt{\frac{2}{-F_{m,xx}(p(q_0),y)}}.
$$
The peak arc subtracts $\sqrt{(N(q)-z)_+}$ times an analytic factor with value $P$ by *Expansions*. All three numbers $A,B,A-B$ are nonzero. Put $H=B/A-1$. The exact coefficient is
$$
 a_{b,\operatorname{sgn}H}(c)=
 -\lambda_b(q_0) C(q_0,0)P\frac{|A|}{B^2}|H|^{5/2}. \tag{5}
$$
The other side gives zero.

To prove this, set $v=N(q)-z$ in the product of the two corrections. The Jacobian at contact is $1/|B|$. The zero of $M(q)-z$ is at
$$
 h(z)=N(M^{-1}(z))-z=H(z-c)+O((z-c)^2).
$$
Factor $M(q)-z$ as $v-h(z)$ times an analytic unit with value $A/B$. Up to analytic terms, the only integral is over $0<v<h(z)$ when $h(z)>0$. If $A/B>0$, subtract the continuation from the full positive interval in $v$, which reverses the sign of $v-h(z)$. If $A/B<0$, the short interval is itself the active region. Both cases give the factor $|A/B|$ times
$$
 \int_0^{h(z)}\sqrt v\,(h(z)-v)\,dv=\tfrac4{15}h(z)^{5/2}
$$
at leading order. All analytic multipliers may be frozen at contact for this coefficient by rescaling. Including the minus sign of the peak, the Jacobian and the second derivative multiplier proves (5).

## Quadratic tangency with a variable weight

Let $q_0$ be the stationary coordinate of $M$ in *Constants*, and let $c=M(q_0)$. Use the analytic other-level factor $B_b(q,z)$ of *Corners*. Put
$$
 w(q,x)=\frac1{x I(2q)\ln 2},\qquad
 L(q,s)=\frac1s\int_{x_G}^{x_F}w(q,x)\,dx,\qquad
 W(q,s)=L(q,s)B_b(q,M(q)-s)
$$
with removable singularities filled in. By (4) the local distribution correction is the integral over $M(q)>z$ of $-(4/b)sW(q,s)$ in $q$. This sign uses the reversed vertical integral in $L$. At $x=X(q)$ write $u_F=1/\alpha$, $u_G=1/\beta$. As in *Higher-order terms*,
$$
 L(q,0)=w(u_G-u_F),\quad L_s(q,0)=D_F-D_G,\qquad
 D_F=-\tfrac12 wu_F^2(F_{xx}u_F+1/X),
$$
and likewise for $D_G$. In particular $W_s=L_sB_b-L\partial_z B_b$ at $s=0$.

Let $q=Q(v)=q_0+dv+ev^2+\ell v^3+O(v^4)$ invert the signed square root $v=\operatorname{sgn}(q-q_0)\sqrt{c-M(q)}$. Write
$$
 W(q,0)=b_0+b_1(q-q_0)+b_2(q-q_0)^2+O((q-q_0)^3),
 \qquad b_s=W_s(q_0,0).
$$
Then the upper coefficient vanishes and
$$
 a_{b,-}(c)=-\frac4b\left(3\ell b_0+3de b_1+d^3 b_2+4d b_s\right). \tag{6}
$$
Indeed for $z=c-t$, substitute $v=\sqrt t\,y$. The integral has factor $-(4/b)t^{3/2}$ times the integral of $(1-y^2)W(Q(v),t(1-y^2))Q'(v)$ on $[-1,1]$. The term linear in $t$ inside the integral gives the parentheses in (6) times $4/15$, by the two moments in (4) of *Higher-order terms*. Differentiating twice gives (6). Thus both the variation along the switch and the variation in threshold matter. At G65 the ratio-two coefficient even changes sign compared with a constant positive multiple of the ratio-four law.

# Reproducing the classification

Use Python 3.10 or later with assertions enabled in the proof directory.

    python3 verify_next_terms.py | diff - next-terms-checks.txt
    python3 verify_derivative_modulus.py | diff - derivative-modulus-checks.txt

The proof uses the earlier certificates in *Density*, *Modulus*, *Constants*, *Expansions*, *Corners* and *Higher-order terms*. Arithmetic is outward rounded as there. Printed centers are verified by strict interval containment. All reported relative widths are below $10^{-3}$.

## Searching for all coincidences

The switch coordinates are in $\mathcal B=[0.535,0.595]\times[0.278,0.345]$ and for grid pairs $x\le0.3085$ by *Modulus*. Only $5\le h\le8$ can have an exact fill at the relevant heights, and only $5\le j\le h\le12$ need be considered for the consecutive grid points by *Constants*. Since $I(1.19)<8I(1.07)$, the only possible exponents are $k=\pm1,\pm2$. For $|k|=1$ use the cutoff $0.217150$ just below $L_2$. For $|k|=2$ use $0.216896$ just below $L_4$, covering both laws by *Minima*.

The checker starts with one rectangle per tie type. A fill must have residual containing zero. A translated pair must satisfy the partial-group sign tests allowing equality, and its two price ranges must overlap. Each price range uses the center value plus the gradient box times the displacement as in *Corners*. For each horizontal interval map the ends by $I(2p)=2^k I(2q)$, clipping to the strip. Floating-point bisection only suggests bounds which are checked by directed rate comparisons. Subdivide horizontally for this peak test until the mapped interval has width at most $0.001$. Test each possible peak's activity and height by the enclosure of *Expansions*. Discard pairs with disjoint heights or below cutoff.

For each surviving combination halve both switch coordinates and repeat unless the box lies wholly within radius $10^{-5}$ in each coordinate of a listed center for that combination. This tests 1690 rectangles including parents. The twelve centers are rational constants in the script. Two are hidden by a strictly higher translate. These are $(\mathrm P5,2,8)$ near $0.217000429793$ and $(\mathrm P6,1,8)$ near $0.217191102383$, with indices in the order of the second table.

## Isolation and activity

For each center $(u,v,w,y_0)$ representing $(q,x,p,y)$ take horizontal radius $r=10^{-5}$ about $u$. Directed comparisons at the two ends of the interval bound $p$ within $4r$ of $w$. Vertical derivative signs bracket the peak within $10r$ of $y_0$. On the switch square of radius $r$, verify $\alpha-\beta>0$ and separate the intervals
$$
 F_q-F_x\frac{F_q-G_q}{F_x-G_x},
 \qquad
 F_{m,q}(p,y)\,2^k\frac{\ln(2q)}{\ln(2p)}
$$
by more than $10^{-4}$. This proves uniqueness even if the equality graph leaves the square. Two solutions would give zero differences of $F-G$ and $F-N$ along their joining segment. Averaging the respective partial derivatives along the segment and eliminating the vertical displacement contradicts the same interval separation, unless both displacements vanish.

For existence use $r=10^{-17}$ with vertical switch radius $20r$. The two horizontal edges have opposite signs of $F-G$ by tests at their midpoints with the horizontal derivative bound. Thus the switch graph exists throughout. At $q=u$ bracket $x,p$ to radius $10^{-22}$ and $y$ to $10^{-21}$. The resulting height discrepancy is less than $r$ times the certified lower bound on $|M'-N'|$ over the narrow box, giving an interior crossing. These narrow boxes lie within the uniqueness neighborhoods.

Check the peak by strict residual and translated-point tests as in *Corners*. At the switch check strict partiality at both points for a grid tie and all other possible translates for either type. Shifts of magnitude four or more leave the strip. For the ten contributing rows every remaining level has probability one locally by the strict vertical height bounds of *Constants*. For $|k|=2$ all contributing heights are below $L_2$. For $|k|=1$ only ratio two has the required rate. The locations are separated from one another, from the six tangencies and from the eight jump heights of *Corners* by the printed errors. The bounds verify both slope denominators and the sign of $H$ in (5).

## Tangency arithmetic

The fourth-order Taylor calculation uses the centers and brackets of *Constants*. Expand $F-G=0$ to obtain $X$ recursively by division by $F_x-G_x$, then invert the restricted value as in *Higher-order terms*. For G$hj$ substitute $2qX(q)$ in the second table of price derivatives, multiplying its first and second vertical derivatives by $2q$ and $(2q)^2$. The shared Taylor routine now covers prices five through nine on $\mathcal B$. The same tail argument works with $4k^8 2^{9k}\exp(-0.278\cdot 2^k)$ at index $k\ge10$. Its sum is below $10^{-50}$. The negative indices start no earlier than $-8$.

For each other level use the strict zero, one and partial tests of *Constants*. The zero factor at P8 eliminates the ratio-two correction. For a partial interval with endpoints $l,r$ the probability is
$$
 1-\frac{\ln(r/l)}{\ln(2p)},\qquad I(2p)=2^k I(2q).
$$
Use the simple endpoint prices of *Corners*, differentiating $F_j(p,l)=M(q)$ and the analogous right equation twice. Explicitly $p'=2^k\ln(2q)/\ln(2p)$ and $p''=(2^k/q-(p')^2/p)/\ln(2p)$. At the stationary switch $M'=0$ and
$$
 l'=-F_{j,q}p'/F_{j,x},\qquad
 l''=\frac{M''-F_{j,q}p''-F_{j,qq}(p')^2-2F_{j,qx}p'l'-F_{j,xx}(l')^2}{F_{j,x}}.
$$
At fixed $q$, the threshold derivative is $l_z=1/F_{j,x}$ and likewise at $r$. These formulas give the two derivatives along the switch and the threshold derivative in (6). The checker also recovers every leading coefficient of *Constants*. At P6 the separate narrower enclosure from *Higher-order terms* applies directly. This completes the classification. $\square$

# Scope

These statements concern the original recursion under the iterated limit of *Distribution*. First take the field limit for every fixed multiplier $\beta$. Then sample $\ln(\beta A/p)=\lambda_0 b^N U$ with density $1/(u\ln b)$ on $[1,b]$ for $U$ and take $N\to\infty$. Only then take the distance in the modulus to zero. There is no density estimate at finite $N$ or simultaneous growth theorem for multiplier and field degree. The adjustable recursion has a point mass at $C_*$ in its corresponding limit.

At fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A proportion tending to one of ordered tuples have distinct members and vanishing error. These results do not describe the distribution of exceptional choices. Each step has at least $2^{n^2/4-O(n^{1.96})}$ accepted choices. Each sibling extends its parent, contains the common seed, preserves the prescribed unrestricted solution orbit and may be the next parent. The regime is $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

The degree statements of *Conditioned* apply to every sibling for arbitrary offsets and nonzero $b_*,c$. Intersect the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/c^2)$. An empty intersection gives the unit by degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are exactly the pullbacks of affine forms vanishing on compatible labels, and the iterative Boolean degree for a reduced basis is $\Omega((n/\log n)^{1/3})$ in every binary basis and monomial order. The proof and its dependencies await independent mathematical review.
