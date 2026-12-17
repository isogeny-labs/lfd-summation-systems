# Quantitative outer-scale convergence

Use $F_b$ and $P$ of *Distribution*, $\Lambda=\lambda_0 b^N$, $U$ with density $1/(u\ln b)$ on $[1,b]$, and uniform independent phases $V_i$ independent of $U$. Put $Y_b=P(U,V)$. The discrepancy in question is
$$
 \Delta_b(\Lambda)=\sup_{J,z}
 \left|\Pr(U\in J,F_b(\Lambda U)\le z)-\Pr(U\in J,Y_b\le z)\right|,
$$
where $J$ ranges over intervals in $[1,b]$. These are joint probabilities, without division by $\Pr(U\in J)$.

**Theorem.** For both $b=2,4$, as $N$ tends to infinity with $\lambda_0>0$ fixed,
$$
 \Delta_b(\Lambda)=\Theta(\Lambda^{-1/2}).
$$
For the lower bound it suffices to use one fixed interior threshold per law and scale intervals of length $O(\Lambda^{-1/2})$. For the ordinary Kolmogorov distance we obtain the upper bound only. The lower bound is local in the scale variable and does not control cancellation over the entire block.

The phase model has a deterministic uniform error of order at most $(\ln\Lambda)^2/\Lambda$. The larger joint error comes from integrating over scale. We give the oscillatory estimate first, then control the finite Poisson cutoffs and prove upper and lower bounds for the probabilities.

## Uniform cancellation for two deterministic phases

Let $\rho_i$ solve $I(\rho_i)=ub^{-i}$ on $1.07\le\rho_i\le1.19$, for one or two distinct indices from *Distribution*. Write $\phi_i$ for the real lift in (3) of *Recursion*. On each common interval,
$$
 \phi_i=\Lambda h_i+O_{C^2}(\ln\Lambda),\qquad h_i=b^i\rho_i.
