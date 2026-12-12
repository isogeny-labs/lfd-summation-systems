# The discrete means prevent convergence

Use the original field recursion of *Masks*. Fix trace class $\tau\in\{0,1\}$ and finite offset $w_0$. By *Attainable*, (1), the allowable limiting Poisson means form
$$
 \{0\}\cup\{\lambda_0 b^n:n\in\mathbb Z\},\qquad
 b=2^{1+\tau},
$$
where $\lambda_0$ is any positive member of the progression. The letter $b$ here denotes the progression ratio. Every real phase is allowed. Write $A=\sqrt2\varphi(w_0)$, $p=1-\Phi(w_0)$, $T=\beta A/p=e^t$. Let
$$
 F_b(t)=\beta M_\tau/p
$$
for the worst limiting scaled gap at this multiplier, with the critical limit taken first.

**Proposition.** The cluster set as $t\to\infty$ is a closed interval with upper endpoint $C_*$ from *Maximizer* and strictly smaller lower endpoint.

**Proof.** By *Large Pool* the quantity is the supremum of $T(U(s)-P_T(s))$ over the indicated means and unrestricted breakpoints $s=s_m$. The function is continuous in $t$. Indeed for fixed mean and budget the change of the pooled value is at most the sum of absolute changes in the caps, by clipping an optimal allocation. The caps $\pi_i(1-\exp(-e^ts/2^i))$ have derivatives bounded by $\pi_i/e$ in absolute value. Since the unscaled gap is in $[0,1]$, multiplication by $e^t$ preserves a common Lipschitz bound on compact intervals, which passes to the supremum. Also $0\le F_b\le1/e$ by the retained allocation bound in *Attainable*. The intersection of the closures of the continuous images of successive half-lines is therefore a compact interval.

Let $(q_*,x_*)$ be the unique maximizer of $G$ and put $\rho_*=2q_*>1$. Take $\lambda=\lambda_0 b^N$ with $N\to\infty$, $m$ nearest to $\rho_*\lambda$ and $T=x_*2^m/s_m$. Then $q=m/(2\lambda)\to q_*$ and $Ts_m/2^m=x_*$. The budget fraction $2^m\pi_m/s_m$ tends to $1-q_*$ by *Large Pool*. Since $\pi_m\to0$, $T\to\infty$. The moving cutoff result gives a scaled gap tending to $C_*$. The adjustable upper bound proves equality of the upper endpoints.

Conversely, suppose $F_b(t)\to C_*$ on a sequence tending to infinity. Choose maximizing breakpoints there. The escape analysis of *Large Pool* and uniqueness from *Maximizer* force $\lambda\to\infty$, $m/\lambda\to\rho_*$ and $Ts_m/2^m\to x_*$. Indeed every subsequence admits a further one with those limits. From $2^m\pi_m/s_m\to1-q_*$ and Stirling's formula,
$$
 t/\lambda\to I(\rho_*),\qquad I(\rho)=1-\rho+\rho\ln\rho .
$$
Choose instead $t=\lambda_0 b^N u$ for fixed $1<u<b$ with $u\notin I(\rho_*)b^{\mathbb Z}$. For every admissible positive mean, $t/\lambda$ lies in $u b^{\mathbb Z}$, which has no positive accumulation point and excludes $I(\rho_*)>0$. No subsequence on this scale can attain $C_*$. This proves strict separation. $\square$

# Formula for the lower endpoint

Write $\pi_m=\Pr(\operatorname{Pois}(\lambda)=m)$ and $s_m=\sum_{j=0}^m2^j\pi_j$. At a finite breakpoint let $x=e^t s_m/2^m$. Recall the limit from *Large Pool*. If $\lambda\to\infty$, $m/\lambda\to\rho\in[0,2)$ and $x$ has a finite positive limit, the normalized loss tends to $G(\rho/2,\lim x)$. For $0<q<1$ the function $G(q,x)$ is
$$
 \begin{aligned}
 w_j&=(1-q)q^j,\qquad F(v)=v e^{-v},\\
 D&=\sum_{j\ge0}w_j e^{-x2^j},\qquad
 C_l=(1-q)q^{-l}(1-e^{-x2^{-l}}),\\
 G(q,x)&=\sum_{j\ge0}w_j F(x2^j)
 -x\max\left\{\sum_{l\ge1}2^{-l}z_l:
      0\le z_l\le C_l,\ \sum_{l\ge1}z_l\le D\right\}.
 \end{aligned}
