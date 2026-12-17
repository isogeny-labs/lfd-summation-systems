The four-phase bound in *Global phase multiplicity and nested scales* raises a separate question about the fractional model when each contact can move independently. We allow any fixed number of contacts. Prescribing their locations by the original mesh would impose additional constraints.

# A count and an exact change of scale

Let $g(y)=(y_+)^{3/2}$ and fix an integer $k\ge1$. Prescribe a positive weight $W_i$ for each contact, numbered in order from right to left. For a real slope $a$ and $b_1>\cdots>b_k>0$ set
$$
 F_0(y)=ay-y^2/2+g(y)-\sum_{i=1}^k W_i g(b_i-y),\qquad y\in\mathbb R .
$$
A full tie means $k+2$ distinct global maxima.

**Lemma.** There are at most $k+2$ local maxima. In a full tie they are all nondegenerate, one on the negative axis and one in each of the $k+1$ open positive intervals cut out by the contacts.

**Proof.** The function is coercive for maximization and $C^1$. The negative axis has strictly negative curvature. At zero a stationary point would be followed on the right by a positive increment $y^{3/2}+O(y^2)$. Between positive contacts
$$
 F_0''(y)=-1+\frac{3}{4\sqrt y}-\sum_{b_i>y}\frac{3W_i}{4\sqrt{b_i-y}}
$$
is strictly decreasing. Hence any interior local maximum has strictly negative curvature and the derivative is strictly negative thereafter up to the next contact. Indeed a stationary point of zero curvature would have negative derivative just to the left. Assign any contact maximum to the interval immediately to its left, which by continuity of the derivative can have no earlier interior maximum. The interval immediately to its right could then have no maximum even at its right endpoint. Its curvature cannot start positive, since that would give an immediate increase from the stationary contact. Thus it has strictly negative curvature throughout. This proves the count and excludes contacts in the equality case. $\square$

## Passing one contact at a time

Set $s_i=W_i^{-2}$. We derive an exact recursion, starting with $A_0=a$, $U_0(v)=v^2/2$ and $P_0=1$. At stage $i-1$, the remaining contacts have coordinates $b_j/P_{i-1}^2$ for $j\ge i$ in the objective
$$
 F_{i-1}(v)=A_{i-1}v-U_{i-1}(v)+g(v)
 -\sum_{j=i}^k W_j g(b_j/P_{i-1}^2-v).
$$
Here $U_{i-1}$ vanishes to second order at zero. Put
$$
 \frac{b_i}{P_{i-1}^2}=s_i q_i^2,\quad q_i>0,\qquad
 t_i=\frac{4s_i q_i}{3},\quad P_i=P_{i-1}t_i,\qquad
 A_i=\frac{A_{i-1}+3q_i/2}{t_i}.
 \tag{1}
$$
Thus $t_i$ is the reciprocal curvature magnitude at zero of the term being removed. Define
$$
 \begin{aligned}
 T_s(v)&=\frac{27}{64s^2}
 \left[\left(1-\frac{16sv}{9}\right)_+^{3/2}-1+\frac{8sv}{3}\right],\\
 U_i(v)&=t_i^{-3}U_{i-1}(t_i^2v)+T_{s_i}(v).
 \end{aligned}\tag{2}
$$
The new objective $F_i$ with contacts $j>i$ then satisfies
$$
 F_{i-1}(t_i^2 v)=-s_i q_i^3+t_i^3 F_i(v). \tag{3}
$$
Indeed the old contact in the new coordinate is at $9/(16s_i)$, and its value and first derivative in the old coordinate at zero are $-s_i q_i^3$ and $3q_i/2$. Subtracting this affine part gives exactly $-t_i^3 T_{s_i}$. The other fractional terms transform by homogeneity. In particular (3) holds on the entire real line.

