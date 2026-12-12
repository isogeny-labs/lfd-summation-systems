# Affine restrictions on both summands

Let $F=\mathbb F_q$ with $q=2^n=M^2$, $n=2m$, and write $\operatorname{Tr}$ for absolute trace. For $b,c\ne0$ write
$$
 f_{b,c}=x^2y^2+cxy+c^2(x+y)^2+b.
$$
A list of $a$ binary masks defines the map
$$
 H(x)=(\operatorname{Tr}(\lambda_1x),\ldots,\operatorname{Tr}(\lambda_ax))
 \in K=\mathbb F_2^a .
$$
Assume $1,\lambda_1,\ldots,\lambda_a$ are binary independent. Let $A$ be any nonempty affine subspace of $K^2$, specified by binary affine equations. Write $\sigma(u,v)=(v,u)$. Call $A$ oriented if $A\cap\sigma A=\varnothing$. For example, requiring the first mask to be zero on $x$ and one on $y$ gives an oriented set of density $1/4$.

**Theorem.** Fix an ordinary binary curve
$$
 E:\quad Y^2+xY=x^3+A_2x^2+b_0,\qquad b_0\ne0 .
$$
Along a tower containing its coefficient field, at each sufficiently late step first prescribe any list as above of length $0\le a\le\lfloor n^{0.03}\rfloor$. There are at least $2^{n^2/4-O(n^{1.96})}$ binary $m$-spaces $U$ containing the previous chosen space, on which $(H,\operatorname{Tr})$ has rank $a+1$, with both properties below.

1. Simultaneously for every $A$, every $b,c\ne0$ and every $\alpha,\beta\in F$, consider the equations
$$
 f_{b,c}=0,\quad (H(x),H(y))\in A,\qquad
 x\in\alpha+U,\quad y\in\beta+U .
$$
Through the degree cap $D$ below the derivable affine forms are precisely the span of the given affine equations and
$$
 L=\operatorname{Tr}(x+y)+\operatorname{Tr}(b/c^2).
$$
Obtaining a reduced Boolean Gröbner basis, including the unit in the empty case, requires iterative degree $\Omega((n/\log n)^{1/3})$ in every binary basis and monomial order.

2. On $U^2$ with **zero offsets**, fix $b=b_0$. Write $\mathcal T$ for the nonzero rational target coordinates of $E(F)$. Let $X_{A,c}$ count the ordered solutions satisfying the restrictions. Simultaneously for all oriented $A$, their empirical law over $c\in\mathcal T$ is within $2^{-n/8}$ in total variation of $\operatorname{Pois}(\theta_A)$, where
$$
 \theta_A=|A|/4^a .
$$
In particular the number of coordinates giving exactly one ordered solution is
$$
 (1+o(1))\frac q2\,\theta_A e^{-\theta_A}
$$
with uniform relative error, even as the codimension grows. The inputs are distinct and have compatible rational lifts.

One prescribed solution unique up to exchange on the previous **unrestricted** space can be retained for its fixed nonzero coefficients throughout the tower. Its two orders can be distinguished by the given masks at any step where its mask values differ. The masks may vary at each step and may be nonzero on the previous space. The choices of $U$ depend on the prescribed list.

We use the iterative model of *Translates*. Start with the coordinate equations and the affine restriction rows. Take binary linear combinations and repeatedly multiply consequences of degree below the cap by bits, reducing by the Boolean equations. The reduced basis is for the ideal including those Boolean equations, with rows then read after Boolean reduction. The argument also works if the affine restrictions are eliminated by parametrization before starting.

# The common directions

Let $t$ be the previous field degree. Use the parameters of *Translates*, Section 3,
$$
 \begin{aligned}
 D&=2^t,\quad h_0=40+7(t+1),\quad
 w=2t\lceil8h_0/(2t)\rceil,\\
 Q&=2^{128}D,\qquad n=w(Q^3+Q^2+Q+1).
 \end{aligned}
$$
Thus $n/t$ is even and $n=O(D^3\log D)$. Denote by $J$ the binary incidence space there, of dimension $k=O(n^{24/25})$. Let $U_0$ be the previous space. Choose a scalar $s$ by imposing, on each basis element $v$ of $J$,
$$
 \operatorname{Tr}(sv)=0,\qquad H(sv)=H(s^2v^2)=0 .
$$
These are binary linear equations in $s$, including those with a square by additivity of Frobenius. There are at least
$$
 2^{n-(2a+1)k}=2^{n-O(n^{0.99})}
$$
candidates. Trace on the square already equals trace on $sv$.

We can ensure $s\ne0$, $1\notin sJ$ and directness of
$$
 W=U_0\oplus sJ\oplus(sJ)^2 .