$$
The second allocation fills in increasing order of $l$. Put $G(0,x)=F(x)/2$ and $G(1,x)=0$. The escape cases in *Large Pool* give zero for bounded means, infinite cutoffs, limiting ratios at least two, or $x$ tending to zero or infinity with limiting ratio below two.

Set
$$
 C_{\rm mid}=\max_{x>0}G(1/2,x),\qquad
 H(\rho,v)=\max_{l\in\mathbb Z}G\left(\rho/2,\exp((v-l)\ln\rho)\right),\qquad
 h(\rho)=\min_{v\in\mathbb R/\mathbb Z}H(\rho,v)
$$
for $0<\rho<2$, $\rho\ne1$. For $1\le u\le b$ consider both roots when present in
$$
 \mathcal P_b(u)=\{(i,\rho):i\in\mathbb Z,\ 0<\rho<2,\ I(\rho)=ub^{-i}\}.
$$
There is at most one root on each side of one for each $i$.

**Theorem.** The full cluster set of $F_b$ is $[L_b,C_*]$, where
$$
 \begin{aligned}
 E_b(u)&=\max\left(C_{\rm mid},\sup_{(i,\rho)\in\mathcal P_b(u)} h(\rho)\right),\\
 L_b&=\min_{1\le u\le b}E_b(u).
 \end{aligned} \tag{1}
$$
In particular the lower endpoint does not depend on the choice of scale $\lambda_0$. The minimum over phases in (1) is taken separately for each root. The proof below establishes simultaneous approximation of finitely many prescribed phases.

## Continuity at the boundary

The function $G$ is continuous on $[0,1]\times(0,\infty)$ and tends to zero uniformly at both ends in $x$ by *Large Pool*, Sections 2–3. In particular for $x\le2^{-15}$ or $x\ge4$ we have $G<0.2$. For use at the boundary,
$$
 C_{\rm mid}\ge G(1/2,1/3)>0.2146>1/(2e).
 \tag{2}
$$
The checker evaluates a rational lower bound. In the price bound of *Maximizer*, (2), use group four, keep terms zero through four of the nonnegative initial sum, and replace each exponential $e^{-v}$ by $\sum_{j=0}^{23}(-v)^j/j!$. All its coefficients as a function of the individual exponentials are positive, so Taylor's theorem gives the asserted direction.

The phase maximum $H$ is continuous on each open root range and the phase circle, since the tails in $l$ vanish locally uniformly. As $\rho\to1$, every phase grid in $\ln x$ approaches any fixed maximizing $\ln x$ of the central function within $|\ln\rho|/2$. Continuity and uniform decay give $H\to C_{\rm mid}$ uniformly in $v$. As $\rho\to0$ the supremum over phases is bounded in the limit by $\max_x G(0,x)=1/(2e)$, and as $\rho\to2$ it tends to zero. Thus clipping each contribution from below at $C_{\rm mid}$ makes it continuous even at the appearance or disappearance of a root, with the same baseline for an absent root. Furthermore the roots with $i\to+\infty$ tend to one uniformly in $u$, and no $i\le0$ contributes an interior root. It follows that $E_b$ is continuous by uniform finite approximation. Its endpoint values agree by shifting the indices.

## A central cutoff available for every multiplier

For any fixed $x_0>0$ and every large $t$, choose an admissible mean in $[t^3,bt^3]$. For $m$ from $\lfloor\lambda\rfloor$ through $\lceil\lambda+2\sqrt{\lambda t}\rceil$ we have $m/\lambda\to1$ uniformly. At the first index $\ln(e^t\pi_m)=t-O(\ln t)$ by Stirling. At the last it equals $-t+O(\ln t)$ since
$$
 \lambda I(m/\lambda)=2t+O(1)
$$
by Taylor expansion at one. The successive changes in $\ln\pi_m$ are $\ln(\lambda/(m+1))=o(1)$ uniformly. Consequently one can choose an integer $m$ with $e^t\pi_m\to x_0/2$. By *Large Pool* the fraction $2^m\pi_m/s_m$ tends to $1/2$, so $x\to x_0$. This proves $\liminf F_b(t)\ge C_{\rm mid}$. Conversely no cutoff sequence with limiting ratio one can beat the central maximum in the limit.

# The two discrete constraints

Put $\Lambda_N=\lambda_0 b^N$, $t=\Lambda_N u$, $1\le u\le b$. For an interior root at index $i$ the corresponding mean is $\lambda=\Lambda_N b^i$. Along a continuous root branch $\rho=\rho(u)$ define
$$
 P_{N,i,\rho}(u)=\lambda\rho+
 \frac{-\tfrac12\ln(2\pi\lambda\rho)-\ln(1-\rho/2)}{\ln\rho}.
 \tag{3}
