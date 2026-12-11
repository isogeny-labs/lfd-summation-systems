# Result and convention

**Theorem.** For every integer $D\ge 2$ there exist $F=\mathbb F_{2^n}$, a binary subspace $U\subset F$ of dimension $k$, and $b,c\in F^*$ such that the binary coordinates of
$$
 f(x,y)=(xy)^2+cxy+c^2(x+y)^2+b=0,\qquad x,y\in U
$$
have exactly one ordered zero and iterative solving degree greater than $D$. This holds even with $n=2k$ and maximal free sum dimension $d=k$. Optimizing the binary basis or monomial order has no effect.

Here $f$ is the binary third summation polynomial with fixed coordinate $c$. We count zeros of those equations. We do not impose rational point lifts, take unordered orbits, or add an equation deduced from the promise.

We work modulo the bit equations $z^2=z$. The cap-$D$ space is the least linear space containing the inputs and closed under multiplying members of square-free degree below $D$ by a bit. This permits cancellation and repeated reuse at the cap. The solving degree is the least such cap, starting at two, giving the reduced Gröbner basis of the point ideal. Indeed Boolean evaluation identifies the ring with a product of fields, so the ideal with the field equations included is precisely that point ideal. For every order its reduced basis consists of the individual bit equations $z_i-\epsilon_i$. An invertible affine change of bits preserves each degree space in both directions, and multiplication by an affine form is a combination of the allowed operations. Output basis changes just mix rows. This proves the invariance assertion.

Because $f$ is symmetric, the promise immediately implies $x=y$. Using that extra information reduces the problem to binary linear algebra, since $x^4+cx^2=b$ is affine in the bits. The result concerns deriving the bit equations from the inputs themselves. It gives no runtime lower bound for algorithms using the promise.

The same obstruction applies if the bit equations are explicit polynomial generators and each multiplication is charged by the ordinary degree of its input plus one. Reducing a derivation modulo those equations cannot increase degrees. Conversely any Boolean multiplication below cap can be implemented by an ordinary multiplication followed by reducing repeats, using monomial multiples of $z_i^2-z_i$ of degree at most the cap. We make no assertion about an algorithm that is allowed arbitrary high-degree operations at a different cost.

## Strategy

We first allow $2k<n$. We build a filtered vector space with multiplication up to cost $D$ in which the inputs vanish while no affine equation holds. The multiplication must still work when a linear combination drops in degree. For this reason we control the effect of taking a quotient by linear forms using a complex of relations.

* On a single infinite sequence of Frobenius shifts we use an ordinary elliptic function field. We enlarge the space of low-cost functions. A basis can then be chosen with finitely many local rules at any fixed cost. This is the main step.
* Local multiplication transfers to a long cycle. A second filtration makes the relevant part of multiplication just the addition of a new label far from the occupied sites.
* Relative trace constraints on the cycle have a complex with zero positive homology in this simpler model. This prevents the linear constraints from creating unexpected degree drops in the filtered space.
* Counting gives a unique zero. An extension argument then gives balanced examples.

All bounds on auxiliary sizes may depend arbitrarily on $D$. The proof is existential. The finite checks at the end illustrate parts of the argument. This manuscript has not been independently refereed or formally verified.

# Coordinates and the auxiliary curve

Take $n$ a square-free product of large odd primes. Use
$$
 U=\bigcap_{p\mid n}\ker\operatorname{Tr}_{F/\mathbb F_{2^{n/p}}}.
$$
After scalar extension to $F$, write $x_i=x^{2^i}$ for the linear forms on the bits of a full field element, with indices modulo $n$. These form a basis by the Moore matrix criterion, or by the root bound for a nonzero linearized polynomial of degree at most $2^{n-1}$. Their squares are $x_{i+1}$. The trace constraints are all line sums on the grid $\prod_{p\mid n}\mathbb Z/p$ obtained by Chinese remaindering the index. Indeed the exponents in a relative trace advance by $n/p$ and we take all conjugates. The common kernel is the tensor product of the zero-sum spaces, as seen by choosing bases adapted to each sum functional. Thus $k=\prod_{p\mid n}(p-1)$. We may require $2k<n$ and $k$ arbitrarily large with any lower bound on the primes, by divergence of the sum of prime reciprocals.

Pick $a\in U$ nonzero, put $b=a^4+ca^2$, and assume $c\ne 0,a^2$. We will have freedom to avoid finitely many exceptional polynomial conditions on $(a,c)$. Squaring preserves $U$ and $1\notin U$ since each trace length is odd. Hence $h\mapsto h^2+h$ permutes $U$. Use $x,h\in U$ as coordinates, setting $y=x+h^2+h$. Then
$$
 G=x^2+x(h^2+h)+a^2+ch^2,\qquad f=G^2+cG .
$$
Since the map $w\mapsto w^2+cw$ is binary linear on $F$, the input coordinates of $f$ are binary linear combinations of those of $G$. It suffices to obstruct the stronger system $G=0$. In conjugate coordinates its equations are
$$
 x_{i+1}+x_i(h_{i+1}+h_i)+a^{2^{i+1}}+c^{2^i}h_{i+1}=0.
$$

# Functions on the curve

For the local construction let $\kappa$ be the perfect closure of $\mathbb F_2(a,c)$ with $a,c$ indeterminates. Use $K=\kappa(E)$ for the function field of the smooth projective plane cubic $G=0$. In the affine chart the partials $h^2+h,x$ have no common zero on the curve. At infinity the points $P=[1:0:0],Q=[0:1:0]$ are smooth, by homogenization. This also gives geometric integrality by Bézout. We use the genus-one facts that a nonzero regular differential has no zeros and that a function whose pole divisor is bounded by a single rational point is constant.

Write $A$ for the functions regular outside $P,Q$, $H(f)$ for the maximum of zero and the pole orders there, and $L(B)=\{f\in A:H(f)\le B\}$. Set
$$
 \phi(f)=f^2,\quad K_r=\phi^r K,\quad
 \omega=\frac{dh}{h^2+h}=\frac{dx}{x},\quad \partial f=df/\omega.
$$
The differential is regular and nonvanishing by the plane cubic differential formula (on the affine part use the nonzero partial, and adjunction gives regularity at infinity). In particular $\partial x=x$ and $\partial h=h^2+h$ are linearly independent over $\kappa$, since $h$ has a pole at $Q$ and $x$ is regular there. The latter follows in the chart with homogeneous $h=1$, where the numerator of $x$ vanishes at $Q$ and the denominator has a simple zero. In the chart with homogeneous $x=1$ the coordinate at infinity vanishes to order two at $P$, since the line at infinity cuts out $2P+Q$. Consequently $x$ has height two and $h$ has height one. We have $\ker\partial=K_1$ since the constant field is perfect and $K$ has a separating parameter. Also $H(\partial f)\le H(f)+1$ on $A$.

