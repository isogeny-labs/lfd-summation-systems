# Weighted limits on each parity

Keep the [fixed field](slope_loss.md) and [binary partition notation](sharp_rate.md).
Let p_d(j) be the probability of slope loss j for a uniform monic pivot
of degree d over F_Q, p its limit and b_n=[x^n]1/P(x). For real W set

    D_d(W) = Σ_{j≥0} W^j |p(j) − p_d(j)|,    M = floor(d/2).

**Theorem.** For each fixed odd prime power Q and 1<W<Q,

    (Q/W)^(d/2) D_d(W) / b_M  →  C_ε(W)
    C_ε(W) = Σ_{δ≡ε mod 2} W^(−δ/2) |A_δ| ∈ (0,∞)

as d tends to infinity through parity ε. The coefficients A_δ are
the same as in the [unweighted proof](sharp_rate.md). At W=1 the
displayed normalization diverges to infinity on both parities.
At W≥Q even D_d(W) is infinite by the lower bound from zero roots
in the [limiting distribution](slope_loss.md). There is no factor
one half in D_d.

## A larger domain for the analytic remainder

Write H(w/√Q,u)=E(w,u) P(w²)/P(uw²) near zero. We need E on
disks |w|≤α, |u|≤β with 1/√Q<α<1 and β slightly larger than α^(−2).
This assertion concerns E alone, without evaluating either infinite
product across its natural boundary.

Set r=α/√Q. In the quadratic removal proof it suffices that

    rβ<1,    Q r³ β²<1,    √Q r² β<1.

Indeed a local choice of size n≥1 contributes a power of u at
most m(n−1). The absolute sum of terms of size at least three
in the m-th local series on this disk is therefore bounded by

    β^(−m) O_Q(m³(rβ)^(3m)).

The denominator reciprocal is 1+O_Q(m r^m), and the local
quadratic difference is O_Q(m²(r²β)^m). Multiplication by the
reciprocal and expansion of the logarithm for large m thus leave
a remainder O_Q(m³(r³β²)^m). Multiplying by N_m≤Q^m/m and
correcting the leading approximation to N_m give summable errors
by the last two inequalities. The first handles every finite
local factor and the zero component. At β=α^(−2) all inequalities
are strict. This extends the same E by agreement near zero.

## Summing the signed diagonals

Let f_(a,l)=[w^a u^l] E(w,u)P(w²), with negative indices zero.
Extend the signed terms by zero where j=(d−δ)/2 is not a nonnegative
integer. Otherwise

    X_d(δ) = Q^(d/2) (p(j)−p_d(j)) / b_M
           = Σ_{r≥1} Q^(−r/2) Σ_{l=0}^j
               (b_(j−l)/b_M) f_(δ+r+2l,l).

This is the [telescoping identity](sharp_rate.md). For fixed δ of
the chosen parity X_d(δ) tends to A_δ by the ratio limit for b.
The weighted summand is exactly W^(−δ/2)|X_d(δ)|. We prove a
summable bound independent of d.

* If δ≥0 then j≤M. Monotonicity and the earlier polynomial bound
  on f give |X_d(δ)|≤C(1+δ)^(h−1).
* For δ<0 take 1/√Q<α<1/√W with β>α^(−2) as above. Cauchy
  gives |f_(a,l)|≤C α^(−a) β^(−l). For any 1<c<1/(Wα²) the
  ratio limit and monotonicity give b_(j−l)/b_M≤C_c c^ceil(|δ|/2).
  Summing the two geometric series with ratios 1/(√Q α) and
  1/(α²β) bounds the weighted term by C'(α√(cW))^|δ|.

Dominated convergence proves the formula, locally uniformly for
1<W<Q. To see positivity recall the Laurent identity on an annulus
just inside the unit circle

    Σ_δ A_δ w^δ = P(w²) S(w),    S(w)=E(w,w^(−2))/(√Q w−1).

After dividing by the common even factor, the two values at ±1
are 1/(√Q−1) and −1/(√Q+1). They are neither equal nor opposite,
so both parity series are nonzero. The exact rescaling above lets
us use these two continuations without continuing P outside its disk.

## Why the lower endpoint fails

Each parity part of S is nonzero near 1. Choose ξ=exp(2πi/(3·2^k))
there for sufficiently large k. Along w=tξ as t increases to 1,
all sufficiently late dyadic powers of ξ² are primitive cube roots.
The corresponding factors of P(w²) have modulus at least one
and each tends to √3 before raising to h. The finite initial
factors have nonzero limits. Hence both parity series are unbounded
along this radius. Their negative-index parts converge absolutely
even on the circle by the exponential bound above. The absolute
positive-index sums must diverge for each parity. Fatou's lemma
applied to |X_d(δ)| proves the asserted divergence at W=1.

## Exact finite tests

Run `node check_weighted.cjs`. For t=a/b=√(Q/W) rational the test
computes H(tx/Q,Wy)P(yx²) with integer denominators cleared. It
compares the scaled telescoping sum against the degree-32 law minus
each earlier law at every loss j from 0 to 32. Six fields and three
weights per field give 19,008 signed comparisons and 576 absolute
sums. These identities concern finite differences only. They give
no numerical certificate for the infinite parity constants.
