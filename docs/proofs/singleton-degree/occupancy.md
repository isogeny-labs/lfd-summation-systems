# Occupancy and rounding in pooled geometric samples

Use the sampling model of *Pooling*, with $B\to\infty$ and $\log_2 B=o(k)$. Write $q_v=Q(v)$, $n_v=\lfloor Lq_v\rfloor$, $r_v=Lq_v-n_v$ and $R=\sum_v r_v$. Let $M_v$ count the available indices of outcome $v$ among all $BL$ observations. The optimum $d_B$ allows $L$ distinct indices from this pool.

The key question is whether an atom receives even one observation. We compute how that availability affects the optimum, including when a large group of equal probabilities lies at the rounding threshold. No condition on the cutoff weight of *Pooling* is imposed.

## Setting

Use the tower of *Geometric* over $F=\mathbb F_{2^n}$, $n=2m$, with $\sigma(c)=c^{2^f}$ for fixed $f\mid n$. Fix the curve $Y^2+cY=c^3+A_2c^2+b_0$ over $\mathbb F_{2^f}$ with $b_0\ne0$. Use binary trace lists $H_{\rm lab},T$ of lengths $a+1,d+1$ with independent coefficients within each list and first coefficients one. Assume
$$
 k\sim n/a,\qquad a\to\infty,\qquad a\le n^{0.03},\qquad d=o(a).
$$
Prescribe $k$ distinct shifts $I$ modulo $n/f$ and an attainable pattern $\mathbf z$ for $(T(\sigma^ic))_{i\in I}$. Take the $L$ nonzero rational target coordinates $c$ in this cell. At each $c'=\sigma^ic$, count unordered pairs of distinct inputs in a binary $m$-space $U$ solving
$$
 x^2y^2+c'xy+(c')^2(x+y)^2+b_0=0
$$
by unordered marks $[H_{\rm lab}(x),H_{\rm lab}(y)]$. Each start $c$ gives one observation of the entire vector across shifts.

The reference $Q$ has independent Poisson counts with means $2/s^2$ at unequal marks and $1/s^2$ at equal ones, $s=2^{a+1}$, subject to the first bits summing to $\tau=(z_i)_0+\operatorname{Tr} A_2$. All other entries vanish for both the geometric and reference laws. Write
$$
 J=-\log_2 Q,\qquad \mathcal H=\mathbb E_Q J,\quad
 \sigma_J^2=\operatorname{Var}_Q J,\qquad
 \ell=\log_2 L,\qquad w=(\ell-\mathcal H)/\sigma_J .
$$
We work uniformly for $|w|\le W$ with fixed $W$.

Draw $B$ independent uniform completions of the same seed, each conditioned on the same event $\mathcal S$ of probability at least a fixed $c>0$. Within a list, the observations need not be independent. A subsample selects $L$ distinct pairs of list index and start after seeing the pool. Outcome values may repeat. Let $d_B$ be the smallest total variation distance from $Q$ among these subsamples, each assigning equal weight to its $L$ indices. Write $d_*$ for the unrestricted empirical optimum from *Rounding*.

## Results

Set $x_v=BLq_v$ and define
$$
 \mathcal D_B=\max_{0\le t\le1}
 \left[(1-t)\frac RL-\frac1L\sum_v(1-e^{-x_v})(r_v-t)_+\right].
$$
The sum is uniformly convergent by $\sum_v r_v=R\le L$, so a maximum exists.

**Theorem.** For one prescribed setting, uniformly in the range above,
$$
 \mathbb E|d_B-\mathcal D_B|=o(k^{-1/2}),\qquad
 0\le\mathcal D_B-d_*\le \frac1{eB}.
$$
Thus $B/\sqrt k\to\infty$ suffices for recovery of the unrestricted optimum to $o(k^{-1/2})$ in mean absolute error.

