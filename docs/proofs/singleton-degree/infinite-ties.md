Every sequence of weights at least 128 admits a unique placement of the contacts and a unique slope giving one global maximum in each open piece. The maxima accumulate at zero, itself a global maximum. We bound the errors of finite approximations and determine exactly when the derivative is Hölder continuous near zero.

# What an infinite tie forces at zero

Prescribe finite real weights $W_i\ge128$ for $i=1,2,\ldots$, with no upper bound required. Write $g(y)=(y_+)^{3/2}$. For a real slope $a$ and strictly decreasing $b_i>0$ tending to zero consider
$$
 F(y)=a y-y^2/2+g(y)-\sum_{i\ge1}W_i g(b_i-y),\qquad y\ge0 .
$$
If the series diverges at zero, provisionally give $F(0)$ the value $-\infty$. Put $b_0=+\infty$. A full tie means that for every $i\ge0$ the interval $(b_{i+1},b_i)$ contains a global maximizer $y_i$.

**Lemma.** Any full tie satisfies
$$
 \sum_{i\ge1} W_i b_i^{3/2}<\infty,\qquad
 \sum_{i\ge1} W_i\sqrt{b_i}=-2a/3<\infty . \tag{1}
$$
The resulting function is $C^1$ up to zero with right derivative zero. Its maximizing set consists exactly of zero and one nondegenerate maximum $y_i$ in each indicated interval.

**Proof.** Let the common maximal value be $M$, finite because $F(y_0)$ is finite. Since $y_i\downarrow0$, the nonnegative summands evaluated at $y_i$ increase to $W_j b_j^{3/2}$ term by term in the index $j$. Their sums tend to $-M$ by the formula for $F$. Monotone convergence proves the first claim and $F(0)=M$. Now stationarity at $y_i$ gives
$$
 \sum_{j\ge1} W_j\sqrt{(b_j-y_i)_+}
 =\tfrac23(y_i-a)-\sqrt{y_i}.
$$
The same argument proves the second claim. These two summable majorants give uniform convergence of the contact series and its derivative on the closed half-line. This proves the asserted differentiability, including $F'(0+)=0$.

On each open piece the sum is finite and
$$
 F''(y)=-1+\frac3{4\sqrt y}-\sum_{b_j>y}\frac{3 W_j}{4\sqrt{b_j-y}}
$$
decreases strictly. An interior maximum has negative second derivative, since stationarity at zero curvature would give negative derivative just to its left. The derivative then decreases strictly to the right endpoint, so the maximum is unique in that interval. Each finite contact is approached from the left by such a strictly decreasing branch, excluding that contact from the maximizing set. $\square$

In particular for the scales $P_i$ and slopes $A_i$ of *Uniform threshold for all contact counts*, (1) gives the exact identity
$$
 A_i=\frac{a+\tfrac32\sum_{j=1}^i W_j\sqrt{b_j}}{P_i}
 =-\frac{3}{2P_i}\sum_{j>i}W_j\sqrt{b_j}<0 .
$$
The first equality follows by iterating $t_i A_i=A_{i-1}+3q_i/2$ with $q_i=W_i\sqrt{b_i}/P_{i-1}$ and $P_i=P_{i-1}t_i$, $P_0=1$. This identity replaces the use of a negative maximizing position in the finite model.

# Existence and uniqueness for every weight sequence

**Theorem.** For every sequence $128\le W_i<\infty$ there is exactly one tuning $(a,b_1,b_2,\ldots)$ giving a full tie on $[0,\infty)$. No summability or prescribed rate of approach of the contacts is required beyond $b_i\downarrow0$ in the definition. The maximizing set and endpoint sums are as in (1).

## The infinite system

Take $s_i=W_i^{-2}$ and $\epsilon=\sup_i s_i\le2^{-14}$. Write $A^*$ for the sequence identically $-1/2$ starting at index zero. On the closed ball
$$
 \mathcal B=\{A\in\ell^\infty:\|A-A^*\|_\infty\le1/512\}
$$
reconstruct the parameters by
$$
 \begin{aligned}
 a&=A_0,\quad q_i=\frac{-A_{i-1}}{3/2-4s_i A_i/3},\quad
 t_i=4s_i q_i/3,\quad P_i=\prod_{j=1}^i t_j,\quad
 b_i=P_{i-1}^2 s_i q_i^2 .
 \end{aligned}\tag{2}
