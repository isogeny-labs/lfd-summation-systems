# A power lower bound

**Theorem.** For any nonzero $b,c$ in a finite binary field there are nested extensions $\mathbb F_{2^{n_i}}$ and nested binary subspaces $U_i$ of dimension $n_i/2$ for which the coordinate system
$$
 (xy)^2+cxy+c^2(x+y)^2+b=0,\qquad x,y\in U_i
$$
has the same unique ordered zero and iterative Boolean solving degree
$$
 \Omega\!\left(n_i^{1/24675}\right).
$$
The spaces may have full product span and maximal free sum dimension. The root conditions and fixed point target of the fixed-coefficient note still apply. This is a worst-case subsequence statement. We count arbitrary binary row combinations and repeated multiplication of equations below the cap by bits, with square-free reduction. Recovery requires deriving all bit equations of the point. A change of binary basis preserves the degree spaces, and the reduced basis of a singleton is the same for every monomial order. The uniqueness promise is not an extra inference rule.

The new step is a table of radius $O(D\log D)$ through cost $D$. This replaces the local basis proof in the logarithmic result. We use its incidence lemma, simultaneous choice of trace weights and balancing argument. We first prove the table entirely on the half-line, following the notation of the base manuscript and the quantitative supplement.

# A linear height budget for Cartier separation

Use a perfect finite coefficient field $\kappa$ containing $a,c$ with $a^4+ca^2=b$. In the function field $K$ of the ordinary cubic
$$
 x^2+x(h^2+h)+a^2+ch^2=0
$$
write $P,Q$ for the rational points at infinity, $A$ for the ring regular off those points, $H(f)$ for the maximum of their pole orders and zero, and $L(B)$ for the functions in $A$ of height at most $B$. Put $H(0)=0$. We use the facts of Base, Section 3,
$$
 \omega=dx/x,\quad \partial f=df/\omega,\quad
 \ker\partial=K^2,\quad H(\partial f)\le H(f)+1 .
$$
Here $\omega$ is regular and nowhere zero, Cartier $\mathcal C$ fixes it, $x$ has a double pole only at $P$ and $h$ has a simple pole at each point. We have $a\ne0$ and $a^2\ne c$ by $b\ne0$.

**Lemma 1.** Let $\Gamma\ge1$ be integral and $N=2^r\ge 32\Gamma$. For every nonzero $g\in L(\Gamma)$ there is an additive map $M:A\to A$ satisfying
$$
 M(u^N f)=uM(f),\qquad M(g)=1,\qquad
 M(L(\Gamma))\subset\kappa,\qquad
 H(M(f))\le 2+H(f)/N .
$$
Consequently on any independent list in $L(\Gamma)$ there are such coefficient maps with prescribed Kronecker delta values.

**Proof.** Seek a differential $\eta_0$ with poles only at $P$ and $\mathcal C^r\eta_0=\omega$. Away from $P$ prescribe the effective zero divisor $Z$ made of the zeros of $g$ there plus $\Gamma Q$. Its degree is at most $3\Gamma$. At step $i=0,\ldots,r$ require zeros at least
$$
 Z_i=\lfloor Z/2^{r-i}\rfloor
$$
with rounding coefficient by coefficient. The initial requirement is empty. Start with $\omega$. Lift the previous $u\omega$ to $u^2\omega+dv$. For a required multiplicity $m$ at this step, the square already vanishes to order $2\lfloor m/2\rfloor$. If $m$ is odd, prescribe the jet of $v$ through order $m$, all lower terms zero, to cancel the coefficient at $m-1$. For positive even $m$ prescribe the zero jet through $m$. These prescriptions use the local parameter at each closed point, with separable residue field. Their total length in degrees is at most $2\deg Z_i$. Riemann–Roch on the genus-one curve permits interpolation with pole at $P$ of order at most $2\deg Z_i+1$, since subtracting the jet divisor leaves positive degree. When $Z_i=0$ use $v=0$.

