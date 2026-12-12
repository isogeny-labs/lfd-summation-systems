# Derivative jumps of the two density remainders

Let $R_b$ be the Lipschitz function in (2) of *Expansions*. Define
$$
 J_b(c)=R_b'(c+)-R_b'(c-)
$$
at each interior point of the support. We use interior derivatives at the endpoints.

## Removing all derivative jumps

**Proposition.** Both one-sided derivatives exist and are finite. Only finitely many $J_b(c)$ can be nonzero, and
$$
 T_b(z)=R_b(z)-\sum_{c:J_b(c)\ne0} J_b(c)(z-c)_+
$$
belongs to $C^{1,1/2}([L_b,C_*])$.

**Proof.** Away from the finite exceptional set of *Density* and the finite subtraction list of *Constants*, $R_b$ is analytic. On either available side of every point, *Expansions* gives a convergent series in $\sqrt t$, where $t$ is distance from the point. The subtractions remove all terms of degree one in $\sqrt t$ and leave no logarithms. Consequently the derivative on each side is also analytic in $\sqrt t$ up to zero, with finite limiting value equal to the one-sided derivative. The linear correction at $c$ changes the derivative on its right by $-J_b(c)$, so the corrected derivatives agree. Each analytic function of $\sqrt t$ is locally half-Hölder in $t$ by the mean value theorem. Across a common center use $\sqrt s+\sqrt t\le\sqrt{2(s+t)}$. Compactness gives the global bound. $\square$

## Sign convention at the doubling threshold

As a check, at the threshold $z^\dagger$ of *Comparison* the excess of the ratio-two distribution function over its analytic continuation from above is
$$
 (z^\dagger-z)^2 H(z^\dagger-z)
$$
on the left, where $H$ is analytic and $10123664.81162<H(0)<10123664.81164$ by *Regularity*. The square-root corrections are analytic near this point. Thus
$$
 -20247329.62328<J_2(z^\dagger)=-2H(0)<-20247329.62324,\qquad
 J_4(z^\dagger)=0 .
$$
This uses the right derivative minus the left derivative of the density remainder, hence the negative sign for a positive quadratic correction to the distribution function on the left.
