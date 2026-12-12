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

# Sharp lower tail

**Theorem.** For $b=2,4$, as $\epsilon\downarrow0$,
$$
 \Pr(Y_b\le L_b+\epsilon)=c_b\epsilon^3+O(\epsilon^4).
 \tag{3}
$$
We give $c_b$ in terms of the two minimizing roots of *Minima*. The three powers arise from one scale coordinate and two phase coordinates.

Write $u_b$ for the unique minimizing scale. The increasing and decreasing active levels there are $i$ and $i-1$, respectively, with $i=8$ for $b=2$ and $i=5$ for $b=4$. Put
$$
 m_j(u)=\min_v P_j(u,v),\qquad
 \alpha=m_i'(u_b)>0,\qquad \gamma=-m_{i-1}'(u_b)>0 .
$$
For either active level $j$, let $\rho=\rho_j(u_b)$, $q=\rho/2$ and $y$ denote the lower of the two tied points of its minimizing grid. The phase moves both points by the same multiplicative factor $\rho^{\Delta v}$. Define
$$
 A_j=(\ln\rho)y G_x(q,y)>0,\qquad
 B_j=-(\ln\rho)\rho y G_x(q,\rho y)>0,\qquad
 w_j^*=\frac1{A_j}+\frac1{B_j}.
$$
The derivatives exist by strict partial use of the certified replacement groups at the ties. With $h$ as in *Minima*, $m_j'(u_b)=h'(\rho)/(b^j\ln\rho)$. Then
$$
 \boxed{\displaystyle c_b=\frac{w_i^*w_{i-1}^*}{u_b\ln b}
                 \frac{(\alpha+\gamma)^3}{6\alpha^2\gamma^2}.}
 \tag{4}
$$

**Proof.** First eliminate every inactive phase, not just its minimum. The directed rate bounds in the checker yield
$$
 u_b b^{-(i-2)}>I(1.20),\qquad u_b b^{-(i+1)}<I(1.07).
$$
They hold with strict margins on the scale boxes from *Minima*. By monotonicity in the level and (1), all inactive factors in (2) equal one near $u_b$ for $z\ge L_b$. In particular no extra probability for avoiding a high inactive phase enters (4).

The minimum over phases at scale $u$ is continuous by compactness, has its unique minimum at $u_b$ and is locally $\max(m_i(u),m_{i-1}(u))$. By *Minima* these two functions are smooth near $u_b$ and cross with the indicated nonzero slopes. Thus $Y_b\le L_b+\epsilon$ requires $|U-u_b|=O(\epsilon)$. For each active level the conditional sublevel set in phase is confined to a neighborhood of the unique minimizing phase by the same compactness argument. In this neighborhood only the two tied points can matter, by the strict gap to every other grid point at the tie and the finite reduction. Their values depend analytically on the scale and phase because their final groups are strictly partial. The tie phase continues smoothly by the implicit function theorem, giving the local minimizer at each nearby scale.

Center a local phase coordinate $v$ at this moving tie. At $u_b$ the two derivatives are $A_j$ and $-B_j$. They retain their signs nearby. Hence for $|u-u_b|=O(\epsilon)$, inverting the two branches on their respective sides of the tie gives
$$
 D_j(u,L_b+\epsilon)
   = w_j^*(L_b+\epsilon-m_j(u))_++O(\epsilon^2).
$$
For a positive excess of size $O(\epsilon)$ each inverse contributes that excess divided by the magnitude of its local slope with a uniform quadratic remainder. Replacing the local slope by its value at $u_b$ costs $O(\epsilon^2)$. For a negative excess the set is empty.

Substitute $u=u_b+\epsilon z$ into (2). To first order in $\epsilon$ the two factors are $\epsilon w_i^*(1-\alpha z)_+$ and $\epsilon w_{i-1}^*(1+\gamma z)_+$, uniformly for bounded $z$. All relevant $z$ lie in a fixed bounded interval. The density contributes $1/(u_b\ln b)+O(\epsilon)$ and the scale element contributes another $\epsilon$. The elementary integral
$$
 \int_{-1/\gamma}^{1/\alpha}(1-\alpha z)(1+\gamma z)\,dz
 =\frac{(\alpha+\gamma)^3}{6\alpha^2\gamma^2}
$$
proves (3)–(4), including the uniform remainder. $\square$

# Sharp upper tail

**Theorem.** Let $Q=-\nabla^2G(q_*,x_*)$, positive definite by *Maximizer*. Then
$$
 \Pr(Y_b\ge C_*-\epsilon)=d_b\epsilon+O(\epsilon^2),\qquad
 \boxed{\displaystyle d_b=\frac{4\pi}
  {x_* I(\rho_*)\ln b\sqrt{\det Q}}.} \tag{5}
$$
In fact the upper tail for ratio two is exactly twice that for ratio four throughout some common one-sided neighborhood of $C_*$.

