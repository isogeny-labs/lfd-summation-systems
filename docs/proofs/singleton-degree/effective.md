# Statement

Let $D\ge2$. Use the iterative cap in *Unbounded iterative solving degree for singleton binary summation systems* (the base manuscript). An input is the vector of binary coordinates of
$$
 (xy)^2+cxy+c^2(x+y)^2+b=0,\qquad x,y\in U\subset\mathbb F_{2^n},\quad bc\ne0.
$$
A singleton has one ordered zero. The cap permits linear combinations and bit multiples of relations of square-free degree strictly below the cap, repeatedly. We give a total recursive bound $N(D)$ for the extension degree of a balanced singleton of cap greater than $D$, with full product span and maximal free sum dimension. The construction uses a search for a finite table independent of the ambient field degree. Once that table has been found, all the size rules below are explicit. The search time has no practical estimate. We make no claim of an elementary bound in $D$.

The inputs from the base manuscript are Proposition 3 for termination of the table search, the separated-site complex and lifting of linear constraints in Section 6, and the elementary geometry of Section 8. We give the finite verification argument and replace the asymptotic balancing argument by inequalities.

# A finite table independent of field degree

Use the perfect closure of $\mathbb F_2(a,c)$ and formal symbols of positive weights at most $D$, including two distinct symbols $x,h$ of weight one. A word is a multiset of symbols at integer sites, of total weight at most $D$. An empty word is the unit. Allow a finite translation-invariant forbidden list specified by patterns starting at zero, of diameter at most $R\ge1$. All singleton words must be normal, and all same-site pairs within budget forbidden. A word is normal if no translated forbidden multiset occurs in it.

Set $G=4R+1$. A component ends at every consecutive gap larger than $G$. List **all** nonempty single-component inputs starting at zero through weight $D$. Their last site is at most $(D-1)G$. A table assigns each a finite linear combination of normal words with no greater weight, supported in $[0,\mathrm{last}+R]$. Normal inputs must be fixed. Use coefficients in $\mathbb F_2(a^{1/2^e},c^{1/2^e})$ for one integer $e\ge0$. Define $E$ on the half-line by taking products of the component entries translated to their actual first positions, squaring coefficients once per position shifted. Extend linearly. Different component outputs stay more than $G-R>R$ apart, so every output is normal.

Test the following finite identities.

1. Require $E(x_0^2)=x_1$, $E(h_0^2)=h_1$ and
$$
 E\big(x_1+x_0(h_1+h_0)+a^2+c h_1\big)=0.
$$
2. For every input $W$ anchored at zero through weight $D$ with diameter at most $(D-1)(G+R)$ and every submultiset $V$ of $W$, require
$$
 E(E(V)(W\setminus V))=E(W).
$$
Here the product on the left is ordinary multiset concatenation before applying $E$. Test the empty case by $E(1)=1$.

These are polynomial identity tests after clearing denominators. The second test implies the identity at all positions and diameters. Translation acts on identities by Frobenius. For a longer input there is a gap greater than $G+R$. Split there. The input and $V$ both factor across that gap. The left output of $E(V)$ reaches at most $R$ beyond the last original site on its side, and the right output never moves left of the first original site on its side. Even after restoring $W\setminus V$ the gap exceeds $G$. Thus both sides of the identity factor, and induction on the number of letters applies. This proves associativity and compatibility with all subword expansions through total cost $D$.

Enumerate the finite data by increasing bit length, breaking ties lexicographically, skipping invalid descriptions. For definiteness use lists encoded by a length followed by entries, integers $t\ge0$ encoded by $t$ ones and a zero, polynomials by lists of exponent pairs with coefficients in $\mathbb F_2$, and fractions by numerator and nonzero denominator. Encode $R,e$, the weight list (first two entries $x,h$), the forbidden list, and the table as a list of input-output pairs. Words are lists of (position, symbol index) and outputs are lists of (word, fraction). Use indices starting at zero and require exactly one entry per required input. Enumeration, parsing and testing each candidate terminate. The first passing table determines $R,e$ and $J$, the product of all table denominators raised to $2^e$ as functions of $a,c$. Thus $J\in\mathbb F_2[a,c]$ is nonzero, including $J=1$ if appropriate.

**Termination.** Proposition 3 of the base manuscript provides the finite alphabet and patterns. Its gap assertion bounds the right overshoot of the expansion of every word by a uniform integer, and no output starts to the left by translation on the half-line. Increase $R$ to cover this overshoot and the forbidden diameters. Now define $G$ and use the true expansions for that finite input list. The actual expansion of any input factors across gaps exceeding $G$ by normality and independence. All subword identities therefore follow from equality in the function field and uniqueness of the expansions. A finite common $e$ exists for this finite list. This proves termination without having to recognize closed infinite-dimensional function spaces algorithmically.

# From the table to a seed

Put
$$
 S=(D-1)G+R,\quad L=1+S(1+4\tbinom D2),\quad B=D(2L-1),
$$
$$
 P=B+(4L-3)\left(D(D+1)/2+2D\right).
