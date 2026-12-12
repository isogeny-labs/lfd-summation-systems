# The expansion theorem

**Theorem.** Let $f_b$ be the continuous density on the closed support $[L_b,C_*]$ with the interior endpoint limits of *Density*, for $b=2,4$. At every $z_0$ in this interval and on each available side, for sufficiently small $t\ge0$,
$$
 f_b(z_0\pm t)=U_\pm(t)+\sqrt t\,V_\pm(t), \tag{1}
$$
where $U_\pm,V_\pm$ are real analytic near zero and may depend on $b,z_0$. Thus the convergent expansions in *Density* contain no logarithms, and all exponents are nonnegative integer multiples of $1/2$.

Write $S_b$ for the five or six locations in the table of *Constants* belonging to the given law and $A_{b,-}(c)$ for the exact coefficients in (4) there. The function
$$
 R_b(z)=f_b(z)-\sum_{c\in S_b}A_{b,-}(c)\sqrt{(c-z)_+} \tag{2}
$$
is Lipschitz on the closed support. Here $x_+=\max(x,0)$. This permits corners with different finite one-sided derivatives. The constants in (2) are the exact values, since rounding a nonzero coefficient can leave a square-root term.

The proof examines the phase intervals before integrating over scale. A convergent Puiseux germ here means an analytic function of $t^{1/m}$ for some positive integer $m$, on a sufficiently short side $t\ge0$.

## Integration of two square roots with opposite slopes

Let $M_1,M_2$ be analytic near $u_0$, with $M_1(u_0)=M_2(u_0)=z_0$ and $M_1'(u_0)>0>M_2'(u_0)$. Put $z=z_0\pm t$ for $t>0$. On an interval shrinking to $u_0$, suppose $M_i(u)\ge z$ for both indices and the endpoints $a(t)\le b(t)$ are convergent Puiseux germs. For any analytic $P$ near $(u_0,z_0)$,
$$
 \int_{a(t)}^{b(t)} P(u,z)\sqrt{M_1(u)-z}\sqrt{M_2(u)-z}\,du
$$
is a convergent Puiseux germ of order at least two on the lower side. On the upper side no such interval of positive length exists locally.

**Proof.** Write $l=M_1^{-1}(z)$ and $h=M_2^{-1}(z)$ locally. Feasibility forces $l\le a\le b\le h$, which is impossible on the upper side. Below $z_0$ the width $d=h-l$ has a simple zero and is positive. Dividing $M_1(u)-z$ by $u-l$ and $M_2(u)-z$ by $h-u$ gives positive analytic units by the nonzero derivatives. Absorb their square roots into $P$. With $u=l+dy$ the integral becomes
$$
 d^2 \int_{(a-l)/d}^{(b-l)/d} Q(y,t)\sqrt{y(1-y)}\,dy ,
$$
where $Q$ is analytic near $[0,1]\times\{0\}$. The new bounds are bounded Puiseux quotients, hence convergent Puiseux germs with limits in $[0,1]$.

For the primitive starting at zero, an upper bound tending to an interior point gives analytic dependence on that bound and $t$ by splitting at a fixed interior point. At an upper bound $s$ tending to zero, substitution $y=sv$ gives $s^{3/2}$ times an analytic function of $(s,t)$ by compact parameter integration against $\sqrt v$. At one use the total integral minus the reflected tail. Each nonnegative Puiseux bound has a convergent Puiseux square root, including the identically zero case. The two primitive values therefore give the claim, retaining the factor $d^2$. $\square$

This argument permits cuts within the shrinking interval. It does not require that a particular pair of phase endpoints stay active over the entire interval.

In particular, when the original bounds are analytic in $t$, the integral is analytic in $\sqrt t$. Indeed the bounded quotients by $d$ are then analytic in $t$, and their square roots, and those of their complements, are analytic in $\sqrt t$ on the chosen side.

# Two separation properties of the price maxima

Use the scale variable $u\in[1,b]$. At level $i$ the root $r=2q$ satisfies
$$
 I(2q)=ub^{-i},\qquad I(r)=1-r+r\ln r .
$$
By *Density*, for values above $a=0.21688$ only the prices $F_h$, $5\le h\le12$, on the interior of $\mathcal B=[0.535,0.595]\times[0.278,0.345]$ need be considered. The phase $v$ gives grid points $x=(2q)^{v-\ell}$. By a vertical maximum we mean the unique maximum over $x$ for a given price at fixed $q$. In the indicated rectangle it occurs at $x_h(q)\in(0.298,0.318)$, by the derivative signs and the Hessian bound of *Density*. Let
$$
 m_h(q)=F_h(q,x_h(q)),\qquad M_{i,h}(u)=m_h(q_i(u)).