Conversely, take any constant $\beta>0$ with $B/\sqrt k\to\beta$. Write $\varphi,\Phi$ for the standard normal density and distribution function and put $A=\sqrt2\,\varphi(1)$, $p=1-\Phi(1)$. For every fixed $h>0$ there are attainable trace-only settings with $w\to1$ for which, in mean absolute error,
$$
 \sqrt k(d_B-d_*)\longrightarrow
 \min(A,hp)-\min\big(A(1-e^{-\beta h}),hp\big).
$$
In particular $h=A/p$ gives a strictly positive limit $A e^{-\beta A/p}$. No fixed multiple of $\sqrt k$ suffices uniformly over these settings for typical pools. This does not give a lower bound for every exceptional choice of spaces.

# Exact optimization with limited availability

Define $F_v=\min(n_v,M_v)$ and $I_v=1_{\{M_v>n_v\}}$. Then
$$
 d_B=\max_{0\le t\le1}
 \left[(1-t)\left(1-\frac1L\sum_v F_v\right)
 -\frac1L\sum_v I_v(r_v-t)_+\right]. \tag{1}
$$
Indeed at each atom the available gains in units of $1/L$ consist of $F_v$ full gains, one gain $r_v$ if $I_v=1$, and possibly further zeros. Take all full gains and then the largest $L-\sum_v F_v$ remaining gains, using zeros as needed. There are enough entries since $BL\ge L$. For any finite list of numbers in $[0,1]$ the largest $m$ have sum $\min_{0\le t\le1}(mt+\sum_i(x_i-t)_+)$. The right side bounds the sum from above and equality holds at the $m$th largest entry, or at one for $m=0$. Subtracting the resulting overlap from one gives (1), also when the final gain is tied.

## Heavy atoms can be treated as fully available

Write $\bar p_v$ for the pool average of the good-start subprobabilities, with conditional mean $\mu_v$ as in *Pooling*. On $H=\{v:Lq_v\ge1\}$ let
$$
 D_H=\sum_{v\in H}q_v1_{\{M_v\le n_v\}} .
$$
For a heavy atom outside this event the exact full and fractional gains are available. On the event the sum of their possible losses in (1) is at most $q_v$. We claim
$$
 \mathbb E D_H=O(1/(B\sqrt k))+e^{-\Omega(k)}. \tag{2}
$$

Use the band $C$ of *Pooling*. The contribution from $C^c$ is at most $Q(C^c)=e^{-\Omega(k)}$. On the shortage event $\bar p_v\le M_v/(BL)\le q_v/B$. For $B\ge4$ this gives
$$
 q_v1_{\{M_v\le n_v\}}\le 4|\mu_v-q_v|+
 \frac{4}{q_v}(\bar p_v-\mu_v)^2 .
$$
Indeed if the first term is less than $q_v$, the distance to $\mu_v$ on the event is at least $q_v/2$. The summed bias is exponentially small by *Pooling*, (1). For $A_j=C\cap\{2^j\le Lq_v<2^{j+1}\}$, $j\ge0$, (2) of that paper gives
$$
 \mathbb E\sum_{A_j}\frac{(\bar p_v-\mu_v)^2}{q_v}
 \le \frac{2^{-j}}{cB}(Q(A_j)+e^{-\Omega(k)}),
$$
where $c$ is the fixed lower bound on the selection probability. Each strip has mass $O(1/\sqrt k)$ by the unit interval estimate of *Entropy*. Summing proves (2). Consequently in (1) we may replace $\sum F_v$ by $L-R$ and set $I_v=1$ for heavy atoms at a cost $o(1/\sqrt k)$ in expected uniform error.

On $H$ we may further replace one by $1-e^{-x_v}$. The objective changes by at most $\sum_H q_v e^{-x_v}$, bounded by $O(e^{-B}/\sqrt k)$ by the same unit strips without the restriction to $C$. It remains to handle $Lq_v<1$, where $r_v=Lq_v$ and $I_v=1_{\{M_v>0\}}$.

# Occupancy away from the transition

