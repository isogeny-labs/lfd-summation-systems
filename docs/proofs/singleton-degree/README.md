# Singleton degree bounds

Start with [the base argument](proof.md), then [the effective extension](effective.md). These are working mathematical manuscripts awaiting independent review. They concern binary coordinate equations and their iterative closure.

From this directory use Python 3.10+ with assertions enabled.

    python3 verify_effective.py | diff - effective-checks.txt
    python3 check.py | diff - checks.txt
    python3 extension.py | diff - extension.txt

The degree-two table tests do not run the unbounded search. The separate witness directory holds the finite matrix check. Use python3 verify.py --quick there for the solution counts, or make test and python3 verify.py with a C++17 compiler and M4RI installed for both full calculations. The latter may take several minutes and several GB of memory.

The [fixed-coefficient sequel](fixed.md) treats a prescribed curve and target over nested extensions. Run its scalar experiment with

    python3 verify_fixed.py | diff - fixed-checks.txt

This finite check exercises the scalar enlargement and the exceptional diagonal-root condition.

The [quantitative supplement](quantitative.md) bounds the local table radius in advance and uses weighted trace conditions to obtain a lower bound proportional to log n divided by log log n along a nested sequence.

    python3 verify_quantitative.py | diff - quantitative-checks.txt

This check includes an undersized grid with nonzero homology as a negative control. Both small weighted complexes are outside the sufficient size bounds. The quantitative argument is a written research draft awaiting review.

The [local radius refinement](local.md) uses several Frobenius depths and gives an exponential bound on the local table radius. The trace grid is a separate issue. Check the arithmetic with

    python3 verify_local.py | diff - local-checks.txt

The [weighted placement theorem](placement.md) gives a sharp threshold for a common Vandermonde matrix. It rules out one approach to lowering the cost of the trace grid. A [sparse counterexample](trace-generic.md) tests a separate proposed elimination criterion.

    python3 verify_placement.py | diff - placement-checks.txt
    python3 verify_star.py | diff - star-checks.txt
    python3 verify_deletion.py | diff - deletion-checks.txt

The last command checks the attaching map and can take several minutes.

The [logarithmic growth proof](growth.md) combines the exponential radius with a binary incidence construction and finite-field descent. It replaces the common Vandermonde trace proof. The incidence, descent and transfer arguments await mathematical review.

    python3 verify_growth.py | diff - growth-checks.txt

The [power lower bound](polynomial.md) replaces the local table argument by a projection per first letter. Its explicit exponent is 1/24675 on a nested tower. The proof relies on the preceding incidence and balancing results and awaits review.

    python3 verify_polynomial.py | diff - polynomial-checks.txt

The [single-direction manuscript](one-axis.md) obtains a lower bound of order at least the sixth root of the field degree divided by the five-sixths power of its logarithm. It uses overlapping deletion sets and a filtration by covered length. The mathematical proof awaits independent review.

    python3 verify_axis.py | diff - axis-checks.txt

The [near fifth-root proof](fifth-root.md) uses lines in affine three-space with slopes from 128 parabolas and a restriction argument that accounts for the homological degree. Its claim is an iterative degree lower bound of order at least the fifth root of n divided by the fifth root of log n. The proof awaits independent review.

    python3 verify_fifth.py | diff - fifth-checks.txt

The [near fourth-root proof](cyclic.md) uses a cyclic orbit of projective lines and a graph of forbidden products spanning neighboring blocks. It replaces the finite-grid weight selection by a cyclic binary constraint space. Its claimed lower bound is of order at least the fourth root of n divided by the fourth root of log n. The proof awaits independent review.

    python3 verify_cyclic.py | diff - cyclic-checks.txt

The [near cube-root proof](cube-root.md) bounds the displacement of core endpoints under the first-letter reductions. The resulting logarithmic block width gives a claimed lower bound of order at least the cube root of n divided by the cube root of log n along a nested subsequence. Independent review of the proof and its predecessors is pending.

    python3 verify_cube.py | diff - cube-checks.txt

The [abundance manuscript](abundance.md) proves a Poisson approximation of mean one for the number of extra unordered zeros in a random balanced trace-hyperplane completion of a singleton seed of sublinear dimension. Together with the near cube-root construction it gives a count of at least 2^(n²/4 − O(n^1.96)) embedded hard singleton spaces at each sufficiently late step. This conditional sampling model differs from uniform sampling of all balanced subspaces. Independent mathematical review remains pending.

    python3 verify_abundance.py | diff - abundance-checks.txt

The [uniform completion theorem](uniform.md) bounds the total variation distance to Poisson(1) by O(2^(-d)) for d remaining dimensions. The proof uses inversion restricted to direct sums of contained planes. For each fixed positive d a scaled subfield gives a family without convergence to Poisson(1). This is a conditional sampling result and awaits independent review.

    python3 verify_uniform.py | diff - uniform-checks.txt

The [many-target manuscript](many.md) constructs a common obstruction for singleton systems on a fixed binary curve. It gives a count asymptotic to 2^(n/2)/e distinct singleton coordinates on each selected space, with half admitting rational lifts. The proof combines a joint Poisson estimate with concentration over candidate roots and depends on the previous degree arguments. Independent review remains pending.

    python3 verify_many.py | diff - many-checks.txt

