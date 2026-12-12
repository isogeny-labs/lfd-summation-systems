# Result

**Theorem.** Fix nonzero $b,c$ in a finite binary field. There are nested extensions $\mathbb F_{2^n}$ and nested binary subspaces $U$ of dimension $n/2$ such that
$$
 (xy)^2+cxy+c^2(x+y)^2+b=0,\qquad x,y\in U,
$$
has the same unique ordered zero throughout and its coordinate equations have iterative Boolean solving degree
$$
 \Omega\!\left((n/\log n)^{1/3}\right).
$$
One may prescribe any $a_0$ with $a_0^4+ca_0^2=b$ and $c^2a_0^2\ne b$, and start above any finite singleton seed for that root. The fixed target option of Fixed remains available. The product span $P(U)=\langle xy:x,y\in U\rangle_{\mathbb F_2}$ can be the entire field, with maximal free sum dimension
$$
 \dim_{\mathbb F_2}\big(c^2\{x^2:x\in U\}\cap\{z^2+cz:z\in P(U)\}\big)=n/2.
$$

We count arbitrary binary combinations of rows and repeated multiplication of relations below the cap by bits, reducing squares. Recovery means deriving the individual equations of the solution bits. Invertible binary basis changes preserve the filtration. The reduced basis of the singleton ideal is the same for all monomial orders. We do not add the diagonal as an inference from the uniqueness promise.

We use **Polynomial** for the paper on first-letter projections and **Cyclic** for the paper on projective lines and neighboring conflicts. The latter already gives $O(D^3)$ blocks through cap $D$. Its block width is proportional to the local radius, of order $D\log D$. Here the table still has that radius, but a stronger estimate on the right endpoints of the participating letters permits width $O(\log D)$.

# Rescaling the local construction

For $D\ge2$ put
$$
 r=\lceil\log_2(D+1)\rceil,\quad m=40+7r,\quad
 q=2^m,\quad S=2^{12+3r},\quad
 B_i=(q/S-64i)q^{i-1}\quad(1\le i\le D).
$$
These are local parameters. The projective field used later is separate. The scale $S$ ensures that small height losses at many successive steps have bounded product. We have
$$
 q\ge 256DS,\qquad q\ge 4 S^2,\qquad
 q^i/(2S)\le B_i\le q^i/S,\qquad B_1\ge S .
$$

Use the function field of the auxiliary cubic
$$
 x^2+x(h^2+h)+a_0^2+ch^2=0,\qquad a_0^4+ca_0^2=b .
$$
As in Polynomial, $H(f)$ denotes the maximum of zero and the pole orders at the two rational points at infinity, $L(B)$ restricts to functions regular elsewhere of height at most $B$, and $\partial f=df/(dx/x)$. We work over a perfect finite field containing the parameters. A cost-$i$ letter at position $z$ represents its $2^z$-th power. Define its core interval to be $[z,z+mi)$. Half-line normality means pairwise disjoint cores.

## Projection estimates

We detail the changes to Polynomial, Sections 2–4. At cost $i$ choose letters in $L(B_i)$ whose derivatives form a basis modulo the previous derivative groups, adapted to increasing height. The earlier groups use each earlier cost-$j$ derivative multiplied by arbitrary $q^j$-th powers of functions regular off the two points. The letters at cost one include $x,h$. The height of a derivative increases by at most one.

The previous projection onto a complement of the earlier groups adds at most $3\sum_{j<i} q^j$ to height. Thus the list of projected cost-$i$ derivatives has height at most
$$
 C_i=B_i+1+3\sum_{j<i}q^j\le 2B_i .
$$
The Cartier separation lemma of Polynomial applies since $32C_i\le q^i$. Its dual maps give a projection with additional height at most $C_i+2q^i\le3q^i$, closing the induction. For a member $v$ of the derivative groups through cost $i$, the distinct Laurent orders argument at each pole still works since $3C_i<q^i$. The earlier projection annihilates the lower groups. The transformed list has orders between $-C_i$ and $2C_i$ after choosing a basis separately at each pole. Distinct orders modulo $q^i$ preclude cancellation of the least order among the terms with $q^i$-power coefficients. For every recovered coefficient $t_g$ at cost $i$ this gives
$$
 q^iH(t_g)\le H(v)+3\sum_{j<i}q^j+2C_i
 \le H(v)+5B_i .
$$
These inequalities use $\sum_{j<i}q^j\le 2q^{i-1}$ and $q/S\ge4S$. The directness of the derivative groups and hence the independence of normal words follow as in Polynomial, by differentiating at the first position and taking roots of the tails.