We will bound the expectation of the supremum over $0\le t\le1$ of the absolute value of
$$
 \sum_{v:Lq_v<1} q_v\left(1-\frac{Bt}{x_v}\right)_+
        \left(I_v-(1-e^{-x_v})\right). \tag{3}
$$
All sums here are on the reference support. Atoms outside $C$ cost at most $Q(C^c)$. Throughout, $\delta$ denotes a bound $e^{-\Omega(k)}$ that may change from line to line. The notation $O_c$ permits dependence on the fixed lower bound for the selection probability.

For each integer $j$ put $D_j=\{v\in C:Lq_v<1,\ 2^j\le x_v<2^{j+1}\}$. All $Q(D_j)=O(k^{-1/2})$. For $j<0$ bound the indicator and the predicted occupancy separately using $\Pr(M_v>0)\le BL\,\mathbb E_{\mathcal S}P_U(v)$ and $1-e^{-x_v}\le x_v$, where $P_U$ is the full empirical law of one list. By *Pooling*, (1),
$$
 \sum_{D_j}q_v\mathbb E|I_v-(1-e^{-x_v})|
 \le 2^{j+1}(2Q(D_j)+\delta).
$$

For $j\ge0$ use missing probabilities instead. When $M_v=0$, $\bar p_v=0$. The bias and variance argument of Section 2 with strips in $x_v$ gives
$$
 \sum_{D_j}q_v\Pr(M_v=0)
 \le 4\sum_{D_j}|\mu_v-q_v|
 +4c^{-1}2^{-j}(Q(D_j)+\delta).
$$
The bias sums to at most $\delta$, and $e^{-x_v}\le e^{-2^j}$ on the strip. Thus for any fixed integer $m_1\ge1$, the expected supremum of the contribution to (3) outside
$$
 D=\{v\in C:2^{-m_1}\le x_v<2^{m_1}\}
$$
is $O_c(2^{-m_1}/\sqrt k)+\delta$. For large $k$ all of $D$ is rare since $B\to\infty$. Its mass is $O(m_1/\sqrt k)$.

# On the transition band

Keep $m_1$ fixed and write $K=2^{m_1}$. Constants in this section may depend on $m_1$ and $c$. At each $v\in D$ let $s_v$ be its probability of appearing at least once in one conditional list. We first show
$$
 \sum_D q_v|Bs_v-x_v|=O_{m_1,c}(1/(B\sqrt k))+\delta. \tag{4}
$$

## Repetitions on one list

Let $N_v=LP_U(v)$ and $N'_v=Lp_v$ be the full and good-start counts in one list. The good-start law uses denominator $L$ and discards starts failing the regularity, thinning or internal directness tests of *Geometric*. In particular $0\le N'_v\le N_v$ are integers. Pointwise,
$$
 0\le N_v-1_{\{N_v>0\}}\le (N_v-N'_v)+N'_v(N'_v-1).
$$
Indeed if $N'_v=0$ the first term suffices, and otherwise $N'_v-1\le N'_v(N'_v-1)$. By *Entropy*, (1), the nonnegative factorial sum obeys
$$
 \frac1L\mathbb E_{\mathcal S}\sum_D N'_v(N'_v-1)
 \le c^{-1}\left(L\sum_D q_v^2+\delta\right)
 \le c^{-1}\left((K/B)Q(D)+\delta\right).
$$
The conditional expectation of total deleted mass is at most $\delta$, as in *Pooling*. Multiply the count inequality by $Bq_v\le K/L$ and sum. This bounds the weighted difference between $Bs_v$ and $BL\,\mathbb E_{\mathcal S}P_U(v)$. Replacing the latter conditional marginal by $BL q_v$ costs at most $K\|\mathbb E_{\mathcal S}P_U-Q\|_1\le K\delta$. These estimates prove (4).

Independence between lists gives $\mathbb E I_v=1-(1-s_v)^B$. For $0\le s\le1$ and $B\ge2$,
$$
 0\le e^{-Bs}-(1-s)^B\le B(e^{-s}-1+s)e^{-(B-1)s}
 \le \tfrac12 B s^2 e^{-(B-1)s}=O(1/B).
