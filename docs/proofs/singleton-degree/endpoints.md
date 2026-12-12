# Covering all slow scales by one interval of roots

For the original recursion use $b=2$ or $4$ and $I(\rho)=1-\rho+\rho\ln\rho$ as in *Recursion*. Its endpoint formula is
$$
 L_b=\min_{1\le u\le b}\max\left\{C_{\rm mid},
    \sup_{i,\rho:\ I(\rho)=ub^{-i},\ 0<\rho<2} h(\rho)\right\},
 \qquad
 h(\rho)=\min_{v\bmod1}\max_{l\in\mathbb Z}G(\rho/2,\rho^{v-l}).
$$
Here $C_{\rm mid}=\max_{x>0}G(1/2,x)$ and $i$ ranges over integers. The limit function $G$ is the initial loss less the optimal replacement value defined in *Large Pool*.

**Lemma.** For each ratio take the following closed interval $[r,s]$.
$$
 \begin{array}{c|cc}
 b&r&s\\\hline
 2&1.0995&1.142\\
 4&1.0800&1.1622
 \end{array}
$$
Then $L_b\ge\min_{r\le\rho\le s} h(\rho)$.

**Proof.** In both rows $I(s)>bI(r)>0$. The checker bounds $I(1+y)$ from below and above by partial sums through degrees 15 and 16 of
$$
 \sum_{n\ge2}\frac{(-1)^n y^n}{n(n-1)} ,
$$
obtained by integrating the alternating series for $\ln(1+y)$. The comparisons use rational arithmetic. For each $u$ take the largest integer $i$ with $ub^{-i}\ge I(r)$. Then $ub^{-i}<bI(r)<I(s)$. Since $I$ is strictly increasing on $(1,2)$ there is an eligible root in this interval. This proves the claim. $\square$

To cover the phase circle for fixed $\rho>1$, take any $a_0>0$. Every grid contains a representative $y$ in $[a_0,\rho a_0]$ and contains all $y\rho^j$ with $j\in\mathbb Z$. A lower certificate may therefore cover $(\rho,y)$ in this compact region by boxes, exhibiting on each box just one integer $j$ and a valid lower estimate for $G(\rho/2,y\rho^j)$. No consistency of the chosen integer between boxes is required.