$$
In particular $1/4<q_i<3/8$ and $s_i/3<t_i<s_i/2\le2^{-15}$. Therefore
$$
 \frac{b_{i+1}}{b_i}=\frac{16}{9}s_i s_{i+1}q_{i+1}^2\le2^{-30},
 \qquad W_i\sqrt{b_i}=P_{i-1}q_i\le \tfrac38\,2^{-15(i-1)} .
 \tag{3}
$$
This proves convergence of both series throughout the box. Also $P_i A_i\to0$, so the slope identity follows directly by telescoping (2).

Use the rescaled functions
$$
 \begin{aligned}
 U_0(v)&=v^2/2,\qquad
 T_s(v)=\frac{27}{64s^2}\bigl[(1-16sv/9)_+^{3/2}-1+8sv/3\bigr],\\
 U_i(v)&=t_i^{-3}U_{i-1}(t_i^2 v)+T_{s_i}(v),\\
 J_i(v)&=A_i v-U_i(v)+g(v),\qquad
 F_i(v)=J_i(v)-\sum_{j>i} W_j g(b_j/P_i^2-v).
 \end{aligned}
$$
Each stage uses $v\ge0$. For $i=0$, $F_0=F$. The exact relation of *Sharp multiplicity for independently placed contacts*, (3), is
$$
 F_{i-1}(t_i^2 v)=-s_i q_i^3+t_i^3 F_i(v).
 \tag{4}
$$
Only one summand is split off. At zero the identities are valid by convergence, and elsewhere the sums are locally finite.

For every $i\ge0$ take the unique stationary point $v_i$ of $J_i$ in $[63/64,65/64]$ and put $V_i=J_i(v_i)$. It is a nondegenerate local maximum by the bracket estimates of *Uniform threshold for all contact counts*. Indeed this calculation involves only $A_0,\ldots,A_i$ and weights through $i$, so one may use an interior row of any finite system with at least $i+1$ contacts. The corresponding $y_i=P_i^2v_i$ lies in $(b_{i+1},b_i)$, since the next contact has coordinate $s_{i+1}q_{i+1}^2$ and the preceding one, when present, has coordinate $9/(16s_i)$. The value differences are
$$
 F(y_i)-F(y_{i+1})=P_i^3 E_i,\qquad
 E_i=V_i+s_{i+1}q_{i+1}^3-t_{i+1}^3 V_{i+1}.
$$
There is no terminal row.

Each coordinate of $\mathcal T(A)=A-E(A)$ depends only on coordinates through $i+1$. The estimates for this row in (5) of *Uniform threshold* apply by extending those coordinates to a finite problem of size at least $i+2$, so the two critical values used have the same brackets as here. They yield
$$
 \|\mathcal T(A)-\mathcal T(\widetilde A)\|_\infty
 \le\frac1{32}\|A-\widetilde A\|_\infty,\qquad
 \|\mathcal T(A^*)-A^*\|_\infty\le11\epsilon .
$$
Since $11\epsilon+1/(32\cdot512)<1/512$, the map is a contraction into the complete ball. The fixed point gives equal local maximum values. By (3), $F$ is continuous at zero and $y_i\to0$, so that value also equals $F(0)$. The argument in the lemma excludes any other local maxima on the positive axis, including contacts. As $F(y)\to-\infty$ at infinity, these are global maxima and the construction gives a full tie.

## Excluding other tunings

Start instead from any full tie. The endpoint lemma gives $A_i<0$ for every $i$ and
$$
 \sum_{j>i} W_j\sqrt{b_j/P_i^2}=-2A_i/3 .
$$
Now put $v_i=y_i/P_i^2$ using the actual maximum in the indicated piece. At $v_i$ all remaining penalties vanish and $U_i''\ge1$ between zero and $v_i$. Indeed the earlier terms are convex and the latest $T_{s_i}$ has second derivative $(1-16s_i v/9)^{-1/2}\ge1$ before its contact. At stage zero use $U_0$ itself. Thus
$$
 -9/16\le v_i-\tfrac32\sqrt{v_i}\le A_i<0,\qquad v_i<9/4.
