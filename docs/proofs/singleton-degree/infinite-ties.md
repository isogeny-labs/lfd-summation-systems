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
