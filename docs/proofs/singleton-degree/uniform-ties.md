For any finite number of independently placed contacts, weights of at least 128 guarantee a unique tuning that attains the maximum possible count of global maxima. We give an iteration with contraction factor at most $1/32$ and certify the errors in four examples, including one with 128 contacts.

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

## Jacobian bounds and the fixed point

Set $q=3/8$ and $t=\epsilon/2$ as upper bounds here. For $i<k$ the weighted sum in row $i$ of $I-BE_A$ is at most
$$
 1/64+12\epsilon+
 2\left(6\epsilon q^2+45t^2\epsilon+2t^3\right)<1/32 .
$$
The first term uses $|1-v_i|$, the second uses (4), and the factor two moves the row $i+1$ estimates for $s_{i+1}q_{i+1}^3$ and $t_{i+1}^3V_{i+1}$ back to row $i$. For $BE_s$ the same product rule gives at most
$$
 9+2\left(q^3+3\epsilon q^2+15t^2+9t^3\right)<11 .
$$
For the terminal row the respective bounds are $(16/27)(2/64+24\epsilon)<1/32$ and $(16/27)18<11$. We have proved
$$
 \|I-BE_A\|_w\le1/32,\qquad \|BE_s\|_w\le11 . \tag{5}
$$
In particular $\|\mathcal T(A^*,s)-A^*\|_\infty\le11\epsilon$ by integration from the corner $s=0$, where $E(A^*,0)=0$. Since $11/16384+1/(32\cdot512)<1/512$, (5) proves strict inclusion and contraction. The fixed point theorem gives the unique solution in the box. A Neumann series bounds $\|(BE_A)^{-1}\|_w$ by $32/31$, and $\|BE_A\|_w\le33/32$. In particular the unnormalized rescaled system has $\|E_A\|_\infty\le(27/16)(33/32)$ and $\|E_A^{-1}\|_\infty\le32/31$. Implicit differentiation bounds $\|\partial_s A(s)\|_w$ by $352/31<12$, proving (2). For example, if two parameter vectors differ only at indices of distance at least $m$ from row $i$, the change in $A_i$ is at most $12\cdot2^{-m}\|s-\widetilde s\|_\infty$ by integration.

For positive $s_i$ the contact $b_i$ sits at $s_i q_i^2<1/2$ just before rescaling and at $9/(16s_i)>2$ just after. Thus the reconstructed contacts are ordered and the bracketed positive positions fall strictly in their designated intervals. The original successive value differences are $P_i^3 E_i$ by *Sharp multiplicity*, (3) and (6). At the fixed point we therefore have $k+2$ nondegenerate equal local maxima. The local maximum count there makes them global. Conversely, by the enclosure lemma, every full tie would have slopes in the box. There is only one local maximum per designated interval, so those maxima must be the bracketed ones. This gives the same fixed point. The nonsingular triangular change in (8) of *Sharp multiplicity* also gives transversality for every such positive vector. $\square$

# Computable error estimates

For a candidate $\widehat A\in\mathcal B$ and fixed $s$, write
$$
 \delta=\frac{32}{31}\|B E(\widehat A,s)\|_\infty .
$$
The contraction gives $\|\widehat A-A(s)\|_\infty\le\delta$ by the triangle inequality. In exact arithmetic, $n$ iterations from $A^*$ give error at most $12\epsilon\,32^{-n}$. If the $n$th update has maximum-norm error at most $\eta_n$ and stays in the box, then the next error is at most the previous error divided by 32 plus $\eta_n$. The residual test applies independently of the method producing the candidate.

Write $v$ for any of the bracketed positions. Stationarity, (3), the bracket curvature and $|v|\le13/10$ give
$$
 \|\partial_A v\|_1\le 5(1+13\epsilon\cdot13/10)<6,\qquad
 \|\partial_s v\|_1\le5\cdot9\cdot13/10<60 ,
$$
where the derivatives are partial and the norm is the unweighted absolute row sum. Thus the position error from using $\widehat A$ is at most $6\delta$. The true normalized position differs from its limiting center by at most $132\epsilon$, by (2) and comparison with $s=0$. These bounds are in addition to any numerical error in solving the critical point equations.

## Returning to original units

The original positive positions are $P_i^2 v_i$ and the negative one is $P_k^2 l$. The successive gaps, in decreasing position order, are $P_i^2 G_i$ with
$$
 G_i=v_i-t_{i+1}^2 v_{i+1}\quad(i<k),\qquad G_k=v_k-l .
$$
All $G_i>9/10$. At fixed $s$ the absolute row sum of $\partial_A G_i$ is at most 12 by the position bounds and $|\partial_A t_{i+1}|_1\le3\epsilon$. The error of a normalized gap is thus at most $12\delta$ and the log error at most $14\delta$. Compared with the limiting constants one has $|G_i-1|\le133\epsilon$ for $i<k$ and $|G_k-27/16|\le264\epsilon$.

The reverse formula gives $\|\partial_A\log q_i\|_1<3$ and $\|\partial_s\log q_i\|_1<1$ throughout the box. Since $t_i=4s_iq_i/3$, at fixed positive $s$ the log error of $P_i$ is at most $3i\delta$. Consequently for the computed and true original gaps $\widehat\Delta_i,\Delta_i$,
$$
 \left|\log\frac{\widehat\Delta_i}{\Delta_i}\right|
 \le (6i+14)\delta . \tag{6}
$$
The same argument gives log error at most $6i\delta$ for $b_i=P_{i-1}^2 s_i q_i^2$. For the absolute position at stage $i$, including the negative maximum at stage $k$, the bound is $(6i+15)\delta$ by $|v|>2/5$. These error estimates assume the formulas at the candidate are evaluated exactly, or enclosed with their own interval errors.