For analytic continuation near $s_i=0$ and bounded $v$, the numerator in (2) after removing its constant and linear terms starts at order $s_i^2$. Thus $T_s$ extends analytically with $T_0(v)=v^2/2$. The other contribution to $U_i$ extends at $t_i=0$ since $U_{i-1}(v)=v^2 Z_{i-1}(v)$ near zero, giving $t_i v^2 Z_{i-1}(t_i^2 v)$. One can also reconstruct the locations directly from the successive slopes via
$$
 q_i=\frac{-A_{i-1}}{3/2-4s_i A_i/3},\qquad
 b_i=P_{i-1}^2 s_i q_i^2 .
 \tag{4}
$$
For slopes in a compact subset of the negative axis this gives positive $q_i$ and strictly ordered contacts when all $s_i>0$ are sufficiently small.

# Sharpness and uniqueness for all sufficiently large weights

**Theorem.** For every fixed $k\ge1$ there is $M_k$ such that for every prescribed vector with $\min_i W_i>M_k$ there is exactly one $(a,b_1,\ldots,b_k)$ giving a full tie with the stated ordering. No comparison between the weights is needed. All $k+2$ maxima are nondegenerate. The $k+1$ successive differences of their values, continued at the corresponding local maxima, have invertible derivative with respect to these $k+1$ tuning variables.

Write the positions in decreasing order as $y_0,\ldots,y_k,y_-$, with $y_-<0$. Put $v_i=y_i/P_i^2$ and $l=y_-/P_k^2$. The slopes $A_i$, the $q_i$, these normalized positions and the original tuning extend real analytically to a neighborhood of $s=0$ in $\mathbb R^k$. At the corner their normalized data are
$$
 \begin{aligned}
 A_0=\cdots=A_{k-1}&=-1/2,\qquad A_k=-27/64,\qquad q_i=1/3,\\
 v_0=\cdots=v_{k-1}&=1,\qquad v_k=81/64,\qquad l=-27/64 .
 \end{aligned}\tag{5}
$$
Here and below only $s_i>0$ are used as finite model parameters.

## A regular system of tie equations

Use $A=(A_0,\ldots,A_k)$ as variables near (5) and reconstruct $q_i,t_i,P_i$ by (1) and (4). Write
$$
 J_i(v)=A_i v-U_i(v)+g(v).
$$
For $i<k$ let $v_i$ solve $J_i'(v_i)=0$ near one, and solve $J_k'(v)=0$ near each of $81/64,-27/64$ to get $v_k,l$. These functions of $(A,s)$ exist and are real analytic by the implicit function theorem. Indeed all arguments stay away from zero and $U_i(v)=v^2/2$ at $s=0$. The second derivatives at the indicated points are $-1/4,-1/3,-1$ respectively. Thus they give local maxima for real parameters nearby. Define
$$
 V_i=J_i(v_i),\qquad V_-=J_k(l),
$$
where the symbols denote critical values. At (5) the first $k$ values vanish and $V_k=V_-=729/8192$.

For positive $s$ small enough each $v_i$ lies above all remaining contacts at its scale, since the largest is $s_{i+1}q_{i+1}^2$ when $i<k$. Each $v_i$ for $i>0$ is below the most recently removed contact $9/(16s_i)$. Hence the positive positions $P_i^2v_i$ lie in exactly the desired pieces, and the recursion identifies all the local maxima. Put
$$
 E_i=V_i+s_{i+1}q_{i+1}^3-t_{i+1}^3 V_{i+1}\quad(0\le i<k),
 \qquad E_k=V_k-V_- .
 \tag{6}
$$
By (3), the original successive differences in decreasing position order are precisely $P_i^3 E_i$, including the last one. This is the reason for retaining the constant in (3).

The equations $E=0$ are analytic also at the corner, where the last two terms of every $E_i$ with $i<k$ vanish identically in $A$. At $s=0$ the functions $U_i$ are independent of $A$. Stationarity cancels the derivatives of the positions in differentiating the values. Thus at (5)
$$
 \frac{\partial E}{\partial A}
 =\operatorname{diag}(1,\ldots,1,27/16).
 \tag{7}