$$
This follows by telescoping the powers and maximizing the last expression. Since $e^{-x}$ is 1-Lipschitz for $x\ge0$, (4) gives
$$
 \sum_D q_v|\mathbb E I_v-(1-e^{-x_v})|=O_{m_1,c}(1/(B\sqrt k))+\delta . \tag{5}
$$
This comparison only uses probabilities of a hit. It makes no independence assumption between distinct atoms of a list.

## Uniform fluctuations under resampling

For $0\le y\le K$ let
$$
 Z(y)=\sum_D q_v(1-y/x_v)_+ I_v .
$$
It vanishes for $y\ge K$. Replace one list by an independent copy, calling the resulting statistic $Z^{(i)}(y)$. An occupancy can change only for an atom observed by the old or new list. Since $q_v\le K/(BL)$ on $D$,
$$
 |Z(y)-Z^{(i)}(y)|\le
 (K/B)\left(P_{U_i}(D)+P_{\widetilde U_i}(D)\right).
$$
By *Entropy*, (6), applied before conditioning to the deterministic indicator of $D\subseteq C$,
$$
 \mathbb E_{\mathcal S} P_U(D)^2
 \le 2Q(D)^2+2c^{-1}2^{-n/2+o(n)}
 =O_{m_1,c}(1/k).
$$
The Efron–Stein inequality for the independent conditional lists therefore yields
$$
 \operatorname{Var}Z(y)\le \tfrac12\sum_{i=1}^B
 \mathbb E|Z(y)-Z^{(i)}(y)|^2
 =O_{m_1,c}(1/(Bk)).
$$
Both $Z$ and its mean are Lipschitz in $y$ with constant at most $KQ(D)$ since $x_v\ge1/K$. On a grid of spacing at most $\varepsilon>0$ with at most $2+K/\varepsilon$ points, the expected maximum absolute centered deviation is at most the square root of the sum of the variances. Interpolation costs at most $2\varepsilon K Q(D)$ in the centered statistic. First let $k,B\to\infty$, then let $\varepsilon\downarrow0$. We obtain
$$
 \mathbb E\sup_{0\le y\le K}|Z(y)-\mathbb E Z(y)|=o(k^{-1/2})
$$
for each fixed band. Inserting $y=Bt$ and applying (5) proves the same bound for the contribution of $D$ to (3). By Section 3 the upper limit of the expected supremum in (3) multiplied by $\sqrt k$ is at most $O_c(2^{-m_1})$. Letting $m_1\to\infty$ proves the required $o(k^{-1/2})$ estimate. Together with Section 2 and the inequality $|\max f-\max g|\le\sup|f-g|$, this proves the occupancy approximation.

# Comparing with the unrestricted optimum

For weights $0\le a_v\le1$ put
$$
 G(a)=\min_{0\le t\le1}\left[tR+\sum_v a_v(r_v-t)_+\right].
$$
Write $\alpha_v=1-e^{-x_v}$. Then $\mathcal D_B=(R-G(\alpha))/L$ and *Rounding*, (1), gives $d_*=(R-G(\mathbf1))/L$. In particular $\mathcal D_B\ge d_*$. Choose any set $S$ of the $R$ largest fractional parts. Summability ensures that such a set exists and $G(\mathbf1)=\sum_{v\in S}r_v$. For every $t$,
$$
 tR+\sum_v\alpha_v(r_v-t)_+
 \ge\sum_{v\in S}\big(t+\alpha_v(r_v-t)_+\big)
 \ge\sum_{v\in S}\alpha_v r_v.
$$
Consequently
$$
 0\le\mathcal D_B-d_*
 \le\frac1L\sum_{v\in S}e^{-x_v}r_v
 \le\frac R{eBL}\le\frac1{eB}, \tag{6}