$$
Indeed put $T=2^{\dim U_0+2k}$. Each nontrivial triple gives a nonzero polynomial $d+Su+S^2v^2$ for $d\in U_0$, $u,v\in J$, excluding at most two scalars. The condition $1\in sJ$ costs at most $2^k$.

Suppose the only solutions on $U_0^2$ for fixed $b_*,c_*$ are one pair and its swap, possibly equal. Substitute any two such polynomials in $f_{b_*,c_*}$. For two varying entries the squared product dominates. With a constant entry $y$, the other entry has coefficients $y^2+c_*^2$ and $c_*y$ in degrees two and one, which cannot both vanish. The only identically zero cases are the prescribed constant orders. Thus at most $8T^2$ more scalars are excluded. Since $t+k=o(n)$ these exclusions leave a choice. We may enlarge the initial field before constructing the tower.

Write $r=\dim W=O(n^{24/25})$, $R=2^r$ and $\varepsilon=R/M$. Choose $U$ uniformly among the binary $m$-spaces containing $W$. The seed has trace zero by even relative degree and the scalar constraints. It need not have zero mask values. Each nonzero combination of the masks and trace is a nonzero functional on $F$ by nondegeneracy of the trace pairing. If it already takes value one on $W$, it remains nonzero on $U$. Otherwise each successive basis extension has probability at most $1/2$ to stay in its kernel while all previous vectors are there. A union bound gives probability at most $2^{a+1}\varepsilon=o(1)$ of any rank loss.

# Degree under arbitrary affine restrictions

Assume full rank. The map from the two affine input factors to $(H(x),H(y),L)$ is surjective. The simultaneous zero set of the given restriction rows and $L$ is therefore a nonempty affine space, say $B$. All its defining rows are derivable, since $L=\operatorname{Tr}(f_{b,c}/c^2)$.

At any center $(x_0,y_0)\in B$ write $\delta=\sqrt b/c$ and solve
$h_*^2+h_*=x_0+y_0+\delta$ in $F$, possible by trace. Make the binary affine substitution
$$
 x=x_0+su,\quad h=h_*+sv,\quad
 y=y_0+su+sv+s^2v^2,\qquad u,v\in J.
$$
Both inputs stay in their translates. Their mask values are fixed at the center values by the choice of $s$. In particular **all** added equations restrict to zero. We have $y=x+h^2+h+\delta$ and
$$
 f_{b,c}=G^2+cG,\qquad G=xy+ch^2 .
$$

We invoke the local obstruction of *Translates*, Sections 2 and 3, at exactly these parameters. That result uses the cuts $(x-x_0)/s,(h-h_*)/s\in J$, with $1\notin sJ$, on the auxiliary cubic over $F$. Its filtered intersection argument keeps the unit and all independent affine parameter bits independent through cap $D$, annihilating the rows of $G$ and hence those of $f_{b,c}$. The new scalar constraints only choose among admissible scalars. Neither the cuts nor the auxiliary table change. Consequently no nonzero affine parameter form is derivable through $D$. Substitution preserves the cap, since multiplication by an affine form is simulated by bit multiples and linear combinations. A derived affine form nonzero at the center would restrict to one with nonzero constant. As the center was arbitrary, each such form vanishes on $B$. By affine linear algebra it is in the span of the restriction rows and $L$.

For random $U$ as above, *Translates*, Section 4, gives with probability $1-o(1)$, simultaneously for all $b,c,\alpha,\beta$, a span of dimension at most $(8+o(1))n/\log_2 n$ in $U$ for the translated-back coordinates of **all** unrestricted solutions. Its proof uses the full-field completion and $r=o(n/\log n)$, with at most $2q$ points per curve and at most four on each line of fixed first coordinate, second coordinate or sum. Restricting the allowed pairs only shrinks this span.

The annihilator on the first factor alone has dimension at least $m-(8+o(1))n/\log_2 n>2a+1$. Applying such functionals to $x+\alpha$ gives independent affine forms vanishing on the restricted solutions. At least one lies outside the space derived through $D$. It belongs to the Boolean ideal by evaluation on the binary cube. In the nonempty case every affine ideal element is a linear combination of reduced basis rows in any monomial order. Each nonstandard variable leads a row since its only proper divisor is the standard monomial one. Subtract those rows for its nonstandard variables, leaving an ideal element on standard monomials, necessarily zero. This works even with nonlinear tails. For an empty system the unit is outside the derived span since $B$ is nonempty. Thus the basis cannot be obtained through $D$.

If the affine restrictions were eliminated first, the same centers parametrize the same restrictions locally, and the chosen affine ideal form still lies outside the span of the residual trace row. Indeed the kernel of restriction on affine forms is exactly the span of the eliminated rows. Invertible binary changes of coordinates preserve the affine argument and the Boolean degree filtration. The claimed rate follows from $n=O(D^3\log D)$.