## Two tools for separating functions

For a $\kappa$-space $W\subset A$ write $[W]_r=K_r W$ for its linear span in $K$. Call $W$ closed here if $A\cap\bigcap_r[W]_r=W$. The brackets decrease with $r$. This use of closedness concerns function spaces only.

**Lemma 1.** If $W$ is closed and $g_1,\ldots,g_e\in A$ are independent modulo $W$ over $\kappa$, they are independent modulo $[W]_r$ over $K_r$ for all sufficiently large $r$. Their addition to $W$ preserves closedness.

**Proof.** Any finite list independent over $\kappa$ in $K$ is independent over $K_r$ eventually. Choose a basis of its span with distinct orders at the rational point $P$ by elimination of leading Laurent terms. Those orders are distinct modulo $2^r$ for large $r$, so the lowest order in a dependence cannot cancel. Now take a nonzero vector in the span of the $g_i$. Some $K_s$-linear functional on $K$ kills $[W]_s$ and detects it. Collect finitely many such functionals, increasing $s$ as necessary, until their common kernel on that finite span is zero. Their output vectors stay independent over $K_r$ for large $r$ by applying the preceding observation to a basis of the scalar entries. This proves the first claim. Applying it with one additional independent vector proves closedness. $\square$

We use the Cartier operator $\mathcal C$ on differentials, with local rule
$$
 \mathcal C\left(\sum b_i z^i dz\right)=\sum b_{2i+1}^{1/2}z^i dz .
$$
Recall that it kills exact differentials, commutes with inverse Frobenius on scalar factors in the sense $\mathcal C(f^2\eta)=f\mathcal C\eta$, and fixes $dx/x$. These rules also follow by writing a differential as $(u^2+v^2 x)dx$ and taking $v\,dx$. In any separating parameter $z$, the same rule holds since $z=s^2+t^2x$ gives $\mathcal C(z\,dz)=dz$ and $\mathcal C(dz)=0$.

**Lemma 2 (compression).** Given $0\ne g\in A$ and a finite list $S\subset A$, there is a differential $\eta$, regular outside $P,Q$, such that for all sufficiently large $t$ the map
$$
 M_t(f)=\mathcal C^t(f\eta)/\omega
$$
takes $A$ to $A$, sends $g$ to $1$, and takes $S$ to constants. It is additive with $M_t(\phi^t(u)f)=u M_t(f)$ and
$$
 H(M_t(f))\le 1+2^{-t}(H(f)+C_\eta).
$$

**Proof.** Construct a differential $\eta_0$ with poles only at $P$, prescribed lower bounds on its vanishing orders at finitely many points away from $P$, and $\mathcal C^t\eta_0=\omega$ for all sufficiently large $t$. Start with $\omega$. Given $\xi=u\omega$ vanishing to order at least $l$ at each designated point, lift to $u^2\omega+dv$ with $v$ having poles only at $P$. Before adding $dv$ the orders are at least $2l$. Cancel the coefficient of order $2l$ there by prescribing the jets of $v$ through order $2l+1$, with lower terms zero. Riemann–Roch gives simultaneous jet interpolation by allowing a sufficiently large pole at $P$ (the kernel imposes the given jet divisor and the dimension difference is its degree). This works at closed points over the perfect field, with the jets taken over their residue fields. The orders are now at least $2l+1$, and Cartier returns $\xi$. Iterate from $l=0$.

Require enough zeros to make $\eta=\eta_0/g$ regular away from $P$ and $f\eta$ regular at $Q$ for every $f\in S$. Cartier preserves regularity, and its local rule bounds a pole of order $m$ after $t$ steps by $1+m/2^t$. For the finite list only a possible simple pole at $P$ remains eventually, so the quotients by $\omega$ are constant. The other assertions follow from the same rule. $\square$


# A local basis for bounded cost

A letter is a chosen function in $A$ of positive integer cost. At position $i\ge0$ it denotes its $2^i$-th power. A word is a commutative product of positioned letters. Its weight is total cost. A nonempty word starting at zero is called anchored. Translation by $i$ on expressions means applying $\phi^i$, including to coefficients. All spans and bases are over $\kappa$ unless marked otherwise.

**Proposition 3.** Through any fixed cost $D$ there are finitely many letters, including $x,h$ at cost one, and finitely many forbidden patterns up to translation, such that the following hold.

1. Words avoiding the patterns are called normal. They use at most one letter per site. Normal words of weight at most $j$ (including the unit) form a basis of a nested space $F_j\subset A$. Every word of weight at most $j$ belongs to $F_j$, for $0\le j\le D$.
2. Every such word has a normal expansion obtained by partitioning it at gaps into parts of bounded diameter, expanding each part separately and multiplying the expansions term by term. The outputs from each part stay within a bounded distance of that part. For any prescribed minimum separation one may ensure outputs of distinct parts are farther apart than that separation. All bounds are uniform in the positions, for fixed $D$ and separation.

Here "pattern" means a submultiset at specified relative positions. Unused degrees in the spaces allow extra functions beyond products of the original coordinates.

## Inductive assertions

Set $F_0=\kappa$ and $B_0=0$. We choose superadditive integer height bounds $B_j\ge 6$ for $j>0$, with letters of cost $j$ in $L(B_j)$ and $L(B_j)\subset F_j$. We maintain the following properties, with $E_j=\partial F_j$.

* $F_j,E_j$ are closed in the sense of Lemma 1. The derivatives of anchored normal words through weight $j$ form a basis of $E_j$. Every $v\in E_j$ has a lift $u\in F_j$ with $\partial u=v$ and $H(u)\le H(v)+C_j$. Constants $C_j$ are finite and may increase from line to line.
* For a fixed normal word of exact positive weight $j$, its coefficient is zero in every $K_r$-linear relation among the normal words through $j$, for all sufficiently large $r$ depending on the word. The same holds for its derivative among the anchored derivatives if it is anchored. This is a statement about each fixed word, with no uniformity over positions required.
* For all sufficiently large $r$, uniformly in the words, we have
$$
 [F_j]_r\cap K_1=\phi([F_j]_{r-1}).
 \tag{1}
$$

At weight zero these assertions follow from $\bigcap_r K_r=\kappa$, since the order of a nonconstant function at a pole cannot be divisible by every $2^r$.

