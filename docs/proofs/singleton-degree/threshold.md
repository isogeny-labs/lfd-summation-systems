# How many shifts admit a product law?

Consider the marked solution counts of *Frobenius*. The number of starting coordinates limits how many nearly independent counts one can see. We prove two bounds of order $n/a$ when the number $a$ of additional input masks tends to infinity and the number of additional target masks is $o(a)$. The leading constants in these bounds differ by a factor of two.

## Setup

Fix an ordinary curve $E:Y^2+xY=x^3+A_2x^2+b_0$ over $\mathbb F_{2^f}$, $b_0\ne0$, with $f$ fixed. In an extension $F=\mathbb F_q$ of the tower of *Conditioned* put $q=2^n=M^2$, $n=2m$, $N=n/f$ and $\sigma(c)=c^{2^f}$. Let $\mathcal T$ be the nonzero rational target coordinates. Before selecting a binary $m$-space $U$ prescribe label maps
$$
 H(x)=(\operatorname{Tr}(\lambda_j x))_{j=0}^a,\qquad
 T(c)=(\operatorname{Tr}(\mu_j c))_{j=0}^d ,
$$
where $\operatorname{Tr}$ is absolute trace, $\lambda_0=\mu_0=1$ and each list is binary independent. The lists may overlap. Assume $a\to\infty$ and $a,d\le\lfloor n^{0.03}\rfloor$.

For $c\in\mathcal T$ take the solutions in $U^2$ of
$$
 x^2y^2+cxy+c^2(x+y)^2+b_0=0
$$
with $x\ne y$. Count each orbit under exchange once, with mark the multiset $[H(x),H(y)]$. Write $Z_c$ for this vector of counts, $s=2^{a+1}$ for the number of input labels and $p=s(s+1)/2$ for the number of marks. For target label $z$, a mark $[u,v]$ is compatible if $u_0+v_0=z_0+\operatorname{Tr} A_2$. The reference law $\Pi_z$ has independent Poisson counts with mean zero on incompatible marks, $2/s^2$ on compatible unequal labels and $1/s^2$ on compatible equal labels. Its total mean is $1/2$.

For a nonempty shift subset $I\subseteq\mathbb Z/N\mathbb Z$ put $k=|I|$. A pattern $\mathbf z=(z_i)_{i\in I}$ is attainable if it lies in the image on $F$ of $T_I(c)=(T(\sigma^i c))_{i\in I}$. Let $h$ be the binary rank of $T_I$, and let $L$ count the starts $c\in\mathcal T$ with that pattern. When $L>0$ compare the following laws:
$$
 P_{\rm full}=\mathcal L_c((Z_{\sigma^i c})_{i\in I}\mid T_I(c)=\mathbf z),
 \qquad Q=\bigotimes_{i\in I}\Pi_{z_i},
$$
with the start uniform on $\mathcal T$ and the space fixed across shifts.

## Bounds

**Theorem.** Put $g=n/2-ak-h$. At each sufficiently large step at least $2^{n^2/4-O(n^{1.96})}$ choices of $U$ extending the previous space retain the conclusions of *Frobenius*, including the earlier degree dichotomy and prescribed unrestricted orbit, and satisfy the following simultaneously. For every $I$ and attainable pattern with $g\ge n/\sqrt a$ the cell is populated and
$$
 d_{\rm TV}(P_{\rm full},Q)
 \le 3\cdot 2^{-g/4}+\exp\left(-\frac{g^2}{128an}\right). \tag{1}
$$
In particular, for every fixed $0<\delta<1/2$ the error tends uniformly to zero when $ak+h\le(1/2-\delta)n$.

For **any** space $U$ and any populated cell, if $ak\ge\log_2 L+\delta n$, then
$$
 d_{\rm TV}(P_{\rm full},Q)
 \ge 1-\exp(-\delta^2 k/16)-2^{-\delta n/4}. \tag{2}
$$
This tends uniformly to one in the stated range. A sufficient condition there is $ak+h\ge(1+\delta)n$.

The first assertion is a simultaneous selection statement. The second is a support obstruction that requires no distributional assumptions on the input space.

# The support obstruction

Under $Q$ the sum $V$ of the counts is Poisson of mean $k/2$. Put $\gamma=\delta/2$. The Poisson lower-tail Chernoff bound gives
$$
 Q\{V<(1-\gamma)k/2\}\le e^{-\gamma^2 k/4}.
