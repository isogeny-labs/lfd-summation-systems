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
