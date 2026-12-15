# When is the periodic factor constant?

Use the [dyadic limit theorem](multiplier.md), with h a positive
integer, λ=λ_h and α=log₂ λ. Write B for the infinite binary product,
and set

    F(y) = 2^(αy) L_h(2^y).

**Theorem.** For h=1, F is identically one. For h>1, F has infinitely
many nonzero Fourier coefficients. Its representing measure on the
positive half-line is non-atomic, positive on every open interval
and carried by a set of Hausdorff dimension strictly below one.

For the two [parity constants](weighted.md), h=2^(v₂(Q²−1)−3).
Thus the factor is constant precisely for Q equal to 3 or 5 modulo 8.
The [partition correction](secondary.md) is a separate effect.

## The coefficient measure

Use the normalization N(1)=1 of the norm transfer theorem. For
a row functional ℓ on real polynomials of degree below h define

    D(ℓ) = lim_{k→∞} λ^(−k) Σ_{|v|=k} |ℓ A_v 1|.

The transfer theorem applied to p ↦ |ℓp| gives existence and the
limit D(ℓ)N(p) with 1 replaced by p. This defines a seminorm and

    D(ℓ A_0)+D(ℓ A_1) = λ D(ℓ).

For nonzero ℓ, the sum of the first h transfer iterates of |ℓp|
(starting at iterate zero) is positive on the unit sphere by the
short-word spanning argument of [the endpoint proof](endpoint.md).
It therefore dominates a positive multiple of N. Taking the limit
shows D(ℓ)>0.

Let ℓ_i(p)=[z^i]pB(z) for i≥0. Then ℓ_0 is evaluation at zero,
ℓ_(2i+b)=ℓ_i A_b, and all these rows are nonzero by invertibility.
On each unit interval [i,i+1), assign the subinterval with initial
binary digits v of length m the mass

    λ^(−m) D(ℓ_i A_v).

Here the matrices are multiplied in digit order, most significant
first. Splitting is consistent by the norm identity. Indeed these
are the cylinder limits of

    ν_k = λ^(−k) Σ_{n≥0} |[z^n]B| δ_(n/2^k)

because the remaining k−m low digits run through all words of
length k−m. Conditional probabilities are

    p_b(ℓ) = D(ℓ A_b)/(λD(ℓ)),    b=0,1.

They lie in [η,1−η] for a fixed η>0 by compactness and invertibility.
The binary path measures therefore have no atoms, including at
double expansions, and assign positive mass to every cylinder.
They define a locally finite measure ν. Continuous test functions
of compact support can be uniformly approximated by dyadic steps,
giving vague convergence. For x>0 the integral of exp(−xt) over
t≥R against ν_k is bounded by exp(−xR/2) times its Laplace
transform at x/2, uniformly bounded by the dyadic theorem. Hence

    L_h(x) = ∫ exp(−xt) dν(t),    ν(2E)=λ ν(E).

The scaling follows from ν_(k+1)(E)=ν_k(2E)/λ by passing to
the vague limit against continuous compactly supported tests. For h=1 all coefficients of B
have absolute value one and ν is Lebesgue measure.

## No uniform starting state for h>1

Put M_b=2 A_b/λ. A nonzero row ℓ giving uniform conditional mass
to all finite words would satisfy D(ℓ M_v)=D(ℓ) for every word v.
The orbit spans the dual space by irreducibility. Choose a basis
from it. Its images under every word are bounded, so all matrices
M_v are uniformly bounded. They are also bounded away from zero
by the starting row identity.

The compact semigroup closure of these matrices then contains a
rank-one matrix R=uφ. Indeed the [projective proof](multiplier.md)
gave a rank-one limit of scalar multiples of words. The upper and
lower bounds let us pass to a subsequence where the scalars relative
to M_v have a nonzero finite limit. Powers of R M_v stay bounded
and away from zero, so |φ M_v u|=1 for every v. Choose h independent
rows φ M_w. Each takes only the values ±1 on the column orbit of u.
That orbit is finite and spans the space. Invertible generators
permute it, so the matrix semigroup is finite, contradicting the
singular rank-one limit for h>1.

## Dimension drop

Normalize a starting row by D(ℓ)=1 and write π_ℓ(v) for its
conditional word probability. The sets of rows giving uniform
probabilities through level m are compact and nested. By the
preceding contradiction some finite level m has no such row.
Strict Cauchy–Schwarz and compactness give

    θ = max_ℓ Σ_{|v|=m} √(π_ℓ(v) 2^(−m)) < 1.

Condition on successive blocks of m digits. The analogous sum at
level mn is at most θ^n. Choose s<1 sufficiently close to one
that θ 2^((1−s)m/2)<1. The probability of words with mass below
2^(−smn) is at most θ^n 2^((1−s)mn/2), summable in n. Almost
every path eventually lies in the remaining intervals. At each
level there are at most 2^(smn) of them. Covering the sets with
a common starting level proves a Hausdorff dimension bound s.
The bound applies to every starting row and every unit interval,
and a countable union gives the claim for ν.

## Fourier consequences

Push t^(−α) dν(t) on [1,2) to the circle by log₂ t and call the
result μ. For Fourier convention exp(−2πiky), put τ=2πk/log 2.
Splitting the Laplace integral into dyadic copies of [1,2) gives

    F̂(k) = Γ(α−iτ) μ̂(−k) / log 2.

Indeed the copies translate the integration variable y through all
of the real line. Substituting s=t 2^y gives the gamma integral,
absolutely convergent since α>0. For h>1, μ is a nonzero singular
measure by the dimension bound and the Lipschitz change of variable.
It cannot have finite Fourier support, since that would give a
trigonometric polynomial density by uniqueness. Gamma has no zeros,
so F has infinitely many harmonics. In fact

    limsup_{k→∞} |F̂(k)|^(1/k) = exp(−π²/log 2).

The corresponding root limsup for μ is one by boundedness and
singularity, since exponential decay would imply a continuous
density. Apply Stirling's formula to the gamma factor. This alone
does not decide the smallest period.

## Reproduction

Run `node check_cylinders.cjs` here. It compares 1,755 functional
entries and 2,835 cylinder masses with direct polynomial products.
As a separate finite obstruction it verifies

    spectral radius(A_0) > r > √(spectral radius(A_0 A_1))

for h=2,4,8,16 using r=3/2,5,41,3281 respectively. Add
`--extended` for h=32, r=21523361. A uniform row would force
spectral radius one for every normalized word by the bounds on
its powers, contradicting this strict separation.

The test uses Newton identities and a sign change of the first
characteristic polynomial. For the second, scale its argument by
r² and let a,b be the leading and constant coefficients. Given
|a|>|b|, replace p by (ap−b p*)/x, where p* reverses coefficients.
A unit-circle root would survive the step. Conversely, if the
new polynomial has all roots inside the circle, the original has
no boundary root, and Rouché's theorem applied to ap−b p* puts
all original roots inside too. Induct from the constant case.
These finite checks supplement the argument for arbitrary h.