The reason for the coefficient assertion is that a distant tail belongs to $K_r$ when its first position is at least $r$. Thus separating a fixed short prefix over $K_r$ lets us read off an entire tail. The derivative removes all words starting strictly to the right of zero. After handling the anchored words, (1) lets us take a square root and repeat. Closedness ensures that these operations can also recognize membership in the spaces when the allowed coefficients belong to arbitrarily deep subfields.

Given the first assertion of Proposition 3 through a weight, the second follows by a finite gap argument. Start with a threshold $T_0\ge1$. For each $T_i$, parts joined by gaps at most $T_i$ have diameter at most $D T_i$. Up to translation only finitely many such words occur. Their expansions use positions between the first site and a bounded offset $R_i$ from it, by uniqueness and translation. Take $T_{i+1}$ larger than $T_i+R_i$ plus the maximum forbidden diameter and the requested separation. Among $D$ successive intervals $(T_i,T_{i+1}]$ one is empty of consecutive gaps. Split at gaps above $T_i$. Outputs from distinct parts cannot contain a forbidden pattern across them, giving the assertion. The same argument works when only proper lower weights are available, provided the word has diameter greater than $D T_D$, since then every part has lower weight.

## Forming the groups at weight j

Assume the assertions through $j-1$. For a nonempty anchored normal prefix $P'$ of weight $p<j$, the derivative coefficient assertion at weight $p$ gives a $K_s$-linear map on $K$ killing all other anchored normal derivatives through $p$ and nonzero on $\partial P'$. Indeed the coefficient is well-defined on their $K_s$-span and one can extend linearly. Increase $s$ to exceed the last position of $P'$. We may arrange an additive map $N:K\to K$ with
$$
 N(\phi^s(u)v)=uN(v),\quad N(A)\subset A,\quad N(\partial P')=g\ne0
$$
and the same vanishings. Take the functional with values in $K_s$, apply $\phi^{-s}$, and clear denominators. This works because $A$ is finite over $\phi^s A$ by finite generation over the perfect field.

Choose a threshold $r_{P'}=s+t$ for this prefix and put $\Pi_{P'}=M_t N$. Use Lemma 2 for $g$ and the finite list of $N(\partial W)$ for all words $W$ of weight at most $j$ in the old letters at positions below $s$. In particular $\Pi_{P'}(\partial P')=1$. Require $r_{P'}$ to exceed the last site of $P'$ by more than every previous forbidden diameter and by at least one. Increase $t$ to ensure the following estimate as well.

If a word is split at $s$ and $r_{P'}$, write it as $W\phi^s(V)\phi^{r_{P'}}(T)$ using the three position ranges. Its derivative maps to
$$
 M_t\big(N(\partial W)V\big)\,T. \tag{2}
$$
For middle weight $\ell>0$ with $\ell<j$, $H(V)\le 2^{t-1} B_\ell$ by superadditivity. The first factor in (2) belongs to $L(B_\ell)\subset F_\ell$ by Lemma 2, since the other heights are fixed and $B_\ell\ge6$. For $\ell=0$ it is constant. If $W$ is normal of weight at most $p$, the expression is zero unless $W=P'$ (an unanchored $W$ has zero derivative). When $W=P'$ and $V=1$ the result is $T$.

Read an anchored candidate of weight $j$ in old letters from left to right. Stop at the first nonempty proper prefix $P'$ for which the next site is at least $r_{P'}$. Require all proper subwords to be normal. The prefixes reached before stopping form a finite tree, since the next site for a continuation is bounded and there are fewer than $j$ steps before the last letter. Thus we choose just finitely many maps and thresholds. The words accepted by this test, called separated words, are the disjoint groups
$$
 P'\,\phi^{r_{P'}}(T),\qquad T\text{ any normal word of exact weight }j-p .
 \tag{3}
$$
Only prefixes reachable without an earlier stop occur. The gap ensures that no proper subword crossing it violates the lower rules. All remaining candidates with normal proper subwords have bounded diameter, including any repeated site. We forbid them at weight $j$. Also include all translates of (3) as normal words. Single new letters of cost $j$ will be added later. In particular normality is hereditary.

## Separating derivatives of the groups

Consider the subspace
$$
 E^- = E_{j-1}+\sum_{P'}(\partial P')\,\phi^{r_{P'}}(F_{j-p}).
$$
When $j=1$ there are no groups, and the assertions below reduce to those for $E_0=0$. The terms with tail weight below $j-p$ belong to $E_{j-1}$ by lower product closure. Remove groups in **decreasing prefix weight**, breaking ties arbitrarily. For a group with prefix $P'$, set $m=j-p$ and $r=r_{P'}$. Its map $\Pi_{P'}$ takes the derivatives in its own group to their tails and takes $E_{j-1}$ and all still later groups to $F_{m-1}$.

To check the last assertion, cut at $s$ as in (2). With prefix weight greater than $p$ the remaining weight is at most $m-1$, so (2) works by lower product closure. With prefix weight at most $p$ only the prefix $P'$ can contribute. In a lower word the same remaining-weight bound then holds. In another group whose stopping prefix has weight at most $p$, starting with $P'$ is impossible. A strictly shorter stop would be internal to $P'$ and violate reachability, and a stop of equal weight would have to be that same group. This proves the assertion. It does not require the map to kill groups already removed.

The following consequences make explicit how cancellation is controlled.

1. Over $\kappa$, the derivatives in (3) are independent modulo $E_{j-1}$, by projecting successively and using the lower normal bases modulo $F_{m-1}$.
2. For a $K_R$-linear relation, $R$ at least all thresholds, projecting the first group shows its tail combination, with coefficients pulled back by $\phi^{-r}$, belongs to $[F_{m-1}]_{R-r}$. Thus the **undifferentiated** combination in that group belongs to $[F_{j-1}]_R$, by multiplying back by $P'$ after applying $\phi^r$. Its derivative belongs to $[E_{j-1}]_R$ for $R\ge1$. Replace it there and continue. For each specified tail of exact weight $m$, its coefficient must be zero for sufficiently large $R$ by the lower coefficient assertion. This gives derivative coefficient separation for every fixed word in (3).
3. $E^-$ is closed. For $v\in A$ belonging to $[E^-]_R$ for all large $R$, the first projection lies in $[F_m]_{R-r}$ for all such $R$, hence in $F_m$. Expand it and subtract from $v$ the group derivatives corresponding to its exact-weight-$m$ part. In any representation over $K_R$ the residual contribution from that group now has tail in $[F_{m-1}]_{R-r}$, hence can be absorbed by $[E_{j-1}]_R$ as in step 2. Continue down the groups. The final residual is in $E_{j-1}$ by closedness.
4. Each $v\in E^-$ has a lift $u$ with $\partial u=v$, of height at most $H(v)+C^-$, in the sum of $F_{j-1}$ and the span of the **anchored** words (3). To see the estimate, any additive map $\Pi$ with $\Pi(\phi^r(w)v)=w\Pi(v)$ and $\Pi(A)\subset A$ has $H(\Pi(v))\le 2^{-r}H(v)+O(1)$ on $A$. Take the powers from $0$ to $2^r-1$ of a uniformizer at $P$ as a $K_r$-basis, using $[K:K_r]=2^r$. The nonzero terms in the expansion of a given element in this basis have distinct orders modulo $2^r$, so each has order at least that of $v$. Pulling coefficients back and multiplying by the finitely many images gives the bound there. Repeat at $Q$. In step 3 subtract the derivative of $P'\phi^r(\Pi_{P'}v)$ using the **whole** projection, including its lower terms. These lower terms contribute only to $F_{j-1}$. This lift has height at most $H(v)+O(1)$, and the residual derivative satisfies the same estimate. Continue through the finitely many groups and use the lower lift assertion for $E_{j-1}$. We bound the height of the sum only.