$$
Both are analytic on the relevant intervals, with $m_h'=F_{h,q}(q,x_h(q))$. A maximum is active if the price wins at that point on its own phase grid, allowing ties. We require no comparison with the realized phases on other levels. For an active maximum above $a$, stationarity in scale can occur only at $C_*$ by the active stationary point test of *Density*.

The following two facts are proved by the directed checks below.

1. If vertical maxima of distinct levels are active at a common scale and have the same value above $a$, their scale derivatives are nonzero and have opposite signs. The smaller rate has positive derivative. In particular there are at most two such levels.
2. At any of the six within-level tangencies of *Constants*, no other level has an active vertical maximum at the same scale and value.

For the first fact, the rates of two relevant levels can differ only by a factor of 2 or 4 since $I(1.19)<8I(1.07)$. Divide the $q$ range into 60 closed intervals $J_i=[i/1000,(i+1)/1000]$, $535\le i<595$. In the next table $i,j$ index intervals, independently of the level labels. Only these pairs survive the tests for possible active maxima with overlapping height bounds and compatible rates.

| $i$ | $j$ | Rate ratio | Price on $J_i$ | Price on $J_j$ |
|---:|---:|---:|---:|---:|
| 542 | 586 | 4 | 5 | 8 |
| 542 | 587 | 4 | 5 | 8 |
| 554 | 577 | 2 | 6 | 7 |
| 554 | 578 | 2 | 5 | 7 |
| 554 | 578 | 2 | 6 | 7 |
| 555 | 578 | 2 | 5 | 7 |

These are possible boxes, without an assertion that every pair occurs. In each case the two $q$ derivatives satisfy $m_h'>0.005$ on the left and $m_{h'}'<-0.01$ on the right. As $dq_i/du=1/(2b^i\ln(2q_i))>0$ for level $i$, the first fact follows. Three distinct levels are impossible since their middle rate would have to carry both signs for the same selected maximum.

For the second fact use the contact boxes of *Constants*. At each of the six locations, test all rates $2^k I(2q)$ with $k=-2,-1,1,2$. This includes the ratio-four cases. Thirteen rates lie outside the strip. For each of the remaining eleven, the enclosure of every potentially active vertical maximum is disjoint from the contact height enclosure. This proves the second fact, including contacts whose coefficient may vanish after multiplication by the probabilities of other levels.

# Phase intervals and moving cuts

Fix $z_0\in[L_b,C_*)$. For $z$ near $z_0$ the distribution function of the limiting law is
$$
 D_b(z)=\frac1{\ln b}\int_1^b \prod_{i=1}^{10}D_i(u,z)\,\frac{du}{u},
 \qquad
 D_i(u,z)=\Pr(P_i(u,V_i)\le z).
 \tag{3}
$$
Here $P_i$ is the clipped maximum of *Distribution* on one phase circle, and $V_i$ are independent uniform phases. We have $z_0>a$, so clipping has no effect at a boundary of these phase sets.

## A local description at fixed scale

Fix $u_0$. For each level only finitely many phases have $P_i(u_0,v)=z_0$, since each of the finitely many price and grid combinations has at most two points at fixed $q$ by vertical strict concavity. Take small disjoint closed arcs around these phases, with the hits in their interiors. On the compact complement of their interiors all signs stay fixed near $(u_0,z_0)$. Use local lifts across phase zero, translating indices as in *Density*. Shrink the arcs and the parameter neighborhood so that inside each arc only candidates attaining the maximum at its central hit are needed. This is possible by the finite reduction, strict gaps for other candidates and exclusion of the edges of $\mathcal B$. Each retained candidate is analytic there, even across the end of the scale block.

Denote one candidate by $F(u,v)$ in these coordinates. If $F_v\ne0$ at the hit, its endpoint $F=z$ is analytic in $(u,z)$. If $F_v=0$, then $F_{vv}<0$ by strict vertical concavity and the nonzero phase derivative of $x$. There is an analytic critical phase $v_*(u)$ with value $M(u)=M_{i,h}(u)$ and $M'(u_0)\ne0$. Locally
$$
 M(u)-F(u,v)=(v-v_*(u))^2 A(u,v),\qquad A>0
$$
with $A$ analytic by Taylor expansion. Inverting the signed square-root coordinate and grouping even and odd powers shows that both possible endpoints have the form
$$
 P(u,z)\pm \sqrt{M(u)-z}\,Q(u,z)
 \tag{4}