The [distinct-summand manuscript](distinct.md) obtains an empirical Poisson histogram over eligible coordinates, with asymptotically 2^n/(4e) coordinates giving a single unordered off-diagonal pair with rational lifts and no other zeros. The common degree argument uses translation above arbitrary input pairs and applies also to eligible empty systems. Independent review of this proof and the preceding manuscripts is pending.

    python3 verify_distinct.py | diff - distinct-checks.txt

The [trace dichotomy](all.md) gives a uniform solution-coordinate span bound of (4+o(1)) n/log₂ n and removes the earlier degree exceptions on selected spaces. It handles all nonzero b,c simultaneously, with a linear refutation for trace one. Independent review of the degree argument and its predecessors is pending.

    python3 verify_all.py | diff - all-checks.txt

The [all-translates manuscript](translates.md) extends the degree bound to all nonzero coefficients and both affine offsets by choosing spaces on which trace is nonzero. The twisted cubic over the final field leaves just the affine trace relation through the cap. The construction can preserve a prescribed untranslated singleton. The degree argument and its predecessors await independent review.

    python3 verify_translates.py | diff - translates-checks.txt

The [ordered singleton manuscript](ordered.md) gives empirical Poisson laws over rational coordinates and over ordered pairs of distinct cosets. Each typical pair of distinct cosets on the selected spaces gives about 2^n/(2e) rational coordinates with a single ordered solution. Its degree application relies on the preceding all-translates proof. Independent review is pending.

    python3 verify_ordered.py | diff - ordered-checks.txt

The [two-space manuscript](two-spaces.md) treats ordered solutions on two distinct unshifted linear spaces. It derives an empirical Poisson law by counting independent lists in both coordinate projections. The degree argument uses the common directions from [Translates](translates.md) and a simultaneous span estimate. These arguments await independent review.

    python3 verify_two.py | diff - two-checks.txt

[Affine trace restrictions](masks.md) treats a growing prescribed family of binary trace masks on one balanced space. The manuscript extends the affine consequence argument to simultaneous restrictions and obtains an empirical Poisson law when the allowed mask pairs exclude swapped orders. It depends on the earlier filtered-algebra proof and awaits independent review.

    python3 verify_masks.py | diff - masks-checks.txt

[Marked solution counts](marked.md) studies the joint distribution of unordered off-diagonal solution counts by mask values. It derives a compound Poisson approximation for all ordered mask rules together and identifies the affine consequences of arbitrary Boolean restrictions through the cap. The degree argument relies on the earlier manuscripts and awaits independent review.

    python3 verify_marked.py | diff - marked-checks.txt

[Trace-conditioned counts](conditioned.md) includes absolute trace in the input and target labels. It gives exact unramified character sums, conditional Poisson laws and a degree dichotomy according to compatibility with the trace equation. The degree lower bound relies on earlier manuscripts and awaits independent review.

    python3 verify_conditioned.py | diff - conditioned-checks.txt

[Joint counts along Frobenius orbits](frobenius.md) gives a growing-target estimate for selected spaces. It accounts for linear dependencies of target labels and overlaps of conjugate lists, and shows why invariance of the input space under a nontrivial shift would prevent the proposed comparison. Independent proof review remains pending.

    python3 verify_frobenius.py | diff - frobenius-checks.txt

[Bounds on the number of shifts](threshold.md) uses a pooled collision estimate and a finite support obstruction. The bounds have order n/a when the number a of additional input masks diverges and the number of additional target masks is o(a). The leading constant remains open, and the proof awaits independent review.

    python3 verify_threshold.py | diff - threshold-checks.txt

[The leading constant for Frobenius shifts](sharp.md) proposes to close the gap in the previous bounds when the additional mask counts satisfy a → ∞ and d = o(a). It restricts the collision estimate to matched outcomes and uses a binary basis exchange for dependent planes. Review Sections 3–6 together with the estimates in Frobenius and Threshold. Independent review remains pending.

    python3 verify_sharp.py | diff - sharp-checks.txt

[Second-order bounds on the marked shift transition](window.md) gives an information-content calculation, the optimal unrestricted empirical profile, and quantitative sufficient bounds on actual spaces. The unrestricted profile is a universal obstruction for the geometric samples. Its attainability on those spaces remains open here. Independent review is pending.

    python3 verify_window.py | diff - window-checks.txt

[Geometric attainment of the Gaussian profile](geometric.md) applies the comparison of Window to prescribed settings on a common binary space. It addresses duplicate planes and matched lists with separate internal directness. The argument covers prescribed families in the stated size range and awaits independent review.

    python3 verify_geometric.py | diff - geometric-checks.txt

[Entropy in the marked Gaussian window](entropy.md) estimates empirical information by clipping the exact reference information at the logarithm of the sample size. For prescribed families of size o(√k), it derives additive o(1)-bit formulas for entropy and forward relative entropy. The Gaussian approximation concerns the normalized losses. Independent review is pending.

    python3 verify_entropy.py | diff - entropy-checks.txt

