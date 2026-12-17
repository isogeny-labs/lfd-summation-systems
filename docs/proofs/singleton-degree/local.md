# An exponential radius

For the auxiliary elliptic cubic in the quantitative supplement, a local reduction table through cost $D\ge2$ exists with radius
$$
 R=4M_D,\qquad M_0=2^{20}D^3,\qquad M_i=2^{32}M_{i-1}.
$$
In particular $R=\exp(O(D))$. This note replaces Sections 3–4 of the quantitative supplement, using its Section 2 tools and the qualitative basis construction of Base, Section 4. The proof works over the chosen finite coefficient field. It addresses the local part of the field-size estimate.

## What changes

A long prefix can contain many cheap letters. A projection chosen to separate that prefix at a single depth can be disturbed by one expensive letter just before the cutoff. We separate it modulo several spaces at different depths. A letter of high cost leaves few units before it. If it is late enough, that short initial segment already belongs to the kernel of the projection. Otherwise we know an earlier bound on its position. A second change groups input factors according to actual forbidden patterns in their expansions.

Keep the notation $F_i,E_i=\partial F_i,[W]_u=K_u W,\phi f=f^2$ of the quantitative supplement. Retain all three inductive assertions in its Section 3 with the new $M_i$. At stage $j$ use
$$
 M=M_{j-1},\qquad X=2^{14}M,\qquad Y=32X,\qquad B_j=2^Y.
$$
In particular $100Y\le M_j$. Weight zero uses $B_0=0$. The old letters of weight $i$ have heights bounded by $2^{M_i}$ and number at most $2^{M_i+1}$. The bounds $B_i$ are superadditive.

A word of cost $p$ has a sorted list of unit positions $z_1,\ldots,z_p$, repeating the position of a letter of cost $b$ exactly $b$ times. Write $z_{p+1}=z_p$. For a nondecreasing list $u_0,\ldots,u_p$ put
$$
 \mathcal F(\mathbf u)=\sum_{b=0}^p [F_b]_{u_b},\qquad
 \mathcal E(\mathbf u)=\sum_{b=0}^p [E_b]_{u_b}.
$$
We impose two additional assertions at every cost $p$.

1. When $u_0\ge M_p$, the square roots of $\mathcal F(\mathbf u)\cap K_1$ lie in $\mathcal F(\mathbf u-\mathbf1)$.
2. For any specified normal word of exact weight $p>0$, suppose
$$
 u_b\ge z_{b+1}+M_p\quad(0\le b\le p).
 \tag{1}
$$
Then its coefficient vanishes in every zero relation among normal words of weights $b$ with coefficients in $K_{u_b}$. For an anchored word the same holds among anchored derivatives.

The ordinary assertion at one depth follows on taking $u_b$ constant. At zero the first assertion follows directly from $[F_0]_{u_0}=K_{u_0}$. We prove the additional assertions at the end of each step. Their construction at $j$ uses only earlier costs.

## Separating a prefix with several depths

