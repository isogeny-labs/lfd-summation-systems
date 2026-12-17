# A trace dichotomy for all coefficients

Put $n=2m$, $q=2^n$, $F=\mathbb F_q$ and $H=\ker\operatorname{Tr}_{F/\mathbb F_2}$. For a balanced binary subspace $U$ of dimension $m$ consider the coordinate equations of
$$
 f_{b,c}(x,y)=x^2y^2+cxy+c^2(x+y)^2+b=0,\qquad x,y\in U.
$$
For fixed $b,c$ denote by $S_{b,c}(U)$ the binary span in $F$ of all individual coordinates $x,y$ occurring in ordered solutions. It is zero if there are no solutions.

**Theorem.** Along the nested sequence of *Many* and *Distinct*, at every sufficiently late step there are at least
$$
 2^{n^2/4-O(n^{1.96})}
$$
balanced spaces $U\subset H$ containing the previous space such that **simultaneously for every** $b,c\in F^*$,
$$
 \dim S_{b,c}(U)\le(4+o(1))\,n/\log_2 n .
$$
On each of these spaces there is the following dichotomy.

* If $\operatorname{Tr}(b/c^2)=0$, the iterative degree for obtaining a reduced Boolean Gröbner basis is $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. This includes refutation if there are no solutions.
* If $\operatorname{Tr}(b/c^2)=1$, a binary linear combination of the input equations is already the unit.

The spaces can retain the earlier conclusions for one prescribed ordinary binary curve, including a prescribed singleton and the distribution of targets with distinct summands. Coefficients in the simultaneous assertion may be chosen after $U$ is known. No simultaneous distribution claim over all curves is required.

The iterative cap permits binary row combinations and repeated multiplication of lower-degree rows by bits with Boolean reduction. The ideal includes the Boolean field equations. Obtaining a reduced basis means deriving its rows after Boolean reduction, without extra promise equations.

# A uniform span estimate

Here is the probabilistic statement used in the proof. It does not use a solving-degree hypothesis. Let $A$ be a binary subspace of $F$ of codimension at most one, and $W\subset A$ a prescribed binary $r$-space with $r=o(n/\log n)$. Draw $U$ uniformly from the $m$-spaces between $W$ and $A$. Consider at most $2^{Kn}$ specified subsets $\mathcal C\subset F^2$, where $K>0$ is fixed. Suppose that for a fixed constant $B\ge1$ each set has at most $Bq$ points and at most $B$ points on every line of any of the three forms
$$
 x=z,\qquad y=z,\qquad x+y=z,\qquad z\in F .
$$
For each set consider the binary span in $U$ of the individual coordinates in $\mathcal C\cap U^2$.

**Span lemma.** With probability $1-o(1)$ all these spans have dimension at most $(2K+o(1))n/\log_2 n$. The error bounds below are uniform in the choice of the seed and the sets given the displayed size bounds.

**Proof.** Write $M=2^m$. In the quotient $A/W$, a fixed $h$-space is contained in $U/W$ with probability zero for $h>m-r$. Otherwise its containment probability satisfies
$$
 p_h=\prod_{i=0}^{h-1}\frac{2^{m-r}-2^i}{2^{\dim A-r}-2^i}
 \le (2/M)^h . \tag{1}
$$
The formula counts ordered independent lists. Each ratio is at most $2^{m-\dim A}$.

For a single $\mathcal C$ associate to each point of $\mathcal C\cap A^2$ the span of its two classes modulo $W$. Call its dimension the rank of the point. Keep the distinct rank-two planes. An associated space is contained in $U/W$ exactly when the point lies in $U^2$.

## Large direct sums

Call a collection of planes independent when their sum is direct. There are at most $(Bq)^l/l!$ independent $l$-sets before testing containment, since there are at most $Bq$ planes. Each set spans dimension $2l$. By (1) the probability that any of the specified sets has $l$ independent contained planes is at most
$$
 2^{Kn}\frac{(4B)^l}{l!}. \tag{2}
$$
Let $L=\log_2 n$ and choose, for sufficiently large $n$,
$$
 l=\left\lceil\frac{Kn}{L-2\log_2 L}\right\rceil .
$$
Then $l=(K+o(1))n/L$. To see that (2) tends to zero, use $l!\ge(l/e)^l$ and
$$
 \log_2(l/(4Be))\ge L-\log_2 L+\log_2(K/(4Be)).
$$
Consequently $l\log_2(l/(4Be))-Kn$ grows at least as a positive constant times $n\log_2 L/L$. This logarithmic margin absorbs the fixed constants in the count.

## Extensions beyond a maximal collection

Suppose the large direct-sum event does not occur. For a realized completion choose an inclusion-maximal independent collection among the contained planes for $\mathcal C$. Allow the empty collection. If its size is $i<l$, write $P$ for its sum and $\widetilde P$ for the preimage in $A$, of dimension $r+2i$.