[Skewness correction for entropy on selected spaces](skewness.md) gives an additive o(1)-bit expansion for entropy loss and forward relative entropy. It uses the first three reference cumulants and allows larger prescribed families. Review the integrated Fourier tail bound, the mass near the information cutoff and the trace-only examples where the uncorrected Gaussian prediction misses by order a. Independent review is pending.

    python3 verify_skewness.py | diff - skewness-checks.txt

[Periodic correction to entropy loss](periodic.md) sums the noncentral Fourier peaks in the reference calculation and transfers the expansion to a prescribed family of size o(a) on one space. Review the uniform peak bound, the fourth cumulant and skewness squared, the two damping regimes and the examples with opposite signs. Independent review is pending.

    python3 verify_periodic.py | diff - periodic-checks.txt

[Strict information tails and geometric total variation](tails.md) gives the strict and weak tail corrections using a conditional binomial distribution. It transfers the strict tail and the finer entropy estimates to families whose summed cutoff weights vanish. Review the endpoint convention, the random centering and the cutoff weights. Independent review is pending.

    python3 verify_tails.py | diff - tails-checks.txt

[Optimal rounding and the geometric total variation gap](rounding.md) compares unrestricted empirical sampling with the selected geometric samples at bounded standardized thresholds. It includes the scalar optimization, a shifted cutoff, the gap for slowly growing mask counts and a tied group on attainable trace-only settings. Independent review is pending.

    python3 verify_rounding.py | diff - rounding-checks.txt

[Optimal subsampling from pooled geometric spaces](pooling.md) studies the choice of L distinct indexed observations from B complete lists on independent extensions of a common seed. It derives the cutoff profile for typical pools under a vanishing weight condition, and the threshold for recovering unrestricted accuracy when a grows slowly. Independent review is pending.

    python3 verify_pooling.py | diff - pooling-checks.txt

[Occupancy and rounding in geometric pools](occupancy.md) removes the cutoff weight condition for one prescribed setting as the pool grows. It derives a scalar formula with fractional gains weighted by hit probabilities, a uniform recovery bound, and tied examples obstructing recovery at fixed multiples of √k. Independent review is pending.

    python3 verify_occupancy.py | diff - occupancy-checks.txt

[Critical pool sizes and the recovery criterion](critical.md) describes all limiting gaps for typical selected pools when B/√k tends to a positive finite constant. It identifies the scaled reference masses and the exact condition on the capacity of the highest-value tied group. Independent review is pending.

    python3 verify_critical.py | diff - critical-checks.txt

[Attainable critical profiles and worst-case gaps](attainable.md) distinguishes the geometric progression of positive limiting variances under the exact field recursion from the full range possible with adjustable digit lengths. It gives sharp bounds in the small-pool regime of the critical profile and realizes closed sets of limiting gaps. Independent review is pending.

    python3 verify_attainable.py | diff - attainable-checks.txt

[Sharp large-pool limit of worst critical gaps](large-pool.md) reduces the phase search to exact fills, then classifies moving Poisson cutoffs on adjustable towers. It gives a two-variable maximum for the iterated limit of β M/p, with a rational witness above 0.2175 and an integer upper bound below 0.2176. Independent review is pending.

    python3 verify_large_pool.py | diff - large-pool-checks.txt

[Uniqueness and first correction for the worst critical gap](maximizer.md) certifies the unique limiting optimizer and the strictly partial sixth replacement group. It derives the positive first correction, the next logarithmic term and localization of maximizing integer cutoffs on adjustable towers. Independent review is pending.

    python3 verify_maximizer.py | diff - maximizer-checks.txt

[Integer cutoff switches and the second order residual](switches.md) computes the squared distance term in the residual for adjustable towers. It proves a unique switch of consecutive large cutoffs and gives interval bounds for the phase shift and amplitude. Independent review is pending.

    python3 verify_switches.py | diff - switches-checks.txt

[Limiting gaps for the original field recursion](recursion.md) identifies the full interval of limits with geometrically spaced Poisson means. It derives the lower endpoint by simultaneous phase approximation, bounds the truncation error and compares the two trace classes. Independent review is pending.

    python3 verify_recursion.py | diff - recursion-checks.txt

[Separating the two trace class endpoints](endpoints.md) proves that the ratio-four lower endpoint is strictly smaller than the ratio-two endpoint. It certifies the two intervals using separate concavity, a uniform exterior bound and six explicit translated grids. Independent review is pending.

    python3 verify_endpoints.py | diff - endpoints-checks.txt

[Minimizing scales and tied phases](minima.md) characterizes the unique minimizing slow scale of each original field recursion. It certifies two active levels with opposite slopes, the two tied points of each active grid, and bounds each endpoint to within 10⁻¹⁴. Independent review is pending.

    python3 verify_minima.py | diff - minima-checks.txt

[Distribution and endpoint tails of the normalized gap](distribution.md) identifies the law under logarithmic sampling of the outer scale. The limit has full interval support and a density, with a cubic lower tail and a linear upper tail. At most three phases contribute at any scale. Independent review is pending.

    python3 verify_distribution.py | diff - distribution-checks.txt