Cartier kills $dv$ and recovers the previous differential. The pole bound at each lift is the maximum of twice the old bound and, when $Z_i\ne0$, $2\deg Z_i+2\le4\deg Z_i$. Hence the final pole order is at most $4\deg Z\le12\Gamma$. This estimate uses the actual required multiplicity at each point.

Set $\eta=\eta_0/g$ and $M(f)=\mathcal C^r(f\eta)/\omega$. The pole of $\eta$ at $P$ is bounded by $14\Gamma$ since the zero divisor of $g$ has degree at most $2\Gamma$. Elsewhere it is regular and it vanishes at $Q$ to order at least $\Gamma$. On $L(\Gamma)$ the product $f\eta$ can have only a pole at $P$ of order at most $15\Gamma<N$. Cartier leaves at most a simple pole there, so the output is constant by genus one. The local rule for Cartier bounds the general output by $1+(H(f)+14\Gamma)/N$. The other identities are immediate. The maps restricted to the bounded space are inverse-Frobenius linear and jointly separate points. Their scalar combinations give all such functionals on that finite space, preserving the height bound by the maximum inequality. $\square$


# The alphabet and its projections

Fix $D\ge2$ and set
$$
 m=20+\lceil\log_2(D+1)\rceil,\qquad q=2^m,\qquad
 B_i=(q/1024-64 i)q^{i-1}\quad(1\le i\le D).
$$
In particular $q^i/2048\le B_i\le q^i/1024$. We will use letters $g\in L(B_i)$ of cost $i$. At position $z$ the letter denotes $g^{2^z}$. A word is normal when after each cost-$i$ letter the next letter is at least $mi$ sites to its right. The rule is hereditary and is described by forbidden pairs, including pairs at the same site.

For each cost $i$ let $G_i$ denote the finite set of letters we select, $d_g=\partial g$, and write
$$
 S_i=\sum_{1\le j\le i}\sum_{g\in G_j} d_g A^{q^j},\qquad S_0=0 .
$$
These are $\kappa$-spaces. We construct additive $\kappa$-linear projections $U_i:A\to A$ with
$$
 \ker U_i=S_i,\qquad U_i(f)-f\in S_i,\qquad
 H(U_i(f))\le H(f)+3\sum_{j=1}^i q^j .
 \tag{1}
$$
They commute with multiplication by $q^i$-th powers. We will have directness of the displayed sums, including uniqueness of every coefficient in $A$.

Start with $U_0$ the identity. At cost $i$ choose letters so the images $d_g$ give a basis of
$$
 (\partial L(B_i)+S_{i-1})/S_{i-1}
$$
adapted to height. More precisely, build the basis in increasing order of the height bound on the source, taking representatives there. For $i=1$ include $h$ and $x$. Indeed $L(1)$ is spanned by $1,h$ and their derivatives give just the span of $\partial h$. The derivative of $x$ is independent of it by the pole at $Q$ of $\partial h$.

Put $b_g=U_{i-1}(d_g)$ for $g\in G_i$. These are independent over $\kappa$, and lie in $L(C_i)$ for
$$
 C_i=B_i+1+3\sum_{j<i}q^j\le 2B_i .
$$
Apply Lemma 1 with $N=q^i$ and $\Gamma=C_i$ to choose maps $M_g$ dual on this list. For $f\in A$ set
$$
 T_g(f)=M_g(U_{i-1}(f)),\qquad
 U_i(f)=U_{i-1}(f)-\sum_{g\in G_i} b_g\,T_g(f)^{q^i}.
$$
The maps $T_g$ annihilate $S_{i-1}$ and recover the respective coefficients in a sum of $d_g u_g^{q^i}$ modulo $S_{i-1}$. Hence directness and the kernel statement follow. The correction lies in $S_i$ since $b_g-d_g\in S_{i-1}$ and this earlier space is stable under multiplication by $q^i$-th powers. The formula gives the claimed linearity and commutation. The added height in (1) is at most $C_i+2q^i\le3q^i$. This completes the construction.

