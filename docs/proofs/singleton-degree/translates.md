# All coefficients and all translates

Let $F=\mathbb F_q$, $q=2^n$, $n=2m$, $M=2^m$. Write $\operatorname{Tr}$ for absolute trace. For a binary $m$-space $U\subset F$, consider the binary coordinate equations
$$
 f_{b,c}(x,y)=x^2y^2+cxy+c^2(x+y)^2+b=0,
 \qquad x\in\alpha+U,\quad y\in\beta+U .
$$

**Theorem.** There are nested extension fields and nested balanced binary spaces $U$, with at least $2^{n^2/4-O(n^{1.96})}$ choices containing the preceding space at each sufficiently large step, for which $\operatorname{Tr}|_U\ne0$ and the following holds. Simultaneously for all $b,c\in F^*$ and $\alpha,\beta\in F$, the iterative degree for obtaining a reduced Boolean Gröbner basis is
$$
 \Omega\!\left((n/\log n)^{1/3}\right)
$$
in every binary basis and monomial order. This includes obtaining the unit for every inconsistent instance. At the cap $D$ specified below, the entire space of derivable affine bit equations is the binary span of
$$
 L(x,y)=\operatorname{Tr}(x+y)+\operatorname{Tr}(b/c^2). \tag{1}
$$
Any one prescribed singleton on the untranslated space can be preserved throughout, starting above any given finite singleton for its fixed coefficients.

The cap starts at two and permits arbitrary binary linear combinations and repeated multiplication of lower-degree consequences by bits with Boolean reduction. The ideal includes the Boolean field equations, and the reduced basis rows are interpreted after that reduction. The trace row is a consequence of the input itself. We impose no further restrictions on the allowed pairs.

This construction completes a seed in the full field. In *All* the completions were inside the trace kernel, where (1) could be the unit. Here both values of the trace occur on each translate. The key algebraic change is a choice of the constant term in the expression for $y$ that works even when $a^4+ca^2=b$ has no field root.

# The auxiliary cubic over the final field

For any nonzero $b,c$ put
$$
 \delta=\sqrt b/c,\qquad
 y=x+h^2+h+\delta,\qquad
 G=xy+ch^2=x^2+x(h^2+h+\delta)+ch^2 .
$$
Both $\delta$ and the coefficients of $G$ belong to $F$. We have
$$
 \operatorname{Tr}(\delta)=\operatorname{Tr}(b/c^2),\qquad
 f_{b,c}(x,y)=G^2+cG. \tag{2}
$$
Indeed $c^2\delta^2=b$ cancels the constant from $c^2(x+y)^2+b$. Every pair on the hyperplane $L=0$ is obtained this way with $h\in F$, since the image of $h\mapsto h^2+h$ is the trace kernel.

We check the local construction of *Polynomial* and *Cube Root* for this cubic. This check matters because a table built over a quadratic extension need not return to itself after $n$ Frobenius shifts.

## Geometry and differential

The affine partials of $G$ are $h^2+h+\delta$ and $x$. On the curve, $x=0$ forces $h=0$, where $\delta\ne0$. In coordinates $[X:H:Z]$ the homogenized equation is
$$
 X^2 Z+XH^2+XHZ+\delta XZ^2+cH^2Z=0.
$$
The two points at infinity are $P=[1:0:0]$ and $Q=[0:1:0]$, both rational. The derivative in $Z$ at $P$ and in $X$ at $Q$ is one. The cubic is smooth and therefore geometrically integral by Bézout, of genus one by adjunction.

The divisor of the line at infinity is $2P+Q$. On the chart $X=1$ the coordinate $H$ is a local parameter at $P$ and $Z$ has order two. At $Q$ on the chart $H=1$, $Z$ is a local parameter and $X$ vanishes at least to order one. Thus $x$ has a double pole at $P$ and is regular at $Q$, while $h$ has a simple pole at each. The plane cubic differential
$$
 \omega=\frac{dx}{x}=\frac{dh}{h^2+h+\delta}
$$
is regular and nowhere zero by the smooth cubic differential formula. It is fixed by Cartier as a logarithmic differential. With $K$ denoting the function field of this cubic, $\partial g=dg/\omega$ has kernel $K^2$ since $F$ is perfect. If $A$ is the ring of functions regular off $P,Q$ and $H_0(g)$ is the maximum of zero and the pole orders there, then $\partial A\subset A$ and $H_0(\partial g)\le H_0(g)+1$.

