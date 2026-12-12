# Full-block error and stationary phases

Keep the original recursion and notation of *Quantitative outer-scale convergence*. Write $e(t)=\exp(2\pi\mathrm i t)$ and use $U$ with density $w_b(u)=1/(u\ln b)$ on $[1,b]$. For a level $i$ and nonzero integer $n$ put
$$
 A_{i,n}(u,z)=\int_0^1\mathbf1_{\{P_i(u,v)\le z\}}e(-nv)\,dv .
$$
On $z\in[L_b,C_*]$ this coefficient vanishes outside the narrow strip for its law in the preceding paper. Inside the strip it is continuous, since the equality set in the phase variable is finite, and it vanishes continuously at the strip edges by strict exclusion. The finite interval description there gives $|A_{i,n}|\ll |n|^{-1}$ uniformly.

For $i<j$ use the common closed strip interval in $[1,b]$ and write $h=(h_i,h_j)$ with $h_i=b^i\rho_i$. For $m=(m_1,m_2)$ with both entries nonzero let $H_m=m\cdot h$. The ratio $h_i'/h_j'$ is strictly monotone with derivative bounded away from zero by the determinant calculation of the preceding paper. Thus there is at most one $s$ in this interval with $H_m'(s)=0$. At such a point $|H_m''(s)|\gg\|m\|_\infty$ by the same determinant bound.

Define the signed error on the full block by
$$
 E_\Lambda(z)=\sqrt\Lambda\left[\Pr(F_b(\Lambda U)\le z)-\Pr(Y_b\le z)\right],
 \qquad \Lambda=\lambda_0 b^N .
$$
**Theorem.** For $b=2,4$ let $S_\Lambda$ be the sum in (1) below and $S_\Lambda^{\rm fin}$ the finite-interval version in (3). Extend both by zero off the closed support. Uniformly for all real $z$,
$$
 E_\Lambda(z)=S_\Lambda(z)+o(1)
 =S_\Lambda^{\rm fin}(z)+O\left(\Lambda^{-1/6}\log^2(2\Lambda)\right),
$$
where the two approximations are separate assertions. Both series are absolutely uniformly convergent. The finite-interval version gives an explicit power saving without a Diophantine condition on stationary points near the block edges.

## Cancellation of the logarithm

The two phase lifts of *Recursion* are
$$
 \phi_i=\Lambda h_i-\tfrac12(\ln\Lambda)h_i'+d_i,\qquad
 d_i=\frac{-\tfrac12\ln(2\pi b^i\rho_i)-\ln(1-\rho_i/2)}{\ln\rho_i}.
$$
Consequently $m\cdot\phi(s)=\Lambda H_m(s)+m\cdot d(s)$ **exactly** at the stationary point of the leading phase. There is no logarithmic drift in its value. This identity by itself does not control the shift of the stationary point of the full phase.

## The limiting series

For each such stationary point put $\chi(s)=1$ for $1<s<b$ and $\chi(s)=1/2$ at a block endpoint. Consider the sum over $i<j$ and all $m$ having a stationary point of
$$
 \chi(s)\frac{w_b(s) A_{i,m_1}(s,z) A_{j,m_2}(s,z)}
                  {\sqrt{|H_m''(s)|}}
 e\left(\Lambda H_m(s)+m\cdot d(s)+\tfrac18\operatorname{sgn}H_m''(s)\right).
 \tag{1}
$$
Artificial strip endpoints have zero amplitude. The sum is real by pairing $m$ with $-m$. It converges absolutely and uniformly in $z$ and $\Lambda$, even with arbitrary unit complex multipliers on the summands. Indeed at a stationary point the frequencies have comparable magnitudes by the positive upper and lower bounds for $h_i',h_j'$. For $\|m\|_\infty=k$ there are $O(k)$ terms each bounded by $O(k^{-5/2})$. Thus the tail past $K$ is $O(K^{-1/2})$.

Each law has a nonzero summand at an interior threshold. Use the primitive resonance and two intervals constructed near the minimizing scale in the lower bound of *Quantitative outer-scale convergence*. Both interval coefficients are nonzero by the nonintegrality of the products of their lengths with the corresponding frequencies. This observation does not preclude cancellation in the sum.

# Finite intervals in the quadratic coordinate