$$
The phase is the residue of this real number modulo one. In particular a multiplicative change in mean by $b$ is distinct from changing the cutoff by one.

## The integer grid near a root

Work with a fixed root branch on a compact subinterval of its domain, with $\rho$ away from $0,1,2$. For $m=\lambda\rho+O(\ln\lambda)$,
$$
 \ln x=(P_{N,i,\rho}(u)-m)\ln\rho+o(1). \tag{4}
$$
Indeed $x=e^t\pi_m/(2^m\pi_m/s_m)$ and the denominator is $1-\rho/2+o(1)$ by the geometric budget ratios. Stirling gives
$$
 \ln(e^t\pi_m)=t-\lambda I(m/\lambda)-\tfrac12\ln(2\pi m)+o(1).
$$
Use $t=\lambda I(\rho)$ and $I'(\rho)=\ln\rho$. The Taylor remainder is $O((\ln\lambda)^2/\lambda)$ and all estimates are uniform by compactness. Conversely if $m/\lambda-\rho\to0$ and $\ln x$ stays bounded, these estimates before Taylor expansion imply $|m-\lambda\rho|=O(\ln\lambda)$ by the mean value theorem. Then (4) forces $m-P_{N,i,\rho}=O(1)$.

Take any sequence $u_N\to u_0$ and a root interior at $u_0$. Along a subsequence where (3) converges modulo one to $v$, choose integers $n_N$ so that $P_{N,i,\rho}(u_N)-n_N\to v$ for a real lift of $v$. The cutoffs $n_N+l$ for fixed integers $l$ realize precisely the grid in $H(\rho(u_0),v)$ by (4). Conversely every converging finite positive $x$ at this limiting ratio arises on the grid after extraction, since the integer offset stays bounded. In particular the contribution is always at least $h(\rho(u_0))$ in the limit of the best cutoff at that mean. Both branches at a given mean must be considered.

## Exhaustion of competing limits

Along a sequence with $u_N\to u_0$ extract further so that all phases for roots interior at $u_0$ converge modulo one, by a countable diagonal argument. The preceding paragraphs imply
$$
 F_b(\Lambda_N u_N)\longrightarrow
 \max\left(C_{\rm mid},
 \sup_{(i,\rho)\in\mathcal P_b(u_0)}H(\rho,v_{i,\rho})\right).
 \tag{5}
$$
For the upper bound choose maximizing cutoffs on a subsequence approaching the upper limit. The escape cases, (2) and the central construction allow us to assume $\lambda\to\infty$, $m/\lambda\to\rho\in(0,2)$ and $x$ tending to a finite positive limit. In particular ratio zero gives at most $1/(2e)$ even if $m$ stays bounded. Ratio one gives at most $C_{\rm mid}$. Otherwise Stirling forces $t/\lambda\to I(\rho)>0$. The integer difference between the mean exponent and $N$ must therefore be eventually constant, since $u_N b^{-i}\to I(\rho)$ and $u_0>0$. This leaves exactly (4) at an interior root. The lower bound follows by testing each fixed root and the central construction. The same arguments apply to subsequences of $N$. This proves (5) and the lower bound $L_b$ in (1).

# Simultaneous phase choices

It would not be enough to choose a different sequence of multipliers for each root. We prove that for any finite list of distinct branches present on an interval, the phase vector from (3) becomes uniformly distributed on its torus when $u$ is uniform on a closed subinterval of positive length in the common interior.

## Independence of the phase derivatives

Write $\rho_-(y)\in(0,1)$ and $\rho_+(y)>1$ for the inverse branches of $I$. For this argument continue the positive branch past two, on the entire interval $y>0$. The functions
$$
 \frac{1}{\ln \rho_\pm(ub^{-i})}
 \tag{6}
$$
in any finite list of distinct branch and index pairs are linearly independent over $\mathbb R$ as functions on a common open interval.

To prove this, continue a putative identity by real analyticity. If it contains negative branches, take the smallest $b^i$ among them. At $u\uparrow b^i$ the corresponding $\rho_-$ tends to zero and the derivative of (6) is
$$
 -\frac{b^{-i}}{\rho_-(\ln\rho_-)^3}.
$$
It is unbounded in magnitude, whereas all other terms extend analytically across this point. Hence its coefficient is zero. Remove the negative branches in this manner.