[Comparing the two trace class tail probabilities](comparison.md) couples the two limiting laws by parity. It proves strict stochastic ordering, isolates the unique threshold for exact doubling, and derives the quadratic onset of simultaneous exceedance with a certified leading coefficient. Independent review is pending.

    python3 verify_comparison.py | diff - comparison-checks.txt

[Analyticity and singularities of the two upper tails](regularity.md) classifies the changes of analyticity above 0.217388. A contact of prices six and seven produces a term of order 3/2 in both tails. Simultaneous exceedance adds a one-sided quadratic term in the ratio-two law. Independent review is pending.

    python3 verify_regularity.py | diff - regularity-checks.txt

[Global regularity of the two limiting densities](density.md) proves continuity and positivity on both open supports. A finite reduction to eight prices excludes interior active stationary points. The densities are analytic outside a finite set and admit convergent one-sided expansions in fractional powers and logarithms. Independent review is pending.

    python3 verify_density.py | diff - density-checks.txt

[Sharp modulus of continuity of the limiting densities](modulus.md) proves that both densities are Hölder continuous of exponent one half on their closed supports, and no better. It bounds contact at grid and price ties and expresses the limiting normalized modulus through a finite set of one-sided coefficients. Independent review is pending.

    python3 verify_modulus.py | diff - modulus-checks.txt

[Square-root coefficients and sharp density constants](constants.md) enumerates all nonzero one-sided square-root terms of both limiting densities. It includes the other levels’ conditional phase probabilities and certifies that the sixth and seventh price contact uniquely determines both sharp limiting moduli. Independent review is pending.

    python3 verify_constants.py | diff - constants-checks.txt

[Logarithmic terms in the limiting density expansions](expansions.md) rules out logarithms on the full support of either law. Each one-sided density is analytic in the square root of the distance. Subtracting the exact square-root terms of *Constants* leaves a globally Lipschitz remainder. Independent review is pending.

    python3 verify_expansions.py | diff - expansions-checks.txt

[Derivative jumps of the two density remainders](corners.md) classifies four jumps for ratio two and six for ratio four. It derives the signed contributions of three-way grid ties and simultaneous vertical maxima. Subtracting the linear positive parts leaves a continuously differentiable remainder with half-Hölder derivative. Independent review is pending.

    python3 verify_corners.py | diff - corners-checks.txt

[Higher-order terms of the sharp density modulus](next-terms.md) proves that a unique pair at the sixth and seventh price contact attains both moduli at every sufficiently small distance. It certifies the positive linear term and negative term of order three halves, proving that the corrected derivatives have optimal exponent one half. Independent review is pending.

    python3 verify_next_terms.py | diff - next-terms-checks.txt

[Sharp modulus of the corrected density derivatives](derivative-modulus.md) finds eleven centers for ratio two and ten for ratio four. Ten contributions arise when a switch meets a vertical maximum on another level. The sixth and seventh price contact still uniquely determines the moduli for sufficiently short distances. Independent review is pending.

    python3 verify_derivative_modulus.py | diff - derivative-modulus-checks.txt

[Complete analytic classification of the two densities](analyticity.md) proves that the ratio-two and ratio-four densities have exactly 20 and 19 interior failures of real analyticity. Eight additional locations come from crossings of switches on different levels. Both endpoints extend analytically from the interior. The [catalogue](analyticity-checks.txt) lists ordered centers and signed coefficients with rational error radii. Independent review is pending.

    python3 verify_analyticity.py | diff - analyticity-checks.txt

[Quantitative outer-scale convergence](outer-rate.md) proves the sharp inverse square-root rate for joint probabilities of a scale interval and a threshold event. It separates a smaller uniform Poisson error from the oscillatory error of two deterministic phases. The ordinary Kolmogorov upper bound follows, while sharpness without the interval is open. Independent review is pending.

    python3 verify_outer_rate.py | diff - outer-rate-checks.txt

[Resonance expansion of the cumulative error](resonance-series.md) proves a uniform asymptotic for the unconditioned cumulative error after multiplication by the square root of the outer scale. Finite Fresnel limits give a power saving at block edges. A compact orbit formula identifies the remaining cancellation question for the ordinary Kolmogorov lower bound. Independent review is pending.

    python3 verify_resonance_series.py | diff - resonance-series-checks.txt

[Sharp Kolmogorov rate over the full logarithmic block](kolmogorov.md) proves the matching lower bound for both ratios without restricting the sampled scale. Two fixed thresholds and a uniform harmonic gap give an eventual inverse square-root bound for every admissible orbit. The constant is very small. Independent review is pending.

    python3 verify_kolmogorov.py | diff - kolmogorov-checks.txt

[Microscopic upper tail of the original recursion](microscopic-edge.md) gives the second-order maximum, the lattice sum for gaps of order Λ⁻² and a relative estimate up to the limiting density. It also gives an orbit convergence criterion. The optimizer's arithmetic remains unknown. Independent review is pending.

    python3 verify_microscopic_edge.py | diff - microscopic-edge-checks.txt