Let $[a,c]$ be the intersection of the two closed strips with the scale block for the pair under consideration. Omit intersections of zero length. The strips are those of *Quantitative outer-scale convergence* with $0.54290\le\rho/2\le0.58696$ for ratio two and $0.535\le\rho/2\le0.595$ for ratio four. Near any artificial strip edge the corresponding level is strictly below $L_b$ for every phase. Extend each interval slightly at both ends for the **phase functions only**, keeping the roots in $(1,2)$ and the derivative ratio strictly monotone with derivative bounded away from zero. Fix these extensions throughout.

Write $k=\|m\|_\infty$, $H=H_m$ and $g=H/k$. For each mode with a stationary point $s$ in the extended interval put $\epsilon=\operatorname{sgn}g''(s)$ and
$$
 y(u)=\operatorname{sgn}(u-s)\sqrt{2\epsilon(g(u)-g(s))}.
$$
Then $y$ is increasing, $y(s)=0$, $y'(s)=\sqrt{|g''(s)|}$ and
$$
 H(u)=H(s)+\tfrac12 k\epsilon y(u)^2. \tag{2}
$$
In fact $|g'(u)|\asymp |u-s|$ by factoring out a nonzero multiple of the difference of the velocity ratios at $u$ and $s$. The multiple is uniformly bounded above and away from zero by comparability of the frequencies. Thus the analytic factor under the square root after removing $(u-s)^2$ is uniformly positive with bounded derivatives, by Taylor's integral formula. It follows that $y'$ is bounded above and away from zero, and $y''$ is bounded, uniformly over these modes. For modes without such a stationary point $|g'|$ is bounded away from zero on $[a,c]$. Otherwise take a limit of normalized frequency vectors and points of $[a,c]$. The limiting zero is simple by the determinant bound, so a zero persists inside the extension, a contradiction.

Let $s_0=\max(a,\min(c,s))$ and define
$$
 \begin{aligned}
 {\cal F}_{m,\Lambda}&=\int_{\sqrt{\Lambda k}\,y(a)}^{\sqrt{\Lambda k}\,y(c)}
                      e(\epsilon t^2/2)\,dt,\\
 S_\Lambda^{\rm fin}(z)&=\sum_{i<j,m}
 \frac{w_b(s) A_{i,m_1}(s_0,z) A_{j,m_2}(s_0,z)}
      {\sqrt{|H_m''(s)|}}\,
 e\left(\Lambda H_m(s)+m\cdot d(s)\right){\cal F}_{m,\Lambda}.
 \end{aligned} \tag{3}
$$
Here the sum takes all modes with both entries nonzero and $s$ in the extended interval. The weight $1/(s\ln b)$ uses its smooth extension. The Fourier amplitudes are extended constantly from the nearest endpoint. The integral limits retain the actual scale block even if $s$ lies just outside it.

The Fresnel integrals are uniformly bounded by integration by parts outside $[-1,1]$. Hence the same absolute $O(K^{-1/2})$ tail as in (1) applies. For a fixed mode with $s$ strictly inside, the integral tends to $e(\epsilon/8)$ by the Gaussian Fresnel formula. At an endpoint it tends to half this number, and outside the original interval it tends to zero. A strip edge gives zero amplitude even for an exact endpoint. Taking a finite truncation and then using the uniform tails proves
$$
 \|S_\Lambda^{\rm fin}-S_\Lambda\|_\infty=o(1).
$$
This argument assigns no uniform speed to replacing the finite Fresnel factors by their limits.

# Reduction to finitely many oscillatory integrals

First replace $F_b(\Lambda u)$ by the deterministic phase maximum $Z_\Lambda(u)$ of *Quantitative outer-scale convergence*. Denote the corresponding scaled signed error by $E_\Lambda^0$. We initially restrict $z$ to $[L_b,C_*]$. All bounds that follow are uniform on this interval. Put $D_i=A_{i,0}$ for the accepted phase length.

## Local variation of the amplitudes

On an interval $J$ of length $r$ within a strip, uniformly in $n$ including zero,
$$
 \operatorname{Var}_J A_{i,n}(\cdot,z)\ll\sqrt r,\qquad
 |A_{i,n}(u,z)-A_{i,n}(u,z')|\ll\sqrt{|z-z'|}. \tag{4}
