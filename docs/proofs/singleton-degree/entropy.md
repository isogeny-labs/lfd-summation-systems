# Entropy and relative entropy in the marked Gaussian window

Use the setup of *Geometric*. The empirical law $P_U$ samples one of $L$ starts uniformly on the **same** selected space $U$. Its nonzero probabilities are multiples of $1/L$, so every observation has empirical information at most $\ell=\log_2 L$. We show that truncating the reference information at this level predicts the empirical information in mean absolute error, even at the transition where total variation stays bounded away from zero.

## Laws and statement

Throughout, logarithms in information quantities are to base two. Write $F=\mathbb F_q$, $q=2^n=M^2$, $n=2m$, $\sigma(c)=c^{2^f}$ with $f$ fixed dividing $n$. Use the curve $Y^2+cY=c^3+A_2c^2+b_0$ defined over $\mathbb F_{2^f}$, $b_0\ne0$. Take the binary trace lists $H,T$ of *Geometric*, of lengths $a+1,d+1$ with first coefficient one. Assume $a\to\infty$, $a\le n^{0.03}$ and $d=o(a)$.

A setting specifies $k\sim n/a$ shifts $I\subseteq\mathbb Z/(n/f)\mathbb Z$ and an attainable target pattern $\mathbf z$. There are $L=2^{n-o(n)}$ nonzero rational target coordinates $c$ with $(T(\sigma^ic))_{i\in I}=\mathbf z$. At each target $c'=\sigma^ic$ count the unordered pairs of distinct $x,y$ in a binary $m$-space $U$ satisfying
$$
 x^2y^2+c'xy+(c')^2(x+y)^2+b_0=0
$$
by mark $[H(x),H(y)]$. Write $v$ for the resulting count vector across all shifts and $|v|$ for its total.