$$
on $M(u)\ge z$, with analytic $P,Q$. If $M(u)<z$ the candidate imposes no restriction there. Taking the arcs sufficiently small and then reducing the parameter neighborhood ensures all endpoint branches that exist stay inside the arcs, by continuity and the strict endpoint signs.

## When the ordering can change

For each arc, cut the scale interval where endpoints appear, disappear or exchange order. A birth or death in (4) has analytic cut $u=M^{-1}(z)$. Coincidence between endpoints of distinct candidates in the same arc can occur only at a solution $F=G=z$. All candidate pairs on this arc tied at its center. At a transverse intersection the cut is analytic by the implicit function theorem. At a tangency the equality is a regular analytic graph in $(q,x)$ with a nondegenerate maximum of the common value along it, by *Constants*. The equality graph is regular also in $(u,v)$ by the local change of variables of *Density*. Inverting the signed square root of the loss from the maximum along this graph gives cuts analytic in $\sqrt{z_0-z}$ on the lower side, with no nearby solutions on the upper side. At these tangencies the two phase derivatives are nonzero and no third candidate ties, by the same certificate.

These cases include all multiple switches. At a multiple transverse tie take the union of the pairwise cut lists, even if some cuts do not affect the final length. Shrinking the neighborhood suffices since the local solution descriptions exhaust every pair near the central hit. The ordering of a finite list of cuts analytic in $\sqrt{t}$, for $z=z_0\pm t$, stabilizes for small positive $t$ by the first nonzero Taylor coefficient of each difference, with identical cuts counted once. Constant integration limits are included in the list. On each intervening open region the order of endpoints and the accepted gaps between them are fixed. Thus the length of the accepted phase set on that arc is a sum of signed endpoints and constants. Overlaps of translated hits are counted just once by testing the maximum on each gap.

This constructs the moving cuts more precisely than general one-variable subanalytic selection would require. The only potentially nonanalytic cuts in $t$ come from the six tangencies. In particular each arc either uses analytic cuts only, or has a tangency and uses exclusively simple analytic phase endpoints there.

# Integration and the Lipschitz remainder

For each $u_0$ the construction applies on a product neighborhood in $(u,z)$, with one-sided scale limits allowed at $1,b$. Use compactness to split $[1,b]$ into finitely many fixed intervals, each contained in such a neighborhood, and take a common sufficiently small range of $t$. The neighborhoods may first be shrunk so the analytic factors used below extend over the closures of the chosen intervals. There is no variable cut introduced by this fixed subdivision.

On one such interval expand the product in (3) by first writing each $D_i$ as a sum of its constant part and the lengths on its separate arcs. Each product term then uses **at most one arc per level**. Use only the cuts of these selected arcs to integrate that term. This order of operations matters. Superimposing the cuts of all arcs in advance could put an unrelated square-root cut into the integration bounds for a radical from the same level.

After sorting the selected cuts and expanding the endpoint sums on a piece, each term is an analytic factor, including $1/(u\ln b)$, times a product of radicals from (4). Every radical comes from a different level and vanishes at the original center $(u_0,z_0)$. It is used only on intervals where its radicand is nonnegative.

* **No radicals.** The integration bounds are analytic in $\sqrt t$. Integrating an analytic function of $(u,z)$ between these bounds gives an analytic function of $\sqrt t$ by taking a local primitive.
* **One radical.** Every cut in this product term is analytic in $t$. Indeed its own arc cannot be a tangency, and by the second separation property no selected arc of another level can be a tangency either. Substitute $s=M(u)-z$ using the nonzero derivative. The remaining integrand is $\sqrt s$ times a function analytic in $(s,z)$. Its primitive starting at zero is $s^{3/2}$ times an analytic function, by scaling the integration variable to $[0,1]$. Both bounds in $s$ are nonnegative and analytic in $t$, giving a convergent series in $\sqrt t$ even if a bound vanishes identically.
* **Two radicals.** The same exclusion proves analyticity of the bounds in $t$. The two scale derivatives have opposite signs by the first separation property. Feasibility confines the interval to the shrinking region of the integration lemma, which gives analyticity in $\sqrt t$ and order at least two in $t$.
* **Three or more radicals.** The first separation property rules this out.

This proves convergence in $\sqrt t$ of the distribution function on each side at every $z_0<C_*$ in the support. At $C_*$ the argument in *Distribution* gives the stronger conclusion of ordinary one-sided analyticity. The upper event localizes to the unique price-six maximum with analytic weight $2/(xI(2q)\ln b)$. The change to a disk in that proof is analytic because the positive definite Taylor matrix has an analytic Cholesky factor near the center, obtained by division and positive square roots. Integrating the convergent series of the transformed weight on the disk of radius $\sqrt{2t}$ eliminates all odd homogeneous terms by symmetry. Thus the upper tail is analytic in $t$.

