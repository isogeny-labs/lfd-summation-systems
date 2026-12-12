# Counting solution orbits with their mask values

Write $F=\mathbb F_q$, $q=2^n=M^2$, $n=2m$, and let $\operatorname{Tr}$ denote absolute trace. Fix an ordinary binary curve and a family of summation polynomials
$$
 E:\ Y^2+xY=x^3+A_2x^2+b_0,\qquad
 f_{b,c}(x,y)=x^2y^2+cxy+c^2(x+y)^2+b ,
$$
where $b_0,b,c$ are nonzero. The coefficients of $E$ lie in the starting field. Let $\mathcal T$ be the nonzero rational target coordinates of $E(F)$.

At each extension step prescribe $0\le a\le\lfloor n^{0.03}\rfloor$ binary trace masks
$$
 H(x)=(\operatorname{Tr}(\lambda_i x))_{i=1}^a\in K=\mathbb F_2^a,
 \qquad s=|K|=2^a ,
$$
with $1,\lambda_1,\ldots,\lambda_a$ binary independent. They may have nonzero values on the previous field. For a binary $m$-space $U$ and $c\in\mathcal T$, consider all solutions to $f_{b_0,c}=0$ in $U^2$ with $x\ne y$. Count each orbit under exchange once. Its **mark** is the unordered multiset $d=[H(x),H(y)]$, which can have two equal values even for distinct inputs. There are $p=s(s+1)/2$ marks. Let $Z_c$ be the vector of orbit counts indexed by marks.

**Theorem.** On the tower of *Masks* there are at least $2^{n^2/4-O(n^{1.96})}$ choices of $U$ extending the preceding space at each sufficiently large step, after prescribing the masks, with all the following properties.

1. The map $(H,\operatorname{Tr})$ on $U$ has full rank. Write $\Pi$ for the product of independent Poisson laws of means
$$
 \lambda_{[u,v]}^*=
 \begin{cases}
 s^{-2}&u\ne v,\\
 1/(2s^2)&u=v .
 \end{cases}
$$
With $\eta_n=2^{-n^{0.96}}$, the empirical law satisfies
$$
 d_{\rm TV}\left(\frac{1}{|\mathcal T|}\sum_{c\in\mathcal T}\delta_{Z_c},\Pi\right)
 \le\eta_n .
$$
Here $\delta_z$ denotes point mass at $z$. This controls the entire vector as the number of marks grows.

2. For **every** subset $A\subseteq K^2$, count ordered solutions satisfying $(H(x),H(y))\in A$, including diagonal inputs. Their empirical laws are compound Poisson up to error at most $\eta_n$ in total variation, with parameters given in Section 4. The comparison holds jointly for all rules using the same Poisson vector. It gives uniform relative estimates for positive predicted singleton frequencies and an explicit bound when the prediction vanishes.

3. For any nonempty $A$, take any system of Boolean equations on the $2a$ mask bits with common zero set $A$. Impose them together with the coordinates of $f_{b,c}=0$ on $(\alpha+U)\times(\beta+U)$. Simultaneously for every such system, every $b,c\ne0$ and all offsets, the affine consequences obtainable through the cap $D$ of *Masks* are precisely the span of
$$
 L=\operatorname{Tr}(x+y)+\operatorname{Tr}(b/c^2)
$$
and the pullbacks of the affine forms vanishing on $A$. The iterative degree for a reduced Boolean Gröbner basis is $\Omega((n/\log n)^{1/3})$ in every binary basis and monomial order, including deriving the unit when there are no solutions.

A fixed solution unique up to exchange on the preceding unrestricted space at one prescribed coefficient pair can be kept at each step. The probability statements below concern the random completion before selection. The empirical distributions in the theorem concern targets on each selected space.

# A marked version of the plane count

Use the seed $W$ in *Masks*, Section 2. Put $r=\dim W=O(n^{24/25})$, $R=2^r$, $\varepsilon=R/M$, and choose $U$ uniformly among $m$-spaces containing $W$. For this section take one or two distinct nonzero targets $c_i$ for any common $b\ne0$. Use a fixed total ordering of $F$ to keep just one order of each off-diagonal solution in $F^2$. Partition the representatives for each target into arbitrary disjoint classes called marks, fixed before drawing $U$. Write $P_{i,d}$ for these classes.

Let $Y_{i,d}$ count representatives in $U^2$ outside $W^2$. We show
$$
 d_{\rm TV}\left(\mathcal L((Y_{i,d})_{i,d}),
 \bigotimes_{i,d}\operatorname{Pois}(|P_{i,d}|/q)\right)=O(\varepsilon). \tag{1}
