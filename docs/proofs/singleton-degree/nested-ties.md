The four-phase bound in *Global phase multiplicity and nested scales* raises a separate question about the fractional model when each contact can move independently. We allow any fixed number of contacts. Prescribing their locations by the original mesh would impose additional constraints.

# A count and an exact change of scale

Let $g(y)=(y_+)^{3/2}$ and fix an integer $k\ge1$. Prescribe a positive weight $W_i$ for each contact, numbered in order from right to left. For a real slope $a$ and $b_1>\cdots>b_k>0$ set
$$
 F_0(y)=ay-y^2/2+g(y)-\sum_{i=1}^k W_i g(b_i-y),\qquad y\in\mathbb R .
$$
A full tie means $k+2$ distinct global maxima.

**Lemma.** There are at most $k+2$ local maxima. In a full tie they are all nondegenerate, one on the negative axis and one in each of the $k+1$ open positive intervals cut out by the contacts.

**Proof.** The function is coercive for maximization and $C^1$. The negative axis has strictly negative curvature. At zero a stationary point would be followed on the right by a positive increment $y^{3/2}+O(y^2)$. Between positive contacts
$$
 F_0''(y)=-1+\frac{3}{4\sqrt y}-\sum_{b_i>y}\frac{3W_i}{4\sqrt{b_i-y}}
$$
is strictly decreasing. Hence any interior local maximum has strictly negative curvature and the derivative is strictly negative thereafter up to the next contact. Indeed a stationary point of zero curvature would have negative derivative just to the left. Assign any contact maximum to the interval immediately to its left, which by continuity of the derivative can have no earlier interior maximum. The interval immediately to its right could then have no maximum even at its right endpoint. Its curvature cannot start positive, since that would give an immediate increase from the stationary contact. Thus it has strictly negative curvature throughout. This proves the count and excludes contacts in the equality case. $\square$

## Passing one contact at a time

Set $s_i=W_i^{-2}$. We derive an exact recursion, starting with $A_0=a$, $U_0(v)=v^2/2$ and $P_0=1$. At stage $i-1$, the remaining contacts have coordinates $b_j/P_{i-1}^2$ for $j\ge i$ in the objective
$$
 F_{i-1}(v)=A_{i-1}v-U_{i-1}(v)+g(v)
 -\sum_{j=i}^k W_j g(b_j/P_{i-1}^2-v).
$$
Here $U_{i-1}$ vanishes to second order at zero. Put
$$
 \frac{b_i}{P_{i-1}^2}=s_i q_i^2,\quad q_i>0,\qquad
 t_i=\frac{4s_i q_i}{3},\quad P_i=P_{i-1}t_i,\qquad
 A_i=\frac{A_{i-1}+3q_i/2}{t_i}.
 \tag{1}
$$
Thus $t_i$ is the reciprocal curvature magnitude at zero of the term being removed. Define
$$
 \begin{aligned}
 T_s(v)&=\frac{27}{64s^2}
 \left[\left(1-\frac{16sv}{9}\right)_+^{3/2}-1+\frac{8sv}{3}\right],\\
 U_i(v)&=t_i^{-3}U_{i-1}(t_i^2v)+T_{s_i}(v).
 \end{aligned}\tag{2}
$$
The new objective $F_i$ with contacts $j>i$ then satisfies
$$
 F_{i-1}(t_i^2 v)=-s_i q_i^3+t_i^3 F_i(v). \tag{3}
$$
Indeed the old contact in the new coordinate is at $9/(16s_i)$, and its value and first derivative in the old coordinate at zero are $-s_i q_i^3$ and $3q_i/2$. Subtracting this affine part gives exactly $-t_i^3 T_{s_i}$. The other fractional terms transform by homogeneity. In particular (3) holds on the entire real line.

For analytic continuation near $s_i=0$ and bounded $v$, the numerator in (2) after removing its constant and linear terms starts at order $s_i^2$. Thus $T_s$ extends analytically with $T_0(v)=v^2/2$. The other contribution to $U_i$ extends at $t_i=0$ since $U_{i-1}(v)=v^2 V_{i-1}(v)$ near zero, giving $t_i v^2 V_{i-1}(t_i^2 v)$. One can also reconstruct the locations directly from the successive slopes via
$$
 q_i=\frac{-A_{i-1}}{3/2-4s_i A_i/3},\qquad
 b_i=P_{i-1}^2 s_i q_i^2 .
 \tag{4}
$$
For slopes in a compact subset of the negative axis this gives positive $q_i$ and strictly ordered contacts when all $s_i>0$ are sufficiently small.