Differentiate the convergent distribution series on the punctured sides. The only possible negative power in the density would be $t^{-1/2}$, excluded by the continuity and finite one-sided limits of *Density*. This proves (1). No alternative convergent expansion of the type in *Density* can contain nonzero logarithmic terms after collection. Passing to a common fractional power, a first nonzero coefficient polynomial in $\ln t$ in the difference would dominate the higher powers near zero, contradicting equality.

By *Constants* the coefficient $V_\pm(0)$ vanishes except on the indicated lower sides. Thus (2) removes precisely the terms of exponent $1/2$ in the density. Every other subtraction is locally analytic near the point under consideration or identically zero there. The resulting local series has bounded derivative on each punctured side, since the first possible nonconstant power is now $t$. The two sides have the same limiting value, so the Lipschitz estimate holds across the center as well. A finite subcover of the compact support gives the global estimate. This proves the theorem. $\square$

For ratio two the Lipschitz remainder actually has unequal one-sided derivatives at $z^\dagger$ from *Regularity*. Its density correction on the lower side is $-2H(0)(z^\dagger-z)+O((z^\dagger-z)^2)$ with $H(0)>0$, and the square-root subtractions are analytic near this point. Thus Lipschitz continuity here does not imply continuous differentiability.

# Reproducing the separation checks

With Python 3.10 or newer and assertions enabled run in the directory of the preceding scripts.

    python3 verify_density.py | diff - density-checks.txt
    python3 verify_constants.py | diff - constants-checks.txt
    python3 verify_expansions.py | diff - expansions-checks.txt

All calculations are rational or outward rounded with the conventions of *Density*. For clarity, here is the enclosure of a single peak over $J=[c-d,c+d]$. One Newton step at $q=c$ gives a test height $y$ in $(0.298,0.318)$ from a fixed rational starting guess for each price. Only the inclusion of the resulting test point is used. Write $F=F_h$. By the mixed derivative bound and $F_{xx}\le-1/2$, throughout $J$ we have
$$
 |x_h(q)-y|\le e=2\left(|F_x(c,y)|+d\sup_J|F_{qx}(q,y)|\right).
$$
The checker uses the interval form of this bound and verifies containment of the expanded vertical box in the domain. The residual signs of *Density* on this box remove prices that cannot be active. Enclose $m_h'$ by
$$
 S=F_q(c,y)+[-d,d]F_{qq}+[-e,e]F_{qx},
$$
using derivative intervals on the expanded box. Then
$$
 m_h(J)\subset F(c,y)+[0,F_x(c,y)^2]+[-d,d]S .
$$
Indeed the improvement over the test point at the center is at most the squared vertical derivative by strong concavity. Prices whose height bound does not exceed $a$ are irrelevant.

For every ordered pair of cells compare the two rate intervals with multipliers 2 and 4, then compare all retained height intervals when the rates can match. This yields the six rows above. The second test uses the horizontal centers of *Constants* with radius $10^{-19}$ and the contact values with radius $10^{-13}$. It applies the same peak test on each much smaller interval obtained by the 40 directed rate bisections of *Constants*. The checks allow equality throughout all exclusion tests unless a strict separating bound is verified.

# Scope and limitations

The result concerns the original recursion and the iterated law of *Distribution*. First take the critical field limit for each fixed multiplier $\beta$. Then sample $t=\ln(\beta A/p)=\lambda_0 b^N U$ with density $1/(u\ln b)$ for $U$ on $[1,b]$ and let $N\to\infty$. The local expansion variable above is distance to a threshold in the resulting law. No finite-block density estimate or simultaneous growth theorem for multiplier and field degree is claimed. The adjustable recursion has a point mass at $C_*$ in its corresponding limit. This proof neither enumerates all weaker singularities nor supplies a numerical Lipschitz constant.

At fixed multiplier independent sampling of accepted spaces with zero offsets on the fixed curve gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. This gives no distribution for exceptional selections. Each step has at least $2^{n^2/4-O(n^{1.96})}$ accepted choices. Every sibling extends its parent, contains the common seed, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling takes $d=0=o(a_{\rm in})$.

The *Conditioned* degree conclusions hold in every sibling for arbitrary offsets and nonzero $b_*,c$. Intersect the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/c^2)$. An empty intersection yields the unit by degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are exactly the pullbacks of affine forms vanishing on compatible labels, and the iterative Boolean degree for a reduced basis is $\Omega((n/\log n)^{1/3})$ in every binary basis and monomial order. Independent mathematical review is pending.
