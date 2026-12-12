# Unique ordered solutions on disjoint cosets

Fix an ordinary binary curve $E$ over a finite binary field, written
$$
 Y^2+xY=x^3+A_2x^2+b,\qquad b\ne0.
$$
Work in extensions $F=\mathbb F_q$, $q=2^n=M^2$, $n=2m$. Let $\mathcal T$ be the set of nonzero coordinates of rational affine points of $E(F)$. For a binary $m$-space $U\subset F$, let $\mathcal D_U$ be the set of ordered pairs of distinct cosets of $U$ in $F$. For $(A,B)\in\mathcal D_U$ and $c\in\mathcal T$ set
$$
 X_{A,B,c}=\#\{(x,y)\in A\times B:
   f_c(x,y)=x^2y^2+cxy+c^2(x+y)^2+b=0\}.
$$
This counts ordered coordinate pairs. In particular, an entry of one means exactly one ordered solution of the binary coordinate system. Exchanging its coordinates puts it in a different domain.

**Theorem.** On the nested tower of *Translates*, at every sufficiently late step at least $2^{n^2/4-O(n^{1.96})}$ balanced spaces containing the preceding space have both of the following properties.

* For a fraction $1-o(1)$ of $\mathcal D_U$, the empirical distribution of $X_{A,B,c}$ over $c\in\mathcal T$ converges in total variation to $\operatorname{Pois}(1)$. In particular each such ordered coset pair has
$$
 \left(\frac{1}{2e}+o(1)\right)q
$$
distinct rational target coordinates with exactly one ordered solution.
* For a fraction $1-o(1)$ of $\mathcal T$, the empirical distribution over $\mathcal D_U$ converges in total variation to the same law. Each such coordinate has $(e^{-1}+o(1))M(M-1)$ ordered pairs of distinct cosets giving a unique solution.

In both statements the errors are uniform outside the exceptional fractions. Every solution counted here has distinct summand coordinates and compatible rational point lifts. One prescribed singleton on $U^2$ may be retained. The selected spaces satisfy the simultaneous reduced-basis degree bound of *Translates*
$$
 \Omega\!\left((n/\log n)^{1/3}\right)
$$
for every coefficient pair with both coefficients nonzero and every pair of translates, in every binary basis and monomial order. For a unique ordered solution the reduced Boolean basis consists of the individual bit equations. The iterative degree model counts binary combinations and repeated multiplication of lower-degree consequences by bits with Boolean reduction. It uses just the coordinate equations.

# Lifting both summands

