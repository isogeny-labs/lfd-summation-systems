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

## At most three phases at any scale

For the remainder of this paper we use a tighter version of the exterior certificate of *Endpoints*. It gives
$$
 G(\rho/2,x)<a\quad\text{for all }x>0
 \quad\text{if }\rho\notin(1.07,1.20),\quad 0\le\rho\le2. \tag{1}
$$
The checker covers $[0,1]\times[2^{-15},4]$ in $(q,x)$ using the directed upper bound of *Large Pool*. Starting with 17 dyadic strips, discard a box when it lies strictly in $0.535<q<0.600$ or its certified upper bound is below $a$. Otherwise bisect both axes. The completed cover tests 74,317 boxes including parents. The $x$ tails are below $0.2$ by *Large Pool*. Thus we may replace the strip in the definitions of $\rho_i$ and $P_i$ by $(1.07,1.20)$ without changing the clipped functions.

Since $I(1.20)<8I(1.07)$, the rates $ub^{-i}$ of four different levels cannot all lie in this strip for $b=2$ or $4$. For $b=4$ even three levels are impossible. In particular the following distribution formula needs at most three nontrivial factors.

# Distribution, support and regularity

Let $Y_b=P(U,\mathbf V)$, where $V_i$ are as in the proposition. For $z\ge a$ define
$$
 D_i(u,z)=\int_0^1\mathbf1_{\{P_i(u,v)\le z\}}\,dv .
$$
The distribution function is zero below $a$ and otherwise is
$$
 \Pr(Y_b\le z)=\frac{1}{\ln b}\int_1^b\prod_{i=1}^{10}D_i(u,z)\,\frac{du}{u}.
 \tag{2}
$$
Equivalently each factor subtracts from one the length of the union of the phase intervals where at least one grid point exceeds $z$. Overlapping intervals must be counted only once. The formula follows by conditioning on $U$ in the limiting model. The proposition also holds jointly with $U$ by the same argument with a test function of both coordinates. It does not assert convergence to random phases at a fixed deterministic $u$.

**Theorem.** The support is exactly $[L_b,C_*]$. The law is absolutely continuous, as is the conditional law of $P(u,\mathbf V)$ for every $u\in[1,b]$.

**Proof.** The input law has full support on the compact connected product of the scale interval and ten phase circles. Hence the support of the continuous image is its full range, a closed interval. Minimization over the independent phase coordinates and then the scale gives $L_b$ by *Recursion*. Every value is at most $C_*=\max G$. Let $(q_*,x_*)$ be the unique maximizer in *Maximizer* and $\rho_*=2q_*$. The scale $u_*=b^{i_*}I(\rho_*)$ lies in $(1,b)$ for $i_*=7$ when $b=2$ and $i_*=4$ when $b=4$, as verified below. Choosing the phase to include $x_*$ realizes $C_*$.

For absolute continuity fix $u$ and an active $q=\rho_i(u)/2$. In particular $1/2<q<1$. Recall the quantities from *Large Pool*,
$$
 \begin{aligned}
 w_j&=(1-q)q^j,\qquad
 D(x)=\sum_{j\ge0}w_j e^{-x2^j},\qquad
 L(x)=\sum_{j\ge0}w_j x2^j e^{-x2^j},\\
 C_l(x)&=(1-q)q^{-l}(1-e^{-x2^{-l}}),\\
 G(q,x)&=L(x)-x\max\left\{\sum_{l\ge1}2^{-l}z_l:
 0\le z_l\le C_l(x),\ \sum_{l\ge1}z_l\le D(x)\right\}.
 \end{aligned}
$$
The greedy rule fills the smallest indices first. At every $x>0$, $G$ thus agrees with one of the countably many price functions
$$
 F_h(x)=L(x)-x\left(2^{-h}D(x)+
                 \sum_{l<h}(2^{-l}-2^{-h}) C_l(x)\right),\qquad h\ge1,
$$
or with $F_\infty(x)=L(x)-x\sum_{l\ge1}2^{-l}C_l(x)$ when all capacities fit. These include partial final groups, exact fills and slack budget. Each is real analytic on $(0,\infty)$ by local uniform convergence on the complex right half-plane. The initial sums there have exponential decay in $2^j$ on compact sets, and $2^{-l}C_l$ is locally $O((4q)^{-l})$. They all tend to zero as $x\downarrow0$, using dominated convergence in $L$, bounded $D$ and the same estimate for the last sum.

A price function giving a value above $a$ therefore cannot be constant. For each fixed grid index $l$, its composition with $v\mapsto\rho_i(u)^{v-l}$ is analytic and nonconstant. Outside a discrete critical set it is locally invertible with locally Lipschitz inverse, so the preimage of a null set has measure zero by a countable cover. The winning value always exceeds $a$ by *Endpoints*. Membership of the maximum in a null set thus forces one of finitely many coordinates to belong to a countable union of null preimages. This proves conditional absolute continuity, and integration proves the unconditional assertion. $\square$