The functions of height at most one in $A$ are spanned by $1,h$ by Riemann–Roch. The derivatives $\partial x=x$ and $\partial h=h^2+h+\delta$ are independent over $F$ by their orders at $Q$. This permits both $h$ and $x$ as cost-one coordinate letters in the height-adapted selection.

## Why the table is defined over $F$

For comparison, over an extension with $\theta^2+\theta=\delta$ one could put $h'=h+\theta$ and recover the old form with $a^2=c\theta^2$. We do not use $\theta$ in the table. The following verifies the inputs to the earlier projection construction directly.

1. The Cartier separation lemma of *Polynomial*, Section 2, uses the rational pole $P$, the two height bounds, genus one and $\mathcal C\omega=\omega$. Its interpolation steps prescribe jets at closed points from divisors over $F$. At each step the jets for the corrective function are defined over the residue fields, which are separable over $F$. The Riemann–Roch map to their direct sum is surjective over $F$ by the positive remaining degree. Thus the corrective functions, Cartier maps and the dual maps on independent lists exist over $F$. The latter use linear algebra with inverse Frobenius on scalars, an automorphism of $F$.
2. The derivative projections of *Polynomial*, Sections 3–5, with the scaled bounds of *Cube Root*, Sections 2–3, now work over $F$. The estimates use the pole-order interval at each rational pole, the bound for $\partial$, and the kernel description to take square roots of zero-derivative residuals **in** $K$. All basis choices and recovered coefficients stay over $F$. The normal-word independence, reduction weights, radius and endpoint estimates therefore use the same parameters.
3. In the cyclic algebra, write $x_i,h_i$ for the coordinate letters at position $i$. In addition to the square carries the necessary conjugate identities are now
$$
 x_{i+1}+x_i(h_{i+1}+h_i+\delta^{2^i})+c^{2^i}h_{i+1}=0 .
$$
They follow by expansion of the function-field identity on a cut away from the adjacent positions. The new term is of weight one. Every table coefficient is fixed by the $2^n$-power map, so the proof works across the wrap as well. The forbidden core intervals, penalty and movable labels are unchanged. This verifies the coefficient dependence for each pair separately, with common radius and common incidence space.

# The common seed and the affine obstruction

Let $t$ be the preceding field degree. We use the seed of *Many*, Section 2, before completion, with
$$
 \begin{aligned}
 D&=2^t,\qquad h_0=40+7(t+1),\qquad
 w=2t\left\lceil8h_0/(2t)\right\rceil,\\
 Q_0&=2^{128}D,\qquad n=w(Q_0^3+Q_0^2+Q_0+1).
 \end{aligned}
$$
Thus $n/t$ is even, $8h_0\le w<9h_0$, and $n=O(D^3\log D)$. The earlier gap condition $n>4D(6R+3)$ holds with $R=4h_0D$. The seed $W\subset\ker\operatorname{Tr}$ contains the preceding space $W_0$ and the two spaces $sV,(sV)^2$, for $s\ne0$ and $V$ the binary incidence space from *Cube Root*, Section 5. Here $(sV)^2$ denotes the image under squaring. We have $1\notin sV$ and
$$
 r=\dim W=O(n^{24/25})=o(n/\log n).
$$

For precision, the previous space need not have trace zero in its own field. Its elements have trace zero **in the new field** because the relative degree is even. The scalar argument of *Many* chooses $s$ from the trace annihilator of $V$, so the new seed is inside the new kernel. For a fixed singleton $(a_*,a_*)$ at coefficients $b_*,c_*$ on $W_0$, that argument also preserves it on $W$. Indeed with $k=\dim V$ and $T=2^{\dim W_0+2k}$ there are $2^{n-k}$ scalar candidates, and at most $8T^2+2T+2^k$ exclusions for the specified singleton, direct sum and $1\notin sV$. The count suffices since $k=O(n^{24/25})$. We may start above any given finite singleton, enlarging its ambient field first. For example the span of $a_*$ works when $a_*^4+c_*a_*^2=b_*$ and $c_*^2a_*^2\ne b_*$.

