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

# A uniform character estimate

For any $b,c\ne0$ let $C$ be the smooth completion of the affine curve $f_{b,c}=0$ in $\mathbb P^1\times\mathbb P^1$. Its affine partial derivatives are $cy,cx$ and the origin is absent. There are just two points at infinity, $(\infty,c)$ and $(c,\infty)$. At the first, in the chart $s'=1/x$, the equation is
$$
 y^2+cs'y+c^2(1+s'^2y^2)+bs'^2=0 .
$$
The derivative in $s'$ is $c^2$ there, and setting $s'=0$ gives a double zero in $y$. Thus $x$ has a double pole there, with $y$ regular. The other point is symmetric. Smoothness and the intersection pairing for bidegree $(2,2)$ imply geometric integrality, since disjoint components of positive degree in total could only be parallel fibers. Adjunction gives genus one and Hasse–Weil gives $q+O(M)$ affine points.

Let $\Lambda$ be the binary span of the mask coefficients. For $(u,v)\in\Lambda^2$ other than $(0,0)$ we claim
$$
 \left|\sum_{(x,y)\in C_{\rm aff}(F)}
 (-1)^{\operatorname{Tr}(ux+vy)}\right|\le 8M+2. \tag{1}
$$
In the function field put $h=xy/c+x+y+\delta$. The equation gives $h^2=xy/c$ and $h^2+h=x+y+\delta$. Thus $h$ has a simple pole at each infinity. At the pole of $x$, add $(\sqrt u h)^2+\sqrt u h$ to $ux+vy$. The result is
$$
 (u+\sqrt u)h+(u+v)y+u\delta .
$$
This changes the Artin–Schreier equation $z^2+z=ux+vy$ by a change of variable. When $u\ne0$ the local pole is now simple since $1\notin\Lambda$. When $u=0$ the original function is regular there. At the other infinity the same reduction uses $v$.

There is at least one simple reduced pole, ruling out an Artin–Schreier coboundary even over the algebraic closure, as a pole of $g^2+g$ has even order. The smooth cover is geometrically connected. The Artin–Schreier different formula gives different exponent two at each simple reduced pole and no ramification elsewhere. Riemann–Hurwitz over the genus-one base gives genus at most three. Each affine rational point has $1+(-1)^{\operatorname{Tr}(ux+vy)}$ rational points above it. Comparing the two Hasse–Weil bounds gives (1), including at most one unit of discrepancy for each removed point at infinity.

For $A=p+A_0$ with $A_0$ linear, the indicator on $K^2$ at $z$ is
$$
 \theta_A\sum_{\xi\in A_0^\perp}(-1)^{\xi\cdot(z+p)} .
$$
Every nonzero frequency pulls back to a nonzero pair in $\Lambda^2$ by independence. The sum of the absolute coefficients is one. Hence uniformly in every affine $A$,
$$
 \#\{(x,y)\in C_{\rm aff}(F):(H(x),H(y))\in A\}
 =q\theta_A+O(M). \tag{2}
$$

# Counting on a common completion

Here is a useful form of the plane count in *Ordered*, Section 3. Take one or two distinct nonzero targets with the same $b\ne0$. For each target $c_i$ choose any fixed subset $P_i$ of the affine points containing no diagonal and at most one order of each pair. Delete points of $W^2$ from these subsets. If $Y_i$ counts the remaining points in $U^2$, then
$$
 d_{\rm TV}\left(\mathcal L((Y_i)_i),
           \bigotimes_i\operatorname{Pois}(|P_i|/q)\right)=O(\varepsilon). \tag{3}
$$
Here the sizes can be taken before deletion. The implied constant is absolute.

To see this, use the target as a color and map each pair to the span of its coordinates in $F/W$. Rank one requires a coordinate or the sum in $W$, costing at most $12R$ points per color by the line bound. Rank zero was deleted. Two rank-two points giving the same plane are related by an invertible binary two-by-two matrix and a shift in $W^2$. A map carrying the whole first quartic to the second must preserve the leading part $x^2y^2$ up to scalar, so its linear part is the identity or swap and the scalar is one. The mixed coefficient forces the same target. The two linear coefficients then force zero shift. The identity repeats a point and the swap is forbidden **on the selected points**. This uses no vanishing condition on the masks of $W$.

For all other maps Bézout gives at most 16 source points per map, so $O(R^2)$ points take part in collisions. Keep one representative per plane across all colors. For a specified $h$-space the containment probability in $U/W$ is zero beyond $m-r$, and otherwise
$$
 p_h=M^{-h}\prod_{i=0}^{h-1}\frac{1-2^iR/M}{1-2^iR/q}.
$$
Counting independent lists gives this expression. Summing numerator deficits gives $0\le M^{-h}-p_h\le 2^h\varepsilon M^{-h}$ throughout. Thus rank-one and collision deletions change counts with probability $O(R/M+R^2/q)$. With $N_i$ retained points, $|N_i-|P_i||/q=O(\varepsilon)$ including deletion of $W^2$.

