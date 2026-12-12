# Crossing of two switches on different levels

Use a common scale coordinate $q$ at the smaller rate $I(2q)$, with $I(r)=1-r+r\ln r$. A second level has rate $b^k I(2q)$ for a positive integer $k$. Express both switch heights $M_1,M_2$ as functions of $q$, including this rate change in all derivatives. Let
$$
 M_1(q_0)=M_2(q_0)=c,\qquad A_i=M_i'(q_0).
$$
Consider an interior height and assume each switch is a two-way tie with nonzero vertical derivatives and with $A_1 A_2(A_1-A_2)\ne0$. Assume the remaining levels have analytic conditional probabilities near the crossing, with product $B(q,z)$. Write $C_i$ for the signed phase coefficient in (4) of *Derivative Modulus* at the corresponding tie, evaluated in its own grid coordinates. The common scale density is $\lambda_b(q)=2\ln(2q)/(I(2q)\ln b)$.

**Proposition.** The interaction of the two selected arcs contributes
$$
 J=\lambda_b(q_0) B(q_0,c) C_1 C_2
     |A_1 A_2|\,|1/A_1-1/A_2|^3 \tag{1}
$$
to the right limit of $f_b''$ minus the left limit. Locally the density contribution is analytic plus $(z-c)_+^2$ times an analytic factor with value $J/2$ at $c$. When $B(q_0,c)>0$ this contribution is $C^{1,1}$ and fails to be twice differentiable at $c$.

**Proof.** Expand the product of the two phase lengths using the switch correction in *Derivative Modulus*. Terms with at most one switch correction integrate analytically in $z$ on a fixed short scale interval about $q_0$, since the individual moving cuts $l_i(z)=M_i^{-1}(z)$ are analytic. The double correction is the integral of
$$
 \lambda_b(q) B(q,z) \prod_{i=1}^2 (M_i(q)-z)_+ C_i(q,M_i(q)-z)
$$
where the two phase factors extend analytically. Factor $M_i(q)-z$ as $(q-l_i(z))$ times an analytic unit with value $A_i$. After extracting its absolute value, orient the positive part toward increasing $q$ by $(l_i-q)_+=(q-l_i)_+-(q-l_i)$. All extra terms have at most one moving cut and again integrate analytically. Thus we are reduced to the integral of
$$
 W(q,z)(q-l_1(z))_+(q-l_2(z))_+,\qquad
 W(q_0,c)=\lambda_b(q_0) B(q_0,c) C_1 C_2 |A_1 A_2|.
$$

Order the labels so $l_2'(c)>l_1'(c)$. The left germ integrates the ordinary product from $l_1$ to the fixed upper endpoint. The right germ starts at $l_2$. Subtract the analytic continuation of the left germ from the right and set $q=l_1+t(l_2-l_1)$. The result for the distribution function is
$$
 (l_2-l_1)^3\int_0^1 W(l_1+t(l_2-l_1),z)t(1-t)\,dt .
$$
The integral is analytic and equals $W(q_0,c)/6$ at the crossing. Since $l_i'(c)=1/A_i$, differentiation proves (1). $\square$

The formula applies to this arc pair alone. An exhaustive classification also requires checking the activity and isolation hypotheses, other simultaneous events, vanishing phase factors and the behavior at the ends of the support.