$$
Starting at the first prime strictly above $\max(P,2)$, multiply successive primes into $n_0$ and their predecessors into $k_0$, both initially one. Stop once
$$
 n_0> 4D(G+2R+2),\qquad 2k_0<n_0,\qquad 2^{k_0}>1+\deg J .
$$
Use total degree, with constants of degree zero. The loop terminates by divergence of the sum of reciprocal primes. No primality oracle is needed.

The table works on the cycle of length $n_0$ after specialization wherever $J\ne0$. Indeed every word has a gap longer than $4(G+2R+2)$. Cut at its midpoint. Component products are independent of any such cut as the parts cannot cross the cut and translates by $n_0$ fix coefficients. The same cut works for the subword identity since the restored inputs still have an empty interval of clearance greater than $G$ on either side. This proves truncated associativity on the cycle.

When an $x$ or $h$ is inserted into a previously normal word, only the new component can change. Its input and output sites lie in one interval of length at most $S$ measured by endpoint difference. If the input becomes nonnormal, it has an old unit in this component and hence within $S$ of the insertion. At unchanged total weight match the affected units arbitrarily. For the pair penalty $\max(0,1-\mathrm{distance}/L)$, the net increase is at least
$$
 1-S/L-2S\tbinom D2/L>0 .
$$
If the word stays normal, equality of penalties means insertion at distance at least $L$ from every old unit. The associated pieces thus have at most $B$ absent sites and exclusion radius $L-1$. Lemma 4 of the base manuscript applies by the choice of $P$. Its lifting argument embeds each filtered quotient at smaller weight into the cap quotient, so an iterated degree drop cannot introduce a new affine consequence. The trace subspace has dimension $k_0$.

Choose $a\ne0$ there avoiding the roots of one nonzero coefficient of $J$ as a polynomial in $c$. At least $2^{n_0}-2^{2k_0}$ nonzero values of $c$ remain after excluding all additional zeros with $b=a^4+ca^2$, by the unordered-pair count in Section 7 of the base manuscript. This exceeds $\deg J$. We can therefore avoid the remaining specializations. This gives the required seed. The choices can all be made by finite search.

# Explicit balancing

Let a seed over degree $n_0$ have binary dimension $a$ (here $a$ denotes a dimension only). Put
$$
 m=n_0\left\lceil (256a+32768)/n_0\right\rceil,
 \qquad M=2^m,\quad q=M^2.
$$
We prove that an extension of dimension $m$ in the field of order $q$ preserves the singleton and can have full product span. In fact the proof works for any multiple $m\ge256a+32768$ of $n_0$.

Use the trace hyperplane $H$ and seed $U_0$ of Lemma 5 in the base manuscript. The seed field lies in $H$ by the even extension degree. For a random $m$-space in $H$ containing $U_0$, the containment probability of a fixed $r$-space in $H/U_0$ is
$$
 p_r=(2/M)^r\prod_{i=0}^{r-1}\frac{1-2^{i+a}/M}{1-2^{i+a+1}/M^2}.
$$
For $r\le126$ the product lies between $1-2^{r+a}/M$ and one, by multiplying the lower bounds on the individual factors. Each new zero forbids the span of its two classes modulo the seed. At most $12\cdot 2^a$ lines occur because fixing $x$, $y$ or $x+y$ leaves at most four points by irreducibility of the quartic. Merge repeated planes and write $N$ for the number of distinct planes, $N\le2q$ since each first coordinate has at most two partners. Let $Z$ count forbidden planes contained in the random quotient space and put $\lambda=4N/q\le8$.

**Moment bound.** For $1\le j\le63$ define
$$
 A_j=2^{2a+4j+6},\qquad C_j=2^{(2a+4j+16)(j+2)} .
$$
Then
$$
 \left|\mathbb E\binom Zj-\lambda^j/j!\right|\le C_j/M.
$$

Fix one representative pair for each plane. For a list of $j$ planes tally the increments $2,1,0$ in the dimension of the accumulated span. A two-increment step has at most $2q$ choices. A one-increment step has at most $12\cdot 2^{a+2j}$ choices by the line bound applied to the preimage of the previous span. A zero-increment step has at most $2^{2a+4j}$ choices. Hence any prescribed pattern with $s$ increments of two and $t$ increments of one has at most $A_j^j q^s$ lists, even allowing repetitions.

For independent lists the total ordered contribution differs from $N^j(4/q)^j$ by at most
$$
 8^j 2^{2j+a}/M+ 3^j A_j^j 4^j/q .
$$
Indeed the number omitted from $N^j$ is at most $3^j A_j^j q^{j-1}$, and the product estimate controls $p_{2j}$. For $t\ge1$ the weighted contribution is at most $3^j A_j^j 4^j/M$, using $p_{2s+t}\le(2/M)^{2s+t}$.