Normal words including the unit are independent. In a relation differentiate to keep just words anchored at position zero. The first letters give the direct sums above since a tail after a cost-$i$ letter is a $q^i$-th power. Their coefficients therefore vanish as functions. The tails have smaller weight, so induction on the maximum weight gives vanishing of their scalar coefficients, taking roots of the scalars as well. After removing these anchored terms one can take square roots up to the next occupied site and repeat. The remaining constant must vanish too.

## A sharp estimate on the actual span

The global maps ensure a bounded-height list $b_g$. For a member of the span there is a sharper coefficient estimate than the height bound for the maps themselves. Take
$$
 v=v_{<i}+\sum_{g\in G_i}d_g t_g^{q^i},\qquad
 v_{<i}\in S_{i-1},\quad t_g\in A .
$$
Then
$$
 q^i H(t_g)\le H(v)+5 B_i . \tag{2}
$$
Indeed apply $U_{i-1}$ to obtain $\sum b_g t_g^{q^i}$. At $P$ choose a new $\kappa$-basis of the span of the $b_g$ with distinct Laurent orders by elimination. The orders are in $[-C_i,2C_i]$, using the degree of the pole divisor. They are distinct modulo $q^i$ since $3C_i<q^i$. Thus the orders of the nonzero summands are distinct and their minimum cannot cancel. Every transformed coefficient has pole order at most $(H(U_{i-1}v)+2C_i)/q^i$. Inverting the basis change preserves the bound, since the field is perfect. Repeat with a possibly different basis at $Q$. Now (1) gives (2), since $3\sum_{j<i}q^j+2C_i\le5B_i$.


# Reducing a bounded function

For $f\in L(B_p)$, $1\le p\le D$, drop the budget to $p-1$ if $p>1$ and $H(f)\le B_{p-1}$. Ignore constants. Otherwise there is a decomposition
$$
 f=g_*+\sum_{i<p}\sum_{g\in G_i} g\,t_g^{q^i}+u^2,\qquad
 t_g\in L(B_{p-i}),\quad u\in L(B_p), \tag{3}
$$
where $g_*$ is a scalar combination of letters of cost $p$. When $H=H(f)\ge2$ we have
$$
 H(u)\le 3H/4,\qquad
 H(t_g)\le 2H/q^i \quad\text{for nonconstant }t_g. \tag{4}
$$
For $H=1$ only $p=1$ needs consideration and $f$ is a combination of $1,h$.

To prove this take $g_*$ of height at most $H$ by the adapted basis, with $v=\partial(f-g_*)\in S_{p-1}$. Starting with $H(v)\le H+1$, read the coefficients of $v$ in order of decreasing $i$ using (2), removing the whole group at that $i$. If the current residual has height at most $V$, then
$$
 q^i H(t_g)\le V+5B_i,\qquad
 H(d_g t_g^{q^i})\le V+7B_i .
$$
The same latter bound holds for the undifferentiated terms. Consequently
$$
 q^i H(t_g)\le B_p+1+7\sum_{j<p}B_j
 \le B_p+64i q^{p-1}=q^i B_{p-i}.
$$
Here $i<p$ and the geometric sum is at most $2q^{p-1}/1024$. The derivative of the difference in (3) is zero, so the square root exists in $K$ and is regular outside $P,Q$.

For the sharper estimate, at all indices with $q^i>2(H+1)$ only constants can occur in the tails. Indeed (2) gives $q^i H(t_g)<q^i$ while the residual height is at most $H+1$. Removing each such group leaves that bound unchanged since $B_i<H$ in the case being processed. The same constant-tail terms have undifferentiated height below $H$. For all smaller indices together the extra height is bounded by
$$
 7\sum_{q^i\le2(H+1)} B_i\le 28(H+1)/1024 .
$$
For $p>1$ we have $H>B_{p-1}\ge 2$, and in fact $H>100$. Thus all coefficient heights after multiplying by $q^i$, and all undifferentiated heights, are at most $3H/2$. Taking a square root proves (4). For $p=1$ there are no earlier groups and $H(u)\le H/2$. This proves (3)–(4).

# Product closure and the radius

