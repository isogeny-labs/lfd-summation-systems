# Power savings for sharp energy sums

Fix h≥2, a modulus m≥1 and X>0. Let N=2^n and
use the [dyadic profile](energy_profile.md). There is a number
0<η<β depending only on h,m such that, uniformly in 0≤x≤X
and all residues r modulo m,

    N^(−β) Σ_{1≤k≤Nx, k≡r mod m} |μ̂(k)|²
        = H(x)/m + O_X(N^(−η)).

The same saving holds in the [compensated formula](energy_profile.md)
after normalization by N^(β+2α−1). For h=2 and m=1 we may
take η=1/6400. We make no claim of optimality or of a saving
uniform in growing moduli. The proof uses the sharp Dirichlet
kernel directly.

## An exponential estimate for the quadratic row process

Use |z|=√R(z) on rows and the corresponding exterior and operator
norms. For an orthonormal pair u,v, Cauchy–Schwarz gives

    λ₂^(−l) Σ_{|w|=l} |u A_w ∧ v A_w| ≤ 1.

This bound multiplies under concatenation after taking the supremum
over pairs. Indeed any simple bivector is a scalar multiple of an
orthonormal wedge. Equality for one pair requires every image pair
to be orthogonal, with matching lengths. If no length had strict
supremum below one, a sequence of maximizing pairs at increasing
lengths would have a limit attaining equality at every fixed
length, since further summation cannot increase the normalized
quantity. That contradicts [common contraction on rows](period.md).
Hence the supremum decays exponentially. Bounding the operator
norm by the sum over a fixed orthonormal wedge basis yields

    λ₂^(−l) Σ_{|w|=l} ‖∧² A_w‖ ≤ C θ₁^l,     θ₁<1.

For a Lipschitz projective function f use the degree-two lift
J(z)=R(z)f([z]), J(0)=0. The [lift estimate](energy_profile.md)
bounds its difference at u,v by C ‖f‖_Lip (|u|+|v|)|u−v|,
where the norm includes the supremum. For each A_w take the
leading singular component A* of rank one. On unit rows replacing
J(z A_w) by J(z A*) costs at most

    C ‖f‖_Lip s₁(A_w)s₂(A_w) = C ‖f‖_Lip ‖∧² A_w‖.

