# A second expansion at the sixth replacement group

Use *Maximizer*, Section 1, with $h=6$. Near the unique limiting optimizer $z_*=(q_*,x_*)$ write $G=N/Z$ and $G_m=N_m/Z_m$ for the limiting and finite scaled losses at an unrestricted breakpoint. We work on a fixed compact neighborhood within the region where the sixth replacement group is strictly partial. This is also the active group of the finite loss there for all sufficiently large $m$. At this stage $q=m/(2\lambda)$ and $x=T s_m/2^m$ are treated as independent variables.

Define polynomials
$$
 a(i)=i(i-1)/2,\qquad
 b(i)=\tfrac12\left(a(i)^2-i(i-1)(2i-1)/6\right).
$$
For $F=N,Z$ let $F^{[1]}$ and $F^{[2]}$ multiply each term of exponent $i$ in $q$ by $-a(i)$ and $b(i)$ respectively. This convention includes negative exponents in the finite replacement sum.

**Lemma.** Uniformly on this neighborhood, including any fixed number of partial derivatives,
$$
 \begin{aligned}
 G_m&=G+H/m+W/m^2+O(m^{-3}),\\
 H&=(N^{[1]}-G Z^{[1]})/Z,\\
 W&=(N^{[2]}-G Z^{[2]}-H Z^{[1]})/Z .
 \end{aligned} \tag{1}
$$

**Proof.** For $0\le i\le m$ the multiplier on $q^i$ is $\prod_{j=0}^{i-1}(1-j/m)$. Inclusion-exclusion through order two gives $1-a(i)/m+b(i)/m^2$. Indeed $b(i)$ is the sum of pair products of the integers $0,\ldots,i-1$. The absolute error is at most the sum of triple products of the probabilities $j/m$, hence at most $a(i)^3/(6m^3)$. For $i>m$ the actual multiplier vanishes and the error is $O(i^6/m^3)$ by direct comparison. For $i=-l$ the multiplier is $\prod_{j=1}^l(1+j/m)^{-1}$. Its second coefficient is half the sum of $(\sum_{j=1}^l j)^2$ and $\sum_{j=1}^l j^2$, exactly $b(-l)$. Taylor remainders are uniform because $1\le l\le5$.

The coefficient errors are independent of $q,x$. Differentiating the positive powers of $q$ costs only polynomial factors in $i$ on the compact neighborhood, where $q$ is bounded away from zero and one. For the numerator, derivatives in $x$ introduce powers of $2^i$ controlled by $e^{-x2^i}$ since $x$ is bounded away from zero. Thus the errors in the summed expansions of $N_m,Z_m$ and their derivatives are $O(m^{-3})$. Taking the quotient proves (1) since $Z_m\ge1$. $\square$
