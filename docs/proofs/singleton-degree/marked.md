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
