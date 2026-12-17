# Trace as an input and target label

Fix an ordinary binary curve over a finite field and use the summation polynomial
$$
 E:\quad Y^2+cY=c^3+A_2c^2+b_0,\qquad
 f_{b,c}(x,y)=x^2y^2+cxy+c^2(x+y)^2+b ,
$$
where $b_0,b,c\ne0$ and $c$ denotes the target coordinate. Write $F=\mathbb F_q$ for an extension containing the coefficients, $q=2^n=M^2$, $n=2m$, and $\operatorname{Tr}$ for absolute trace. At each step of the tower of *Masks* choose two lists before choosing the binary $m$-space $U$:
$$
 \begin{aligned}
 H(x)&=(\operatorname{Tr}x,\operatorname{Tr}(\lambda_1 x),\ldots,
 \operatorname{Tr}(\lambda_a x))\in K=\mathbb F_2^{a+1},\\
 T(c)&=(\operatorname{Tr}c,\operatorname{Tr}(\mu_1c),\ldots,
 \operatorname{Tr}(\mu_d c))\in B=\mathbb F_2^{d+1}.
 \end{aligned}
$$
Each coefficient list including 1 is binary independent. The two lists may overlap. Assume $0\le a,d\le\lfloor n^{0.03}\rfloor$. Put $s=|K|$, $t=|B|$ and denote first bits by subscripts zero.

For $z\in B$, let $\mathcal T_z$ be the set of nonzero rational coordinates on $E(F)$ with $T(c)=z$. Put
$$
 \tau_z=z_0+\operatorname{Tr}A_2,\qquad
 C_z=\{(u,v)\in K^2:u_0+v_0=\tau_z\}.
$$
For each $c\in\mathcal T_z$ count the unordered orbits of solutions of $f_{b_0,c}=0$ in $U^2$ with $x\ne y$, classified by their unordered pair of labels $[H(x),H(y)]$. Let $Z_c$ be this count vector. Equal labels are possible for distinct inputs.

**Theorem.** At each sufficiently large step there are at least $2^{n^2/4-O(n^{1.96})}$ choices of $U$ containing the preceding space, with $H|_U$ surjective, satisfying all the following conclusions.

1. For every target label $z$, $|\mathcal T_z|=q/(2t)+O(M)$. The empirical law of $Z_c$ over $\mathcal T_z$ differs in total variation by at most $\eta=2^{-n^{0.96}}$ from a product $\Pi_z$ of independent Poisson laws with means
$$
 \lambda_z([u,v])=
 \begin{cases}
 0 &(u,v)\notin C_z,\\
 2/s^2 &(u,v)\in C_z,\ u\ne v,\\
 1/s^2 &(u,v)\in C_z,\ u=v .
 \end{cases} \tag{1}
$$
Incompatible marks vanish identically. The total mean is $1/2$ in both trace classes.

2. The same conditional error bound holds jointly for the ordered counts, including diagonal inputs, under every Boolean rule on $(H(x),H(y),T(c))$. The reference distribution is obtained by weighting each orbit in the same vector from $\Pi_z$ by its number of allowed orders. Section 4 gives the uniform singleton formulas.

3. On $(\alpha+U)\times(\beta+U)$ take **any** $b,c\ne0$ and any Boolean equations on the three labels, with the target fixed. Let $S$ consist of input label pairs satisfying those rows at $T(c)$ and
$$
 u_0+v_0=\operatorname{Tr}(b/c^2). \tag{2}
$$
If $S$ is empty, a unit is derivable at degree at most $2(a+1)+1$. Otherwise the affine consequences through the cap $D$ of *Masks* are exactly the pullbacks of affine forms vanishing on $S$. Obtaining a reduced Boolean Gröbner basis requires iterative degree $\Omega((n/\log n)^{1/3})$ in every binary basis and monomial order. This includes refuting systems with compatible labels but no actual solutions.

A prescribed solution orbit unique on the previous unrestricted space at one fixed coefficient pair can be retained. The conditional histograms are for zero offsets on the fixed curve. The degree assertion allows arbitrary offsets and coefficients, so (2) uses the actual coefficients even when the target has no rational lift.

# The exceptional trace characters

