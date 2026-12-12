# Distribution of maxima in one period

Use *Worst-case gauge law for exact heights* with irrational $\sigma$, $b=2,4$, $\Lambda=\lambda_0 b^N$, $R=\Lambda^{1/(3-2\tau)}$, $0\le\beta<\tau\le1/54$, $p=\tau-\beta$ and fixed $s>0$. Fix one sequence of first translations $\eta_N$ for the entire discussion. We ask which heights have large exact level sets in the variable $\xi$, the second translation held fixed across blocks. For each convergent $m/Q$ put
$$
 l_Q=Q^{-1/p},\qquad u_Q=Q|\sigma-m/Q|^p,\qquad
 U=u_Q^{-1/p},\qquad T=R l_Q .
$$
Write $M_Q$ for the maximum of the normalized corrections on all blocks selecting this convergent in the band, zero for an empty group. In the coordinate $y=\xi/l_Q$ this is periodic with period $D_Q=1/(Q l_Q)$. Use the locally finite measure on positive heights
$$
 \nu_Q(B)=|\{0\le y<D_Q:M_Q(l_Q y)\in B\}|,
$$
where $|\cdot|$ is Lebesgue length. The measure is unnormalized. The expanding period includes long regions at very small heights.

**Tail lemma.** There are constants $0<c_0<C_0<\infty$ depending only on the geometry and exponents such that for each fixed $H>0$, along any sequence with $Q\to\infty$ and $u_Q\to0$,
$$
 c_0 H^{-1/p}\le \nu_Q((H,\infty))\le C_0 H^{-1/p}
 \tag{1}
$$
eventually. The upper bound applies for all large $Q$ without the condition on $u_Q$. Among the contributing blocks those with $T>A H^{1/p}$ cost a total length $O(H^{-1/p} A^{-(1-2p)})$ for $A\ge1$.

**Proof.** Up to translation the individual profiles are $T^p J(z,Ty)$ with $|z|=DT/U$ and $J(z,x)\le C(1+|x|)^{-1/2}$. Thus exceeding $H$ requires $T\ge c_1 H^{1/p}$ and gives a length at most
$$
 2C^2 H^{-2} T^{-1+2p}
   =2C^2 H^{-1/p}(T/H^{1/p})^{-1+2p}
$$
per period. The $T$ values belong to a geometric progression of ratio $\lambda=b^{1/(3-2\tau)}>1$. Geometric summation proves both upper bounds.

For the lower bound choose $j_0,r_0>0$ with $J(z,x)\ge j_0$ for $|x|,|z|\le r_0$ by the interior rectangle of *Exceptional fixed translations*. Fix $A_0>0$ with $A_0^p j_0>1$. There is a block with $A_0 H^{1/p}\le T<\lambda A_0 H^{1/p}$ for all large $Q$. Along the indicated sequence $T/U\to0$, so this block lies in the band and selects the convergent by the integer determinant argument in *Worst-case gauge law*. It exceeds $H$ on a translated interval of length $2r_0/T$, contained within one cell for large $Q$. This proves (1). $\square$

In particular for any fixed $K$ large enough that $C_0K^{-1/p}<c_0/2$,
$$
 \nu_Q((H,KH])\ge (c_0/2)H^{-1/p}
$$
eventually on every such sequence. The bound is independent of the placements of the translated copies.
