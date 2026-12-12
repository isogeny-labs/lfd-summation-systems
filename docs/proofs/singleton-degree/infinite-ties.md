We study a free fractional model with countably many independently adjustable contacts. On the positive axis the sum is locally finite. At its accumulation point even continuity initially requires justification.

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
