# Second-order bounds for marked solution counts

The leading threshold of *Sharp* is $k\sim n/a$. We ask how the approximation changes near that threshold. There are two distinct questions. How accurately could **any** empirical distribution with $L$ equally weighted samples approximate the reference law? How accurately can the **geometric** samples coming from a common binary space do so? We give the limiting profile for the first question and one-sided estimates for the second.

## The laws

Fix an ordinary curve $E:Y^2+xY=x^3+A_2x^2+b_0$ over $\mathbb F_{2^f}$, with $b_0\ne0$ and $f$ fixed. In a field $F=\mathbb F_q$ on the tower of *Conditioned*, write $q=2^n=M^2$, $n=2m$, $N=n/f$ and $\sigma(c)=c^{2^f}$. For absolute trace $\operatorname{Tr}$, use
$$
 H(x)=(\operatorname{Tr}(\lambda_jx))_{j=0}^a,\qquad
 T(c)=(\operatorname{Tr}(\mu_jc))_{j=0}^d ,
$$
with $\lambda_0=\mu_0=1$ and each coefficient list binary independent. Prescribe the lists before choosing a binary $m$-space $U$. Assume $a\to\infty$, $a\le n^{0.03}$ and $d=o(a)$.

For a nonzero rational target coordinate $c$ count the unordered pairs of distinct inputs in $U$ satisfying
$$
 x^2y^2+cxy+c^2(x+y)^2+b_0=0 .
$$
Let $Z_c$ classify these solutions by the multiset $[H(x),H(y)]$, called a mark. Write $s=2^{a+1}$ for the number of labels and $p=s(s+1)/2$ for the number of marks.

Consider $I\subseteq\mathbb Z/N\mathbb Z$ of size $k\sim n/a$. Let $h$ be the binary rank on $F$ of $T_I(c)=(T(\sigma^ic))_{i\in I}$, and take a pattern $\mathbf z$ in its image. For a uniform start among the $L$ nonzero rational target coordinates with $T_I(c)=\mathbf z$, let $P_U$ denote the law of $(Z_{\sigma^ic})_{i\in I}$. By *Frobenius*, Section 2,
$$
 h\le1+kd=o(n),\qquad L=2^{n-h-1}+O(2^{n/2}),\qquad
 \log_2 L=n-h-1+o(1). \tag{1}
$$
These are counts of starts, including those in short orbits.

The reference $Q$ is the product of independent Poisson counts at all shifts and marks. At position $i$ let $\tau_i=(z_i)_0+\operatorname{Tr}A_2$. A mark $[u,v]$ has mean zero unless $u_0+v_0=\tau_i$. The positive means are
$$
 \ell=2/s^2\quad(u\ne v),\qquad \ell'=1/s^2\quad(u=v).
$$
All $\tau_i$ are equal for actual patterns by trace invariance. We allow mixed classes in the calculations for the abstract product.

## Results

Write $\mathcal H$ and $\mathcal V$ for the mean and variance of $-\log_2 Q(X)$ under $X\sim Q$, and let $\Phi$ be the standard normal distribution function. Put
$$
 c_*=\frac{1+\log_2 e}{2},\qquad
 w_L=\frac{\log_2 L-\mathcal H}{\sqrt{\mathcal V}}.
$$

**Theorem 1 (sample-size limit).** Uniformly in the trace classes, $\mathcal H=k(a+c_*+o(1))$ and $\mathcal V\sim 2ka^2$. Section 2 gives exact formulas. Among all empirical distributions $P$ of $L$ equally weighted observations, allowing repetitions,
$$
 \inf_P d_{\rm TV}(P,Q)=1-\Phi(w_L)
 +O\left(\frac{1+(\log_2 k)/a}{\sqrt k}\right). \tag{2}
$$
This holds uniformly in positive integers $L$. It gives a lower bound, up to the stated error, for every geometric $P_U$.

**Theorem 2 (selected spaces).** Along the same nested construction, there is an absolute $C$ such that the error $d_{\rm TV}(P_U,Q)$ tends to zero simultaneously in all cells and shift sets with
$$
 n-ak\ge C k(\log_2 a+d). \tag{3}
$$
For a prescribed sequence of individual shift sets and patterns the sufficient condition improves to
$$
 n-ak\ge h+C k. \tag{4}