[Shrinking lower tail of the original recursion](shrinking-lower-tail.md) proves a uniform estimate on boxes for the two active phase offsets and the scale. For shrinking gaps much larger than Λ⁻¹ᐟ³ this yields the cubic tail with a relative error tending to zero. The block minimum has an upper bound of order Λ⁻¹ᐟ³ above the limiting endpoint. Sharpness is open. Independent review is pending.

    python3 verify_shrinking_lower_tail.py | diff - shrinking-lower-tail-checks.txt

[Finite lower edge of the original recursion](finite-lower-edge.md) proves a positive first-order lower bound for the minimum on a logarithmic block. It gives an interval test and a moving formula for the microscopic probability. The arithmetic criterion for approaching the bound forces gaps tending to infinity along any attaining subsequence. Existence remains open. Independent review is pending.

    python3 verify_finite_lower_edge.py | diff - finite-lower-edge-checks.txt

[Recurrence of microscopic lower events](lower-recurrence.md) proves that the scaled minimum gap exceeds every fixed threshold on arbitrarily long runs for each ratio. It gives explicit neighborhoods of zero upper Banach density and simultaneous results for matched scales. The general matched case remains conditional on the joint orbit. Independent review is pending.

    python3 verify_lower_recurrence.py | diff - lower-recurrence-checks.txt

[Typical block minimum under one phase translation](translated-minimum.md) proves uniform two-sided small-gap bounds and a log-free miss bound. Every fixed quantile is of order Λ⁻¹ᐟ², and the almost sure exponent for a single shift reused across blocks is −1/2. The unshifted orbit remains separate. Independent review is pending.

    python3 verify_translated_minimum.py | diff - translated-minimum-checks.txt

[Conditional lower tail under one phase translation](translated-tail.md) gives a weak second-moment bound for each prescribed box. As ε shrinks, the conditional distribution converges uniformly over boxes in probability exactly when Λε² tends to infinity, with a missing conditioning event counted as failure. This does not locate the zero shift. Independent review is pending.

    python3 verify_translated_tail.py | diff - translated-tail-checks.txt

[Variance of the translated lower tail](translated-variance.md) gives the full possible logarithmic term in the scaled variance with bounded additive error for Λε² ≥ 1. The strong variance estimate is equivalent to an arithmetic condition on the limiting velocity ratio. Neither specific ratio is classified by the finite checks. Independent review is pending.

    python3 verify_translated_variance.py | diff - translated-variance-checks.txt

[Finite part of the two-phase variance](averaged-variance.md) evaluates the constant left after the exceptional logarithm when Λε² tends to infinity. It gives a closed form at irrational slope, a harmonic finite part and lattice integral at rational slope, and enclosures covering both cases. The averaging over the first shift is essential to this proof. Independent review is pending.

    python3 verify_averaged_variance.py | diff - averaged-variance-checks.txt

[Critical covariance of the translated lower tail](critical-covariance.md) gives joint second moments down to positive critical scales, a finite formula for the continuum kernel and a rational Fresnel correction. For two independent translations the total mass converges in probability to its volume prediction exactly when Λε² tends to infinity. The proof of necessity uses a separate isolation argument at irrational slope. Independent review is pending.

    python3 verify_critical_covariance.py | diff - critical-covariance-checks.txt

[Critical covariance with one prescribed translation](prescribed-covariance.md) proves uniform agreement with the two-shift formula at irrational slope when Λε² stays in a compact positive range. It evaluates the reflected-pair correction at rational slope. The normalized mass under one uniform translation converges in probability to its volume prediction exactly when Λε² tends to infinity. Independent review is pending.

    python3 verify_prescribed_covariance.py | diff - prescribed-covariance-checks.txt

[One-shift covariance at growing scales](growing-covariance.md) proves convergence to the two-shift expansion for every fixed polynomial growth range in the inverse gap. It treats the reflected rational pairs using the cubic coefficient and gives the mean square criterion without an upper growth restriction. Independent review is pending.

    python3 verify_growing_covariance.py | diff - growing-covariance-checks.txt

[One-shift covariance beyond polynomial growth](superpolynomial-covariance.md) proves cancellation for log μ up to explicit superpolynomial ranges of order H log H with H = log(1/ε). A uniform analytic inverse and differencing with unequal shift tolerances allow the derivative order to grow. The two arithmetic cases have different sufficient ranges. Independent review is pending.

    python3 verify_superpolynomial_covariance.py | diff - superpolynomial-covariance-checks.txt

[One-shift covariance by Vinogradov mean values](vinogradov-covariance.md) gives a degree-uniform congruence proof and samples translated polynomial sums on short lattice intervals. Scaled one-shift and two-shift covariance agree up to o(1) for μ tending to infinity with log μ at most 0.1 H^(5/4)/(log H)^(1/4), H = log(1/ε). Independent review is pending.

    python3 verify_vinogradov_covariance.py | diff - vinogradov-covariance-checks.txt