$$
This implies $q_{i+1}\le3/8$ and $t_{i+1}\le\epsilon/2$ at every stage. The finite induction proving (1) of *Uniform threshold* now gives $|U_i''-1|\le4\epsilon$ on $|v|\le9/4$. Here $U_i$ alone extends to negative arguments. In particular $v_i>1/2$ by negative curvature at the maximum.

In fact $J_i(v_i)=F_i(0)$ by the tie with zero and (4). This value is between $-27\epsilon/512$ and zero, since the largest remaining contact is at most $9\epsilon/64$ and the weighted square roots sum to at most $3/8$. Comparing with $J_i(1)$ yields $A_i+1/2\le2\epsilon$. Conversely $g(v)-v^2/2\le v/2$ and $|U_i(v_i)-v_i^2/2|\le2\epsilon v_i^2$ give
$$
 A_i+1/2\ge -27\epsilon/(512v_i)-2\epsilon v_i\ge-5\epsilon .
$$
The entire sequence lies in $\mathcal B$. The bracketed local maxima must be the actual ones by uniqueness within each piece. Therefore $E=0$, proving uniqueness. $\square$

# Truncation with a finite terminal tie

Use superscript $(n)$ for the finite tuning of *Uniform threshold* with the first $n$ weights, **including** its negative maximizer. It solves a different equation at the last stage. For $0\le i\le n-1$ put
$$
 d_i=\frac1{256}\,32^{-(n-1-i)} .
$$
Then
$$
 \begin{aligned}
 |A_i^{(n)}-A_i|&\le d_i,& |v_i^{(n)}-v_i|&\le6d_i,\\
 |\log(P_i^{(n)}/P_i)|&\le4d_i,& |\log(y_i^{(n)}/y_i)|&\le15d_i,\\
 |\log(b_i^{(n)}/b_i)|&\le8d_i &&(i\ge1).
 \end{aligned}\tag{5}
$$
For $\Delta_i=y_i-y_{i+1}$ we have $|\log(\Delta_i^{(n)}/\Delta_i)|\le15d_{i+1}$ for $0\le i\le n-2$. Logs are natural.

**Proof.** The first $n$ slopes with indices $0,\ldots,n-1$ in the two problems have the same box center. Thus the maximum discrepancy on these coordinates is at most $1/256$. For $i\le n-2$ the maps agree as functions on the prefixes through $i+1$. The fixed point equations imply
$$
 \max_{0\le j\le i}|A_j^{(n)}-A_j|
 \le \frac1{32}\max_{0\le j\le i+1}|A_j^{(n)}-A_j|.
$$
Iteration proves the slope bound. The normalized position bound follows from the derivative estimate $6$ of *Uniform threshold* applied to the prefix through $i$. In particular the log error in $v_i$ is at most $7d_i$. For $j\le i$ each $\log q_j$ and $\log t_j$ changes by at most $3d_j$ at fixed weights. Hence the product log error is bounded by $3\sum_{j=1}^i d_j\le(96/31)d_i$. The same sum doubled controls the log error in $b_i$ by (2). The position formula gives the claimed $15d_i$. The normalized gap $v_i-t_{i+1}^2 v_{i+1}$ has log error at most $14d_{i+1}$ by the same finite derivative bounds and only uses the prefix through $i+1$. Adding $8d_i$ suffices. $\square$

There is also convergence of the derivatives of the objectives on the whole nonnegative half-line. For $n\ge2$,
$$
 \sup_{y\ge0}|(F^{(n)})'(y)-F'(y)|\le 4\sqrt{d_0}.
 \tag{6}
$$
For this estimate we use the dependence on the two individual slopes in (2). In $\log q_i$ the coefficient of the change in $A_{i-1}$ has magnitude at most $3$, and that of the change in $A_i$ is at most $\epsilon$. Hence for $1\le i<n$
$$
 |\log(b_i^{(n)}/b_i)|\le
 2\sum_{j=1}^i(3d_{j-1}+\epsilon d_j)<7d_{i-1}.
$$
Thus each weighted square root changes by at most
$$
 W_i\sqrt{|b_i^{(n)}-b_i|}\le W_i\sqrt{b_i}\sqrt{e^{7d_{i-1}}-1}
 \le\tfrac98\,2^{-15(i-1)}\sqrt{d_{i-1}}