Finally $\left|\log(3q_i)\right|\le37\epsilon$ by (2) and integration from the corner. Replacing $P_i$ by $Q_i=\prod_{j=1}^i(4s_j/9)$ can therefore cost up to $37i\epsilon$ in the log of the scale, and $74i\epsilon$ for its square. Keeping $P_i$ exact avoids using a fixed-dimension relative asymptotic in a regime where that estimate need not be small.

# Reproducible construction

Run with Python 3.10 or later and assertions enabled in the proof directory. The second checker imports the rational interval arithmetic of the first.

    python3 verify_nested_ties.py | diff - nested-ties-checks.txt
    python3 verify_uniform_ties.py | diff - uniform-ties-checks.txt
    python3 verify_uniform_ties.py --csv uniform-ties.csv

The CSV records $A_i$, $v_i$ and the final $l$ in normalized coordinates, with $W_i$ in row $i\ge1$. The certificates apply to the full precision values, before rounding for display. For example, the 128-contact case takes $W_i=2^{7+(17(i-1)\bmod58)}$ and yields $A_0$ approximately $-0.50000226041827149205$.

The code proposes slopes by twelve decimal iterations using Newton updates for the critical positions. The certificate evaluates these candidates independently by rational intervals with outward rounding to multiples of $2^{-320}$, including integer square root bounds. To avoid division by tiny powers it uses
$$
 \begin{aligned}
 \frac{U_i(v)}{v^2}
 &=t_i\frac{U_{i-1}(t_i^2v)}{(t_i^2v)^2}
   +\frac{4(w+1/2)}{3(1+w)^2},\\
 \frac{U_i'(v)}v
 &=t_i\frac{U_{i-1}'(t_i^2v)}{t_i^2v}+\frac2{1+w},
 \qquad w=\sqrt{1-16s_i v/9}.
 \end{aligned}
$$
The quotients use their continuous limits at zero. After twelve levels the remaining history is enclosed by (1), including the corresponding curvature bound. The proposal may replace this history by a quadratic, but the certificate includes the entire remainder.

For each proposed position in its bracket, an upper bound $e$ on the absolute critical point residual puts the exact critical point at the proposed slopes within $5e$ by the curvature bound. The critical value increases by at most $5e^2$ since the derivative decreases. The resulting intervals bound the exact normalized tie residual and hence $\delta$. The four test vectors have $1,2,16,128$ contacts. Each has certified slope error below $2^{-120}$ and normalized position error below $6\cdot2^{-120}+2^{-124}<2^{-117}$. The printed slope summaries use fewer digits. The analytic argument supplies the threshold for all dimensions and all the allowed weight vectors.

## Scope

This theorem applies to independently placed contacts. The numerical examples use the same model. They do not establish a tuning on a specified mesh, or four maximizing phases at a fixed rectangle aspect. The original scalar problem at $\tau=p$, $\beta=0$ retains the restrictions in *Global phase multiplicity and nested scales*. Full spectrum for the square and the number of exceptional exponents in a mesh window are separate questions. No aspect or arithmetic type is assigned to either actual optimizer. No equidistribution is assumed on an admissible block orbit. The contact count $k$ is unrelated to the dimension parameter below.

The arithmetic interpretation has a separate gauge on shifts. Retain the assumptions of *Generic law*, Section 6, including irrational $\sigma$, fixed positive $s$ and lower height $h$ in that setting, divergence at every positive cutoff and summability for the grouped peaks above $h/2$. For a prescribed first sequence, suppression means finite Hausdorff measure in the shift gauge on some open arc of fixed second shifts at the specified exact limsup height. By *Exact supremum of suppressed interval widths*, the supremal normalized width $\ln(H/h)/p$ obtainable by choosing the first sequence equals the minimum of the scalar phase width over the nonempty compact divergent phase set. Write $\mathcal M(r,p)$ for the set of maximizing phases. Each nonempty compact subset of $\mathcal M(r,p)$ thus gives the scalar maximum. In particular either extreme singleton and the pair are possible abstract phase sets at any exceptional exponent. For the pure power gauge the continued fraction examples of *Generic law* allow each such finite prescription separately at fixed exponent, with arbitrarily rapid denominator growth.

Under the divergence test almost every sequence of independent uniform first shifts has no suppressed height by *Exact positive heights*. Infinite measure on every open arc does not imply membership of any particular second shift. By *Dual sums* the original recursion uses the pair of zero shifts. Neither the abstract examples nor the result on independent first shifts classifies that pair.

## Relation to the original recursion

The probability defining a height is logarithmic sampling of the outer scale within a block. The letters $\tau,\beta$ above are local to the height analysis and separate from the recursion and sampling notation below.

With $t=\ln(\beta A/p_0)$ and $p_0$ the Gaussian tail, *Recursion* uses $F_b(t)=\beta M_\tau/p_0$. The field limit precedes the outer-scale limit. We prove no simultaneous growth theorem for field degree and multiplier. The adjustable construction of *Attainable* allows continuous means and has a different outer limit concentrated at $C_*$.

At each fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A fraction tending to one of ordered tuples have distinct members and vanishing error. The estimate gives no law for exceptional tuples. Each step retains at least $2^{n^2/4-O(n^{1.96})}$ choices. Every sibling contains the common seed, extends its parent, preserves the prescribed unrestricted solution orbit and can be the next parent. Here $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

For every sibling, arbitrary offsets and nonzero $b_*,c'$, *Conditioned* intersects the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/(c')^2)$. An empty intersection gives the unit through degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ for every binary basis and monomial order. Independent mathematical review is pending.
