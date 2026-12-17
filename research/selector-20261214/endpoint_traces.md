# Approximating the common limit by cyclic traces

Keep the [endpoint notation](endpoint_limits.md). Write k for
the trace order, independent of the original moment parameter
h=2. Define

    T_m(k) = tr(K_m^k),    t_k = lim_{m→∞} T_m(k)^(1/m).

**Theorem.** For each integer k≥1 the limit exists, equals
the infimum over m, and satisfies

    (T_m(k)/28^(4k))^(1/(m+3)) ≤ t_k ≤ T_m(k)^(1/m).

The following bounds converge to the same Λ as k increases.

    t_(k+1)/t_k  ↑  Λ,      t_k^(1/k)  ↓  Λ.

In particular the upper comparison with 3500/141 can be
attempted at fixed k with a carry set independent of the
delay. The [second trace obstruction](trace_obstruction.md)
rules out orders one and two for this cutoff.
This concerns the two exact sequences. Arbitrarily
varying odd multipliers require a separate argument.

## Two inequalities between widths

Expand the trace with indices x_1,…,x_k cyclically, so x_0=x_k.
At edge l sum over words I_l,J_l of width m satisfying

    x_l−x_(l−1)−I_l+J_l ≡ 0 mod 2^m.

The weight is the product over edges of v_m(x_l) W_m(I_l) W_m(J_l).
All terms are nonnegative.

For width m+n split off the low m digits on every edge.
Bound all norms by products of norms for the two parts.
Fix the low words. At each edge the high correlation now
has a fixed offset δ_l, the quotient of the low difference
by 2^m. The high sum is the trace of a product of k matrices

    H_δ(Y,X) = W_n(Y) C_n(X−Y+δ) W_n(X).

Let Z have columns W_n(X) times the cyclic translate by X
of the vector W_n. Then Z*Z=K_n and H_δ=Z* U_δ Z for
a unitary shift U_δ. Write S_p for the Schatten p-norm.
Hölder's inequality for these norms gives

    |tr(H_δ₁ ⋯ H_δₖ)| ≤ ∏_l ‖H_δ_l‖_(S_k)
                      ≤ ‖Z‖_(S_2k)^(2k) = T_n(k).

This includes k=1. The individual shifted matrices need
neither commute nor be positive semidefinite. Summing the
low weights gives T_(m+n)(k) ≤ T_m(k) T_n(k).

Conversely join any two indexed cycles of widths m,n with
three intervening digits. Write s_l for the exit carry of
the low edge, in {−1,0,1}. First choose the x guard B_l
independently at every edge in **{0,1,2}**. The [three-bit
bound](endpoint_rows.md#three-digits-between-rows) ensures
at least one choice with joined norm at least 1/28 times
the product of the two data norms. Now set

    U_l−V_l = B_l−B_(l−1)+s_l,    B_0=B_k.

The right side has absolute value at most three even at
the wrap. At least five pairs of guards in [0,7] remain.
At most two fail the norm bound for I and at most two for J.
Take the first successful choice. The guard equation makes
the incoming carry of each high edge zero. Recovering both
data cycles by reading their positions proves injectivity.
Counting the x norm twice gives

    T_(m+n+3)(k) ≥ 28^(−4k) T_m(k) T_n(k).

Subadditivity of log T_m(k) proves existence and the upper
estimate. Iterating the join on j cycles of width m and
taking roots of order j(m+3)−3 gives the lower estimate.
The ratio of the two estimates tends to one for fixed k
since T_m(k)≤T_1(k)^m.

## Varying the trace order

Since K_m is positive semidefinite, T_m(k) is a power sum
of nonnegative eigenvalues. Its consecutive ratios increase
by Cauchy–Schwarz and are at most ‖K_m‖₂. Its k-th root
decreases with k and is at least ‖K_m‖₂. These comparisons
pass to m-th root limits. Also

    T_m(k) ≤ ‖K_m‖₂^(k−1) T_m(1),    t_k ≤ Λ^(k−1) t_1.

Hence t_k^(1/k) tends to Λ. The increasing ratios t_(k+1)/t_k
have the same limit by taking their geometric means.
In particular, for k≥2 a completely finite lower bound is

    Λ ≥ (T_m(k)/28^(4k))^(1/(m+3)) / T_n(k−1)^(1/n).

For the first trace T_m(1)=(Σ_x v_m(x))². Starting with
(d,b)=(1,0), iterate (d,b)↦(6d+2b,−4d−4b) exactly m times.
Indeed the action S↦Σ_i A_i* S A_i preserves the symmetric
matrices with diagonal d and off-diagonal b and gives this
update. The sum of the v_m equals 2d after m steps.
The eigenvalues are 1±√17 and the coefficient of the larger
one in d is positive. Thus t_1=(1+√17)², above the target.

## A test with a fixed number of carries

For fixed k use k carries s_l in {−1,0,1}, initially all
zero. At each digit choose bits x_l,i_l freely for every
edge. With cyclic subscripts set

    u_l=s_l−i_l+x_l−x_(l−1),   j_l=u_l mod 2,   s'_l=(u_l+j_l)/2.

Here u_l is between −3 and 2, so the carries stay in range.
Process low bits first and leave the final carries free.
This generates exactly the trace expansion.

For each edge start three columns X_l,Y_l,Z_l. Define F₀
as the product of ‖X_l‖₂ ‖Y_l‖₂ ‖Z_l‖₂² over edges. To get
F_(m+1) sum F_m over all bit choices at the new carries and
the updated columns

    A_i_l X_l,    A_j_l Y_l,    A_x_l Z_l.

At starting carry zero, take all 8^k choices of basis columns.
The maximum F_m is at most T_m(k), which is at most their sum,
by the Frobenius norm and the triangle inequality.

A sufficient upper test uses the [ray interpolation](reverse.md#the-exact-recurrence)
in these 3k slots with degrees 1,1,2 per edge. Use a finite
mesh containing both basis directions. Let B be the resulting
positive table operator including the sum over bit choices.
If a strictly positive table H satisfies B H ≤ η^k H, then
with D=max F₀/H on the mesh one has F_m ≤ D η^(km) H there.
Induction uses separate convexity and homogeneity of the
exact F_m only. Let C be D times the sum of the H entries
for the initial basis choices, rescaling the basis rays
to unit length by the same degrees. Then

    T_m(k) ≤ C η^(km),     t_k^(1/k) ≤ η,
    R(1±2^m)^m ≤ √3 C^(1/k) η^m

by the [individual upper estimate](endpoint_rows.md#an-upper-estimate-on-each-exact-sequence).
For η<3500/141 one could find a finite cutoff by comparing
(3500/(141η))^m with √3 C^(1/k). The [third trace certificate](third_trace.md) achieves the
threshold at k=3 with interpolated linear slots and exact
quadratic pullbacks.

## Reproduction

Run `python3 -B check_endpoint_traces.py`. The [checker](check_endpoint_traces.py)
uses integer lower and upper brackets of denominator 10⁶ for
the two W factors in each correlation and keeps v exact.
It compares the digit expansion with matrix powers on 140,196
paths (m,k≤4 and mk≤8), checks 19,600 distinct joins within
their respective width and order classes, and verifies 45
upper comparisons using the upper bracket on the long word
and lower brackets on the shorter ones. It checks the first
trace recurrence and moment inequalities through width six.