[One-shift covariance by bilinear sums](bilinear-covariance.md) uses product shifts and a range of Taylor coefficients to prove scaled covariance agreement when μ tends to infinity and log μ = o(H^(3/2)), H = log(1/ε). Both slope cases and the bounded critical transition are included. Independent review is pending.

    python3 verify_bilinear_covariance.py | diff - bilinear-covariance-checks.txt

[Deterministic cube-root lower tail](cube-root-tail.md) gives the normalized mass for both translations prescribed at the cube-root scale, including zero shifts in the original recursion. The rational correction is nonnegative. On every prescribed block the minimum gap is o(Λ^(−1/3)) in the limit. Independent review is pending.

    python3 verify_cube_root_tail.py | diff - cube-root-tail-checks.txt

[A power improvement for the deterministic minimum gap](power-gap.md) proves a gap o(Λ^(−500/1499)) for the original recursion on each prescribed block. A primitive direction gives a nonnegative contribution for nonnegative smooth tests. For indicators the error here is o(1 + R^τ/d) when that direction is in the band. Independent review is pending.

    python3 verify_power_gap.py | diff - power-gap-checks.txt

[Sharp lower events below the cube-root scale](sharp-gap.md) gives an absolute O(R^(−1/400)) error for the sharp event probability after normalization by R³ for 0 ≤ τ ≤ 1/100, even with a growing primitive correction. The minimum gap is o(Λ^(−50/149)) on the prescribed progression. Independent review is pending.

    python3 verify_sharp_gap.py | diff - sharp-gap-checks.txt

[Dual sums for the deterministic minimum gap](dual-gap.md) transforms the threefold differences on noncentral lines and uses the nonzero fourth derivative of the dual phase. The sharp probability expansion has absolute error O(R^(−1/10000)) after normalization for 0 ≤ τ ≤ 1/54. The minimum gap is o(Λ^(−27/80)). Independent review is pending.

    python3 verify_dual_gap.py | diff - dual-gap-checks.txt

[Exceptional fixed translations of the sharp lower tail](exceptional-translations.md) classifies uniform convergence for irrational slope, determines the Hausdorff dimensions of exact positive growth levels and proves the original lower limit for both arithmetic types. It treats the critical approximation exponent and zero-growth failures separately. Independent review is pending.

    python3 verify_exceptional_translations.py | diff - exceptional-translations-checks.txt

[Hausdorff measures of exceptional translations](translation-gauges.md) gives local zero-infinity laws for positive and infinite normalized excess by continued fraction sums. Infinite measure persists at the exact growth exponent and under countably many simultaneous prescriptions. Examples distinguish critical and iterated logarithmic gauges. Independent review is pending.

    python3 verify_translation_gauges.py | diff - translation-gauges-checks.txt

[Finite positive excess for fixed translations](finite-excess.md) proves the local gauge law for a finite, strictly positive limsup, including when unbounded excess also has infinite measure. It permits countably many prescribed first shift sequences and all positive thresholds with the same second shift. Independent review is pending.

    python3 verify_finite_excess.py | diff - finite-excess-checks.txt

[Exact positive heights of the normalized excess](exact-excess.md) gives a local measure criterion through the endpoint height under a lower bound on the approximation parameter, or almost surely for independent uniform first translations. Every prescription admits uncountable attainment below and at a positive finite endpoint. Independent review is pending.

    python3 verify_exact_excess.py | diff - exact-excess-checks.txt

[Worst-case gauge law for exact heights](worst-heights.md) proves a necessary and sufficient series condition for infinite local gauge measure under every prescribed first sequence. Alternating placements attain the matching upper cover and give the minimum dimension at each fixed positive height. Independent review is pending.

    python3 verify_worst_heights.py | diff - worst-heights-checks.txt

[Simultaneous height spectrum for one translation sequence](height-spectrum.md) gives a necessary and sufficient divergence condition for unbounded heights with infinite local gauge measure. For each first sequence a relatively closed set of such heights occupies a positive fraction of every multiplicative range [H,KH] for a fixed K. Independent review is pending.

    python3 verify_height_spectrum.py | diff - height-spectrum-checks.txt

[A universal ratio bound for suppressed heights](height-gaps.md) proves that under divergence at every positive cutoff, two heights suppressed by one sequence have ratio strictly below sqrt(1 + r²/(1 − r)). In particular all sufficiently small and sufficiently large heights survive. Independent review is pending.

    python3 verify_height_gaps.py | diff - height-gaps-checks.txt

[Sharp order of suppressed interval widths](interval-width.md) bounds the logarithmic width of an entire suppressed interval by a constant times p under divergence at every cutoff. A matching construction assumes summability at half the chosen central height. The numerical certificates concern the scalar inequality on one geometric progression. Independent review is pending.

    python3 verify_interval_width.py | diff - interval-width-checks.txt

[Exact supremum of suppressed interval widths](phase-capacity.md) proves that for sufficiently small p under both arithmetic tests, the maximum normalized width equals the minimum scalar root over phases of divergent weight. One sequence attains the open interval and both endpoints survive for every attaining sequence. The smallness threshold is existential. Independent review is pending.

    python3 verify_phase_capacity.py | diff - phase-capacity-checks.txt