$$
Indeed on each of the bounded number of pieces of *Quantitative outer-scale convergence*, the phase intervals have monotone, uniformly half-Hölder endpoints. Integrating a function of modulus one over a moving interval costs in variation at most the sum of its endpoint variations. The coefficient is continuous through each change of pieces by the finite equality set. Summing over the bounded partition proves the first bound. The second follows from the uniform single-level band estimate of *Modulus*. These arguments include collapsed intervals and changes in the order of the endpoints.

## Truncation

Take $K=\lfloor\Lambda^{1/3}\rfloor$ and $L=\log(2\Lambda)$. On the partition from the preceding paper remove intervals of total length $O(\Lambda^{-2/3})$ there specified, so the remaining endpoint phases satisfy that paper's cancellation estimate (1). As in its proof, use Fejér sums of the phase indicators and pass to their limit after integration. At each scale there are at most two relevant levels. The zero mode gives exactly the comparison law. For two nonzero frequencies the scaled absolute integral on the retained pieces is bounded by
$$
 \frac{C}{|m_1m_2|\sqrt{k}} .
$$
For one nonzero frequency the corresponding bound is $C|n|^{-3/2}$, using bounded variation of the remaining probability factor. Thus the sum of bounds past $K$ is $O(K^{-1/2}\log(2K))$, since the sum of $1/|m_1m_2|$ on a shell $k$ is $O(\log(2k)/k)$. This also justifies removal of the Fejér weights for retained integrals.

Restoring the discarded pieces for the two original probabilities costs $O(\Lambda^{-1/6})$ on the scaled level. For the modes through $K$ the cost of extending each truncated integral back over those pieces totals $O(\Lambda^{-1/6}L^2)$, by summing the elementary absolute Fourier bounds. We can therefore use complete intervals for the remaining modes. With a single frequency $n\ne0$ the integrand is $e(n\phi_i)$ times $w_b A_{i,n}\prod_{j\ne i}D_j$. The amplitude has bounded variation uniformly by (4), also across strip edges. Since $\phi_i'\gg\Lambda$ and $\phi_i''=O(\Lambda)$, integration by parts and partial summation give scaled bound $O(\Lambda^{-1/2}/|n|)$. The total through $K$ is negligible at our precision.

For a pair, every other level has $D_j=1$ throughout the common strip. Thus, to error $O(\Lambda^{-1/6}L^2)$, $E_\Lambda^0$ is the sum for $k\le K$ of
$$
 \sqrt\Lambda\int_a^c
 w_b(u)A_{i,m_1}(u,z)A_{j,m_2}(u,z)\,
 e(\Lambda H_m(u)+R_m(u))\,du,
 \quad R_m=m\cdot d-\tfrac12(\ln\Lambda) H_m'. \tag{5}
$$
Only pairs with both frequencies nonzero occur in (5).

# Uniform stationary phase with moving amplitudes

Put $p_m=1/|m_1m_2|$. Absorb $e(R_m)$ into the amplitude of (5). The resulting function has supremum $O(p_m)$ and variation on every interval of length $r$ bounded by
$$
 C p_m k L\sqrt r . \tag{6}
$$
Indeed (4) and the product rule for variation give $O(p_m k\sqrt r)$ for the two Fourier factors, while $|R_m'|\ll kL$. The smooth weight and phase factor thus contribute at most $O(p_m k Lr)$, sufficient on our bounded intervals. The estimate persists on the extension by constant continuation of the Fourier factors alone.

If there is no stationary point in the extended interval, integration by parts in the leading phase alone gives scaled bound $O(p_m L/\sqrt\Lambda)$ using (6) and $|g'|\gg1$. Summing gives $O(\Lambda^{-1/2}L^3)$.

Otherwise apply (2), absorbing $du/dy$ as well. Denote the transformed amplitude by $B(y)$. The uniform coordinate bounds preserve (6). Replacing $B(y)$ by $B(0)$ gives exactly the summand in (3), since $R_m(s)=m\cdot d(s)$. To estimate the difference put $r_0=(\Lambda k)^{-1/2}$. On $|y|\le r_0$ use the supremum bound for $B(y)-B(0)$ supplied by (6). Before the outside factor $\sqrt\Lambda$ the cost is $O(p_m k L r_0^{3/2})$. On either side of zero in $r\le |y|\le2r$, $r=2^j r_0$, $j\ge0$, the primitive of the exponential over any subinterval is $O(1/(\Lambda k r))$ by integration by parts. Both the supremum and the variation of the amplitude difference on the part in use are $O(p_m k L\sqrt r)$. For the supremum take the interval back to zero in the extended coordinate, even when zero is outside the block. Partial summation and the geometric sum over $r$ therefore give the same total order as the central piece.

