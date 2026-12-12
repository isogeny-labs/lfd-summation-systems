# The full singularity list

Let $f_b$ be the continuous density of the original limiting law of *Distribution* on $[L_b,C_*]$. At an endpoint we ask for a real analytic extension of the interior germ. At an interior point we require a single analytic germ for both sides.

**Theorem.** The ratio-two density has exactly **20** interior failures of real analyticity and the ratio-four density has exactly **19**. Both endpoints admit analytic extension for both laws. All interior failures are in the following disjoint lists.

| Source | Ratio two | Ratio four | First power | Local regularity |
|:--|--:|--:|:--:|:--|
| *Constants*, tangencies | 5 | 6 | $1/2$ | $C^{0,1/2}$ |
| *Corners*, derivative jumps | 4 | 6 | $1$ | $C^{0,1}$ |
| *Derivative Modulus*, switch and peak | 6 | 4 | $3/2$ | $C^{1,1/2}$ |
| Two switches, table below | 5 | 3 | $2$ | $C^{1,1}$ |

The Hölder exponents $1/2$ are optimal. At powers one and two the first and second derivatives, respectively, have distinct finite one-sided values. There are no further failures at which more derivatives agree.

## Reading the lists

Write $t=z-c$, $t_+=\max(t,0)$. After subtracting a polynomial the first nonanalytic term is $a(\sigma t)_+^\gamma$, with error $o(|t|^\gamma)$ and $\sigma=\pm1$. The polynomial uses the common lower-order derivatives, plus the left coefficient at the indicated order for integer $\gamma$. Use the following conventions to recover every signed coefficient.

* Use $A_{b,-}(c)$ of *Constants* for $\sigma=-1$ and $\gamma=1/2$.
* Use $J_b(c)$ of *Corners* for $\sigma=+1$ and $\gamma=1$. These jump centers are disjoint from the square-root centers, so the earlier subtractions are analytic there.
* Use **only the second table** of *Derivative Modulus* for $\gamma=3/2$, with its side $\sigma$ and $a=2\sigma a_{b,\sigma}(c)/3$. Its first table refines the already listed tangencies. The corrections to the original density are locally analytic at every center in its second table.
* Use $J/2$ in the new table for $\sigma=+1$ and $\gamma=2$, with $J=f_b''(c+)-f_b''(c-)$.

The companion file `analyticity-checks.txt` lists the centers in increasing order for each ratio with exact rational error radii, exponents, sides and coefficients. The radii come from directed bounds in the cited tables and the new check below. Each location interval has width below $10^{-8}$ and each signed coefficient interval has width below $10^{-3}$ times its minimum absolute value.

## Additional interior locations

P$h$ means the exact fill tying prices $h,h+1$ at one grid point. G$hj$ means price $h$ at $x$ ties price $j$ at $2qx$. The two columns of labels are in order of increasing rate. Their rate ratio is $b$. The location errors below are less than $10^{-12}$. The errors in $J$ are below two except for the higher G65 and P7 crossing, where the error is below 6000.

| $b$ | First | Second | $c$ | $J$ |
|--:|:--|:--|--:|--:|
| 2 | G65 | P7 | 0.217178479328 | $-790456807$ |
| 2 | P5 | G76 | 0.217181840418 | $-139346514974$ |
| 2 | G65 | P6 | 0.217230542467 | $-121419726113$ |
| 2 | G65 | P7 | 0.217238235356 | $-194295650711746$ |
| 2 | P5 | P6 | 0.217355534634 | $-264231319549$ |
| 4 | G55 | P6 | 0.216942612796 | $-5069122699$ |
| 4 | G55 | P7 | 0.217006291714 | $-15510505830$ |
| 4 | G55 | P8 | 0.217007819221 | $-6351512821$ |

In particular G65 and P7 meet twice for ratio two. The higher crossing lies between the G65 switch and peak at $0.217238174698$ and the G65 tangency at $0.2172383354622$. Their leading powers are $3/2$, $2$ and $1/2$ in increasing order of location.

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
