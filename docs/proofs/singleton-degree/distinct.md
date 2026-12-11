# Positive density with distinct summands

Fix an ordinary binary curve
$$
 E:\quad Y^2+xY=x^3+A_2 x^2+b,\qquad b\ne0
$$
over a finite field. In extensions $F=\mathbb F_q$, with $q=2^n$, $n=2m$, $M=2^m$, use the absolute trace $\operatorname{Tr}$ and $H=\ker\operatorname{Tr}$. For a balanced binary $m$-space $U\subset H$ and nonzero $c\in F$, the equations are the binary coordinates of
$$
 f_c(x,y)=x^2y^2+cxy+c^2(x+y)^2+b=0,\qquad x,y\in U.
$$
Count target coordinates, each just once irrespective of sign. Define
$$
 \mathcal T=\{c\in F^*:\operatorname{Tr}(b/c^2)=0,\quad
                  \operatorname{Tr}(c+A_2)=0\}.
$$

**Theorem.** On the nested tower of *Many*, at each sufficiently late step there are at least $2^{n^2/4-O(n^{1.96})}$ balanced spaces containing the preceding space such that
$$
 (1/(4e)+o(1))q
$$
nonzero target coordinates admit exactly one unordered pair of distinct summand coordinates and no further zeros, with rational lifts on $E(F)$ giving the target. Each such system has iterative degree
$$
 \Omega\!\left((n/\log n)^{1/3}\right)
$$
for obtaining a reduced Boolean Gröbner basis, for every binary basis and monomial order.

More generally $|\mathcal T|=q/4+O(M)$. On each selected space the empirical distribution over $\mathcal T$ of the number of unordered zeros converges in total variation to $\operatorname{Pois}(1)$. In particular, for each fixed $j\ge0$, the number of eligible coordinates with exactly $j$ unordered off-diagonal pairs and no diagonal zeros is
$$
 \left(\frac{1}{4e\,j!}+o(1)\right)q .
$$
The same degree bound holds for every such system at fixed $j$, including refutation for $j=0$. In fact it holds for all but $O(q/n)$ coordinates in $\mathcal T$ irrespective of the number of pairs. The selected spaces may also retain the prescribed singleton and other properties of *Many*.

The degree measure allows binary linear combinations and repeated multiplication of relations below a cap by bits with square-free reduction. The defining ideal includes the Boolean field equations. Obtaining a reduced basis means deriving its rows after Boolean reduction. A single off-diagonal unordered pair gives two ordered solutions. We do not add a choice of ordering, a uniqueness promise, or extra point equations to the system.

# Eligibility and rational points

Dividing the equation by $c^2$ and taking trace gives
$$
 \operatorname{Tr}(b/c^2)=\operatorname{Tr}(x+y)=0
$$
for any solution in $U$. Conversely the first trace condition ensures existence in $F$ of $a$ with $a^4+ca^2=b$ by solving the Artin–Schreier equation for $a^2/c$. Such an $a$ need not lie in $U$. For $c\ne0$ the criterion for rational lift is $\operatorname{Tr}(c+A_2+b/c^2)=0$, by dividing the curve equation by $c^2$. Hence all nonzero rational target coordinates admitting a solution must lie in $\mathcal T$.

For $c\in\mathcal T$, all solution pairs lift. For example when $x\ne0$,
$$
 b/x^2=y^2+c^2+(cy/x)^2+cy/x .
$$
Thus $\operatorname{Tr}(x+A_2+b/x^2)=\operatorname{Tr}(c+A_2)=0$. Use symmetry for $y$. The coordinate zero always lifts to $(0,\sqrt b)$.

We also check compatibility of signs. For rational points $P=(x,Y)$ and $Q=(y,Z)$ with $x\ne y$, the two addition coordinates $x(P+Q),x(P-Q)$ have sum $xy/(x+y)^2$ and product $(x^2y^2+b)/(x+y)^2$. Indeed the chord slopes are $(Y+Z)/(x+y)$ and $(Y+Z+y)/(x+y)$, and the output coordinate is the square of the slope plus the slope plus $x+y+A_2$. Substituting the two curve equations gives the displayed sum and product. Hence their monic quadratic is $f_c(x,y)/(x+y)^2$ in $c$, including a possible repeated root when $xy=0$. Taking opposite signs on both summands gives the opposite target. Diagonal solutions give the doubling coordinate $a^2+b/a^2$.

Write $\eta=\sqrt b$ and $\chi(z)=(-1)^{\operatorname{Tr}(z)}$. Then
$$
 4|\mathcal T|=\sum_{c\ne0}(1+\chi(\eta/c))(1+\chi(A_2)\chi(c))
             =q+O(M).