For the positive branches let $f(z)=1/\ln\rho_+(z^2)$ for $z>0$. Near zero this has a convergent Laurent expansion with a simple pole. Indeed $I(1+w)=w^2(1/2+O(w))$ with analytic second factor, so the map $w\mapsto\sqrt{I(1+w)}$ for positive $w$ has an analytic extension with nonzero derivative at zero. The series of $f$ has arbitrarily large nonzero indices. Otherwise a finite Laurent polynomial with just a possible simple pole would agree with $f$ on the positive axis. Since $f(z)\to0$ at infinity this would force $f(z)$ to be a constant multiple of $1/z$, which is impossible since $\rho_+(z^2)\le z^2$ for large $z$ and $zf(z)\to\infty$.

A relation among the positive branches would give $\sum_i c_i f(b^{-i/2}z)=0$. For every nonzero Laurent coefficient at exponent $n$ we then have $\sum_i c_i b^{-in/2}=0$. Divide by the largest base to the power $n$ and send $n\to\infty$ along those exponents. Its coefficient vanishes. Repeating proves the independence.

## Equidistribution on fixed intervals

On such a closed subinterval each leading term $\Lambda_N b^i\rho(ub^{-i})$ in (3) has derivative $\Lambda_N/\ln\rho$. The correction in (3) is $O(\ln\Lambda_N)$ through two derivatives. Take any nonzero integer combination of the phases. Its derivative divided by $\Lambda_N$ converges with one derivative to the corresponding combination in (6), an analytic function not identically zero. Remove arbitrarily short neighborhoods of its finitely many zeros on the subinterval. On the remaining finitely many intervals the phase derivative has magnitude at least $c\Lambda_N$ for some $c>0$ and the second derivative is $O(\Lambda_N)$. Integration by parts bounds the integral of the exponential with frequency $2\pi$ of this combined phase by $O(1/\Lambda_N)$ there. Let the removed length tend to zero. Thus every nonconstant Fourier coefficient of the phase distribution tends to zero. Approximation by trigonometric polynomials proves the asserted uniform distribution on the finite torus.

Fix any $u_0\in[1,b]$. For each interior root there choose a phase attaining the minimum defining $h$. Enumerate the roots. For the first $k$ choose a closed interval of positive length in $(1,b)$ within $1/k$ of $u_0$ on which all $k$ branches remain interior. Equidistribution on this fixed interval supplies an arbitrarily large $N$ and one $u$ where the first $k$ phases are all within $1/k$ of their targets modulo one. Take $N$ strictly increasing. Every prescribed phase then converges along this sequence, even if derivatives at $u_0$ itself have rational relations. Equation (5) gives $E_b(u_0)$ as an actual limit. Applying this at a minimizer completes the proof of (1). $\square$

# Finite approximation

The following bounds give a truncation of (1) to arbitrary precision. They also give explicit common bounds
$$
 0.2146<L_b\le0.2175<C_* . \tag{7}
$$

* For $q\in[0.4,0.6]$, $0<x\le4$, $G(q,x)$ is Lipschitz in $q$ with constant 250. In fact the sum of the absolute derivatives of $(1-q)q^j$ is at most $2/(1-q)\le5$. The initial value sum therefore has Lipschitz constant at most five and the missing budget $D$ at most five. Changing that budget changes the replacement value by at most half the change. For changes in capacities, clipping an optimizer costs at most $\sum_l2^{-l}|\Delta C_l|$. We have
$$
 \sum_{l\ge1}2^{-l}|\partial_q C_l|
 \le x\sum_{l\ge1}(1+2.5l)(1/1.6)^l <13x .
$$
Including the factor $x$ in front of the replacement value gives the stated bound.
* Since $I''(\rho)=1/\rho\ge1/2$ on $(0,2)$, $|\rho/2-1/2|\le\sqrt{I(\rho)}$. Thus for $i>n$ all root values are at most $C_{\rm mid}+250 b^{-n/2}$ once $b^{-n/2}\le0.1$. Dropping those levels changes the minimum by at most this additive error $250 b^{-n/2}$.
* For retained levels $1\le i\le n$, only $2^{-15}\le x\le4$ can beat the baseline. On a root branch put $z=\ln\rho$. Since $I(e^z)=\int_0^z v e^v\,dv\le z^2$ for $z\le\ln2$, one has $|\ln\rho|\ge b^{-n/2}$. Hence it suffices to take $|l|\le 1+15(\ln 2)b^{n/2}$ with $0\le v\le1$. The tail estimates of *Large Pool*, Section 3, apply to each evaluation of $G$. Specifically at $x\in[2^{-15},4]$, dropping initial terms $j\ge N$ with $N\ge15$ costs at most $F(2^{N-15})+2e^{-2^{N-15}}$ in the value including the effect on budget. Dropping replacement groups $l>J$ costs at most $4\cdot2^{-J-1}$.
* One may clip all values below $0.2$ up to $0.2$ before taking the maxima with the central baseline. The clipped grid contributions extend continuously by $0.2$ at the two outer $x$ cutoffs, at disappearing roots, and outside these ranges. At $\rho\to0$ use $\max_x G(0,x)=1/(2e)<0.2$ and uniform decay. Thus after truncation the continuous extrema on compact intervals can be approximated by refining finite meshes. The central baseline is itself a maximum on $[2^{-15},4]$. Uniform errors are preserved by minima and maxima.