Take a normal anchored prefix $P'$ of weight $p<j$ ending at $z=z_p\le X$. Set $u_b=z_{b+1}+M_p$, $s=u_p$. There is an additive map $N$ inverse-Frobenius linear at depth $s$, taking $A$ to $A$, with
$$
 N(\partial P')\ne0,\qquad H(N(f))\le 2^{10 M_p}+2^{-s}H(f).
 \tag{2}
$$
It kills $[E_b]_{u_b}$ for all $b<p$ and the derivatives of all other normal anchored words through weight $p$.

To see this, first bound the number of words of exact cost $b\ge1$ on sites below $s$. We have $s\le 2X$ and $\log_2(2X)\le 16+32D+\log_2 M_0\le M_0/(4D)$. Each composition $i_1+\cdots+i_l=b$ gives at most $s^l2^{l+\sum M_{i_a}}$ choices. Since $\sum M_{i_a}\le M_b$ and there are at most $2^b$ compositions, the count is at most $2^{3M_b}$. The same estimate works for sites through $X$. In applying it to a group count at step $j$, sum only over costs $b<j$, giving at most $2^{4M}$ groups.

Start with the identity map and process $b=1,\ldots,p$. At stage $b$ extend the previous output vector to depth $u_b$ by applying the Cartier coordinates of Section 2 of the quantitative supplement componentwise, at the difference from the previous depth (initially zero). At difference zero use the identity. This is injective on the previous outputs and transports $K_{u_b}$-linear combinations to ordinary $K$-linear combinations. On this vector space use all the residual determinant tests of that section to annihilate the columns of derivatives of anchored words of exact weight $b$. At the last stage omit $P'$. It suffices to use words below site $u_b$. After removing letters there or later the derivative is a $K_{u_b}$-multiple of a lower derivative and is already killed because earlier depths are no larger. The joint kernel is precisely the sum of the previous kernel and the $K_{u_b}$-span of the columns added at this step. Indeed the previous kernel is stable over $K_{u_b}$, and the determinants test membership in the transported span. Assertion 2 at cost $p$ shows that some final coordinate detects $\partial P'$.

Here are height details of the vector operations. If the preceding height bound per coordinate is $2^{10M_{b-1}}+2^{-u_{b-1}}H(f)$, the added Cartier coordinates cost at most three beyond the constant and replace the last term by $2^{-u_b}H(f)$. At the first step start directly with $3+2^{-u_1}H(f)$. On the listed derivatives the scaled input term is at most $D\,2^{M_b}+1$. The determinant has at most $2^{3M_b}$ fixed columns and one variable column. Thus the new constant is bounded by
$$
 (2^{3M_b}+1)(2^{10M_{b-1}}+4+D\,2^{M_b})\le2^{10M_b}.
$$
This gives (2), regardless of the number of component coordinates.

## Stopping radii

For $0\le b<p$ set $h_b=\min(j-1,j-b)$ and put
$$
 Z=\max_{0\le b<p}(z_{b+1}+M_{h_b}),\qquad
 r_{P'}=128M_p+\max_{0\le b<p}(z_{b+1}+128 M_{h_b}).
 \tag{3}
$$
The threshold exceeds $s$. Read from the left and stop at the first prefix for which the next position is at least this threshold. All reachable thresholds are below $X$. In fact, define
$$
 A_l=128\sum_{i=1}^{l}\big(M_i+M_{\min(j-1,j-i+1)}\big),\qquad A_0=0.
$$
Inductively $z_{b+1}\le A_b$ within a reachable prefix. To verify the next threshold, $A_p-A_b$ contains both $128M_p$ and $128M_{h_b}$. Thus $r_{P'}\le A_p$ and the unit positions appended on a continuation obey the bound, including repetitions. The two geometric sums give $A_{j-1}<X$.

Every proper subword crossing a stopping gap is normal if both sides are normal. For a potentially forbidden pattern crossing it, let $b$ be the number of prefix units strictly before its first site. It starts at $z_{b+1}$ and its cost is at most $h_b$ by properness and omission of those $b$ units. Its diameter exceeds $M_{h_b}$ by (3). This is impossible by the old forbidden bounds. Thus the separated groups and bounded new forbidden list in Base, Section 4.2 apply. Their new forbidden diameters before exchange are at most $X$.

To compress $N$ at this radius, consider any word $W$ through weight $j$ in old letters below $s$. If one of its letters lies at $y$ with $b<p$ units strictly before it and $y\ge u_b$, write its derivative as the derivative of the earlier part times a scalar in $K_{u_b}$. For $b=0$ this derivative is zero since $y\ge M_p>0$. For $b>0$ the earlier part is in $F_b$ by old product closure. Thus $N(\partial W)=0$. In every other case, a letter of cost $h$ with $b<p$ units before it has
$$
 y+M_h\le z_{b+1}+M_p+M_{h_b}\le Z+M_p .
$$
When $b\ge p$, its cost is at most $j-p$ and $y<s=z_p+M_p$, so the same bound follows from the term $b=p-1$ in $Z$. This also covers repeated sites, using the number strictly before the site. Consequently all $N(\partial W)$ have height bounded by $2^v$ for
$$
 v=16M_p+Z-z_p,
$$
by (2) and $H(\partial W)\le 1+D\,2^{Z+M_p}$ in the surviving case.

The compression depth $r_{P'}-s$ is at least $2v+10$. Indeed at an index attaining $Z$ we have $Z-z_p\le M_{h_b}$, and (3) gives $r_{P'}-s\ge127M_p+(Z-z_p)+127M_{h_b}$. Apply the compression lemma of the quantitative supplement to the finite list and $g=N(\partial P')$. The resulting $\Pi$ has height at most $2+2^{-r_{P'}}H(f)$ on $f$ and sends the list to constants with the designated entry sent to one. For a middle word of positive cost $\ell<j$ the old bound $2^{r_{P'}-s-1}B_\ell$ before compression again gives final height at most $2+B_\ell/2\le B_\ell$ for the compressed factor. All projection requirements therefore hold.


# Finishing the induction

## A merge argument for product closure

The quantitative estimates prior to the exchange, including the lift of height $H(f)+2^{2X}$ supported through $q+6X$ for $H(f)\le2^q$, now follow as in Section 3 of the quantitative supplement. In the cumulative height estimate replace the count $2^{3DM}$ by $2^{4M}$, still giving
$$
 2^{4M}(2^{X+2M}+2^{X+1}+1)+2^M <2^{2X}.
$$
For lower products and their expansions the bound $D\,2^{q+4X+M}$ is unchanged. In particular the proof needs no factor $D$ in $X$.

We replace the one large gap argument at the start of Section 4 there. Start with an input of exact weight $j$ in old letters, each letter in its own part. For each proper part of cost $i<j$, its expansion by induction lies between its first site and its last plus $3M_i$. This follows from the old support estimate applied after translation, using the height bound $D\,2^{z+M_i}$ relative to the first site for relative last position $z$. The empty output term poses no constraint.

If the separate expansions have no product of terms containing a forbidden pattern under the pre-exchange rules, their product is already a linear combination of pre-exchange normal words. Otherwise choose one such pattern and merge precisely the parts meeting it. At least two parts meet it because each part is normal after expansion. When their total input cost is $b<j$, the pattern has diameter at most $M_b$. At total cost $j$ it has diameter at most $X$. Costs here always count the original factors even when a reduction has lowered weight.

For any proper part of cost $i$ formed this way the original input diameter is at most $2M_i$. Indeed the child intervals extended to the right by their respective $3M_l$ each meet the pattern interval, so the diameter of their union is bounded by the pattern diameter plus the sum of the extended lengths. The latter sum is at most $5\sum_l M_l\le 10M_{i-1}$, using the child costs with multiplicity and at least two children. For justification, a geometric sequence with ratio $2^{32}$ maximizes this sum at the cost split $i-1,1$ by merging until two remain and moving mass to the larger. This proves the induction. If the merge uses the full input, the original diameter is at most $X+10M\le2X$. The anchored input then has height at most $D\,2^{2X+M}\le B_j$. Use the bounded part in this case. Otherwise the strict reduction of the part count gives termination. This verifies product closure once the bounded part and deleted words are included, without summing the largest possible gap $D$ times.

## Exchange and single-depth estimates

Use the remainder of Section 4 of the quantitative supplement with $Y=32X$. For precision, the chain on bounded-height classes still ends by $Y+M$ and the shifts spanning the bounded part end by $3Y$. The pre-exchange lifts of the finitely many intersection derivatives have support through $Y+1+6X\le2Y$ and height at most $2^Y+1+2^{2X}$. Thus the pivot replacements end by $4Y$. The merge argument gives product closure and the exchange gives derivative independence as in Base.

At depth $3Y$ the old-letter spanning columns for the pre-exchange derivative space have height at most $2^{3Y}2^{2M}$. The determinant test there therefore has height at most $2^{4Y}+2^{q-3Y}$ on functions of height $2^q$ or less. Exactly the single-depth argument in the quantitative supplement yields membership at depth $q+10Y$ for derivatives and vanishing of all new-letter coefficients in anchored derivative relations at depth $10Y$. It also yields the lift bound $\max(H(v),B_j+1)+2^{2X}$ with positions at most $q+6Y$ when $H(v)\le2^q$. Single-depth square-root descent then gives ordinary membership at $q+20Y$ and support through $q+7Y$ for functions. The only numerical comparisons used here are $Y\ge 16X$, $100Y\le M_j$ and the previously proved pre-exchange estimates. These arguments require only single-depth separation at lower weights. We give the strengthened relation argument next.

## Passing several depths through the projections

Call a word with its coefficient in $K_{u_b}$ a weight-$b$ term. Assume $u_0\ge M_j$ and the depths are nondecreasing. Consider a zero relation among anchored derivatives through cost $j$ with these coefficients. All new-letter coefficients vanish by the single-depth assertion at depth $u_0$, since all coefficient fields are contained in $K_{u_0}$. We can work directly with the retained pre-exchange groups. There is no need to convert lower terms to the deepest field.

Write $p$ for the current prefix cost, $r$ for its threshold and $m=j-p$. Process the groups in decreasing order of prefix cost as in Base. For $b<j$ we have
$$
 \Pi([E_b]_{u_b})\subseteq
 \begin{cases}
  0 & b<p,\\
  [F_{b-p}]_{u_b-r} & b\ge p .
 \end{cases}
$$
This follows from the same three-range calculation as for ordinary triangularity. An initial segment of cost below $p$ is killed, a matching segment uses $p$ units, and a heavier one leaves fewer. Lower terms that have been expressed with still deeper coefficients also obey this inclusion.

Let $C$ denote the combination of current tails with coefficients pulled back by $\phi^{-r}$. The other still unprocessed groups contribute only at tail costs through $m-1$ over $K_{u_j-r}$. Thus
$$
 C\in\sum_{d=0}^{m-1}[F_d]_{u_{p+d}-r}.
 \tag{4}
$$
Indeed the term $d=m-1$ includes the contributions with the deeper coefficients. Multiplying this representation back by the prefix after applying $\phi^r$ puts the undifferentiated group combination into $\sum_{b<j}[F_b]_{u_b}$ by lower product closure. Its derivative can be absorbed into the lower part of the relation, because all $u_b\ge1$. This proves (4) successively and shows that the entire undifferentiated anchored sum belongs to the lower space with those same depths.

If one specified anchored weight-$j$ word satisfies (1), the relation (4) in its group has the required lower-depth profile for its tail. Indeed the $(d+1)$-st unit of the tail is at $z_{p+d+1}-r$, with the last-position convention for $d=m$. The depth at $d$ is $u_{p+d}-r$ and $M_j\ge M_m$. The lower assertion therefore forces its coefficient to vanish. The other groups removed earlier have modified only lower terms.

Now let an element of $\mathcal F(\mathbf u)$ be a square. Differentiating gives exactly an anchored relation as above. Its undifferentiated anchored sum belongs to the lower space and is a square because every remaining term is a square. Apply the first additional assertion at cost $j-1$ to this sum. The unanchored part pulls back directly, shifting by one site and reducing depths by one. This proves the first additional assertion at cost $j$.

For a zero relation involving a specified unanchored word beginning at $i$, do the same operation $i$ times. The anchored replacements each time use only lower costs and retain the prescribed coefficient fields after decrementing depths. All unit positions of the target word decrease by one with the depths. Hence (1) continues to hold, including $u_0\ge M_j$ up to the last test. The anchored assertion just proved applies. This establishes both strengthened assertions without a circular appeal to them at the current cost.

Finally a word ending at $z$ through weight $D$ has height at most $D\,2^{z+M_D}$. Its normal expansion ends by $z+3M_D$ by the support assertion. Normality is hereditary and compatible with translation, so no output moves left of the first site. The finite-table argument in Effective gives the stated radius. $\square$

# Scope and checks

The accompanying **verify_local.py** checks the integer budgets for caps 2 through 128 and 167,481 threshold computations through cap nine. The latter include repeated positions, neighboring positions, intermediate gaps and positions just short of a stop. These are finite arithmetic checks. The multidepth vector-space and exchange arguments are written proofs awaiting independent review.

This result alone does not give a logarithmic lower bound on solving degree. The separate trace construction in the quantitative supplement uses a product of distinct primes with logarithm of order $D\log D$. Reducing the local radius removes only one of the two losses.
