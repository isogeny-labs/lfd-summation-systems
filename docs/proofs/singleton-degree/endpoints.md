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

# Separate certificates for the two trace classes

**Theorem.** In the original *Masks* recursion, the lower endpoints of the two cluster intervals in *Recursion* satisfy
$$
 \boxed{0.21688<L_4<0.21692<0.21713<L_2<0.21717.} \tag{1}
$$
In particular $0.00021<L_2-L_4<0.00029$. Recall that the ratio is $b=2^{1+\tau}$ in trace class $\tau$. The upper endpoint $C_*$ is common to the two classes.

## Price bounds including ties

For $q=\rho/2$, let $w_i=(1-q)q^i$ for $i\ge0$ and use
$$
 \begin{aligned}
 L&=\sum_{i\ge0}w_i x2^i e^{-x2^i},&
 D&=\sum_{i\ge0}w_i e^{-x2^i},\\
 C_l&=(1-q)q^{-l}(1-e^{-x2^{-l}}),&
 R(D,C)&=\max\left\{\sum_{l\ge1}2^{-l}z_l:
       0\le z_l\le C_l,\ \sum_l z_l\le D\right\}.
 \end{aligned}
$$
Thus $G=L-xR(D,C)$. For any positive integer $k$ the price bound is
$$
 \begin{aligned}
 F_k(q,x)&=L-x\left(2^{-k}D+\sum_{1\le l<k}(2^{-l}-2^{-k})C_l\right)\\
 &=(1-q)\sum_{i\ge1-k} q^i x(2^i-2^{-k})
                 (e^{-x2^i}-\mathbf1_{i<0})\ \le G(q,x).
 \end{aligned} \tag{2}
$$
Indeed every replacement unit can be priced at $2^{-k}$ with the excess for each more valuable group bounded by its capacity times its excess price. The inequality requires no information about the last group used. It holds when the budget ends in a partial group, at exact equality and when the budget is slack. This permits using different prices on neighboring boxes without checking the exact transition locations.

## Uniform lower bounds

For each $k=4,\ldots,9$ the two pure second derivatives of $F_k$ are strictly negative on
$$
 \mathcal B=[0.540,0.582]\times[0.260,0.380].
$$
This certificate uses four closed subrectangles, split at $q=0.561$ and $x=0.320$. We detail the arithmetic below. Thus on every closed rectangle contained in $\mathcal B$, $F_k$ is bounded below by the least of its four corner values. Apply concavity first in $q$, then in $x$ to the two endpoint functions. Joint concavity is unnecessary.

Use $a_0=0.30$ in Section 1. For each row of the lemma cover the rectangle $[r,s]\times[a_0,a_0s]$ in $(\rho,y)$. For a subrectangle $[r',s']\times[a,d]$ test the three possible ranges of $x$ given by
$$
 [a,d],\qquad [a/s',d/r'],\qquad [ar',ds'].
$$
They correspond respectively to $y$, $y/\rho$ and $y\rho$. For each range use $q\in[r'/2,s'/2]$. Skip rectangles outside the domain of the concavity test. Accept the subrectangle if for **one common range and price** the four corner lower bounds exceed the required threshold in (1). Otherwise bisect both coordinates and check all four children. For $b=2,4$ the entire covers take 41 and 53 boxes, respectively, including parents, with maximum depth six in each. Finiteness makes the strict margins uniform. Every slow scale and every phase at the root supplied by the lemma are covered. This proves both lower bounds.

### Arithmetic for the lower certificate

The checker imports the interval operations of *Maximizer*, with integer endpoints in units of $2^{-240}$ and outward rounding. For $t=2^i$ the $x$ factor in a term of (2) is $x(t-2^{-k})(e^{-xt}-\mathbf1_{i<0})$. Its second derivative is $(t-2^{-k})t e^{-xt}(xt-2)$. Differentiate $(1-q)q^i$ twice for the other pure derivative. The exponential ladder starts from $z=x2^{-120}$ and $1-z\le e^{-z}\le1-z+z^2$. Repeated squaring gives all exponents from index $-8$ through nine.

The larger domain here needs a new tail check. At $i\ge10$, each term or derivative through order two is bounded in absolute value on $\mathcal B$ by
$$
 4(i+1)^2\,2^{3i}\,2^{-0.26\cdot2^i}.
$$
Indeed the first two derivatives of $(1-q)q^i$ are bounded by $(i+1)^2$ there, and the exponential derivatives add at most the displayed powers of two. The majorant starts below $2^{-225}$ and decreases by a factor exceeding two. Hence the imported additive interval $[-10^{-45},10^{-45}]$ still covers the tail.

## A global upper bound outside the relevant roots

We first exclude the whole range outside $1.05<\rho<1.22$. By the tail estimates of *Large Pool*, Section 3, $G<0.2$ for $x\le 2^{-15}$ or $x\ge4$. On the remaining domain the certificate proves
$$
 G(q,x)<0.21688\qquad
 \text{if }q\in[0,1]\setminus(0.525,0.610).
 \tag{3}
$$
This handles all roots below one, the baseline $q=1/2$, and both edges, extending $G$ by continuity at zero and one.

