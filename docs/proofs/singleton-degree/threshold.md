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
