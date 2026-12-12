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

# The uniform contraction

Let $v_i$ be the critical point of $J_i$ within $1/64$ of $1$ for $i<k$, and $v_k,l$ the critical points of $J_k$ within $1/64$ of $R,L$ respectively. Write $V_i=J_i(v_i)$ and $V_-=J_k(l)$. Define
$$
 \begin{aligned}
 E_i&=V_i+s_{i+1} q_{i+1}^3-t_{i+1}^3 V_{i+1}\quad(0\le i<k),&
 E_k&=V_k-V_-,\\
 B&=\operatorname{diag}(1,\ldots,1,16/27),&
 \mathcal T(A,s)&=A-B E(A,s).
 \end{aligned}
$$

**Theorem.** For every $k\ge1$ and every prescribed vector $W_i\ge128$, these critical points exist uniquely in their brackets throughout $\mathcal B$. The map $\mathcal T$ takes $\mathcal B$ into its interior and has Lipschitz constant at most $1/32$ in the maximum norm. The unique fixed point $A(s)$ yields the unique tuning with $k+2$ global maxima. All are nondegenerate. The normalized Jacobian $B E_A$ has maximum-norm condition number at most $33/31$, and the rescaled slopes satisfy
$$
 \|A(s)-A^*\|_\infty\le12\epsilon,\qquad
 |\partial_{s_j} A_i(s)|\le 12\cdot 2^{-|i-j|}.
 \tag{2}
$$

## Critical points and derivative estimates

Allow also zero $s_i$ by the analytic extension in *Sharp multiplicity*, (2). Whenever $s_i=0$, $T_{s_i}(v)=v^2/2$ and the inherited term in $U_i$ vanishes. Throughout the brackets $|v|\le13/10$ and $J_i''\le-1/5$ by (1). Indeed on the positive brackets $g''(v)\le3/(4\sqrt{63/64})$, and on the negative bracket $g''(v)=0$. At the centers the derivative in absolute value is at most $1/512+4\epsilon(13/10)<1/320$. Integration to the endpoints therefore gives opposite signs, proving existence, uniqueness in the brackets and analytic dependence by implicit inversion.

For a scalar function $f$ associated with row $i$, let
$$
 |f|_{i,X}=\sum_j 2^{|i-j|}|\partial_{X_j}f|,
 \qquad X=A\ \text{or}\ s .
$$
We hold $v$ fixed in these derivatives of $U_i$ and its offset derivatives. Moving a row by one costs at most a factor two. For matrices the maximum of the corresponding weighted absolute row sums defines a submultiplicative norm, denoted $\|\cdot\|_w$, also for rectangular products with matching indices. This follows from the triangle inequality on the indices. The norm dominates the usual maximum absolute row sum.

From $q_i=-A_{i-1}/(3/2-4s_i A_i/3)$ and $0<q_i<3/8$, direct differentiation gives
$$
 |q_i|_{i,A}\le2,\quad |q_i|_{i,s}\le1,\qquad
 |t_i|_{i,A}\le3\epsilon,\quad |t_i|_{i,s}\le1 .
$$
Indeed the first bound uses $2/(3/2)+(3/8)(4\epsilon/3)/(3/2)$, and the second uses $(3/8)(4/3)(9/16)/(3/2)$. For $|v|\le9/4$ we claim
$$
 \begin{aligned}
 |U_i'(v)|_{i,A}&\le13\epsilon |v|,& |U_i'(v)|_{i,s}&\le9|v|,\\
 |U_i(v)|_{i,A}&\le7\epsilon v^2,& |U_i(v)|_{i,s}&\le5v^2 .
 \end{aligned}\tag{3}
$$
For the first line differentiate the recursion for $U_i'$. The direct $t$ derivative of $t^{-1}U_{i-1}'(t^2v)$ is
$$
 -t^{-2} U_{i-1}'(t^2v)+2v U_{i-1}''(t^2v),
$$
of magnitude at most $4|v|$ by (1), including its limit at zero. The direct $s$ derivative of $T_s'$ is bounded by $4|v|$, by integrating $\partial_s T_s''(v)=(8v/9)(1-16sv/9)^{-3/2}$. An inherited bound $C|v|$ on the previous row contributes at most $2t_i C|v|$ on this row. Thus induction from zero gives the first line since $12\epsilon+13\epsilon^2\le13\epsilon$ and $8+9\epsilon\le9$. Integration from zero gives the second.

Stationarity eliminates the derivatives of the positions from value differentiation. For any bracketed critical value $V$ at position $v$ in row $i$, including the negative one in row $k$, (1) and (3) give
$$
 |V|\le5,\qquad
 \|\partial_A V-v\,\mathbf e_i^\top\|_{w,i}\le12\epsilon,\qquad
 |V|_{i,A}\le2,\qquad |V|_{i,s}\le9 ,
 \tag{4}
$$
where $\mathbf e_i$ is the coordinate vector and $\|\cdot\|_{w,i}$ denotes the weighted sum for the given row. In particular these bounds do not grow with the number of inherited terms.
