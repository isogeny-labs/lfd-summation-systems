# Growth theorem

**Theorem.** Fix nonzero $b,c$ in a finite binary field. In a nested tower of finite extensions there are nested binary spaces $U$ of dimension $n/2$ in $\mathbb F_{2^n}$ such that the coordinate equations
$$
 (xy)^2+cxy+c^2(x+y)^2+b=0,\qquad x,y\in U
$$
have the same unique ordered zero and iterative Boolean solving degree
$$
 \Omega\!\left(\frac{\log n}{\log\log n}\right).
$$
The spaces can have full product span and maximal free sum dimension. One may prescribe a diagonal root $a$ in the algebraic closure subject to $a^4+ca^2=b$ and $c^2a^2\ne b$. These are the necessary and sufficient conditions in the fixed-coefficient note. In particular the coefficients, and even a point target of coordinate $c$ after a fixed initial extension, can remain fixed.

Here a degree cap allows arbitrary binary linear combinations and repeated bit multiples of relations of square-free degree strictly below the cap. Recovery means deriving the individual bit equations. The problem is derivation from the given rows. If uniqueness is supplied as an extra inference, symmetry already implies $x=y$. The theorem gives a worst-case family on a subsequence of extension degrees. It makes no typical-case or runtime claim.

This is a quantitative supplement to the three accompanying arguments. We use **Base** for *Unbounded iterative solving degree for singleton binary summation systems*, **Effective** for *Effective field sizes for balanced singleton summation systems* and **Fixed** for *Fixed curves and targets in binary singleton degree lower bounds*. In particular we use the construction and notation of Base, Section 4, the filtered-quotient criterion of Base, Section 6, and the explicit balancing lemma of Effective. We give the estimates that eliminate the open-ended search for the local table, and change the trace construction so that it does not dominate the bound.

## Parameters

Fix $D\ge2$. All depth and support bounds are nonnegative integers. Put
$$
 M_0=1024D^2,\qquad M_j=80000D^3 M_{j-1}\quad(1\le j\le D),
 \qquad R=4M_D .
$$
In Sections 2–4 we show that the local table of Effective exists with radius $R$ over the given finite coefficient field. Section 5 proves a linear bound on the number of sites needed by a placement complex. Section 6 uses blocks of consecutive sites and several weighted cuts per direction. The final extension has degree at most
$$
 10^5 t\,(1+D)^5 (1+R)\,(1024D)^{1024D}
$$
when starting above a singleton in degree $t$ containing the coefficients and chosen root. All logarithms in estimates below are to base two unless specified.

# Quantitative separation tools

Use the function field $K$ of the auxiliary cubic
$$
 x^2+x(h^2+h)+a^2+ch^2=0
$$
over the perfect finite field $\kappa$ containing $a,c$. As in Base, the two places at infinity are $P,Q$, the ring $A$ consists of functions regular off them, $H$ is maximum pole order there or zero, and $L(B)$ denotes the space of functions of height at most $B$. The forms and operators are
$$
 \omega=dx/x,\quad \partial f=df/\omega,\quad
 \phi f=f^2,\quad K_s=\phi^s K,\quad [W]_s=K_s W .
$$
We use $H(x)=2$, $H(\partial f)\le H(f)+1$, the nowhere-vanishing differential $\omega$ fixed by Cartier $\mathcal C$, and $\ker\partial=K_1$. The cubic is smooth under the stated hypotheses by Base, Section 3. Our height estimates use $H(u+v)\le\max(H(u),H(v))$ and $H(uv)\le H(u)+H(v)$.

## Coordinates without denominators

For $s\ge1$, let $d=2^s$ and take the $d$ coordinates
$$
 T_i(f)=\mathcal C^s(x^i f\omega)/\omega,\qquad 0\le i<d.
$$
They satisfy $T_i(\phi^s(u)f)=u T_i(f)$, preserve $A$, and
$$
 H(T_i(f))\le 3+H(f)/d .
$$
Indeed Cartier at each step takes odd Laurent exponents $2j+1$ to $j$ with square roots of the coefficients. These coordinates give an isomorphism onto $K^d$ after transporting scalars by inverse Frobenius. The powers $1,x,\ldots,x^{d-1}$ are a basis over $K_s$ since $[K:K_s]=d$ and $x$ is not a square. The pairing $(g,f)\mapsto \mathcal C^s(gf\omega)/\omega$ detects every nonzero $f$ by $g=1/f$. This proves injectivity and dimensions give the assertion.

If $[W]_s$ has a spanning list of height at most $dB$ in $A$, choose a basis of $l$ such columns and $l$ independent coordinate rows. Adjoin one more row in every possible way and take the corresponding determinants with variable last column $T(f)$. These additive functionals $N$ have joint kernel $[W]_s$, are inverse-Frobenius linear at depth $s$, and satisfy
$$
 H(N(f))\le l(3+B)+3+2^{-s} H(f).
 \tag{1}