$$
by (3) and the square root modulus. These bounds sum geometrically with ratio $2^{-15}\sqrt{32}$. The two tails from $i=n$ onward sum to at most $(3/4)2^{-15(n-1)}/(1-2^{-15})$ by (3), also valid at the finite terminal index by its box estimates. Adding the slope error $d_0$ and multiplying the square root bounds by $3/2$ gives (6). The objectives themselves converge uniformly on each compact interval, since at one fixed point above all the contacts, for example $y=1$, their values differ by at most $d_0$.

# How the weights control regularity at zero

For $0<\alpha\le1/2$ the following three conditions are equivalent.

1. $F'$ is Hölder continuous of exponent $\alpha$ on some $[0,\eta]$, $\eta>0$.
2. $|F'(y)-F'(0)|=O(y^\alpha)$ as $y\downarrow0$.
3. $C_\alpha=\sup_i W_i b_i^{1/2-\alpha}<\infty$.

In particular the endpoint estimate suffices for a two-point bound. No exponent above $1/2$ works even at zero.

**Proof.** The first condition implies the second. By (1) all the changes in the derivative of the penalty terms have the same sign. At $y=b_i$ the $i$th one gives
$$
 F'(0)-F'(b_i)\ge b_i+\tfrac32(W_i-1)\sqrt{b_i}\ge W_i\sqrt{b_i}.
$$
This proves necessity and rules out larger exponents.

Assume the third condition. For $0\le x<y\le1$ put $d=y-x$. Consider the changes in $W_i\sqrt{(b_i-y)_+}$ from $x$ to $y$. The sum for $b_i\le d$ is at most $C_\alpha d^\alpha/(1-2^{-30\alpha})$ by (3). Contacts with $b_i\le x$ have zero change. Of the remaining contacts with $d<b_i\le 2y$, at most one exceeds $x$, since $2y\le4\max(x,d)$. Its change is at most
$$
 W_i\sqrt d\le C_\alpha b_i^{\alpha-1/2}\sqrt d\le C_\alpha d^\alpha .
$$
For $b_i>2y$ rationalizing the difference bounds each change by $C_\alpha d b_i^{\alpha-1}$, since the sum of the two square roots is at least $\sqrt{b_i}$. Summing backwards from the smallest such $b_i$ costs at most $C_\alpha d^\alpha/(1-2^{-30(1-\alpha)})$. The terms $-y+3\sqrt y/2$ in the derivative are also Hölder of exponent $\alpha$ on $[0,1]$. This proves sufficiency. $\square$

## Critical exponent and the borderline

Let $\alpha_*$ be the supremum of the allowable exponents, using zero for an empty set. Put $L_i=\log(1/P_i)$ and $w_i=\log W_i$. Then
$$
 \alpha_*=\liminf_{i\to\infty}
 \frac{\log(1/(W_i\sqrt{b_i}))}{\log(1/b_i)}
 =\liminf_{i\to\infty}\frac{L_{i-1}}{2(L_{i-1}+w_i)}.
 \tag{7}
$$
Indeed $\log(1/b_i)\to\infty$, so exponents strictly below the first lower limit pass the supremum test and those above fail. For the second formula use $W_i\sqrt{b_i}=P_{i-1}q_i$ and the uniform bounds on $q_i$. If $\alpha_*>0$ the supremum is attained exactly when
$$
 \sup_{i\ge1}\left(2\alpha_* w_i-(1-2\alpha_*) L_{i-1}\right)<\infty .
 \tag{8}
$$
This is the logarithm of the third condition up to a bounded term. In particular $1/2$ is attained exactly for bounded weights.

One can evaluate the test from the prescribed weights alone. In fact
$$
 L_n=S_n+\sum_{j=1}^n \log(3/(4q_j)),\qquad
 S_n=2\sum_{j=1}^n w_j,\qquad
 n\log2\le L_n-S_n\le n\log3 .
 \tag{9}
$$
For a bounded-error expression in (8), compute $L_n$ using the first $n+1$ weights and the finite tuning, since (5) bounds the error by $4/256$. The linear correction in (9) cannot in general be discarded in a borderline test.

## Examples