[Rigidity outside a maximal suppressed interval](gap-rigidity.md) proves that for every sequence attaining the maximal open interval under the hypotheses of the preceding paper, all other positive heights have infinite local gauge measure. It also gives total variation and lower density estimates at a divergent phase. Independent review is pending.

    python3 verify_gap_rigidity.py | diff - gap-rigidity-checks.txt

[Global stability of near-maximal suppressed intervals](gap-stability.md) bounds the outer logarithmic measure of all additional suppressed heights by a constant times the scalar slack. Under both arithmetic tests and for sufficiently small p, the supremum over sequences suppressing the given interval has matching order. Independent review is pending.

    python3 verify_gap_stability.py | diff - gap-stability-checks.txt

[Stability rates for arbitrary compact phase sets](stability-rates.md) gives the possible cluster sets of the exponent of maximum extra suppression under the assumptions of the preceding paper for sufficiently small p. They are the singleton {1/2} and the intervals [a,1] with 1/2 ≤ a ≤ 1. The arithmetic realizations are conditional. Independent review is pending.

    python3 verify_stability_rates.py | diff - stability-rates-checks.txt

[Minimum width over all phases](phase-minimum.md) identifies a unique minimizing phase for sufficiently small p. The least guaranteed normalized widths across all admissible spacings have leading terms between 2.1526271344 and 2.1526271345 for base two and between 1.4128253936 and 1.4128253937 for base four. The correction is strictly negative. Independent review is pending.

    python3 verify_phase_minimum.py | diff - phase-minimum-checks.txt

[Maximum width over all phases](phase-maximum.md) proves that the largest normalized width occurs at the smallest admissible spacing for sufficiently small p. The leading maxima are in (2.21164089273, 2.21164089274) for base two and (1.58360685388, 1.58360685389) for base four. The expansion includes the moving spacing and the base-four tie. Independent review is pending.

    python3 verify_phase_maximum.py | diff - phase-maximum-checks.txt

[Switching of the maximizing phase in base two](phase-switches.md) proves that every fixed nondegenerate central rectangle has infinitely many exceptional exponents tending to zero with multiple global maximizing phases. It bounds their separation and confines all exceptional exponents to exponentially short intervals. Independent review is pending.

    python3 verify_phase_switches.py | diff - phase-switches-checks.txt

[Generic law of the base-two switches](switch-law.md) proves that outside an aspect set of Hausdorff dimension zero, every sufficiently large index gives exactly one exceptional exponent with exactly two maximizing phases. It determines their asymptotic separation and the shift from the zero of the slope. Independent review is pending.

    python3 verify_switch_law.py | diff - switch-law-checks.txt

[Coincident breakpoints and the switch constant](coincident-switches.md) gives a specific rectangle where the leading gap on a density-one set of indices is about 82.2 percent of the generic prediction. It proves exact multiplicities on those indices and certifies the ratio by rational bounds. Independent review is pending.

    python3 verify_coincident_switches.py | diff - coincident-switches-checks.txt

[Sparse exclusions for every rectangle](sparse-switches.md) bounds the number of indices outside the sharp base-two switch theorem by a constant per doubling for every fixed finite aspect. It treats the square and the coincident aspect, and shows that every noncoincident rational breakpoint ratio passes its test eventually. Independent review is pending.

    python3 verify_sparse_switches.py | diff - sparse-switches-checks.txt

[Resonant switches and a second gap limit](resonant-switches.md) proves that the normalized diameter of the maximizing phase set has subsequential limits 1 and 27/16 at every aspect in a dense set of Hausdorff dimension zero above the coincident aspect. The proof does not require exact multiplicity at the new switches. Independent review is pending.

    python3 verify_resonant_switches.py | diff - resonant-switches-checks.txt

[Full spectrum of phase diameters](diameter-spectrum.md) proves a sharp limiting upper bound of 27/16 for every fixed finite rectangle. Each aspect in a dense set of Hausdorff dimension zero above the coincident aspect realizes the entire interval from zero to 27/16 as subsequential limits. Independent review is pending.

    python3 verify_diameter_spectrum.py | diff - diameter-spectrum-checks.txt

[Logarithmic Hausdorff measure of full-spectrum aspects](log-spectrum.md) proves that in every open interval above the coincident aspect the full-spectrum set has infinite logarithmic Hausdorff measure for positive exponents through two, including the endpoint, and zero measure above two. Independent review is pending.

    python3 verify_log_spectrum.py | diff - log-spectrum-checks.txt

[A gauge test for full-spectrum aspects](spectrum-gauges.md) gives a series criterion for zero or infinite Hausdorff measure above the coincident aspect. It treats critical iterated logarithms and derives the modified test for gauges lacking the ratio condition. Independent review is pending.

    python3 verify_spectrum_gauges.py | diff - spectrum-gauges-checks.txt

[Full spectrum with two lower thresholds](two-thresholds.md) extends the full diameter spectrum and the Hausdorff gauge test to every open interval of aspects greater than one. It does not settle the spectrum of the square or the coincident aspect individually. Independent review is pending.

    python3 verify_two_thresholds.py | diff - two-thresholds-checks.txt