For a deficient list of distinct planes with $t=0$ we save one factor $q$ at the first zero step. If $l$ independent planes precede that step then the new pair must equal a shift in $U_0\times U_0$ plus a sum of binary two-by-two matrix images of the earlier pairs. There are at most $2^{2a+4l}$ patterns. A single invertible matrix with every other matrix zero repeats a plane. With all matrices zero there is no plane. If any matrix has rank one, fixing the other $l-1$ pairs leaves at most 16 choices for its input by two line intersections. Otherwise select two invertible matrices and fix the remaining $l-2$ pairs. For each value of the second selected pair, the first lies on two quartics, giving at most 16 possibilities unless they coincide. Coincidence occurs for at most one second pair since a nonzero translation cannot preserve the quartic (compare its linear coefficients after translation). Even the exceptional case contributes at most $2q$ choices. Thus there are at most $17(2q)^{l-1}$ choices per pattern, including the determination of the new pair. With all later steps this gives at most $A_j^{j+1}q^{s-1}$ lists for a specified increment sequence. Their total weighted contribution is at most $3^j A_j^{j+1}4^j/q$.

Adding these bounds and dividing by $j!$ proves the moment estimate. Indeed even replacing $q$ by $M$ in the error denominators and omitting $j!$ leaves numerator at most $C_j$.

**Positive probability.** Odd Bonferroni truncation at 63 now gives
$$
 \Pr(Z=0)\ge e^{-8}-8^{64}/64!-63 C_{63}/M.
$$
The Taylor remainder is bounded using $|d^{64}e^{-x}/dx^{64}|\le1$ on $[0,8]$. We have $e^{-8}>2^{-12}$ since $e<11/4$ and $(11/4)^8<4096$. Both errors are below $2^{-20}$ by the chosen $m$. Forbidden lines cost at most $24\cdot2^a/M<2^{-20}$.

For failure of full product span, a nonzero functional annihilating all products makes the space totally isotropic for its nondegenerate product pairing. At dimension $i$ the conditional chance to extend such an isotropic list by one vector is at most $2^{2-i}$ by the orthogonal complement count. Even counting all $q$ functionals the bound is
$$
 2^{2m+2(m-a)-(m-a)(m+a-1)/2}<2^{-20}.
$$
Here $m-a\ge m/2$ and $m\ge32768$. The probability left is positive. Full product span and containment in $H$ give maximal free sum dimension, as $w\mapsto w^2+cw$ has image $c^2H$. Restricting the extra variables to zero transfers every cap obstruction from the seed.

# Resulting recurrence

Use the table search and prime loop above at input $D$. With $a=k_0$ the output is
$$
 \boxed{N(D)=2n_0\left\lceil\frac{256 k_0+32768}{n_0}\right\rceil.}
$$
In particular $N(D)<258n_0+65536$. If monotonicity is wanted, take the maximum over inputs from 2 to $D$. These bounds concern the existence of one instance. They do not assert hardness in all fields beyond the bound. An actual instance is recoverable by finite enumeration in the specified degrees. The potentially dominant cost of finding the table is left unbounded by any elementary function in this analysis.

# Review of the inputs and finite checks

The table argument uses the following points of the base manuscript. This is an internal audit, without independent peer review.

1. **Separation.** In Section 4.2 the first cutoff $s$ must exceed the last position of the selected prefix. A word ending its initial segment before $s$ at total weight at most the selected weight is annihilated by the derivative functional unless it matches the prefix. If it matches, any strictly earlier stopping rule would already have fired inside the selected prefix. For heavier segments the whole remainder has lower cost. This explains the decreasing order of prefix weights. Reversing the order would lose this argument.
2. **Height and termination.** A projection divided by a Frobenius shift bounds the height of the entire projected function. The lift in Section 4.3 uses the entire projection, so no termwise bound is required. The lower part of a tail contributes to the previous cost, and a full tail starts to the right of the selected prefix. Thus the lift has no shifted top-cost group starting after site zero. This is exactly the property needed by the pivot exchange. The bounded-height square-root argument terminates because a stable class in the finite filtration would belong to every deep-field span of the previous space, contradicting its closedness. Height alone would not prove this.
3. **Trace cuts.** The penalty pieces freeze every nonisolated letter, so newly inserted isolated letters cannot change which other letters are frozen. When processing one prime, previous relations are homogeneous within the cells of the new direction. Of the selected cells at most $D$ are close to occupied outside cells, and at most $D$ more have degree at least two. The remaining count is at least $D(D+1)/2$. In the placement proof, the case of a proper nonempty subset of designated vertices is included with residual capacity $t_i-b-1$. Finally the repeated-index boundary produces a square of a cut, which is a lower-cost cut because squaring permutes the original lines. Thus the homological calculation applies to the iterative convention.

The standard-library script **verify_effective.py** checks the constants in all 63 moment estimates by testing the positive terms at $a=0$ and comparing their exponent slopes to the slope of $C_j$. It also checks 832 exact containment probabilities. At $D=2$ it verifies a concrete table with $R=1$ and 25 entries. Same-site pairs are forbidden. Squares shift to the next site and the mixed pair expands by the curve equation. There are 112 subword tests counting indexed choices of repeated letters. Dropping the constant $a^2$ fails the input identity as expected. This script checks examples and inequalities. It does not run the unrestricted enumeration for general $D$.