Let $\chi(r)=(-1)^{\operatorname{Tr}r}$. The following observation will give exact sums for the unramified characters. On a smooth projective genus-one curve over $F$, suppose a rational function $g$ has just one pole of order two, and near that pole $g+h^2+h$ is regular for some local rational function $h$ over $F$. Then the smooth Artin–Schreier cover $w^2+w=g$ is unramified everywhere. It is geometrically connected, since splitting over the algebraic closure would give a function with a single simple pole, hence a degree-one map to the projective line. Riemann–Hurwitz gives genus one upstairs. Both curves have rational points by Hasse–Weil. Taking a rational point upstairs and its image as origins makes the map an isogeny. Isogenous elliptic curves over a finite field have equal point counts, by equality of Frobenius traces on rational Tate modules.

Thus the sum over the rational base points of the fiber sizes minus one per point is zero. At regular points the contribution is $\chi(g)$, and at the pole use $\chi$ of the regularized value. The same local change of variable can be used in ramified cases to detect simple reduced poles. A simple pole precludes geometric splitting and contributes different exponent two by the Artin–Schreier different formula.

## On the summation curve

By *Masks*, Section 4, the smooth $(2,2)$ completion of $f_{b,c}=0$ in $\mathbb P^1\times\mathbb P^1$ is geometrically integral of genus one. Its two infinities are $P=(\infty,c)$ and $Q=(c,\infty)$, where $x$ and $y$ respectively have their only poles, each double. Write $\delta=\sqrt b/c$. In its function field
$$
 h=xy/c+x+y+\delta,\qquad h^2=xy/c,\qquad h^2+h=x+y+\delta .
$$
In particular $h$ has simple poles at $P,Q$. At $P$ the regularization of $x$ is $y+\delta$, with value $c+\delta$. At $Q$ the function $x$ already has value $c$. The observation gives the exact affine sums
$$
 \sum_{\rm aff}\chi(x)=\sum_{\rm aff}\chi(y)
 =-\chi(c+\delta)-\chi(c). \tag{3}
$$
The character $\chi(x+y)$ instead equals $\chi(\delta)$ everywhere on the affine rational locus, giving (2) since $\operatorname{Tr}\delta=\operatorname{Tr}(b/c^2)$.

For the function $ux+vy$ with field coefficients $u,v$, add $(\sqrt u h)^2+\sqrt u h$ at $P$. The result is $(u+\sqrt u)h+(u+v)y+u\delta$. If $u\notin\{0,1\}$ it has a simple pole. At $Q$ use the symmetric reduction with $v$. Thus outside the four binary coefficient pairs there is at least one simple reduced pole and at most two. The connected cover has genus at most three, so comparing Hasse–Weil bounds and removing the two infinities bounds the absolute affine sum by $8M+2$.