Every solution point contributes at most one dimension modulo $P$. Indeed any rank-two plane disjoint from $P$ could be added. Rank-zero and rank-one points already have the required property. In particular, at least one of $x,y,x+y$ lies in $\widetilde P$, because two vectors are dependent over the binary field exactly when one vanishes or they coincide. For a **fixed** collection the list of all such candidate points in $\mathcal C\cap A^2$ therefore has size at most
$$
 3B\,2^{r+2i}. \tag{3}
$$
This list depends on the collection, without further reference to the random completion.

Fix an integer $s>2K$. If the total coordinate span modulo $W$ has dimension at least $2i+s$, then there are $s$ points from this list whose images modulo $P$ give independent lines. This follows by choosing a basis from the spanning family of one-dimensional images. Their joint span with the original collection in $A/W$ has dimension exactly $2i+s$.

We now count all possible witnesses, **without conditioning on maximality**. For each independent $i$-set form the list (3), take ordered $s$-tuples and retain only those of the required joint rank. By (1) the probability of containing the resulting span is at most $(2/M)^{2i+s}$. Maximality was used only to guarantee that every failure under consideration has such a witness. The total probability for any of the specified sets is at most
$$
 \begin{aligned}
 2^{Kn}\sum_{i=0}^{l-1}\frac{(Bq)^i}{i!}
 (3B\,2^{r+2i})^s(2/M)^{2i+s}
 &\le 2^{Kn}(6B)^s 2^{s(r-m)}
       \exp(4B\cdot4^s)\\
 &=2^{(K-s/2)n+o(n)} .
 \end{aligned} \tag{4}
$$
Here $q=M^2$, and summing the exponential series absorbs $4^{is}$. The bound tends to zero.

Off the two failure events each span has dimension at most $r+2(l-1)+s-1$ after restoring the seed. This is $(2K+o(1))n/\log_2 n$. $\square$

# Applying the estimate to binary summation equations

For each $b,c\in F^*$ let $\mathcal C$ be the affine zero set of $f_{b,c}$ in $F^2$. With $x$ fixed the polynomial in $y$ has coefficients
$$
 x^2+c^2,\qquad cx,\qquad c^2x^2+b.
$$
The first two cannot both vanish since $c\ne0$. Thus there are at most two points on each vertical line and, by symmetry, on each horizontal line. Substituting $y=x+z$ gives a monic quartic in $x$. We can take $B=4$ and $K=2$ since there are fewer than $q^2=2^{2n}$ coefficient pairs. Taking $s=5$ in (4) gives a probability bound $2^{-n/2+o(n)}$ for the second failure event.

For the first event, using the sharper total size $2q$ in (2) gives $2^{2n}8^l/l!$. Together the two estimates imply that outside an event of probability $o(1)$, simultaneously
$$
 \dim S_{b,c}(U)\le r+2l+2=(4+o(1))n/\log_2 n .
$$
In particular all these spans are proper subspaces of $U$ for all sufficiently large $n$. This step does not yet require $U\subset H$.

# Dependence on the coefficients

We now take $A=H$ and the particular seed $W$ of *Many*, Section 2. Let $t$ be the preceding field degree. In that construction the cap is $D=2^t$, $n=O(D^3\log D)$, and $r=\dim W=O(n^{24/25})=o(n/\log n)$. The seed contains $s_0V$ and $(s_0V)^2$, for the incidence space $V$ and a nonzero scalar $s_0$ with $1\notin s_0V$. Here $(s_0V)^2$ means the image under squaring. The choice of $s_0$ ensures retention of one prescribed singleton. We do not impose that condition for the other coefficient pairs.

For all $x,y\in U$ we have the identity of Boolean functions
$$
 \operatorname{Tr}(f_{b,c}(x,y)/c^2)
   =\operatorname{Tr}(x+y)+\operatorname{Tr}(b/c^2)
   =\operatorname{Tr}(b/c^2).
$$
Multiplication by $c^{-2}$ and trace are binary linear on field elements. This proves the assertion for trace one.

For trace zero use the affine obstruction of *Distinct*, Section 3. We record why it holds for every $b$ as well as every $c$ in the final field.

1. Solve $z^2+z=b/c^2$ in $F$ and take $a^2=cz$. Thus $a^4+ca^2=b$. Neither $a=0$ nor $a^2=c$ is possible, as each would give $b=0$. The auxiliary equation is
$$
 G=x^2+x(h^2+h)+a^2+ch^2=0 .