$$
The constant is independent of the number of marks. The means here use the original sizes before deleting seed points.

## The underlying planes

We recall precisely the estimates used from *Masks*, Section 5. Map a representative to the span of its two classes in $F/W$. Remove rank zero and rank one and retain just one representative per rank-two plane across both targets. Give it the mark of the chosen representative. This thinning takes place before drawing $U$.

At most $R^2$ points per target have rank zero. Rank one forces $x,y$ or $x+y$ into $W$, costing at most $12R$ per target by the line bound. Equal rank-two planes give an invertible binary matrix on the two inputs followed by a shift in $W^2$. The only maps identifying the entire quartics are the unshifted identity and swap for equal targets. These cannot give two distinct retained orders. Bézout over the remaining maps gives $O(R^2)$ points involved in collisions. A fixed $h$-space is contained in $U/W$ with probability $p_h$ satisfying
$$
 0\le M^{-h}-p_h\le 2^h\varepsilon M^{-h}
$$
by counting independent lists. Hence with probability $1-O(\varepsilon)$ the vector outside $W^2$ is unchanged by thinning. For the retained sizes $N_{i,d}$,
$$
 \sum_{i,d}\big||P_{i,d}|-N_{i,d}\big|/q=O((R+R^2)/q).
$$
Each deletion is charged only once.

Call a subset of planes direct if its sum is direct. Label the target alone the coarse color. For its multiplicities $\gamma$ let $I_\gamma$ count direct subsets of the contained planes, and put $\mu_i=\sum_d N_{i,d}/q$. With $l=|\gamma|\ge1$ the estimates of *Masks* give
$$
 0\le \mu^\gamma/\gamma!-\mathbb E I_\gamma
 \le 3\cdot8^l\varepsilon/\gamma! . \tag{2}
$$
Here factorials and powers of vectors are products over components. The bound counts lists failing directness at their first failure and uses $p_{2l}$ on the rest. Write $B_l$ for the number of unordered direct contained $l$-sets with an additional distinct contained plane meeting their sum. The same estimates give
$$
 \sum_{l\ge1}3^l\mathbb E B_l=O(\varepsilon). \tag{3}
$$
These are estimates on the underlying planes before any partition by mark. Their constants use at most two targets.

## Refinement without a factor depending on the number of marks

Now let $\nu$ specify counts of each target and mark, $\bar\nu_i=\sum_d\nu_{i,d}$, $\rho_{i,d}=N_{i,d}/q$, and let $J_\nu$ count direct contained subsets with these refined counts. For $l=|\nu|$, the number of possible subsets is at most $\prod_{i,d}N_{i,d}^{\nu_{i,d}}/\nu_{i,d}!$, and each direct one has containment probability $p_{2l}\le q^{-l}$. Thus every deficit
$$
 e_\nu=\rho^\nu/\nu!-\mathbb E J_\nu
$$
is nonnegative. The multinomial formula and the unique marking of each subset imply
$$
 \sum_{\bar\nu=\gamma}|e_\nu|
 =\mu^\gamma/\gamma!-\mathbb E I_\gamma .
$$
Consequently $\sum_\nu 2^{|\nu|}|e_\nu|=O(\varepsilon)$ by (2), since $\sum_{|\gamma|=l}1/\gamma!\le 2^l/l!$ and the empty deficit vanishes. Only the coarse color count enters this sum.

On the event $G$ that the whole contained family is direct, the $J_\nu$ are the binomial moments at the realized counts, that is, products of binomial coefficients. On $G^c$ every direct subset extends to an inclusion-maximal direct subset with a witness counted in (3). The weight of all subsets of an $l$-set is $3^l$, giving
$$
 1_{G^c}\sum_\nu 2^{|\nu|}J_\nu\le\sum_{l\ge1}3^l B_l .
$$
In particular $\Pr(G^c)=O(\varepsilon)$ by the empty subset.

Apply binomial inversion to the subprobability on $G$. A column indexed by $\nu$ has coefficients $(-1)^{|\nu|-|z|}\prod_{i,d}\binom{\nu_{i,d}}{z_{i,d}}$ for $z\le\nu$, of absolute sum $2^{|\nu|}$. The weighted error bounds above therefore give $O(\varepsilon)$ total absolute mass error against the Poisson law of means $\rho$. The Poisson inversion converges absolutely since $\sum_\nu 2^{|\nu|}\rho^\nu/\nu!=\exp(2\sum_{i,d}\rho_{i,d})$ and the total mean is bounded by four. Restoring the discarded event and the deleted points outside $W^2$ costs $O(\varepsilon)$. Coupling Poisson variables by independent increments costs at most the sum of the mean changes, proving (1).