$$
since $r_v\le Lq_v=x_v/B$ and $x e^{-x}\le1/e$. This bound is deterministic and uses no information window. The occupancy approximation now gives $\mathbb E(d_B-d_*)=o(k^{-1/2})$ whenever $B/\sqrt k\to\infty$ in the stated range. The gap is always nonnegative because every feasible selection is an unrestricted empirical sample.

# Tied groups on attainable settings

Take $d=0$ and trace class one. The actual cell size satisfies $\ell=n-2+o(1)$ independently of $k$. Let $b=2a+1$ and $c_0=(\log_2 e)/2$. For any fixed $h>0$ the tuning in *Rounding*, Section 5, gives $a\asymp n^{0.03}$, $k\sim n/a$, $w\to1$ and an integer $m'$ with
$$
 y=kc_0+b m'=\ell+\tfrac12\log_2 k-\log_2 h+o(1).
$$
For clarity, in that construction use a fixed irrational limiting fractional part of $b/c_0$ and let $g_b$ be the maximum circular gap among the fractional parts of $j b/c_0$, $1\le j\le b$. Then $g_b\to0$. Start with $k_0$ giving $w\to1$ as in that paper. Reduce $\ell+\tfrac12\log_2 k_0-\log_2 h-k_0c_0$ modulo $b$ to $x\in[0,b)$. Some $(x+jb)/c_0$ is within $g_b$ of an integer $u\ge0$. Set $k=k_0+u$. Since $u=O(b^2)=o(\sqrt{k_0})$, the logarithmic term changes by $o(1)$ and $w\to1$ still holds. This proves the displayed tuning with the first $k$ shifts, eventually within the available $n/f$ positions.

Let $E$ be the event of no count exceeding one in any entry of the reference vector. As in *Rounding*, $Q(E^c)\le k/(2s^2)=o(k^{-M})$ for every fixed $M>0$. On $E$ the information is $kc_0+bN$ where $N$ has unconditional law $\operatorname{Pois}(k/2)$. Put $T_y=\{v\in E:J(v)=y\}$. The probability of $T_y$ differs from $\Pr(N=m')$ by at most $Q(E^c)$. The one-shift estimates in *Periodic* give $\mathcal H=kc_0+bk/2+O(k/s^2)$ and $\sigma_J\sim b\sqrt{k/2}$. Hence $(m'-k/2)/\sqrt{k/2}\to1$, and Stirling's formula gives
$$
 Q(T_y)=(A+o(1))/\sqrt k,\quad
 r_v=Lq_v=t_y=(h+o(1))/\sqrt k\quad(v\in T_y),\quad
 |T_y|/L\to A/h .
$$
Also $R/L\to p$ by *Rounding*, (2), and the normal approximation at $\ell$. When $B/\sqrt k\to\beta>0$ the weight $\alpha_v$ on $T_y$ is the constant $a_y=1-e^{-Bt_y}\to1-e^{-\beta h}$.

For both weight vectors $\alpha$ and $\mathbf1$, the effect of all other atoms on $G$ is $o(L/\sqrt k)$. Here are bounds that also cover a group too small to supply the requested number of gains.

- The atoms in $E^c$ have total fractional weight at most $L Q(E^c)$. Atoms in $E$ below $y$ in information have number at most $2^{y-b}=o(L/\sqrt k)$ since $b/\log k\to\infty$. Each contributes at most one.
- Atoms in $E$ above $y$ have fractional parts at most $t_y2^{-b}$. Evaluate the full objective for $G$ at the larger of the group-only minimizer and $t_y2^{-b}$. This kills all these terms, increasing the linear penalty by at most $Rt_y2^{-b}=o(L/\sqrt k)$ and never increasing the group terms. The full minimum is bounded below by the group-only minimum by nonnegativity.