## The trace hyperplane inside the input space

Take **any** completion $W\subset U\subset F$ of dimension $m$ with $\operatorname{Tr}|_U\ne0$. Equation (1) is a nonconstant affine equation on the two translates. It is derived by taking $\operatorname{Tr}(f_{b,c}/c^2)$, a binary combination of the input rows, since $\operatorname{Tr}(z^2+z)=0$. Let $(x_0,y_0)$ be any point of its zero hyperplane inside the input space. Choose $h_*$ with $h_*^2+h_*=x_0+y_0+\delta$ and use the restriction
$$
 x=x_0+su,\quad h=h_*+sv,\quad
 y=y_0+su+sv+s^2v^2,\qquad u,v\in V. \tag{3}
$$
This lies in the original translates and obeys the substitution in (2). It is affine in the bits. No actual solution at the center is required.

We recall the filtered intersection step of *Distinct*, Section 3, to check its use for the twist. In the cyclic filtered algebra for $G$ the cuts on $x,h$ are the incidence equations on $(x-x_0)/s,(h-h_*)/s$. They have the common affine center in conjugate coordinates, so their span projects injectively onto the linear parts. They are closed under squaring by the cyclic carries and the Frobenius stability of the incidence rows. The constant $\delta$ affects the curve identity only. The weight-one symbols of the cuts and their separated actions in the penalty filtration are unchanged. In particular frozen letters still erase at most $3D$ blocks. The positive homology vanishing for these symbols follows from the neighboring-conflict lemma of *Cyclic* and the filtration of *Cube Root*.

For a basis $\ell_i$ of the cuts write $I_j=\sum_i\ell_i\mathcal B_{\le j-1}$ in the filtered algebra and $I_0=0$. A drop of weight at $j$ gives a first cycle of leading coefficient symbols. Lifting a mixed boundary cancels by commutativity. Lifting a repeated-index boundary leaves a square of a cut times a coefficient of weight at most $j-2$, hence an element of $I_{j-1}$. Subtraction of the lifts lowers all coefficient weights. Thus
$$
 I_j\cap\mathcal B_{\le j-1}=I_{j-1}\qquad (1\le j\le D).
$$
As in *Distinct*, the quotient at each weight embeds into the final one. The unit and a basis of the parameter bits remain independent at weight one because (3) in $x,h$ parametrizes the entire cut space. Binary bit forms are idempotent under the square carries. Evaluation of Boolean products therefore respects multiplication below the cap and reuse after degree drops. The rows of $G$ vanish, and so do the restricted input rows by (2). It follows that there is no nonzero affine parameter consequence at this cap.

If a derivable affine equation on the original bits were nonzero anywhere on $L=0$, restrict the derivation at such a center using (3). Multiplication by a bit restricts to multiplication by an affine form, which is simulated at the same cap by bit multiples and linear combinations. Its final relation is nonzero at $u=v=0$, contrary to the preceding paragraph. Over the binary field the only affine forms vanishing on a nonempty hyperplane are zero and the defining form. This proves the assertion about exactly one independent derivable affine equation, even when the unreduced system has no zeros.

# Simultaneous degree bound

Consider the following sets in $F^2$, with variables $z=x+\alpha$ and $v=y+\beta$:
$$
 \mathcal C_{b,c,\alpha,\beta}
  =\{(z,v): f_{b,c}(\alpha+z,\beta+v)=0\}.
$$
There are fewer than $2^{4n}$ such sets. Each contains at most $2q$ points. Each horizontal or vertical line meets it in at most two points, and each line $z+v=u_0$ in at most four. Indeed these assertions are translation invariant and follow from the nonvanishing quadratic or linear polynomial in a single coordinate and the monic quartic on a fixed-sum line in *All*, Section 3.

Now choose $U$ uniformly from all $m$-spaces of $F$ containing $W$, without first conditioning on the trace. The span lemma of *All*, Section 2, with ambient space $F$, $K=4$ and $B=4$, applies since $r=o(n/\log n)$. Thus with probability $1-o(1)$, simultaneously for every coefficient pair and every pair of translates, the span **in $U$** of the two translated-back coordinates of all solutions has dimension at most
$$
 (8+o(1))n/\log_2 n < m .