An expansion step will have a current function $f\in L(B_p)$ at position $z$ followed by a list of original letters at positions at least $z$, in nondecreasing order. The remaining budget is $p$ plus the costs of that list. Start with the first input letter as $f$. Scalar coefficients are taken with the relevant Frobenius shifts throughout.

If another letter $g$ of cost $j$ occurs at position $z+b$ with $0\le b<mp$ and is next on the list, absorb it into $f$ at position $z$, increasing the current budget to $p+j$. This is legal since
$$
 H(fg^{2^b})\le B_p+(q^p/2)B_j\le B_{p+j}.
$$
For the last inequality divide by $q^{p+j}$ and use
$1/(1024q)+1/2048<1/1024-64D/q$.

Otherwise the list is empty or its next site is at least $z+mp$. Use the reduction in Section 4. A constant leaves just the list. A budget drop can be processed with the same list. For a first letter of cost $p$ from $g_*$, output that letter and process the remaining list. For a cost-$i$ term in (3), output $g$ at $z$ and process $t_g$ as the new function of budget $p-i$ at $z+mi$ with the same remaining list. For the square term process $u$ at $z+1$ with budget $p$. All positions in the list still lie at or after the new start. For height one at cost one simply use $1,h$. Every issued letter is separated from every later output by the required distance. No branch increases the total cost.

The procedure terminates. Absorption shortens the list, output consumes cost, and with unchanged budget and list length a square-root step strictly decreases the positive height. A constant with an empty list gives no further letters. Thus the normal words span all products through the cap. Independence already proved makes these expansions unique.

For a nonempty input ending at $Z$, while the unprocessed list is nonempty each advance of the current start stays at or before $Z$. Once the list is empty no more absorption is possible. At that moment the current function has height at most $B_D$. For any subsequent branch with nonconstant current function use the nonnegative potential $4\log_2 H(f)$. A square-root step to a nonconstant result decreases it by at least $4\log_2(4/3)>1$. An advance of $mi$ to a nonconstant tail decreases it by at least $4(mi-1)\ge mi$. A constant tail creates no later site. Budget drops cost no displacement. Hence all outputs lie between the first position and $Z+R$ where
$$
 R=4mD .
$$
This also covers all forbidden diameters.

For precision, partition at gaps greater than $4R+1$ as in Effective. Separate expansions on the parts cannot create forbidden pairs between them, so their product is already normal and equals the full expansion. All subword identities follow by equality in the function field and independence within the cost cap. The original $x,h$ are single letters, so the square carries and the auxiliary equation hold as well. This gives precisely the finite table needed on the half-line. Over a coefficient field of degree $t$, cyclic transfer uses an extension degree divisible by $t$, ensuring periodicity of all shifted coefficients.


# Application to singleton systems

Use the logarithmic paper, Sections 2–5, with the sole change of radius to the $R$ just proved. For clarity on parameters, set
$$
 K_0=10(D+1)^3,\quad P_0=10^9 K_0^8,\quad P_*=P_0^2,
 \quad w=t(1+R)P_*^2 .
$$
Here $t$ denotes the seed field degree and $K_0$ denotes an edge size. Take 512 distinct primes from $(P_0,P_*]$. The intermediate field degree is $n=w\prod p$.

The incidence lemma is independent of the radius. It uses at least $10^6 K_0^8$ isolated cells for the binary specialization. With $h_p=\lfloor p/10\rfloor$ cells the required number of trace weights $r_p=\lfloor p/64\rfloor$ satisfies $2r_p\le h_p$. For simultaneous descent the only width inequality beyond integrality is
$$
 p+2D\log_2(2w)+D\log_2(2Dp)<w/D.
$$
It holds already for $w\ge P_*^2$ by $\log_2(2w)\le\sqrt w$, $2Dp\le w$ and $\sqrt w>8D^2$. The use of two copies of the same binary columns on a separated set and its translate handles the shifted cells when rotating active Frobenius offsets. No width condition here uses the old exponential bound.