$$
The local proof of *Polynomial* and *Cube Root* needs just these nonsingularity conditions and a perfect field containing the coefficients. The local basis choices can be made over $F$. There is no requirement that $a$ or either coefficient belong to the preceding field.
2. The degree cap, radius, core lengths, padding, cycle and incidence kernel are fixed by $t$, independently of $a,b,c$. The $2^n$-power map fixes every table coefficient. The cyclic gap and graph estimates of *Cube Root* therefore apply to each table separately with the same $V$. This is a deterministic assertion for each pair, so no union bound over exceptional specializations is involved.
3. For any center $x_0,y_0\in U$, choose $h_*$ with $h_*^2+h_*=x_0+y_0$, possible since $U\subset H$. Restrict to
$$
 x=x_0+s_0u,\qquad h=h_*+s_0v,\qquad y=x+h^2+h,\qquad u,v\in V .
$$
The resulting pair belongs to $U^2$ by the seed inclusions. The conjugate cuts have the common center $(x_0,h_*)$ and are closed under squaring. Their symbols are the same scaled incidence rows as in *Distinct*, so the filtered intersection proof there excludes nonzero affine parameter consequences through cap $D$. This proof does not require the center to satisfy $G$. The input rows restrict to binary combinations of those of $G$ by $f_{b,c}=G^2+cG$.

Any nonzero affine form on the input bits is nonzero at some center. Its restricted form would then be a nonzero affine parameter consequence if it were derivable. Hence no such form, including the unit, follows through cap $D$.

## Why the span bound suffices

For the spaces satisfying the span conclusion and for each pair choose a nonzero binary functional on $U$ vanishing on $S_{b,c}(U)$. Applied to $x$ alone, it is a nonzero linear form on the input bits vanishing on every solution. In the Boolean function ring the ideal is precisely the functions vanishing on the solution set, by the point idempotents.

If the solution set is empty, the reduced basis is the unit. Otherwise, for any order every nonstandard variable is the leading monomial of a reduced basis row since its only proper divisor is the standard monomial one. Subtract from the linear form the rows for its nonstandard variables. This leaves only standard monomials, hence zero by independence modulo the ideal. The form is therefore a binary linear combination of the rows, even when their tails are nonlinear. The same equality holds after Boolean reduction. Obtaining the basis at cap $D$ would violate the affine obstruction. The argument applies in any binary coordinates since invertible linear substitutions preserve the degree filtration. Finally $n=O(D^3\log D)$ yields the claimed rate.

# Simultaneous selection and scope

For the fixed starting curve and prescribed singleton, *Many* and *Distinct* give a fraction $e^{-1}+o(1)$ of completions with the preceding properties. These include full product span, maximal free sum dimension, the prescribed singleton, $(e^{-1}+o(1))2^{n/2}$ singleton target coordinates for that curve and the Poisson histogram on its eligible coordinates. In particular $(1/(4e)+o(1))2^n$ rational target coordinates give exactly one unordered pair of distinct summands with rational lifts and no other zeros. Intersecting this event with the uniform span event still leaves a fraction $e^{-1}+o(1)$. No independence is needed.

The quotient $H/W$ has dimension $n-1-r$. Graphs of maps from a fixed $(m-r)$-space to a complementary $(m-1)$-space already supply $2^{(m-r)(m-1)}$ completions. Thus the number with all properties is at least $2^{n^2/4-O(n^{1.96})}$. The next step uses the same prescribed singleton and any such selected space. Each step is uniform over the preceding choices. $\square$

The span lemma is independent of the filtered-algebra construction. The degree application depends on the earlier manuscripts and awaits independent review. The result is on a rapidly growing subsequence of field degrees. It gives no general running-time lower bound or claim about the typical degree for an unrestricted random subspace. The leading constant four in the span estimate is an upper bound. Its optimality is not established.

# Reproducible checks

Run `verify_all.py` with Python 3.10 or newer alongside `verify_abundance.py` and compare with `all-checks.txt`. The checker uses the field of order 64 with polynomial modulus 0x43. It enumerates every nonzero coefficient pair and all 155 balanced subspaces of the trace kernel with zero seed.

The 3,969 pairs include 1,953 of trace zero. The checker evaluates the trace identity on every input pair in the trace kernel, giving 4,064,256 comparisons. It checks all three line counts, plane containment totals and the rank contribution beyond every maximal collection. The coordinate dimensions over all 615,195 combinations are as follows.

| Dimension | 0 | 1 | 2 | 3 |
|----------:|--:|--:|--:|--:|
| Count | 406185 | 52676 | 91785 | 64549 |

Full span occurs in this small field. The theorem only asserts a simultaneous proper-span bound asymptotically on selected spaces. A separate binary example checks six five-direction witnesses over a nonzero seed. Integer comparisons test the factorial estimate for seven field degrees from $2^{16}$ through $2^{1024}$, with the full factorial computed only at the first degree. These checks test the finite ingredients, not the asymptotic degree theorem.