## A small relative error

Use the moving function of the expansion algorithm in Polynomial, called the front. Before testing whether to absorb the next letter, process a constant immediately and lower the budget $p>1$ whenever the current function $f$ has $H(f)\le B_{p-1}$. Repeat until the budget is minimal. This remains legal since the remaining list starts at or after the current position. If a cost-$j$ letter starts $b'<mp$ positions later, absorb it at the current start with budget $p+j$. The height is bounded by
$$
 B_p+(q^p/2)B_j\le B_{p+j}
$$
since $1/(Sq)+1/(2S)\le1/S-64D/q$.

When no absorption is due, use the adapted basis at cost $p$ to remove the derivative of a combination $g_*$ of cost-$p$ letters of height at most $H=H(f)$. Read off the remaining derivative groups in decreasing order of cost $i<p$. This gives the identity
$$
 f=g_*+\sum_{i<p}\sum_{g\text{ of cost }i} g\,t_g^{q^i}+v^2 . \tag{1}
$$
For a residual of height at most $V$, the coefficient satisfies $q^iH(t_g)\le V+5B_i$, and the lifted term and its derivative have height at most $V+7B_i$. Starting with $V=H+1$ gives
$$
 q^i H(t_g)\le B_p+1+7\sum_{j<p} B_j
 \le B_p+64i q^{p-1}=q^i B_{p-i}.
$$
The residual in (1) is a square by the derivative criterion, regular away from the two points after taking the root.

In fact for $\eta=32/S$ we have
$$
 2H(v)\le(1+\eta)H,\qquad
 q^i H(t_g)\le(1+\eta)H . \tag{2}
$$
For $p=1$ there are no lower groups and $2H(v)\le H$. For $p>1$, minimality gives $H>B_{p-1}\ge S$. While $q^i>2(H+1)$ the recovered coefficients have height zero by the estimate with $V=H+1$ and $5B_i\le5q^i/S$. Removing those groups keeps the height at most $H+1$ since $B_i<H$. The remaining groups cost at most
$$
 7\sum_{q^i\le 2(H+1)} B_i\le 28(H+1)/S .
$$
Since $(1+1/S)(1+28/S)\le1+32/S$, this proves (2) for the coefficients and the undifferentiated terms determining the square. In particular $v\in L(B_p)$.


# The right endpoint of an expansion

In (1), the $g_*$ terms issue a letter at the current start and continue with the original list. A term with $t_g$ issues $g$ and advances $mi$ positions with front $t_g$ of budget $p-i$. The square term advances one position with front $v$ of the same budget. A constant leaves just the list. No issued letter can be violated later, since the next original position was at least $mp$ sites ahead whenever (1) was used. Lowering the budget before absorption only shrinks the core under consideration. The expansion terminates by the same argument as in Polynomial. In particular a nonconstant square-root step decreases height by a factor at most $3/4$. Every branch has total output cost at most the input cost.

The coarse radius $R=4mD$ is still valid. While the list has unprocessed positions each advance stays at or before its last position. Once exhausted, the potential $4\log_2 H$ of the nonconstant front starts at most $4mD$. It decreases by at least one on a square-root step and by at least $mi$ when advancing to a nonconstant $t_g$, by (2). Constant results produce no new positions of their own. This proves the support estimate from Polynomial, including for expansions obtained with the new budget rule.

Fix an integer $w$ with $8m\le w<9m$ and put $u=w-m$. Enlarge each core on the right by $u$, giving the arc
$$
 [z,z+mi+u)
$$
for a cost-$i$ letter. For now take positions on a line.

**Endpoint lemma.** Consider an input word of cost at most $D$ whose enlarged arcs have connected union, and let $M$ be its greatest core endpoint. All output cores have endpoints at most $M+2m$. No output starts before the first input position.

**Proof.** The union has length at most $wD$ since $mi+u\le wi$. The span of the input starts is therefore at most $wD$. Along one branch count every transition from a front to a nonconstant root or tail. These transitions each advance by at least one, and the start never moves left, even when restarting on the remaining list. The preceding coarse displacement bound gives at most
$$
 N=13mD
$$
such transitions, since $wD+4mD\le N$. This bound concerns the moving start, including the last front before it terminates.

