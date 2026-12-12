# Sampling one phase at crossings of the other

Use *Distribution* with $b=2,4$, $\Lambda=\lambda_0 b^N$ and the minimizing scale $u_b$. Denote the two active levels by $i$ and $j=i-1$, with $i=8$ for ratio two and $i=5$ for ratio four. For $l=i,j$ let $\psi_l$ be a local real lift of the minimizing phase at level $l$. These lifts are smooth near $u_b$ by the two transverse ties of *Minima*. Write
$$
 f_l(u)=\phi_l(u)-\psi_l(u)+\xi_l
$$
where $\phi_l$ is the lift of *Quantitative outer-scale convergence* and $\xi_l$ is any real constant. The original deterministic model takes $\xi_i=\xi_j=0$.

**Crossing lemma.** There is a fixed neighborhood of $u_b$ where the following holds for all large $\Lambda$. Fix any real $t$ and let $u_k$ solve $f_i(u_k)=k+t$. For any $M$ consecutive such integers in the neighborhood and any phase arc $J$ of length at most $C\epsilon$, $0<\epsilon<1$,
$$
 \left|\sum_k\mathbf1_J(f_j(u_k)\bmod1)-M|J|\right|
 \ll_C M\Lambda^{-1/3}+\sqrt{\Lambda\epsilon}+\Lambda^{1/3}.
 \tag{1}
$$
The bound is uniform in the shifts, $t$ and the arc location.

**Proof.** Both $f_l$ have derivative $\asymp\Lambda$ there. On the real interval interpolating these indices put $Y(v)=f_j(f_i^{-1}(v+t))$. Then
$$
 Y''=\frac{f_j''f_i'-f_j'f_i''}{(f_i')^3}
 =\frac{h_j''h_i'-h_j'h_i''}{\Lambda(h_i')^3}
     +O(\ln\Lambda/\Lambda^2),\qquad h_l=b^l\rho_l .
$$
Here the right side is evaluated at $f_i^{-1}(v+t)$. Since $I(\rho_l)=u b^{-l}$, we have $h_l'=1/\ln\rho_l$ and
$$
 \frac{h_l''}{h_l'}=-\frac1u\int_0^1(1-z)\rho_l^{-z}\,dz.
$$
The integral strictly decreases with $\rho_l$ and $\rho_j>\rho_i>1$, giving $Y''\asymp1/\Lambda$ with positive sign. The second derivative test for exponential sums gives
$$
 \left|\sum_k e^{2\pi\mathrm i hY(k)}\right|
 \ll M\sqrt{h/\Lambda}+\sqrt{\Lambda/h}\qquad(h\ge1).
$$

Use the degree $H=\lfloor\Lambda^{1/3}\rfloor$ Selberg interval majorant and minorant. Their constant coefficients differ from $|J|$ by at most $1/(H+1)$ and their coefficients at $1\le h\le H$ have magnitude $O_C(\min(\epsilon,1/h)+1/H)$. Indeed the pointwise sandwiches give the same $L^1$ distance to the indicator as the constant term error, and the indicator coefficient is bounded by $\min(|J|,1/(\pi h))$. Endpoint conventions follow by taking slightly larger or smaller arcs. The cost from the constant terms is $O(M/H)$. The first part of the exponential sum bound costs $O(M\sqrt{H/\Lambda})$. The second costs
$$
 O_C\left(\sqrt{\Lambda}\left[
 H^{-1/2}+\sum_{h=1}^H h^{-1/2}\min(\epsilon,1/h)\right]\right)
 \ll_C\sqrt{\Lambda/H}+\sqrt{\Lambda\epsilon}
$$
by splitting at $1/\epsilon$. This proves (1). $\square$

The short arc factor in the low harmonics is essential for this estimate. A direct bound using $1/h$ alone would leave a term of order $\sqrt\Lambda$. The application to the full conditional event must still account for the motion of the endpoints along the crossings.
