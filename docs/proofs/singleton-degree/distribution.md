# Logarithmic sampling of the original recursion

Let $b=2^{1+\tau}$ for trace class $\tau=0,1$, and choose any admissible positive mean $\lambda_0$ in *Recursion*. For fixed finite $w_0$ put $p=1-\Phi(w_0)$, $A=\sqrt2\varphi(w_0)$, $t=\ln(\beta A/p)$ and $F_b(t)=\beta M_\tau/p$. The worst critical gap $M_\tau$ is evaluated first, at each fixed $\beta$. The random variable in this paper is the outer scale
$$
 t=\lambda_0 b^N U,\qquad
 \Pr(U\in du)=\frac{du}{u\ln b},\quad 1\le u\le b.
$$
We let $N$ tend to infinity through integers.

## Ten phases suffice

Put $a=0.21688$ and $I(\rho)=1-\rho+\rho\ln\rho$. For $i=1,\dots,10$, let $\rho_i(u)$ denote the root of $I(\rho)=u b^{-i}$ in $(1.05,1.22)$ if present. For $v\in\mathbb R/\mathbb Z$ take
$$
 P_i(u,v)=\max\left(a,\ \max_{l\in\mathbb Z}
  G\big(\rho_i(u)/2,\rho_i(u)^{v-l}\big)\right)
$$
when the root is present, and $P_i=a$ otherwise. Here $G$ is the limiting loss function of *Large Pool*. These are continuous functions on $[1,b]$ times the phase circle. Indeed the exterior bound of *Endpoints* is strictly below $a$ at the two boundary roots. The tails outside $2^{-15}\le x\le4$ are below $0.2$, so for $0\le v\le1$ only $|l|\le220$ need be retained since $219\ln(1.05)>15\ln2$.

All other roots and the central baseline can be discarded from the maximum. By *Endpoints*, (3), a competing root must be in this open strip. Indices $i\le0$ have rate at least one and $i>10$ have rate at most $2^{-10}<I(1.05)$. Moreover *Endpoints*, (1), gives $L_b>a$, so the clipping cannot change the maximum for any phase vector. Write
$$
 P(u,\mathbf v)=\max_{1\le i\le10} P_i(u,v_i).
$$

**Proposition.** For independent uniform phases $V_i$ independent of $U$,
$$
 F_b(\lambda_0 b^N U)\ \Longrightarrow\ P(U,\mathbf V).
$$

**Proof.** For each present root use the deterministic phase $\phi_{N,i}(u)$ of (3) in *Recursion*, modulo one. Assign zero to absent coordinates. Then
$$
 \sup_{1\le u\le b}
 \left|F_b(\lambda_0 b^N u)-P(u,\boldsymbol\phi_N(u))\right|\to0.
$$
Otherwise extract a violating sequence with $u\to u_0$ and converging phases for all branches interior at $u_0$ in the sense of *Recursion*, by a diagonal subsequence. Equation (5) of that paper gives the limiting maximum, which equals the limit of the displayed finite model by the exclusions just proved. At an entry or exit from the strip the clipped coordinate converges to $a$ independently of the phase. This contradicts the violation.

Separate $[1,b]$ at the finitely many entry and exit points. On a closed interval in any resulting open piece, the present phases become jointly uniform by the equidistribution argument of *Recursion*. This holds on every fixed subinterval, hence jointly with $u$ under its stated density. To see this, integrate a continuous test function of $P$ by freezing the slow argument and density on each of a fine finite partition of the interval. The error tends uniformly to zero with the mesh. Remove arbitrarily short neighborhoods of the finitely many endpoints and then let their lengths tend to zero. The absent phases have no effect, proving the claim. $\square$