## Choosing the new letters

Write $F_*=F_{j-1}, E_*=E_{j-1}$. Choose $B=B_j$ superadditively, at least six, larger than $C^-+2$ and $C_{j-1}+2$. Increase it to bound the heights of all anchored words in old letters of weight $j$ up to the diameter cutoff of the gap argument. Use the rules **before** any further deletions at this step. This is a finite requirement determined by the old letters and the groups.

We first select letters that together with their shifts and $F_*$ span $L(B)$ in the sense of containment. On the vector-space quotient $A/F_*$ the semilinear map $\phi$ is injective. Indeed, $\phi f\in F_*$ implies $f\in [F_*]_{R-1}$ for every large $R$ by (1), hence $f\in F_*$ by closedness. Consider the finite-dimensional subspace
$$
 V=(L(B)+F_*)/F_* .
$$
The kernel on $V$ of $\partial$ modulo $E_*$ equals $V\cap\phi V$. Indeed if $f\in L(B)$ has $\partial f\in E_*$, lift that derivative in $F_*$ at height at most $B+1+C_{j-1}$. Subtracting and taking a root gives a member of $L(B)$. The reverse inclusion is immediate.

Put $V_i=\{v\in V:\phi^l v\in V,\ 0\le l\le i\}$. This decreasing sequence ends at zero. Otherwise the stable subspace is mapped into itself and hence onto itself by injectivity and perfectness. A representative of any of its classes then belongs to $F_*+K_R$ for every $R$. Since $1\in F_*$ and $F_*$ is closed, that class is zero.

Choose a basis of $V/(V\cap\phi V)$ adapted to the images of the descending $V_i$, taking each representative in the deepest possible $V_i$. Lift these representatives to $L(B)$ as the new letters. Their derivatives form a basis of $(\partial L(B)+E_*)/E_*$. Their shifts span $V$ modulo $F_*$ in the ambient quotient. Indeed for $v\in V_i$ subtract a combination of selected representatives in $V_i$ to leave $\phi w$ with $w\in V$, necessarily $w\in V_{i+1}$. Iterate until zero. At $j=1$, $V_i$ is represented by $L(\lfloor B/2^i\rfloor)$ modulo constants. We can include $h,x$ in the adapted choice. Their heights are one and two, respectively, and no combination with nonzero $x$ coefficient can be made of height one by adding a square. The root of such a square would require just a single simple pole at $P$.

## A finite exchange of basis elements

Let $E_j=E^-+\partial L(B)$, closed by Lemma 1. Modulo $E_*$ the anchored group derivatives give a basis of $E^-/E_*$. Take the intersection of this space with $(\partial L(B)+E_*)/E_*$. It is finite-dimensional. Select pivot columns in its coordinates in the group basis, one for each dimension. Delete those finitely many anchored group words and all their translates from the normal list, forbidding them at weight $j$. Add the single new letters and all their translates. Modulo $E_*$ the remaining group derivatives and the new derivatives form a basis of $E_j/E_*$. All modifications involve finitely many patterns. No proper subword of a weight-$j$ word changes status.

Let $F_j$ be the span of the resulting normal words. Then $\partial F_j=E_j$, and the derivatives of anchored normal words form a basis. We already know $L(B)\subset F_j$ by the construction with $V$. In fact **all** deleted group words still belong to $F_j$. Represent a basis of the intersection by $\partial f$ with $f\in L(B)$, $\partial f\in E^-$. Use step 4 to lift to $u$ in $F_*$ plus anchored groups with $H(u)\le B+1+C^-$. Then $\sqrt{f-u}\in L(B)$, so $u\in F_j$ by shift stability. The coefficients of the anchored groups in these lifts have the chosen invertible pivot minor, since differentiation reads precisely those coordinates modulo $E_*$. Solving for the deleted words proves the claim. This is why the lift in step 4 must use no translated groups starting strictly after zero.

Every weight-$j$ word in old letters now belongs to $F_j$. For bounded diameter use $L(B)$ and translation. For larger diameter use the gap argument with the pre-exchange rules. Each output of weight $j$ is a translate of (3) and the exchange preserved all of them in the span. The only other words newly required are single letters. This proves product closure. The post-exchange rules now give the full gap assertion with possibly larger bounds.

## Relations and closedness after the exchange

The normal words are independent over $\kappa$. Differentiate a finite relation to remove the anchored coefficients, take a square root, and repeat until only the unit remains.

Consider a $K_R$-linear relation among anchored derivatives including the old ones. For all sufficiently large $R$ the coefficients on the new letters vanish. Here are the details. Temporarily change the new derivative basis modulo $E_*$ to an intersection basis as above and a complementary list independent modulo $E^-$. The latter coefficients vanish by Lemma 1. Express the intersection basis in the full pre-exchange group basis modulo $E_*$. Step 2 gives zero coefficients at the finitely many deleted columns for large $R$. Only the intersection vectors can contribute there, and their minor is invertible. Thus all new coefficients vanish, uniformly in the relation. Applying step 2 again gives derivative coefficient separation for any fixed retained weight-$j$ word. It also gives the uniform conclusion that the undifferentiated anchored combination in any such relation belongs to $[F_*]_R$.