# The empirical vector over rational targets

Return to $b=b_0$ and the specified mask marks. For a fixed ordered pair $(u,v)$ of mask values, the affine cell estimate of *Masks*, Section 4, gives $q/s^2+O(M)$ points of the entire summation curve, uniformly in $c,u,v$. It uses that the span of the mask coefficients excludes 1, so each nontrivial character has a simple reduced pole at some infinity. For $u\ne v$, either order of the two labels determines the orbit count by itself. For $u=v$ remove at most four diagonal points and halve the result. Therefore
$$
 |P_{i,d}|/q=\lambda_d^*+O(M^{-1}),\qquad
 \sum_d\lambda_d^*=\binom{s}{2}s^{-2}+s/(2s^2)=1/2 .
$$
Coupling the means in (1) now costs $O(p/M)$ in total. Put $\xi=\varepsilon+p/M=2^{-n/2+o(n)}$.

The number of rational nonzero target coordinates is $q/2+O(M)$ by Hasse–Weil and the two lifts per nonzero coordinate. At most $2R^2$ targets have a seed solution, since the equation at a fixed input pair is a nonzero polynomial of degree at most two in $c$. Indeed simultaneous vanishing of $xy$ and $x+y$ leaves $b_0$. For all other targets the additional counts in (1) equal the full marked counts. For any two distinct such targets the joint law is within $O(\xi)$ of $\Pi\otimes\Pi$.

Let $P_U$ be the empirical distribution of $Z_c$ on $\mathcal T$. For any event $J$ in the space of count vectors,
$$
 \mathbb E (P_U(J)-\Pi(J))^2=O(\xi). \tag{4}
$$
Expand over ordered target pairs. Repetitions and pairs touching a seed exception have fraction $O((1+R^2)/q)$. All other centered products have expectation $O(\xi)$ by the joint estimate, with an absolute constant.

Truncate the total count at $B=\lceil n^{0.96}\rceil$. There are at most $(p+1)^B$ vectors of total at most $B$, by listing the marks in sorted order with padding. The logarithm of this bound is $O(n^{0.99})=o(n)$. Sum the expected absolute errors from (4) for these vectors and the one remaining tail event. Individual tail errors sum to at most the absolute error of the tail event plus twice the tail probability under $\Pi$. Under $\Pi$ the total is Poisson of mean $1/2$, so the tail is at most $2^{-(B+1)}/(B+1)!$ by the binomial moment. Hence
$$
 \mathbb E\,d_{\rm TV}(P_U,\Pi)
 \le O(((p+1)^B+1)\sqrt{\xi})+\frac{2}{(B+1)!}
 =o(\eta_n).
$$
Indeed the first term is $2^{-n/4+o(n)}$ and $\log_2((B+1)!)$ grows as $B\log_2 B$. By Markov's inequality, $d_{\rm TV}(P_U,\Pi)\le\eta_n/2$ with probability $1-o(1)$.

# Arbitrary ordered rules

For every $A\subseteq K^2$ let $\sigma A$ be its image under exchange and define
$$
 w_A([u,v])=1_A(u,v)+1_A(v,u),\qquad
 \alpha_A=\frac{|A\setminus\sigma A|}{s^2},\qquad
 \beta_A=\frac{|A\cap\sigma A|}{2s^2}.
$$
A point orbit with equal mask values contributes two orders if its mask pair is allowed, even though it has only one mark. Thus the exact off-diagonal ordered count is $\sum_d w_A(d)Z_c(d)$. Apply this map for **all** $A$ at once to the same Poisson vector. Total variation cannot increase under the joint map. Under the comparison law each individual count has distribution
$$
 P_1+2P_2,\qquad P_1\sim\operatorname{Pois}(\alpha_A),\quad
 P_2\sim\operatorname{Pois}(\beta_A)
$$
with $P_1,P_2$ independent. Indeed the marks of weight one give exactly one one-sided pair each. Among marks of weight two, unequal values count twice in $|A\cap\sigma A|$ and equal values count once, accounting for their different means. Counts for different rules can be highly dependent.

