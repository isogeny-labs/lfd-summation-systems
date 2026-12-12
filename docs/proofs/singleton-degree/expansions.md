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
