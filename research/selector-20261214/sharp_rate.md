# Sharp convergence of the slope loss law

Fix an odd prime power Q. Use the [Euler product](slope_loss.md)
and let p_d, p be the degree-d and limiting distributions of loss
d−R in the restricted stage model. Write

    V_d = ½ Σ_j |p_d(j)−p(j)|,    h = 2^(v₂(Q²−1)−3).

**Theorem.** With natural logarithms, as d tends to infinity,

    log V_d = −(d/2) log Q
              + h/(2 log 2) · (log d − log log d)² + O_Q(log d).

In particular V_d^(1/d) tends to 1/√Q. The normalized no-loss
series H(z,0) has the circle |z|=1/√Q as a natural boundary. The
proof uses a quadratic term that accounts for two labels coalescing
at the same odd component. The estimate gives no finite-d error
constant uniform in Q.

## Removing the quadratic term

Write y_m=2^v₂(Q^m−1) and retain N_m and A_m from the Euler product.
For one return orbit the number of size-two multisets losing rank is

    D_m = binom(y_m,2)+(y_(2m)−y_m)/2
        = 2h · 2^v₂(m) y_m.

The two terms count different fixed labels or a single conjugate
pair. For even m use y_(2m)=2y_m and y_m=4h·2^v₂(m). For odd m
use y_m=2^a and y_(2m)/y_m=2^b with a=v₂(Q−1), b=v₂(Q+1);
min(a,b)=1. Therefore the normalized local factor has expansion

    A_m(z,u)/A_m(z,1) = 1+D_m(u^m−1)z^(2m)+higher terms.

Put w=√Q z and define

    P(x)=(1−x)^h ∏_{j≥0} (1−x^(2^j))^h.

We claim the factorization near the origin

    H(w/√Q,u) = E(w,u) P(w²)/P(uw²),

where E is holomorphic on a bidisc |w|,|u|<ρ for some ρ>1, and
E(w,1)=1 there. To see this, the contribution to the logarithm from
the main quadratic terms is

    2h Σ_{m≥1} 2^v₂(m) (u^m−1) w^(2m)/m
      = log P(w²)−log P(uw²).

The identity follows by expanding the logarithms and using
1+Σ_{j=0}^{v₂(m)}2^j=2·2^v₂(m).

Here are the analytic details justifying the remainder. The orbit
recursion gives N_m=Q^m/(m y_m)+O_Q(Q^(m/2)) by bounding proper
subfield terms. At |z|≤r, |u|≤U with U≥1, take r>1/√Q and U>1
sufficiently close to their lower endpoints so that

    rU<1,   Q(rU)³<1,   √Q(rU)²<1.

In the notation of the Euler product, the sum of terms of degree
at least three in G_m(x) is O_Q(m³x³) at x=(rU)^m for large m.
Indeed G_m(1/(2m)) is bounded independently of m by its logarithm
estimate, so positivity bounds the tail by a constant times (2mx)³.
The denominator inverse is 1+O_Q(mx), and the logarithm of the
normalized factor differs from D_m(u^m−1)z^(2m) by O_Q(m³x³).
Only large m require this logarithm, which exists by uniform
closeness to one. Multiplication by N_m and the error in replacing
N_m by its leading term yield summable remainders by the displayed
inequalities. Keep finitely many small factors and the zero factor
as analytic functions, removing their assigned main terms by
multiplying by exponentials. This constructs E, even at zeros of
those small factors. The identity E(w,1)=1 follows first near zero,
then by continuation.

At u=0, H(w/√Q,0)=E(w,0)P(w²). As w approaches any root of unity
of power-of-two order radially from inside, all sufficiently late
factors of P(w²) are positive and at most one. Taking arbitrarily
many of them shows decay faster than every power of 1−|w|.
A holomorphic extension at such a point would have a zero of
infinite order. The function equals one at zero, so this is
impossible. Density proves the natural boundary.

## The binary partition coefficients

Let b_n=[x^n]1/P(x). They are positive, nondecreasing and satisfy

    b_(n−1)/b_n → 1,
    log b_n = h/(2 log 2) · (log n − log log n)² + O_Q(log n).

For the ratio, first use h=1 and write B=1/P. The identity
B(x)=(1+x)B(x²)/(1−x) implies

    b_(2m−1)=2Σ_{k<m} b_k,
    b_(2m)−b_(2m−1)=b_(2m+1)−b_(2m)=b_m.