$$
The individual nontrivial character sums equal $-1$ before constant factors. The mixed sum has absolute value at most $2M$ by the Kloosterman bound, equivalently Hasse–Weil on the genus-one cover $z^2+z=c+\eta/c$.

# Translation above arbitrary input pairs

## Common data from the earlier construction

We use the seed, local algebra and exactness statements of *Many*, Section 2, *Cube Root*, Sections 2–5, and *Base*, Section 6.1. For clarity, $t$ denotes the preceding field degree. Put
$$
 D=2^t,\quad h_0=40+7(t+1),\quad
 w=2t\lceil8h_0/(2t)\rceil,\quad Q=2^{128}D,\quad
 n=w(Q^3+Q^2+Q+1).
$$
Then $n=O(D^3\log D)$. The preceding space lies in a seed $W\subset H$ of dimension $r=O(n^{24/25})$. This seed contains $sV$ and $(sV)^2$ for a nonzero scalar $s$ and the binary incidence space $V$ of *Many*. Here squares denote the image under squaring. We have $1\notin sV$. Fix any balanced completion $W\subset U\subset H$.

Take **any** $c\ne0$ satisfying the first trace condition, and choose a field root $a$ as above. For variables $x,h$ set
$$
 y=x+h^2+h,\qquad G=x^2+x(h^2+h)+a^2+ch^2 .
$$
As Boolean coordinate identities, $f_c=G^2+cG$. The construction of *Many* uses a separate local table over $F$ for each such $a,c$. Its validity uses $a\ne0$, $a^2\ne c$ and the field period dividing $n$, all automatic. The incidence space and degree cap are independent of this choice.

Choose any $x_0,y_0\in U$. Since $x_0+y_0\in H$, choose $h_*$ with $h_*^2+h_*=x_0+y_0$. Use the affine family
$$
 x=x_0+su,\qquad h=h_*+sv,\qquad
 y=y_0+su+sv+s^2v^2,\qquad u,v\in V. \tag{1}
$$
Both input coordinates lie in $U$ and the family includes $(x_0,y_0)$ at $(0,0)$. If $(x_0,y_0)$ is a zero one may use $h_*=(x_0y_0+a^2+c(x_0+y_0))/c$, giving $G=0$ at that point. The argument below imposes no such requirement.

## Checking the filtered intersection

We give the translation check because absence of an actual zero matters for refutation. Work over $F$ in the filtered algebra $\mathcal B_{\le D}$ of the earlier construction. It contains coordinate letters $x_i,h_i$ for the conjugates at $i$ modulo $n$. Their squares advance one position. Multiplication is associative through total input weight $D$ and the conjugate equations of $G$ vanish. These identities are established **before** introducing the affine cuts.

Let $L$ be the space of linear cuts defining $V$ in full-field conjugate coordinates, obtained by taking the offset copies of the incidence kernel. For $\gamma\in L$ use the rows
$$
 \sum_i\gamma_i s^{-2^i}(x_i+x_0^{2^i}),\qquad
 \sum_i\gamma_i s^{-2^i}(h_i+h_*^{2^i}). \tag{2}
$$
The row space projects injectively onto its linear parts, since all affine forms vanish on the coordinate tuple of the common center. This checks a linear identity in the weight-one space of formal letters. It does not evaluate the entire algebra at the center. Squaring each row gives another row, by Frobenius stability of $L$, the cyclic carry, and the $n$-periodicity of the translated constants. Equivalently the cuts in bit coordinates are generated by binary affine equations for (1) in $x,h$.

The weight-one symbols are identical to those in *Many*. The diagonal rescaling by the $s^{-2^i}$ preserves all forbidden products. Hence positive homology vanishes for the divided-power complex of the symbols through internal degree $D$, by the same penalty filtration and neighboring-conflict lemma. Write $\ell_i$ for a basis of the affine row span and put
$$
 I_j=\sum_i\ell_i\mathcal B_{\le j-1},\qquad I_0=0.
$$
For $1\le j\le D$,
$$
 I_j\cap\mathcal B_{\le j-1}=I_{j-1}.
$$
Indeed in a sum dropping below weight $j$, the weight-$(j-1)$ coefficient symbols form a first cycle. Lift its boundary expression. Each mixed boundary cancels by commutativity. Each repeated-index boundary leaves $\ell_i^2$ times a coefficient of weight at most $j-2$, in $I_{j-1}$ by square closure. After subtracting the lifted boundaries the coefficients have weight at most $j-2$. For $j=1$ the symbols are already independent. This proves the intersection claim.