$$
Analytic implicit inversion yields one branch $A(s)$ in this neighborhood, with no restriction on the ratios of the positive parameters. Along it the $k+2$ local maxima have equal values. Since $F_0$ tends to $-\infty$ at both ends, a higher value would require another local maximum, contrary to the lemma. This proves existence.

## Transversality in the original variables

At fixed positive $s$ the map $A\mapsto(a,b_1,\ldots,b_k)$ is lower triangular with first diagonal entry one. For $i\ge1$, $P_{i-1}$ is independent of $A_i$, so (4) gives
$$
 \partial_{A_i} b_i=2b_i\frac{4s_i/3}{3/2-4s_i A_i/3}>0 .
$$
At a tie the derivatives of the row factors $P_i^3$ multiply zero. Consequently the determinant of the original successive value differences in the original variables equals
$$
 \frac{\left(\prod_{i=0}^k P_i^3\right)\det(\partial E/\partial A)}
 {\prod_{i=1}^k \partial_{A_i} b_i} . \tag{8}
$$
This is positive by (7) and continuity after shrinking the neighborhood. Thus transversality holds even when the original spacings differ by many orders of magnitude. The statement is one of invertibility for each tuning, with no uniform lower bound required.

## Why every full tie enters the analytic branch

Let $s_i\to0$ for all $i$ along an arbitrary sequence of full ties. We use (1)–(3) starting from the actual contacts, without assuming bounded normalized data. At each stage $i$ the negative maximum persists under positive rescaling. Strict concavity there gives
$$
 0>F_i'(0)= A_i+\tfrac32\sum_{j>i} W_j\sqrt{b_j/P_i^2}.
 \tag{9}
$$
At $v_i$ all remaining contacts are inactive. Up to that point on the positive axis, $U_i''\ge1$. This is immediate for $i=0$. For $i>0$, $T_{s_i}''(v)=(1-16s_i v/9)^{-1/2}\ge1$ on $[0,v_i]$, since $v_i<9/(16s_i)$ by the ordering. The preceding contribution is convex there by (2) and convexity of every $T_s$. We conclude
$$
 0>A_i=U_i'(v_i)-\tfrac32\sqrt{v_i}
 \ \ge\ v_i-\tfrac32\sqrt{v_i}\ \ge -9/16,
 \qquad 0<v_i<9/4 .
 \tag{10}
$$
In particular $0<q_{i+1}<3/8$ for $i<k$ by (9). Thus every $t_i\to0$. On any fixed compact interval, (2) now gives $U_i(v)\to v^2/2$ through two derivatives by induction. Indeed the inherited second derivative is $t_i U_{i-1}''(t_i^2v)$ and both value and derivative vanish at zero. The analytic portion of $T_{s_i}$ covers every such interval eventually. Negative second derivative of $J_i$ at $v_i$ then gives $\liminf v_i\ge9/16$.

For $i<k$ the value $J_i(v_i)$ tends to zero. For the lower bound compare with
$$
 F_i(0)=-\sum_{j>i} W_j (b_j/P_i^2)^{3/2}.
$$
The sum of $W_j\sqrt{b_j/P_i^2}$ is bounded by (9)–(10) and the largest $b_j/P_i^2=s_{i+1}q_{i+1}^2$ tends to zero. For the upper bound the next positive maximum is at some $w$ strictly between zero and this largest remaining contact, and has the same value. Since $A_i<0$, $U_i\ge0$ and the penalties are nonpositive, $F_i(w)\le w^{3/2}\to0$. Combining with stationarity gives
$$
 0=J_i(v_i)+o(1)=\tfrac12(v_i^2-v_i^{3/2})+o(1).
$$
Hence $v_i\to1$ and $A_i\to-1/2$ for all $i<k$. By (4) and (10) this forces $q_i\to1/3$ for every $1\le i\le k$.