$$
The lemma only uses the three line counts and the total size. It includes different offsets for the two variables.

For such a space with nonzero trace restriction, a nonzero functional of $z$ alone vanishes on all solutions. It is independent of $L$ because $L$ uses the second input nontrivially. This is an affine relation in the Boolean ideal, which is the ideal of all functions vanishing on the solution set by the point idempotents.

If there are no solutions, a reduced basis contains the unit and (1) is nonconstant. Otherwise every nonstandard variable must lead a reduced basis row because its only proper divisor is the standard monomial one. Subtract from the functional the rows for its nonstandard variables. The result uses only standard monomials and belongs to the ideal, so is zero. Thus this functional is a binary linear combination of basis rows, even if the order permits nonlinear tails. The equality persists under Boolean reduction. In either case deriving the basis at cap $D$ contradicts the affine obstruction. This remains true after any invertible binary coordinate changes, since they preserve linear independence of affine forms and the Boolean degree filtration. The inequality $n=O(D^3\log D)$ gives the stated rate.

# Preserving the singleton in a full-field completion

Write $H=\ker\operatorname{Tr}$. The probability that $U\subset H$ equals
$$
 \prod_{i=0}^{m-r-1}\frac{2^{n-1-r}-2^i}{2^{n-r}-2^i}
 \le 2^{-(m-r)} .
$$
For the fixed pair $b_*,c_*$, the only ordered solution on $W$ is $(a_*,a_*)$. Associate to any additional unordered solution in the full field the span of its coordinates modulo $W$. It has rank one or two. A specified rank-$j$ space is contained in $U/W$ with probability at most $M^{-j}$, by counting independent lists as in *All* with full ambient dimension $2m$.

Rank one requires $x,y$ or $x+y$ to be in $W$, yielding at most $12\cdot2^r$ pairs by the line counts. The entire affine curve has at most $q+1+2M$ ordered points by Hasse–Weil on the smooth bidegree $(2,2)$ completion of *Uniform*, Section 2. Rank-two pairs are off the diagonal and both orders have rank two. Consequently the probability of any extra zero is at most
$$
 \frac{12\cdot 2^r}{M}+\frac{q+1+2M}{2M^2}=\frac12+o(1).
$$
This bound uses no independence between distinct solution pairs. Combining it with the trace and span estimates leaves a fraction at least $1/2-o(1)$ of all completions. There are at least $2^{(m-r)m}$ completions, by counting graphs of linear maps from a fixed $(m-r)$-space into its complement of dimension $m$ in $F/W$. This gives the asserted count. Any selected completion can be used as the next $W_0$ in the same tower. $\square$

# Scope

The earlier trace-one refutations on spaces contained in $H$ remain valid. The present spaces have nonzero trace restriction, so the trace combination gives a nonconstant equation. The singleton condition refers to the prescribed untranslated instance alone. The lower bound for reduced bases holds on every pair of translates, without assertions about how often each solution count occurs. The proof depends on the earlier local and homological results and awaits independent review. The degrees grow along a sparse nested sequence, and the degree bound gives no general running-time lower bound.

# Reproducible checks

Run `verify_translates.py` with Python 3.10 or newer alongside `verify_abundance.py` and compare with `translates-checks.txt`.

In the field of order 16 (modulus 0x13), the checker tests (2) on all $x,h$ for all 225 nonzero coefficient pairs, giving 57,600 evaluations. It verifies that each compatible input center has two preimages and each incompatible center has none. For all 28 balanced spaces with nonzero trace restriction and all 16 ordered pairs of cosets, it checks that the compatible centers span exactly one affine hyperplane and project onto both input factors. Of the 100,800 instances, 47,040 have trace parameter zero and 53,760 have trace parameter one. Full translated-back span occurs in 34,900 small instances, so the proper-span argument cannot be inferred from trace alone.

In the field of order 256 (modulus 0x11b) use $b=20$, $c=1$ and the span of the bit pattern 2. Of 11,811 balanced completions, 6,799 preserve the singleton and 6,305 do so with nonzero trace restriction. Counting the ranks of extra pairs gives the same first moment as direct enumeration. These tests check finite identities and counts. They do not verify homological exactness, the asymptotic degree claim or the limiting probability estimate.