**Proof.** Equality with $C_*$ requires $\rho=2q_*$ and a grid passing through $x_*$. There is exactly one corresponding level $i_*$ and scale $u_*=b^{i_*}I(\rho_*)$ in $[1,b]$, since $1<u_*<b$. There is exactly one corresponding phase on its circle. In a local lift write $x=\rho^{v-l}$ at the attaining grid point. The other grid points have a strict gap from $C_*$ by uniqueness and the tails. The same holds for all other levels at $u_*$. Compactness therefore confines the upper event for small $\epsilon$ to this chart in $(u,v)$ and makes every other phase unrestricted there.

In local coordinates $q=\rho/2,x$ the law element becomes
$$
 \frac{du\,dv}{u\ln b}
 =\frac{2\,dq\,dx}{x I(2q)\ln b}.
$$
Indeed $du/dq=2b^{i_*}\ln\rho$ and $\partial_v x=x\ln\rho$. For both ratios the chart contains a full neighborhood of $(q_*,x_*)$. Consequently for small $\epsilon$ the probability is the integral of this density over the same set $\{G\ge C_*-\epsilon\}$ in both cases. This proves the exact ratio.

For the leading coefficient put $z=(q-q_*,x-x_*)$. Locally $G$ agrees with the analytic sixth price of *Maximizer*. Taylor's integral formula yields
$$
 C_*-G=\tfrac12 z^\top Q(z)z,\qquad
 Q(z)=-2\int_0^1(1-s)\nabla^2 G((q_*,x_*)+sz)\,ds .
$$
Here $Q(0)=Q$, and $Q(z)$ stays positive definite. The change $w=Q(z)^{1/2}z$ using the positive square root is smooth and locally invertible with Jacobian determinant $\sqrt{\det Q}$ at zero. One can equivalently use the upper triangular Cholesky factor with positive diagonal in place of the square root. The new region is a disk of area $2\pi\epsilon$. The transformed density at its center is $2/(x_*I(\rho_*)\ln b\sqrt{\det Q})$. Its linear Taylor term integrates to zero by symmetry and the quadratic remainder contributes $O(\epsilon^2)$. This proves (5). $\square$

# Reproducible enclosures

With Python 3.10 or newer and assertions enabled run in the directory containing the preceding checkers.

    python3 verify_distribution.py | diff - distribution-checks.txt

The following intervals are strict.

| $b$ | Lower bound on $c_b$ | Upper bound on $c_b$ | Lower bound on $d_b$ | Upper bound on $d_b$ |
|---:|---:|---:|---:|---:|
| 2 | 16,060,732,499 | 16,060,732,503 | 3659.205072509 | 3659.205072510 |
| 4 | 5,575,412,509 | 5,575,412,511 | 1829.602536254 | 1829.602536255 |

The checker verifies (1) and the rate comparisons using the directed bounds of *Large Pool* and the alternating series for $I$ from *Endpoints*. It uses the scale and root enclosures of *Minima*, with the same phase derivatives and moving grid derivative of $h$ as there. For (5) it evaluates the sixth-price Hessian over the certified optimizer box in *Maximizer*. Logarithms and $\pi$ use the bounds in *Switches*. For a positive interval $[l/B,h/B]$ with $B=2^{240}$ the square root is enclosed between $\lfloor\sqrt{lB}\rfloor/B$ and $(1+\lfloor\sqrt{hB}\rfloor)/B$. The numerical bounds for the constants do not quantify the remainder at a fixed $\epsilon$.

# Interpretation and scope

The distribution in (2) describes variation of the optimized critical gap with the logarithmically sampled outer scale. It is independent of the representative $\lambda_0$ of the mean progression and of $w_0$ after normalization. It is a limit of block distributions, not a claim that a single fixed scale supplies independent phases. The tails (3) and (5) are taken after this weak limit. No rate of convergence in $N$, interchange with shrinking endpoint intervals, or simultaneous growth of $\beta$ with the field degree is asserted. On adjustable towers, *Large Pool* gives convergence to $C_*$ for the normalized worst gap, so the corresponding block law degenerates to a point mass.

At each fixed multiplier the underlying prescribed settings have $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and target mask parameter $d=0$, where $a_{\rm in}$ denotes the input mask parameter. The *Critical* statement for each profile is in mean absolute error under independent sampling of accepted spaces. Every sibling extends the previous space, contains the common seed, preserves the prescribed unrestricted solution orbit and may be the next parent. There are at least $2^{n^2/4-O(n^{1.96})}$ accepted choices. A fraction tending to one of ordered tuples have distinct members and vanishing scaled profile error. This inner sampling conclusion concerns typical tuples. It gives no distribution for arbitrary exceptional pools.

The degree dichotomy of *Conditioned* holds in each sibling for arbitrary offsets and nonzero coefficients $b_*,c$. Intersect the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/c^2)$. An empty intersection yields the unit by degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are precisely the pullbacks of affine forms vanishing on the compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ in every binary basis and monomial order. Sampling uses zero offsets and the fixed curve. This draft and its mathematical dependencies await independent review.