Every diagonal solution has $x=y\ne0$ and determines $c=x^2+b_0/x^2$. Thus the joint array including diagonals differs on at most $M$ targets, at cost $O(M^{-1})<\eta_n/2$ for large $n$. For the selected spaces this proves the stated joint bound, with no union bound over the $2^{s^2}$ rules.

Let $N_A$ count targets with exactly one ordered solution. If $\alpha_A>0$, the predicted mass is $\alpha_A e^{-(\alpha_A+\beta_A)}\ge s^{-2}e^{-1/2}$ since $\alpha_A+\beta_A$ is the total mean of used marks. Hence uniformly over every such $A$,
$$
 N_A=(1+o(1))\frac q2\,\alpha_A e^{-(\alpha_A+\beta_A)} .
$$
The same estimate holds for singleton targets with distinct inputs, since the possible loss of $M$ is relatively negligible. These solutions have compatible rational lifts by the trace and chord identities of *Masks*, Section 6. If $\alpha_A=0$, the rule is symmetric and all off-diagonal solutions occur in pairs. Then $N_A\le M$ and every singleton is diagonal. If the rule also excludes equal mask values, $N_A=0$ exactly.

For instance, the unrestricted rule gives $2\operatorname{Pois}(1/2)$ up to the stated error. Choosing exactly one order of each unequal pair of mask values and excluding equal values gives a simple Poisson law of mean $(1-1/s)/2$. These are consequences of the same vector approximation.

# Derivations under Boolean restrictions

We work with binary coordinate equations and Boolean reduction throughout. A cap permits binary linear combinations and repeated multiplication of lower-degree consequences by individual bits. The ideal for the reduced Gröbner basis includes the Boolean field equations. A restriction is given by polynomials in the $2a$ mask bits alone, evaluated on the input and reduced as Boolean polynomials. No additional variables for circuit gates are assumed.

## Deriving the affine hull

Assume $(H,\operatorname{Tr})$ has full rank on $U$. Let $A$ be the nonempty common zero set of the restriction rows in $K^2$. On the translated input space the affine map
$$
 \Phi:(x,y)\longmapsto (H(x),H(y),L)
$$
is surjective. The trace row $L$ is the combination $\operatorname{Tr}(f_{b,c}/c^2)$ of the input rows. We claim all affine forms on the mask bits vanishing on $A$ are derivable after pullback through cap $2a+1$ from the restriction rows alone.

For each excluded assignment $z$, choose a restriction row $g_z$ that is one there. In mask variables $t=(t_1,\ldots,t_{2a})$, let
$$
 \chi_z(t)=\prod_{i=1}^{2a}(1+t_i+z_i).
$$
Multiply $g_z$ successively by the factors of $\chi_z$. Each factor after pullback is affine in the input bits, so can be applied by individual bit multiplications and addition. At the end of each step the resulting Boolean polynomial is a function of $2a$ affine forms and thus has reduced degree at most $2a$. Indeed its squarefree representation on the mask bits has degree at most $2a$, and affine substitution followed by Boolean reduction cannot increase that degree. Uniqueness of multilinear representation gives this bound for the actual reduced consequence. The intermediate bit multiples therefore fit within $2a+1$. The final product is the pullback of $\chi_z$ by equality on the cube.

Every Boolean function vanishing on $A$ is a sum of such excluded point indicators. In particular the affine equations of the affine hull are derivable. This includes the vacuous case $a=0$, when no assignment is excluded. The trace row uses the original quadratic inputs, so both parts fit within $\max(2,2a+1)$.

## Ruling out further affine forms

We recall the precise input from *Masks*, Sections 2 and 3. For previous field degree $t_0$ the cap is $D=2^{t_0}$ and the new field degree is $n=O(D^3\log D)$. In particular $2a+1\le D$ eventually. There is an incidence space $J$ and a nonzero scalar $\kappa$ with $\kappa J+(\kappa J)^2\subseteq W$ annihilated by every mask. These directions are chosen by binary linear constraints on $\kappa$ before drawing $U$.

For any center $(x_0,y_0)\in\Phi^{-1}(A\times\{0\})$ take $\delta=\sqrt b/c$ and solve $h_*^2+h_*=x_0+y_0+\delta$ by trace. Restrict to
$$
 x=x_0+\kappa u,\qquad h=h_*+\kappa v,\qquad
 y=y_0+\kappa u+\kappa v+\kappa^2 v^2,\qquad u,v\in J .