Consequently the lower-weight quotients inject into $\mathcal B_{\le D}/I_D$. The parameter bits are represented by affine extensions from (1) in the conjugate coordinates of $x,h$. They are idempotent by square carry and binary constants. Together with the unit they are independent modulo $I_1$, by the affine parametrization of the common zero space of the cuts alone. Multiplication by a bit between successive quotients is well defined, and evaluation of Boolean products through degree $D$ respects reduction. The binary rows of $G$ vanish under this evaluation, as do those of $f_c$ by $f_c=G^2+cG$ and binary linearity of field squaring. A degree drop is reusable since the quotient in the lower degree embeds in the final one. Thus no nonzero affine parameter polynomial, including the unit, can be derived through cap $D$.

Finally, any nonzero affine polynomial in the input bits is nonzero at some $(x_0,y_0)\in U^2$. Restrict a putative derivation to (1) at that center. A bit becomes an affine form, so its multiplication can be simulated by linear combinations and allowed bit multiples without increasing degree. The final affine parameter polynomial is nonzero at $(0,0)$. We have proved the following stronger conclusion.

**Affine obstruction.** For every such $U$ and every $c\ne0$ with $\operatorname{Tr}(b/c^2)=0$, no nonzero affine bit relation follows through cap $D$.

The restriction on $c$ is essential. When that trace equals one, the trace of $f_c/c^2$ on $U^2$ gives the unit by a binary combination of the input rows.

# From affine relations to reduced bases

Let $S\subseteq\mathbb F_2^n$ be the ordered solution set in the $2m=n$ input bits. The Boolean quotient is the ring of functions on the binary cube. The ideal generated by the equations consists of all functions vanishing on $S$, by the point idempotents. For $S=\varnothing$ the reduced basis is the unit. For $S\ne\varnothing$ fix any monomial order and take the reduced Gröbner basis including Boolean field equations, with rows interpreted modulo those equations.

Every variable that is not standard is the leading monomial of a basis element, since its only proper divisor is the standard monomial one. Its tail is a sum of standard monomials. Any affine relation in the ideal is a binary linear combination of these basis rows. Indeed subtract the rows for all its nonstandard variables. The remainder is supported on standard monomials only and belongs to the ideal, so vanishes. This argument does not assume the order respects degree.

Whenever the solution set has proper affine hull, a nonzero affine relation exists. Obtaining the reduced basis through cap $D$ would then contradict the affine obstruction, even if some of the tails were nonlinear. In particular every system with at most $n$ ordered zeros requires degree greater than $D$, including empty systems. The conclusion is invariant under invertible binary coordinate changes since these preserve the degree filtration and affine dimension.

Each fixed $(x,y)\in U^2$ supplies at most two coordinates $c$ since $f_c(x,y)$ is a polynomial of degree at most two in $c$ and never identically zero. In fact the simultaneous vanishing of $xy$ and $(x+y)^2$ would force $x=y=0$ and leave $b\ne0$. Therefore the total number of ordered zeros summed over all targets is at most $2M^2=2q$. At most $2q/(n+1)$ targets can have full affine hull. This proves the claimed degree estimate outside $O(q/n)$ exceptions for **every** completion under consideration.

# The histogram across coordinates

The following argument also reduces the number of potential degree exceptions on the selected spaces. Take $U$ uniformly from all balanced completions of $W$ in $H$. Write
$$
 \varepsilon=2^{r-m},\qquad L=|\mathcal T|.
$$
Let $X_c$ count unordered pairs of solution coordinates, including a diagonal pair once. Remove temporarily the targets with any solution in $W^2$. There are at most $2^{2r+1}$ by the same polynomial count, a fraction $O(\varepsilon^2)$ of $\mathcal T$.

**One and two counts with empty seed solution sets.** For each remaining coordinate the law of $X_c$ is within $O(\varepsilon)$ in total variation of $\operatorname{Pois}(1)$. For two distinct remaining coordinates the joint law is within $O(\varepsilon)$ of the product of two such laws.

To verify the change from *Many*, Section 3, the diagonal root required for the genus-one trace count is available in $F$ by eligibility. The rational function $(xy+a^2+c(x+y))/c$ still witnesses equal traces on the curve. Thus the number of ordered pairs in $H^2$ is $q/2+O(M)$, whether or not a diagonal root lies in $W$. In the quotient $H/W$ there are now no rank-zero pairs at all. The line count remains at most $12\cdot 2^r$ per coordinate. The repeated-plane count remains $O(2^{2r})$, since equality under an affine binary change of variables would force the same $xy$ coefficient and hence the same target, followed by identity or swap. Selecting one representative per plane across both colors still costs $O(\varepsilon)$ in mismatch probability and gives means $1+O(\varepsilon)$.