Indeed the error matrix has norm s₂. The replacement is quadratic
in z since all nonzero images lie on one projective point.
Consequently (K')^l f is within C θ₁^l ‖f‖_Lip of a quadratic
restricted to the unit sphere, with uniformly bounded supremum
for ‖f‖_Lip≤1.

This finite-dimensional space is invariant under K'. On it the
powers converge to stationary integration by [quadratic mixing](energy_profile.md).
The convergence is exponential since on the centered subspace
some power has norm below one by finite dimensionality. Apply
the remaining iterations to the quadratic approximation at the
halfway point. The sup norm contraction and stationarity control
both approximation errors. Thus for some θ₂<1,

    ‖(K')^p f − σ₂(f)‖_∞ ≤ C θ₂^p ‖f‖_Lip.

For any Lipschitz test G of prefix endpoint y_v and terminal
state z_v, the error in replacing their length-p joint law
under π'_b by π'_b×σ₂ is therefore at most

    C ‖G‖_Lip (2^(−j)+θ₂^(p−j)),     0≤j≤p.

Freeze the endpoint at its first j digits in both laws and
condition on these digits.

## Quantified localization for the unrestricted sum

Keep b=ℓ_1, g(y)=log₂(1+y), w(y)=(1+y)^(−α) and B=D²/R.
Set e(t)=exp(2πit). The normalized kernel

    P_(N,x)(t)=N^(−1) Σ_{1≤k≤Nx} e(−kt)

has modulus bounded by C_X min(1,1/(N dist(t,ℤ))) by geometric
summation. In the pair integral with t=g(u)−g(v) there is an
additional factor ρ^(−n). The remaining measure on each coordinate
is D(b)w dπ_b. For 0≤l≤n the pair mass at distance ≤2^(−l)
is O(ρ^l), by the bi-Lipschitz circle map and Cauchy–Schwarz
on boundedly many depth-l bin displacements.

Choose integers 2≤L<n, p=n−L and s=⌊L/2⌋. Keep only pairs
in the same depth-p bin. At distances above 2^(s−n), summing
over shells 2^(−l−1)<dist≤2^(−l) gives an absolute normalized
bound

    C_X Σ_{l=0}^{n−s−1} (2ρ)^(l−n) = O_X(2^(−βs)).

At the other distances the cyclic depth-n displacement is
O(2^s). Pairs crossing a depth-p boundary, including the seam,
must have both bins among the first or last O(2^s) bins in
their own blocks. Their total quadratic path probability on
either side is O(θ^(L−s)) for θ the largest quadratic digit
probability, since L−s−O(1) suffix bits are prescribed.
By the [squared mass comparison](energy.md), Cauchy–Schwarz
and the kernel bound C_X/(1+|displacement|), the discarded
part here costs O_X((1+s)θ^(L−s)). These estimates hold
uniformly in n>L.

For the retained pairs, the [fixed-block formula](energy_profile.md)
now uses

    G_(L,x)(y,z) = w(y)² B(z) ∫₀ˣ |π̂_z(2^L g'(y)t)|² dt,
    T_L(x) = R(b) ρ^(−L) ∫ G_(L,x) dπ'_b dσ₂.

We record the errors. On |t|≤C 2^L the difference between
P_(N,x)(t/N) and ∫₀ˣ e(−ut) du is O_X((1+|t|)/N) by Riemann
sums, including the fractional cutoff. Both functions have
bounded Lipschitz constants in t uniformly on this x range.
In a depth-p bin the scaled phase differs from its linearization
by O(2^(L−p)), and the weight product differs from its value
at the left endpoint by O(2^(−p)). The function G_(L,x) has
Lipschitz norm O_X(2^L) since B is Lipschitz on unit rows,
π̂_z is Lipschitz in frequency, and [the row estimate](period.md)
controls variation in z uniformly in frequency. Changing from
the D-unit to the R-unit projective metric costs a fixed factor
by norm equivalence and Lipschitz normalization.

The normalized sum of unweighted block mass squares is O(ρ^(−L)).
Combining with the joint convergence estimate, the absolute
difference between the normalized unrestricted sum and T_L(x)
is bounded by a constant depending on X,h times

    2^(−βs) + (1+s) θ^(L−s)
    + ρ^(−L) [ 2^(L−p) + 2^L/N + 2^L (2^(−j)+θ₂^(p−j)) ].   (1)

First let n grow at fixed L, j=⌊p/2⌋. The [known limit](energy_profile.md)
shows that the first two terms alone bound |T_L(x)−H(x)| up
to a constant. Next take L=⌊c n⌋ with sufficiently small fixed
c>0. Since ρ^(−L)≤2^L and θ,θ₂<1, all terms in (1) now
decay exponentially in n. This establishes the unrestricted
power saving without introducing a smoothing parameter.

## Rational rotations and fixed progressions

For fixed irrational a>0 let A_l be the supremum over starting
rows z,z' and real t of

    Σ_{I∩(aJ+t)≠∅} √(π'_z(I) π'_(z')(J)),

where I,J are closed depth-l bins. Degrees on both sides are
bounded in terms of a. Prefix conditioning gives
A_(l+k)≤A_l A_k, since only the intercept changes within
matching bins.

Here A_l tends to zero. By [stationary domination](energy_period.md)
we may use κ₂ for both masses up to constants. The law κ₂
and its image under any such irrational affine map are mutually
singular by the [quadratic singularity argument](energy.md)
and domination by a finite sum of basis laws. If the sums did
not vanish uniformly, pass to a subsequence of intercepts tending
to some t in [−a,1]. Choose disjoint compact cores of the two
limiting measures missing probability at most ε each. No fine
matching bins can both meet their corresponding cores in the
limiting coordinates. Their diameters and the change in intercept
tend to zero. Splitting by the missed core and using the degree
bounds and Cauchy–Schwarz gives O_a(√ε), a contradiction.
Thus A_l≤C_a θ_a^l with θ_a<1.

Fix a nonintegral rational angle τ in (0,1). The condition

    dist(g(u)−g(v)−τ,ℤ) ≤ 2^(−l)

requires |u−av−(a−1)|≤C 2^(−l) for one of finitely many
a=2^(τ+j), |j|≤3, all irrational. This follows by exponentiating
on a bounded interval. The bin pairs meeting each strip are
covered by boundedly many exact affine graphs at intercepts
a−1+k 2^(−l) with bounded integer k, because the range of
u−av on a bin pair has length (1+a)2^(−l). The squared mass
comparison bounds this rotated pair mass by C_τ ρ^l θ_τ^l,
where θ_τ<1 is the maximum of the finitely many rates.

Modulating the sum by e(kτ) shifts the sharp kernel by τ.
Summing over distance shells as before and including the inner
ball of radius 1/N now bounds its normalized magnitude by

    C_(X,τ) Σ_{l=0}^n 2^(−β(n−l)) θ_τ^l
       ≤ C_(X,τ) (n+1) max(2^(−β),θ_τ)^n.

The finite Fourier projection on residues uses only τ=j/m
for 1≤j<m besides the unrestricted term. This proves the stated
estimate with some positive η<β.

## Compensated harmonics

With a=2α−1>0 the gamma factor and Stirling give the compensated
energy at k as C_α k^a |μ̂(k)|² times 1+O(1/k), with C_α as
in [the profile theorem](energy_profile.md). Integrating t^a
by parts on [0,x] transfers the uniform distribution-function
error with at most a constant depending on X,h. The relative
Stirling remainder costs O_X(N^(−min(a,1))) after normalization
by the total energy bound, since
sup_{1≤k≤NX} (k/N)^a/k has that order. Here a≥1 for h≥2
by the [endpoint bound](endpoint.md), so the same η works.

## Explicit unrestricted example

For h=2 the unnormalized quadratic transfer has eigenvalues
1+√17, 1−√17 and 4. Eigenforms are
2(x²+y²)+(5∓√17)xy and x²−y² respectively. Both generators
have determinant −2. Thus θ₁=4/λ₂<4/5 works for the exterior
estimate and the centered quadratics contract at the same rate
up to a constant. Splitting at half time permits θ₂=9/10
since 4/5<(9/10)². In the R metric the largest squared singular
value of A_i/√λ₂ is at most one by transfer, so the smaller
is at least 4/λ₂²>1/8. Each sibling probability is then below
7/8 and we may bound θ by 7/8.

The [polynomial bound](endpoint.md) gives λ^10≤107216 and
λ₂>128/25, hence β>1/100 by integer powers. Take L=⌊n/32⌋.
In (1), s=n/64+O(1), so the first term is O(N^(−1/6400)).
The boundary term is smaller since (8/7)^10>2. For the joint
error the loss is at most 2^(2L) and p−j≥31n/64.
As (10/9)^7>2, the net exponent is at least
31/(64·7)−1/16=3/448. The endpoint freezing and phase errors
are smaller still. This proves the explicit saving. The example
concerns m=1 only and supplies no explicit constant in the O bound.

Run `node check_energy_rate.cjs`. It verifies the three
eigenforms at three determining points, the two determinants,
the radical bounds, the absolute coefficient sum at depth ten
and the exact integer power inequality for β. This certifies
the finite inputs to (1), without numerically extrapolating
the convergence rate.