For the front at position $z$ use the height $2^zH(f)$, called here the absolute height. Absorption adds at most the absolute height of the absorbed letter. On passing to a nonconstant root or tail, the absolute height increases by a factor at most $1+\eta$ by (2). Lowering the budget leaves the height unchanged. Restarting after an output or a constant uses another original input. Consequently each front has absolute height at most $(1+\eta)^N$ times the sum for all original inputs.

We have $2N\eta\le1$. Indeed $2N\eta=832mD/S\le832(40+7r)/(4096\cdot 2^{2r})$, which is less than one at $r=2$ and decreases thereafter. Thus $(1+\eta)^N\le\exp(1/2)<2$. Each original letter contributes at most $2^M/S$, and there are at most $D$ letters. It follows that
$$
 2^zH(f)\le 2D\,2^M/S . \tag{3}
$$
At a minimal nonconstant budget $p$, one has $q^{p-1}\le2S H(f)$. For $p>1$ this follows from $H(f)>B_{p-1}$, and for $p=1$ it is immediate. Hence
$$
 2^{z+mp}\le 2Sq\,2^z H(f)\le4Dq\,2^M .
$$
Since $4D\le q$, this bounds the end of the front core by $M+2m$. Every issued letter has cost at most the current minimal budget and starts there. This proves the assertion. $\square$

# Insertion on the cycle

The finite table transfer of Effective still uses the coarse radius $R=4mD$, the forbidden diameter bound $mD$, and $G=4R+1$. On the half-line the normal expansion is unique by independence, so all subword identities and factorization across gaps greater than $G$ hold exactly as in Polynomial. Take the cycle length $n$ divisible by the coefficient field degree with $n>4D(G+2R+2)$. The empty-gap cut used in Effective leaves ample clearance for the enlarged arcs since $w<9m$ and $D\ge2$. In particular every input through the cap has at least one such cut. Calculations on a cut use the shifted coefficients as in the cyclic table.

There is also a finer factorization. Form the connected components of the union of enlarged input arcs, joining touching intervals as well. Expand each separately. Between successive components the next start is beyond the last core endpoint of the preceding component plus $u$. By the endpoint lemma and $2m<u$, the output **cores** of different components are disjoint. This remains true across the wrap by the choice of cut. The product of the separate expansions is therefore normal and equal to the ordinary expansion by uniqueness on the cut. Enlarged output arcs need not remain disjoint.

Give a normal word of total weight $j$ the penalty
$$
 \rho=jw-\left|\bigcup_{\text{letters }(z,i)}[z,z+mi+u)\right| .
$$
Here $i$ denotes cost, and the intervals are arcs on the cycle. Consider insertion of a cost-one coordinate letter into the weight-graded algebra.

* For a normal insertion the penalty increases by the overlap length with the old union. Equality holds exactly for disjoint enlarged arcs of the new letter and all old letters.
* For a nonnormal insertion its core overlaps some old core. Its enlarged arc therefore overlaps the corresponding old arc by at least $u$, adding at most $m$ to covered length. Only the connected component containing the insertion may change under expansion, since every other component was already normal. If that component has last input core endpoint $M$, it covers up to $M+u$ from its first start. Its outputs begin no earlier and reach at most $M+u+2m$ by the endpoint lemma. Compared with the word before insertion, the total covered length increases by at most $3m$. A term of unchanged output weight $j+1$ thus gains at least $w-3m>0$ in penalty. Lower weights are absent in this graded calculation.

Filter by penalty as in One Axis. Freeze every letter except the cost-one coordinate letters with arcs disjoint from all other arcs. Removing or adding isolated letters preserves the frozen configuration. Conversely all isolated placements around the frozen configuration are normal and have the same penalty, since each contributes exactly $w$ of new length. This gives the required direct sum of separated actions.


# Block size and the tower

Let the seed field have degree $t$ over the binary field. Take
$$
 D=2^t,\qquad w=t\lceil 8m/t\rceil .
$$
Here $r=t+1$ and $t<m$, so $8m\le w<9m$. Choose the projective field size $Q$ as the least power of two at least $2^{128}D$, and use
$$
 p=Q^3+Q^2+Q+1,\qquad n=wp .
$$
In particular $n>4D(G+2R+2)$ and $t\mid n$. The degree $t$ grows very fast from one step to the next. This choice is permitted because the theorem concerns a nested subsequence.

Use positions $b'+wi$ on the cycle with $0\le b'<w$ and $i$ modulo $p$. The label consists of the offset $b'$ and the choice of movable coordinate. A movable arc has length $w$. Thus every forbidden pair of distinct movable variables has distinct labels and lies in the same or two adjacent blocks, including the wrap. One frozen cost-$i$ letter excludes $mi+u+w-1\le(i+1)w-1$ consecutive starting positions for movable arcs. Even with the least favorable alignment these touch at most $i+2\le3i$ blocks. Summing over the frozen costs gives at most $3D$ affected blocks. Only some labels in those blocks may have been erased.