With $G=4R+1$ and $S=(D-1)G+R$, both the required separation $1+S(1+4\binom D2)$ and $4D(G+2R+2)$ are smaller than $w$. Thus cyclic expansion and the strict increase of the pair penalty on a nonnormal insertion hold with the new parameters. The earlier proof needs only that remote isolated weight-one $x,h$ letters may be inserted freely and that all forbidden patterns have diameter at most $R$. Any additional letters are frozen in the penalty pieces. The previous direction-by-direction exactness and the lifting of first cycles therefore apply.

To specify the tower, start with the binary span of a root $a$ satisfying $a^4+ca^2=b$ and $c^2a^2\ne b$. Such a choice exists after a finite extension since $z^2+cz+b$ has two distinct nonzero roots and at most one gives the exceptional equality. For each seed the weighted trace kernel $V$ has dimension $k<n/16$. As in the logarithmic paper, adjoin $sV+s^2\phi(V)$ to the old space with a scalar preserving its singleton and $1\notin sV$. The affine restriction $x=a+su,\ h=sv,\ y=x+h^2+h$ for $u,v\in V$ transfers the obstruction. Indeed the original polynomial becomes $G_0^2+cG_0$ for the auxiliary cubic $G_0$. The balancing lemma preserves the obstruction by restriction. Its new degree $n'$ satisfies
$$
 n'\le258n\le258t(1+R)P_*^{514}.
$$
All these steps involve positive homology through the cap and the resulting filtered intersection identity. Thus they control iterative degree falls.

At every step take $D=\max(2,t)$ where $t$ is the last field degree. Since $P_*=10^{34}(D+1)^{48}$ and $R=4mD=O((D+1)^2)$ we obtain
$$
 n'=O\!\left((D+1)^{1+2+48\cdot514}\right)
    =O\!\left((D+1)^{24675}\right).
$$
The field degree increases strictly and the cap required for recovery exceeds $D$. This proves the theorem along the nested tower. $\square$

# Limitations

The constants are large and the trace weights are chosen by existence. No efficient instance generator or estimate of typical behavior follows. The exponent is a convenient explicit choice, with slack in both the grid and the local estimate. The argument relies on the incidence theorem and balancing estimates of the preceding papers. It is a written research proof pending independent review.


# Finite checks

Run **verify_polynomial.py** beside the original **check.py** and compare with **polynomial-checks.txt**. This uses only the Python standard library. The script checks 107,344 merge budgets across a range of caps through 256, including the projection inequalities and the new width and exponent calculations. At caps 2, 16 and 256 the radii are 176, 1600 and 29696.

For a separate check use $a=1$ and either primitive element of the field of four elements for $c$. At $(x,h)=(1,0)$ the local parameter is $z=x+1$ since the partial derivative of the cubic in $h$ is one there. The coordinate $h$ has order two and cannot serve as this parameter. The script solves the cubic in jets of length 4096. For height $B$ it uses the basis $1,h,ldots,h^B$ together with $xh^i$ for $0le ile B-2$. The pole bounds, the quadratic extension over the rational field in $h$, and dimension $2B$ give this basis.

For small model cutoffs it chooses a first derivative list, then a second list by elimination against the products of the first with bounded $q$-th powers. It tests the second list together with each first derivative times $z^{qj}$ for $0le j<q$. Full rank modulo $z^{q^2}$ implies independence over $K^{q^2}$, since coefficients in a putative relation can be normalized to have minimum order zero and reduce to constants at that precision. The powers $z^{qj}$ form a basis of $K^q$ over $K^{q^2}$. Both curves gave the following results.

| Radix | Heights | Letters at the two levels | Jet rank | Column count |
|---:|---:|---:|---:|---:|
| 16 | 2, 20 | 2, 16 | 48 | 48 |
| 32 | 4, 96 | 4, 76 | 204 | 204 |
| 64 | 6, 192 | 6, 162 | 546 | 546 |

These jet examples use much smaller parameters than the sufficient bounds. They check the coefficient mechanism separately from the analytic estimates and do not verify the theorem for arbitrary caps.