In the reference law $Q$ all coordinates are independent Poisson. With $s=2^{a+1}$ the means for marks $[u,w]$ are $2/s^2$ for unequal labels and $1/s^2$ for equal labels, subject to $u_0+w_0=(z_i)_0+\operatorname{Tr} A_2$. Other means vanish. Every actual solution obeys that restriction. Indeed taking traces after division by $(c')^2$ in the summation equation cancels the terms in $xy/c'$ and leaves $\operatorname{Tr}(x+y)=\operatorname{Tr}(b_0/(c')^2)$. The elliptic equation gives the required right side. Thus $P_U\ll Q$ even for starts in short orbits and targets with seed solutions.

Put $J(v)=-\log_2 Q(v)$ on the support of $Q$, and let $\mathcal H,\mathcal V$ be its exact mean and variance there, as in *Window*, (5). Write $I_U(v)=-\log_2 P_U(v)$ on the support of $P_U$.

**Theorem.** Prescribe $D\ge1$ settings before completing the space, with common masks, uniform $k\sim n/a$ and $D=o(\sqrt k)$. Along the tower of *Geometric*, at least $2^{n^2/4-O(n^{1.96})}$ choices extending the preceding space retain its conclusions and satisfy, simultaneously,
$$
 \begin{aligned}
 \mathbb E_{P_U}|I_U-\min(J,\ell)|&=o(1),\\
 H(P_U)&=\mathbb E_Q\min(J,\ell)+o(1),\\
 D_{\rm KL}(P_U\Vert Q)&=\mathbb E_Q(J-\ell)_++o(1).
 \end{aligned}
$$
The errors are additive in bits. The forward divergence is finite. The reverse divergence is infinite because $P_U$ has finite support and the reference total has law $\operatorname{Pois}(k/2)$.

# Local collision estimates

Draw a uniform completion of the seed $W$ of *Geometric* to $U$, with $r=\dim W=O(n^{0.96})$, $R=2^r$. A regular start has full orbit and no solution in $W^2$ at any of its targets. For each regular start use the thinning in *Geometric*, Section 2. A good start is regular, has no discarded solution in $U^2$ and its contained retained planes are internally direct. The expected fraction of starts failing these tests is at most $2^{-n/2+o(n)}$.

Let $P'$ count only good starts, still dividing by $L$. For any set $B$ of vectors of total at least $\lceil0.45k\rceil$, put $p_v=P'(v)$ and $q_v=Q(v)$. Uniformly in $B$,
$$
 \begin{aligned}
 \mathbb E_U\sum_{v\in B}p_v(Lp_v-1)&\le L\sum_{v\in B}q_v^2+e^{-\Omega(k)},\\
 L\mathbb E_U\sum_{v\in B}(p_v-q_v)^2&\le Q(B)+e^{-\Omega(k)}.
 \end{aligned} \tag{1}
$$

To prove the first inequality, the left side counts ordered collisions of **different** good starts with common value in $B$, divided by $L$. The contribution from disjoint lists is at most $L\sum_{v\in B}q_v^2+L2^{-1.01n}$ by *Geometric*, (3). There are at most $Lk^2$ ordered pairs with overlapping lists.

For a pair of distinct regular starts with overlap, write the second as $\sigma^b c$ for the first start $c$, with $b\ne0$ modulo $N=n/f$. Since $c$ has full orbit, the indices in $I\cup (I+b)$ name distinct targets. Put an edge from $i$ to $i+b$ for every $i\in I$. In this loopless directed graph every vertex has at most one incoming and one outgoing edge. Greedily selecting an edge and removing every incident edge removes at most three edges at each step, even for a pair of opposite edges. Hence at least $k/3$ selected edges have mutually disjoint endpoints.

Equality of the two vectors implies equality of the total counts at the two endpoints of each selected edge. Apply *Frobenius*, (3), to the union of at most $2k=o(n)$ distinct targets. Its explicit bound is $2^{-n/2+o(n)}$ here, and regularity excludes seed solutions. Under the comparison law the totals are independent Poisson variables of mean $1/2$. For two such variables the equality probability is at most the largest atom $e^{-1/2}$. The probability of a collision, even without requiring goodness, is at most
$$
 e^{-k/6}+2^{-n/2+o(n)} .
$$
After multiplication by $k^2$ the overlap contribution is still $e^{-\Omega(k)}$.

For the second inequality restore the identical starts, adding $\mathbb E_U P'(B)=Q(B)+O(2^{-n/2+o(n)})$. Replacing $\mathbb E_U p_v$ by $q_v$ in the mixed term costs at most
$$
 2L\sup_{v\in B} q_v\,\|\mathbb E_U P'-Q\|_1
 \le 2^{n-0.9n-n/2+o(n)}
$$
by *Geometric*, (2). This proves (1).

# Information at the observed atoms

Let $C$ be the band $\lceil0.45k\rceil\le |v|\le k$ in the support of $Q$. The Berry–Esseen estimate of *Window*, (7), and $\sqrt{\mathcal V}\sim a\sqrt{2k}$ imply
$$
 \sup_y Q\{y\le J\le y+1\}=O(k^{-1/2}). \tag{2}
$$
Indeed the corresponding standard normal interval has length $1/\sqrt{\mathcal V}$, and both endpoint errors are $O(k^{-1/2})$ using a left limit at the lower endpoint. We allow atoms on either boundary.

Write $j_v=\min(J(v),\ell)$. We first estimate
$$
 \mathbb E_U\sum_{v\in C}p_v|-\log_2 p_v-j_v|,
$$
interpreting the summand at zero as zero. Set $\gamma=\log_2 e$.

## Rare atoms

When $Lq_v<1$, $j_v=\ell$. If $p_v>0$ then $Lp_v$ is a positive integer. Hence the summand is $p_v\log_2(Lp_v)\le\gamma p_v(Lp_v-1)$. By the first bound of (1) its expected sum over these atoms in $C$ is at most
$$
 \gamma\mathbb E_Q\left[2^{\ell-J}1_{\{J>\ell\}}\right]+e^{-\Omega(k)}
 =O(k^{-1/2}).
$$
To see the last estimate, on $h<J-\ell\le h+1$ use $2^{-h}$ and (2), then sum over integers $h\ge0$. Subtracting identical starts in (1) avoids a constant error here.

## Heavy atoms

For $Lq_v\ge1$ we have $j_v=J(v)$. For $p\ge0$, $q'>0$,
$$
 p|\log_2(p/q')|\le
 \gamma\left(|p-q'|+\frac{(p-q')^2}{q'}\right).
$$
For $p\le q'$ use $p\ln(q'/p)\le q'-p$ by continuity at zero. For $p>q'$ use $\ln(p/q')\le p/q'-1$.

Partition these atoms in $C$ into $B_h$ with $2^h\le Lq_v<2^{h+1}$ for integers $h\ge0$. Write $u_h=Q(B_h)$, so $|B_h|\le L2^{-h}u_h$. From the second bound of (1) with the same error $\delta=e^{-\Omega(k)}$ for all sets,
$$
 \begin{aligned}
 \mathbb E_U\sum_{B_h}\frac{(p_v-q_v)^2}{q_v}
   &\le 2^{-h}(u_h+\delta),\\
 \mathbb E_U\sum_{B_h}|p_v-q_v|
   &\le 2^{-h/2}\sqrt{u_h(u_h+\delta)} .
 \end{aligned}
$$
The latter follows by Cauchy–Schwarz over atoms and completions. Since $u_h=O(k^{-1/2})$ by (2), both bounds are summable with total $O(k^{-1/2})$. We applied the error in (1) once per set, avoiding a separate error for every atom.

## Restoring the full empirical law

Write $P_v=P_U(v)$. The expected empirical mass outside $C$ is $e^{-\Omega(k)}$ by the Poisson tails, *Geometric*, (2), and the expected missing mass of $P'$. On the empirical support both $I_U$ and $j_v$ lie in $[0,\ell]$, with $\ell\le n$. In $C$ the part weighted by $P_v-p_v$ therefore costs at most $\ell(P_v-p_v)$. For the remaining part the logarithm changes by at most
$$
 p_v\log_2(P_v/p_v)\le\gamma(P_v-p_v)
$$
after weighting, again with zero contribution when $p_v=0$. The expected total missing mass is at most $2^{-n/2+o(n)}$. Combining the bounds gives
$$
 \mathbb E_U\mathbb E_{P_U}|I_U-\min(J,\ell)|=O(k^{-1/2}). \tag{3}
$$

# Replacing the empirical average by the reference average

We will use the following estimate for both $g=\min(J,\ell)$ and $g=(J-\ell)_+$:
$$
 \mathbb E_U\big|\mathbb E_{P_U}g-\mathbb E_Q g\big|=e^{-\Omega(k)}. \tag{4}
$$
The second function is unbounded, so total variation alone would be insufficient.

## Control of large counts including the seed

For any fixed nonzero rational target let $S$ count its off-diagonal orbits in $U^2$. Uniformly in the target,
$$
 \mathbb E_U S^2\le (16R^2+48R/M+2)^2. \tag{5}
$$
Indeed choose one order per orbit and count ordered pairs of representatives, allowing repetition. Start with the zero space in $F/W$ and successively add the two coordinates of each representative. Before each of the two steps the span has dimension at most two, with preimage of size at most $4R$. For a rank increment zero both coordinates are in that preimage, giving at most $16R^2$ choices. For increment one some coordinate or their sum belongs to the preimage, giving at most $48R$ choices by the line bound. For increment two the total number of choices is at most $2q$ by the quadratic fibers. The joint containment probability is at most $M^{-(j_1+j_2)}$ for increments $j_1,j_2$, by *Frobenius*, Section 3. Multiplying the two weighted sums proves (5), with no independence assumption. This includes solutions entirely in the seed.

For the full observation, Cauchy–Schwarz gives
$$
 \mathbb E_U\mathbb E_{P_U}|v|^2\le k^2(16R^2+48R/M+2)^2=2^{o(k)}
$$
since $k\sim n/a$ and $r=O(n^{0.96})=o(k)$. This applies even when the target list repeats. On the empirical support each count is at most $|U|^2=q$, so
$$
 J(v)\le (k/2)\gamma+(2a+2+n)|v|
$$
by bounding the logarithm of each factorial by $n$ times its count. Thus $\mathbb E_U\mathbb E_{P_U}J^2\le 2^{o(k)}$. Under $Q$, $\mathbb E_Q J^2=\mathcal H^2+\mathcal V=O(n^2)$ by *Window*. Cauchy–Schwarz against the corresponding probabilities of $C^c$ now bounds both expected contributions of $J$ off $C$ by $e^{-\Omega(k)}$.

## Concentration on the band

Take any deterministic function $b$ supported on $C$ with $|b|\le1$ and center it by its $Q$-mean. Expand the square below using two independent starts drawn conditionally on the same $U$:
$$
 \mathbb E_U\left(\mathbb E_{P_U}b-\mathbb E_Q b\right)^2
 \le 2^{-n/2+o(n)}. \tag{6}
$$
Indeed irregular starts and pairs with overlapping target lists together have probability at most $2^{-n/2+o(n)}+k^2/L$ and the centered product has absolute value at most four. For the other pairs, *Frobenius*, (3), compares the joint law to $Q\otimes Q$ within $2^{-n/2+o(n)}$ in total variation. The centered product has mean zero under that product law.

On $C$, both choices of $g$ are bounded by $(k/2)\gamma+(2a+2+\log_2 k)k$, using the factorial bound with counts at most $k$. Apply (6) after truncating to $C$ and dividing by this polynomial bound. Taking square roots and restoring the tails proves (4).

# Selection and the Gaussian profile

For each setting let $A_U$ be the sum of the mean absolute error in (3) for this space and both absolute differences inside (4). Then
$$
 \begin{aligned}
 |H(P_U)-\mathbb E_Q\min(J,\ell)|&\le A_U,\\
 |D_{\rm KL}(P_U\Vert Q)-\mathbb E_Q(J-\ell)_+|&\le A_U .
 \end{aligned}
$$
For the second line use $D_{\rm KL}(P_U\Vert Q)=\mathbb E_{P_U}(J-I_U)$. These comparisons retain the exact information, including repeated marks and factorial terms.

Let $k_{\min}$ be the smallest shift count in the family. The expected sum of all $A_U$ is $O(D/\sqrt{k_{\min}})$. By Markov's inequality, with probability $1-o(1)$ each is at most $(D/\sqrt{k_{\min}})^{1/2}=o(1)$. This event intersects the earlier selections of *Geometric*, including preservation of the prescribed orbit, in a fraction $e^{-1/2}+o(1)$ of completions. There are at least $2^{m(m-r)}$ completions by counting graphs in the quotient, proving the claimed abundance. Each selected space can be used at the next step.

In particular the degree dichotomy of *Conditioned* is retained. For arbitrary offsets and nonzero coefficients $b_*,c$, intersect the allowed input labels after target specialization with $u_0+w_0=\operatorname{Tr}(b_*/c^2)$. An empty intersection gives a unit through degree $2(a+1)+1$. Otherwise the earlier description of affine consequences through the cap and the iterative Boolean degree lower bound $\Omega((n/\log n)^{1/3})$ for a reduced basis hold for every binary basis and monomial order. The entropy estimates concern the zero-offset counts on the fixed curve. $\square$

## Normalized loss

Write $\varphi,\Phi$ for the standard normal density and distribution function,
$$
 w=(\ell-\mathcal H)/\sqrt{\mathcal V},\qquad
 G(w)=\varphi(w)-w(1-\Phi(w)).
$$
On the selected spaces,
$$
 \begin{aligned}
 (\mathcal H-H(P_U))/\sqrt{\mathcal V}&=G(w)+o(1),\\
 D_{\rm KL}(P_U\Vert Q)/\sqrt{\mathcal V}&=G(w)+o(1),\\
 (\ell-H(P_U))/\sqrt{\mathcal V}&=G(-w)+o(1).
 \end{aligned}
$$
In fact for $Z=(J-\mathcal H)/\sqrt{\mathcal V}$ under $Q$, the difference of $\mathbb E(Z-w)_+$ from its normal counterpart is the integral over $[w,\infty)$ of the difference of survival functions. On $[-B,B]$ the absolute integral is $O(B/\sqrt k)$ by *Window*, (7). On both tails together it is at most $2/B$ by integrating the two absolute-value tails and using the unit second moments. Taking $B=k^{1/4}$ gives $o(1)$ uniformly even for varying $w$. The normal integral is $G(w)$ and $w+G(w)=G(-w)$. This proves the formulas. In particular the loss at $w\to0$ is asymptotic to $\sqrt{\mathcal V/(2\pi)}$ bits.

Only the expectations with the exact reference law give the additive $o(1)$ guarantee here. The normal approximation gives normalized errors. Simultaneous additive accuracy over every possible shift set remains open. The preceding geometric and degree arguments await independent review.

# Reproducible checks

Run `python3 verify_entropy.py | diff - entropy-checks.txt` from the manuscript directory with Python 3.10 or newer and assertions enabled.

- The shift test enumerates all nonempty subsets and nonzero translations in cyclic groups of orders two through twelve with overlap. All 73,554 graphs admit the stated greedy matching. Of these, 4,368 include opposite edges and 274 attain the bound.
- The information test uses sample sizes one through sixteen, atom masses $j/64$ for $1\le j\le64$, all empirical counts and all retained subcounts. It checks the inequalities before and after restoration in 61,952 cases, including 222 threshold ties, with floating-point tolerance $10^{-12}$.
- For the reference probabilities $(1,2,3,4)/10$ all 5,460 ordered independent samples of sizes one through six verify the exact identities $\mathbb E p_v(Lp_v-1)=(L-1)q_v^2$ and $L\mathbb E(p_v-q_v)^2=q_v(1-q_v)$ by rational arithmetic. This calibrates the identical-start term in a separate independent model.
- Over the field of order 64 with modulus `0x43`, $A_2=0$ and $b_0=1$, consider the zero seed and the binary spans of $(1)$ and $(1,2)$. At all 27 nonzero rational targets the second moments computed by joint rank agree with direct enumeration over the respective 1,395, 155 and 15 completions. The check includes rank-zero pairs and short orbits.

The checks exercise finite identities. They do not verify the limiting estimates.