These are precisely the hypotheses of the neighboring-conflict lemma of Cyclic. In particular the bound on sites in the initial zero list there remains $3D$. The bound $9D$ on sites protected during induction, the pivot exclusions and the paired-deletion estimates are unchanged. The block count $p$ and the incidence space depend on $D$, but the graph lemma is uniform in the number of labels.

For clarity, the retained binary space $V_0\subset\mathbb F_{2^n}$ is obtained by requiring
$$
 \sum_{i=0}^{p-1} c_i v^{2^{b'+wi}}=0,\qquad c\in C,\quad 0\le b'<w,
$$
where $C$ is the kernel of the cyclic projective incidence matrix in Cyclic, Section 2. Binary coefficients and cyclicity give descent for this width as well. The incidence rank $k_0$ satisfies $0<k_0<p/64$, and the dimension is $k=w k_0<n/64$. The two copies of the cuts act separately on the movable labels. Positive exactness passes back through the finite penalty filtration as before.

Take a seed space $W_0$ with diagonal singleton $(a_0,a_0)$ and $a_0^4+ca_0^2=b$, $c^2a_0^2\ne b$. As in Fixed, such a root can always be chosen over a finite extension, initially using its binary span. An admissible root may be prescribed, and the initial field can contain the chosen point target. The affine restriction
$$
 x=a_0+sv,\qquad h=sz,\qquad y=x+h^2+h,\qquad v,z\in V_0
$$
uses nonzero diagonal rescalings on the symbols, preserving arc exclusions. The rows remain closed under squaring. Lifting first boundaries cancels mixed products and gives lower-cost cut multiples for repeated indices. This proves the same filtered intersection identity as in Base, Section 6.1. Hence no nonzero affine parameter equation follows through the cap for
$$
 G_0=x^2+x(h^2+h)+a_0^2+ch^2=0 .
$$
The original summation polynomial restricts to $G_0^2+cG_0$.

The scalar count and balancing of Cyclic now apply since $n\ge 2\dim W_0+4k+6$, using $\dim W_0\le t$ and $k<n/64$. In particular some $s\ne0$ gives a direct sum $W_0+sV_0+s^2\phi(V_0)$ preserving the singleton with $1\notin sV_0$, where $\phi$ is squaring. The restriction is injective in the parameters. Balancing preserves the obstruction by restriction and gives the asserted product and sum properties. The balanced degree $n'$ satisfies
$$
 n'\le258wp=O(D^3\log D).
$$
It is a multiple of $n$ and strictly larger than the seed degree. Iterating with each balanced instance as the next seed gives the theorem since the required cap exceeds $D$ and $\log D\le\log n'$. $\square$

# Limits

The new bound concerns one rapidly growing subsequence. It gives no typical-case or running-time estimate. It relies on the preceding function-field, graph, scalar-counting and balancing arguments. The constants are large, and this is a research proof pending independent review.

# Reproducible checks

Run `verify_cube.py` under Python 3 with assertions enabled. Compare the output with `cube-checks.txt`. The script checks projection and merge inequalities at caps 2 through 64 and four larger caps through 256. It checks tower dimensions for seed degrees 1 through 256.

For a separate geometric test, use a 113-site cycle with $m=2$, $w=16$. Insert a cost-one letter at zero into normal inputs with up to three letters of total cost at most five, requiring a core collision. The test allows the affected component to fill the entire extra $2m$ sites on the right. It checks 226,254 cases, including 143,416 with coverage across zero. On 13 blocks it also compares the forbidden starts with direct arc intersection for all 1,872 alignments of costs 1 through 9. These finite checks test inequalities and geometry only. They do not verify the function-field identities or homological arguments.
# Smooth local statistics with both translations fixed

Use *Shrinking lower tail* with $\Lambda=\lambda_0 b^N$, $b=2,4$, and put
$$
 \epsilon=\Lambda^{-1/3},\quad R=1/\epsilon,\quad
 M=\Lambda\epsilon=R^2,\quad \mu=\Lambda\epsilon^2=R .
$$
Use unshifted lifts $f,g$ at the two active levels and add prescribed translations $\eta,\xi$, which may vary with the block. With signed circle representatives write
$$
 Z(u)=\epsilon^{-1}(u-u_b,\langle f(u)+\eta\rangle,
                         \langle g(u)+\xi\rangle).
$$
For a real smooth compactly supported test function $P(z,v,w)$ define
$$
 I(P)=\epsilon^{-3}\int_1^b P(Z(u))\,\omega(u)\,du,\qquad
 \omega(u)=1/(u\ln b).
$$
Only the local chart near $u_b$ is needed. Let $e(t)=\exp(2\pi\mathrm i t)$, $\sigma=V_j/V_i$ and
$$
 L(a)=g(u_a)-a f(u_a),\qquad g'(u_a)/f'(u_a)=a
$$
for $a$ near $\sigma$. This is the exact action in *One-shift covariance at growing scales*.

**Lemma.** Put $D=V_i/K$, $\omega_b=\omega(u_b)$ with $K=h_j''(u_b)-\sigma h_i''(u_b)>0$ as in *Critical covariance*. For $x>0$ set
$$
 W(x,y)=\frac{\omega_b}{\sqrt{Kx}}
 \int_{\mathbb R^2}P(Dy/x,v,w)e(x(\sigma v-w))\,dv\,dw .
$$
For fixed $0<\delta<1<T$ and sufficiently large fixed $C$ depending on the support,
$$
 \begin{aligned}
 I(P)={}&\omega_b\int_{\mathbb R^3}P+
 \frac{2}{R}\operatorname{Re}
 \sum_{\substack{\delta R<h\le TR\\ |p-\sigma h|\le Ch/R}}
 W(h/R,p-\sigma h)\\
 &\hspace{16mm}\cdot e\big(h L(p/h)+h\xi-p\eta+1/8\big)
 +O_P(\sqrt\delta+T^{-2})+o_{P,\delta,T}(1).
 \end{aligned} \tag{1}
$$
The errors are uniform in both translations.

**Proof.** In the local scale variable $z=(u-u_b)/\epsilon$, periodize the test in its two phase coordinates. For large $R$ only the signed representatives can meet the support. After cancelling the Jacobians the contribution of $(p,h)$ is
$$
 e(h\xi-p\eta)\int e(hg(u)-pf(u))A_{p,h}(z)\,dz,\qquad
 A_{p,h}(z)=\omega(u)\int P(z,v,w)e((pv-hw)/R)\,dv\,dw.
$$
This expansion converges absolutely for each block, and the amplitude with any fixed number of $z$ derivatives is $O_{P,n}((1+(|p|+|h|)/R)^{-n})$ for every fixed $n$ by integration by parts. The zero mode gives the stated volume up to $O_P(1/R)$. Use conjugacy for $h<0$.

Outside the indicated slope band for $h\ge1$, $d=|p-\sigma h|>Ch/R$. The derivative in $z$ of $hg-pf$ has magnitude $\gg Md$ since $g'/f'=\sigma+O(1/R)$ on the chart. The next two derivatives are $O(Md)$ by $h/R<d/C$ and the lift estimates. Integrating twice by parts gives $O_P((Md)^{-2})$. The sum over $p$ of $d^{-2}$ outside the band is $O(1+(R/h)^2)$, and we retain an additional amplitude factor $(1+h/R)^{-2}$. Hence the full cost is $O_P(R^2/M^2)=o(1)$. For $h=0$, $p\ne0$ the same argument gives $O_P(M^{-2})$ in total.

Inside the band the second derivative in $z$ is comparable to $h\mu$ by the positive curvature. The integral second derivative bound gives $O_{P,n}((hR)^{-1/2}(1+h/R)^{-n})$ by splitting at first derivative of magnitude $\sqrt{hR}$ and integrating by parts outside. There are $O(1+h/R)$ terms per $h$. Thus the two tails cost $O_P(\sqrt\delta+T^{-2})$ using $n=4$.

On the remaining strip the stationary point in an extended chart lies at $z=D(p-\sigma h)/(h/R)+O_P(\epsilon\ln(2/\epsilon))$ with curvature after division by $h\mu$ equal to $K+O_P(\epsilon)$. Apply the stationary estimate (9) of *Translated variance* with parameter $h\mu\asymp_{\delta,T}R^2$. Inside the amplitude we can replace $p/R$ by $\sigma h/R$ with error $O_{P,T}(1/R)$. The resulting term is the one in (1) with additive error $o_{P,\delta,T}(1/R)$, including stationary points outside the support by smooth zero extension. Summing $O_{\delta,T,P}(R)$ terms proves the lemma. $\square$