After scaling, the error per stationary mode is
$$
 O\left(p_m L\Lambda^{-1/4} k^{1/4}\right).
$$
There are $O(k)$ such modes per shell and $p_m\ll k^{-2}$ there. The total is $O(L\Lambda^{-1/4}K^{1/4})=O(L\Lambda^{-1/6})$. Adding back the tail of (3) proves
$$
 \|E_\Lambda^0-S_\Lambda^{\rm fin}\|_\infty
       \ll \Lambda^{-1/6}L^2. \tag{7}
$$
In particular the shift of critical points due to $R_m$ has been estimated without moving either integration limit or requiring a lower bound on the distance to a block edge.

## Threshold variation and the Poisson error

Each series in (1) and (3) satisfies
$$
 |S(z)-S(z')|\ll |z-z'|^{1/4}. \tag{8}
$$
Indeed for $t=|z-z'|>0$ the total difference on shell $k$ is bounded by $C k^{-3/2}\min(1,k\sqrt t)$ by (4) and frequency comparability. Sum on either side of $k=t^{-1/2}$.

Both series vanish at $C_*$ since all phases are accepted there. At $L_b$ the independent acceptance probability at each scale is zero by the unique minimizing scale and phases of *Minima*. Within a pair interval no other level restricts the event, so at least one of the two phase sets has length zero and the product of Fourier coefficients vanishes. This applies also at the projected coordinate $s_0$ in (3). Hence the zero extensions used in (8) are valid, and (7) holds off the support as well since the phase maximum always belongs to the support.

By (2) of *Quantitative outer-scale convergence* the deterministic and Poisson models differ uniformly by at most $\delta=C L^2/\Lambda$ for a suitable fixed $C$. Sandwich the Poisson distribution function between the deterministic functions at $z-\delta$ and $z+\delta$. The limiting distribution function is Lipschitz by boundedness of its density. After scaling, (7) and (8) give
$$
 \|E_\Lambda-S_\Lambda^{\rm fin}\|_\infty
 \ll \Lambda^{-1/6}L^2 +\sqrt\Lambda\,\delta +\delta^{1/4}
 \ll \Lambda^{-1/6}L^2 .
$$
This proves both expansions. $\square$

# Limits along the admissible orbit

Let $\mathcal R_b$ index the stationary summands of (1), retaining only one of each pair $m,-m$ by requiring $m_1>0$. Put $\nu_r=H_m(s)$ and let $c_r(z)$ denote the entire summand with the factor $e(\Lambda\nu_r)$ removed. In the product of circles indexed by $\mathcal R_b$ put
$$
 x=(\lambda_0\nu_r\bmod1)_r,\qquad
 \Omega_b(x)=\bigcap_{n\ge0}\overline{\{b^N x:N\ge n\}}.
$$
This is the compact set of subsequential limits of the indicated orbit, in the product topology. Equal frequencies and all harmonic relations are retained automatically. Define
$$
 \mathcal S(\xi)(z)=2\Re\sum_{r\in\mathcal R_b} c_r(z)e(\xi_r).
$$
It is continuous into the space of continuous functions on the closed support in the uniform norm by uniform tail control. Thus the exact set of subsequential limits of $E_\Lambda$ in uniform norm is $\mathcal S(\Omega_b(x))$. Indeed each converging phase subsequence gives its asserted limit by the theorem, and every sequence of indices tending to infinity has a further phase-convergent subsequence by countable product compactness.

For the ordinary Kolmogorov distance $d_K$ the complete set of subsequential limits of $\sqrt\Lambda\,d_K(F_b(\Lambda U),Y_b)$ is consequently
$$
 \left\{\|\mathcal S(\xi)\|_\infty:\xi\in\Omega_b(x)\right\}. \tag{9}
$$
The matching lower bound for all sufficiently large blocks is equivalent to the absence of a point $\xi\in\Omega_b(x)$ for which $\mathcal S(\xi)$ vanishes identically as a function of threshold. Compactness upgrades pointwise nonvanishing in this sense to a strictly positive minimum norm. For a positive limsup one needs only one orbit limit giving a nonzero function. Neither claim follows solely from a single nonzero Fourier coefficient. We do not assume independent stationary phases, density of this orbit or freedom to vary the admissible starting scale.

# Explicit nonzero terms and checks

Use Python 3.10 or later with assertions enabled in the proof directory.

    python3 verify_outer_rate.py | diff - outer-rate-checks.txt
    python3 verify_resonance_series.py | diff - resonance-series-checks.txt

Take the threshold $10^{-8}$ above the rational center for $L_b$ in *Minima*. For each row the scale center has strict error below $10^{-13}$. The level pair is ordered by increasing index as in (1).

| $b$ | Indices | $m$ | Stationary scale center |
|--:|:--|:--|:--|
| 2 | $7,8$ | $(39876,-28555)$ | 1.22274180701175504318873064 |
| 4 | $4,5$ | $(48521,-24865)$ | 3.18648390023623386094103693 |

Write $r<s$ for the two roots and $m=(d,-a)$ for this check only. The checker brackets the roots by monotone rate comparisons on either side of the proposed scale, then checks the sign change of $d\ln r-a\ln s$. It brackets each root throughout the resulting scale interval to radius $10^{-14}$. The signed frequencies are coprime. Strict monotonicity of the velocity ratio proves uniqueness.

At either root $\rho$, the excluded set in the grid argument $x$ is a single interval with endpoints $l,r'$ bracketed to radius $10^{-12}$. To see this, outside the brackets on the two outer sides, bound each price by its value at the outer bracket edge plus the square of the positive part of its outward derivative, by strong concavity from *Density*. The two inner edges connect to the midpoint by chords strictly above threshold, using the endpoint prices of *Minima*. Each bracket has a single price crossing with derivative of strict sign, and all competing prices are strictly lower than threshold there. The exterior test of *Density* handles the rest of the positive axis.

Thus the excluded arc has length $\ln(r'/l)/\ln\rho$, verified below one. For each of the four accepted lengths $\ell$ and its corresponding frequency $n$, the directed test gives $0.05<|n|\ell<0.95$. The absolute interval coefficient $|\sin(\pi n\ell)|/(\pi |n|)$ is strictly positive. This certifies a nonzero term for each law independently of the abstract resonance construction. The calculation uses the same directed price and logarithm routines as *Constants*. The uniform estimates above are analytic and do not supply numerical constants for the asymptotic error.

# Scope

All probability estimates here concern logarithmic sampling of $U$ in the original recursion after taking the field limit for every fixed multiplier. With the notation of *Recursion*, $\Lambda U=\ln(\beta A/p)$ and $F_b=\beta M_\tau/p$ at that argument. The random phases defining the comparison law are independent of the outer scale. The actual phases used to approximate the recursion are deterministic functions of the scale. The result gives no randomization at a single fixed $u$ and no simultaneous growth theorem for field degree and multiplier. The adjustable recursion instead has the point mass at $C_*$ in its corresponding outer limit.

At fixed multiplier, independent sampling of accepted spaces on the fixed curve with zero offsets gives vanishing mean absolute scaled error for each prescribed profile by *Critical*. A proportion tending to one of ordered tuples have distinct members and vanishing error. These results do not describe the distribution of exceptional choices. Each step has at least $2^{n^2/4-O(n^{1.96})}$ accepted choices. Each sibling extends its parent, contains the common seed, preserves the prescribed unrestricted solution orbit and may be the next parent. The regime is $k\sim n/a_{\rm in}$, $a_{\rm in}\to\infty$, $a_{\rm in}\le\lfloor n^{0.03}\rfloor$ and sampling uses $d=0=o(a_{\rm in})$.

The degree statements of *Conditioned* apply to every sibling for arbitrary offsets and nonzero $b_*,c$. Intersect the admitted label pairs after target specialization with $u_0+v_0=\operatorname{Tr}(b_*/c^2)$. An empty intersection gives the unit by degree $2(a_{\rm in}+1)+1$. Otherwise the affine consequences through the earlier cap are exactly the pullbacks of affine forms vanishing on compatible labels, and the iterative Boolean degree for a reduced basis is $\Omega((n/\log n)^{1/3})$ in every binary basis and monomial order. The proof and its dependencies await independent mathematical review.