$$
All mask bits are constant at their center values. Thus every Boolean restriction row becomes zero. The remaining rows are the same local restrictions as in *Translates*, Section 3, with $y=x+h^2+h+\delta$ and $f_{b,c}=G^2+cG$ for $G=xy+ch^2$. The filtered intersection result there rules out any nonzero affine parameter consequence through $D$. The substitution is binary affine and multiplication by a substituted bit is simulated at the same cap. A derived affine equation nonzero at the center would contradict this result at $u=v=0$.

Consequently every derived affine form vanishes on $\Phi^{-1}(A\times\{0\})$. It is constant along the fibers of $\Phi$, because the difference space of even one allowed fiber is the full kernel of the linear part. Surjectivity now writes it as a pullback of an affine form on $K^2\times\mathbb F_2$, whose restriction to the last coordinate zero vanishes on $A$. This is precisely the span claimed in the theorem.

## Degree and selection

With probability $1-o(1)$ the completion has full rank and simultaneously for all $b,c,\alpha,\beta$ the span of the translated-back coordinates of unrestricted solutions in $U$ has dimension at most $(8+o(1))n/\log_2 n$, by *Masks*, Section 3. For every rule, the affine functionals of $x+\alpha$ annihilating this span give at least $m-(8+o(1))n/\log_2 n$ independent affine ideal elements by Boolean evaluation. This exceeds $2a+1$, the maximum dimension of the affine consequence space above, since $A$ is nonempty.

For a nonempty solution set, any affine ideal element is a combination of reduced basis rows in any order. Each nonstandard variable must lead a row, its only proper divisor being the standard monomial one. Subtract the rows for the nonstandard variables in the form to leave an ideal element supported on standard monomials, necessarily zero. Boolean reduction preserves the resulting equality. For an empty solution set the basis contains the unit, which does not vanish on the nonempty set of allowed centers. Either way the cap is insufficient. Invertible binary basis changes preserve the affine arguments and degree filtration, proving the rate.

The high-probability requirements can be intersected with all the earlier ones of *Masks*, including its stronger error for oriented affine rules. Its Section 6 gives probability $e^{-1/2}+o(1)$ of retaining the prescribed unrestricted orbit. The fraction satisfying everything is thus still $e^{-1/2}+o(1)$. Counting graphs from an $(m-r)$-space to a complementary $m$-space in $F/W$ gives at least $2^{(m-r)m}$ completions before selection. Since $r=O(n^{24/25})$ the desired abundance follows. Every selected space can be used at the next step. $\square$

# Scope

The mark list is fixed before choosing the space. All rules on those bits are then covered, including rules chosen after the space is known. The empirical statement uses one fixed rule across the targets when reporting a single frequency. The degree result holds separately at every coefficient pair and translate. It depends on the earlier filtered-algebra and incidence arguments, which await independent review. It concerns a sparse tower and the stated derivation model. It gives no running-time lower bound.

# Reproducible checks

Run `python3 verify_marked.py | diff - marked-checks.txt` in the manuscript directory with Python 3.10 or newer and assertions enabled. The checker imports the field and enumeration routines from the earlier scripts. Field elements use integer encoding in a polynomial basis.

- Over the field of order 64 with modulus 0x43, take $(b_0,A_2)=(20,0)$ and mask coefficients 16 and 2. For 155 balanced completions of the span of 2 and 31 nonzero rational target coordinates the checker recovers every ordered cell count from the ten unordered marks and diagonal points. Of 4,805 vectors, 1,500 have total one.
- On one completion of full rank it tests all 65,536 Boolean rules, including 1,024 symmetric ones. Direct counts agree with the weighted formulas for 2,031,616 entries. There are 327,680 ordered singletons, 229,376 of them off-diagonal. The checker also verifies the two rates as integer sums with denominator 32, evaluates 524,288 excluded-assignment products and checks the affine hull dimensions for all nonempty rules.
- Over the field of order 256 with modulus 0x11b, take $b=20$, targets 1 and 2, zero seed and the same masks. Thinning gives 246 distinct planes of 20 refined colors. There are 57,480 direct ordered lists of length two. At lengths one through three, the checker groups ordered lists by color, verifies nonnegative deficits and compares their sums with the coarse deficits using exact Gaussian binomial counts. Length three exceeds the containment rank limit, so its contained count is zero. The printed deficits are scaled by the number of completions times $q^l$.

These examples use two masks even though the asymptotic size condition permits fewer at these small degrees. They test finite identities. They do not establish convergence or the local filtered intersection theorem.