For any ordered labels $(i,j)\in K^2$, expand their cell indicator by binary character orthogonality. Each of $s^2$ terms has coefficient of absolute value $1/s^2$. Independence makes the frequencies with field coefficients $(0,0)$ and $(1,1)$ unique. Their combined contribution is
$$
 \frac{\#\{f_{b,c}=0\text{ in }F^2\}}{s^2}
 (1+(-1)^{i_0+j_0+\operatorname{Tr}(b/c^2)}).
$$
All other terms together cost $O(M)$ by (3) and the ramified estimates. Thus a compatible cell contains $2q/s^2+O(M)$ points. An incompatible one is empty by (2).

## On the fixed elliptic curve

On $E$, $c$ has just a double pole at infinity, where $Y/c$ has a simple pole. The identity
$$
 (Y/c)^2+Y/c=c+A_2+b_0/c^2
$$
regularizes $c$ at infinity with value $A_2$. The point with $c=0$ is unique and contributes one to the character sum. Every nonzero rational coordinate has two points. Consequently for $\mathcal T=\bigcup_z\mathcal T_z$ the exact sum is
$$
 \sum_{c\in\mathcal T}\chi(c)=-\frac{1+\chi(A_2)}{2}. \tag{4}
$$
For a coefficient $u\notin\{0,1\}$ add $(\sqrt u Y/c)^2+\sqrt u Y/c$ near infinity to $uc$. The term $(u+\sqrt u)Y/c$ gives a simple reduced pole. There are no other poles of the original $uc$, so the connected cover has genus two. Hasse–Weil gives an $O(M)$ sum over $\mathcal T$ after removing the two omitted points and dividing by two. The orthogonality expansion with $t$ terms of magnitude $1/t$ now gives
$$
 |\mathcal T_z|=|\mathcal T|/t+O(M)=q/(2t)+O(M)
$$
uniformly, since $|\mathcal T|=q/2+O(M)$. All cells are nonempty for large $n$. Taking trace of the elliptic equation divided by $c^2$ shows that $\operatorname{Tr}(b_0/c^2)=\tau_z$ in each cell.

# Joint laws within all target cells

Use the construction of *Masks*, Section 2, with the $a$ additional input masks. Its trace-zero directions also preserve the first bit. Let $W$ be its seed, $r=\dim W=O(n^{24/25})$, $R=2^r$ and $\varepsilon=R/M$. Choose $U$ uniformly among the binary $m$-spaces containing $W$. There are $p=s(s+1)/2$ unordered marks.

For each $c\in\mathcal T_z$ select one deterministic order of every off-diagonal orbit in $F^2$. Partition the representatives by their unordered labels. For different labels the size of a class is the number in either one of the two ordered cells, because each orbit has exactly one order there. For equal labels remove the actual diagonal points (at most four by the quartic) and divide the remainder by two. By Section 2 the resulting sizes divided by $q$ differ from (1) by $O(1/M)$ each. There are $s^2/2$ compatible ordered cells, and summing over unordered marks gives total mean $1/2$.

The marked plane estimate of *Marked*, Section 2, applies to any partition fixed before the completion. For one or two distinct targets it compares the vectors counting orbits outside $W^2$ with independent Poisson variables of means given by the ambient representative sizes divided by $q$, with total variation error $O(\varepsilon)$. Its constant is independent of $p$ since the nonnegative direct-subset moment deficits sum to the coarse deficits. Changing the means by independent Poisson increments costs $O(p/M)$. For two distinct targets in $\mathcal T_z$ this gives the comparison with $\Pi_z\otimes\Pi_z$ for the additional counts. Incompatible coordinates are identically zero throughout.

At most $2R^2$ targets have a seed solution, since each input pair gives a nonzero polynomial of degree at most two in $c$ (if $xy=x+y=0$ the constant is $b_0$). Outside these targets the additional counts are the desired full counts. Let $P_{U,z}$ denote the empirical law of $Z_c$ over $\mathcal T_z$. For any event $J$ in the count space,
$$
 \mathbb E\big(P_{U,z}(J)-\Pi_z(J)\big)^2
 =O\left(\varepsilon+p/M+\frac{t(1+R^2)}q\right)
 \le 2^{-n/2+o(n)}. \tag{5}
$$
Indeed expand over ordered pairs in that cell. Repetitions and pairs touching an exceptional target have fraction $O((1+R^2)/|\mathcal T_z|)$. All other centered products have expectation $O(\varepsilon+p/M)$ by the joint estimate.

Put $h=\lceil n^{0.96}\rceil$. There are at most $(p+1)^h$ vectors of total at most $h$, by padding sorted lists with a dummy symbol. Its base-two logarithm is $O(n^{0.99})=o(n)$. Apply (5) and Cauchy–Schwarz to each such mass and once to the remaining tail event. Individual tail errors sum to at most the error on the tail event plus twice the reference tail, which is bounded using the $(h+1)$-st binomial moment of a Poisson variable of mean $1/2$. We get
$$
 \mathbb E\sum_{z\in B}d_{\rm TV}(P_{U,z},\Pi_z)
 \le t\left(((p+1)^h+1)2^{-n/4+o(n)}+
 \frac{2}{(h+1)!}\right)=o(\eta).
$$
Here $\log_2 t=O(n^{0.03})$ and $\log_2((h+1)!)\sim h\log_2 h$. By Markov's inequality, with probability $1-o(1)$ each conditional distance is at most $\eta/2$.

# Target-dependent rules and singletons

Let $A\subseteq K^2\times B$ be arbitrary. At label $z$ take the slice of $A$ and intersect it with $C_z$, giving $A_z$. Write $\sigma$ for exchange on $K^2$. Put
$$
 \alpha_z=\frac{2|A_z\setminus\sigma A_z|}{s^2},\qquad
 \beta_z=\frac{|A_z\cap\sigma A_z|}{s^2},\qquad
 \pi_z=\alpha_z\exp(-\alpha_z-\beta_z).
$$
The off-diagonal ordered count is the sum of the orbit counts multiplied by $1_{A_z}(u,v)+1_{A_z}(v,u)$. Under $\Pi_z$ the weight-one and weight-two groups are independent with Poisson means $\alpha_z$ and $\beta_z$ respectively. Indeed an asymmetric allowed pair gives one unequal mark of mean $2/s^2$. In the symmetric part a mark with unequal labels uses two ordered cells and a repeated label uses one. Thus the reference ordered count is $P_1+2P_2$ for these independent variables, and the probability of one is $\pi_z$.

Apply the weighting for **every** choice of $A$ in one joint map of the same vector. The total variation error cannot increase. A diagonal solution satisfies $x=y\ne0$ and determines $c=x^2+b_0/x^2$, so adding the diagonal counts changes the whole array at no more than $M$ targets. This costs at most $O(t/M)<\eta/2$ in any one cell. No union bound over rules is needed.

Let $N_z(A)$ be the number of coordinates in $\mathcal T_z$ giving exactly one ordered solution. Uniformly,
$$
 \left|N_z(A)/|\mathcal T_z|-\pi_z\right|\le\eta .
$$
For $\alpha_z>0$, $\pi_z\ge 2e^{-1/2}/s^2$ since $\alpha_z+\beta_z\le1/2$. Therefore $N_z(A)=(1+o(1))q\pi_z/(2t)$ with uniform relative error. This also holds if only off-diagonal singletons are counted, by the same diagonal bound. They have compatible rational lifts by the trace and chord identities in *Masks*, Section 6. If $\alpha_z=0$, all distinct-input orders are paired. Every singleton is diagonal and $N_z(A)\le M$. It is zero if $A_z$ has no equal-label pair, in particular if $\tau_z=1$ and $\alpha_z=0$.

Across all cells, if any $\alpha_z>0$ the number of singleton targets is uniformly
$$
 (1+o(1))\frac q{2t}\sum_{z\in B}\pi_z .
$$
Indeed the main term is at least $qe^{-1/2}/(ts^2)$, and the combined additive distribution error $O(q\eta)$ is relatively negligible. The relative error of each target cell size is $O(t/M)$. When every $\alpha_z=0$ there are at most $M$ singleton targets in total, all diagonal. This last bound counts the union of the exceptional targets only once.

# The degree dichotomy

We use the iterative Boolean model of *Marked*. Start with the binary coordinates of $f_{b,c}$ and the Boolean restriction equations evaluated on the label bits for fixed $c$, without auxiliary gate variables. Take binary linear combinations and repeatedly multiply consequences of degree below the cap by bits with Boolean reduction. The reduced basis is for the ideal including the Boolean field equations, with rows then read after Boolean reduction.

## Extracting the compatible assignments

The row
$$
 L=\operatorname{Tr}(f_{b,c}/c^2)=
 \operatorname{Tr}(x+y)+\operatorname{Tr}(b/c^2)
$$
is a binary combination of the coordinate rows. Append it to the given restrictions as an equation on the $k=2(a+1)$ input label bits. Their common zero set is exactly $S$ of (2). The map from the two translated factors to the label pairs is surjective when $H|_U$ has full rank.

For each assignment $w\notin S$ choose a label row evaluating to one there, including $L$ among the choices. With label variables $v_i$, multiply that row successively by $1+v_i+w_i$ for $1\le i\le k$. The product is the point indicator of $w$. After pullback each factor is affine in input bits and each completed partial product is a Boolean function of $k$ affine forms, of reduced degree at most $k$ by its multilinear representation. Thus individual bit multiples and addition simulate each step through cap $k+1$. Sums of indicators derive every pullback of a Boolean function vanishing on $S$. If $S$ is empty this includes the unit. Otherwise this gives all asserted affine forms.

## The obstruction for a nonempty compatible set

We give the details needed to apply *Masks*, Sections 2 and 3. For preceding field degree $t_0$ the construction takes $D=2^{t_0}$ with $n=O(D^3\log D)$, so $k+1\le D$ eventually. The seed $W$ contains $\kappa J+(\kappa J)^2$ for a nonzero scalar $\kappa$ and the incidence space $J$. These directions are annihilated by every additional mask and by trace. No requirement on the target masks is needed for this construction because the target is fixed during derivation.

Take any center $(x_0,y_0)$ in the translates mapping to $S$. For $\delta=\sqrt b/c$ choose $h_*$ with $h_*^2+h_*=x_0+y_0+\delta$, possible by (2). Make the binary affine substitution
$$
 x=x_0+\kappa u,\qquad h=h_*+\kappa v,\qquad
 y=y_0+\kappa u+\kappa v+\kappa^2v^2,\qquad u,v\in J .
$$
All labels remain constant and every restriction row becomes zero. The auxiliary cubic $G=xy+ch^2$ gives $f_{b,c}=G^2+cG$ since $y=x+h^2+h+\delta$. These are precisely the local cuts and cubic of *Translates*, Section 3. Its filtered intersection theorem rules out any nonzero affine parameter consequence through cap $D$. The substitution preserves this cap since a substituted bit is affine. A derivable affine form nonzero at the center would restrict to one with nonzero constant, a contradiction.

Hence every derived affine form vanishes on the full preimage of $S$. Because $S$ is nonempty and the label map is surjective, vanishing on even one fiber annihilates the kernel of its linear part. The form factors through the label map and its factor vanishes on $S$. This proves the exact characterization.

With probability $1-o(1)$ the completion has full rank and the span in $U$ of the translated-back coordinates of unrestricted solutions has dimension at most $(8+o(1))n/\log_2 n$ simultaneously for every coefficient pair and translate, by *Masks*, Section 3. The functionals on $x+\alpha$ annihilating this span give at least $m-(8+o(1))n/\log_2 n$ independent affine elements of the restricted Boolean ideal by evaluation on the binary cube. This exceeds $k$, the maximum dimension of the derived affine space for $S\ne\varnothing$.

For a nonempty solution set, every affine ideal element is a linear combination of reduced basis rows in any order. Each nonstandard variable leads a row since its only proper divisor is the standard monomial one. Subtract the rows leading at those variables to leave an ideal element supported only on standard monomials, necessarily zero. This equality persists under Boolean reduction. For an empty solution set the basis contains the unit, which cannot vanish on the nonempty preimage of $S$. Either case contradicts deriving the basis at cap $D$. Invertible binary basis changes preserve the argument, and $n=O(D^3\log D)$ gives the rate.

## Simultaneous selection

The conditional histogram estimates and the preceding degree conditions hold with probability $1-o(1)$ over completions of $W$. We may also keep the high-probability conditions of *Marked*. By *Masks*, Section 6, the prescribed orbit survives with probability $e^{-1/2}+o(1)$. Intersecting leaves that same asymptotic fraction. Counting graphs from an $(m-r)$-space to a complementary $m$-space in $F/W$ gives at least $2^{(m-r)m}$ possible completions before selection. Since $r=O(n^{24/25})$ this gives the stated abundance, and each selection can start the next step. $\square$

# Scope

The two lists are fixed before choosing the space. The subsequent rules may depend on the selected space and on the target through its prescribed label. The distribution statements concern rational target coordinates on the fixed curve only. Compatibility is a test on label pairs, weaker than actual solvability. The lower bound uses the previous filtered-algebra arguments, which await independent review, and concerns iterative degree on a sparse tower. It implies no general running-time lower bound.

# Reproducible checks

Run `python3 verify_conditioned.py | diff - conditioned-checks.txt` with Python 3.10 or newer and assertions enabled in the directory containing the preceding checkers. The field has order 64 with polynomial basis modulus 0x43. Input and target labels use coefficient lists $(1,16)$ and $(1,2)$.

- For every one of the 3,969 nonzero pairs $(b,c)$ the script checks the forced trace on every affine solution and both identities in (3). The sums are $-2,0,2$ on 961, 2,016 and 992 pairs respectively.
- For both trace constants it tests all 65,536 Boolean input rules by their truth tables. At each constant 256 rules are incompatible. Products of the trace or rule row with indicator factors recover the excluded assignments, including a unit by addition for the incompatible rules. For the other rules the checker compares the number of vanishing affine forms with the dimension of the compatible affine hull.
- For $b_0=20$ and $A_2=0,32$, the two rational target sets partition the 63 nonzero coordinates. The character sums in (4) are $-1$ and zero respectively. Over 155 balanced completions of the span of 2 the checker reconstructs 9,765 ordered cell vectors from marks and diagonals. On one full-rank space it checks the 256 possible compatible slices at each target. Of the 2,800 singletons among these 16,128 entries, 136 have $\alpha_z=0$ and are all diagonal.

The slice tests enumerate the possible effective rules at one target at a time. These finite checks verify algebraic and counting identities. They do not establish the asymptotic estimates or certify the filtered intersection argument.