$$
The height of a sum of determinant terms is bounded by their maximum. At full rank there are no tests and the kernel is all of $K$. At rank zero use the coordinates themselves.

We will also use a finite-list observation. A list of elements in $L(B)$ independent over $\kappa$ stays independent over $K_u$ if $2^u>3B$. Eliminate leading Laurent terms at $P$ to obtain distinct orders. They lie in $[-B,2B]$ since a nonzero function has total pole degree at most $2B$. The orders are distinct modulo $2^u$, preventing cancellation. For a list of vectors with such entries, expand all entries in a $\kappa$-basis of their scalar span. The same argument shows that the relations over $K_u$ are generated by the relations over $\kappa$.

## Explicit compression

Suppose $g\ne0$ and a finite list of functions all have height at most $\Gamma=2^v$, $v\ge4$. There exists a differential $\eta$ regular away from $P$ such that for every $t'\ge 2v+10$ the operator
$$
 M_{t'}(f)=\mathcal C^{t'}(f\eta)/\omega
$$
takes $g$ to one, sends the list to constants, maps $A$ to $A$, and has height at most $1+2^{-t'}(H(f)+64\Gamma^2)$.

For detail, designate $Q$ and all zeros of $g$ away from $P$, of total reduced degree at most $2\Gamma+1$. Starting from $\omega$, make $v+2$ Cartier lifts as in Base, Lemma 2. At step $i$ starting at one, the old vanishing order is at least $2^{i-1}-1$. Square the coefficient relative to $\omega$ and add an exact differential to cancel order $2^i-2$ at the designated points. This requires jets of length $2^i$. Riemann–Roch gives an interpolating function with pole order at $P$ at most $(2\Gamma+1)2^i+1$, since the divisor left after imposing the jets has positive degree. The lifted pole order is at most the larger of twice the previous order and $(2\Gamma+1)2^i+2$. Thus the final differential $\eta_0$ has pole order at most $(2\Gamma+3)4\Gamma$ and vanishes to order at least $4\Gamma-1$ at the designated places. Set $\eta=\eta_0/g$. This leaves no pole away from $P$, even after multiplication by a listed function, since at $Q$ the required order is at most $3\Gamma$. At $P$ division adds at most $2\Gamma$. The local Cartier bound now proves the estimate. For the finite list, the output has at most a simple pole at $P$ and is constant by genus one. For $g$ use $\mathcal C^{v+2}\eta_0=\omega$.


# Bounding the prefix tree and its lifts

We refine the induction of Base, Proposition 3. A letter of cost $i$ at position $z$ represents the $2^z$-th power of its function. Normal words avoid a finite set of translated patterns, and $F_i$ is the span of normal words through cost $i$, $E_i=\partial F_i$. Anchored means that the first position is zero. In addition to the qualitative assertions we maintain the following bounds at cost $i$, writing $M_i$ as $m_i$ in this list.

* The forbidden diameters are at most $m_i$. Letter heights are at most $2^{m_i}$. Each derivative in $E_i$ has a lift in $F_i$ of height at most its own height plus $2^{m_i}$.
* For $q\ge0$, an element of $A$ of height at most $2^q$ lying in $[F_i]_u$ or $[E_i]_u$ for **one** $u\ge q+m_i$ belongs to the corresponding space. The normal expansion of such a member of $F_i$ uses positions at most $q+m_i$.
* At depth $u\ge m_i$ we have $[F_i]_u\cap K_1=\phi([F_i]_{u-1})$. For a fixed normal word of exact positive weight $i$ with last position $z$, its coefficient vanishes in every $K_u$-linear relation among words through $i$ if $u\ge z+m_i$. The analogous assertion holds among anchored derivatives.

At zero these follow from $F_0=\kappa$ and the fact that any nonconstant $2^u$-th power in $A$ has height at least $2^u$. For the step at cost $j$ put
$$
 M=M_{j-1},\quad X=100D^2 M,\quad Y=8DX,\quad
 B_j=2^Y,\quad M_j=100Y .
$$
Use $B_0=0$. These $B_j$ are superadditive. The number of old letters is at most $2D\,2^M$, by the derivative basis choices inside $L(B_i)$ of dimension $2B_i$.

## Prefix thresholds

For a reachable prefix $P'$ of weight $p<j$ ending at $z$, use
$$
 s=z+2M,\qquad v=8DM,\qquad t'=64DM,\qquad r=s+t'.
$$
In reading the word from left to right, stop if the next site is at least $r$. Before a stop each new position increases by less than $(2+64D)M$. Thus all thresholds are at most $D(2+64D)M<X$. The old forbidden diameters are less than the stopping gaps.

For use below, the number of all old words on sites $0,\ldots,X$ through cost $D$ is at most
$$
 (1+(X+1)2D\,2^M)^D\le 2^{3DM}.
$$
One can pad lists by empty entries. The inequality uses $\log_2(4D(X+1))\le2M$ for $M\ge1024D^2$. In particular this bounds the number of groups. At any depth $s$ the span over $K_s$ of normal words is generated by those at positions below $s$, since later letters are scalars and normality is hereditary. The same works for anchored derivatives. In the test excluding a fixed top-weight word ending before $s$, a word with a late letter cannot produce the excluded word by stripping that letter, since stripping lowers cost.

Use the coefficient assertion at weight $p$ to separate $\partial P'$ from all other anchored derivatives through $p$. Apply (1) to their span at depth $s$. By the preceding observation there are at most $2^{3DM}$ basis columns, each of height at most $2^s 2^{2M}$ by the product and derivative bounds. Some determinant $N$ vanishes on all those derivatives with $N(\partial P')=g\ne0$. Its value on the derivative of **any** word through cost $j$ in old letters below $s$ has height at most $2^{8DM}=\Gamma$. More generally its height on $f$ is at most $\Gamma+2^{-s}H(f)$. With the compression just proved, the projection $\Pi=M_{t'}N$ satisfies
$$
 \Pi(\partial P')=1,\qquad H(\Pi f)\le 2+2^{-r}H(f).
 \tag{2}
$$
It sends the finite derivative list to constants. In Base, equation (2), a middle word of positive weight $\ell<j$ has height at most $2^{t'-1}B_\ell$ before compression. Multiplying it by one of the listed $N$-values and compressing gives height at most $2+B_\ell/2\le B_\ell$. Thus these thresholds satisfy every projection requirement of the qualitative induction.

## The space before exchange

Use the separated groups $P'\phi^r(T)$ of Base, equation (3), with $T$ normal of weight $j-p$. Write
$$
 E^-=E_{j-1}+\sum_{P'}(\partial P')\,\phi^r(F_{j-p}) .
$$
The derivative projection of the current group reads its tail. In decreasing order of prefix weight the old space and groups still to come map into $F_{j-p-1}$. Indeed the part before $s$ either weighs more than $p$, leaving smaller cost by compression, or is killed unless it equals $P'$. In another remaining group a shorter stop inside $P'$ contradicts reachability, and an equal stop would give this same group. These are exactly the triangular properties used below.

We record the following quantitative conclusions.

1. If $H(f)\le2^q$, $f\in A$ and $f\in[E^-]_u$ for $u\ge q+5X$, then $f\in E^-$. Every such $f$ has a lift in the old space plus anchored groups, of height at most $H(f)+2^{2X}$ and with all positions at most $q+6X$ in this representation.
2. At depth $u\ge X$ the undifferentiated combination of any relation among the group derivatives and old anchored derivatives belongs to $[F_{j-1}]_u$. The coefficient of a specified group word ending at $z$ is zero if $u\ge z+X+M$.

For the first assertion let $f'$ be the current residual, starting at $f$. Read its projection $T'=\Pi f'$ and subtract the derivative of the **whole** lift $P'\phi^r(T')$. By (2) the height of that lift is at most
$$
 H(f')+ 2^{X+2M}+2^{X+1} .
$$
Its derivative costs at most one more. With at most $2^{3DM}$ groups the cumulative additive cost, including the old lift at the end, is below $2^{2X}$. In particular all residuals have height at most $2^{q+2X+1}$ and projected tails at most $2^{q+2X+2}$. These estimates hold at each step, without any assumption on heights of individual normal terms.

Here is why subtraction is legal. Triangularity puts the projection in $[F_{j-p}]_{u-r}$, hence in $F_{j-p}$ by the lower membership estimate since $u-r\ge q+4X$. The remaining contribution of this group over $K_u$ has tail in $[F_{j-p-1}]_{u-r}$ and can be absorbed into the old derivative space over $K_u$. At the end apply lower membership to the old residual. If the original $f$ is already in $E^-$ the same argument works with arbitrarily large $u$.

The projected tails have normal positions at most $q+2X+2+M$. Full-weight terms give anchored groups with positions at most $q+4X$ after shifting. For each lower term the product with the prefix belongs to $F_{j-1}$ and has height at most $D\,2^{q+4X+M}$. Its normal expansion ends by $q+6X$ by lower induction. The final old lift satisfies this support bound as well. This proves assertion 1.

For assertion 2 project a zero relation. The combination of current tails with coefficients pulled back by $\phi^{-r}$ lies in $[F_{j-p-1}]_{u-r}$. Multiplying back shows the undifferentiated group contribution lies in $[F_{j-1}]_u$. Its derivative can be absorbed in the old derivative space, so proceed successively. For a specified group word the tail ends at $z-r$, and lower coefficient separation applies when $u-r\ge z-r+M$. No factor for the number of groups enters the depth.


# Closing the induction

## The height cutoff and the bounded part

Before the exchange every new forbidden word with normal proper subwords has diameter at most $X$, by the stopping rule. The chosen $B_j$ suffices for product closure without any implicit diameter cutoff. In fact, if an old word of weight $j$ has a gap greater than $X+4M$, split there. Both parts have lower weight. Relative to its first site, a part ending at $z$ has height at most $2^{z+2M}$ and its expansion ends by $z+3M$. Its expansion cannot move to the left by translation. Thus the resulting products are normal before exchange since the gap between outputs exceeds $X$. If no such gap exists the anchored input has diameter at most $D(X+4M)$ and height at most $2^{D(X+4M)+2M}\le B_j$. This proves the required alternative. In particular we may use the derivative exchange of Base at this $B_j$.

Write $F_*=F_{j-1}$ and $E_*=E_{j-1}$. In $A/F_*$ use
$$
 V=(L(B_j)+F_*)/F_*,\qquad
 V_i=\{v\in V:\phi^l v\in V,\ 0\le l\le i\}.
$$
As in Base, $\phi$ is injective on this quotient by the lower square-root assertion and closedness. The kernel on $V$ of the derivative modulo $E_*$ equals $V\cap\phi V$ since a lift in $F_*$ of a derivative from $L(B_j)$ has height at most $B_j+1+2^M$, allowing the remaining square root in $L(B_j)$.

**The chain has length at most $Y+M$.** Indeed if $v\in V_i$, a representative of $\phi^i v$ in $L(B_j)$ lies in $F_*+K_i\subset[F_*]_i$. For $i\ge Y+M$ lower membership gives $\phi^i v=0$ in the quotient. This is where a bound by the dimension of $L(B_j)$ would lose an exponential.

Choose new letters by the adapted basis of $V/(V\cap\phi V)$ in Base, Section 4.4. Successively removing their combinations and taking roots spans $V$ by their shifts through $Y+M$. Representatives in $L(B_j)$ thus differ from such combinations by an element of $F_*$ of height at most $2^{2Y+M}$. Its expansion ends by $2Y+2M$. Consequently every function of height at most $B_j$ in $A$ has a representation with positions at most $3Y$ using only old normal words and shifted new letters. This representation does not involve any weight-$j$ group word.

## Exchange and coefficient bounds

Put $E_j=E^-+\partial L(B_j)$. The intersection of $E^-/E_*$ and $(\partial L(B_j)+E_*)/E_*$ has representatives $\partial f$ with $f\in L(B_j)$. By Section 3 the coordinates in the anchored group basis modulo $E_*$ use only words through position $Y+1+6X\le2Y$. Delete the pivot words and all their translations as in Base. The corresponding lifts $u$ have height at most $B_j+1+2^{2X}$, so $\sqrt{f-u}\in L(B_j)$. Thus $u=f+\phi(\sqrt{f-u})$ has a representation ending by $3Y+1$ without groups. Solving the finite pivot system expresses every deleted anchored word by remaining normal words ending by $4Y$. Together with the previous gap argument this gives product closure. The new forbidden diameters are at most $2Y$.

We need an explicit version of finite-list separation modulo $E^-$. Take $s=3Y$. At this depth the space $[E^-]_s$ has spanning derivatives in old letters below $s$, of height at most $2^s 2^{2M}$. To see this, strip late letters in each pre-exchange group. If anything is stripped the remaining derivative is old by product closure at lower cost. Otherwise the whole word is already below $s$. Use the joint determinant tests (1), with $l\le2^s$ and $B=2^{2M}$. For any $f\in A$ of height at most $2^q$, the resulting vector entries have height at most
$$
 2^{4Y}+2^{q-s}.
$$
On the span of $f$ and $\partial L(B_j)$, if $q$ is very large, the depth $s$ alone need not test membership in $E^-$. We use it only to extract possible coefficients of the finite addition.

Choose representatives $g_i\in\partial L(B_j)$ independent modulo $E^-$ and spanning $E_j/E^-$. Their determinant vectors are independent over $\kappa$, by the membership bound for $E^-$ at depth $s\ge Y+1+5X$. For $u\ge q+10Y$ all vector relations among the images of $f$ and the $g_i$ over $K_{u-s}$ are generated by constant relations. Indeed
$$
 2^{u-s}>3(2^{4Y}+2^{q-s}+2),
$$
so the finite-list observation applies. Therefore if $f\in[E_j]_u$ the coefficients of the $g_i$ in its representation modulo $[E^-]_u$ are constants. Apply the determinants, use uniqueness of coordinates in the independent vector list and raise back by $\phi^s$. Subtract that constant combination from $f$ and apply Section 3 to the residual of height at most $2^{\max(q,Y+1)}$. This proves membership in $E_j$. The same reasoning with $f=0$ proves independence modulo $[E^-]_u$ for all $u\ge10Y$.

In a relation among anchored derivatives after exchange, change the new derivatives modulo $E_*$ to the complementary $g_i$ and intersection vectors. The former coefficients vanish at $u\ge10Y$. Express the latter in the pre-exchange basis. The deleted pivot columns end by $2Y$, so Section 3, assertion 2 annihilates their coefficients at this same depth. The pivot minor is invertible and no retained column contributes to these coordinates. All new coefficients therefore vanish. Applying assertion 2 to the remaining relation gives the undifferentiated combination in $[F_*]_u$ and zero coefficient for any specified retained word ending at $z$ when $u\ge z+10Y$.

Differentiating a representation of a square now gives
$$
 [F_j]_u\cap K_1=\phi([F_j]_{u-1}),\qquad u\ge10Y .
$$
Indeed the anchored part is a square in $[F_*]_u$ and can use the lower square-root assertion. The unanchored part pulls back directly. The opposite inclusion is shift stability. To detect a weight-$j$ word starting at $i$ and ending at $z$, perform this replacement and take roots $i$ times in a zero relation. Replacements of anchored terms are of lower weight. The last site drops by one with the depth, so $u\ge z+10Y$ suffices throughout. Independence over $\kappa$ follows as in Base by differentiating and taking roots.

## Support and membership for functions

For $v\in E_j$ choose a derivative from $\partial L(B_j)$ leaving the residual in $E^-$. Lift that residual by Section 3 and use the pivot replacements. This gives a lift $u\in F_j$ satisfying
$$
 H(u)\le\max(H(v),B_j+1)+2^{2X}.
$$
If $H(v)\le 2^q$, it has a normal representation ending by $q+6Y$ because the pre-exchange bound is $\max(q,Y+1)+6X$ and each replaced anchored word has support through $4Y$. The bound concerns the sum for height and the individual terms for positions.

Take $f\in A$ with $H(f)\le2^q$ and $f\in[F_j]_u$, $u\ge q+20Y$. Until the height falls to $B_j$, take the above lift of its derivative and pass to the square root of the difference. More explicitly, at step $i$ the depth is $u-i$, the function $f_i$ has height at most $2^{q-i}+2^{3X}$, and the process stops by $i=q$ (immediately if $q=0$). For an active step the derivative has height at most $2^{q-i+2}$ since $H(f_i)>B_j$. Membership for $E_j$ at depth $u-i$ justifies the lift. The square-root assertion justifies the next depth, and
$$
 H(f_{i+1})\le (H(f_i)+1+2^{2X})/2
$$
proves the claimed height invariant. The last function lies in $L(B_j)$, already represented through $3Y$. The lift at step $i$ ends by $q-i+2+6Y$, so shifting back by $i$ gives positions at most $q+7Y$. This also proves the support estimate for an actual $f\in F_j$ by taking arbitrarily large $u$. All bounds fit $M_j=100Y$, completing the induction.

Any word ending at $z$ through weight $D$ now has height at most $2^{z+2M_D}$ and normal output through $z+3M_D$. It never moves left of its first site by translation and independence. Hence $R=4M_D$ bounds the right overshoot and forbidden diameters in Effective. A finite enumeration at this specified radius is possible over the finite field, but neither enumeration nor a search over radii is needed for the bound.


# A linear placement bound

Use the placement complex of Base, Section 6. There are $h$ sites and a finite list of labels with positive integer capacities summing to $t$. A face assigns labels to distinct sites within capacities. Reduced homology vanishes through
$$
 d=\min(t-2,h-t-1).
$$
We use binary coefficients or any field of characteristic two. In particular $h\ge2t-1$ suffices for vanishing through $t-2$.

Here is an induction on $t$. Ignore zero capacities. For $t=0$ we retain the augmented term in degree $-1$ only. For $d<-1$ there is nothing to check, and $d=-1$ with $t>0$ needs just a vertex. Otherwise choose a positive-capacity label and cover by the closed stars of the $h$ vertices with that label. A face lacking that label can use a free site. For an intersection of $s$ stars, $2\le s\le d+2$, each designated site is either empty or has that label. Filter the augmented chains by the number $b$ of occupied designated sites. At a fixed subset of these sites the associated complex is the shifted placement complex on $h-s$ sites. For $b<s$ decrease the chosen capacity by $b+1$, since every missing designated vertex must individually be addable. For $b=s$ decrease it by $b$. If the capacity becomes negative there is no piece.

In the first case the inductive vanishing after shifting up by $b$ is through $\min(t-3,h-s-t+2b)$. In the second it is through $\min(t-2,h-s-t+2b-1)$. Both reach $d-s+1$. These inequalities remain valid with residual total zero, using vanishing below the only term at $b-1$. The intersections therefore have the required vanishing and are nonempty through $s=d+2$. Single stars are contractible. The cover double complex gives the result. In detail, for ordinary homology, its positive intersection-homology rows vanish at total degrees through $d$ and its zero row through degree $d$ is the simplex chain complex with all required incoming boundaries. At degree $d+1$ nonemptiness of each intersection supplies those boundaries even if disconnected. Computing in the cover direction first gives the union since the stars containing any given face form a simplex of indices. This proves the bound.

Equivalently, take an algebra consisting of sites with a vector space of labels per site, all products within a site zero, and free commutative products across sites. Act by the sum over sites of each label. The divided-power complex of Base, Section 6, has no positive homology through internal degree $D$ if $h\ge2D-1$. Indeed in each fixed total label multiplicity the differential is the augmented cochain map of the placement complex, with a face of size $b$ in homological degree $t-b$.

# Several trace conditions in each direction

## Grid and row space

Set
$$
 G=4R+1,\qquad S=(D-1)G+R,\qquad
 L=1+S(1+4\tbinom D2).
$$
Start from a singleton space $W_0$ of binary dimension $w_0$ in degree $t$ containing the fixed data, as in Fixed. Choose
$$
 w=100t(D+1)^3(R+1),\qquad
 n=w\prod_{p\in\mathcal P}p,\qquad r_p=\lfloor p/(64D)\rfloor ,
$$
where $\mathcal P$ consists of $512D$ distinct primes in $(256D,(1024D)^2]$. They need not be coprime to $w$. To see availability, put $Q=(1024D)^2$. Then
$$
 2^Q/(Q+1)\le\binom Q{Q/2}\le Q^{\pi(Q)}.
$$
The second inequality follows by factorial valuations, each prime power contributing at most one to the valuation sum for its prime. Thus $\pi(Q)\ge Q/(2\log_2 Q)\ge1024D$, which suffices.

Write $F=\mathbb F_{2^n}$. Index conjugates by
$$
 i=b_0+wz,\qquad 0\le b_0<w,\qquad z\bmod\prod p .
$$
Apply Chinese remaindering to $z$ only. For each prime take $\zeta_p$ of degree $wp$ over the binary field inside $F$. Define the binary space $V\subset F$ by
$$
 \operatorname{Tr}_{F/\mathbb F_{2^{n/p}}}(\zeta_p^e v)=0
 \qquad(p\in\mathcal P,\ 0\le e<r_p).
$$
In conjugate coordinates a line in direction $p$ has fixed $b_0$ and fixed other residues, since $n/p=w\prod_{p'\ne p}p'$. Its $e$-th row has entries $(\zeta_p^{2^i})^e$. For fixed $b_0$ these depend only on $z\bmod p$, and the $p$ evaluation points are distinct because the conjugacy period is $wp$. Every $r_p$ columns give an invertible Vandermonde matrix. The conjugate equations give precisely all the weighted lines by expanding the relative trace and its conjugates. The Moore transform is invertible.

Thus for fixed $b_0$ the quotient of the linear-coordinate space by these rows is a tensor product of the coordinate spaces modulo their $r_p$-dimensional row spaces. This proves
$$
 k=\dim_{\mathbb F_2}V=w\prod_p(p-r_p),
 \qquad k/n\le(1-1/(128D))^{512D}\le e^{-4}<1/16.
$$
There is no claim that $V$ is invariant under squaring.

## Exactness proof

We spell out the adjustment to Base, Lemma 4. In a penalty piece on the cycle each site has two movable labels, with products killed at distances below $L$, and sites in the distance-$(L-1)$ neighborhoods of at most $D$ frozen units absent. Use a basis of the two copies of the **original** line space, allowing evaluation at absent sites to vanish. In homological degree $v$ at internal degree $j$ the divided-power differential on a basis $l_i$ is
$$
 d(m[\alpha])=\sum_{i:\alpha_i>0} l_i m[\alpha-e_i],
 \qquad |\alpha|=v,\quad \deg m=j-v.
$$
It squares to zero by commutativity and square-zero symbols. As the index factor is dual to a symmetric power of the dual, we may choose the cut basis conveniently. To process the directions in succession, take homology for the previous cuts first. By induction it is concentrated in homological degree zero and gives the algebra modulo those cuts. The bounded double complex then reduces to the complex for the next cuts on this quotient. All degrees involved are at most $D$.

For direction $p$ call a residue $z\bmod p$ a cell. Previous cuts and the monomial relations are homogeneous in cell degrees. Between cells, relations can only join neighbors on the $p$-cycle, since $w\ge L$ and two nearby sites are in the same or consecutive length-$w$ blocks, also at the wrap. Each frozen neighborhood affects at most three consecutive blocks and hence at most three cells. At most $3D$ cells are damaged. In every undamaged cell the degree-one space after earlier cuts is the same vector space $J$ with the other coordinates identified. In fact $J$ splits by $b_0$ because earlier cuts preserve $b_0$, and their weights are independent of the current residue. A damaged cell receives a quotient of the same space.

Modulo the old row space on the full grid the new independent rows are indexed by $r_p$ copies of $J$. For each $b_0$ this follows from the tensor description above. On **any** set of $r_p$ undamaged cells, their joint projection to those cells' degree-one spaces is an isomorphism. It is block diagonal by $b_0$, and each block is the corresponding invertible Vandermonde map tensored with an identity. This assertion is about the rows indexed before deleting sites. It ensures that no new index disappears in the calculation below.

Select $4Dr_p+D$ undamaged cells at mutual distance greater than two. Greedy selection is possible since
$$
 3D+5(4Dr_p+D)\le 8D+5p/16<p.
$$
Filter first by degree in the unselected cells, retaining the part of the differential that does not increase it. For each fixed outside multidegree, discard from the selected set those adjacent to occupied outside cells, using a second filtration by their total degree. At most $D$ cells are lost since a given outside cell neighbors at most one selected cell. The remaining selected cells are isolated on this support. Their algebras tensor freely with each other and with the outside part. Indeed all defining relations are cell-homogeneous and a relation using a zero-degree cell cannot contribute to the given support. If more than $4Dr_p$ remain, put the surplus outside using the same filtration. None of these cells is adjacent to another selected cell.

Partition the $4Dr_p$ cells into $4D$ groups of $r_p$ cells. Each group's degree-one space is identified with the row index space by the isomorphism just proved. Filter by the excess of total degree in these groups over the number of occupied groups. It is nondecreasing, and the retained differential only inserts a first label into an empty group. Groups of degree at least two are frozen. At least $3D$ groups remain, and the resulting complex is a sum of placement complexes with identical label spaces, since the projection is an isomorphism on each group separately. Internal weights of all fixed factors subtract from the budget without changing homological degrees. Section 5 proves positive exactness. The filtrations are finite and exactness passes back by removing the leading piece of a cycle by a lifted boundary. This completes the direction induction.

For the actual parameterization $x=a+su$, $h=sv$ with $u,v\in V$, $s\in F^*$, replace the conjugates in the cuts by $s_i^{-1}(x_i+a_i)$ and $s_i^{-1}h_i$ as in Fixed. The extra factors $s_i^{-1}$ are removed on a penalty piece by diagonal scaling of the movable labels. The squares of the affine rows are translated rows of the same exponent $e$, since every weight is a Frobenius conjugate. Hence the full affine row span is stable under squaring. All affine cuts pass through $(x,h)=(a,0)$, so projection to their symbols is injective.

For clarity on the filtration transfer, the radius-$R$ table works cyclically by Effective since $n>4D(G+2R+2)$. On inserting a letter only its component can change, with displacement at most $S$. For unchanged total cost a nonnormal insertion increases the pair penalty by at least $1-S/L-2S\binom D2/L>0$. Its associated pieces are exactly those treated above. Thus homology in degree one vanishes for the cut complex on the graded algebra before the penalty filtration. In the filtered model a degree drop in a sum of cut multiples therefore lifts from mixed boundaries, cancelling by commutativity, and repeated-index boundaries, leaving squares of cuts at lower cost. This gives the filtered intersection equality of Base, Section 6.1. Consequently no iteration at cap $D$ can derive a nonzero affine parameter equation for the stronger system
$$
 x^2+x(h^2+h)+a^2+ch^2=0 .
$$
This reasoning uses the whole row space, including dependencies between directions. Counting all trace equations as independent would not give the needed conclusion.


# Preserving a singleton and iterating

For each scalar $s\ne0$, now use
$$
 W_s=W_0+sV+s^2\phi(V),\qquad \phi(V)=\{v^2:v\in V\}.
$$
The explicit square image is essential since the new weight matrices need not preserve $V$ under Frobenius. Both $x=a+su$ and $y=x+sv+s^2v^2$ lie in $W_s$. Put $T=2^{w_0+2k}$. The argument of Fixed excludes at most $8T^2+2T+2^k$ scalars. In detail, the $T$ distinct polynomials $d+Zu+Z^2v^2$ with $d\in W_0$ and $u,v\in V$ exclude at most $2T$ values by nontrivial kernels and $1\in sV$ costs at most $2^k$. For each pair of entries other than the constant pair $(a,a)$ the summation polynomial has degree at most eight and is nonzero. The term $(xy)^2$ strictly dominates if both entries vary, while for constant $y$ the coefficients $y^2+c^2$ and $cy$ cannot vanish together. Constant pairs use the original singleton assumption.

Since $k<n/16$ and $n\ge4w_0+12$, we have $n\ge2w_0+4k+6$. Some scalar survives. On the resulting space the restriction to the parameterized pairs is affine and injective because $1\notin sV$. The original rows restrict to binary combinations of those of the stronger equation, since with $h=sv$ the summation polynomial is $G_0^2+cG_0$ for $G_0=x^2+x(h^2+h)+a^2+ch^2$. A successful cap-$D$ derivation would restrict to a nonzero affine parameter equation, a contradiction.

Use Effective, Section 4, with seed dimension $w_0+2k$ to obtain a balanced singleton in degree
$$
 n'=2n\left\lceil(256(w_0+2k)+32768)/n\right\rceil\le258n .
$$
Indeed $w_0+2k<n/2$ and $n\ge32768$. The space contains $W_s$ and the field contains the old field. The full product span and maximal free sum dimension follow from the same balancing result. Restriction to a subspace preserves each input derivation without increasing degree, so the obstruction persists. Substitution of the prime bound and $w$ proves the displayed size bound of Section 1.

Start with the binary span of an admissible $a$ and a finite field containing it and the fixed data. For the next cap use $D_i=2^i$, $i\ge1$, each time starting from the last balanced space and its field. If the new degrees are $n_i$ and $n_0$ is the fixed initial degree, then
$$
 \log_2(n_i/n_{i-1})=O(D_i\log_2 D_i)
$$
by the explicit recurrence. Summing the geometric sequence gives $\log_2 n_i=O(D_i\log_2 D_i)$. For example, when $D_i\le\log_2 n_i$ one may replace $\log_2 D_i$ by $\log_2\log_2 n_i$ in this last upper bound, and otherwise the desired lower bound is immediate. The cap exceeds $D_i$, proving the theorem. $\square$


# Audit and exact checks

The constants are intentionally loose. The bounds use a finite height cutoff at each cost and do not estimate time or memory needed to construct even one table. The count of groups affects additive heights, and it is the logarithm of this count that enters the next height cutoff. The chain $V_i$ uses quantitative membership of the old space, avoiding an estimate proportional to the dimension of $L(B_j)$. The trace stage uses $w$ **consecutive** sites per block. Chinese remaindering the individual sites instead would leave the prime bound dependent on $L$. Finally, the scalar enlargement uses $\phi(V)$ explicitly. Stability of the row span under simultaneous translation and squaring does not imply that the binary kernel is invariant under squaring of its elements.

The script **verify_quantitative.py** performs the following independent finite computations with integers and binary field arithmetic. The word independent here means that the script computes the small ranks directly, without using the asymptotic formulas to assign ranks.

* For $D=2,\ldots,256$ it evaluates the radius recurrence, selected integer inequalities and cut budgets. At $D=2,3,4,16,256$ the bit lengths of $R$ are respectively $53,79,106,473,10342$.
* It checks 129 combinations of site count and ordered capacity list through total capacity five by constructing augmented boundary matrices. This includes the threshold $2t-1$ and smaller site counts with the weaker vanishing range.
* With two weighted rows in each of directions 3 and 5, it compares the conjugate-coordinate rank with direct binary trace-map rank. Block widths two and three give ranks 24 and 36 in degrees 30 and 45 respectively. The latter tests the case of a prime dividing the block width. In each grid it also checks the row-space square carry.
* For one direction with two weighted rows, width two, two labels per site, exclusion distance below two and site zero absent, the script computes the divided-power maps including repeated indices and checks that successive maps compose to zero. At internal degree three the results are as follows.

| Cells | Term dimensions from degree zero | Map ranks | Homology from degree zero |
|---:|---|---|---|
| 7 | 1320, 2112, 936, 120 | 1236, 816, 120 | 84, 60, 0, 0 |
| 11 | 7752, 6080, 1512, 120 | 4688, 1392, 120 | 3064, 0, 0, 0 |

Both small grids lie outside the sufficient size hypotheses. The seven-cell example is a negative control against extrapolating positive exactness to all sizes. The script finds a kernel element whose square leaves the kernel in both examples. No numerical test is used to infer the general growth statement.

This is a written proof with computational checks. It is not a formal verification or an independent peer review.