$$
Every coordinate mean is at most $2/s^2=2^{-2a-1}$. Thus a specific vector $v$ with total $|v|$ has mass at most $2^{-(2a+1)|v|}$ by the product formula, discarding the exponential and factorial factors. Outside that lower tail each mass is at most $2^{-(1-\gamma)ak}$. If $ak\ge\log_2 L+\delta n$, then
$$
 (1-\gamma)ak-\log_2 L
 \ge (1-\gamma)\delta n-\gamma\log_2 L\ge\delta n/4,
$$
using $\log_2 L\le n$ and $\delta<1/2$. The support of $P_{\rm full}$ contains at most $L$ vectors. Testing this set in total variation proves (2). Here $k\ge\delta n/a$ diverges. Also $L\le2^{n-h}$ by counting all field elements in one fiber of the linear map, even if rational coordinates are unevenly distributed there. This proves the sufficient condition without using a character estimate for very high ranks.

# A pooled second moment for one pattern

Assume now $g\ge g_0=n/\sqrt a$. Use the seed $W$ and uniform binary $m$-space completion $U\supseteq W$ of *Frobenius*. Write $r=\dim W=O(n^{0.96})$, $R=2^r$ and $\varepsilon=R/M$. All $o(g_0)$ terms below are uniform under the hypotheses. In particular
$$
 n^{0.96}+n/a+a+\log n=o(g_0)
$$
because $a\to\infty$ and $\sqrt a\le n^{0.015}$. We have $k\le n/(2a)$.

## Removing exceptional starts before averaging

By trace invariance and nondegeneracy of the trace pairing,
$$
 h=\dim_{\mathbb F_2}\langle\sigma^{-i}\mu_j:i\in I,\ 0\le j\le d\rangle\le1+kd .
$$
As in *Frobenius*, Section 2, expanding the indicator on a basis of the coefficient span uses $2^h$ characters each with weight of absolute value $2^{-h}$. The uniform $O(M)$ bound for every nonzero target character in *Conditioned* therefore gives
$$
 L=q/2^{h+1}+O(M).
$$
This estimate still holds when $h$ is linear in $n$. Here $n/2-h\ge g_0$, giving uniform relative error $O(2^{-g_0})$ and positivity.

Remove all starts in proper Frobenius orbits and all starts whose shifted list hits a target with a solution on $W^2$. At most $nM$ elements lie in proper orbits since these belong to proper subfields of size at most $M$. Each pair in $W^2$ determines at most two targets by the summation equation as a polynomial in $c$, which is never identically zero. Thus the fraction removed is bounded by
$$
 \frac{nM+2kR^2}{L}\le 2^{-n/2+h+o(g_0)}
 \le 2^{-g+o(g_0)}. \tag{3}
$$
These exclusions depend only on the fixed seed and the cell. Write $L'$ for the remaining number and $P$ for the uniform empirical law on these starts. We will restore the discarded fraction only after estimating the distance for $P$. This keeps the cost in (3) out of a later sum over configurations.

## The joint estimate at larger shift counts

For $j$ distinct targets, formula (3) of *Frobenius* bounds the total variation error for additional marked counts outside the seed, against the product of the corresponding reference laws, by
$$
 O\left(j\varepsilon+j^2\varepsilon^2+jp/M+
 \varepsilon e^{16j}+j\varepsilon e^{24j}+j\varepsilon^2 e^{96j}\right).
$$
The estimate tracks $j$ explicitly before the earlier restriction on shift counts. For $j\le2k\le n/a$ it is bounded by
$$
 \zeta=2^{-n/2+o(g_0)}