For (1), take an element of $[F_j]_R\cap K_1$ and differentiate its representation. Its anchored contribution belongs to $[F_*]_R$ by the uniform conclusion. It is itself a square since the unanchored terms and the sum are squares. Its root belongs to $[F_*]_{R-1}$ by the lower case of (1). Unanchored terms pull back directly, proving (1) since the reverse inclusion follows by shifting. Likewise in a zero relation the coefficient at any fixed anchored top-weight word vanishes for large $R$ by derivative separation. Replacing the anchored part as above and taking a root preserves every remaining top-weight coefficient up to inverse Frobenius and translates its word one place left. A fixed word reaches the anchor in finitely many steps, proving coefficient separation for arbitrary shifts.

Every $v\in E_j$ has a lift of height at most $\max(H(v),B+1)+C^-$ in $F_j$. Subtract a derivative from $\partial L(B)$, apply step 4 and use the exchange result. This gives the required additive bound. Finally, for $f\in A\cap\bigcap_R[F_j]_R$, closedness of $E_j$ gives $\partial f\in E_j$. If $H(f)>B$ use this lift $u$ of $\partial f$. Then $\sqrt{f-u}$ has strictly smaller height and belongs to $A\cap\bigcap_R[F_j]_R$ by (1). Descend until height at most $B$, where membership has already been proved using $V$. Reversing the steps gives $f\in F_j$. This completes the induction and Proposition 3. $\square$


# Transferring multiplication to a long cycle

Fix the basis and rules through $D$. The gap assertion of Proposition 3 gives a constant $R$ bounding the input diameters of the parts, their output offsets, and all forbidden diameters. Increase $R$ if necessary. Choose one expansion table for the finitely many anchored words up to the input diameter bound. Translating a table entry by $i$ raises every coefficient to $2^i$. On the line we may use any valid separated partition from the gap argument, since multiplying the outputs gives a normal expression for the same function.

Only finitely many coefficients occur in the untranslated table. Each is a rational function of $a^{1/2^e},c^{1/2^e}$ for some finite $e$. There is a nonzero polynomial $J(a,c)$ over $\mathbb F_2$ whose nonvanishing permits specialization of all these coefficients, by raising denominators to a common power of two. The resulting coefficient ring, including all nonnegative Frobenius translates, maps into any perfect field with such values of $a,c$. All identities between expressions computed from the table on the line survive specialization, since the normal coordinates agree coefficient by coefficient before specialization. We require no independence of specialized rational functions.

For $a,c\in F$ with $J(a,c)\ne0$, use formal normal words on the $n$-cycle as a basis over $F$ through weight $D$, avoiding translates of the forbidden patterns modulo $n$. Filter this vector space $\mathcal B$ by weight. To expand any word of weight at most $D$, cut the cycle in an empty interval with clearance greater than $4R+4$ on either side, then expand on the line and wrap the output. Use absolute indices congruent to the site indices, starting the interval of length $n$ at a nonnegative index. Take $n$ sufficiently large in terms of $D,R$ so a cut with even $10R+10$ clearance is always possible. Translation by $n$ does not change the specialized coefficients. Any two admissible cuts give the same answer. Indeed no part crosses either empty interval, and the arcs between cuts can be expanded independently, with outputs separated across each cut. Within an arc all expansions agree by the line identities, after translating by multiples of $n$ if necessary.

Multiply normal words by expanding their union whenever their **input** weights sum to at most $D$. This is a commutative unital filtered multiplication, associative for triples within total cost $D$. Choose a cut with the larger clearance for the full input. The same cut works for any intermediate expansion since its letters move by at most $R$ from a part's start. On this common line associativity holds by the function-field identities. The same reasoning permits expanding a subword first. In particular, the letters $x_i,h_i$ square to the corresponding next letters and the conjugate equations of $G$ hold, including at the wrap. For equations involving adjacent indices choose a cut away from that pair.

## The filtration for multiplication by a letter

Use $A_j'$ for the weight-$j$ graded piece of $\mathcal B$. A normal word of exact weight $j$ has $j$ units at sites, counting a cost-$l$ letter as $l$ units there. For a large integer $L$ assign the penalty
$$
 e(W)=\sum_{\{\alpha,\beta\}}\max(0,1-\operatorname{dist}(\alpha,\beta)/L)
$$
over unordered pairs of distinct units using cyclic distance. On multiplication by a single $x_i$ or $h_i$ in the graded space, every output has penalty at least that of the original word. Equality occurs only for the unchanged word with an extra letter at distance at least $L$ from every old unit.

Indeed, if the union is normal this follows directly. Otherwise choose a partition from the gap argument. Parts away from the insertion were already normal by heredity. Only the part containing the insertion changes and it includes an old unit within $R$. For a term retaining total weight the changed units can be matched arbitrarily in that part with displacement at most $2R$. The inserted unit added at least $1-R/L$ to the penalty before expansion. The total possible loss from movement is at most $4R\binom D2/L$ by the Lipschitz bound. Choose $L>R$ making the difference positive. This proves the assertion.

Thus filtering by decreasing spaces spanned by words above each penalty threshold leaves, on the associated pieces, only insertion into free sites. Freeze all letters except isolated cost-one $x,h$ letters, where isolated means distance at least $L$ from every other unit. Insertion with equal penalty keeps precisely the frozen configuration. Conversely all choices of such isolated letters around a fixed frozen configuration are normal and of the same penalty. This follows from the forbidden diameter bound, and removing isolated letters cannot unfreeze a remaining letter. We therefore obtain a direct sum with nonnegative shifts in weight. In each summand there are two available labels per site, at most $D(2L-1)$ sites are absent around frozen positions, and products at cyclic distances below $L$ are zero. This description concerns the actions of the two types of letters, the only actions needed below.

# Exactness for the trace constraints

Let $\mathcal L$ be the span of the line sums on the original grid, separately for $x,h$, and let $l_1,\ldots,l_s$ be a basis. For a graded space $M$ acted on by these operators, consider at internal degree $j$ the complex in homological degree $v$
$$
 C_v=\bigoplus_{|\alpha|=v} M_{j-v}[\alpha],\qquad
 d(m[\alpha])=\sum_{i:\alpha_i>0} l_i m[\alpha-e_i].
$$
The indices are nonnegative integer vectors. This is the divided-power complex, independent of basis since the index factor is dual to the symmetric power of the dual of $\mathcal L$. Its differential squares to zero by commutativity and square-zero actions. For $M=A'$ the squares vanish since the filtered squares of $x_i,h_i$ have weight one. Homology in degree zero is the quotient by the cuts. All complexes are finite at fixed $j$. We repeatedly use the fact that vanishing of positive homology for an associated complex implies the same for the filtered complex. Subtract a lift of a boundary matching the first nonzero piece of a cycle and repeat along the finite filtration.