For clarity we give the remaining estimates, which are uniform even for small $N_i$. Put $\mu_i=N_i/q$ and let $j\le2$ be the number of colors. For a vector $\nu$ of color multiplicities put $l=|\nu|$ and $\nu!=\prod_i\nu_i!$. Count by $I_\nu$ the contained subsets of these multiplicities whose planes sum directly. At a first failure after $k$ planes in an ordered list, a coordinate or sum is in a preimage of size $R4^k$, giving at most $12R4^k$ choices. Every other slot has at most $2q$ choices. Thus for any prescribed color sequence of length $l\ge1$, at most $4R4^l(2q)^{l-1}$ lists fail directness. Using $p_{2l}$ for every direct list gives
$$
 0\le\mu^\nu-\nu!\,\mathbb E I_\nu\le 3\cdot 8^l\varepsilon .
$$
The weighted sum of errors in $\mathbb E I_\nu$ with weights $2^l$ is $O(\varepsilon)$ since $\sum_{|\nu|=l}1/\nu!=j^l/l!$.

Let $B_l$ count unordered direct contained $l$-sets with one additional distinct contained plane meeting their sum. A one-dimensional increase has at most $(2q)^l12R4^l$ ordered choices per color sequence. For zero increase the last point must be $w+\sum_i D_iP'_i$ for prefix points $P'_i$, shift $w\in W^2$ and binary two-by-two matrices $D_i$. There are at most $R^2 16^l$ patterns. All zero gives no plane and one invertible matrix alone repeats a plane. Otherwise each pattern permits at most $17(2q)^{l-1}$ prefixes. Indeed a rank-one matrix confines the output to a line after the other inputs are fixed, then each of at most four outputs confines the input to another line. With at least two invertible matrices and no rank-one matrix, fix all but two inputs. For each second input the first lies in the intersection of two quartics of size at most 16 unless they coincide. At most one second input can give coincidence by absence of translation symmetry. It allows at most $2q$ first inputs.

Using the respective containment bounds $M^{-2l-1}$ and $M^{-2l}$ yields
$$
 \mathbb E B_l\le\frac{j^{l+1}}{l!}
 (12\cdot8^l\varepsilon+17\cdot32^l\varepsilon^2).
$$
The sum with weights $3^l$ is $O(\varepsilon)$. When the contained family is not direct, every direct subset extends to an inclusion-maximal one with a witness counted by $B_l$. On that event $\sum_\nu 2^{|\nu|}I_\nu\le\sum_{l\ge1}3^l B_l$ by summing the weights of all subsets of each prefix. This controls even the empty subset.

On the direct event the $I_\nu$ are products of binomial coefficients of the retained counts. Binomial inversion on the law restricted to this event has absolute column sums $2^{|\nu|}$. The preceding bounds control the discarded probability and the weighted loss of moments by $O(\varepsilon)$. Inverting the Poisson moments $\mu^\nu/\nu!$ is absolutely convergent by the factorial denominators. Hence the retained counts have total variation error $O(\varepsilon)$ against independent Poisson variables of means $\mu_i$. Restoring the deletions outside $W^2$ and changing the means by independent Poisson increments proves (3).

# Simultaneous histograms and selection

For each oriented $A$, choose $P_i$ by its mask condition. A diagonal pair or two orders would put an element in $A\cap\sigma A$. By (2) and (3) the additional counts outside $W^2$ for any one or two distinct targets are within $O(\varepsilon)$ of independent Poisson variables of mean $\theta_A$.

For $b=b_0$, Hasse–Weil gives $|\mathcal T|=q/2+O(M)$ since each nonzero rational coordinate has two lifts, with one point over zero and one at infinity. At most $2R^2$ coordinates have a point of $W^2$ even before mask restrictions, since each pair gives a nonzero polynomial of degree at most two in $c$. Indeed $xy=x+y=0$ leaves the constant $b_0$.

Let $P_A$ be the empirical law of $X_{A,c}$ over $\mathcal T$ and $\pi_A=\operatorname{Pois}(\theta_A)$. For each event $J'\subseteq\mathbb Z_{\ge0}$,
$$
 \mathbb E (P_A(J')-\pi_A(J'))^2=O(\varepsilon).
$$
In the expansion over ordered targets, equal pairs and pairs touching the exceptional coordinates have fraction $O(1/q+R^2/q)$. All other centered products have expectation $O(\varepsilon)$ by the joint estimate. Sum absolute errors for masses zero through $m$ and the tail event. The sum over individual tail masses is bounded by the error on the tail event plus twice the Poisson tail, at most $2/(m+1)!$ for that last term. Cauchy–Schwarz gives $\mathbb E d_{\rm TV}(P_A,\pi_A)^2=O(n^2\varepsilon)$. There are at most $2^{4a^2+2a}$ affine sets by listing a point and $2a$ spanning vectors. By Markov and a union bound the chance any oriented set violates the claimed error is at most
$$
 O(2^{4a^2+2a+n/4} n^2\varepsilon)=2^{-n/4+o(n)} .