For a common weight $a'$ on $T_y$ alone, minimizing $tR+a'|T_y|(t_y-t)_+$ gives $t_y\min(R,a'|T_y|)$. Therefore
$$
 \begin{aligned}
 \frac{\sqrt k}{L}G(\mathbf1)&\longrightarrow\min(hp,A),\\
 \frac{\sqrt k}{L}G(\alpha)&\longrightarrow\min(hp,A(1-e^{-\beta h})).
 \end{aligned}
$$
Subtract and use the occupancy approximation to get the claimed limit in mean absolute error. At $h=A/p$ the two unrestricted terms coincide and the scaled gap tends to $A e^{-\beta A/p}>0$.

For any fixed upper bound $B\le C_1\sqrt k$ one can also couple the pool as a prefix of $\lceil C_1\sqrt k\rceil$ independent draws from the same selected law. Allowing more lists can only decrease $d_B$. Hence the same example at $h=A/p$ obstructs uniform recovery for such smaller sizes, even if $B$ stays bounded. The positive lower bound here is for typical pools along the exhibited sequence.

# Selecting the spaces

All conditional bounds above hold uniformly over selection events of probability at least $c$. For the tower take the intersection of the earlier high-probability selections of *Geometric* with preservation of the prescribed unrestricted orbit. This has probability $e^{-1/2}+o(1)$ for a single completion. Conditioning separately before drawing each list ensures that every member preserves the orbit, even as $B$ increases.

Let $N_{\mathcal S}$ count the accepted completions. Counting graphs in the quotient by the common seed of dimension $r_0=O(n^{0.96})$ gives at least $c\,2^{m(m-r_0)}$ accepted completions, so $N_{\mathcal S}\ge2^{n^2/4-O(n^{1.96})}$. The chance of a duplicate space is at most $\binom B2/N_{\mathcal S}=o(1)$ by $\log_2 B=o(k)$. The mean absolute error assertions give the corresponding high-probability statements by Markov's inequality. Thus $(1-o(1))N_{\mathcal S}^B$ ordered tuples are distinct-member tuples satisfying the estimates to the stated precision. Every member contains the preceding space and can be used as the parent at the next step.

The degree dichotomy of *Conditioned* applies to each member individually. For arbitrary offsets and nonzero coefficients $b_*,c'$, specialize the target and intersect the allowed input labels with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives a unit through degree $2(a+1)+1$. Otherwise the prior description of affine consequences through the cap and the iterative Boolean degree lower bound $\Omega((n/\log n)^{1/3})$ for a reduced basis hold in every binary basis and monomial order. Sampling uses zero offsets and the fixed curve. $\square$

The approximation is for a prescribed setting, with the observation choices made after inspecting the pool. It gives no cost bound for computing the lists. It does not decide the general occupancy formula for a fixed number of lists, or rule out exceptional tuples with better accuracy. The argument and preceding geometric and degree results await independent review.

# Reproducible checks

Use Python 3.10 or newer with assertions enabled. Run the following command in the manuscript directory.

    python3 verify_occupancy.py | diff - occupancy-checks.txt

- For four rational laws proportional to $(1,2,3,4)$, $(1,1,1,17)$, $(1,1,9,9)$ and $(1,1,1,1)$, use $B=1,2,3$ and $L=1,2,3,4$. Equation (1) agrees by integer arithmetic with exhaustive minimization across 4,568 capacity vectors and 1,034,216 indexed selections. There are 1,851 vectors with a shortage of some full gain. The script also checks (6) numerically at all fractional breakpoints.
- Draw up to four independent lists uniformly from four fixed lists with repeated outcomes. Enumeration verifies the hit probability, the factorial bound on repeat counts and 68 resampling variance inequalities with exact arithmetic.
- In a separate model each list samples $m$ of $N=2^{30}$ tied atoms uniformly without replacement. Take $m/N$ near $h/4096$ and $B$ near $4096\beta$, with $h=1,A/p,4$ and $\beta=1/2,1,2$. One- and two-atom avoidance probabilities give the mean and variance of the covered fraction. At all nine settings the difference between the gap formula evaluated at mean coverage and its limit, plus $A$ times the standard deviation of coverage, is below $0.0002$. This allowance uses the Lipschitz constant $A$ in the covered fraction.

The last example tests the limiting calculation in an auxiliary model. These checks do not measure convergence for a finite geometric tower.