For clarity, on $[a,b']\times[c,d]$ in $(q,x)$ the directed upper bound of *Large Pool* uses
$$
 \begin{aligned}
 L^+ &=2^{-58}+\sum_{i:\ c2^i<64}
             (1-a)(b')^i d2^i e^{-c2^i},\\
 D^- &=\sum_{i:\ c2^i<64}(1-b')a^i e^{-d2^i},\\
 C_l^- &=(1-b')(b')^{-l}(1-e^{-c2^{-l}}),\qquad 1\le l\le12.
 \end{aligned}
$$
All boxes have $b'>0$. The omitted loss tail is bounded by $64e^{-64}<2^{-58}$ since the weights sum to one. The remaining capacities are set to zero. Greedy filling with the lower capacities and lower budget gives a feasible replacement allocation, so $L^+-cR(D^-,C^-)$ is an upper bound even if the truncated list cannot absorb the budget. The bound extends to the closed edges. The checker uses integer units $2^{-96}$ with upward rounding for the loss and downward rounding for the replacement. Start with 17 dyadic strips in $x$ over $0\le q\le1$. Stop at a rectangle lying strictly inside the excluded middle strip in $q$ or with certified upper bound below $0.21688$. Otherwise bisect both intervals. The completed cover tests 21,725 boxes including parents.

## Six grids suffice for the upper bounds

Use $u=1.228$ for $b=2$ and $u=3.221$ for $b=4$. For each root in the middle strip we give a rational number $r_i$ with $r_i<\rho<r_i+10^{-9}$ and a rational anchor $y_i$ specifying the grid $y_i\rho^{\mathbb Z}$. Each anchor corresponds to an admissible phase $\ln y_i/\ln\rho$ modulo one.

| Ratio | Index $i$ | $r_i$ | $y_i$ | Points tested |
|---:|---:|---:|---:|---:|
| 2 | 6 | 1.202191903 | 0.33265 | 64 |
| 2 | 7 | 1.141681253 | 0.329768 | 89 |
| 2 | 8 | 1.099533926 | 0.329572 | 124 |
| 2 | 9 | 1.070054423 | 0.30522 | 175 |
| 4 | 4 | 1.162772634 | 0.330712 | 78 |
| 4 | 5 | 1.080357637 | 0.303977 | 153 |

The alternating bounds from Section 1 verify $I(r_i)<ub^{-i}<I(r_i+10^{-9})$. For the preceding index before each list the rate is above $I(1.22)$, and for the following index it is below $I(1.05)$. Monotonicity on $(1,2)$ and (3) thus exhaust even the infinitely many levels approaching the central root.

For each row enclose $q$ in half the given root interval. Starting at the anchor, multiply successive intervals by the root interval in one direction and divide in the other, rounding outwards in units of $2^{-96}$. Apply the upper bound used in (3) to each product rectangle intersected with $2^{-15}\le x\le4$. Stop each direction once the entire next interval lies outside that range. Since the actual root exceeds one, all later points in that direction are then covered by the tails. Each test gives a strict bound below the respective upper endpoint in (1).

The formula of *Recursion* allows the minimizing phases of these roots to be considered separately. In particular the six grids need not be realized exactly by a single finite multiplier. Simultaneous phase approximation in that paper is what transfers the bounds to the limiting endpoint. The strict margins over the finite lists, together with (3) and the tails, give the strict upper bounds. This completes the proof of (1). $\square$

# Scope and reproducibility

For fixed finite $w_0$ put $A=\sqrt2\varphi(w_0)$ and $p=1-\Phi(w_0)$. At each fixed pool multiplier $\beta$ first take the critical limit with pool size divided by $\sqrt k$ tending to $\beta$. Then let $\ln(\beta A/p)$ tend to infinity. The cluster interval of the normalized worst gap $\beta M_\tau/p$ on the original recursion is $[L_b,C_*]$. The different lower endpoints refer to this iterated limit. No estimate for simultaneous growth is implied. On adjustable towers both trace classes have the same limiting constant $C_*$ by *Large Pool*.

The underlying prescribed settings have $k\sim n/a$, $a\to\infty$, $a\le\lfloor n^{0.03}\rfloor$ and target label parameter $d=0$. By *Critical* the scaled gap of a typical independent selected tuple approaches the corresponding profile in mean absolute error. Every sibling contains the common seed, extends the preceding space and preserves the prescribed unrestricted solution orbit. There are at least $2^{n^2/4-O(n^{1.96})}$ accepted choices. A fraction tending to one of the ordered tuples have distinct members and vanishing scaled profile error. Each member may serve as next parent. This gives no assertion about arbitrary exceptional tuples.

Every sibling retains the degree dichotomy of *Conditioned*. For arbitrary offsets and nonzero coefficients $b_*,c$, intersect the allowed label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/c^2)$. An empty intersection gives the unit by degree $2(a+1)+1$. Otherwise the affine consequences through the earlier cap are exactly the pullbacks of affine forms vanishing on the compatible labels. The iterative Boolean degree for a reduced basis is then $\Omega((n/\log n)^{1/3})$ in every binary basis and monomial order. Sampling uses zero offsets and the fixed curve.

Run with Python 3.10 or newer and assertions enabled in the directory containing the checkers of *Large Pool* and *Maximizer*.

    python3 verify_endpoints.py | diff - endpoints-checks.txt

The proof checks use exact fractions or directed integer arithmetic throughout. The selected slow scales and phases are witnesses for strict bounds. We do not establish that they minimize the endpoint formula. This draft and its mathematical dependencies await independent review.