**A finite combinatorial fact.** Take $R$ sites, each with a copy of a label space and with all same-site products zero. Across sites multiplication is free and commutative with square-zero generators. For each label cut by its sum over the sites. If $R\ge D(D+1)/2$, the complex just defined has no positive homology through internal degree $D$.

Indeed, separate by the total number $t_i$ of copies of each label counting both occupied sites and the multi-index. Put $t=\sum t_i$. This gives the augmented simplicial cochain complex of placements of labels on distinct sites with at most $t_i$ uses of label $i$. A face of size $b$ is in homological degree $t-b$. We need reduced homology zero through dimension $t-2$ over the binary field.

Here is a proof by induction. For $t=1$ there is a vertex. For $t>1$ choose a label $i$ with positive capacity and cover by the $R$ closed stars of the corresponding vertices. This covers since a face missing that label leaves a free site. For an intersection of $s$ stars, $2\le s\le t$, each designated site can only be vacant or carry the designated label. Filter the augmented simplicial chains of this intersection by the number of occupied designated sites, retaining first the boundary that keeps that number unchanged. For an exact subset of $b$ occupied designated sites the resulting piece is the augmented chain complex on $R-s$ other sites shifted up by $b$. The remaining capacity for $i$ is $t_i-b-1$ if $b<s$, since the face must allow adding any one missing designated vertex. It is $t_i-b$ if $b=s$. Negative capacities mean the piece is absent. Other capacities are unchanged. The residual total is $t-b-1$ or $t-b$, respectively, strictly less than $t$, and $R-s\ge(t-1)t/2$. By induction the shifted pieces have zero reduced homology through $t-3$ (for residual total zero the sole augmented term is in shifted degree $b-1$). Thus each intersection has zero reduced homology through $t-3$, in particular through $t-s-1$. Each single star is contractible. The homological nerve bound now gives vanishing through $t-2$, since all intersections of up to $t$ stars are nonempty. Equivalently, in the ordinary cover double complex the intersection homology terms in positive degree and total degree at most $t-2$ vanish, and the degree-zero row through that range has the simplex boundary maps with all needed incoming faces. For $t=2$ connectedness follows directly from the nonempty pairwise intersections. The double complex computes the union because the covering sets containing each fixed face form a simplex on the indexing stars. This proves the fact.

**Lemma 4 (the separated sites).** Start with a cycle of length $n$ and a fixed number of labels at each site. Impose monomial relations killing every product at the same site or at cyclic distance at most $h_0$. Allow at most $B$ sites to be entirely absent. Cut by the line sums in each prime direction, for every label. Use a basis of the full space of line sums on the original grid, acting by zero at absent sites. For fixed $D,h_0,B$, if every prime is sufficiently large in terms of those three numbers, positive homology vanishes through $D$.

**Proof.** Process one prime at a time. In direction $p$ group sites into cells indexed by residue modulo $p$. Every previous direction acted within each cell. All earlier linear relations are homogeneous for the cell degrees. They are identical in cells with no deleted sites, up to canonical relabeling by the other grid coordinates. The new independent cuts are diagonal sums across cells, indexed by a basis of the label space on a single undeleted cell after the previous linear cuts. This follows by tensoring the coordinate spaces modulo the previous directions' all-ones vectors. A deleted cell merely receives the image of those same labels. All original monomial relations across cells are between cells at distance at most $h_0$ on the $p$-cycle. After the previous cuts there are still no defining relations between more distant cells.

Select at least $D(D+1)/2+2D$ undeleted cells at pairwise distance greater than $2h_0$. Greedy selection works for $p>B+(4h_0+1)(D(D+1)/2+2D)$. Filter the complex by the degree in cells outside the selected set, retaining first the differential that does not increase that degree. For each fixed outside multidegree, at most $D$ selected cells are near an occupied outside cell. Treat those as additional outside cells for this differential by a second filtration. The remaining selected cells are isolated. In this multidegree their algebras tensor freely with the rest because the defining relations are cell-homogeneous and none involves an isolated cell and another occupied cell. This assertion concerns only the fixed support, so relations involving a zero-degree cell cannot contribute.

In each isolated cell the label space is the full degree-one space, but higher degrees may be present. Filter once more, keeping first the differential that increases the number of occupied isolated cells. That differential adds only a first label at an empty cell. Cells of degree at least two are frozen. At least $D(D+1)/2$ remain available for the placement complex, including those already occupied by just one label. The combinatorial fact applies after subtracting the degrees of all frozen factors. The last filtration can be written as the nondecreasing excess of total isolated degree over number of occupied isolated cells. Exactness in positive homological degrees passes back through the finite filtrations by successively removing leading terms of cycles.

Finally the complex for all cuts is the total complex for successive groups of basis vectors. Computing homology in the previous directions first leaves only the row in homological degree zero, the algebra modulo those groups. At fixed internal degree this is a bounded double complex, so taking homology of that one row computes total homology. The argument just given handles the next group there. Induction proves the assertion. $\square$

Applying Lemma 4 to the penalty pieces with $h_0=L-1$ and $B=D(2L-1)$ proves vanishing in positive homological degrees for $M=A'$ through internal degree $D$. The shifts are internal only. The prime bound is independent of the number of prime factors and of the field parameters.

## Returning to the filtered space

Let $I_j=\sum_i l_i\mathcal B_{\le j-1}$ for $1\le j\le D$, with $I_0=0$. We claim
$$
 I_j\cap\mathcal B_{\le j-1}=I_{j-1}.
$$
Indeed, write an element on the left as $\sum_i l_i u_i$. The weight-$(j-1)$ symbols of the $u_i$ form a cycle in homological degree one at internal degree $j$. Thus they are a sum of boundaries. For a mixed index $e_i+e_m$, lift a boundary by putting $l_m w$ in slot $i$ and $l_i w$ in slot $m$, with $w$ a lift of weight at most $j-2$. The sum of products is zero. For $2e_i$ put $l_i w$ in slot $i$. The sum is $l_i^2 w\in I_{j-1}$, since the square of a line sum is another line sum and scalar coefficients square. Subtracting these lifts lowers the coefficient degrees, proving the claim. The reverse inclusion is automatic. This argument also covers $j=1$ where no boundaries are available.

Consequently $\mathcal B_{\le j}/I_j$ embeds in $\mathcal B_{\le D}/I_D$ for each $j$, and multiplication by weight-one letters is well defined between successive quotients. In weight at most one the only relations imposed are the original linear cuts. In particular the constant and a basis of the restricted $x,h$ coordinates are independent.