* For $W_i=128+i$, $w_i/L_{i-1}\to0$ and $\alpha_*=1/2$ without attainment. Constant weights attain $1/2$.
* Fix $0<\theta<1/2$, set $c=(1-2\theta)/(2\theta)>0$, and prescribe $w_i=\max(\log128,c S_{i-1})$, starting at $S_0=0$. Eventually $S_i$ grows geometrically, so $w_i/L_{i-1}\to c$. The exponent is $\theta$, attained by (8)–(9). Replacing $c S_{i-1}$ by $c S_{i-1}+i^2$ preserves the limit but violates (8). In contrast, adding just $c(i-1)\log2$ preserves attainment even though replacing $L_{i-1}$ by $S_{i-1}$ in (8) would predict failure.
* Taking $w_i=\log128+S_{i-1}^2$ gives $w_i/L_{i-1}\to\infty$. The derivative is continuous but has no positive Hölder exponent at zero.

# Certified infinite prefixes

Run with Python 3.10 or later and assertions enabled in the proof directory.

    python3 verify_uniform_ties.py | diff - uniform-ties-checks.txt
    python3 verify_infinite_ties.py | diff - infinite-ties-checks.txt
    python3 verify_infinite_ties.py --csv infinite-ties.csv

The checker uses the rational interval certificate of *Uniform threshold* for each $n=48$ finite tuning. The three prescriptions are constant $128$, alternating $128,2^{32}$ starting at $128$, and growing $W_i=2^{7+i}$. The same certificates hold for **every** continuation of each 48-weight prefix with weights at least 128. The CSV gives the normalized slopes $A_i$, normalized positions $v_i$, products $P_i$, contacts $b_i$ for $i\ge1$ and positions $y_i$ through stage 20. Some positions are smaller than $10^{-480}$, so the scientific notation should be preserved when loading the table.

For $0\le i\le20$, $d_i\le2^{-143}$. The finite solver checks a slope error below $2^{-120}$ and a stationary point error below $2^{-124}$ at the proposed slopes. Thus the total error for the slopes is bounded by $e_i=2^{-120}+d_i$, and for $v_i$ by $f_i=6e_i+2^{-124}$. The products and positions are reconstructed by exact rational arithmetic from the decimal candidates. The final conversion to text is checked to relative error below $2^{-140}$. The resulting absolute log errors for $P_i,b_i,y_i$ are bounded by $6i e_i+2f_i+2^{-139}$ since the normalized positions exceed $1/2$. At the precision saved in the CSV the 63 rows have absolute errors below $2^{-119}$ in $A_i$ and $2^{-116}$ in $v_i$, with log errors below $2^{-112}$ in the other computed columns.

## Scope

This is a theorem for independent contacts on the nonnegative half-line. The finite terminal problem on the whole real line is used for approximation. The countable set of tied positions is not a claim about any particular original mesh. The scalar phase problem at $\tau=p$, $\beta=0$ retains the bounds in *Global phase multiplicity and nested scales*. Full spectrum for the square and the number of exceptional exponents in a mesh window are separate questions. No aspect or arithmetic type is assigned to either actual optimizer. No equidistribution is assumed on an admissible block orbit.

The arithmetic interpretation has a separate gauge on shifts. Retain the assumptions of *Generic law*, Section 6, including irrational $\sigma$, fixed positive $s$ and lower height $h$ in that setting, divergence at every positive cutoff and summability for the grouped peaks above $h/2$. For a prescribed first sequence, suppression means finite Hausdorff measure in the shift gauge on some open arc of fixed second shifts at the specified exact limsup height. By *Exact supremum of suppressed interval widths*, the supremal normalized width $\ln(H/h)/p$ obtainable by choosing the first sequence equals the minimum of the scalar phase width over the nonempty compact divergent phase set. Write $\mathcal M(r,p)$ for the set of maximizing phases. Each nonempty compact subset of $\mathcal M(r,p)$ thus gives the scalar maximum. In particular either extreme singleton and the pair are possible abstract phase sets at any exceptional exponent. For the pure power gauge the continued fraction examples of *Generic law* allow each such finite prescription separately at fixed exponent, with arbitrarily rapid denominator growth.

Under the divergence test almost every sequence of independent uniform first shifts has no suppressed height by *Exact positive heights*. Infinite measure on every open arc does not imply membership of any particular second shift. By *Dual sums* the original recursion uses the pair of zero shifts. Neither the abstract examples nor the result on independent first shifts classifies that pair.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ above are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