At the final stage the negative maximizer $l$ lies in $(-1,0)$ eventually, since $F_k'(-1)=A_k-U_k'(-1)>0$ by (10) and convergence of $U_k'$. Take any convergent subsequence of $A_k,l,v_k$ with limits $A,L,R$. The limiting positions maximize $A v-v^2/2+g(v)$ on the line by compact convergence and comparison with each fixed competitor. They are distinct because $L\le0$ and $R\ge9/16$. The case $L=0$ would force $A=0$ by stationarity and contradict maximality just to the right. Hence $L=A<0$, $A=R-3\sqrt R/2$, and equality of the two values gives $A^2=R^2-R^{3/2}$. Substitution gives $\sqrt R=9/8$, so $A=L=-27/64$ and $R=81/64$. These limits hold without further extraction.

This proves convergence of all the normalized data to (5). In particular each critical point must eventually be the local one used for (6), and those equations force the analytic branch. If there were other tunings for arbitrarily large minimum weight, a sequence of them would contradict this conclusion. This proves global uniqueness for the asserted range. $\square$

# Locations, slopes and spacings

Let $\epsilon=\max_i s_i$ and define $Q_0=1$, $Q_i=\prod_{j=1}^i(4s_j/9)$. For fixed $k$ the analytic branch gives
$$
 \begin{aligned}
 P_i&=Q_i(1+O_k(\epsilon)),&
 b_i&=\frac{s_i Q_{i-1}^2}{9}(1+O_k(\epsilon)),\\
 y_i&=Q_i^2(1+O_k(\epsilon))\quad(0\le i<k),&
 (y_-,y_k)&=Q_k^2\left((-27/64,81/64)+O_k(\epsilon)\right).
 \end{aligned}\tag{11}
$$
In particular $y_i-y_{i+1}\sim Q_i^2$ for $0\le i<k$ and $y_k-y_-\sim27Q_k^2/16$. The relative errors in (11) follow by taking out the exact factors of $s_i$ in (1) and (4) before using analyticity.

For a more precise slope law put $s_0=0$. Then
$$
 A_i=-\tfrac12+\frac{10s_i-s_{i+1}}{27}+O_k(\epsilon^2)\quad(0\le i<k),
 \qquad
 A_k=-\frac{27}{64}+\frac{381}{1024}s_k+O_k(\epsilon^2).
 \tag{12}
$$
Indeed by (2) for bounded $v$,
$$
 U_i(v)=v^2/2+s_i C(v)+O_k(\epsilon^2),\qquad
 C(v)=2v^2/9+4v^3/27 .
$$
The inherited quadratic gives the first term of $C$, since $t_i=4s_i/9+O_k(\epsilon^2)$ for $i\ge1$, and the Taylor expansion of $T_{s_i}$ gives the cubic. Stationarity removes first-order changes of position from the values. Hence (6) gives the coefficient $C(1)=10/27$ for the current parameter and $-1/27$ for the next one. For $i=k$ the coefficient is $(C(81/64)-C(-27/64))/(27/16)=381/1024$. In particular the original slope satisfies the relative correction
$$
 a=-1/2-s_1/27+O_k(s_1\epsilon).
$$
For this last refinement note that at $s_1=0$, the equation $E_0=0$ forces $A_0=-1/2$ independently of the other small parameters. Analyticity therefore factors $s_1$ out of the entire correction.

## Two contacts

Write $W_1=\Lambda$, $W_2=\mu$, $b_1=\beta$, $b_2=\chi$ in the notation of *Global phase multiplicity and nested scales*. Then
$$
 K=3\Lambda/(4\sqrt\beta)=1/P_1,\qquad H=3\mu/(4\sqrt\chi)=1/P_2 .
$$
The two contact limits $\Lambda^2\beta\to1/9$ and $\mu^2 K^2\chi\to1/9$ are just the limits of $q_i^2$. In increasing position order $(y_-,y_2,y_1,y_0)$ the successive gaps are asymptotic to
$$
 \frac{27}{16H^2},\qquad \frac1{K^2},\qquad 1 .