To see directly that this obstructs iterative closure, substitute into the quotient the linear forms representing the original binary bits in the conjugate coordinates, using any extensions from $U$ to the full field. Choices differing by cuts agree. Such full-field bit forms are idempotent under the square carry, by the inverse Moore transformation (equivalently they are trace functionals). Products through degree $D$ therefore respect Boolean reduction, by filtered associativity. This defines a linear evaluation of square-free polynomials through $D$ compatible with multiplication by a bit below $D$. The input rows evaluate to zero by the equations for $G$ and the linear change of variables. If a relation of smaller degree evaluates to zero in the largest quotient, it already evaluates to zero in its own degree by the embeddings just proved. Its next allowed multiple also evaluates to zero. Induction on derivations shows that the entire iterative closure maps to zero. No nonzero affine equation does.

# Obtaining a single zero

Choose the primes large enough for the construction, with $2k<n$ and $k$ arbitrarily large as above. Choose $a\in U$ nonzero avoiding the roots of a nonzero coefficient of $J$ viewed as a polynomial in $c$. For the choice $b=a^4+ca^2$, any additional zero must satisfy
$$
 (x+y)^2c^2+(xy+a^2)c+(xy+a^2)^2=0.
$$
Each unordered off-diagonal pair excludes at most two values, and each of the $2^k-1$ other diagonal pairs excludes at most one. These include $c=a^2$ from the zero pair. This excludes at most $2^{2k}-1$ candidates among the $2^n-1$ nonzero choices. There remain more than enough to avoid the bounded number of roots of $J(a,c)$. Then $(a,a)$ is the unique ordered zero and $b,c\ne0$. The evaluation just constructed excludes recovery at cap $D$.

The coordinates are compatible with rational points if desired. On the ordinary binary curve $v^2+uv=u^3+a_2u^2+b$ choose $a_2=a+b/a^2$. The point $(a,0)$ is rational, and its double has coordinate $a^2+b/a^2=c$ by the tangent formula. The model above still uses only the $S_3$ coordinate equations.

# Passage to balanced dimensions

Here we reproduce the extension argument to specify precisely which balanced cases the result covers. Write $P(U)$ for the binary span of products of two elements of $U$. The free sum dimension is
$$
 d=\dim_{\mathbb F_2}\left(c^2\{u^2:u\in U\}\cap
                  \{w^2+cw:w\in P(U)\}\right).
$$
A singleton in a subfield with a smaller subspace gives a lower bound for any singleton extension with the same coefficients and containing that subspace. Choose compatible bit bases and restrict all extra bits to zero. Derivations restrict step by step without raising degree, and all bit equations would restrict to the smaller system's bit equations.

