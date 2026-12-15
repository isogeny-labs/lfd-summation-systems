# Slope loss at fixed field size

Choose a monic degree-d pivot uniformly over F_Q with Q an odd
prime power. Let R be its [eventual affine price slope](laws.md) and
L=d−R. This random variable is independent of the allowed start s.

**Theorem.** As d increases, L converges in total variation to a
distribution p on the nonnegative integers. For every 1≤W<Q,

    limsup_d (Σ_j W^j |Pr_d(L=j)−p_j|)^(1/d) ≤ √(W/Q).

The limit has positive mass at zero and
lim_{j→∞} p_j^(1/j)=1/Q. This is a fixed-field result, complementing
[fixed-degree interpolation](field_polynomials.md).

## An exact Euler product

Write y_n=2^v₂(Q^n−1). The number N_m of degree-m orbits of
odd-order elements, including 1, is determined by

    m N_m = (Q^m−1)/y_m − Σ_{j|m, j<m} j N_j.

As in [the tree argument](histogram.md), for each orbit choose
one representative and a multiset of dyadic labels invariant under
the return map ζ ↦ ζ^(Q^m). Its cycle lengths t are powers of two.
Their counts B_(m,t) satisfy

    B_(m,1)=y_m,     t B_(m,t)=y_(mt)−y_(mt/2) for t≥2.

Indeed the fixed labels of the t-th iterate are exactly the y_(mt)
dyadic roots in the extension. For other t use zero cycles.

For h≥0 let

    C_(m,h)(x) = ∏_t (1+x^t+...+x^(ht))^B_(m,t),    C_(m,−1)=0.

The coefficient of x^n in C_(m,h)−C_(m,h−1) counts size-n multisets
of maximum multiplicity h. Their degree is mn and their eventual
rank is mh. All dyadic labels eventually coalesce and distinct odd
components remain distinct. Denote this coefficient by c_(m,n,h)
and set

    A_m(z,u) = Σ_{n,h} c_(m,n,h) z^(mn) u^(m(n−h)),
    Z(z,u) = 1 + z/(1−zu),
    F(z,u) = Z(z,u) ∏_m A_m(z,u)^N_m.

The zero root of positive multiplicity n has loss n−1, giving Z.
Thus [z^d]F counts pivots by loss. In particular F(z,1)=1/(1−Qz).
The [implementation](slope_loss.cjs) uses logarithmic derivatives
to multiply series with large exponents. For P with constant term
one and D=zP'/P, compare coefficients of zP'=DP to compute either
series from the other. Degree truncation makes every product finite.

## Normalization and convergence

Normalize each local factor by its value at u=1. The result

    H(z,u) = (1−Qz)F(z,u)
           = (1−z)Z(z,u) ∏_m (A_m(z,u)/A_m(z,1))^N_m

is initially a formal identity. We show the product converges
normally on |z|≤r, |u|≤U when U≥1, rU<1 and Qr²U<1.

Successive squaring gives y_(mt)≤C_Q mt, so B_(m,t)≤C_Q m.
Let G_m(x)=∏_t (1−x^t)^(−B_(m,t)). It majorizes the local counts
and A_m(z,1)=G_m(z^m). It is nonvanishing for |x|<1. On positive
x<1 we have log G_m(x)≤C_Q mx/(1−x)². The same exponential
bounds the modulus of the reciprocal on the closed disk of radius x.
The terms of degree at least two in G_m(x) sum to O_Q(m²x²)
when mx is small. To see this, the terms beyond the linear term
in log G_m are O_Q(mx²) for x≤1/2, then expand the exponential.

The empty and singleton terms cancel in A_m(z,u)−A_m(z,1). A
nonempty pattern has h≥1, so its absolute weight difference is
at most 2U^(−m)(rU)^(mn). Apply the tail estimate at x=(rU)^m.
The normalized factor differs from one by O(m²(r²U)^m). Since
N_m≤Q^m/m the claimed normal convergence follows. The finitely
many small factors are analytic on this domain as well.

For 1≤W<U<Q choose 1/Q<r<1/√(QU). Then rU<1.
Write P_d(u)=Q^(−d)[z^d]F and P(u)=H(1/Q,u). Coefficient
extraction gives

    P_d(u) = Σ_{n=0}^d Q^(−n) [z^n]H(z,u).

Cauchy estimates on |z|=r bound the omitted tail uniformly on
|u|≤U by O((Qr)^(−d)). Applying Cauchy again to u and summing
(W/U)^j gives the weighted estimate. Let r tend to 1/√(QU)
and U decrease to W. Since P_d has nonnegative coefficients and
P(1)=1, the limiting coefficients form a probability distribution.

At z=1/Q each normalized local factor is a probability generating
function with strictly positive constant coefficient. The product
of these constants is positive by the summable tail estimate. The
independent zero component alone assigns (1−1/Q)Q^(−j−1) to
each loss j≥1. Keeping every other block at zero gives a positive
constant times Q^(−j) as a lower bound for p_j. Analyticity up to
every U<Q supplies the matching root upper bound.

## Reproduction

Run `node check_slope_loss.cjs`. The API
`require("./slope_loss.cjs").slopeLoss(3n,64)[d][j]` gives the
exact BigInt count for degree d and loss j. Supply an odd prime
power and a feasible nonnegative integer degree bound.

Across eight fields 64 full distributions agree with the independently
computed [affine laws](laws.md). An additional 512 checks use the
no-loss product

    (1+z) ∏_m ((1+(y_m−1)z^m)/(1−z^m))^N_m.

Indeed each occupied orbit must carry one return-fixed dyadic label,
possibly repeated, and zero has multiplicity at most one. At degree
64 the no-loss proportions are about 0.5186356361 over F3 and
0.6848351524 over F5. These finite checks do not certify a limiting
decimal or replace the convergence proof.