[Sharp limsup at the coincident aspect](coincident-limsup.md) proves the coincident rectangle is the unique finite aspect with a limiting upper phase diameter below 27/16. Its normalized limsup is between 1.387204086059 and 1.387204086060. Independent review is pending.

    python3 verify_coincident_limsup.py | diff - coincident-limsup-checks.txt

[Positive gap profiles at exceptional exponents](gap-profiles.md) derives the two limiting maximizing positions at every positive limiting diameter after fixing the scaled breakpoint data. It gives a necessary and sufficient condition for an exceptional sequence to attain the largest gap. Independent review is pending.

    python3 verify_gap_profiles.py | diff - gap-profiles-checks.txt

[Adaptive scaling of collapsing phase gaps](adaptive-gaps.md) gives a curvature normalization using the greatest maximizing position. On this scale coalescence occurs exactly at the limiting boundary 9/16. It proves a relative gap estimate away from that boundary. Independent review is pending.

    python3 verify_adaptive_gaps.py | diff - adaptive-gaps-checks.txt

[The moving inflection and fine phase gap](moving-inflection.md) proves eventual multiplicity two and a relative gap formula at the adaptive inflection when higher levels stay separated. It allows multiple close lower contacts. Independent review is pending.

    python3 verify_moving_inflection.py | diff - moving-inflection-checks.txt

[Three maximizing phases near the inflection](triple-inflection.md) bounds the eventual count by three at the adaptive inflection without higher-level separation, and describes the two possible degeneracies of a prospective triple. Sharpness is proved for the cubic model. Realization by the mesh remains open. Independent review is pending.

    python3 verify_triple_inflection.py | diff - triple-inflection-checks.txt

[Global phase multiplicity and nested scales](global-multiplicity.md) bounds the number of maximizing phases by four for all sufficiently small exponents at fixed aspect, and by three for the square and aspects at or above coincidence. A prospective four-way tie has three forced gap scales. Mesh realization remains open. Independent review is pending.

    python3 verify_global_multiplicity.py | diff - global-multiplicity-checks.txt

[Sharp multiplicity for independently placed contacts](nested-ties.md) proves that for each fixed k, all sufficiently large prescribed weights admit a unique tuning with k+2 nondegenerate global maxima in the free fractional model. It gives an analytic rescaling and a nonsingular system of value differences. Realization on the original mesh remains open. Independent review is pending.

    python3 verify_nested_ties.py | diff - nested-ties-checks.txt

[Uniform threshold for all contact counts](uniform-ties.md) proves a unique full tie for every finite number of independent contacts with weights at least 128, with contraction factor at most 1/32. The checker includes a certified 128-contact example. The result concerns the free model. Independent review is pending.

    python3 verify_uniform_ties.py | diff - uniform-ties-checks.txt
    python3 verify_uniform_ties.py --csv uniform-ties.csv

[Countably many tied maxima and endpoint regularity](infinite-ties.md) extends the independent contact model to arbitrary infinite sequences of weights at least 128. It proves existence and uniqueness, gives finite approximation errors and characterizes Hölder continuity at the accumulation point. Independent review is pending.

    python3 verify_infinite_ties.py | diff - infinite-ties-checks.txt
    python3 verify_infinite_ties.py --csv infinite-ties.csv

[Endpoint profiles and the shift suspension](endpoint-profiles.md) classifies all endpoint magnifications for bounded weights in the infinite independent model. The derivative recovers the full indexed sequence and phase, including repeated weights. The checker certifies periodic examples by bounding the infinite past. Independent review is pending.

    python3 verify_endpoint_profiles.py | diff - endpoint-profiles-checks.txt

[Logarithmic laws of endpoint profiles](profile-laws.md) classifies logarithmic sampling limits for bounded independent weights. Every nonempty compact connected family of invariant laws occurs for some sequence with the full bilateral limit set. The checks certify the unequal time fractions in a two-symbol example. Independent review is pending.

    python3 verify_profile_laws.py | diff - profile-laws-checks.txt

[Joint realization of endpoint profiles and sampling laws](joint-profile-limits.md) characterizes possible pairs of point limit sets and sampling limits by internal chain transitivity and a connected family of invariant laws. It distinguishes profiles missed by every invariant law from sets that cannot occur. The result is for the bounded independent model. Independent review is pending.

    python3 verify_joint_profile_limits.py | diff - joint-profile-limits-checks.txt

[Dimensions of joint realization sets](realization-dimensions.md) gives exact Hausdorff, packing and box dimensions for ambient sequences realizing a joint prescription on a finite alphabet. One compact subset attains both entropy bounds. These are dimensions in the common-prefix metric on weights. Independent review is pending.

    python3 verify_realization_dimensions.py | diff - realization-dimensions-checks.txt

[Dimensions in the endpoint scale metric](scale-dimensions.md) measures weight sequences by the actual scales of the independent contact model. It proves the pressure formula, uniform ball bounds and extremal entropy to mean roof ratios for joint prescriptions. The checker certifies two unequal-weight examples and a partition with different stopping lengths. Independent review is pending.

    python3 verify_scale_dimensions.py | diff - scale-dimensions-checks.txt