$$
since $\log_2 p\le2a+2$, $r=o(g_0)$ and $n/a=o(g_0)$. All shifted targets of one retained start are distinct and have no seed solutions. The same is true across two retained lists unless they overlap. Given the first start $c$, each overlap fixes the other start to $\sigma^{i-i'}c$ for some $i,i'\in I$. The fraction of pairs with any overlap is at most $k^2/L'\le2^{-n+h+o(g_0)}$, which can be absorbed by enlarging $\zeta$ within the displayed bound.

## Pooling the errors

Let $X,X'$ denote the observed vectors at two retained starts sampled independently with replacement, using the same random completion. Conditional on $U$ they are independent with law $P$. Averaging over starts and applying the preceding comparison shows that their unconditional joint law is within $\zeta$ of $Q\otimes Q$, and the one-start law is within $\zeta$ of $Q$. For the collision event $X=X'$ this gives
$$
 \left|\mathbb E_U\|P\|_2^2-\|Q\|_2^2\right|\le\zeta .
$$
Testing the one-start law with the function $v\mapsto Q(v)\in[0,1]$ gives $|\mathbb E_U\langle P,Q\rangle-\|Q\|_2^2|\le\zeta$. Hence
$$
 \mathbb E_U\|P-Q\|_2^2\le 3\zeta. \tag{4}
$$
The norm here sums squared errors over the entire count space. For any one event $J$, testing the joint law on $J\times J$ and the marginal on $J$ likewise gives
$$
 \mathbb E_U(P(J)-Q(J))^2\le3\zeta. \tag{5}
$$
We use (5) once per pattern for the tail. Both estimates follow directly from the bounded event comparisons, with no factor for the number of atoms.

# One completion for all shift sets and patterns

For each cell put
$$
 b=\left\lceil k/2+g/(8a)\right\rceil,\qquad J=\{v: |v|>b\}.
$$
The number $D_b$ of vectors with total at most $b$ in $kp$ coordinates satisfies
$$
 \log_2 D_b=\log_2\binom{kp+b}b
 \le b\log_2(e(1+kp/b))
 \le ak+g/4+o(g_0). \tag{6}
$$
Indeed $k/b\le2$, so the logarithmic factor is at most $2a+O(1)$. The rounding and remaining terms cost $O(a+n/a)=o(g_0)$. Allowing coordinates of zero mean only enlarges this bound.

Under $Q$ the total has mean $\mu=k/2$. For $x>0$ the Poisson upper-tail estimate is $\Pr(V\ge\mu+x)\le\exp(-x^2/(2(\mu+x)))$. It follows from the exponential moment bound with exponent $-(\mu+x)\log(1+x/\mu)+x$, integrating $\log(1+y/\mu)\ge y/(\mu+x)$ for $0\le y\le x$. Take $x=g/(8a)$. Since $\mu+x\le n/a$,
$$
 Q(J)\le\exp(-g^2/(128an)). \tag{7}
$$
This deterministic bound is applied separately to each reference law after selecting the space. No union bound on the Poisson tails is required.

By (4), (5) and Markov's inequality, for fixed $I,\mathbf z$ the probability of
$$
 \|P-Q\|_2^2+|P(J)-Q(J)|^2>2^{-n/2+h+g/8} \tag{8}
$$
is at most $2^{-h-g/8+o(g_0)}$. For a fixed $I$ there are $2^h$ patterns. The number of shift sets is bounded by
$$
 \sum_{1\le k\le n/(2a)}\binom Nk
 \le 2^{O((n/a)\log a+\log n)}=2^{o(g_0)}
$$
using $\binom Nk\le(eN/k)^k$, $N\le n$ and $a\to\infty$. The probability that (8) occurs in any eligible cell is at most $2^{-g_0/8+o(g_0)}=o(1)$.

For such a completion, Cauchy–Schwarz bounds the sum of absolute errors off $J$ by
$$
 \sqrt{D_b}\,\|P-Q\|_2
 \le 2^{(ak+g/4-n/2+h+g/8+o(g_0))/2}
 =2^{-5g/16+o(g_0)}\le 2^{-g/4}
$$
for all sufficiently large steps. The absolute tail event error is at most $2^{(-n/2+h+g/8)/2}\le2^{-7g/16}$. The sum of absolute errors inside $J$ is bounded by this event error plus $2Q(J)$. Taking half the combined sum and restoring the starts removed in (3) gives (1). This proves the quantitative estimate. Even at $g=g_0$, the exponent $g^2/(128an)$ is at least $n/(128a^2)$, which diverges.

# Selection and the scale of the transition

The simultaneous estimate was proved before imposing the other high-probability requirements of *Frobenius*. Intersecting with those events and preservation of the prescribed unrestricted solution orbit leaves a fraction $e^{-1/2}+o(1)$ by *Frobenius*, Section 6. There are at least $2^{(m-r)m}$ completions by taking graphs of linear maps from an $(m-r)$-space into a complementary $m$-space in $F/W$. This gives the stated count and permits the next step from each selection. The new family can therefore be chosen within the earlier family. This argument does not enlarge the range of shifts for a previously fixed arbitrary completion.

In particular the degree dichotomy of *Conditioned*, Section 5, still holds separately for every coefficient pair $b,c\ne0$ and every translate of each input. With the target specialized, intersect the Boolean rule on label pairs with $u_0+v_0=\operatorname{Tr}(b/c^2)$. If empty, the unit is derivable through degree $2(a+1)+1$. Otherwise the affine consequences through the earlier cap are the pullbacks of the affine forms vanishing on the compatible labels, and obtaining a reduced Boolean Gröbner basis requires iterative degree $\Omega((n/\log n)^{1/3})$ in every binary basis and order. This uses the same filtered-algebra result and span estimate as before. No additional degree hypothesis enters (1) or (2).

## When the target has fewer masks

Suppose $d=o(a)$. For every $I$ of size $k=O(n/a)$ we have $h\le1+kd=o(n)$. Each attainable cell then has
$$
 \log_2 L=n-h-1+o(1).
$$
Consequently, for each fixed $0<\xi<1/2$ the following statements hold as $n$ grows.

- If $k\le(1/2-\xi)n/a$, every shift set and attainable pattern has distance tending uniformly to zero on the selected spaces. Use (1) with $g\ge\xi n/2$ eventually.
- If $k\ge(1+\xi)n/a$, every populated cell has distance tending uniformly to one on **every** space, by (2) and $L\le2^n$. At $k=\lceil(1+\xi)n/a\rceil$ all attainable cells are populated. This size is available since $N=n/f$ and $a\to\infty$ with fixed $f$.

For example, fix $0<\epsilon<1$ and for a given space let $K_\epsilon$ be the largest integer at most $N$ such that the distance is at most $\epsilon$ for every shift set of size one through $K_\epsilon$ and every populated pattern. The selected spaces satisfy
$$
 \frac12\le\liminf\frac{aK_\epsilon}{n}
 \le\limsup\frac{aK_\epsilon}{n}\le1 .
$$
The upper bound holds for arbitrary sequences of spaces. This proves the order $n/a$ and leaves the sharp leading constant open. $\square$

# What the bounds measure

The sufficient condition spends $ak+o(n)$ bits on the typical count vectors and $h$ bits on the simultaneous choice over patterns. The second moment available from the plane comparison has size at most $2^{-n/2+o(n)}$ for $k=O(n/a)$. This is the source of the factor $1/2$ in the sufficient condition. The obstruction instead counts the actual number of sampled starts and uses that for $k$ of order $n/a$, typical product atoms have mass at most $2^{-(1-o(1))ak}$ by the same lower-tail argument with $\gamma\to0$ and $k\gamma^2\to\infty$. It does not show failure at the smaller constant.

All deterministic maps of the vector inherit the total variation upper bound. For ordered Boolean rules including diagonals, at most $kM$ starts can be affected, since a nonzero diagonal coordinate $x$ fixes the target to $x^2+b_0/x^2$. This adds at most $kM/L$ to the error. Absolute error tending to zero need not give relative error for rare simultaneous singleton events at this larger scale. The earlier relative estimate in *Frobenius* remains in its stated range.

The lower comparison is for selected spaces along a sparse field tower. The earlier degree claims depend on manuscripts still awaiting independent review. The support bound alone applies to any empirical law on at most $L$ vectors with the stated reference distribution.

# Reproducible checks

Run `python3 verify_threshold.py | diff - threshold-checks.txt` with Python 3.10 or newer and assertions enabled in the manuscript directory. The field of order 64 uses modulus 0x43, the curve has $A_2=0$, $b_0=1$, and coefficients $(1,16)$ and $(1,2)$ define the input and target labels.

Remove short orbits and targets hitting the seed spanned by 1 as in Section 3. There are 18 full-orbit starts. For the first one, two and three consecutive shifts, the checker uses respectively 4, 8 and 13 populated cells among these starts. It tests every cell on all 155 three-dimensional completions. For each of the resulting 3,875 histograms, it keeps count vectors of total at most two and collapses the remaining tail to a single outcome.

The reference masses on that finite alphabet are affine polynomials in $t=\exp(-k/2)$ with rational coefficients. After clearing denominators, the checker compares all three coefficients of the squared distance with the two-draw collision formula by exact integer arithmetic. It also checks the reference subtotals by total multiplicity, the binomial configuration count, the maximum atom estimate and overlap counts. Three numerical examples of the exponent inequalities include 36 support comparisons. These finite checks exercise identities in the proof. They do not test the existence of the asymptotic tower or resolve the leading constant.
