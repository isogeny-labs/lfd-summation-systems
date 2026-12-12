We consider the independent fractional model of *Sharp multiplicity for independently placed contacts*. We begin by locating every possible full tie in one explicit box, uniformly in the number of contacts.

# A dimension-independent enclosure

Fix any finite $k\ge1$, positive weights $W_i\ge128$ in prescribed order and adjustable locations $b_1>\cdots>b_k>0$. Write $g(v)=(v_+)^{3/2}$ and
$$
 F_0(y)=a y-y^2/2+g(y)-\sum_{i=1}^k W_i g(b_i-y),\qquad
 s_i=W_i^{-2},\qquad \epsilon=\max_i s_i\le 1/16384.
$$
Use the exact rescaling of *Sharp multiplicity*, (1)–(4). Starting at $P_0=1$, $A_0=a$ and $U_0(v)=v^2/2$, set
$$
 \begin{aligned}
 q_i&=\frac{\sqrt{b_i}}{P_{i-1}\sqrt{s_i}},&
 t_i&=4s_i q_i/3,\qquad P_i=P_{i-1}t_i,\qquad
 A_i=(A_{i-1}+3q_i/2)/t_i,\\
 U_i(v)&=t_i^{-3}U_{i-1}(t_i^2 v)+T_{s_i}(v),&
 T_s(v)&=\frac{27}{64s^2}\left[(1-16sv/9)_+^{3/2}-1+8sv/3\right].
 \end{aligned}
$$
In the reverse direction $q_i=-A_{i-1}/(3/2-4s_i A_i/3)$. At stage $i$, $F_i(v)$ equals $J_i(v)=A_i v-U_i(v)+g(v)$ minus the penalties $W_j g(b_j/P_i^2-v)$ for $j>i$.

Let $A_i^*=-1/2$ for $0\le i<k$ and $A_k^*=-27/64$. Denote by $\mathcal B$ the closed box $\|A-A^*\|_\infty\le1/512$.

**Lemma.** Every tuning with $k+2$ global maxima has $\|A-A^*\|_\infty\le26\epsilon$ and hence lies in the interior of $\mathcal B$.

**Proof.** In a full tie write $v_i$ for the positive maximizing position at stage $i$ just above all remaining contacts and below all those already removed, and $l$ for the negative maximizer at the final stage. The exact inequalities (9)–(10) of *Sharp multiplicity* use no smallness hypothesis. They give
$$
 -9/16\le A_i<0,\quad 0<v_i<9/4,\quad
 \sum_{j>i}W_j\sqrt{b_j/P_i^2}<3/8 .
$$
In particular $q_i<3/8$ and $t_i\le\epsilon/2$. Both of these latter bounds hold also throughout $\mathcal B$ by the reverse formula.

For $|v|\le9/4$ we have
$$
 |U_i''(v)-1|\le4\epsilon,\qquad
 |U_i'(v)-v|\le4\epsilon |v|,\qquad
 |U_i(v)-v^2/2|\le2\epsilon v^2 . \tag{1}
$$
Indeed $T_s''(v)=(1-16sv/9)^{-1/2}$ differs from one by at most $3\epsilon$ by the mean value theorem. The inherited curvature $t_i U_{i-1}''(t_i^2v)$ is at most $\epsilon(1+4\epsilon)/2$ in magnitude by induction. Integrate twice using the two zeros at the origin. Hence $v_i>1/2$ by negative curvature at $v_i$ since $3/(4\sqrt{1/2})>1+4\epsilon$. Also $-1<l<0$ by strict concavity on the negative axis and the derivative sign at $-1$.

For $i<k$ all remaining contact locations are at most $9\epsilon/64$. Comparison with zero and with the next positive maximizer below the largest remaining contact gives
$$
 -\frac{27\epsilon}{512}\le J_i(v_i)\le (9\epsilon/64)^{3/2}.
$$
The lower bound uses the sum bound above and the upper one drops nonpositive terms at that next maximizer. Comparison with $v=1$, where no remaining penalty is active, yields $A_i+1/2\le 2\epsilon+(9\epsilon/64)^{3/2}$. For the reverse inequality use $g(v)-v^2/2\le v/2$ on $v>0$ to get
$$
 A_i+1/2\ge-27\epsilon/(512v_i)-2\epsilon v_i\ge-5\epsilon .
$$

Finally let $D=A_k-A_k^*$, $R=81/64$ and $L=-27/64$. The limiting objective $A_k^*v-v^2/2+g(v)$ has equal global maxima at $R,L$. If $D\ge0$, compare $J_k(l)\ge J_k(R)$ using (1) to obtain $D(R-l)\le2\epsilon(R^2+l^2)$. If $D<0$, comparison $J_k(v_k)\ge J_k(L)$ gives $|D|(v_k-L)\le2\epsilon(v_k^2+L^2)$. With the bounds on $l,v_k$ both imply $|D|\le26\epsilon$. Since $26/16384<1/512$, this proves the enclosure. $\square$