$$
Thus the three spacings required by the phase analysis coexist at a single tuning in this independent model. In the phase problem one would have to realize the tuning with the original mesh and control the remaining terms of that objective.

# Certified examples and scope

Use Python 3.10 or later with assertions enabled in the proof directory.

    python3 verify_global_multiplicity.py | diff - global-multiplicity-checks.txt
    python3 verify_nested_ties.py | diff - nested-ties-checks.txt

The second checker certifies existence for six specific weight vectors without relying on an unspecified threshold. For each example it takes the closed box of slopes of radius $1/1024$ in each coordinate about (5), and brackets the stationary positions within $1/64$ of their respective centers. On each face it verifies the two endpoint derivative signs and strictly negative curvature throughout each required position interval. It repeats these derivative and curvature checks on the whole slope box, giving continuous critical point functions there by uniqueness and implicit inversion. The contact inequalities checked there put the brackets strictly inside the required pieces.

All computations enclose the exact quantities by dyadic intervals with outward rounding to multiples of $2^{-320}$ and integer square roots for the radicals. To evaluate (2) without cancellation, for $w=\sqrt{1-16sv/9}>0$ the checker uses
$$
 T_s(v)=\frac{4v^2(w+1/2)}{3(1+w)^2},\qquad
 T_s'(v)=\frac{2v}{1+w},\qquad T_s''(v)=1/w .
$$
Taylor bounds about the position centers enclose the critical values. The checker verifies that the corresponding residual $E_i$ is negative on the lower face of coordinate $A_i$ and positive on the upper one, 46 strict signs in total. By the Poincaré–Miranda theorem there is a common zero in each box. Equivalently, project $A-E(A)$ onto the box coordinatewise and use Brouwer's fixed point theorem. The strict signs exclude a fixed point on the boundary, so a fixed point gives $E=0$. The count then makes the tie global. These finite checks certify existence, while the analytic argument gives uniqueness for sufficiently large minimum weight.

## Scope

This is a result about freely adjustable contacts in a scalar model. It gives no proof that a given rectangle, or any rectangle in the original phase problem, realizes these parameters. The global bounds in *Global phase multiplicity* apply to that problem, but their sharpness on the mesh remains open. We make no claim about the number of exceptional exponents in a mesh window or about full spectrum for the square. No aspect or arithmetic type is assigned to either actual optimizer. No equidistribution is assumed on an admissible block orbit. The contact count $k$ here is independent of the dimension parameter used below.

The arithmetic interpretation has a separate gauge on shifts. Retain the assumptions of *Generic law*, Section 6, including irrational $\sigma$, fixed positive $s$ and lower height $h$ in that setting, divergence at every positive cutoff and summability for the grouped peaks above $h/2$. For a prescribed first sequence, suppression means finite Hausdorff measure in the shift gauge on some open arc of fixed second shifts at the specified exact limsup height. By *Exact supremum of suppressed interval widths*, the supremal normalized width $\ln(H/h)/p$ obtainable by choosing the first sequence equals the minimum of the scalar phase width over the nonempty compact divergent phase set. Write $\mathcal M(r,p)$ for the set of maximizing phases. Each nonempty compact subset of $\mathcal M(r,p)$ thus gives the scalar maximum. In particular either extreme singleton and the pair are possible abstract phase sets at any exceptional exponent. For the pure power gauge the continued fraction examples of *Generic law* allow each such finite prescription separately at fixed exponent, with arbitrarily rapid denominator growth.

Under the divergence test almost every sequence of independent uniform first shifts has no suppressed height by *Exact positive heights*. Infinite measure on every open arc does not imply membership of any particular second shift. By *Dual sums* the original recursion uses the pair of zero shifts. Neither the abstract examples nor the result on independent first shifts classifies that pair.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ above are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