The direct-sum inversion of *Many* then applies without change. In particular its proof of the bound for one dependent extension uses only the line count, absence of nontrivial translation symmetry, and merger of repeated planes. A combination of zero matrices plus a seed translation cannot represent a plane here either. The omitted rank-zero pair in the singleton version made no contribution to those estimates. With no pair omitted, the counts now represent **all** unordered solutions. This proves the assertions uniformly in the coordinates.

Define
$$
 P_j(U)=L^{-1}\#\{c\in\mathcal T:X_c=j\},\qquad \pi_j=e^{-1}/j!.
$$
For any subset $J$ of the nonnegative integers let $P_J,\pi_J$ denote the corresponding masses. We have
$$
 |\mathbb E P_J-\pi_J|=O(\varepsilon),\qquad
 \operatorname{Var}(P_J)=O(\varepsilon).
$$
Indeed the single-coordinate estimate controls the expectation. In the double covariance sum the diagonal costs at most $1/L$, the removed coordinates cost $O(\varepsilon^2)$, and the remaining terms are $O(\varepsilon)$ by the two-coordinate estimate. All constants are uniform in $J$.

For $0\le j\le m$ this gives $\mathbb E|P_j-\pi_j|=O(\sqrt\varepsilon)$. The Poisson mass above $m$ is at most $1/(m+1)!$ by the binomial moment of order $m+1$, hence $O(\varepsilon)$. Taking $J=\{m+1,m+2,\ldots\}$ gives $\mathbb E P_J=O(\varepsilon)$. By summation and Markov's inequality, outside a set of completions of probability $O(1/n)$,
$$
 d_{\rm TV}(P,\pi)\le n^2\sqrt\varepsilon,\qquad
 P_{\{j>m\}}\le n\varepsilon .
$$
Both bounds tend to zero since $r=O(n^{24/25})=o(n)$. Only the latter tail can have more than $n$ ordered zeros. Thus on the selected spaces at most
$$
 Ln\varepsilon\le 2^{n/2+O(n^{24/25})}
$$
eligible targets can escape the degree argument.

At most $M$ target coordinates have a diagonal zero in $U^2$ by the formula $c=a^2+b/a^2$ for $a\ne0$. Removing them changes frequencies by $O(1/M)$. Hence the same limiting histogram holds with no diagonal zeros required, proving the simultaneous fixed-$j$ statements. For $j\ge1$ the eligibility calculation also excludes any further rational target coordinates outside $\mathcal T$ with such a decomposition.

# Selecting the spaces and scope

By *Many* a fraction $e^{-1}+o(1)$ of the completions meets its prescribed singleton, simultaneous diagonal-target estimates and full product requirements. Intersecting with the event above leaves that same asymptotic fraction. The number of completions is at least $2^{(m-r)(m-1)}$ by counting graphs in $H/W$. This yields $2^{n^2/4-O(n^{1.96})}$ choices as claimed. The construction continues with any selected space as the next seed and the same prescribed singleton. Finally $n=O(D^3\log D)$ gives the degree rate. $\square$

The result relies on the unreviewed filtered-algebra and incidence arguments of the preceding manuscripts. It concerns a nested subsequence and a specified family of balanced spaces. The probability in the histogram is empirical over eligible coordinates within one selected space. The degree bound is for deriving a reduced basis of the stated system. It does not give a running-time lower bound or cover additional symmetry-breaking equations.

# Reproducible checks

Run `verify_distinct.py` with Python 3.10 or newer alongside `verify_abundance.py` and compare with `distinct-checks.txt`. The degree-eight examples use binary polynomial basis modulus 0x11b and the seed spanned by the bit pattern 2. All 1,395 completions in the trace kernel are enumerated in each example. The last two columns count pairs of a completion and an eligible target, first with no solutions and then with exactly one unordered off-diagonal solution and no other zero.

| $b$ | $A_2$ | Eligible | Empty | One distinct pair |
|----:|------:|---------:|------:|------------------:|
| 20 | 0 | 63 | 26492 | 29462 |
| 1 | 32 | 56 | 25920 | 25193 |

The checker compares the lifted coordinates with the two chord signs, including pairs with a zero coordinate. It verifies the strong-equation identity above all input centers for 127 first-trace targets in each example. It cross-checks total pair counts by ranks modulo the seed. Separately, for every nonempty subset of the three-bit cube and two orders it computes standard monomials by evaluation and checks that all affine relations are in the span of the reduced rows with variable leading terms. The finite tests check these identities, not the degree bound or the limiting histogram.