$$
This follows directly from the phase formula since all logarithmic denominators are bounded away from zero. Differentiating the rate relation gives
$$
 h_i'=\frac1{\ln\rho_i},\qquad
 \frac{h_i''}{h_i'}=-\frac{D(\ln\rho_i)}{u},\qquad
 D(s)=\frac{e^{-s}-1+s}{s^2}=\int_0^1(1-v)e^{-sv}\,dv .
$$
Thus $D$ is strictly decreasing. The matrix with rows $(h_i')_i$ and $(h_i'')_i$ is nonsingular for two indices, since their roots differ. Compactness over the finitely many closed intervals gives a uniform lower bound on its least singular value. With one index the first derivative alone suffices.

**Lemma.** There are constants $\eta,C>0$ such that for all sufficiently large $\Lambda$, on any subinterval $J$ of the common interval, let $\psi_i$ be twice continuously differentiable with $|\psi_i'|+|\psi_i''|\le\eta\Lambda$. For every nonzero integral frequency vector $m$ in these one or two coordinates,
$$
 \left|\int_J\exp\left(2\pi\mathrm i\sum_i m_i(\phi_i-\psi_i)\right)\frac{du}{u\ln b}\right|
 \le C(\Lambda\|m\|_\infty)^{-1/2}. \tag{1}
$$

**Proof.** Normalize the phase by $\Lambda\|m\|_\infty$. For its leading part one of the first two derivatives is bounded away from zero at each point, uniformly in the normalized frequency. By uniform continuity of the finitely many leading derivatives a fixed fine partition suffices for this choice to hold throughout each piece, with half the lower bound. Small enough $\eta$ and large enough $\Lambda$ preserve it. The normalized second derivative is uniformly bounded above in magnitude. On first derivative pieces integration by parts gives $O((\Lambda\|m\|_\infty)^{-1})$ without monotonicity. On second derivative pieces the second derivative test gives (1), also with the smooth weight by partial summation. Summing over the bounded number of pieces proves the lemma. $\square$

For two nonzero frequencies the associated interval Fourier coefficients supply the factors $1/|m_i|$. The bound in (1) is then absolutely summable, since the sum of $(|m_1m_2|)^{-1}$ on $\|m\|_\infty=k$ is $O(\log(2k)/k)$. Applications to moving intervals still require control of endpoint derivatives, the active levels and the terms with a zero frequency.

# Uniform Poisson approximation

Set $T=e^{\Lambda u}$ and let $Z_\Lambda(u)=P(u,\boldsymbol\phi(u))$, using the ten levels of *Distribution* and arbitrary phases at absent coordinates. The phases used on the strip are
$$
 \phi_i=\lambda\rho_i+
 \frac{-\tfrac12\ln(2\pi\lambda\rho_i)-\ln(1-\rho_i/2)}{\ln\rho_i},
 \qquad \lambda=\Lambda b^i .
$$
By the exterior bound in *Density* we may clip to $a=0.21688$ outside the strip $1.07<\rho_i<1.19$ without changing the maximum. We claim
$$
 \sup_{1\le u\le b}|F_b(\Lambda u)-Z_\Lambda(u)|
 =O((\ln\Lambda)^2/\Lambda). \tag{2}
$$

## Accuracy at a single cutoff

Let $m$ be a finite breakpoint for mean $\lambda$, $s_m=\sum_{j=0}^m 2^j\pi_j$ with $\pi_j$ the Poisson probabilities, $x=Ts_m/2^m$ and $q=m/(2\lambda)$. For $q$ on a compact subinterval of $(1/2,1)$ and $x$ on a compact subinterval of $(0,\infty)$, the scaled gap in (2) of *Large Pool* is
$$
 G(q,x)+O(1/m)
$$
uniformly. Here are details controlling the infinite lists. Before normalization the backward weights relative to the last group are
$$
 q^j\prod_{h=0}^{j-1}(1-h/m),\qquad 0\le j\le m .
$$
Their differences from $q^j$ are bounded by $q^j j(j-1)/(2m)$, also for $j>m$ with zero extension. Thus normalization changes the geometric approximation by $O(1/m)$ in absolute sum, and $2^m\pi_m/s_m=1-q+O(1/m)$. For the forward capacities the corresponding product multiplying $q^{-l}$ is $\prod_{h=1}^l(1+h/m)^{-1}$. Its loss from one is at most $l(l+1)/(2m)$. The extra factor $1-e^{-x2^{-l}}\le x2^{-l}$ makes the absolute errors summable with sum $O(1/m)$ since $2q$ stays above one by a fixed margin.

The initial loss and residual budget are bounded linear functionals of the backward weights at fixed $x$. Changing the residual budget and the capacity list by total absolute error $\epsilon$ changes the optimal replacement value by at most $\epsilon$, by clipping feasible allocations in both directions. This proves the claim including exact fills. The same summability, with an extra polynomial factor for derivatives, makes $G$ Lipschitz on these compact boxes, as in *Density*.

For a strip root $\rho=\rho_i(u)$ and $m=\lambda\rho+O(\ln\lambda)$, Stirling's formula with remainder now gives
$$
 \begin{aligned}
 \ln x
 &=\Lambda u-\lambda I(m/\lambda)-\tfrac12\ln(2\pi m)
       -\ln(1-q)+O(1/m)\\
 &=(\phi_i-m)\ln\rho+O((\ln\lambda)^2/\lambda).
 \end{aligned}
$$
The second line uses $I'(\rho)=\ln\rho$ and bounded second derivative. In particular for bounded $m-\phi_i$ the scaled gap differs from $G(\rho/2,\rho^{\phi_i-m})$ by $O((\ln\Lambda)^2/\Lambda)$.

## Passing to maxima

The deterministic phase maximum is at least $L_b>a$ for every $u$ by *Distribution*. Its realizing grid point has bounded integer offset from $\phi_i$ by the fixed strip and vertical range. Thus the preceding estimate gives the lower bound in (2), using admissibility of the mean $\Lambda b^i$ for the original recursion.

For the reverse inequality fix any threshold strictly between $a$ and $L_b$. Eventually it suffices to inspect breakpoints above this threshold. Uniformly for those breakpoints the mean is $\Lambda b^i$ with $1\le i\le10$, the root is present in the strip, $m/\lambda$ lies in a fixed compact subinterval of $(1,2)$, and $x$ stays in a fixed compact subinterval of $(0,\infty)$. To see this, any violating sequence has a subsequence with converging $u$, extended ratio and extended $x$ (or an infinite cutoff). The escape cases of *Large Pool* and *Recursion* exclude bounded means, infinite cutoffs, limiting ratios zero or at least two, and $x$ tending to zero or infinity. The remaining limiting value is $G$ and exceeds $a$, so *Density* places its arguments strictly inside the rectangle $[0.535,0.595]\times[0.278,0.345]$. Stirling then forces $\Lambda u/\lambda$ to converge to the positive rate at this ratio. The exponent $i$ stabilizes after extraction and the corresponding positive-side root is interior, as in *Recursion*. These conclusions contradict a violation, taking compact bounds slightly larger than the rectangle in the indicated variables.

The first line for $\ln x$ and the lower bound for $I'$ on the intervening compact strip now give $|m-\lambda\rho_i|=O(\ln\lambda)$ uniformly. The second line then gives bounded $m-\phi_i$. Each such breakpoint is bounded by the deterministic maximum plus the error in (2). Taking the supremum proves (2) without requiring a rate for the preliminary compactness exclusion.

# Uniform upper bound

## Two active levels suffice

Restrict first to $L_b\le z\le C_*$. By *Density*, a level can have any value above $z$ only for $1.07<\rho<1.19$. For ratio four the rate span here is less than $16$, allowing at most two consecutive levels. For ratio two a narrower interval suffices,
$$
 0.54290<\rho/2<0.58696 .
$$
Indeed for each price $F_h$, $5\le h\le12$, take the probes $y_h$ in order
$$
 0.3162,\ 0.310,\ 0.30723,\ 0.3055,\ 0.3046,\ 0.3041,\ 0.3039,\ 0.3037 .
$$
At $(q_0,y_h)$ on either indicated vertical edge the checker verifies $F_h+F_{h,x}^2<0.217137<L_2$, with $F_{h,q}>0$ on the left and $F_{h,q}<0$ on the right. The Hessian bound $-\tfrac12\mathrm{Id}$ in *Density* bounds the value on the outward side by this same expression, dropping the horizontal terms and maximizing the vertical quadratic. The rate span of the narrower strip is strictly below four. This proves the reduction for every phase vector. The smaller cutoff $a$ used in (2) need not have this property for ratio two.

## Moving phase intervals

At fixed $z$ each condition $P_i(u,v)\le z$ on the phase circle is a finite union of intervals, with possible isolated points. We give details of the uniform bounds needed here, including the dependence on $z$.

Partition the scale interval at strip edges and according to the active sets and orders of phase endpoints. Endpoints in $[0,1]$ are constants or functions
$$
 v(u)=l+\frac{\ln x(u)}{\ln\rho_i(u)},\qquad
 F_h(q(u),x(u))=z,\qquad q=\rho_i/2,
$$
where $l$ is from the fixed finite grid list of *Distribution*. For each price choose separately the two branches on either side of its vertical maximum $x_h(q)$. A double root can be included as an endpoint of their common domain. The vertical maximum value is strictly concave in $q$ by joint strong concavity, so at fixed $z$ equality to this maximum gives at most two horizontal locations. All scale points singled out by the partition have measure zero.

The number of pieces is bounded independently of $z$. Here we use the o-minimal cell decomposition theorem for restricted analytic functions, as in the globally subanalytic setting of *Density*. The price functions on the rectangle are restricted analytic, as are all coordinate changes on these compact strips. The graphs specifying the two roots by the sign of $F_{h,x}$, their existence intervals, all comparisons of the finite endpoint list and the acceptance tests in the intervening gaps are definable in $\mathbb R_{\mathrm{an}}$. On simple branches the derivatives through order three are definable by implicit differentiation. Use cylindrical cell decomposition with $z$ first and $u$ second for these finitely many domains and comparison and derivative signs. Thus, after a uniformly bounded refinement, endpoints on every open interval are analytic and each of $v,v',v''$ is monotone, allowing constants. This use of uniform finiteness avoids any separation assumption on nearby cuts.

Each individual endpoint is uniformly half-Hölder on its branch. In fact $x_h(q)$ has uniformly bounded derivative by the vertical curvature bound. For two horizontal coordinates on the same branch compare at the same signed displacement $r=x-x_h(q)$ from the moving maximum. Changing $q$ at fixed $r$ changes the value by at most $C|\Delta q|$. At fixed $q$ the absolute change from $r_1$ to $r_2$ on one side is at least $c|r_1-r_2|^2$ by integrating the vertical derivative from the end nearer zero. The comparison is valid for small $|\Delta q|$ by extending the rectangle slightly, preserving strictly negative vertical curvature by compactness. For larger separations boundedness suffices. This proves the claim for $x$ and hence for $v$ by the smooth strip maps.

If the distance to the ends of a partition interval is $d$, it follows that
$$
 |v'|\ll d^{-1/2},\qquad |v''|\ll d^{-3/2}. \tag{3}
$$
For the first estimate take an adjacent interval of length $d/2$ in the direction where the monotone derivative retains its sign and does not decrease in magnitude. Integrate and use the half-Hölder estimate. Repeat for the second derivative using the first bound throughout the adjacent interval. This deals also with contours contracting to a stationary point.

Remove a length $K\Lambda^{-2/3}$ from each end of each piece, dropping short pieces entirely. The total removed mass is $O(\Lambda^{-2/3})$. For a sufficiently large fixed $K$, (3) gives the hypothesis on $\psi_i=v$ of (1) on all remaining pieces. Moreover $|v'|=O(\Lambda^{1/3})$, while $\phi_i'$ is bounded below by a positive constant times $\Lambda$. Thus deterministic phases can hit an endpoint only on a null set there, even for a singleton interval.

## Integrating the Fourier expansions

On a retained piece intersected with $J$ take the indicator of each accepted phase set and its Fejér sums in the phase coordinate. They are bounded by one in absolute value. At the deterministic phases the product converges almost everywhere, by the endpoint exclusion just proved. The constant term of the product in the separate phase variables is precisely the conditional probability for independent uniform phases.

For a nonzero integer frequency $m_i$, an interval $[l_i,r_i]$ gives the coefficient
$$
 \frac{\exp(-2\pi\mathrm i m_i l_i)-\exp(-2\pi\mathrm i m_i r_i)}
      {2\pi\mathrm i m_i}
$$
before the Fejér weight, which is between zero and one. For two nonzero frequencies apply (1) to each combination of endpoints. The resulting absolute bounds sum to $O(\Lambda^{-1/2})$ as noted after (1). With one nonzero frequency the remaining factor, if present, is the accepted length on the other level. It has uniformly bounded variation by the bounded count of monotone endpoints. Partial summation using (1) on arbitrary subintervals gives a summable bound $O(\Lambda^{-1/2}|m_i|^{-3/2})$. The bounds are uniform in the truncation, so dominated convergence in the original integral and summation over pieces give
$$
 \sup_{J,z}\left|\Pr(U\in J,Z_\Lambda(U)\le z)-\Pr(U\in J,Y_b\le z)\right|
 \ll\Lambda^{-1/2}. \tag{4}
$$
Outside the support both events coincide because the full range of $P$ is $[L_b,C_*]$.

Finally sandwich the finite model by thresholds $z\pm O((\ln\Lambda)^2/\Lambda)$ in (4), using (2). The joint limiting mass in a threshold band is at most its unconditional mass, bounded by a constant times the width by *Density*. This proves the upper bound for $\Delta_b$.

# Matching lower bound on shrinking intervals

## Choosing a resonance and a threshold

Use the unique minimizing scale $u_b$ of *Minima*, interior to the block, and its two active levels. Near $(u_b,L_b)$ all other levels are strictly below threshold, uniformly in their phases by *Distribution*. On each active level the accepted phases, when nonempty, lie near its unique minimizing phase by compactness. That phase is an interior point of the chosen lift, with exactly two winning grid points and opposite nonzero vertical slopes. The relevant prices are strictly partial by *Minima*. Thus when $z$ is just above both moving minima, the two accepted sets are single nontrivial intervals with analytic endpoints, and each length is strictly increasing in $z$ by implicit differentiation. These assertions hold on a product of a small open interval about $u_b$ and a small open threshold interval strictly above $L_b$, by shrinking the scale interval after choosing the thresholds.

Locally number these levels $1,2$ for readability. The positive ratio $h_1'/h_2'$ has nonzero derivative throughout this interval by the determinant calculation preceding (1). Choose $u_0$ in the interval where the ratio is rational, and a primitive $m\in\mathbb Z^2$ satisfying $m\cdot h'(u_0)=0$. Both entries are nonzero and
$$
 \kappa=\tfrac12 m\cdot h''(u_0)\ne0 .
$$
Choose a fixed threshold $z_0$ in the threshold interval such that the corresponding two accepted intervals $I_i$ at $u_0$ have lengths $\ell_i$ satisfying $m_i\ell_i\notin\mathbb Z$. Only finitely many choices are excluded by strict monotonicity.

For $\theta\in\mathbb R/\mathbb Z$ put
$$
 H(\theta)=\int_{\{v:\,m\cdot v=\theta\bmod1\}}
     \mathbf1_{I_1}(v_1)\mathbf1_{I_2}(v_2)\,d\mu_\theta(v)-\ell_1\ell_2,
$$
where $\mu_\theta$ is uniform probability on that circle in the phase torus. Explicitly, take any integer vector $r$ with $m\cdot r=1$ and parametrize by $\theta r+s(-m_2,m_1)$ for uniform $s$ modulo one. The two coordinate projections are uniform since neither $m_i$ vanishes. Hence $H$ is continuous by dominated convergence. The parametrization as a function of $(\theta,s)$ has determinant one, so the first Fourier coefficient of $H$ is the product of the two interval coefficients at frequencies $m_i$. It is nonzero by the choice of lengths. In particular $H$ does not vanish identically.

## The local limit for the deterministic phases

Fix a finite $R>0$ with $|\kappa|R^2\ge1$. Examine scales $u=u_0+t/\sqrt\Lambda$, $0\le t\le R$, all interior for large $N$. Along any subsequence extract a further one on which $m\cdot\phi(u_0)$ converges modulo one to $\theta$. Then the image of $dt$ under $t\mapsto(t,\phi(u)\bmod1)$ converges weakly to
$$
 dt\,d\mu_{\theta+\kappa t^2}(v). \tag{5}
$$
Indeed the phase expansion, uniformly in $t$, is
$$
 \phi(u)=\phi(u_0)+\sqrt\Lambda\,t h'(u_0)
           +\tfrac12 t^2 h''(u_0)+o(1).
$$
The logarithmic correction changes by $O(\ln\Lambda/\sqrt\Lambda)$. Test against a continuous function of $t$ times a torus character of frequency $n$. If $n$ is an integral multiple of $m$, the linear term cancels, giving the corresponding Fourier integral on the right of (5). Otherwise $n\cdot h'(u_0)\ne0$ by primitivity, and the integral tends to zero by the Riemann–Lebesgue lemma. Uniform approximation proves (5).

For any fixed $0\le a<d\le R$ let $J_\Lambda=[u_0+a/\sqrt\Lambda,u_0+d/\sqrt\Lambda]$. Along the extracted subsequence we have
$$
 \begin{aligned}
 \sqrt\Lambda\big[&\Pr(U\in J_\Lambda,F_b(\Lambda U)\le z_0)
            -\Pr(U\in J_\Lambda,Y_b\le z_0)\big]\\
 &\longrightarrow \frac1{u_0\ln b}\int_a^d H(\theta+\kappa t^2)\,dt .
 \end{aligned} \tag{6}
$$
To see this, freeze the two phase tests at $u_0$. The change in the deterministic phase model's value from freezing the **slow argument only** is uniformly $o(1)$ by continuity of $P$ and strict exclusion of other levels for this threshold. The finite cutoff error in (2) is also $o(1)$. The limiting boundary has measure zero since both circle projections are uniform and each interval has just two endpoints. Thus (5) applies to the threshold test, for instance by sandwiching with shrinking boundary neighborhoods. The independent-phase probability tends locally to $\ell_1\ell_2$ by continuity of the endpoints. The remaining factor in (6) is the limiting logarithmic weight after rescaling.

## Uniform positivity of the discrepancy

The continuous map $t\mapsto\theta+\kappa t^2$ covers the circle on $[0,R]$. Thus for every $\theta$ the continuous integrand in (6) is nonzero somewhere and has an integral of nonzero magnitude on some subinterval. The maximum absolute integral over $0\le a\le d\le R$ is continuous in $\theta$ by uniform continuity of $H$. Its minimum over the circle is therefore strictly positive. The subsequence argument in (6), taking a maximizing subinterval for the limiting $\theta$, proves $\liminf\sqrt\Lambda\,\Delta_b(\Lambda)>0$. In particular no distribution assumption on the sequence of central phases is needed. This proves the theorem. $\square$

This argument gives a local oscillation in the signed cumulative error as the scale interval varies. Integrating over the entire block could cancel that oscillation. For the ordinary Kolmogorov distance it proves $O(\Lambda^{-1/2})$ without deciding the optimal exponent.

# Checks and scope

Use Python 3.10 or later with assertions enabled in the proof directory.

    python3 verify_minima.py | diff - minima-checks.txt
    python3 verify_density.py | diff - density-checks.txt
    python3 verify_outer_rate.py | diff - outer-rate-checks.txt

The new script verifies the sixteen tangent tests, the strict rate comparisons and the interior scale and root data used in the local argument. It uses the outward-rounded price and logarithm routines of *Constants* and *Comparison*. The minimizing-grid and global exterior exclusions are the earlier certificates. The rate estimates are analytic. No computed values of phases or simulated convergence are used. The bounds do not give a numerical onset or optimal constants.

The cell decomposition input is the o-minimality of the restricted analytic structure and the cell decomposition theorem, for example in L. van den Dries, *Tame Topology and o-minimal Structures*, Cambridge University Press, 1998. The required uniformity follows by counting the cells in one decomposition over the height coordinate. The second derivative estimate in (1) is the standard van der Corput lemma. Alternatively, where the normalized second derivative is bounded away from zero, cut out the interval on which the normalized first derivative has magnitude below $(\Lambda\|m\|_\infty)^{-1/2}$. Its length is of that order. On each remaining piece integrate by parts and use monotonicity of the first derivative to bound the variation of its reciprocal.

All probability estimates here concern logarithmic sampling of $U$ in the original recursion after taking the field limit for every fixed multiplier. With the notation of *Recursion*, $\Lambda U=\ln(\beta A/p)$ and $F_b=\beta M_\tau/p$ at that argument. The random phases defining the comparison law are independent of the outer scale. The actual phases used to approximate the recursion are deterministic functions of the scale. The result gives no randomization at a single fixed $u$ and no simultaneous growth theorem for field degree and multiplier. The adjustable recursion instead has the point mass at $C_*$ in its corresponding outer limit.

At fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A proportion tending to one of ordered tuples have distinct members and vanishing error. These results do not describe the distribution of exceptional choices. Each step has at least $2^{n^2/4-O(n^{1.96})}$ accepted choices. Each sibling extends its parent, contains the common seed, preserves the prescribed unrestricted solution orbit and may be the next parent. The regime is $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

The degree statements of *Conditioned* apply to every sibling for arbitrary offsets and nonzero $b_*,c$. Intersect the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/c^2)$. An empty intersection gives the unit by degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are exactly the pullbacks of affine forms vanishing on compatible labels, and the iterative Boolean degree for a reduced basis is $\Omega((n/\log n)^{1/3})$ in every binary basis and monomial order. The proof and its dependencies await independent mathematical review.