Thus L=limsup b_n/b_(n−1)≤2. If c>L with c>1 then
liminf Σ_{k<m} b_k/b_m ≥ 1/(c−1), by summing any fixed number of
backward ratios and then increasing that number. Consequently
L−1≤(c−1)/2, forcing L=1. The property passes to any fixed
convolution power. Indeed for positive nondecreasing sequences a,b
with successive ratios tending to one, the first difference of a*b
is (Δa)*b, extending by zero at negative indices. The terms with
large index in Δa are bounded by ε times the convolution. Finitely
many other terms are O(b_n), negligible since (a*b)_n/b_n tends
to infinity by retaining arbitrarily many fixed a indices.

For the logarithm use x=exp(−t), t=log(n)/n. Bound b_n by
x^(−n)/P(x). For j≤k=floor(log₂(1/t)) the log contribution
per color is log(1/t)−j log 2+O(1). The remaining sum is bounded
by geometric decay and the extra unit factors cost O_Q(log n).
For a lower bound, for each of h colors and each part 2^j,
1≤j≤k, choose independently any count from zero through
floor(n/(hk·2^j)). Fill the remainder with ones of one fixed color.
The log count is at least h Σ_{j=1}^k log(n/(hk·2^j)).
Both bounds give the displayed estimate.

## Two-sided bounds from the diagonals

Write f_(a,l)=[w^a u^l]E(w,u)P(w²), taking negative indices as
zero. For some U>1,

    |f_(a,l)| ≤ C_Q (a+1)^(h−1) U^(−l)   for a,l≥0.

Indeed the coefficients of ∏_{j≥0}(1−x^(2^j)) are ±1 by unique
binary expansion. Taking h copies gives the indicated polynomial
bound and the analytic E supplies exponential decay in both indices
before convolution.

We show that, for all sufficiently large d, with M=floor(d/2),

    c_Q b_M ≤ Q^(d/2) V_d ≤ C_Q (d+1)^h b_M.

For the upper bound the sum of absolute u coefficients in [w^n]H
with z=w/√Q is at most C_Q(n+1)^h b_floor(n/2), by convolving
f with Σ b_j u^j w^(2j). The same w coefficient is Q^(n/2)
times the difference of the degree-n and degree-(n−1) probability
generating functions. Sum this estimate at n=d+r, r≥1, with
weight Q^(−r/2). For any fixed 1<c<Q and sufficiently large d,
b_floor((d+r)/2)≤b_M c^ceil(r/2) by the ratio limit. The sum
converges and gives the asserted upper bound.

For the lower bound fix an integer δ and let d=2j+δ. Telescoping
the same coefficients gives

    Q^(d/2) (p(j)−p_d(j)) / b_j
     = Σ_{r≥1} Q^(−r/2) Σ_{l=0}^j
          (b_(j−l)/b_j) f_(δ+r+2l,l)
     → A_δ = Σ_{r≥1,l≥0} Q^(−r/2) f_(δ+r+2l,l).

The bound on f gives a summable majorant for fixed δ. Each ratio
is at most one and tends to one for fixed l. To rule out cancellation
for an entire parity, form the Laurent series

    Σ_{δ∈ℤ} A_δ w^δ = E(w,w^(−2)) P(w²)/(√Q w−1).

Absolute convergence holds for max(U^(−1/2),Q^(−1/2))<|w|<1,
taking U below the analyticity radius of E. If only one parity
occurred, the right side would be even or odd. Divide by the
even nonvanishing P(w²) in this annulus. At w→1 and w→−1
the quotient tends respectively to 1/(√Q−1) and −1/(√Q+1),
which are neither equal nor negatives of each other. Hence for
each parity one fixed δ gives a nonzero limit. That single loss
value supplies the lower bound since b_j/b_M→1 for a fixed shift.
Inserting the estimate for log b_M proves the theorem.

## Reproduction and limits

Run `node check_sharp_rate.cjs` here. The check uses integer
coefficients before the √Q rescaling. For six fields and degrees
through 48 it checks the local quadratic count, logarithmic
derivative of P, normalization at u=1 and 7,200 finite telescoping
identities. Specifically it replaces p by p_48 in the difference,
truncates at r=48−d and clears denominators. These are finite
algebra checks. They provide no numerical error certificate for
the infinite series or the asymptotic remainder.