$$
In particular the margin in (4) is $O(k)$ for $h=O(k)$. The same spaces can satisfy both conclusions while retaining the abundance, degree dichotomy and prescribed orbit of *Sharp*. Neither claim identifies a Gaussian profile for those spaces.

# Information content of the product

Let $k_0$ be the number of shifts with $\tau_i=0$. At a shift with $\tau_i=1$ there are $s^2/4$ unordered compatible unequal pairs and no equal pairs. At $\tau_i=0$ there are $2\binom{s/2}2=s^2/4-s/2$ compatible unequal pairs and $s$ equal ones. Thus the multiplicities of the two positive means are
$$
 m_1=ks^2/4-k_0s/2,\qquad m_2=k_0s,\qquad
 m_1\ell+m_2\ell'=k/2 .
$$

For $V\sim\operatorname{Pois}(x)$ let $b_x=\log_2(1/x)$, $g(j)=\log_2(j!)$, and define
$$
 A_x=\mathbb E g(V),\qquad B_x=\mathbb E g(V)^2,\qquad
 D_x=\mathbb E\log_2(V+1).
$$
These are absolutely convergent series with weights $e^{-x}x^j/j!$. The information of a single count is $x\log_2 e+b_x V+g(V)$. Using $\mathbb E[Vg(V)]=x\mathbb E g(V+1)$ gives
$$
 \begin{aligned}
 H_x &= x(\log_2 e+b_x)+A_x,\\
 V_x &= xb_x^2+2b_x xD_x+B_x-A_x^2,\\
 \mathcal H &= m_1H_\ell+m_2H_{\ell'}
   =k(a+c_*)+k_0/s+m_1 A_\ell+m_2 A_{\ell'},\\
 \mathcal V &= m_1V_\ell+m_2V_{\ell'} .
 \end{aligned} \tag{5}
$$
Here $\mathbb E g(V)^2$ denotes the second moment. The correction $k_0/s$ arises from the extra bit per occurrence of a repeated mark. Each positive mean contributes the factorial term, even for unequal labels.

For $0<x\le1/2$ the first nonzero term of $A_x$ occurs at two, giving $A_x=x^2/2+O(x^3)$. Also $B_x=O(x^2)$ and $D_x=O(x)$, by bounding the remaining factorial series at $1/2$. Consequently
$$
 \begin{aligned}
 \mathcal H&=k(a+c_*)+k_0/s+
 \frac{k}{2s^2}-\frac{k_0}{2s^3}+O(k/s^4),\\
 \mathcal V&=\frac{k}{2}(2a+1)^2+\frac{k_0}{s}(4a+3)+O(ka/s^2).
 \end{aligned} \tag{6}
$$
In the first line, the quadratic contribution is $(m_1\ell^2+m_2{\ell'}^2)/2$. The leading variance is $2ka^2(1+o(1))$. For centering the transition one should use (5) if the residual in a truncated expansion is comparable to $a\sqrt k$. For example when $k_0=k$, dropping the $k/s$ term alone moves the center by many standard deviations if $\sqrt k/(as)\to\infty$.

## A uniform central limit estimate

Group the information by shift. Within one shift the sum $Y$ of all counts is Poisson of mean $1/2$. The sum of their log-factorials is at most $\log_2(Y!)$ by the multinomial coefficient. Hence the entire information at a shift is nonnegative and bounded by
$$
 \tfrac12\log_2 e+(2a+2)Y+\log_2(Y!).
$$
Its centered third absolute moment is $O((a+1)^3)$ uniformly in the trace class, by finiteness of all moments of $Y$. The $k$ shift contributions are independent. The Berry–Esseen inequality for independent summands and (5) now give
$$
 \sup_{u\in\mathbb R}
 \left|\Pr\left\{\frac{-\log_2 Q(X)-\mathcal H}{\sqrt{\mathcal V}}
 \le u\right\}-\Phi(u)\right|=O(k^{-1/2}). \tag{7}
$$
No independence of the actual conjugate targets is used in this calculation.

# The best law with a finite number of samples

For any countable law $Q$ put $J=-\log_2 Q(X)$ for $X\sim Q$. Write $E_L(Q)$ for the infimum in (2). For every $b>0$,
$$
 \Pr(J>\log_2 L+b)-2^{-b}
 \le E_L(Q)\le
 \Pr(J>\log_2 L-b)+2^{-b}. \tag{8}
$$
Indeed, a set of at most $L$ atoms can capture at most $2^{-b}$ mass from the event on the left. Test the complement of the empirical support in total variation. For the upper bound retain atoms with $Q(x)\ge 2^b/L$. There are at most $L2^{-b}$ such atoms. Assign $\lfloor LQ(x)\rfloor$ observations to each and allocate the rest arbitrarily. The lost overlap $\sum_x(Q(x)-P(x))_+$ is at most the discarded mass plus $2^{-b}$. This is total variation.

Take $b=(\log_2 k)/2$ for $k>1$. Using (7) in (8) and the bounded normal density costs at most $O(k^{-1/2}+b/\sqrt{\mathcal V})$. This proves (2) and Theorem 1. In particular if $w_L\to w$ in the extended real line, the best empirical error tends to $1-\Phi(w)$.

## Consequences for the geometric sample

By (1), every space has distance at least $1-\Phi((n-h-1-\mathcal H)/\sqrt{\mathcal V})-o(1)$. If $n-ak-h\le(c_*-\epsilon)k$ for any fixed $\epsilon>0$, this distance tends to one since $\sqrt k/a\to\infty$ under the mask growth assumption. More generally, vanishing distance requires $(n-h-1-\mathcal H)/\sqrt{\mathcal V}\to+\infty$. If that ratio tends to $+\infty$, (2) guarantees an accurate **unrestricted empirical law**, with no assertion that it comes from a subspace.

The window in sample-size bits has scale $\sqrt{\mathcal V}\sim a\sqrt{2k}$. To express this in shifts, consider a family with $h$ constant across the sizes under comparison and the same trace class throughout. With $H_*=\mathcal H/k$ and $V_*=\mathcal V/k$ fixed at that step put $k_*=(n-h-1)/H_*$. If
$$
 k=k_*+u\sqrt{k_* V_*}/H_*+o(\sqrt{k_*})
$$
for fixed $u$, then $w_L\to-u$ and $E_L(Q)\to\Phi(u)$. The shift scale here is asymptotic to $\sqrt{2k_*}$. Trace-only target masks give $h=1$ for every nonempty set. When ranks change with $I$, the formula in bits accounts for that variation directly.

# Quantifying the comparison for actual spaces

We keep the seed $W$ of *Sharp*, of dimension $r=O(n^{0.96})$, and draw a uniform completion of dimension $m$. All estimates here hold for $n/(2a)\le k\le 2n/a$. Thus
$$
 r+a+\log_2 n=o(k),\qquad k=o(n),\qquad h\le1+kd=o(n).
$$
In particular $2^{O(r+a+\log n)}=2^{o(k)}$. We give deliberately loose numerical constants to distinguish terms of order $k$ in the exponent from terms of order $k\log a$.

## Keeping the exponential factors

As in *Sharp*, discard starts with short orbits and those hitting a seed solution. Among the remaining starts, thin rank-one points and repeated planes in each list before counting. Let $P$ denote the resulting empirical law. For two lists with disjoint target sets denote the thinned vectors by $X_1,X_2$. For any set $\mathcal B$ of vectors of total at least an integer $0\le b\le k$, the estimates used below are
$$
 \begin{aligned}
 \mathbb E d_{\rm TV}(P,P_U)&\le 2^{-n/2+h+4096k},\\
 d_{\rm TV}(\mathcal L(X_1,X_2),Q\otimes Q)&\le 2^{-n/2+4096k},\\
 \left|\Pr(X_1=X_2\in\mathcal B)-\sum_{v\in\mathcal B}Q(v)^2\right|
 &\le 2^{4096k}\big(2^{-n}+2^{-n/2-2ab}\big).
 \end{aligned} \tag{9}
$$
The second bound also holds for one list against $Q$. Here the probability is over the completion. The pair belongs to a common target pattern, so both reference laws are $Q$.

We detail the constants in the earlier proof. The loss of starts is at most $(nM+2k2^{2r})/L\le 2^{-n/2+h+o(k)}$. This is the source of the rank term in the first line of (9). The thinning loss on retained starts is $2^{-n/2+o(k)}$ by the line and duplicate counts of *Sharp*, Section 2. The unconditioned one-list and two-list comparisons use (3) of *Frobenius* with $j\le2k$, at most $\exp(192k)2^{o(k)}$ multiplying $2^{-n/2}$.

For the third line of (9), write $R=2^r$. The following are the factors of the exponential sums in *Sharp*, Sections 3–5.

- By the uniform cell count, one mark at one position has at most $3q/s^2$ representatives eventually. The matched-prefix estimate (4) of *Sharp* has factor $\exp((6A^2+4A)k)$ multiplying $s^{-2b}$. The largest weight needed is $A=12$, from $3^l$ for subsets and $4^l$ for the line count at length $l$. This gives $\exp(912k)$. The containment deficit uses only $A=8$. Moving from $b$ to $(b-6)_+$ costs at most $s^{12}=2^{o(k)}$.
- At a first failure without containment, the deficient list sum uses $2^l(4kq)^{l-1}24kR4^l/(q^l l!)$. The exponential sum is bounded by $\exp(32k)$ times $2^{o(k)}R/q$.
- For a zero increment, the weighted prefix sum has factors $3^l(2k)^{l+1}16^l(2q)^{l-1}/(l!q^l)$ times $17R^2$. For two increments of one the factors are $(4kq)^l(24kR4^l)(48kR4^l)/(l! M^{2l+2})$. Their exponential factors are at most $\exp(192k)$ and $\exp(64k)$ respectively, multiplying $2^{-n+o(k)}$.
- In the exchange case the sum has factors $(2k)^{l+2}36lR^3 2^{6l}64(2q)^{l-1}/(l! M^{2l+1})$. Its bound is $\exp(256k)2^{-3n/2+o(k)}$ using $\sum l x^l/l!=xe^x$.
- The matched inversion uses the preceding weighted sums additively. Changing the means on the matched diagonal costs the sum of mean changes times a maximum atom, with maximum atom at most $(3/s^2)^b$. Merging coincident planes across two lists costs $2^{-n+o(k)}$.

These estimates use the matching and binary exchange arguments proved in *Sharp*. No additional exponential factor is needed for the number of marks. Since $912\log_2 e<1400$, the common constant 4096 in (9) absorbs the displayed losses for large steps.

## A finite margin in the exponent

Take $\mathcal B$ to be the band of totals between
$$
 b=\lfloor k/2-k/a\rfloor,\qquad B=\lceil k/2+k/a\rceil
$$
for sufficiently large $a$. The reference total is Poisson of mean $k/2$, giving $Q(\mathcal B^c)\le 2\exp(-k/(2a^2))$ by the two Chernoff bounds of *Threshold*. The exponent diverges because $k/a^2\gg n/a^3$. Also
$$
 \log_2|\mathcal B|\le B\log_2(e(1+kp/B))\le ak+10k,
 \qquad 2ab\ge ak-3k .
$$
Indeed $k/B\le2$, $\log_2(e(1+2p))\le 2a+5$, and $a=o(k)$.

The overlap probability of two retained lists is at most $k^2$ divided by the retained population, hence at most $2^{-n+h+o(k)}$. Expand the pooled squared error as in *Sharp*, Section 6. Its first term is the probability of a collision in $\mathcal B$. The cross term uses the one-list bound multiplied by the maximum reference atom in the band, at most $2^{-2ab}$. Using (9) on disjoint lists and the trivial bound on overlaps gives
$$
 \mathbb E\sum_{v\in\mathcal B}(P(v)-Q(v))^2
 \le 2^{4100k}\left(2^{-n}+2^{-n/2-2ab}+2^{-n+h}\right).
$$
Cauchy–Schwarz and the band size imply
$$
 \mathbb E\left(\sum_{v\in\mathcal B}|P(v)-Q(v)|\right)^2
 \le 2^{4200k}\left(2^{-n+ak+h}+2^{-n/2}\right). \tag{10}
$$
A separate expansion of the squared error for the single tail event, using the ordinary two-list comparison, bounds $\mathbb E|P(\mathcal B^c)-Q(\mathcal B^c)|^2$ by $2^{-n/2+4200k}$. The overlap term fits since $h=o(n)$.

By Markov's inequality, except on an event of probability at most
$$
 2^{4300k}\left(2^{-n+ak+h}+2^{-n/2+h}\right), \tag{11}
$$
the band sum, the absolute tail event error and the distance in the first line of (9) are all at most $2^{-k}$. The individual tail errors sum to at most twice the reference tail plus the event error. Thus
$$
 d_{\rm TV}(P_U,Q)\le 3\cdot 2^{-k}+2\exp(-k/(2a^2)). \tag{12}
$$
The deterministic reference tail in (12) never enters the union bound.

## Simultaneous selection

For one prescribed shift set and attainable pattern the probability in (11) vanishes if $n-ak\ge h+5000k$. For all choices at a fixed size, there are at most $(en/k)^k$ shift sets and $2^h$ patterns for each set of rank $h$. Summing (11) over the settings satisfying
$$
 n-ak\ \ge\ 2h+k\log_2(en/k)+5000k \tag{13}
$$
costs at most $2^{-700k}$ for the first summand. For the second the total is at most $2^{-n/2+o(n)}$ since $h\le1+kd=o(n)$ and $k\log_2(en/k)=o(n)$. There are at most $n$ sizes to consider and $k\ge n/(2a)$. Hence the combined failure probability is $o(1)$. Condition (3) with $C=6000$ guarantees (13), using $n/k\le2a$ and $h\le1+kd$. The same constant works in (4).

Intersect these events with the earlier high-probability requirements of *Sharp*. Retaining the prescribed unrestricted solution orbit has probability $e^{-1/2}+o(1)$. Since the number of completions is at least $2^{(m-r)m}$, we retain at least $2^{n^2/4-O(n^{1.96})}$ choices at every sufficiently late step, each usable in the next step. This proves Theorem 2.

The degree dichotomy of *Conditioned* is unchanged. For any nonzero coefficients $b,c$ and offsets, specialize the target data and intersect the allowed label pairs with $u_0+v_0=\operatorname{Tr}(b/c^2)$. An empty intersection gives a unit through degree $2(a+1)+1$. Otherwise the affine consequences through the earlier cap are the pullbacks of affine forms vanishing on the compatible label pairs. In the iterative Boolean model obtaining a reduced basis then requires degree $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. This applies separately to the systems and uses the earlier filtered-algebra proof. $\square$

# What remains open

For a prescribed cell with $h=O(k)$ the geometric sufficient condition and the universal obstruction both have a correction of order $k$ in sample-size bits. The numerical constants are far apart. The simultaneous upper bound on error pays additionally for the number of shift sets and label patterns. The profile (2) is optimal over unrestricted empirical samples and supplies a converse for every space. The rounding construction does not produce solution counts on a common binary space. Whether actual spaces reach that profile, and what extra price is necessary for simultaneous control, remain open here. The construction uses a sparse tower. The mathematical arguments, including the earlier degree input, await independent review.

# Reproducible checks

Run `python3 verify_window.py | diff - window-checks.txt` with Python 3.10 or newer. Leave assertions enabled. The script uses only the standard library.

- For $a=1,2,4,8,12$ it evaluates the two trace classes by direct log probabilities and independently by the shifted Poisson series in (5), using counts zero through 27 and relative tolerance $10^{-13}$. It evaluates the zero atom using `log1p` and `expm1` to avoid cancellation. At $a=8$ the per-shift entropies are approximately 9.223303 and 9.221349 bits for trace classes zero and one.
- For finite examples the checker conditions the product on a bounded total and normalizes the rational weights exactly. It verifies the optimal rounding rule by enumerating 14,551 sample allocations. For an atom of mass $q_i$, each of the first $\lfloor Lq_i\rfloor$ observations gains $1/L$ in overlap. The next gains its fractional remainder divided by $L$ and subsequent observations give no further gain. Thus the largest remaining fractions give an optimal allocation. The checker also compares this optimum with both inequalities of (8) for 84 parameter choices.
- Nine numerical examples check the band rounding and that the stated uniform margin covers the rank and shift selection costs. These are arithmetic illustrations, independent of the tower.

The printed standard deviations and entropies are numerical approximations. The checks do not certify the asymptotic statements or the previous filtered-algebra argument.