The nonzero coordinate criterion for a rational lift is
$\operatorname{Tr}(x+A_2+b/x^2)=0$, with absolute trace. Each such coordinate gives two rational points. The point at infinity and the unique point of coordinate zero account for two further points. Hasse–Weil therefore gives
$$
 |\mathcal T|=(\#E(F)-2)/2=q/2+O(M).
$$
For a solution with $c\in\mathcal T$, division by $c^2$ gives $\operatorname{Tr}(x+y)=\operatorname{Tr}(b/c^2)$. If $x\ne0$, division by $x^2$ gives
$$
 b/x^2=y^2+c^2+(cy/x)^2+cy/x.
$$
Consequently
$$
 \operatorname{Tr}(x+A_2+b/x^2)
 =\operatorname{Tr}(x+y+A_2+c)
 =\operatorname{Tr}(c+A_2+b/c^2)=0 .
$$
The same calculation applies to $y$. This covers both values of the trace of $x+y$, with the zero coordinate lifted separately.

For any rational lifts $P,Q$ of the two coordinates, $x\ne y$ because the cosets are disjoint. The two chord choices give $x(P+Q)$ and $x(P-Q)$ with sum $xy/(x+y)^2$ and product $(x^2y^2+b)/(x+y)^2$, by the binary addition formula as in *Distinct*, Section 2. Thus the two coordinates are the roots of $f_c(x,y)/(x+y)^2$ viewed as a monic quadratic in $c$. This includes the repeated-root case $xy=0$. Choosing the signs realizes the requested target, with simultaneous negation realizing its opposite. Uniqueness here refers to ordered coordinates, without counting choices of signs.

# A joint count for fixed offsets

We prove the distribution estimates for a general seed $W\subset F$ of dimension $r\le m$. Put $R=2^r$, $\varepsilon=R/M$. Choose $U$ uniformly among the binary $m$-spaces in $F$ containing $W$. For an offset $p=(\alpha,\beta)\in F^2$ put
$$
 C_{c,p}=\{(z,v)\in F^2:f_c(z+\alpha,v+\beta)=0\},\qquad
 X_{c,p}=|C_{c,p}\cap U^2|.
$$
These variables are defined even if the final cosets coincide. Call an index $(c,p)$ admissible for this calculation if $\alpha+\beta\notin W$ and $C_{c,p}\cap W^2=\varnothing$. Two indices are equivalent if their coordinates $c$ coincide and their offsets agree modulo $W^2$ up to exchange.

**Lemma.** For one admissible index, or two inequivalent admissible indices, the count vector is within $O(\varepsilon)$ in total variation of independent Poisson variables of mean one. The constants are absolute.

## Coincident planes

Use one color for each of the $j\in\{1,2\}$ indices. The smooth bidegree $(2,2)$ completion of each affine curve is geometrically integral of genus one. Indeed before translation the affine partials are $cy,cx$, the origin is absent, and at $s=1/x=0$ the unique point has $y=c$ with $s$-derivative $c^2$. The other infinity is symmetric and double infinity is absent. Distinct components would have to be disjoint, impossible for the bidegree by the intersection pairing. Adjunction gives the genus. Thus the number of ordered affine points of each color is $q+O(M)$ by Hasse–Weil. It is also at most $2q$ by the equations in one input.

Map each ordered pair to the span of its classes in $F/W$. There is no rank-zero point. At most $12R$ points per color have rank one since one of $z,v,z+v$ must be in $W$, and every affine line meets the quartic in at most four points.

Two rank-two points with the same plane are related by an invertible binary two-by-two matrix $B_0$ and a shift $w\in W^2$. Suppose this map takes the whole first curve onto the second. Undoing the offsets gives an affine transformation
$$
 P\longmapsto B_0P+B_0p+w+p'
$$
between the original curves. Their polynomials must be proportional. The leading part $x^2y^2$ forces $B_0$ to permute the two axes and the scalar to be one. The mixed coefficient then forces $c=c'$, and the two linear coefficients force $B_0p+w+p'=0$. This gives exactly the equivalence above. Within a single color the swap requires $\alpha+\beta\in W$, excluded by hypothesis, and the identity can only repeat the same point.

Consequently every collision between distinct colored points arises from a proper intersection. For each of at most $6R^2$ maps per ordered color pair, Bézout bounds the source points by 16, excluding the trivial identity within one color. There are $O(R^2)$ exceptional points altogether. Merge each repeated plane, keeping one point with its color. Write $N_i$ for the number retained for color $i$. We have
$$
 N_i\le 2q,\qquad \lambda_i=N_i/q=1+O(M^{-1}+R^2/q)=1+O(\varepsilon).
$$
There is no division by two for swapping coordinates.

## Independent plane counts

For a fixed $h$-space of the quotient the probability of containment in $U/W$ is zero if $h>m-r$. Otherwise counting independent lists gives
$$
 p_h=M^{-h}\prod_{k=0}^{h-1}\frac{1-2^k R/M}{1-2^k R/q}.
$$
Thus $0\le M^{-h}-p_h\le 2^h\varepsilon M^{-h}$ for all $h$, by summing numerator deficits, with the bound automatic beyond the cutoff. With probability $1-O(R/M+R^2/q)$ the counts of retained planes inside the completion equal the true counts, by the line and collision bounds. The retained planes are distinct even across colors.

We give details of the inversion in *Uniform* and *Many* for the changed normalization. Call a collection independent if its sum is direct. Let $I_\nu$ count independent subsets of the contained planes with color multiplicities $\nu=(\nu_1,\ldots,\nu_j)$. Put $l=|\nu|$, $\nu!=\prod_i\nu_i!$, $\lambda^\nu=\prod_i\lambda_i^{\nu_i}$. For a specified order of colors with these counts, there are at most
$$
 4R\,4^l(2q)^{l-1}
$$
lists of $l\ge1$ planes failing directness. At a first failure after $k$ planes, one of the two coordinates or their sum lies in the preimage of the previous span, giving at most $12R\,4^k$ choices by line intersections. Bound the other slots by $2q$ each and sum over $k<l$. Each independent subset gives $\nu!$ orderings for this sequence of colors. Since an independent $l$-set has containment probability $p_{2l}$, we have
$$
 0\le\lambda^\nu-\nu!\,\mathbb E I_\nu
 \le 8^l\varepsilon+2\cdot 8^l R/q\le3\cdot8^l\varepsilon .
$$
The zeroth moments agree. Using $\sum_{|\nu|=l}1/\nu!=j^l/l!$ gives
$$
 \sum_\nu 2^{|\nu|}\big|\mathbb E I_\nu-\lambda^\nu/\nu!\big|
 =O(\varepsilon). \tag{1}
$$

## A single further plane

Let $B_l$ count independent unordered $l$-subsets of the contained planes with one distinguished additional contained plane meeting their sum nontrivially. For the moment order the first $l$ planes and specify all $l+1$ colors.

If the additional plane adds one dimension, the count before testing containment is at most $(2q)^l12R\,4^l$ by the line bound. If it adds zero, its representative has the form
$$
 w+\sum_{i=1}^l D_iP_i,\qquad
 w\in W^2,\qquad D_i\in\operatorname{Mat}_{2\times2}(\mathbb F_2),
$$
where the $P_i$ are the first $l$ representatives in translated coordinates. There are at most $R^2 16^l$ patterns. All zero matrices yield no plane. A single nonzero invertible matrix repeats a plane. For any other pattern there are at most $17(2q)^{l-1}$ choices of the prefix.

Indeed a rank-one matrix confines the new point to a line after fixing the other inputs. For each of at most four outputs, the corresponding input is confined to another line, giving at most 16 choices. Otherwise fix all but two inputs with invertible matrices. With the second of these fixed, the first lies on two quartics, giving at most 16 choices unless they coincide. There is at most one exceptional second input since two would give a nonzero translation symmetry. The exceptional input permits at most $2q$ first inputs. This proves the prefix estimate, also when the colors differ.

Multiply by $M^{-(2l+1)}$ or $M^{-2l}$ for containment, respectively. Summing over color sequences and dividing by $l!$ for the unordered prefix gives
$$
 \mathbb E B_l\le\frac{j^{l+1}}{l!}
 \left(12\cdot 8^l\varepsilon+17\cdot 32^l\varepsilon^2\right),
 \qquad \sum_{l\ge1}3^l\mathbb E B_l=O(\varepsilon). \tag{2}
$$

On the event that the entire contained family is independent, $I_\nu$ equals the product of the componentwise binomial coefficients of its counts. On the complementary event every independent subset extends to a maximal one with some omitted plane meeting its sum. Thus on that event $\sum_\nu 2^{|\nu|}I_\nu\le\sum_l3^l B_l$, by summing the weights of all subsets of each witnessed prefix. This includes the empty subset.

Apply multivariate binomial inversion to the subprobabilities restricted to the independent event. The absolute column sums of the inverse are $2^{|\nu|}$ by the product formula. Replacing restricted moments by the unrestricted $\mathbb E I_\nu$ and restoring discarded probability each cost at most the sum in (2) in the sum of absolute mass errors. Equation (1) compares the unrestricted moments with the Poisson moments, whose inversion converges absolutely. This proves the lemma for retained counts at means $\lambda_i$. Coupling to means one by independent Poisson increments and including the discarded points completes the proof. $\square$

# Concentration in both directions

Assume now $r=O(n^{24/25})$. For fixed $U$, index an array by rows $p\in F^2$ and columns $c\in\mathcal T$, with entries $X_{c,p}$. We work on the full offset array until after averaging over $U$. Every ordered coset pair occurs as exactly $M^2$ rows of this array, including pairs with equal cosets.

Let $\pi$ be the Poisson law of mean one. For any $J\subseteq\mathbb Z_{\ge0}$ write
$$
 T_{p,c}=1_{\{X_{c,p}\in J\}}-\pi(J).
$$
For two admissible inequivalent indices, the lemma gives $\left|\mathbb E(T_{p,c}T_{p',c'})\right|=O(\varepsilon)$ since the centered product has expectation zero under the independent law. For all other pairs the absolute expectation is at most one.

## Rows

An $R/q$ fraction of offsets has $\alpha+\beta\in W$. In any other row the number of columns with a solution in the translated seed is at most $2R^2$: each fixed input pair yields a nonzero polynomial of degree at most two in $c$. It cannot vanish identically, since $xy=x+y=0$ would leave $b\ne0$. Outside these columns, two distinct targets are inequivalent. Therefore
$$
 \mathbb E_U\,\mathbb E_{p\in F^2}
 \left(\frac{1}{|\mathcal T|}\sum_{c\in\mathcal T}T_{p,c}\right)^2
 =O(\varepsilon).
$$
Indeed the exceptional fractions in the double sum are bounded by $R/q$, $4R^2/|\mathcal T|$ and $1/|\mathcal T|$, all $O(\varepsilon)$.

## Columns

For fixed $c$ at most $2q R^2$ offsets have a seed solution: each of at most $2q$ ambient points determines at most $R^2$ offsets. The fraction of inadmissible offsets is at most $R/q+2R^2/q$. For each offset at most $2R^2$ others are equivalent, including its own class and the swapped class. The fraction of such ordered pairs of offsets is at most $2R^2/q^2$. Thus, uniformly for every fixed target,
$$
 \mathbb E_U\left(\frac{1}{q^2}\sum_{p\in F^2} T_{p,c}\right)^2
 =O(\varepsilon).
$$
The quotient into cosets of the **realized** $U$ can cause exact repetitions not known in advance. The preceding argument only discards equivalences modulo the fixed seed. All other coincidences are included in the joint probability estimate.

## From separate masses to histograms

Let $P$ denote the empirical histogram in a row or column. In the row case average over $U,p$ and in the column case over $U,c$. The estimates just obtained give
$\mathbb E|P(J)-\pi(J)|^2=O(\varepsilon)$ uniformly in $J$. Take singletons from zero through $m$ and the one tail event above $m$. The absolute mass errors in the tail sum to at most the absolute error for the tail event plus twice the Poisson tail. This tail is at most $1/(m+1)!$ by the Poisson binomial moment. Cauchy–Schwarz therefore gives, in each direction,
$$
 \mathbb E\,d_{\rm TV}(P,\pi)^2=O(n^2\varepsilon).
$$
By Markov's inequality with probability $1-O(1/n)$ over $U$, both averages of squared distances for this $U$ are at most $n^3\varepsilon$. Put $\rho=n\varepsilon^{1/3}=o(1)$. In each direction a fraction at most $\rho$ of the histograms can have distance greater than $\rho$.

For a fixed $U$ the passage from offsets to all ordered coset pairs leaves row fractions and column histograms unchanged by equal multiplicities. Removing the fraction $1/M$ of pairs with equal cosets inflates the exceptional row fraction by at most $1/(1-1/M)$ and changes every column distribution by total variation at most $1/M$. This proves both assertions for distinct cosets with errors $O(\rho)$. The single-solution counts follow from $\pi(\{1\})=e^{-1}$, $|\mathcal T|=q/2+O(M)$ and $|\mathcal D_U|=M(M-1)$.

# Selecting nested spaces

Use the seed $W$ of *Translates*, Section 3, which contains the previous chosen space and has $r=O(n^{24/25})$. By Sections 4–5 there, a fraction at least $1/2-o(1)$ of full-field completions preserves the prescribed untranslated singleton, has nonzero trace restriction, and satisfies the all-coefficient, all-translate degree theorem. The two histogram requirements cost only $O(1/n)$ in probability before imposing these conditions. Their intersection thus still has fraction at least $1/2-o(1)$.

The number of completions is at least $2^{(m-r)m}$ by counting graphs from a fixed $(m-r)$-space into a complementary $m$-space in $F/W$. This proves the stated count. Every choice remains available as a seed for the next step, with bounds depending only on degree and seed dimension. $\square$

# Scope

The counting argument uses uniform completions of a fixed small seed. Its two empirical conclusions concern rows and columns within selected spaces. They do not assert that every row or every column has this law. Reversal of a coset pair exchanges the summands and gives identical counts. Independence was used only through the joint approximation for inequivalent indices. The degree application depends on earlier manuscripts awaiting independent review. It is a sparse-sequence result about polynomial derivations, with no assertion of a running-time lower bound.

# Reproducible checks

Run `verify_ordered.py` with Python 3.10 or newer alongside `verify_abundance.py` and compare with `ordered-checks.txt`. The field of order 64 uses polynomial basis modulus 0x43. Take $b=20$, $A_2=0$ and seed the span of the bit pattern 2.

For 31 rational nonzero coordinates the program compares the summation equation with direct rational lifts and chord choices for all distinct summands. It counts 930 ambient ordered solutions with trace parameter zero and 992 with trace parameter one, including diagonal solutions. Among 5,400 affine comparisons of selected translated curves it finds 36 equivalences and checks the intersection bound on every other comparison.

For all 155 completions, the checker compares the two histogram totals, verifies equal offset multiplicities and tests reversal symmetry. It checks 31,744 first-moment totals by quotient ranks. Two mixed moments, one in each direction, agree with counts by the ranks of four classes. The aggregate histogram on distinct coset pairs is shown below.

| Ordered zeros | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|-------------:|--:|--:|--:|--:|--:|--:|--:|--:|
| Entries | 105950 | 92616 | 49042 | 16500 | 4006 | 792 | 162 | 12 |

The 269,080 entries are small examples for the counting identities. Their aggregate histogram does not establish either asymptotic concentration statement or the solving-degree bound.