For the upper bound in (7), take $u$ equal to $I(\rho_*)\sqrt b$ times an integer power of $b$ placing it in $[1,b]$. If $G(q,x)>0.2175$, the certificate and inequality (4) of *Maximizer* force
$$
 |q-q_*|\le\sqrt{2(C_*-0.2175)}<0.004.
$$
In particular $q\in(0.561,0.570)$ and the central value cannot exceed $0.2175$. For $v>0$, $v^2/2-v^3/6\le I(1+v)\le v^2/2$ by integration of the bounds for $\ln(1+v)$. Using $0.122<2q-1<0.140$ and $0.130<\rho_*-1<0.131$ gives
$$
 1/\sqrt2 < I(2q)/I(\rho_*) < \sqrt2 .
$$
But the root ratios at the chosen $u$ are powers of $b$ with half-integer exponent. None lies in this open interval for either $b$. This proves (7) by (1) and (2).

There is also an ordering $L_4\le L_2$. Choose a minimizing $u\in[1,2]$ for ratio two. At that same $u$ the ratio-four roots form a subset of the ratio-two roots, since their indices correspond to the even indices in the latter problem. Taking the minimum for ratio four gives the inequality. The proof does not decide strictness.

# Scope and reproducible checks

The statement takes the critical limit at each fixed real $T$ before sending $T$ to infinity. It gives no uniform approximation when the multiplier grows with the field degree. On adjustable towers *Large Pool* gives the single limit $C_*$. The nontrivial interval here concerns the original recursion and optimization over permissible settings at each multiplier.

For either fixed trace class, *Attainable* supplies the prescribed settings with $k\sim n/a$, $a\to\infty$, $a\le\lfloor n^{0.03}\rfloor$ and target mask parameter $d=0$. By *Critical*, the scaled distance gap for typical independent selected tuples converges in mean absolute error to the profile at fixed parameters. The common seed gives at least $2^{n^2/4-O(n^{1.96})}$ accepted choices, with a fraction tending to one of ordered tuples having distinct members and vanishing scaled error. Each sibling extends the previous member, preserves the prescribed unrestricted solution orbit and may serve as the next parent. The argument does not apply to arbitrary exceptional tuples.

The degree dichotomy of *Conditioned* holds in each sibling for arbitrary offsets and nonzero coefficients $b_*,c$. Intersect the allowed label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/c^2)$. An empty intersection yields the unit through degree $2(a+1)+1$. Otherwise the affine consequences through the earlier cap are exactly the pullbacks of affine forms vanishing on the compatible labels, and the iterative Boolean degree for a reduced basis is $\Omega((n/\log n)^{1/3})$ in every binary basis and monomial order. Sampling uses zero offsets and the fixed curve.

Run with Python 3.10 or newer and assertions enabled.

    python3 verify_recursion.py | diff - recursion-checks.txt

* Exact rational comparisons verify the price bound in (2), the numerical inequalities in (7) using the preceding optimizer enclosure, and the Lipschitz constant used for truncation.
* At each of two illustrative scales the checker compares (4) with a Stirling evaluation through $1/(12m)$ and a sum of 251 backward weights. Each scale uses 72 comparisons covering both ratios, both inverse branches and three offsets from the integer part of (3). The chosen scales illustrate the formulas without imposing the actual field progression.
* A coarse exploration takes 17 slow scales per ratio, 64 phases per grid and both roots for $0.0005<ub^{-i}<0.05$. The local sums use 13 initial weights and up to 24 replacement groups. This last comparison samples a restricted range of levels and grid points. Its output does not certify either endpoint or their strict ordering.

The endpoint formula relies on the preceding manuscripts. Independent mathematical review is pending.