$$
Since $\theta_A e^{-\theta_A}\ge 2^{-2a}/e$, the error is relatively negligible for every singleton frequency.

For these distinct inputs the lifting criterion of *Ordered*, Section 2, applies. In detail, for $x\ne0$, dividing the equation by $x^2$ and taking trace gives
$$
 \operatorname{Tr}(x+A_2+b_0/x^2)
 =\operatorname{Tr}(x+y+c+A_2)
 =\operatorname{Tr}(c+A_2+b_0/c^2)=0.
$$
Here the first equality cancels $cy/x+(cy/x)^2$ and the second uses $L=0$. Thus $x$ lifts, as does $y$ by symmetry, with zero handled separately. For distinct inputs the two possible chord coordinates, allowing opposite signs, have sum $xy/(x+y)^2$ and product $(x^2y^2+b_0)/(x+y)^2$. They give the roots of the equation in $c$, so one sign choice realizes the target.

For the prescribed coefficients take one order of every off-diagonal pair by any fixed total ordering of the field, independently of $U$. The diagonal accounts for at most four points, so this selection has $q/2+O(M)$ points. Formula (3) shows that the probability of no additional off-diagonal orbit is $e^{-1/2}+O(\varepsilon)$. Extra diagonal points outside the seed have probability at most $4/M$ in total. Hence a fraction $e^{-1/2}+o(1)$ retains the prescribed orbit and all the preceding high-probability conditions. For a distinct prescribed pair $(x_*,y_*)$ with different mask values, the affine singleton $\{(H(x_*),H(y_*))\}$ selects its order. With equal values no restriction on the two mask vectors can distinguish the orders.

For an example of a starting orbit, take a rational nonzero target after extending the fixed curve field. Choose an affine point $(x_*,y_*)$ of its summation curve over the algebraic closure outside the lines $x=0,y=0,x=y$. In the binary span of these two coordinates, any other independent pair is obtained by one of the four invertible binary matrices besides identity and swap. Each excludes only finitely many points by the quartic intersection argument. A dependent pair has entries zero or a common nonzero binary combination of the two coordinates. A solution requires that combination to be a root of $f_{b,c}(z,0)$ or $f_{b,c}(z,z)$, giving finitely many more lines. Geometric integrality leaves points outside this finite union, each defined over a finite extension.

Finally there are at least $2^{(m-r)m}$ completions by counting graphs from an $(m-r)$-space into a complementary $m$-space in $F/W$. The positive fraction above gives the stated count. Every chosen space can serve as the next seed. $\square$

# Scope

The degree assertion is simultaneous over affine restrictions, including those admitting both orders. The simple Poisson conclusion requires disjointness from the swapped set. For example, the unrestricted ordered count is even away from targets admitting a diagonal solution, so a Poisson law of mean one would generally be wrong. The result does not choose one space working for every possible mask list. The sequence of degrees is sparse, the degree argument relies on the preceding filtered-algebra manuscripts awaiting independent review, and the bound is for iterative degree without a running-time claim.

# Reproducible checks

Run `python3 verify_masks.py | diff - masks-checks.txt` with Python 3.10 or newer, assertions enabled and the *Abundance*, *Ordered* and *Two Spaces* scripts in the same directory. Field elements are integers encoding polynomial basis coefficients.

- In the field of order 256 with modulus 0x11b, take masks with coefficients 2 and 16 and the span of 7 for a toy direction space. Eight scalars satisfy the kernel constraints and six give directness with the chosen old direction of nonzero mask value. The checker tests invariance under the displacements at every field element.
- In the field of order 64 with modulus 0x43, take $(b_0,A_2)=(20,0)$ and coefficients 16 and 2. There are 31 rational nonzero target coordinates. The largest absolute value among 465 nontrivial sums is 20. The checker compares Fourier inversion and direct counts for all 307 affine sets at each target.
- Among 155 three-dimensional completions of the span of 2, exactly 64 have full mask and trace rank. For one such completion both trace constants give the expected affine center dimension for every restriction. Across all completions, the 84 oriented sets give 403,620 entries with 48,768 singletons. All 2,604 first moments and 84 mixed moments for a fixed pair of targets agree with counts by quotient ranks.
- For target 1 the pair $(11,16)$ is unique up to exchange on its span. Eight of 15 completions preserve that orbit, seven with full rank. The ordered mask values $(1,2)$ select the displayed order.

These are finite tests of the identities, deliberately using more masks than the asymptotic size condition allows at these small degrees. They do not verify the filtered-algebra input or establish convergence.