The affine polynomial $f$ is geometrically irreducible. Indeed its projective closure in $\mathbb P^1\times\mathbb P^1$ is smooth. In the affine chart the partials are $cy,cx$, and the origin is excluded. In the chart $z=1/x$ the equation is $y^2+czy+c^2+c^2z^2y^2+bz^2=0$. At $z=0$ the derivative in $z$ is $c^2\ne0$. The other chart is symmetric and double infinity is absent. Distinct components would have to be disjoint. The intersection number of bidegrees $(a,b')$ and $(e,h)$ is $ah+b'e$, so this would force all components into a single ruling, impossible for bidegree $(2,2)$.

**Lemma 5.** In this lemma $a$ denotes a dimension. Fix any finite binary field $F_0$, any singleton subspace $U_0\subset F_0$ of dimension $a$, and its nonzero $b,c\in F_0$. For every sufficiently large $m$ divisible by $[F_0:\mathbb F_2]$ there exists an $m$-dimensional $U$ in $F=\mathbb F_{2^{2m}}$ containing $U_0$, with the same singleton, $d=m$, and $P(U)=F$.

**Proof.** Write $q=2^{2m}$ and let $H$ now denote the absolute trace-zero hyperplane in $F$. It contains $F_0$ because the extension degree is even. Choose $U$ uniformly among $m$-spaces in $H$ containing $U_0$. All asymptotic constants below may depend on the fixed seed. In $H/U_0$ a fixed $t$-space has containment probability
$$
 p_t=\prod_{j=0}^{t-1}\frac{2^{m-a}-2^j}{2^{2m-1-a}-2^j}
 =(2/\sqrt q)^t(1+o(1))
$$
for fixed $t$, by counting ordered independent lists.

**Forbidden lines and planes.** Each additional ordered zero $(x,y)\in H\times H$ forbids the subspace spanned by its two classes in $H/U_0$. The span cannot be zero. A one-dimensional span requires $x$, $y$ or $x+y$ to belong to $U_0$. Each such line in the affine plane meets the irreducible curve in at most four points, so there are $O(1)$ forbidden one-dimensional spans. Their total probability is $o(1)$. Merge duplicates among the remaining forbidden planes. Their number $N$ is at most $2q$, since every first coordinate has at most two partners. Let $Z$ count the forbidden planes in the random quotient space and put $\lambda=Np_2\le8+o(1)$.

**Counting dependent tuples.** For any fixed $j$, consider ordered lists of $j$ distinct forbidden planes. Each plane has one chosen representative pair on the curve. At a step, if the dimension of the accumulated span rises by two there are at most $2q$ choices. If it rises by one, one of $x,y,x+y$ is in the preimage of the previous span, a set of bounded size. Thus there are $O_j(1)$ choices by the same line intersection bound. If it rises by zero there are also $O_j(1)$ choices. For $s$ rises by two and $t$ rises by one with $t>0$, the total contribution after weighting by $p_{2s+t}$ is $O_j(q^{-t/2})$.

It remains to handle lists with no one-dimensional rise and at least one zero rise. At the first zero rise, the new representative has the form
$$
 (x,y)^T=h+\sum_{i=1}^l A_i(x_i,y_i)^T
$$
where $l$ earlier planes are independent, $h\in U_0\times U_0$, and the $A_i$ are binary two-by-two matrices. There are boundedly many patterns. If exactly one matrix is nonzero and it is invertible, the new plane is a duplicate and is excluded. With no nonzero matrix there is no plane. If some matrix has rank one, fix all other pairs. The new pair varies on a line, yielding at most four possible values on the curve. For each, a nonzero linear combination of the selected old pair is prescribed, leaving at most four choices for that pair.

Otherwise at least two matrices are invertible. Fix all but the associated two pairs $P,Q$. For fixed $Q$, the condition on $P$ intersects the original affine curve with an invertible affine image of it. Unless these coincide there are at most 16 choices by the plane Bézout bound for quartics. Coincidence is possible for at most one $Q$. Indeed two choices would give a nontrivial translation preserving the curve. Such a translation is impossible by comparing the degree-four coefficient and then the linear coefficients in $f$. The exceptional $Q$ allows at most $2q$ choices. Thus in all cases the first zero rise saves a factor $q$, giving $O_j(q^{s-1})$ lists with $s$ rises by two. Their weighted contribution is $o(1)$.

**Positive avoidance probability.** The preceding bounds also show that among all $N^j$ lists, those with repetition or deficient span number $O_j(q^{j-1})$. Therefore
$$
 \mathbb E\binom Zj=\lambda^j/j!+o(1)
$$
for every fixed $j$, using $p_{2j}/p_2^j\to1$. The inclusion-exclusion bounds through consecutive fixed odd and even orders sandwich the probability of zero. The exponential series converges uniformly for $0\le\lambda\le9$. Choosing a sufficiently large fixed truncation and then taking $m$ large proves $\Pr(Z=0)=e^{-\lambda}+o(1)$, bounded away from zero. The forbidden lines do not affect positivity.

**Full product span.** If a nonzero binary functional $\ell$ annihilates $P(U)$, then $U$ is totally isotropic for the nondegenerate form $\ell(xy)$. Expose an ordered basis extending $U_0$ one vector at a time. At current dimension $i$ the next vector would have to lie in an orthogonal complement of size $2^{2m-i}$ among $2^{2m-1}-2^i$ available choices. For $m\ge2$ the conditional probability is at most $\min(1,2^{2-i})$. The product over $i=a,\ldots,m-1$ is $2^{-m^2/2+O_a(m)}$. A union bound over fewer than $2^{2m}$ functionals shows failure probability $o(1)$.

Finally, writing $T(w)=w^2+cw$ and $C(u)=c^2u^2$, we have $T(F)=c^2 H$ since $T(cw)=c^2(w^2+w)$. Also $C(U)=c^2\{u^2:u\in U\}\subseteq c^2H$. Hence $d=m$. All required properties occur simultaneously with positive probability. $\square$

Applying Lemma 5 to the example constructed for each fixed $D$ gives a balanced singleton with $d=k$ whose iterative cap exceeds $D$. This proves the theorem. $\square$

# Reproducible checks and scope

The argument is asymptotic. The prime thresholds, exceptional polynomial and enlargement sizes in the proof are not evaluated numerically. The proof supplies no useful growth rate or typical-case estimate. It permits the parameters, including the curve, to vary with $D$. A question with one fixed curve over a prescribed small field or with prescribed factor-base spaces would require separate analysis.

## Finite checks

The accompanying script **check.py** uses arithmetic over binary fields.

* On the cubic with $a=1$, $c^2+c+1=0$ over $\mathbb F_4$, take the local parameter $z=x+1$ at $h=0$. Compute power series modulo $z^{4096}$ by iterating $h=x^{-1}(x^2+1+(x+c)h^2)$. The error order doubles at each iteration. Verify the curve equation, the summation identity at the resulting point and $\partial h=h^2+h$. For $L(6)$ take $1,h,\ldots,h^6$ and $x,xh,\ldots,xh^4$. These have the required heights and rank 12, the Riemann–Roch dimension. Choose six representatives beginning with $h,x$ complementary to the squares from $L(3)$. Their derivatives already have rank six modulo $z^{32}$. This implies independence over $K_5$ in this example, since coefficients in a relation can be normalized by dividing by one of smallest order and then reduce to constants modulo $z^{32}$. The six derivatives and their products by each of the six representatives at each shift 5 through 8 have rank 150.
* For every ordered positive capacity list of total $t=1,\ldots,4$, calculate augmented simplicial boundary ranks on $t(t+1)/2$ sites. All 15 lists pass. The code also builds the divided-power maps including repeated indices for two labels and exclusion radius one. For a 17-cycle missing sites 0 and 5 at internal degree four, term dimensions from degree zero upward are $8656,4752,1104,120,5$ and successive map ranks are $3763,989,115,5$. For the $5\times7$ grid missing sites 2 and 9 at internal degree two, the dimensions are $1988,1452,253$ and ranks are $1199,253$. Every positive homology dimension in these runs and lower degrees is zero. These small cases test the mechanism outside the conservative sufficient size bounds.

The script **extension.py** checks the trace-space construction at $n=3\cdot5\cdot7=105$. The intersection has dimension 48, the map $h\mapsto h^2+h$ has rank 48 on it, and products span the field. This checks the coordinates only. Separately, for $m=4$, $b=c=1$ and a one-dimensional seed generated by an element of $\mathbb F_4\setminus\mathbb F_2$, it enumerates all 1,395 extensions in the trace hyperplane. The counts containing zero through four forbidden planes are $687,514,168,24,2$. The first three binomial moments agree with the span-dimension calculation. Including forbidden lines, avoidance agrees with direct singleton testing in every case.

## A separate balanced witness

The **witness** directory gives an exactly checkable instance at $n=36,k=d=18$ with $c=1$, $b=408474349$ in the polynomial basis with modulus mask $68719476789$. See **basis.txt** there for the 18 binary basis vectors as integers, low bit first. Two independent counts, by fixing $x+y$ or fixing $x$ and solving the resulting affine systems, give only $x=y=13663428551$.

Starting with all input multiples by monomials of degree at most two, eliminate in descending degree at cap four. Append the bit multiples of a complement of the previously processed degree-at-most-three rows and repeat. The old leading columns persist by nesting, so rows with new leading columns give such a complement. The ranks in the given basis and in the reversed list of its cumulative sums agree.

| Round | Total rank | Through degree three | Through degree one |
|---:|---:|---:|---:|
| 0 | 22715 | 3149 | 0 |
| 1 | 52007 | 3293 | 0 |
| 2 | 55751 | 3437 | 0 |
| 3 | 59207 | 3437 | 0 |

The unchanged lower rank certifies closure by nesting. This witness alone gives a lower bound of five. The proof for arbitrary $D$ does not extrapolate from this witness.

## Context

For the distinctions between solving degree and last fall degree see Caminata and Gorla, [Solving degree, last fall degree, and related invariants](https://arxiv.org/abs/2112.05579). For the trace phenomenon see Kosters and Yeo, [Notes on summation polynomials](https://arxiv.org/abs/1503.08001). The [Isogeny Labs binary summation manuscript](https://github.com/isogeny-labs/lfd-summation-systems/blob/main/paper/binary-lfd.tex) provides context for the last fall degree question and the zero-target inverse examples. The argument here uses the nonzero-target singleton hypotheses explicitly.
